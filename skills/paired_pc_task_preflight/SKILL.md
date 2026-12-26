# Paired PC Task Preflight

Operating a user's own computer through a paired agent, a remote
desktop, or SSH fails in predictable places: the window runs at a
higher privilege level than the agent, a key can be tapped but not
held, a capture shows one window instead of the whole screen, the
machine is asleep, or a website's final step needs hardware plugged
into the user's desk. None of these is fixed by retrying harder.
The skill is to prove the exact primitive first and state the
ceiling before the user invests effort.

## When to use

The user asks the agent to operate, screenshot, or run something on
their paired PC or phone; to set up remote access (SSH, a VPN mesh,
a remote-control app) to that machine; to register a device on a
website; or reports that a previously working remote connection has
dropped. Also use it before promising any automation inside a game
or another application on that machine.

## Inputs to collect first

- The outcome in the user's terms, broken into the primitives it
  rests on: whole-screen view or one window, a still capture or a
  live stream, a tap or a held key, a click inside a named window, a
  script run on that machine, a camera photo or a recording.
- The exact commands the pairing actually exposes for that machine,
  with their argument schemas. A schema with no duration or hold
  argument means tap-only until a test proves otherwise.
- The privilege level of both sides: whether the target window runs
  as administrator, and whether the agent itself is running elevated
  (on Windows that can switch computer control off entirely).
- Machine state the user can see: awake or asleep, the remote app
  showing connected or not, and whether the user is beside the
  machine. Believe the user's report about their own machine; it is
  evidence, not a guess to argue with.

## Workflow

1. **Test the cheapest primitive before accepting the task.** One
   harmless key press, one capture of the named window, or one read
   of the foreground window settles more than a round of planning.
   Repeated taps do not add up to a held movement key, and a command
   that returns without error does not prove the window changed;
   verify from a capture or read-back.
2. **State the ceiling in the first reply, with the closest thing
   you can do.** A single-window capture instead of the desktop,
   menu clicks instead of gameplay, a script the user runs
   themselves instead of held keys. A limit found mid-task reads as
   a broken promise however plainly it is explained afterwards.
   Ask for user effort (positioning a character, demonstrating a
   route, staying off the mouse) only after the primitive is
   proven.
3. **Check privilege before clicking.** Input and capture into a
   window running at a higher privilege level fail by operating
   system design; permission granted in chat does not change that.
   The same applies in reverse when the agent itself runs elevated:
   name every layer that can cause it (run-as-administrator
   compatibility setting, user account control off or at its lowest
   level, signing in with a built-in administrator account), work
   them in order, and say that a user account control change needs
   a restart before it takes effect. Never offer synthetic input
   into an anti-cheat game as a workaround.
4. **Stop after the same failure twice for the same reason.**
   Minimising more windows or clicking more precisely does not fix
   a capture-scope, privilege, or hold limit. Report the blocker
   with the exact user-side fix when one exists, prefer reversible
   moves while probing (minimise rather than close), and close
   cleanly when the user chooses to do it themselves instead of
   selling the workaround a second time.
5. **Set up remote access without leaking a credential.** Generate
   a key pair on the device that will hold the private half and
   take only the public half; never send a private key or a
   remote-control temporary password through chat, even when the
   user insists it is fine. Warn before writing to the user's
   clipboard, and never touch it while they are copying a key.
   Verify each stage in order (service installed and running, real
   account name, authorised-key file and its permissions, one real
   login) and name the exact stage that failed from its error,
   because a long chained command can half-succeed.
6. **Diagnose a dropped connection by layer, not by guess.** Test
   separately: is the machine awake (a recent last-online time or a
   visible process proves it), is the network path reachable (a
   responding port proves it), and does the service answer (a
   handshake that closes at once points at the service, not the
   network)? A service left stuck after heavy use needs a restart
   of that one service, with the complete user-side command and the
   privilege it needs given the first time. A second stuck service
   within days is a structural fix (service auto-recovery, boot
   autostart), not the same restart handed over again; a permanent
   key means the credential does not expire, not that the service
   cannot stick. State plainly when sleep cuts the connection and
   you cannot wake the machine.
7. **Check for a local-hardware final step before registering a
   device on a website.** Read the flow and button labels first:
   connect a device, WebHID or WebUSB picker, Bluetooth pairing, a
   dongle, a QR code on the device. A browser device picker is a
   local step; a cloud browser cannot reach hardware on the user's
   desk, and taking over that browser does not change it. State
   that ceiling in the first reply and offer the split that works
   (account setup by the agent, device step in the user's own
   browser on the machine the device is plugged into), or stop
   before any login. Collect a serial number or label photo only
   after the page shows a field that accepts it.
8. **Guide user-run repair steps one at a time.** Verify the exact
   folder path before telling the user to look in it, name what to
   keep and what to move before any destructive step, and prefer
   rename-to-backup over delete while probing; keep the backup
   until the repaired program has opened normally more than once.
   Deliver a Windows batch script zipped (a bare one may not
   download), have it print what it matched and changed including a
   plain no-match line, and enumerate candidate entries read-only
   before a cleanup script deletes anything. After a script misses
   twice, switch to exact manual steps from the user's screenshot
   instead of shipping a third guessed script.

## Pitfalls

- Promising the task, then discovering the primitive is missing
  after the user has positioned, waited, or demonstrated something.
- Calling a machine asleep or offline from one failed channel when
  the user says it is on and the network app shows connected.
- Retrying the same command, subscription update, or repair script
  into the same wall; each retry costs the user a round trip.
- Sending a private key, a temporary remote-control password, or a
  verification code through chat to move faster.
- Overwriting the user's clipboard during key setup, which can
  replace the key itself and loop the whole flow.
- Deleting instead of backing up during a repair probe, then
  needing the deleted files when the repair does not take.
- Reporting a capture as a desktop view or a stitched burst as a
  video without naming its real scope in the same message.

## Checklist

- [ ] Task broken into primitives; the load-bearing one tested
- [ ] Ceiling and closest alternative stated in the first reply
- [ ] Privilege level of agent and target window both checked
- [ ] No private key, temporary password, or code routed via chat
- [ ] Dropped connection diagnosed by layer, failing layer named
- [ ] Local-hardware final step checked before website registration
- [ ] Destructive steps preceded by a named keep/move list and a
      backup that survives until the fix is verified
- [ ] Result verified from a capture or read-back, not assumed

## Delivery

Report what was proven to work on that machine, what the ceiling
is, and what the user would need to do themselves, in that order.
When a connection or repair is left pending, name the exact next
step and who owns it, and record the machine's proven primitives
and limits so the next request starts from evidence instead of
re-testing the same walls.
