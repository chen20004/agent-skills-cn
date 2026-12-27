# AGENTS.md

## Repository contract

Agent Skills CN is an offline catalog, search engine and package manager for Chinese-speaking users. Use Python 3.10+ standard library and plain browser JavaScript. Use UTF-8, LF, `pathlib` and portable relative paths. Do not add network calls to discovery, installation, export, generation or analysis.

## Sources

- Keep one stable lowercase directory per skill. Its name must match `skill.yaml`. Read the workflow before changing its card. Do not rewrite `SKILL.md` to improve a static score.
- `skills/*/skill.yaml` is the only source of skill metadata. Use the double-quoted scalar format in [the authoring guide](docs/authoring-a-skill.md). A skill has one of the categories defined in `tools/skill_data.py`. Preserve existing `legacy_category` values.
- `related` contains optional navigation links. Only `requires` determines execution order. Keep prerequisites acyclic and list them before their dependents in `profiles.json`.
- Keep triggers, inputs, numbered steps, checks, delivery format and boundaries explicit. Credit upstream methods in the workflow and `ATTRIBUTION.md`. Never add credentials, personal data, unlicensed assets, piracy, cheats or verification bypasses.
- The package digest covers relative filenames and bytes of every regular file inside a skill. Keep build debris out of those directories. Preserve user files outside the manifest and keep prior versions recoverable.

## Generated files and maintenance

Edit prose outside the generated regions of the READMEs and site. Leave each marker pair in place. Do not hand-edit `catalog.json`, `search-index.json` or `docs/quality-report.md`. When changing ranking, update both `tools/skill_search.py` and the JavaScript in `docs/index.html`. Both readers use the same postings, length normalization, weights, rounding and tie-break.

From the project root, rebuild before reviewing a change.

```bash
python3 tools/build_catalog.py
python3 tools/quality_report.py
python3 tools/validate_skills.py
python3 tools/build_catalog.py --check
```

Include the regenerated assets with their sources. Record visible changes in `CHANGELOG.md` under Unreleased. CI validates the structure, checks generated discovery files and runs the existing unit suite. See [getting started](docs/getting-started.md) for usage and [FAQ](docs/faq.md) for compatibility and recovery.
