# Game Save Backup and Migration

Back up, move and restore PC game saves without losing progress, by locating
every save location a game uses, copying with checksums, and verifying the
restore in game before deleting anything.

## When to use

The user is switching PCs, reinstalling Windows or the game, trying a mod that
might corrupt a save, or importing a completed-game save.

## Inputs to collect

- Game name and platform (Steam, Epic, standalone launcher, emulator)
- Current progress worth keeping and the destination machine or folder
- Whether cloud saves are on, and which copy is newest

## Workflow

1. **Find every save location.** Check the game's install folder, Documents,
   AppData (Local and Roaming), Saved Games, and the platform's userdata
   folder. Mods and launchers often keep a second copy; back up both.
2. **Copy, never move.** Copy the whole save folder to a dated backup named
   with the game and date. Compute a checksum or at least record file count
   and total size for each folder.
3. **Resolve cloud conflicts before restoring.** If cloud sync is on, decide
   which copy wins and pause sync during the restore so an older cloud copy
   cannot overwrite the restored save on first launch.
4. **Restore into a clean slot.** Place imported saves in an empty slot or a
   new profile first; never overwrite the only progress save to test an import.
   Match the folder naming and slot numbering the game expects exactly.
5. **Verify in game.** Launch, load the save, check progress markers (money,
   unlocks, story percentage), then save once in game so the game rewrites
   its own metadata.
6. **Keep two generations.** Retain the pre-restore backup until the new save
   has survived several sessions; only then archive or delete the oldest.

## Checks

- File count and size match between source and backup
- Cloud sync state decided and documented before first launch
- Original progress save untouched until the import is verified
- Backup path and date reported to the user in plain text

## Deliverable

A short report: save locations found, backup paths with sizes, restore steps
taken, and the in-game verification result.
