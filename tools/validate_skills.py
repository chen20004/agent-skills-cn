#!/usr/bin/env python3
"""Validate the structure of every skill in this repository.

Checks, for each directory under skills/:
  * SKILL.md and skill.yaml both exist and are non-empty UTF-8
  * skill.yaml carries name/title/description/category, name matches the directory
  * SKILL.md starts with a heading
  * no credential-looking assignments are committed
  * every skill is listed in README.md and README.en.md
  * catalog.json entries match skill.yaml title/description/category
Exits non-zero and prints every problem found.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECRET = re.compile(r"(api[_-]?key|secret|password|token)\s*[:=]\s*[\"'][A-Za-z0-9_\-]{12,}", re.I)
FIELDS = ("name", "title", "description", "category")


def parse_meta(text):
    meta = {}
    for key in FIELDS:
        m = re.search(rf"^{key}:\s*\"?(.+?)\"?\s*$", text, re.M)
        if m:
            meta[key] = m.group(1).strip('"')
    return meta


def validate(root=ROOT):
    problems = []
    skills_dir = root / "skills"
    readme = (root / "README.md").read_text(encoding="utf-8") if (root / "README.md").exists() else ""
    readme_en = (root / "README.en.md").read_text(encoding="utf-8") if (root / "README.en.md").exists() else ""
    metas = {}
    dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir()) if skills_dir.exists() else []
    if not dirs:
        problems.append("skills/ contains no skill directories")
    for d in dirs:
        md, y = d / "SKILL.md", d / "skill.yaml"
        for f in (md, y):
            if not f.exists() or not f.read_text(encoding="utf-8").strip():
                problems.append(f"{d.name}: missing or empty {f.name}")
        if not (md.exists() and y.exists()):
            continue
        meta = parse_meta(y.read_text(encoding="utf-8"))
        metas[d.name] = meta
        for key in FIELDS:
            if not meta.get(key):
                problems.append(f"{d.name}: skill.yaml missing {key}")
        if meta.get("name") and meta["name"] != d.name:
            problems.append(f"{d.name}: skill.yaml name is {meta['name']!r}")
        body = md.read_text(encoding="utf-8")
        if not body.lstrip().startswith("#"):
            problems.append(f"{d.name}: SKILL.md does not start with a heading")
        if SECRET.search(body):
            problems.append(f"{d.name}: SKILL.md contains a credential-looking assignment")
        if f"skills/{d.name}/SKILL.md" not in readme:
            problems.append(f"{d.name}: not listed in README.md")
        if readme_en and f"skills/{d.name}/SKILL.md" not in readme_en:
            problems.append(f"{d.name}: not listed in README.en.md")
        if meta.get("description") and len(meta["description"]) < 40:
            problems.append(f"{d.name}: description too short to route on")
    catalog = root / "catalog.json"
    if catalog.exists():
        import json
        try:
            entries = json.loads(catalog.read_text(encoding="utf-8"))["skills"]
            names = {s["name"] for s in entries}
            if names != {d.name for d in dirs}:
                problems.append("catalog.json skill list does not match skills/ directories")
            for entry in entries:
                meta = metas.get(entry["name"], {})
                for key in ("title", "description", "category"):
                    if meta.get(key) and entry.get(key) != meta[key]:
                        problems.append(f"{entry['name']}: catalog {key} does not match skill.yaml")
        except Exception as exc:  # noqa: BLE001
            problems.append(f"catalog.json is unreadable: {exc}")
    return problems


def main():
    problems = validate()
    if problems:
        print(f"{len(problems)} problem(s):")
        for p in problems:
            print(" -", p)
        return 1
    count = len([p for p in (ROOT / "skills").iterdir() if p.is_dir()])
    print(f"OK: {count} skills validated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
