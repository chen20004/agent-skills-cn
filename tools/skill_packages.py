"""Manifest-based local installs, reversible upgrades and portable exports."""
from contextlib import ExitStack
from pathlib import Path
import re
import shutil
from tempfile import TemporaryDirectory
from uuid import uuid4

if __package__:
    from .skill_data import NAME, content_hash, dump, is_link, manifest, read_json
else:
    from skill_data import NAME, content_hash, dump, is_link, manifest, read_json

LOCK = "skills.lock.json"
BACKUPS = ".skillctl-backups"


def checked(path):
    if is_link(path):
        raise ValueError(f"refusing linked path: {path}")
    return path


def destination(target, root):
    path = checked(Path(target).expanduser()).resolve()
    source = (root / "skills").resolve()
    if path == source or source in path.parents:
        raise ValueError("choose a destination outside the source skills/ directory")
    return path


def get_skill(skills, name):
    if not NAME.fullmatch(name) or name not in skills:
        raise ValueError(f"unknown skill: {name}")
    return skills[name]


def source_files(root, skill):
    source = root / "skills" / skill["name"]
    files = manifest(source)
    if content_hash(files) != skill["sha256"]:
        raise ValueError(f"{skill['name']}: stale catalog, run tools/build_catalog.py first")
    return source, files


def write_json(path, data):
    path.write_bytes((dump(data) + "\n").encode("utf-8"))


def move(src, dst, undo):
    if checked(dst).exists():
        raise ValueError(f"target already exists: {dst}")
    src.rename(dst)
    undo.callback(dst.rename, src)


def valid_record(name, record):
    return (NAME.fullmatch(name) and isinstance(record, dict) and record.get("name") == name
            and isinstance(record.get("files"), dict) and isinstance(record.get("source_version"), str)
            and all(isinstance(v, str) and re.fullmatch("[a-f0-9]{64}", v)
                    for v in record["files"].values())
            and content_hash(record["files"]) == record.get("sha256"))


class Store:
    def __init__(self, root, target, skills):
        self.root = root
        self.base = destination(target, root)
        self.skills = {s["name"]: s for s in skills}
        self.lock = checked(self.base / LOCK)
        data = read_json(self.lock) if self.lock.exists() else {"version": 1, "skills": {}}
        if not isinstance(data, dict) or data.get("version") != 1 or not isinstance(data.get("skills"), dict):
            raise ValueError(f"invalid lock file: {self.lock}")
        self.records = data["skills"]
        for name, record in self.records.items():
            if not valid_record(name, record):
                raise ValueError(f"{name}: invalid lock record")

    def save(self, temp, undo):
        staged = temp / LOCK
        write_json(staged, {"version": 1, "skills": dict(sorted(self.records.items()))})
        staged.replace(checked(self.lock))
        undo.pop_all()

    def record(self, name):
        if name not in self.records:
            raise ValueError(f"not managed by {LOCK}: {name}")
        return self.records[name]

    def backup(self, name, dest, undo):
        previous = self.records.get(name)
        folder = checked(self.base / BACKUPS) / uuid4().hex
        folder.mkdir(parents=True)
        state = {"name": name, "record": previous, "sha256": content_hash(manifest(dest))}
        write_json(folder / "state.json", state)
        move(dest, folder / "content", undo)
        return folder.name

    def install(self, names, *, force=False, update=False):
        version = read_json(self.root / "catalog.json")["version"]
        jobs = []
        for name in dict.fromkeys(names):
            skill = get_skill(self.skills, name)
            dest = checked(self.base / name)
            if update and not dest.is_dir():
                raise ValueError(f"not installed: {dest} (use install first)")
            if dest.exists() and not dest.is_dir():
                raise ValueError(f"not a directory: {dest}")
            if not (force or update) and (dest.exists() or name in self.records):
                raise ValueError(f"already exists: {dest} (use --force to overwrite)")
            source, files = source_files(self.root, skill)
            if dest.exists():
                manifest(dest)
            jobs.append((name, source, dest, files, skill["sha256"]))
        self.base.mkdir(parents=True, exist_ok=True)
        # All conflicts are resolved before any installed directory is moved.
        with TemporaryDirectory(dir=self.base) as tmp, ExitStack() as undo:
            stage = Path(tmp)
            for name, source, _, files, _ in jobs:
                shutil.copytree(source, stage / name)
                if manifest(stage / name) != files:
                    raise ValueError(f"{name}: source changed while copying")
            for name, _, dest, files, digest in jobs:
                row = {"name": name, "sha256": digest, "source_version": version, "files": files}
                if dest.exists():
                    row["backup"] = self.backup(name, dest, undo)
                move(stage / name, dest, undo)
                self.records[name] = row
            self.save(stage, undo)
        for name, _, dest, _, _ in jobs:
            print(f"{'updated' if update else 'installed'} {name} -> {dest}")

    def status(self, name):
        row = self.record(name)
        dest = checked(self.base / name)
        if not dest.is_dir() or content_hash(manifest(dest)) != row["sha256"]:
            state = "modified"
        elif name not in self.skills:
            state = "unavailable"
        elif row["sha256"] != self.skills[name]["sha256"]:
            state = "outdated"
        else:
            state = "current"
        label = {"modified": "本地改动", "outdated": "可更新",
                 "current": "最新", "unavailable": "来源已移除"}[state]
        return {"name": name, "status": state, "label": label, "source_version": row["source_version"],
                "sha256": row["sha256"], "backup": row.get("backup")}

    def rollback(self, name):
        row = self.record(name)
        key = row.get("backup", "")
        if not isinstance(key, str) or not re.fullmatch("[0-9a-f]{32}", key):
            raise ValueError(f"{name}: no previous version")
        folder = checked(checked(self.base / BACKUPS) / key)
        state = read_json(checked(folder / "state.json"))
        if not isinstance(state, dict) or "record" not in state:
            raise ValueError(f"{name}: invalid backup metadata")
        previous = state.get("record")
        payload = folder / "content"
        if (state.get("name") != name or content_hash(manifest(payload)) != state.get("sha256")
                or (previous is not None and not valid_record(name, previous))):
            raise ValueError(f"{name}: damaged backup")
        dest = checked(self.base / name)
        if dest.exists() and content_hash(manifest(dest)) != row["sha256"]:
            raise ValueError(f"{name}: local changes, move them aside before rollback")
        with TemporaryDirectory(dir=self.base) as tmp, ExitStack() as undo:
            stage = Path(tmp)
            if dest.exists():
                move(dest, stage / name, undo)
            move(payload, dest, undo)
            if previous is None:
                del self.records[name]  # The previous install predates the lock file.
            else:
                self.records[name] = previous
            self.save(stage, undo)
        print(f"restored {name} -> {dest}")

    def uninstall(self, name, force=False):
        row = self.record(name)
        dest = checked(self.base / name)
        actual = manifest(dest) if dest.is_dir() else {}
        # Only use paths discovered on disk, never paths supplied by the lock file.
        owned = sorted(actual.keys() & row["files"].keys())
        changed = [p for p in owned if actual[p] != row["files"][p]]
        if changed and not force:
            raise ValueError(f"{name}: modified files {', '.join(changed)} (use --force to remove)")
        with TemporaryDirectory(dir=self.base) as tmp, ExitStack() as undo:
            stage = Path(tmp)
            for rel in owned:
                trash = stage / name / rel
                trash.parent.mkdir(parents=True, exist_ok=True)
                move(dest / rel, trash, undo)
            del self.records[name]
            self.save(stage, undo)
        # Never recursively remove a user's directory, even with --force.
        folders = {dest}
        for rel in owned:
            folders.update(dest / part for part in Path(rel).parents)
        for folder in sorted(folders, key=lambda p: -len(p.parts)):
            if folder.is_dir() and not any(folder.iterdir()):
                folder.rmdir()
        print(f"uninstalled {name}")


