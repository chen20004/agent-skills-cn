# AI Subscription Audit

Decide which AI subscriptions to keep by mapping what each plan actually
covers against what the user really does, instead of paying twice for the
same capability.

## When to use

The user holds several AI plans at once (chat assistants, coding tools, image
or video generators) and asks whether to upgrade, downgrade or cancel one.

## Inputs to collect

- Every current plan: price, billing period, renewal date, auto-renew state
- What the user actually used each one for in the last month
- Student or regional pricing available, and its expiry conditions
- Account risks: region locks, payment method, shared or resold access

## Workflow

1. **Inventory with dates.** List plans, monthly-equivalent cost, renewal
   dates and auto-renew status. Flag any renewal inside 14 days first.
2. **Map capability overlap.** For each task the user really does (chat,
   coding, research, images, video, documents), mark which plans cover it
   and which one they actually open. Duplicate coverage is the savings.
3. **Price the upgrade honestly.** Compare the upgrade delta against the
   specific feature it unlocks and how often that feature was hit last
   month; a limit never reached is not a reason to upgrade.
4. **Check the fine print that bites:** student verification expiry,
   auto-renew price jumps, region or account-ban risk from unofficial
   access routes, and whether cancelling loses stored data or history.
5. **Decide per plan:** keep, downgrade, cancel before renewal, or trial the
   replacement for one cycle first. Never cancel the only tool covering a
   daily task before its replacement is verified working.

## Checks

- Renewal dates and auto-renew states verified, not assumed
- Every keep decision tied to a task used in the last month
- Total monthly-equivalent cost before and after, in the user's currency

## Deliverable

A table of plans with cost, renewal date and decision, the overlap map, and
the exact date by which each cancellation must happen.
