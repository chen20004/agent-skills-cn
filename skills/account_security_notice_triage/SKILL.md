# Account Security Notice Triage

Handle the "an app was authorized / a new login happened" notice a user
does not recognize, without either waving it away or declaring the
account compromised before the facts are in. Identify first, match
against what the user actually did recently, and only then scale the
response to the evidence.

## When to use

The user shares a security notification — a third-party app authorized
on GitHub/Google/Apple/Microsoft, an unfamiliar device or location
login, a new API key or session, a password or recovery-email change
they do not remember making — and asks what it means or whether they
have been hacked.

## Inputs to collect

- The notice itself: platform, app or device name exactly as shown,
  timestamp with timezone, and the permissions or scopes granted
  (read-only email access is a different incident from full repository
  or mailbox access)
- What the user was doing around that timestamp: recent signups,
  "Sign in with GitHub/Google" clicks, free-trial or API-credit
  registrations, new devices, travel, VPN or proxy use that changes
  the apparent location
- Whether the account has two-factor authentication on, and whether
  the notice arrived through the platform's official channel (in-app
  security page or a sender domain the platform actually uses), not
  only as an email that could be phishing

Never ask the user to paste passwords, one-time codes, recovery codes
or full tokens into chat to "check" them. If they already pasted a
secret, tell them once to regenerate that set so the pasted copy is
invalidated, and do not store or repeat it.

## Workflow

1. **Transcribe the notice before interpreting it.** Restate platform,
   app/device, time and scopes in one line, copied exactly. Most
   mis-triage starts from a paraphrase that drops the scope.
2. **Identify the app or login.** Search the exact app name: what
   service is it, what does it do, and does "sign in with X" on that
   service explain this authorization? A relay, dashboard or tool the
   user has been signing up for lately often matches a cryptic app
   name (an abbreviated domain, a developer handle). Say plainly when
   identification fails instead of guessing.
3. **Cross-check the timeline.** Put the notice timestamp next to the
   user's recent signups and logins. Three outcomes: (a) it matches an
   action the user now recognizes — explain what was granted and stop
   there, with the revoke path noted for later; (b) it plausibly
   matches but the user is unsure — treat as unrecognized and continue;
   (c) no match at all — continue, and say so without dramatizing.
4. **Grade the blast radius from the scopes, not the vibe.** Read-only
   profile/email access: the app learned an email address, nothing
   more. Write access, repository/mailbox/drive scopes, a new session
   on an unknown device, or a recovery-setting change: assume the
   account itself may be exposed until checked. State which grade
   applies and what evidence would change it.
5. **Give proportionate steps, in order.** For an unrecognized
   authorization: revoke the app in the platform's authorized-apps
   page, then read the platform security log around the timestamp for
   other unfamiliar events. For a possible account compromise: change
   the password from a known-clean device, sign out all sessions,
   confirm two-factor authentication is on (authenticator or passkey
   over SMS where offered), review recovery email/phone and forwarding
   or filter rules, and rotate API keys or tokens the account issued.
   Name the exact settings page for the platform in question; verify
   the menu path exists in the current UI before sending the user to
   click it.
6. **Close the loop.** Ask the user to confirm what they did (revoked,
   log checked, password changed) rather than assuming. Record what
   remains unconfirmed as unconfirmed. If the app turns out to be one
   they use, note the pairing (app name = service) so the next notice
   is recognized instantly.

## Checks

- App/device, timestamp and scopes quoted exactly before any verdict
- Identification attempted from the exact name, and matched against
  the user's own recent signups before declaring compromise
- Severity graded from granted scopes, with the evidence that would
  raise or lower it stated
- Steps ordered revoke → security log → password/sessions/2FA only as
  far as the grade requires; no mandatory password reset for a
  recognized read-only authorization
- No password, code or token requested, repeated or stored in chat
- Unconfirmed follow-through labeled unconfirmed, never reported done

## Deliverable

A short triage note: what the notice says, what the app or login most
likely is (or that it could not be identified), whether it matches the
user's recent activity, the severity grade with its reasoning, the
ordered steps for that grade with exact settings locations, and what
the user still needs to confirm back.
