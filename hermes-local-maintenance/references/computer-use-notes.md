# Driving desktop apps with Hermes' computer_use (notes beside the official skill)

Hermes' background review proposed these on 2026-12-14 as edits to the bundled `computer-use` skill. They live here instead, so the official skill keeps following Hermes updates. Checked on 2026-12-16 against Hermes v1.0.3 (`tools/computer_use/schema.py`, `backend.py`, `tool.py`), the installed `cua-driver`, and `sips --help`; the text is the proposal's, unchanged.

## Diagnose the app's state before you drive it

A task that starts with "this app is broken / offline / not working" is a state
question before it is a clicking question. Answer it from sockets and files
first, and drive only what that leaves.

- **A running process is not a working app.** A PID from `list_apps` proves the
  binary launched, nothing more. `lsof -nP -i -a -p <pid>` shows whether it can
  reach its vendor's servers; the app's own account store holds the login and
  its expiry. An app holding live TLS connections while its window says
  "logged out" or "offline" is the ordinary shape of an expired session, and
  restarting it changes nothing.
- **Read named fields, never dump the store.** Account files sit beside the
  app's support directory (`~/Library/Application Support/<app>/accounts/<id>/`)
  and hold session tokens in encrypted blobs. `strings` or `cat` on one writes a
  credential into the transcript; parse the file and print only the state fields
  you need — auto-login flag, last-login timestamp, login type. If a token does
  reach the transcript, say so and recommend a re-login, which rotates it.
- **A degenerate capture means the window is not really on screen.** A `capture`
  that returns a few pixels tall (e.g. 1350×25) or zero elements is a minimized
  or hidden window, not an undrivable app: launch or raise it (`open -a <name>`)
  and re-capture before reading anything into the tree.
- **Flutter and many Electron apps expose only window chrome to AX.** The
  element list is the title bar and the menu bar; the app's own controls are not
  in it. Don't hunt for an index — take the click point from the window bounds in
  the capture header and the stated native-vs-screenshot scale, then re-capture
  to confirm.
- **A background click that reports `unverifiable` and changes nothing is a
  no-op.** Verify from a fresh capture rather than clicking again. When the next
  step needs a credential — a login panel, password field, QR scan, sign-in — the
  step belongs to the user: open the panel if you can, then hand it over and ask
  before the foreground escalation that raises the window.

## Coordinate space — `coordinate=` is WINDOW-screenshot pixels

`coordinate=[x, y]` is read in the captured window screenshot's own pixel
space and mapped onto the window's native rect, so the native point hit is
`window origin + coordinate × (native window size ÷ screenshot size)`. Get
that direction backwards and every click lands somewhere else in the same
window while the tool still reports success — you click a sidebar control
and something in the content pane reacts, or nothing does.

Two habits remove the guesswork:

- **Capture the exact window first.** A pixel click needs a capture of the
  same window in this session: `capture(pid=<pid>, window_id=<id>)` from
  `list_windows` (a capture by `app=` is another context and the click is
  refused `screenshot_context_missing`).
- **Read the result's `message`.** "Posted click at screen-point (x, y)" is
  the native point actually hit; compare it with the AX element bounds (also
  native) before trusting the click, and if it is off, solve the scale from
  that single data point rather than clicking again hopefully.

Derive the pixel target from the image, not from a verbal description of the
layout: capture, crop the region, read the control's position off the crop.
A 20–40 px error misses small controls, and element bounds are already in
native space — click by `element=` whenever the tree offers the control.

## When the user is not at the machine

Approvals for visible actions are shown **on the host**, not in the chat the
user is typing to. When the user is away from the machine, a click that needs
approval waits out a short timeout, is refused as unconsented, and must not be
retried or rephrased — say so plainly instead of hammering it.

Before concluding it is stuck, prove the cheap rungs first: background clicks
and AX element presses normally need no approval, and plain
`delivery_mode="foreground"` usually goes through where `bring_to_front=True`
does not.

If the blocker is authentication (a QR or a login form), do not try to
complete it for the user. Get the app to the screen that carries the handoff
— a refreshed QR, a code — screenshot it, and send it with `MEDIA:/abs/path`
so they can act from their phone. `macos-gui-remote-handoff.md` (beside this file) has
the crop commands, the refresh-then-send flow, and how to diagnose a "the app
says it is offline" complaint before touching the GUI at all.

## Foreground escalation

When the verdict says to climb to foreground, re-issue the SAME action with
`delivery_mode="foreground"`. This briefly raises the window and restores focus after. Plain
foreground delivery is the rung to reach for; `bring_to_front=True` is a SEPARATE, stricter
approval scope — add it only when foreground was delivered but the window never activated, not
as a habit alongside every foreground click. Toolkit surfaces that read the real pointer
(Flutter, Chromium, raw canvases) ignore a background click while reporting it "sent", so
`screen_unchanged: true` after a background click is your signal to climb here. Classic cases:
Flutter apps, Electron/Chromium consent dialogs (tldraw offline's "Run Script"), DirectInput
games, raw-input canvases.

## Symptoms

Hermes sets `screen_unchanged` when a capture's pixels match the previous capture of the same window
(`tools/computer_use/tool.py`); after a click, that is what tells you the click changed nothing.

| Symptom                                                                                          | Do                                                                                                                                                                                                                                                                                           |
| ------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `screen_unchanged: true` after a click, or the reaction appears somewhere unrelated              | The window never took the input: either the toolkit ignores background clicks (Flutter/Chromium read the pointer) or your `coordinate=` was in the wrong space. Read the reported screen-point, re-derive it per the coordinate-space section, then use `delivery_mode="foreground"`         |
| `code:"screenshot_context_missing"` / "pixels read off another window's screenshot do not apply" | The click needs a capture of that exact window in this session. `capture(pid=…, window_id=…)` first, then click                                                                                                                                                                              |
| AX tree shows only the window frame and traffic lights, no controls                              | Common in Flutter and embedded-webview apps: the native tree is empty until a web sub-page loads. Navigate into the app's own form (or wait), re-capture, and look for an `AXWebArea` whose children DO carry labels and `AXPress`. Element clicks work there; pixel clicks are the fallback |

## Reading an app's own files

- **Diagnosing an app through its own files: never print them whole.**
  Vendor account and session stores under `~/Library/Application Support`
  hold auth tokens; `grep`/`strings` for the two or three fields you need and
  keep the token out of your output — a token echoed into a transcript is a
  credential leak even when the app stores it encrypted.
