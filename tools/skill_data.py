"""Shared UTF-8 card format, taxonomy and package identity."""
from hashlib import sha256
import json
from pathlib import Path
import re
import stat

ROOT = Path(__file__).resolve().parent.parent
VERSION = "2.0.0"
CATEGORIES = {
    "视频制作": "Video production",
    "自媒体与增长": "Social media and audience growth",
    "研究与写作": "Research and writing",
    "学习与考试": "Learning and exams",
    "理财与消费": "Personal finance and spending",
    "健康与生活": "Health and daily life",
    "旅行与摄影": "Travel and photography",
    "游戏与硬件": "Gaming and hardware",
    "办公与职场": "Office and careers",
    "开发与 AI 工具": "Development and AI tools",
}
LEGACY = ("Business", "Health and fitness", "Travel and local plans", "Work and knowledge")
LISTS = {"keywords_zh": (5, 10), "tags": (3, 6), "related": (2, 4), "requires": (0, 2)}
FIELDS = ("name", "title", "description", "category", "title_zh", "description_zh",
          *LISTS, "difficulty", "minutes")
NAME = re.compile(r"(?!(?:con|prn|aux|nul|com[1-9]|lpt[1-9])$)[a-z][a-z0-9_]*")
HAN = r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def dump(value, *, compact=False):
    return json.dumps(value, ensure_ascii=False, allow_nan=False,
                      **({"separators": (",", ":")} if compact else {"indent": 2}))


def parse_meta(text):
    """The repository uses a deliberately small subset of YAML, one scalar per line."""
    data = {}
    for n, line in enumerate(text.splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        key, sep, raw = line.partition(":")
        if not sep or not NAME.fullmatch(key):
            raise ValueError(f"skill.yaml line {n}: invalid field {key!r}")
        if key in data:
            raise ValueError(f"skill.yaml line {n}: duplicate {key}")
        try:
            value = json.loads(raw.strip())
        except ValueError as exc:
            raise ValueError(f"{key}: expected a double-quoted string on line {n}") from exc
        if not isinstance(value, str) or any(ord(c) < 32 for c in value):
            raise ValueError(f"{key}: expected a single-line double-quoted string")
        data[key] = value
    return data


def as_card(meta):
    card = {key: meta[key] for key in FIELDS}
    for key in LISTS:
        card[key] = [x.strip() for x in meta[key].split(",")] if meta[key] else []
    for key in ("difficulty", "minutes"):
        card[key] = int(meta[key])
    if meta.get("legacy_category"):
        card["legacy_category"] = meta["legacy_category"]
    return card


def category_aliases(skills):
    return {key: [s["name"] for s in skills if s.get("legacy_category") == key] for key in LEGACY}


def is_link(path):
    # Windows junctions and other reparse points must not be traversed either.
    try:
        info = path.lstat()
    except FileNotFoundError:
        return False
    return stat.S_ISLNK(info.st_mode) or bool(
        getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT)


def manifest(directory):
    """Map relative POSIX paths to byte hashes. Reject links before traversing."""
    files = {}

    def walk(folder):
        if is_link(folder):
            raise ValueError(f"refusing linked directory: {folder}")
        for path in sorted(folder.iterdir()):
            if is_link(path):
                raise ValueError(f"refusing linked file: {path}")
            if path.is_dir():
                walk(path)
            elif path.is_file():
                files[path.relative_to(directory).as_posix()] = sha256(path.read_bytes()).hexdigest()
            else:
                raise ValueError(f"unsupported file: {path}")

    walk(directory)
    return files


def content_hash(files):
    canonical = dump(sorted(files.items()), compact=True).encode("utf-8")
    return sha256(canonical).hexdigest()


def cards(root=ROOT):
    result = []
    for folder in sorted((root / "skills").iterdir()):
        if not folder.is_dir():
            continue
        try:
            files = manifest(folder)
            meta = parse_meta((folder / "skill.yaml").read_text(encoding="utf-8"))
            card = as_card(meta)
            if not NAME.fullmatch(folder.name) or card["name"] != folder.name:
                raise ValueError("name must match the skill directory")
            if card["category"] not in CATEGORIES:
                raise ValueError(f"unknown category {card['category']!r}")
            card.update(path=folder.relative_to(root).as_posix(), sha256=content_hash(files))
            result.append(card)
        except (KeyError, OSError, ValueError) as exc:
            raise ValueError(f"{folder.name}: {exc}") from exc
    if not result:
        raise ValueError("skills/ is empty")
    return result
