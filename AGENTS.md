# AGENTS.md

Guidance for AI coding agents (Codex, Claude Code, Muse and similar)
working in this repository.

## What this repository is

A collection of portable agent skills for Chinese-speaking users. Each skill
is a directory under `skills/` containing `SKILL.md` (the workflow) and
`skill.yaml` (name, title, description, category). `catalog.json` aggregates
every skill card; `tools/skillctl.py` lists, searches and installs skills;
`tools/validate_skills.py` checks structural consistency.

## Rules for changes

- One skill per directory; `skill.yaml` `name` must match the directory name.
- Adding or renaming a skill requires updating the README index table,
  `README.en.md`, and `catalog.json` in the same change.
- Methods adapted from public projects keep their source link in the skill
  and an entry in `ATTRIBUTION.md`. Do not present upstream work as original.
- Never commit secrets, personal data, or third-party assets without a
  redistribution license. No pirated resources, cracks, cheats or
  verification-bypass instructions.
- Keep skills as executable workflows: trigger, inputs, numbered steps,
  verification checks, and the exact deliverable shape.

## Verify before committing

```bash
python3 tools/validate_skills.py
python3 -m unittest discover -s tests
```

Both must pass. CI runs the same commands on every push and pull request.
Update `CHANGELOG.md` (Unreleased) for user-visible changes.
