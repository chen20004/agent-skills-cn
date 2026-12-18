# Photo Contest Submission

Turn a photographer's existing body of work into verified contest entries:
eligibility first, maximising entries only inside the rules, and every
submission read back before it is reported as done.

## When to use

The user has a base of finished photos and asks for domestic or
international contests (or similar paid / prize opportunities) they can
realistically enter, or asks to prepare or submit entries to a named
contest.

## Inputs to collect

- Original files (not messaging-app recompressions), so capture date,
  dimensions and camera data can be checked from EXIF
- Facts only the photographer can supply: age bracket, residence /
  nationality as the form asks, whether identifiable people consented,
  whether AI generation or compositing was used, and locations they
  actually remember
- Constraints: entry fees they will or will not pay, categories they
  care about, and whether new shooting is in scope or existing work only

## Workflow

1. **Shortlist by fit, not prize size.** For each candidate contest
   record, from the organiser's own rules page: deadline and timezone,
   fee, entry cap per person and per category, eligible capture dates,
   minimum dimensions / file size, age or residency limits, prior-
   publication rules, and the licence the entrant grants. Drop contests
   the existing work cannot satisfy; say why in one line each.
2. **Verify eligibility from the originals.** Read EXIF capture date,
   pixel dimensions and file size for every candidate photo and match
   them against each contest's window and minimums. A photo shot outside
   the eligible period or below the size floor is out for that contest,
   however good it is — pivot to a category or contest it does satisfy
   (for example a series category instead of single image) rather than
   altering EXIF or upscaling to fake compliance.
3. **Screen people and processing.** Exclude any photo with an
   identifiable minor, and any identifiable person without consent where
   the rules require it. Match the processing declaration to reality:
   AI-generated or composited work only where the rules allow it and
   only with the declaration the form requires.
4. **Allocate to fill caps and categories.** Where the rules allow,
   use the full entry cap and spread entries across categories the work
   genuinely fits, instead of entering one photo and stopping. When the
   user delegates the choice, decide the allocation and state it; ask
   only for facts only they can supply (identity fields, consent,
   locations, licence acceptance). Never invent a location the
   photographer has forgotten — leave it blank or use a broader place
   they confirm.
5. **Prepare files to spec.** Export copies at the required format,
   colour space, dimensions and size limit; keep originals untouched.
   Name files as the rules require and strip location metadata only if
   the rules or the photographer's privacy call for it, noting that
   some contests use EXIF to verify eligibility.
6. **Submit, then read back.** After submitting, reopen the account's
   entry list and record each entry ID, category, title and status as
   shown by the organiser, plus whether entries stay editable and until
   when. A "submitted" toast alone is not verification; an entry that
   cannot be read back is reported as unverified, not as done.
7. **Track what happens next.** Record deadlines for editable entries,
   result-notification channel and date if stated, and any fee actually
   paid. Do not re-enter the same work to "make sure" — duplicate
   entries can disqualify both.

## Checks

- Every entered photo's EXIF date and dimensions satisfy that contest's
  written rules, checked from the original file
- No identifiable minor entered anywhere; consent and processing
  declarations match the facts the photographer confirmed
- Entry count per contest and category within the published caps
- Licence terms surfaced to the photographer before submission, not
  after; no fee paid without their explicit go-ahead
- Each entry read back from the organiser's system with its ID and
  status; editable-until dates recorded

## Deliverable

A shortlist table (contest, deadline, fee, cap, why it fits or was
dropped), the allocation of photos to contests and categories with the
eligibility evidence per photo, and after submission an entry ledger:
contest, category, title, entry ID, status, and editable-until date.
