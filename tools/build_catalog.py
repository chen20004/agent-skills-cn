#!/usr/bin/env python3
"""Rebuild all discovery assets from skill cards, workflow text and ordered profiles."""
import argparse
import re
import sys

if __package__:
    from .skill_data import CATEGORIES, ROOT, VERSION, cards, category_aliases, dump, read_json
    from .skill_search import build_index
else:
    from skill_data import CATEGORIES, ROOT, VERSION, cards, category_aliases, dump, read_json
    from skill_search import build_index


def replace_block(text, label, value):
    start = f"<!-- BEGIN GENERATED {label} -->"
    end = f"<!-- END GENERATED {label} -->"
    if text.count(start) != 1 or text.count(end) != 1 or text.index(end) < text.index(start):
        raise ValueError(f"expected one ordered pair of {label} markers")
    return text[:text.index(start) + len(start)] + value + text[text.index(end):]


def table_cell(value):
    return re.sub(r"([\\|\[\]])", r"\\\1", value).replace("<", "&lt;")


def readme_index(skills, english):
    lines = []
    for category, translated in CATEGORIES.items():
        group = [s for s in skills if s["category"] == category]
        if not group:
            continue
        lines.extend([f"### {translated if english else category} ({len(group)})", "",
                      "| Skill | Description |" if english else "| 技能 | 说明 |", "|---|---|"])
        for skill in group:
            title = table_cell(skill["title" if english else "title_zh"])
            desc = table_cell(skill["description" if english else "description_zh"])
            lines.append(f"| [{title}]({skill['path']}/SKILL.md) | {desc} |")
        lines.append("")
    return "\n\n" + "\n".join(lines) + "\n"


def generated(root=ROOT, errors=None):
    skills = cards(root)
    catalog = {"name": "agent-skills-cn", "version": VERSION, "skill_count": len(skills),
               "categories": CATEGORIES, "category_aliases": category_aliases(skills), "skills": skills}
    index = build_index(skills, root)
    yield "catalog.json", dump(catalog) + "\n"
    yield "search-index.json", dump(index, compact=True) + "\n"
    payload = {"catalog": catalog, "index": index, "profiles": read_json(root / "profiles.json")}
    # Prevent workflow text from terminating the inert script element.
    data = dump(payload, compact=True).replace("<", r"\u003c")
    block = f'\n<script type="application/json" id="skill-data">{data}</script>\n'
    for filename in ("README.md", "README.en.md", "docs/index.html"):
        try:
            original = (root / filename).read_bytes().decode("utf-8")
            if filename == "docs/index.html":
                yield filename, replace_block(original, "SKILL DATA", block)
            else:
                counted = replace_block(original, "SKILL COUNT", str(len(skills)))
                table = readme_index(skills, ".en." in filename)
                yield filename, replace_block(counted, "SKILL INDEX", table)
        except (OSError, ValueError) as exc:
            if errors is None:
                raise ValueError(f"{filename}: {exc}") from exc
            errors.append(f"{filename}: {exc}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="list stale outputs without writing")
    args = parser.parse_args(argv)
    try:
        errors = []
        outputs = dict(generated(errors=errors))
        for message in errors:
            print(f"cannot generate {message}", file=sys.stderr)
        if errors and not args.check:
            return 1
        stale = []
        for name, text in outputs.items():
            path = ROOT / name
            data = text.encode("utf-8")
            if path.is_file() and path.read_bytes() == data:
                continue
            stale.append(name)
            if not args.check:
                path.write_bytes(data)
            print(("stale: " if args.check else "wrote: ") + name)
        return int(args.check and bool(stale or errors))
    except (OSError, ValueError, KeyError) as exc:
        print(f"build_catalog: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
