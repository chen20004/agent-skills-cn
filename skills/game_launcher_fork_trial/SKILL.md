# Game Launcher Fork Trial

A community fork, a successor launcher, or a big renderer rewrite
can look like a free upgrade and still cost a working install: it
may need a fresh folder, rebuild tens of gigabytes of shader or
texture cache, change save format, or have been tested only on one
graphics card. The safe unit of work is not "install the newest";
it is a reversible trial next to a pinned known-good version, with
a decision made from evidence on the user's own hardware.

## When to use

The user asks whether to switch to a fork or successor of a game
launcher or mod loader, whether a same-day release is worth trying,
or how to update a working modded install without losing it. Also
use it when an upstream project is discontinued and several
successors claim the mantle, or when a release note promises large
performance gains that would require a cache rebuild.

## Inputs to collect first

- The known-good baseline: exact version, install folder, whether
  it launches today, and where saves, bindings and settings live.
  A version the user merely remembers installing is not a baseline
  until the program itself shows it.
- The candidate: project, version, release date, and where the
  download comes from. A reposted pack with no verifiable hash and
  no endorsement from the original project is a stop, not a trial.
- What changed, from the release notes themselves: renderer or
  cache format, save compatibility, required game version, driver
  floor, and whether an overlay upgrade is supported or a fresh
  folder is required.
- Evidence quality: whose hardware was tested, whether reports
  match the user's GPU class and VRAM, and how many days of
  feedback exist. One author's benchmark on a different card is a
  claim, not a result for this machine.
- The cost of trying: download size, first-run cache or texture
  bake size and time, disk headroom, and whether the trial can run
  without touching the known-good folder at all.

## Workflow

1. **Pin the known-good version first.** Record its version and
   folder, keep its installer archive, and back up saves, bindings
   and settings with a copy the trial cannot overwrite. If the
   baseline does not launch, fix or re-establish that before
   judging any fork; otherwise every trial failure is ambiguous.
2. **Verify provenance before downloading.** Prefer the project's
   own release page over mirrors and reposts. Check the published
   hash when one exists, and treat "successor" claims without the
   original project's endorsement as unverified. Never download
   packs that bundle pirated game files, cracks, or cheats, and do
   not disable security software to make an unverified binary run.
3. **Rank candidates on fit, not novelty.** A direct continuation
   with merged upstream work and modest changes usually beats a
   rewrite on day one; a renderer rewrite with an experimental
   headline feature off by default is a wait-and-watch candidate
   until reports from similar hardware arrive. State the ranking
   and the reason in one line each, including "stay" as a real
   option with its own merit.
4. **Set a waiting rule for same-day releases.** When the release
   is hours old, the change is large, and no report matches the
   user's hardware, agree a concrete recheck point (a patch
   release or a few days of feedback) instead of trialling on
   launch day. Waiting is a decision with a date, not a shrug.
5. **Trial in a separate folder, never as an overlay, unless the
   release notes explicitly support overlaying.** Copy settings
   only where the format is unchanged; let caches rebuild in the
   trial folder rather than sharing them with the baseline. Keep
   the baseline folder untouched so rollback is "launch the old
   one", not a reinstall.
6. **Test the load-bearing things in order.** First launch and
   version display, then loading an existing save (on a copy),
   then the exact scene or route that was slow or broken before,
   with frame time and VRAM read from the same overlay as the
   baseline measurement. A menu that opens proves almost nothing;
   the comparison scene is the test.
7. **Decide with a written verdict.** Switch, stay, or wait, each
   with the evidence: measured frame time or stability on this
   machine, save compatibility, cache cost paid, and any feature
   lost. If switching, keep the old folder and its archive until
   the new build has survived several normal sessions; deleting
   the fallback on day one converts a trial into a commitment.
8. **Record the state for next time.** Versions, folders, which
   one is the daily driver, where backups live, and the recheck
   date if waiting. The next "should I update?" should start from
   that record, not from re-deriving it.

## Pitfalls

- Overlaying a fork onto the only working install because the
  folder names look similar, then having neither version intact.
- Judging a fork by the author's benchmark on different hardware,
  or by average FPS with no frame-time or VRAM reading.
- Sharing a shader or texture cache between versions that expect
  different formats, and blaming the fork for the resulting
  stutter or corruption.
- Loading the only copy of a save into a build whose save format
  changed, with no backup to return to.
- Treating a discontinued project's dead update server as
  harmless; a launcher that still phones a lapsed domain is a
  reason to block its outbound traffic or stay offline, not to
  keep clicking update.
- Deleting the known-good folder, its archive, or its cache to
  "clean up" before the replacement has proven itself over days.
- Downloading a successor pack from a repost because the official
  channel went offline; absence of an official channel raises the
  verification bar, it does not lower it.

## Checklist

- [ ] Known-good version, folder and launch state verified
- [ ] Saves, bindings and settings backed up outside the trial
- [ ] Candidate provenance and hash checked; reposts rejected
- [ ] Release-note changes read: cache, save format, overlay rule
- [ ] Evidence matched to the user's GPU class, or wait rule set
- [ ] Trial in a separate folder; baseline folder untouched
- [ ] Comparison scene measured the same way as the baseline
- [ ] Verdict written: switch, stay or wait, with evidence and date
- [ ] Old install kept until the new build survives normal use

## Delivery

Report the ranking first (switch, stay, or wait until a named
recheck point), then the evidence for it: provenance check,
hardware-matched reports, trial measurements if run, and the exact
folders and backups involved. If no trial was run, say plainly
what would trigger one, so "wait" does not read as "never".
