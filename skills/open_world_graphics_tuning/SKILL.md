# Open World Graphics Tuning

Tune an open-world PC game (GTA-style city, countryside and traffic scenes)
for a stable frame rate at the player's resolution, by budgeting VRAM and
changing one setting group at a time against a repeatable test route.

## When to use

The user wants higher or steadier FPS, less stutter when driving fast, or a
settings profile for a specific GPU and monitor (for example 1440p on a
mid-range card, or 1080p on a laptop GPU).

## Inputs to collect

- GPU model and VRAM, CPU, RAM, storage type (SSD or HDD)
- Monitor resolution and refresh rate; target FPS and whether ray tracing matters
- Current settings screenshot or config, and where it stutters (city centre,
  high-speed driving, night rain, dense traffic)
- Upscaler in use (DLSS, FSR, XeSS) and frame generation on or off

## Workflow

1. **Fix a test route first.** Pick one repeatable 60-second drive through the
   densest area. Every change is judged on this route, not on menu FPS.
2. **Budget VRAM before quality.** Texture quality and ray tracing consume
   VRAM first; exceeding it causes the worst stutter. Keep headroom of at
   least 1 GB under the card's capacity at the chosen resolution.
3. **Set the upscaler tier by resolution.** At 1440p start from Quality, at
   1080p from Balanced only if needed; prefer native or DLAA when the GPU
   allows. Frame generation multiplies displayed frames but not responsiveness:
   enable it only when base FPS is already smooth, and pair it with the
   vendor's low-latency mode.
4. **Turn down the open-world cost drivers in order:** population density and
   variety, distance scaling, shadow quality and distance, reflection
   quality, then grass and water detail. These scale with scene density and
   explain city-versus-countryside FPS gaps.
5. **Ray tracing last.** Enable one ray-traced effect at a time (reflections,
   then shadows, then global illumination) and re-run the route. On laptop
   GPUs, ray reconstruction style denoisers usually cost more than they save.
6. **Record the profile.** Save the final settings as a named profile with the
   route result (average and 1% low FPS), so a driver or game update can be
   diffed against it instead of re-tuned from memory.

## Checks

- One setting group changed per route run; results written down
- VRAM headroom verified in the densest scene, not the spawn point
- Frame generation judged by input feel and 1% lows, not headline FPS
- No setting recommended that the stated GPU cannot sustain at that resolution

## Deliverable

A settings table (setting, value, why), the test-route result, and the two
settings to lower first if a future update costs performance.
