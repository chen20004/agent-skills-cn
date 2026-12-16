# Troubleshooting

**`skillctl.py` says a skill is unknown.** Run
`python3 tools/skillctl.py list` and copy the exact name; names use
underscores, not hyphens.

**Install refuses because the destination exists.** That is the overwrite
protection. Use `update` to refresh an installed skill, or pass `--force` to
`install` when you really mean to replace it.

**The validator reports a skill missing from a README.** Every skill must be
listed in both `README.md` and `README.en.md`; add the index row and re-run
`python3 tools/validate_skills.py`.

**A skill's steps mention tools my agent does not have.** Keep the workflow
and substitute the equivalent tool in your environment (search, browser, file
editing). The checks and deliverable shape are the portable part.

**CI fails but local checks pass.** Compare Python versions first, then read
the failing step name in the Actions run; the validator prints every problem
it found, one per line.
