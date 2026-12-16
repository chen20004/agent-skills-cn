# Example: game_mod_troubleshooting

**Request:** "游戏玩五分钟就闪退，报错 GPU device removed，怎么办？"

**What the skill produces**

1. Reads the newest crash log first and names the first real error, not the
   last line: a device-removed code points at GPU resource limits, not files.
2. Checks the usual limits in order: shader cache size, VRAM headroom at the
   chosen resolution, frame generation paired with low-latency settings.
3. Backs up every config it edits to a dated `.bak` sibling, changes one
   variable, and asks the user to re-run the same scene.
4. Reports root cause with log evidence, exact files changed, backup paths,
   and what is still unconfirmed until the user tests it.

**Deliverable shape:** root-cause note, change list with backups, test steps,
remaining risks.
