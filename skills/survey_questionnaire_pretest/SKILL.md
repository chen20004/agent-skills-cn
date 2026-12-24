# Survey Questionnaire Design and Pretest

A questionnaire fails quietly: respondents answer a different question
than the one the researcher meant to ask, and the flaw is only visible
after formal collection, when fixing it splits the dataset. Design
items from constructs, then prove the instrument works on real people
before the real run.

## When to use

The user is building or revising a survey for a thesis, coursework, or
product research, moving a draft into a survey platform, interpreting
pretest results, or deciding whether a live questionnaire can still be
edited.

## Inputs to collect first

- Research question and constructs: what each scale or section must
  measure, and which analysis (means, correlation, regression, group
  comparison) each item will feed. An item with no analysis is cut.
- Population and screening rules: who qualifies, who must be screened
  out, and how ineligible respondents exit without polluting the data.
- Platform constraints: question types available, logic/branching,
  per-device or per-account limits, and how raw data exports.
- Any source scale being adapted, with its original wording, response
  anchors, and citation; adapted items keep a change log.

## Workflow

1. **Map constructs to items before wording.** One row per item:
   construct, dimension, item text, response scale, analysis it feeds.
   Check coverage (every dimension has enough items) and redundancy
   (two items asking the same thing in different words inflate
   reliability without adding information).
2. **Write one idea per item.** Split double-barrelled items ("fast
   and friendly"), remove leading or loaded phrasing, avoid negations
   respondents must mentally reverse, and define any term a respondent
   could interpret two ways. Keep the recall period explicit
   ("in the past month", not "usually").
3. **Design the response scale deliberately.** Balanced anchors,
   labelled midpoints where the platform allows, and a consistent
   direction across a block. A "cannot judge / not applicable" escape
   option must be labelled as non-scoring and excluded from scale
   means; if pretest shows it absorbing a large share of answers, the
   items are asking about things respondents have not experienced —
   fix the items or the screening, not the analysis.
4. **Order for honesty.** Screening first, easy factual items next,
   sensitive or demographic items last. Randomise item order within a
   scale only if the platform records the presented order.
5. **Copy before editing anything live.** Once a questionnaire has
   responses, never edit it in place. Duplicate it, change only the
   listed items in the copy, and keep the original and its responses
   intact for comparison. Editing a live instrument makes pre- and
   post-edit answers non-comparable.
6. **Pretest in two stages.** First 5–8 people from the target
   population think aloud while answering; log every hesitation,
   re-read, and misinterpretation per item. Then a small field pilot
   to check completion time, item non-response, straight-lining, and
   escape-option rates. Simulated or agent-generated answers may test
   branching logic offline, labelled as simulation; they are never
   submitted as, or mixed with, real responses.
7. **Path-test the platform settings.** Submit one clearly marked
   test response through every branch, verify screening exits,
   required-item rules, duplicate limits actually block a second
   submission from the same device/account, and the export contains
   raw codes plus labels. Delete or invalidate the test response and
   verify the response count returns to its prior value.
8. **Decide go / fix / re-pilot from evidence.** Fix wording flaws
   found in think-aloud even if pilot numbers look fine; re-pilot if
   a scale's items changed materially. Record the final version,
   link, opening date, and which earlier versions are retired, so
   respondents are never split across two live versions by accident.

## Pitfalls

- Launching formal collection straight from a draft that "reads fine"
  to its author; authors cannot see their own ambiguities.
- Treating a high escape-option or midpoint rate as respondent
  laziness instead of an item or screening defect.
- Editing a live questionnaire to fix a flaw, then analysing the
  pooled responses as one dataset.
- Copying a published scale but silently changing anchors or dropping
  items, then citing the original reliability.
- Fabricating, buying, or simulating responses to reach a target
  sample size; a smaller honest sample beats invented data.
- Collecting identifiers (name, phone, student ID) the analysis does
  not need, which chills honest answers and creates a privacy duty.

## Checks

- Every item maps to a construct and a planned analysis; no orphan items
- No double-barrelled, leading, or double-negative items; recall period stated
- Escape options labelled non-scoring, with a pretest rate reported per block
- Think-aloud pretest done with target-population respondents, flaws logged per item
- Live versions copied before editing; original responses untouched
- Branching, screening, duplicate limits and export path-tested; test response removed and count verified
- One current version and link named; retired versions stopped or clearly closed
- No fabricated or simulated responses in the dataset

## Deliverable

A launch-ready questionnaire plus a one-page pretest report: construct
to item map, wording changes with reasons, think-aloud and pilot
findings per item, escape-option and completion-time figures, platform
settings verified by path test, and the single current version/link
with retired versions named.
