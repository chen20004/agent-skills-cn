# Game Network Latency Triage

"Lag" is four different problems wearing one name: the local link
(Wi-Fi, powerline, a saturated uplink), the path to the server
(ISP routing, congestion at peak hours), the server or match itself
(wrong region, overloaded instance), and plain frame-rate stutter
that only feels like network delay. Each has a different fix, and
the usual guesses — changing DNS, buying an accelerator, tweaking
MTU — only help one of them, sometimes none. This skill measures
first, names the layer, then changes one thing at a time.

## When to use

Online games with high or spiking ping, rubber-banding, hit
registration that feels late, disconnects, or voice chat breaking
up while the frame rate looks fine. Also before paying for a game
accelerator/VPN or a faster broadband plan, to check whether either
can plausibly help. For single-player stutter or low FPS, use the
graphics, shader-cache and benchmarking skills instead; for mod or
launcher crashes, use mod troubleshooting.

## Inputs to collect first

- Game, platform, server region actually selected (not just the
  account region), and whether the symptom is constant, periodic
  (every N seconds), peak-hour only, or tied to specific matches
- Connection type: wired Ethernet, Wi-Fi band and signal, powerline
  or mesh hop; who else shares the connection and what runs in the
  background (cloud sync, downloads, streams)
- In-game network overlay values if the game offers them: ping,
  jitter, packet loss, tick/update rate, and the frame rate at the
  same moment, so network and rendering problems can be separated
- Router model and whether the PC/console sits behind double NAT
  (ISP modem-router plus own router), plus the NAT type the game or
  console reports when matchmaking or voice fails

## Workflow

1. **Separate frame rate from network.** Reproduce the symptom with
   both the FPS counter and the in-game ping/loss overlay visible.
   FPS drops with flat ping are a rendering problem; stable FPS
   with ping spikes or loss is a network problem; both spiking
   together suggests CPU saturation or a background task. Do not
   touch network settings until this split is written down.
2. **Measure three points with timestamps.** Run a continuous ping
   (one per second, at least 3-5 minutes, covering a bad moment) to
   each of: the router's LAN address, a stable public anycast
   address, and — if the game publishes one — its regional server
   or login host. Record median, worst spikes, jitter (variation
   between consecutive replies) and loss percentage per target.
   Router ping already spiking means the local link; router clean
   but public target spiking means the access line or ISP path;
   both clean while in-game ping spikes points at the game server,
   region choice or the game's own routing.
3. **Test wired before buying anything.** Repeat step 2 on a
   temporary Ethernet cable, even an ugly one across the room. If
   spikes vanish wired, the fix is placement, band choice (5/6 GHz
   over congested 2.4 GHz), channel width or a cable — not an
   accelerator. If wired changes nothing, Wi-Fi is exonerated and
   stays out of later steps.
4. **Check the uplink for bufferbloat.** While a large upload or
   cloud backup runs, watch ping to the public target; latency
   that balloons only under upload (hundreds of ms) is queueing at
   the modem/router. Fixes in order: pause or schedule the upload,
   enable SQM/fair-queueing if the router offers it, or cap the
   uploading app. A faster download plan does not fix an uplink
   queue.
5. **Verify region and matchmaking.** Confirm the selected server
   region matches where the player physically is, and note whether
   bad matches correlate with specific servers, maps or times.
   Cross-region queues, a VPN exit in another country, or an
   accelerator node farther than the direct path all add fixed
   latency that no local setting removes. Compare one session with
   any accelerator/VPN fully off before renewing it.
6. **Handle NAT only when the symptom matches.** Strict/double NAT
   breaks matchmaking, party voice and peer-to-peer sessions; it
   does not raise ping in client-server games. If those are the
   symptoms, remove one NAT layer (bridge mode or access-point
   mode) or enable UPnP/port forwarding per the game's published
   ports, then re-check the reported NAT type. Never expose the
   machine with a DMZ setting as a latency fix.
7. **Change one variable, re-measure the same way.** Each candidate
   fix (cable, band, SQM, region, accelerator off/on) gets the same
   3-5 minute three-point measurement and one comparable match.
   Keep the change only if median and spike behaviour improve;
   revert changes that merely felt better in one match. DNS changes
   affect lookups, not in-match latency — treat any DNS "fix" as
   unproven until the measurements move.
8. **Escalate with evidence.** If wired router ping is clean but
   the public target loses packets at all hours, the fault sits
   with the access line or ISP: send them the timestamped loss and
   jitter logs, not a speed-test screenshot. If only one game's
   servers spike while everything else is clean, report to the
   game's support with region, timestamps and the comparison
   measurements.

## Pitfalls

- Judging by one speed test: throughput says almost nothing about
  latency under load, jitter or loss, which are what games feel.
- Averaging ping over a session; a 40 ms average with 300 ms spikes
  every ten seconds plays worse than a flat 70 ms.
- Buying an accelerator or faster plan before the wired test and
  the three-point measurement name the failing layer.
- Stacking fixes (new DNS + MTU + accelerator + router reboot) so
  the one that worked can never be identified or kept.
- Blaming NAT type for high ping, or opening ports/DMZ for a
  client-server game that never needed them.
- Testing only at quiet hours, then declaring victory before the
  evening peak that caused the complaint.

## Deliverable

A one-page triage note: symptom pattern, the frame-rate vs network
split, the three-point measurement table (median, spikes, jitter,
loss per target, wired and wireless), the named failing layer with
the evidence for it, each change tried with its before/after
numbers, and the kept fix or the escalation packet (timestamped
logs for ISP or game support). State plainly when measurements show
the connection is fine and the remaining cause is server distance
or matchmaking.

## Checks

- Frame-rate and network symptoms separated with both overlays visible before any setting changed
- Three-point ping measured for at least 3-5 minutes including a bad moment; median, spikes, jitter and loss recorded, not just average
- Wired test done before recommending purchases; bufferbloat checked under upload
- Region, accelerator/VPN state and NAT relevance verified against the actual symptom
- One variable changed at a time, each kept only on measured improvement; no cheat, bypass or unlicensed tooling involved
