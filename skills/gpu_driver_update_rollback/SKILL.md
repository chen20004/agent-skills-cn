# GPU Driver Update and Rollback

A new GPU driver is a change to a working system, not a free
upgrade. It can fix a named game crash, add support for a new
title, or quietly regress frame times, break an overlay, reset
per-game profiles, or force a full shader-cache rebuild that
looks like stutter for the first sessions. The stable version
already installed is an asset: this skill decides whether an
update earns its risk, records the way back before touching
anything, and judges the result with the same test scene before
and after — never by the version number being newer.

## When to use

A driver update prompt, a game demanding a minimum driver
version, crashes or visual bugs a release note claims to fix,
frame-rate or stability changes right after an update, or
choosing between the latest driver and a known-stable older one
for a machine that must keep working. For stutter with no driver
change involved, use the shader-cache and benchmarking skills;
for heat-related throttling, use thermal tuning; a driver does
not fix either.

## Inputs to collect first

- GPU model, current driver version and date, operating system
  build, and whether the current setup is actually broken or
  merely old — "old but stable" is a valid end state
- The concrete reason to update: the exact game, crash, feature
  or security fix named in the official release notes, not
  "performance improvements" in general
- The test scene that will judge the result: one repeatable
  route or benchmark in the affected game, with current frame
  time / 1% low, crash behaviour and settings recorded
- Per-game profiles, custom resolutions, colour settings and
  overlay/recording tools in use, since a clean install resets
  some of them
- Where the previous driver installer can be obtained again from
  the vendor's official archive, confirmed before updating —
  a rollback plan that depends on finding an old installer
  afterwards is not a plan

## Workflow

1. **Write the decision before downloading.** State the problem
   the update must solve and the result that counts as success
   (crash gone, 1% low not worse, feature working). If no named
   problem exists and the machine is stable, the default answer
   is to stay on the current version and revisit when a game or
   security fix requires it. Record this so "newer" alone never
   reopens the question.
2. **Capture the working state.** Note the exact current driver
   version, export or screenshot per-game profiles and display
   settings, and keep the current version's official installer
   on disk. A system restore point is a useful extra layer, but
   it is not a substitute for the installer: restore points can
   be absent, disabled or pruned.
3. **Get the driver only from the vendor.** Download from the
   GPU vendor's official site (or the laptop maker's support
   page for switchable-graphics laptops, where generic drivers
   can break panel/brightness controls). Check the release notes
   for known issues mentioning your GPU generation, your games,
   or your display setup before installing — a listed known
   issue that matches your setup is a reason to wait for the
   next version.
4. **Choose the install type deliberately.** A normal in-place
   upgrade preserves profiles and is the first choice for a
   routine version bump. Reserve the installer's clean-install
   option (or a dedicated removal tool in safe mode) for
   corrupted installs, switching GPU brands, or symptoms that
   survive an in-place upgrade — and only after step 2, because
   clean installs discard profiles and rebuild caches. Never
   stack a second fix (new settings, mods, overclock) into the
   same change.
5. **Expect the shader-cache rebuild.** After a driver change,
   many games recompile shaders on first launch; judge nothing
   until the test scene has run once fully (menu idle, one full
   route) and caches are warm. First-session stutter after an
   update is usually compilation, not regression — and real
   regressions hide behind the same excuse, which is why step 6
   uses numbers.
6. **Verify with the same scene, same settings.** Re-run the
   recorded route at identical settings and compare frame time
   / 1% low and crash behaviour against the pre-update numbers,
   at least two runs each side where feasible. Also re-check
   the things updates silently reset: refresh rate, colour
   depth/format, per-game profiles, overlay and recording
   function, and multi-monitor arrangement.
7. **Keep or roll back on the written criteria.** Keep the new
   driver only if the named problem improved and nothing else
   regressed beyond noise. Otherwise roll back with the saved
   installer (in-place downgrade first; clean install only if
   the downgrade misbehaves), re-apply exported profiles, warm
   the shader cache again, and re-run the test scene to confirm
   the old numbers return. Record the version pair and verdict
   so the same update is not retried blindly next month.
8. **Pin the stable version.** Once a version is proven on this
   machine, note it as the known-good baseline, keep its
   installer, and turn off automatic driver replacement where
   the OS offers that choice, so an unattended update cannot
   undo a deliberate decision. Revisit only for a named game
   requirement, a security fix, or new hardware.

## Pitfalls

- Updating because a prompt appeared, with no named problem and
  no record of the version that worked.
- Judging the new driver during shader recompilation, or
  excusing a real regression as "cache warming" without numbers.
- Clean-installing by default and losing per-game profiles,
  then blaming the driver for settings that were reset.
- Downloading drivers from aggregator sites or "driver updater"
  utilities instead of the vendor; modified or bundled packages
  are a common source of unrelated breakage.
- Changing driver, game settings and mods in one step, leaving
  no way to attribute the result.
- Rolling back repeatedly between two versions chasing noise;
  two measured runs per side, then decide and pin.
- Assuming the newest driver is the most stable for older GPUs;
  vendors optimise and test newest titles first, and a
  known-good older version is often the right long-term choice.

## Deliverable

A one-page driver decision note: current and candidate versions,
the named problem and success criteria written before the
update, where the rollback installer is stored, install type
chosen and why, before/after numbers from the same warmed-up
test scene, settings found reset and restored, and the verdict —
kept, rolled back, or deliberately staying — with the pinned
known-good version for next time.

## Checks

- Named problem and success criteria written before downloading; "newer" alone not accepted as a reason
- Current version, profiles and the official rollback installer secured before installing
- Driver obtained from the vendor (or laptop maker) and release-note known issues checked against this setup
- Install type chosen deliberately; clean install only with profiles exported
- Judged on the same warmed-up scene with before/after numbers, not first-launch shader compilation
- Reset settings (refresh rate, colour, profiles, overlay) re-checked after the change
- Verdict recorded and known-good version pinned; no unofficial driver packages or bypass tooling involved
