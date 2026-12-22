# Game Shader Cache and VRAM Tuning

Separate three problems that all feel like "stutter": shader compilation
(first time a new effect, area or material appears), VRAM exhaustion
(texture streaming thrash, sudden drops when turning the camera), and
plain GPU/CPU saturation. Each has a different fix, and clearing caches
for the wrong one just makes the next session compile everything again.

## When to use

A PC game hitches when entering new areas or firing new effects, got
worse right after a GPU driver or game update, shows VRAM warnings, or
drops frames when the camera turns quickly — especially on 8 GB cards at
1440p or above, with ray tracing or high-resolution texture packs.

## Inputs to collect first

- GPU model and VRAM size, driver version, and whether the driver or the
  game changed since the game last ran smoothly
- Resolution, upscaling mode and quality, frame generation on/off, ray
  tracing settings, texture quality, and any texture mod or HD pack
- Where the hitches happen: first visit to an area only, every session,
  or continuously; and whether they repeat on the same route
- Frame-time graph if available (overlay 1% lows), VRAM usage reading,
  and storage type the game is installed on

## Workflow

1. **Measure before changing anything.** Run a repeatable 2-3 minute
   route through a busy area twice. Record average FPS, 1% low, peak
   VRAM, and whether the second run is smoother than the first.
   Compilation stutter shrinks on the repeat; VRAM thrash does not.
2. **Classify from the evidence.**
   - Smooth on repeat, hitches only on new content: shader compilation.
     The fix is letting compilation finish, not lowering quality.
   - VRAM pinned near capacity, drops on camera turns, textures pop in
     late or stay blurry: VRAM pressure. The fix is a texture/RT budget.
   - GPU or one CPU core pinned at 100% with even frame times: plain
     saturation; hand off to general graphics tuning instead.
3. **Let pre-compilation finish.** If the game offers a shader
   pre-compile step on first launch or in settings, run it to completion
   before judging performance, and do not alt-tab away mid-compile on
   engines that pause it. After a driver update, expect one recompilation
   pass; judge only the second session.
4. **Rebuild a stale cache only when it is actually stale.** Symptoms
   that justify it: hitches that never improve across sessions after a
   driver change, graphical corruption on specific materials, or crashes
   that began with the driver update. Close the game, note the cache
   location and size first (game folder, driver cache directory, or the
   platform shader cache), rename rather than delete where practical so
   the step is reversible, then relaunch and let it rebuild fully.
   Never clear caches as a routine "optimization" — a warm cache is the
   fast state.
5. **Budget VRAM explicitly.** Target peak usage at or below roughly
   85-90% of physical VRAM, leaving headroom for frame generation and
   background apps. Spend in this order of visual return per gigabyte:
   resolution/upscaling quality first, then texture quality (usually the
   largest single consumer), then ray-tracing resolution and reflection
   quality, then shadow maps. On 8 GB at 1440p, high textures plus ray
   tracing plus frame generation often exceed the budget together even
   when each is fine alone; drop one tier of textures before touching
   upscaling quality.
6. **Check the quiet consumers.** Browser hardware acceleration, capture
   software, overlays and a second monitor's wallpaper engine all hold
   VRAM. Close or disable them during the test route and note the
   difference; do not tune the game around a leak that is not the game.
7. **Change one variable per test.** Re-run the same route after each
   change and keep a small table: setting changed, avg FPS, 1% low,
   peak VRAM, hitch count on first vs second run. Revert changes that
   do not move the 1% low; average FPS alone hides stutter.
8. **Verify across a cold start.** Restart the game (and once, the PC)
   and repeat the route. The fix counts only if the first cold run is
   clean or compiles once and stays clean, with VRAM headroom intact.

## Pitfalls

- Judging performance during the first session after a driver update —
  that session is paying the recompilation cost for every later one.
- Deleting every cache folder found online; some hold downloaded
  pre-compiled shaders that take far longer to regenerate locally.
- Raising the driver shader-cache size limit without checking disk
  space, or pointing caches at a nearly full drive.
- Treating a VRAM warning as a target to fill: games reserve
  speculatively, so compare measured peak and frame times, not the
  menu's estimate alone.
- Copying settings from a card with more VRAM; the same preset is a
  different budget on 8 GB vs 16 GB.

## Deliverable

A short report: the classification (compilation, VRAM, or saturation)
with the measurements behind it, each change made in order with its
before/after 1% low and peak VRAM, the final settings table, and what
to expect after the next driver update (one recompilation session).

## Checks

- Repeat-route measurements taken before any change; first vs second run compared
- Cache rebuilt only with a stated symptom, location and size noted, reversible where practical
- Peak VRAM at or below ~85-90% of physical capacity with frame generation accounted for
- One variable changed per test; decisions based on 1% lows, not average FPS alone
- Cold-start verification run clean; no pirated assets, cracks or cheat tools involved
