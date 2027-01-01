# AI Model Entitlement Check

A model name in a picker, a plan name on a pricing page, and a
balance on a relay dashboard are three different things, and none
of them alone proves entitlement. Entitlement is the chain that
actually lets this account, in this region, on this plan channel,
spend this quota in this client without a surprise second bill.
This skill verifies that chain before recommending, subscribing
to, or enabling an AI model — because the expensive failures are
quiet ones: an upgrade that forfeits a free tier, a "included"
model that bills to a separate cloud account, a student price
the account cannot verify, or a relay balance that no supported
client can spend.

## When to use

Before paying for, upgrading, or recommending an AI subscription,
API plan, student offer, or relay/aggregator credit; when a model
is selectable but requests fail, fall back, or bill unexpectedly;
when comparing a direct subscription against relay credit; or
when a plan change might discard an existing free period, quota,
or verified status. For auditing subscriptions already being
paid for, use the subscription-audit skill; for daily free-credit
collection, use the free-credit check-in skill. This skill is
the gate before money or enablement, not the ledger after it.

## Inputs to collect first

- The exact account state: current plan, how it was obtained
  (paid, free period, student verification, promotion), its
  expiry, and what an upgrade or downgrade would forfeit
- The user's real region of residence and payment method country,
  as declared to the provider — entitlement is checked against
  these, never against a wished-for region
- The target: model, surface (chat app, coding client, API),
  and the client the user will actually use, since support is
  per-client, not per-model
- The official source for each claim: provider pricing/plan page,
  terms for the offer, and the account's own billing page,
  captured with dates; screenshots of a picker are not a source
- The quota rules in writing: what unit is metered, what resets
  when, what happens at exhaustion (hard stop, fallback model,
  or paid overage), and whether unused quota rolls over

## Workflow

1. **Separate the four claims.** Write down, as distinct rows,
   (a) the model exists, (b) this plan includes it, (c) this
   account and region are eligible for that plan, and (d) the
   intended client can spend it. A check mark on one row never
   transfers to another; most bad purchases come from treating
   (a) or (b) as proof of (c) and (d).
2. **Verify region and eligibility from the provider's own
   pages.** Confirm the plan is sold to the user's declared
   region and that any gate — student verification, phone
   verification, payment-method country, age or institution
   check — is one the user can pass with their own real
   credentials. If a gate cannot be passed legitimately, the
   verdict is "not entitled", stated plainly; do not route
   around region, verification, or payment restrictions with
   borrowed identities, virtual numbers, or false declarations.
3. **Trace the billing route end to end.** Identify which
   account is charged, in what currency, through which channel
   (direct, app store, reseller, cloud marketplace), and whether
   enabling the feature can create a second, separately billed
   service — for example a cloud project, agent platform, or
   API account attached to the same login. A feature that
   silently starts metered billing outside the subscription is
   a different product from the one on the pricing page; name
   it before enabling anything.
4. **Price the forfeiture, not just the upgrade.** Before any
   plan change, list what is given up: remaining free months,
   promotional quota, grandfathered pricing, verified status,
   accumulated credit. If the provider's terms say upgrading
   ends a free period, that lost value is part of the price;
   present the comparison as "pay X and lose Y" against
   "stay and keep Y", and let the user choose with both numbers.
5. **Read the quota rules before first spend.** State the unit,
   the reset boundary, the exhaustion behaviour, and any
   per-model multipliers (a flagship model may burn quota
   several times faster than the default). Explain these rules
   before the user spends, not after a surprising exhaustion;
   a quota the user does not understand is a dispute waiting
   to happen.
6. **Prove spendability in the real client, small first.** A
   balance is not value until one real request succeeds in the
   client the user prefers, on a task they actually want done.
   Check the provider's supported-client list first: using an
   unsupported client can fail outright or put the account in
   a probationary state. Start with one small, useful task,
   confirm the charge or quota deduction matches the stated
   rules, then scale up.
7. **Judge relay claims by what a test can prove.** A relay or
   aggregator test can prove reachability, latency, client
   compatibility, and that responses are usable; it cannot
   prove the underlying model is the named flagship, because
   there is usually no official baseline to compare against.
   "No evidence of substitution" is not proof of identity.
   Price relay credit as unproven-identity access, keep
   sensitive code and data out of relays, and never pay
   flagship prices on the strength of a model name alone.
8. **Record the verdict with its expiry.** Write the decision
   as entitled / not entitled / entitled-with-conditions, the
   evidence and date for each of the four claims, the billing
   route, the forfeiture comparison, and the date the check
   goes stale (plan renewal, free-period end, verification
   expiry). Entitlement is a dated fact, not a permanent
   property of an account; re-run the check when any row
   changes.

## Pitfalls

- Treating a selectable model in a picker as proof the plan
  includes it, when selection can precede entitlement checks
  or fall back silently to a weaker model.
- Recommending an upgrade without stating that it forfeits a
  free period, promotional quota, or verified status.
- Enabling a bundled cloud or agent service whose usage bills
  separately from the subscription that appeared to include it.
- Quoting a student or regional price before confirming the
  user can pass that verification with their own credentials.
- Buying relay credit on balance size alone, before proving
  one request spends in a supported client.
- Presenting a relay model's self-reported name, or a passed
  smoke test, as proof it is the official flagship model.
- Explaining quota units and reset rules only after the quota
  is exhausted mid-task.
- Checking entitlement once and reusing the verdict after a
  plan, region, or verification status has changed.

## Deliverable

A one-page entitlement note: the four claims (model exists,
plan includes it, account/region eligible, client can spend it)
each with its source and date, the billing route and any
separately billed service named, the upgrade-versus-stay
comparison including forfeited value, the quota rules in plain
language, the result of the first real spend in the intended
client, what any relay test did and did not prove, and the
verdict with the date it must be re-checked.

## Checks

- All four claims verified separately, each from the provider's
  own pages or the account's billing page, with dates
- Region, verification, and payment gates passable with the
  user's own real credentials; no bypass route proposed
- Billing route traced, and any separately metered service
  named before enablement
- Forfeiture from a plan change priced and shown next to the
  upgrade price
- Quota unit, reset, exhaustion behaviour, and per-model
  multipliers explained before first spend
- One real request proven in the intended, supported client
  before buying or scaling credit
- Relay identity claims labelled unproven; test results stated
  as reachability and usability only
- Verdict recorded with evidence dates and a re-check date
