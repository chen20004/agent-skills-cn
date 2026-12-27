#!/usr/bin/env python3
"""Browse, search, recommend and manage local Agent Skills CN workflows."""
import argparse
import sys

if __package__:
    from .skill_data import ROOT, category_aliases, dump, read_json
    from .skill_packages import Store, export_skills
    from .skill_search import plan, rank
else:
    from skill_data import ROOT, category_aliases, dump, read_json
    from skill_packages import Store, export_skills
    from skill_search import plan, rank


def load_catalog(root=ROOT):
    return read_json(root / "catalog.json")["skills"]


def find(skills, name):
    return next((s for s in skills if s["name"] == name), None)


def cmd_list(skills, args):
    category = getattr(args, "category", None)
    if category:
        skills = [s for s in skills if category.lower() in
                  (s["category"].lower(), s.get("legacy_category", "").lower())]
    for s in skills:
        print(f"{s['name']:<38} {s['title']}  {s['title_zh']}")
    print(f"\n{len(skills)} skills")
    return 0


def cmd_categories(skills, _args):
    counts = {}
    for s in skills:
        counts[s["category"]] = counts.get(s["category"], 0) + 1
    for category in sorted(counts):
        print(f"{category:<24} {counts[category]}")
    print(f"\n{len(counts)} categories, {len(skills)} skills")
    return 0


def cmd_show(skills, args):
    skill = find(skills, args.name)
    if not skill:
        print(f"unknown skill: {args.name}", file=sys.stderr)
        return 1
    for key, value in skill.items():
        print(f"{key}: {', '.join(value) if isinstance(value, list) else value}")
    return 0


def query_text(args):
    return args.query if isinstance(args.query, str) else " ".join(args.query)


def cmd_search(skills, args, root=ROOT):
    hits = rank(read_json(root / "search-index.json"), skills, query_text(args),
                category=getattr(args, "category", None), tag=getattr(args, "tag", None),
                aliases=category_aliases(skills), require_all=True)
    shown = hits[:getattr(args, "limit", None)]
    if getattr(args, "json", False):
        print(dump(shown))
    else:
        for s in shown:
            print(f"{s['score']:>10.6f}  {s['name']}  {s['title_zh']}\n            {s['description_zh']}")
        print(f"\n显示 {len(shown)} / {len(hits)} 条")
    return 0 if hits else 1


def cmd_recommend(skills, args, root=ROOT):
    query = query_text(args).strip()
    ranked = rank(read_json(root / "search-index.json"), skills, query) if query else []
    # Avoid filling a short, specific plan with weak one-term matches.
    direct = [s for s in ranked[:args.limit] if s["score"] >= ranked[0]["score"] * 0.25]
    result = plan(skills, direct)
    if args.json:
        print(dump(result))
    elif direct:
        for i, step in enumerate(result["steps"], 1):
            print(f"{i}. {step['title_zh']} ({step['name']}) · {step['minutes']} 分钟")
            print(f"   {step['reason']}")
        print(f"预计总耗时 {result['total_minutes']} 分钟")
    else:
        print("没有匹配的技能，请补充任务名称或关键词。")
    return 0 if direct else 1


def run_action(action, *args, **kwargs):
    try:
        action(*args, **kwargs)
    except (ValueError, OSError, KeyError) as exc:
        print(f"skillctl: {exc}", file=sys.stderr)
        return 1
    return 0


def profiles(root):
    return read_json(root / "profiles.json")


def get_profile(root, name):
    for profile in profiles(root):
        if name in (profile["id"], profile["title_zh"]):
            return profile
    raise ValueError(f"unknown profile: {name}")


def cmd_profile(skills, args, root=ROOT):
    if args.action == "list":
        for p in profiles(root):
            print(f"{p['id']:<14} {p['title_zh']} ({len(p['skills'])})  {p['description_zh']}")
    else:
        profile = get_profile(root, args.name)
        if args.action == "install":
            return run_action(Store(root, args.to, skills).install, profile["skills"], force=args.force)
        print(f"{profile['title_zh']}  {profile['description_zh']}")
        for i, name in enumerate(profile["skills"], 1):
            s = find(skills, name)
            if not s:
                raise ValueError(f"unknown skill: {name}")
            print(f"{i}. {s['title_zh']}  {name} · {s['minutes']} 分钟")
    return 0


