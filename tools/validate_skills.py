#!/usr/bin/env python3
"""Validate skill cards, workflow structure, references, profiles and catalog."""
from collections import Counter
import json
import re
import sys

if __package__:
    from .skill_data import (CATEGORIES, FIELDS, HAN, LEGACY, LISTS, NAME, ROOT, as_card,
                            content_hash, manifest, parse_meta)
else:
    from skill_data import (CATEGORIES, FIELDS, HAN, LEGACY, LISTS, NAME, ROOT, as_card,
                            content_hash, manifest, parse_meta)

SECRET = re.compile(r"""(api[_-]?key|secret|password|token)\s*[:=]\s*["'][A-Za-z0-9_\-]{12,}""", re.I)
BASE_FIELDS = ("name", "title", "description", "category")


def read(path, problems, label):
    try:
        text = path.read_text(encoding="utf-8")
        if text.strip():
            return text
        problems.append(f"{label}: empty file")
    except (OSError, UnicodeError) as exc:
        problems.append(f"{label}: {exc}")
    return ""


def read_object(path, problems):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        problems.append(f"{path.name}: {exc}")
        return None


def split_field(meta, key):
    return [s.strip() for s in meta[key].split(",")] if meta.get(key) else []


def validate_card(name, meta, titles, problems, strict):
    def issue(field, why):
        problems.append(f"{name}: skill.yaml {field} {why}")

    for key in FIELDS if strict else BASE_FIELDS:
        if key not in meta or (key != "requires" and not meta[key].strip()):
            issue(key, "is missing or empty")
        elif meta[key] != meta[key].strip():
            issue(key, "has leading/trailing whitespace")
    if meta.get("name") != name:
        issue("name", f"is {meta.get('name')!r}, expected {name!r}")
    if not NAME.fullmatch(name):
        issue("name", "must use lowercase ASCII letters, digits and underscores")
    if len(meta.get("description", "")) < 40:
        issue("description", "too short to route on")
    if not strict:
        return
    if meta.get("category") not in CATEGORIES:
        issue("category", f"unknown value {meta.get('category')!r}")
    if "legacy_category" in meta and meta["legacy_category"] not in LEGACY:
        issue("legacy_category", "unknown alias")
    for key in ("title_zh", "description_zh", "keywords_zh"):
        if not re.search(HAN, meta.get(key, "")):
            issue(key, "must include Chinese text")
    if re.search(r"[。！？!?].+", meta.get("description_zh", "")):
        issue("description_zh", "expected one sentence")
    title = meta.get("title_zh", "").strip()
    if title:
        if title in titles:
            issue("title_zh", f"duplicates {titles[title]}")
        titles[title] = name
    for key, (low, high) in LISTS.items():
        items = split_field(meta, key)
        if (not low <= len(items) <= high or any(not s for s in items)
                or re.search(r"[\[\]，、；;]", meta.get(key, ""))):
            issue(key, f"expected {low}–{high} non-empty comma-separated values")
        if len({s.casefold() for s in items}) != len(items):
            issue(key, "contains duplicate values")
    if meta.get("difficulty") not in ("1", "2", "3"):
        issue("difficulty", "expected 1, 2 or 3")
    if not re.fullmatch(r"[1-9][0-9]*", meta.get("minutes", "")):
        issue("minutes", "expected a positive integer")


def validate_references(metas, problems):
    graph = {}
    for name, meta in metas.items():
        graph[name] = split_field(meta, "requires")
        for field in ("related", "requires"):
            for target in split_field(meta, field):
                if target == name:
                    problems.append(f"{name}: {field} self-reference")
                elif target not in metas:
                    problems.append(f"{name}: {field} unknown skill {target!r}")

    # Related links are recommendations. Only prerequisites impose an order.
    active, finished = [], set()

    def dfs(name):
        if name in finished or name not in graph:
            return
        if name in active:
            cycle = active[active.index(name):] + [name]
            problems.append(f"{name}: requires cycle " + " -> ".join(cycle))
            return
        active.append(name)
        for target in graph[name]:
            dfs(target)
        active.pop()
        finished.add(name)

    for name in graph:
        dfs(name)


