# Troubleshooting

**`skillctl.py` says a skill is unknown.** Run
`python3 tools/skillctl.py list` and copy the exact name; names use
underscores, not hyphens.

**Install refuses because the destination exists.** That is the overwrite
protection. Use `update` to refresh an installed skill, or pass `--force` to
`install` when you really mean to replace it.

**The validator reports a skill missing from a README.** Every skill must be
listed in both `README.md` and `README.en.md`; run `python3 tools/build_catalog.py` to regenerate the index and then re-run
`python3 tools/validate_skills.py`.

**Generated files are stale.** Run `python3 tools/build_catalog.py` and
`python3 tools/quality_report.py`. Keep the generated markers intact. Use
`python3 tools/build_catalog.py --check` to list remaining stale assets.

**A rollback refuses to replace local changes.** Move the changed directory
to a safe location outside the managed skill before restoring. The previous
directory is in `.skillctl-backups` under the target. Use `status --json`
with the same `--to` directory to find its backup ID.

**A skill's steps mention tools my agent does not have.** Keep the workflow
and substitute the equivalent tool in your environment (search, browser, file
editing). The checks and deliverable shape are the portable part.

**CI fails but local checks pass.** Compare Python versions first, then read
the failing step name in the Actions run; the validator prints every problem
it found, one per line.
