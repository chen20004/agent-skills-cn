# Game Performance Benchmarking

Most "this setting doubled my FPS" claims fail for one boring reason:
the two runs were not the same test. Different area, different weather,
first-run shader compilation, a hotter GPU, frame generation quietly
toggled. This skill is the measurement protocol that makes a before /
after comparison mean something, whether the question is a driver
update, a new launcher build, a settings change or an upgrade decision.

## When to use

Comparing two drivers, launchers, mod loadouts, graphics presets or
pieces of hardware; checking whether an update actually helped or hurt;
deciding if an upgrade is worth it for one specific game; or producing
numbers someone else can reproduce. For fixing stutter itself, classify
the cause first (shader cache, VRAM, saturation) and use this protocol
to verify the fix.

## Inputs to collect first

- The exact question and the two (or more) configurations to compare,
  differing in one variable wherever possible
- Hardware: CPU, GPU and VRAM, RAM size and speed, storage the game
  sits on; driver version and game build for each side
- Full settings export or screenshots: resolution, upscaling mode and
  quality, frame generation, ray tracing, texture quality, VSync and
  frame caps, display refresh rate
- A save point or spawn that starts the test route in the same state
  every time, and the capture tool available (overlay, CapFrameX-style
  frame-time logger, or the game's built-in benchmark)

## Workflow

1. **Freeze the test scene.** Pick a 60-180 second route through a
   representative busy area — not the menu, not an empty field — with
   fixed start and end points, the same time of day and weather if the
   game allows setting them, and no random encounters you cannot
   repeat. Write the route down so a later session can rerun it.
2. **Warm up before measuring.** Run the route once unrecorded after
   every launch, driver change or settings change. The first run pays
   shader compilation and asset streaming costs that no later run
   pays; including it punishes whichever configuration ran first.
3. **Record frame times, not just average FPS.** Capture per-frame
   times and report average FPS, 1% low and 0.1% low (or the
   equivalent frame-time percentiles), plus peak VRAM and GPU/CPU
   temperature at the end of the run. Average FPS hides stutter; the
   1% low is where smoothness lives.
4. **Repeat each configuration at least three times.** Report the
   median run, and note the spread. If run-to-run spread is larger
   than the difference between configurations, the honest result is
   "no measurable difference" — lengthen the route or remove noise
   sources instead of picking the best run.
5. **Change one variable per comparison.** Driver A vs B at identical
   settings; preset X vs Y on the same driver. If two things must
   change together (a launcher that forces its own renderer), say so
   and treat the pair as one configuration, not two conclusions.
6. **Control the environment.** Same background apps closed, same
   power plan, laptop plugged in, GPU allowed to reach steady-state
   temperature before the recorded runs (a cold first run boosts
   higher than minute twenty). Note ambient changes that matter, such
   as a capture program running during only one side.
7. **State frame generation and upscaling explicitly.** Generated
   frames raise the FPS counter without lowering input latency the
   same way; never compare a frame-generation run against a native
   run as if they were the same metric. Record render resolution
   alongside output resolution for every upscaled run.
8. **Decide against a threshold set in advance.** Before running,
   write what difference would change the decision (for example,
   "keep the new driver unless 1% low drops more than 5%"). This
   stops a 1% wobble from being narrated as a win or a disaster.

## Pitfalls

- Comparing a built-in benchmark score against open-world gameplay;
  canned benchmarks rarely include streaming, AI or physics load.
- Judging by the FPS counter in a screenshot or a single overlay
  glance instead of a captured frame-time series.
- Testing right after a driver install without the warm-up run, then
  blaming the driver for compilation stutter.
- Letting VSync or a frame cap clamp one side of the comparison.
- Cherry-picking the best of many runs for the preferred side and the
  median for the other.
- Copying someone else's numbers from a different GPU, resolution or
  game build as if they were your baseline.

## Deliverable

A comparison table with one row per configuration: the single variable
changed, median average FPS, 1% and 0.1% lows, peak VRAM, end-of-run
temperatures, run count and spread — plus the route description,
settings, driver and game build, the pre-set decision threshold, and
the verdict that follows from it, including "no measurable difference"
when that is what the data says.

## Checks

- Same route, start state, settings and environment on both sides; warm-up run excluded from results
- Frame times captured; verdict based on 1% low and spread, not average FPS or a single run
- At least three recorded runs per configuration, median reported
- Frame generation, upscaling and render resolution stated for every run
- Decision threshold written before measuring; no pirated assets, cracks or cheat tools involved