def validate_profiles(path, metas, problems):
    profiles = read_object(path, problems)
    if not isinstance(profiles, list):
        problems.append("profiles.json: expected an array of profiles")
        return
    if len(profiles) < 6:
        problems.append("profiles.json: expected at least 6 profiles")
    ids, titles = set(), set()
    for i, profile in enumerate(profiles, 1):
        if not isinstance(profile, dict):
            problems.append(f"profiles.json #{i}: expected an object")
            continue
        key = profile.get("id")
        label = f"profiles.json {key or i}"
        if not isinstance(key, str) or not re.fullmatch("[a-z][a-z0-9-]*", key) or key in ids:
            problems.append(f"{label}: invalid or duplicate id")
        else:
            ids.add(key)
        for field in ("title_zh", "description_zh"):
            value = profile.get(field)
            if not isinstance(value, str) or not re.search(HAN, value):
                problems.append(f"{label}: invalid {field}")
            elif field == "title_zh":
                if value in titles:
                    problems.append(f"{label}: duplicate title_zh")
                titles.add(value)
        names = profile.get("skills")
        if not isinstance(names, list):
            problems.append(f"{label}: skills must be an ordered array")
            continue
        if not 5 <= len(names) <= 8:
            problems.append(f"{label}: skills expected 5–8 items")
        seen = set()
        for name in names:
            if not isinstance(name, str) or name not in metas:
                problems.append(f"{label}: skills unknown skill {name!r}")
                continue
            if name in seen:
                problems.append(f"{label}: skills duplicate {name}")
            for dependency in split_field(metas[name], "requires"):
                if dependency not in seen:
                    problems.append(f"{label}: skills {name} requires {dependency} earlier in the profile")
            seen.add(name)


def validate_catalog(root, data, metas, problems, strict):
    if not isinstance(data, dict) or not isinstance(data.get("skills"), list):
        problems.append("catalog.json: skills must be an array")
        return
    if strict and data.get("skill_count") != len(metas):
        problems.append("catalog.json: skill_count does not match skills/")
    seen = set()
    for entry in data["skills"]:
        if not isinstance(entry, dict) or not isinstance(entry.get("name"), str):
            problems.append("catalog.json: invalid skill name")
            continue
        name = entry["name"]
        if name in seen or name not in metas:
            problems.append(f"{name}: catalog name is unknown or duplicated")
            continue
        seen.add(name)
        meta = metas[name]
        expected = {k: meta.get(k) for k in BASE_FIELDS}
        expected["path"] = f"skills/{name}"
        if strict:
            try:
                expected.update(as_card(meta))
                expected["sha256"] = content_hash(manifest(root / "skills" / name))
            except (OSError, ValueError, KeyError) as exc:
                problems.append(f"{name}: cannot derive catalog entry: {exc}")
        for field, value in expected.items():
            if entry.get(field) != value:
                problems.append(f"{name}: catalog {field} does not match skill source")
    for name in sorted(metas.keys() - seen):
        problems.append(f"{name}: catalog name missing")


def validate(root=ROOT):
    problems = []
    folder = root / "skills"
    dirs = sorted(p for p in folder.iterdir() if p.is_dir()) if folder.is_dir() else []
    if not dirs:
        problems.append("skills/ contains no skill directories")
    catalog_path = root / "catalog.json"
    profile_path = root / "profiles.json"
    metas = {}
    for d in dirs:
        text = read(d / "skill.yaml", problems, f"{d.name}: skill.yaml")
        try:
            metas[d.name] = parse_meta(text)
        except ValueError as exc:
            problems.append(f"{d.name}: {exc}")
            metas[d.name] = {}
        body = read(d / "SKILL.md", problems, f"{d.name}: SKILL.md")
        if not body.lstrip().startswith("#"):
            problems.append(f"{d.name}: SKILL.md does not start with a heading")
        for filename, value in (("SKILL.md", body), ("skill.yaml", text)):
            if SECRET.search(value):
                problems.append(f"{d.name}: {filename} contains a credential-looking assignment")

    # Older standalone four-field collections may lack a platform catalog and profiles.
    # This repository and every 2.0 collection always use the full schema.
    strict = (root.resolve() == ROOT or profile_path.exists() or (root / "search-index.json").exists()
              or any(set(meta) - set(BASE_FIELDS) for meta in metas.values()))
    readmes = {file: read(root / file, problems, file) for file in ("README.md", "README.en.md")
               if strict or file == "README.md" or (root / file).exists()}
    titles = {}
    for name, meta in metas.items():
        validate_card(name, meta, titles, problems, strict)
        for filename, text in readmes.items():
            if f"skills/{name}/SKILL.md" not in text:
                problems.append(f"{name}: not listed in {filename}")
    if strict:
        counts = Counter(meta.get("category") for meta in metas.values())
        for category in CATEGORIES:
            if counts[category] < 3:
                problems.append(f"category {category}: expected at least 3 skills, got {counts[category]}")
        validate_references(metas, problems)
        validate_profiles(profile_path, metas, problems)
    if strict or catalog_path.exists():
        validate_catalog(root, read_object(catalog_path, problems), metas, problems, strict)
    return problems


def main():
    problems = validate()
    if problems:
        print(f"{len(problems)} problem(s):")
        for problem in problems:
            print(" -", problem)
        return 1
    count = sum(p.is_dir() for p in (ROOT / "skills").iterdir())
    print(f"OK: {count} skills validated")
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
