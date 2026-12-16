# Example: ai_subscription_audit

**Request:** "我有 Gemini Plus，在考虑升 Pro，又想买 ChatGPT Plus，帮我看看。"

**What the skill produces**

1. Inventory: each plan's price, renewal date and auto-renew state, flagging
   renewals inside 14 days.
2. Overlap map: chat, research, coding and image tasks marked against which
   plan covers them and which one actually gets opened.
3. The upgrade priced against the feature it unlocks and how often that
   limit was hit last month.
4. A decision per plan (keep, downgrade, cancel before renewal) with the
   exact cancellation deadline and total monthly cost before and after.

**Deliverable shape:** plan table with decisions and dates, overlap map,
monthly-equivalent totals.