def export_skills(root, target, skills, names, format_name):
    base = destination(target, root)
    formats = ("codex", "claude", "cursor") if format_name == "all" else (format_name,)
    available = {s["name"]: s for s in skills}
    outputs = {}
    index = ["# Agent Skills CN", "", "按任务选择技能，先阅读对应工作流并核对工具权限。", ""]
    notes = ["# 导出说明", "", "导出技能 " + "、".join(dict.fromkeys(names)), "",
             "保留原工作流和其中的署名。未转换分类、标签、检索权重、关联图、难度、耗时、"
             "锁记录和版本历史。只包含点名的技能，前置关系不会自动执行。"
             "请在目标环境核对工具、文件路径、账号权限和触发方式。", ""]
    for name in dict.fromkeys(names):
        skill = get_skill(available, name)
        source, files = source_files(root, skill)
        body = (source / "SKILL.md").read_text(encoding="utf-8")
        description = dump(skill["description_zh"])
        extras = sorted(set(files) - {"SKILL.md", "skill.yaml"})
        if extras:
            notes.append(f"- {name} 未复制附带文件 " + "、".join(extras))
        if "codex" in formats:
            path = f"skills/{name}/SKILL.md"
            index.append(f"- [{name}]({path}) · {skill['title_zh']}。{skill['description_zh']}")
            outputs[path] = body
        if "claude" in formats:
            outputs[f".claude/skills/{name}/SKILL.md"] = (
                f"---\nname: {dump(name.replace('_', '-'))}\ndescription: {description}\n---\n\n{body}")
        if "cursor" in formats:
            outputs[f".cursor/rules/{name}.mdc"] = (
                f"---\ndescription: {description}\nalwaysApply: false\n---\n\n{body}")
    if "codex" in formats:
        outputs["AGENTS.md"] = "\n".join(index) + "\n"
        notes.append("- Codex 仅生成 AGENTS.md 索引和本地正文，原平台的自动触发规则不会生效。")
    if "claude" in formats:
        notes.append("- Claude Code 只写入名称和中文简介，目录名保留下划线，头部名称使用连字符。")
    if "cursor" in formats:
        notes.append("- Cursor 规则默认按需使用，未推断文件匹配范围，未开启全局自动应用。")
    outputs["EXPORT.md"] = "\n".join(notes) + "\n"
    for rel in outputs:
        path = base
        for part in Path(rel).parts:
            path = checked(path / part)
            if path.exists() and (not path.is_dir() or path == base / rel):
                raise ValueError(f"export destination already exists: {path}")
    with ExitStack() as undo:
        for rel, content in outputs.items():
            path = base / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as handle:
                undo.callback(path.unlink)
                handle.write(content.encode("utf-8"))
        undo.pop_all()
    print(f"exported {len(outputs)} files -> {base}")
