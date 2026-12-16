# PC Thermal Tuning

Bring a hot gaming PC or laptop back under control by measuring temperatures
under a repeatable load first, then changing fan curves, voltage and airflow
one step at a time.

## When to use

The user reports CPU or GPU temperatures in the 90s, clock speeds dropping
mid-game, loud fans, or a laptop that throttles after a few minutes.

## Inputs to collect

- CPU, GPU, cooler type, case or laptop model
- Temperatures and clock speeds at idle and after 10 minutes of gaming
- Ambient temperature, dust state, and when thermal paste was last changed

## Workflow

1. **Measure a baseline.** Log CPU/GPU temperature, clock and power during a
   fixed 10-minute load (same game scene or benchmark). Note whether clocks
   actually drop; high temperature without throttling is a noise problem,
   not a performance one.
2. **Free fixes first.** Clean dust filters and heatsinks, confirm every fan
   spins and points the right way, lift a laptop's rear or use a stand, and
   move the case away from walls and heaters.
3. **Fan curves.** Set a curve that ramps before the throttle point instead
   of reacting after it; keep a small hysteresis so fans do not oscillate.
4. **Undervolt before overclocking.** Lower CPU/GPU voltage in small steps,
   re-running the same load each time; stop at the first instability and
   back off one step. Record the stable offset.
5. **Power limits as the last lever.** A modest GPU power limit or CPU
   long-duration limit often costs 2-3% performance for 8-10 degrees.
6. **Re-measure and compare.** Same load, same duration: report temperature,
   clock and noise change against the baseline, not against memory.

## Checks

- Baseline and final numbers from the same repeatable load
- One change per test run, stable settings written down
- No voltage or limit change left untested under load

## Deliverable

Baseline versus final table, the settings changed with exact values, and the
next step if temperatures are still out of range (repaste, cooler upgrade).
