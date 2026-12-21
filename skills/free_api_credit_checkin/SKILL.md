# Free API Credit Check-In

Collect free API credits from daily check-in sites without mistaking a
balance for usable value. A credit only counts once a supported client
has spent some of it and the site usage log shows the call.

## When to use

The user wants to register sites that grant free API quota for daily
check-ins, keep a daily claim routine running, set up a client to spend
the quota, or debug why a collected balance will not work in their app.

## Ground rules

- One account per site, free tier only. Stop at recharge, card binding,
  paid plans, bought invite codes or a second account, and report the
  blocker instead of working around it.
- Credits are in-site units, not cash. Say plainly when they cannot be
  withdrawn or transferred, and never total balances across sites as if
  they were money.
- Relay sites can see what passes through them. Keep sensitive code,
  documents and private content off free relay credits.
- Passwords, one-time codes, phone numbers and dates of birth never go
  through chat. Use secure entry, QR sign-in or browser takeover where
  the user types them into the live page themselves; refer to accounts
  by masked tail only, and never store or repeat a secret.

## Workflow

1. **Read the rules before registering.** Confirm the free tier, the
   one-account limit, the daily claim mechanism, expiry or rollover,
   region limits, invite or audit criteria, and which login methods the
   claim depends on (email, GitHub, Telegram bot, Discord, and so on).
   Confirm the login methods before any login attempt: a Telegram-only
   site gets no email-and-password form.
2. **Read the client docs before naming a client.** Record the supported
   client list, the interface forms on offer (chat completions,
   responses, Anthropic-style), and any penalty for unsupported clients
   or non-programming use. An "OpenAI-compatible" claim is unproven
   until the supported list confirms the exact client the user will
   use; a chat app that accepts a custom host can still be rejected by
   a client whitelist.
3. **Check which model groups the account can actually call.** A pricing
   page listing a model does not prove the account group can use it, and
   advertised groups sometimes do not exist yet.
4. **Rank sites by spendability on the user's device, not headline
   balance.** Weigh expiry, supported clients, available models and
   login friction ahead of the credit amount.
5. **Prove one site end to end before expanding.** Create the key,
   configure a supported client, run one small real request, and read
   the usage log or balance change back from the site. Warn before
   creating a key that is shown only once: the user copies it on the
   device where it will be used, and a lost key is recreated, never
   transmitted through chat.
6. **Set up the client from verified facts only.** State the exact
   client, interface form, host with or without the version path, model
   identifier, and where the key is copied from. Distinguish interface
   forms before the user types anything: mixing chat-completions,
   responses and Anthropic-style hosts or paths fails even with a
   correct key. Check streaming compatibility too; a site can answer a
   plain request and still fail a client check that expects a standard
   stream format.
7. **Run the daily check-in as isolated site jobs.** A site blocked on a
   user-only login is reported as blocked and must not pause or fail the
   rest of the report. Before claiming again on a recovery run, read the
   claim log or balance: a site already claimed today is verified and
   reported, not claimed twice. Keep retry limits in the job: do not
   resend SMS codes, reapply to a pending audit, or retry a blocked
   login on every run.
8. **Handle bot claims with one attempt, then hand over.** Give a
   Telegram bot claim one web attempt from any existing signed-in
   session. A waiting-for-network banner, a blank client or a stale
   cached conversation means the bot buttons will not answer, so stop
   there instead of cycling QR codes, phone login, the other web client
   and reloads. Send the direct bot link with the exact button to tap,
   the streak or amount at stake and the deadline; mark the manual claim
   unverified until the next run reads the balance or claim log.

## Debugging a failed setup

- Collect the exact error text or screenshot before changing anything:
  client and platform, interface form, host and path shown in the
  preview, model identifier, key tail and streaming setting.
- Check the site usage and error log early. No log entry at all points
  at client rejection or a request that never arrived; a logged error
  names the real fault.
- Treat a 401 as a client-support question first. Confirm the client is
  on the supported list before asking the user to recheck the key, host
  or model, and stop retrying an unsupported client as soon as a
  whitelist or penalty rule appears.
- Change one variable per attempt and say which one. After two failed
  hypotheses, go back to the site docs and logs or switch to a proven
  fallback instead of offering a third guess.
- Offer a fallback the user can actually use on the device in hand. A
  desktop-only programming client does not solve a phone setup; name a
  verified phone route or say there is none.

## Report format

Date-label every report with the claim date; when the user asks after
midnight, separate that report date from the new day and name the next
reset for sites not yet claimable. Per site, report from read-back
values: claim result, balance, change since the last report, and expiry
or reset rule, with anything unverified marked unverified and the one
user action that unblocks each blocked site. End with a spend-first
order: credits that expire or reset soonest first, then monthly credits,
then accumulating balances.

## Checks

- Rules, login methods, supported clients and callable model groups read
  on the site before registering or naming a client
- One free account per site; no recharge, card, paid plan or bought
  invite code anywhere in the flow
- At least one real request spent and read back in the usage log before
  balances are presented as usable value
- No password, code, full phone number or key requested, repeated or
  stored in chat or files
- Daily report date-labelled, per-site values read back, blocked sites
  isolated, spend-first order included
- Unverified manual claims labelled unverified until the next read-back

## Deliverable

A per-site register the user can act on: claim state and balance with
expiry, the verified client setup (client, interface form, host, model)
for each spendable site, blocked sites with the single unblocking
action, and a spend-first order for the day. Balances that are collected
but not yet spendable are labelled as such, never summed as value.
