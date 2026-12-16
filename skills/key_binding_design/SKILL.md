# Key Binding Design

Design a PC game key-binding layout that never fights itself: every action
mapped once, duplicate keys scanned across on-foot and in-vehicle contexts,
and the result verified in game before it is called done.

## When to use

The user wants a custom layout (mouse-wheel weapon switching, heal on a number
key, sprint and nitro sharing a modifier), or reports that one key does two
things at once.

## Inputs to collect

- Game and version, current binding file or screenshot of the controls screen
- Actions the user wants moved, and keys they refuse to use
- Mouse buttons available, keyboard size (full, TKL, 60%)

## Workflow

1. **List every action first.** Write the full action table for each context
   (on foot, driving, menus) before assigning any key.
2. **Assign by frequency.** Most-used actions on the home row and mouse;
   rare actions to number keys; nothing critical behind a chord.
3. **Scan for duplicates.** Check the finished table and the actual config
   file for the same key meaning two things in the same context, and for
   modifier keys (Shift, Ctrl, Alt) still carrying a second default action.
   State the scan result with the delivery; a binding file is never sent
   unscanned.
4. **Back up the original file** with a dated suffix and name the exact path
   the new file must overwrite, plus whether a restart is required.
5. **Verify in game.** Test each changed action in both contexts: sprint
   without crouching, nitro while driving, heal key, weapon switching.
   Unconfirmed bindings are reported as unconfirmed, not as fixed.

## Checks

- No duplicate keys within any single context
- Modifier keys carry exactly one meaning each
- Backup path and overwrite path both named
- Every changed action tested, or explicitly listed as untested

## Deliverable

The binding table, the config file, the duplicate-scan result, and the exact
install path with restart instructions.
