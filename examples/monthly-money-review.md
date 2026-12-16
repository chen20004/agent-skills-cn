# Example: monthly_money_review

**Request:** "这是我这个月的余额和支出，帮我复盘一下，基金仓位有没有偏离目标。"

**What the skill produces**

1. A dated snapshot: balances, net worth change versus last month.
2. Spending grouped into fixed, variable and one-off, with the three largest
   changes named.
3. Allocation drift check against the target weights, in percentage points,
   with a rebalance suggestion that requires the user's confirmation.
4. Flags only: unusual charges, subscriptions due, and drift beyond the
   agreed band. It never trades or moves money itself.

**Deliverable shape:** one-page review with the snapshot table, drift table
and flag list, saved so next month can diff against it.