def cmd_install(skills, args, root=ROOT):
    def install():
        package = getattr(args, "profile", None)
        if package and args.name:
            raise ValueError("specify a skill or a profile, not both")
        if package:
            names = get_profile(root, package)["skills"]
        elif args.name and find(skills, args.name):
            names = [args.name]
        elif args.name:
            try:
                names = get_profile(root, args.name)["skills"]
            except ValueError as exc:
                raise ValueError(f"unknown skill: {args.name}") from exc
        else:
            raise ValueError("specify a skill name or --profile")
        Store(root, args.to, skills).install(names, force=args.force)

    return run_action(install)


def cmd_update(skills, args, root=ROOT):
    def update():
        Store(root, args.to, skills).install([args.name], update=True)

    return run_action(update)


def cmd_manage(skills, args, root=ROOT):
    store = Store(root, args.to, skills)
    if args.cmd == "rollback":
        store.rollback(args.name)
    elif args.cmd == "uninstall":
        store.uninstall(args.name, args.force)
    else:
        names = [args.name] if args.name else sorted(store.records)
        rows = [store.status(name) for name in names]
        if args.json:
            print(dump(rows))
        else:
            if not rows:
                print("当前目录没有已登记的技能。")
            for row in rows:
                print(f"{row['name']:<38} {row['label']}  {row['source_version']}")
    return 0


def cmd_export(skills, args, root=ROOT):
    fmt = "claude" if args.format == "claude-code" else args.format
    export_skills(root, args.to, skills, args.names, fmt)
    return 0


def positive(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return number


def parser_for_cli():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    listing = sub.add_parser("list")
    listing.add_argument("--category")
    listing.set_defaults(handler=cmd_list)
    sub.add_parser("categories").set_defaults(handler=cmd_categories)
    show = sub.add_parser("show")
    show.add_argument("name")
    show.set_defaults(handler=cmd_show)
    search = sub.add_parser("search", help="按关键词、旧分类名或筛选条件检索")
    search.add_argument("query", nargs="*")
    search.add_argument("--category")
    search.add_argument("--tag")
    search.add_argument("--limit", type=positive)
    search.add_argument("--json", action="store_true")
    search.set_defaults(handler=cmd_search)
    recommend = sub.add_parser("recommend", help="按目标推荐技能，自动补齐前置")
    recommend.add_argument("query", nargs="+")
    recommend.add_argument("--limit", type=positive, default=4, help="直接命中的技能上限，默认 4")
    recommend.add_argument("--json", action="store_true")
    recommend.set_defaults(handler=cmd_recommend)
    profile = sub.add_parser("profile", help="浏览或安装场景包")
    actions = profile.add_subparsers(dest="action", required=True)
    actions.add_parser("list")
    actions.add_parser("show").add_argument("name")
    package = actions.add_parser("install")
    package.add_argument("name")
    package.add_argument("--to", required=True)
    package.add_argument("--force", action="store_true")
    profile.set_defaults(handler=cmd_profile)

    for name, handler in (("install", cmd_install), ("update", cmd_update), ("status", cmd_manage),
                          ("rollback", cmd_manage), ("uninstall", cmd_manage)):
        cmd = sub.add_parser(name)
        if name == "install":
            selection = cmd.add_mutually_exclusive_group(required=True)
            selection.add_argument("name", nargs="?")
            selection.add_argument("--profile", help="场景包 ID 或中文名")
        elif name == "status":
            cmd.add_argument("name", nargs="?")
        else:
            cmd.add_argument("name")
        cmd.add_argument("--to", required=True, help="target skills directory")
        if name in ("install", "uninstall"):
            cmd.add_argument("--force", action="store_true")
        if name == "status":
            cmd.add_argument("--json", action="store_true")
        cmd.set_defaults(handler=handler)
    export = sub.add_parser("export", help="导出为 Codex、Claude Code 或 Cursor 格式")
    export.add_argument("names", nargs="+")
    export.add_argument("--format", choices=("all", "codex", "claude", "claude-code", "cursor"),
                        default="all", type=str.lower)
    export.add_argument("--to", required=True, help="output directory")
    export.set_defaults(handler=cmd_export)
    return parser


def main(argv=None):
    args = parser_for_cli().parse_args(argv)
    if args.cmd == "search" and not (query_text(args).strip() or args.category or args.tag):
        print("请指定关键词、--category 或 --tag", file=sys.stderr)
        return 2
    try:
        return args.handler(load_catalog(), args)
    except (OSError, ValueError, KeyError) as exc:
        print(f"skillctl: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    sys.exit(main())
