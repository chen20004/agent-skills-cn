# Game Recording and Short Clip Workflow

Record PC gameplay at publishable quality without tanking frame rate, then
cut it into short clips — by budgeting encoder, bitrate, audio tracks and
disk before pressing record, not after a stuttery take.

## When to use

The user wants to record gameplay (open-world, FPS, racing, any PC title)
for a short video, a bug report, or a highlight reel, and asks about OBS /
GPU capture settings, replay buffers, separate voice tracks, or turning a
long recording into a vertical clip.

## Inputs to collect

- GPU model and VRAM, CPU, RAM, and free disk space on the recording drive
- Game resolution, target in-game FPS, and whether frame generation is on
- Output goal: platform, aspect ratio (16:9 or 9:16), clip length, and
  whether voice commentary or facecam is needed
- Capture tool available: OBS Studio, NVIDIA App / ShadowPlay, AMD
  ReLive, Xbox Game Bar, or the game's own replay/photo mode
- Whether the footage must hide HUD, chat, notifications or account names

## Workflow

1. **Pick the encoder by hardware, not habit.** Prefer the GPU's hardware
   encoder (NVENC, AMF, Quick Sync) so encoding does not steal CPU from
   the game; use software x264 only when the CPU has spare cores and the
   game is GPU-bound. Confirm the encoder exists in the capture tool
   before promising settings.
2. **Set capture size and frame rate first.** Record at the game's render
   resolution (or 1080p if publishing short clips) and a fixed 30 or
   60 fps. Never record above the frame rate the game actually sustains;
   a variable in-game rate with a fixed capture rate is fine, the reverse
   produces judder.
3. **Budget bitrate from the output, then check disk.** As a starting
   point: 1080p60 needs roughly 16–25 Mbps for fast motion, 1440p60
   roughly 25–40 Mbps, 1080p30 roughly half of the 60 fps figure. Convert
   before recording: Mbps ÷ 8 × 3600 ≈ MB per hour, and keep at least
   twice the expected session size free on an SSD. Use a constant-quality
   mode (CQP/CRF-style) for local recording when available; reserve CBR
   for livestreaming.
4. **Separate audio tracks.** Put game audio, microphone and voice chat
   on different tracks (OBS supports up to six) so commentary can be
   rebalanced or removed in editing without touching game sound. Record
   30 seconds of speech plus loud game audio and check levels: voice
   peaks near −12 to −6 dB, game audio clearly underneath, no clipping.
5. **Use a replay buffer for highlights.** When only moments matter,
   enable the capture tool's replay/instant-replay buffer (2–5 minutes)
   instead of recording whole sessions; it saves disk and editing time.
   Verify the buffer actually saved a test clip before the real session —
   a buffer that was never armed is the classic lost highlight.
6. **Do a 60-second stress test on a repeatable route.** Record the most
   demanding scene available (dense city, particle-heavy fight) and
   compare in-game FPS with and without recording. If recording costs
   more than ~5% FPS or introduces stutter, lower one variable at a time:
   capture resolution, then bitrate/quality, then in-game settings that
   compete for VRAM (texture pool, ray tracing) — retesting the same
   route after each change.
7. **Protect the take.** Record to a container that survives a crash
   (MKV or fragmented MP4) and remux afterwards; plain MP4 loses the
   whole file if the game or PC crashes mid-recording. Hide desktop
   notifications, chat overlays and account identifiers before recording
   anything meant for publication.
8. **Cut the short clip from the master.** Keep the full recording as the
   master; export clips from it. For vertical 9:16, reframe around the
   action (crop with subject tracking or stacked layout) instead of
   stretching; keep HUD text legible at phone size, add captions for
   any spoken line, and export at the platform's native resolution with
   the audio loudness checked on a phone speaker.

## Checks

- Test clip exists, plays back, and has the intended resolution, frame
  rate and audio tracks — verified by opening it, not by trusting the
  settings screen
- In-game FPS with recording on vs off measured on the same route;
  the cost is stated, not assumed
- Disk headroom covers the planned session at the chosen bitrate
- Voice and game audio separable; no clipped peaks in the test take
- No notifications, chat or account names visible in publishable footage
- Only footage the user recorded themselves is published; game music and
  third-party assets follow the platform's and publisher's rules

## Deliverable

A settings card (capture tool, encoder, resolution, fps, bitrate/quality
mode, audio track layout, replay buffer length, recording folder and
container), the measured FPS cost from the stress test, estimated disk
use per hour, and the export spec for the target platform's clip.
