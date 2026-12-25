# AI Video Series Continuity

A multi-segment AI video fails at the seams: each clip is generated
independently, so the lead's face, hair, wardrobe, props, and even the
story state drift from segment to segment. Continuity is not a prompt
trick; it is a locked character sheet plus a frame check on every
segment before anything is stitched.

## When to use

The user is generating a short film, series episode, or vertical
story video as several AI clips (text-to-video or image-to-video),
extending an existing clip with new segments, fixing a segment where
the character changed, or preparing a stitched final cut.

## Inputs to collect first

- The story beat list: one line per segment, in order, with the
  intended duration and aspect ratio of the final cut.
- Reference material the user owns or is licensed to use: character
  reference images, location stills, and any segment already approved.
- The generation route per segment (model, image-to-video vs
  text-to-video, first/last frame support) and its hard limits:
  maximum clip length, resolution, and whether seed or character
  reference is supported. Never promise a control the model does not
  expose.
- Delivery spec: resolution, frame rate, captions/subtitles, audio
  (dialogue, music, silence), and where the final file goes.

## Workflow

1. **Lock the character sheet before generating anything.** One
   document, reused verbatim in every prompt: age range, build, face
   and hair (length, colour, style), wardrobe with colours and one
   distinctive marker (badge, scarf, prop), and explicit negatives
   (never a different gender presentation, age group, hairstyle, or
   wardrobe colour). If the user corrects the lead once, update the
   sheet and treat every earlier segment as suspect until re-checked.
2. **Lock the story state per segment.** A table with one row per
   segment: location, time of day, who is present, props in hand,
   wardrobe state, and the last action of the previous segment. The
   next segment's prompt opens from that state, not from the story
   summary. Props and injuries do not teleport.
3. **Write prompts from the sheet, not from memory.** Each prompt
   repeats the locked character description word for word, then adds
   only this segment's action, camera move, and lighting. Paraphrasing
   the character each time is how drift starts. Keep one camera idea
   and one action per segment; a segment asked to do three things
   usually does none of them cleanly.
4. **Anchor with frames where the model allows it.** Prefer
   image-to-video from an approved still, or first/last-frame control,
   so segment N+1 starts from segment N's actual ending frame. When
   only text-to-video is available, say so plainly and budget extra
   regenerations; do not claim frame-level continuity you cannot
   enforce.
5. **Frame-check every segment before stitching.** Extract at least
   the first, middle, and last frame of each clip and compare against
   the character sheet and the story-state table: same person, same
   hair, same wardrobe and marker, correct props, correct location
   and light. A segment that fails is regenerated or re-prompted; it
   is never hidden by a faster cut. Check hands, text, and logos too,
   and confirm no unlicensed character, face, or asset slipped in.
6. **Stitch only approved segments, in order, at one spec.** Normalise
   resolution, frame rate, and colour before joining; keep segment
   files and the sheet together so a later fix replaces one segment,
   not the whole film. Verify the joined file end to end: every seam,
   total duration, audio sync, and that the final frame matches the
   intended ending state.
7. **Version honestly.** Name the delivered cut (segment count,
   duration, date) and retire superseded cuts explicitly, so the user
   never posts the older version with the drifted character. Record
   which segment is next or unchosen instead of inventing a sequel.

## Pitfalls

- Generating all segments first and checking continuity at the end;
  one early drift then invalidates every later segment built on it.
- Describing the lead from memory in each prompt instead of pasting
  the locked sheet; small wording changes produce a different person.
- Approving a segment from its thumbnail or first frame; drift often
  appears mid-clip when the character turns or the camera moves.
- Stitching a failed segment anyway and hoping viewers will not
  notice; they notice the lead changing more than any other flaw.
- Using a real person's likeness, a copyrighted character, or
  unlicensed music/stills to anchor continuity; anchor on material
  the user owns or is licensed to use, and label AI-generated content
  where the platform requires it.

## Deliverable

The locked character sheet and story-state table, one approved clip
per segment with its frame-check result, the stitched final cut at the
agreed spec (plus a vertical version only if requested), and a short
note naming the version delivered, any segment still unapproved, and
which older cuts are retired.
