#!/usr/bin/env python3
"""Browse, search and install skills from this repository.

Examples:
    python3 tools/skillctl.py list
    python3 tools/skillctl.py search video
    python3 tools/skillctl.py show pc_build_config
    python3 tools/skillctl.py install pc_build_config --to ~/.agent/skills
    python3 tools/skillctl.py update pc_build_config --to ~/.agent/skills
"""
import argparse
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_catalog(root=ROOT):
    data = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
    return data["skills"]


def find(skills, name):
    for s in skills:
        if s["name"] == name:
            return s
    return None


def cmd_list(skills, _args):
    for s in skills:
        print(f"{s['name']:<38} {s['title']}")
    print(f"\n{len(skills)} skills")
    return 0


def cmd_search(skills, args):
    q = args.query.lower()
    hits = [s for s in skills if q in (s["name"] + s["title"] + s["description"] + s["category"]).lower()]
    for s in hits:
        print(f"{s['name']:<38} {s['description']}")
    print(f"\n{len(hits)} match(es)")
    return 0 if hits else 1


def cmd_show(skills, args):
    s = find(skills, args.name)
    if not s:
        print(f"unknown skill: {args.name}", file=sys.stderr); return 1
    for k in ("name", "title", "description", "category", "path"):
        print(f"{k}: {s[k]}")
    return 0


def cmd_install(skills, args, root=ROOT):
    s = find(skills, args.name)
    if not s:
        print(f"unknown skill: {args.name}", file=sys.stderr); return 1
    src = root / s["path"]
    dest = Path(args.to).expanduser() / s["name"]
    if dest.exists() and not args.force:
        print(f"already exists: {dest} (use --force to overwrite)", file=sys.stderr); return 1
    if dest.exists():
        shutil.rmtree(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(src, dest)
    print(f"installed {s['name']} -> {dest}")
    return 0


def cmd_update(skills, args, root=ROOT):
    s = find(skills, args.name)
    if not s:
        print(f"unknown skill: {args.name}", file=sys.stderr); return 1
    dest = Path(args.to).expanduser() / s["name"]
    if not dest.exists():
        print(f"not installed: {dest} (use install first)", file=sys.stderr); return 1
    src = root / s["path"]
    shutil.rmtree(dest)
    shutil.copytree(src, dest)
    print(f"updated {s['name']} -> {dest}")
    return 0


def cmd_categories(skills, _args):
    counts = {}
    for s in skills:
        counts[s["category"]] = counts.get(s["category"], 0) + 1
    for category in sorted(counts):
        print(f"{category:<40} {counts[category]}")
    print(f"\n{len(counts)} categories, {len(skills)} skills")
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list")
    sub.add_parser("categories")
    sp = sub.add_parser("search"); sp.add_argument("query")
    sp = sub.add_parser("show"); sp.add_argument("name")
    sp = sub.add_parser("install"); sp.add_argument("name")
    sp.add_argument("--to", required=True, help="target skills directory")
    sp.add_argument("--force", action="store_true")
    sp = sub.add_parser("update"); sp.add_argument("name")
    sp.add_argument("--to", required=True, help="target skills directory")
    args = p.parse_args(argv)
    skills = load_catalog()
    handler = {"list": cmd_list, "categories": cmd_categories, "search": cmd_search, "show": cmd_show, "install": cmd_install, "update": cmd_update}[args.cmd]
    return handler(skills, args)


if __name__ == "__main__":
    sys.exit(main())
