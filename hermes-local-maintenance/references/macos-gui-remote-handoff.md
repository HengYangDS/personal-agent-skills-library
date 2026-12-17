# Driving a macOS app for a user who is not at the machine

The user is on a phone, in chat, and cannot click anything on the host. Every
visible action may need an approval that only appears on that host. Work in
this order, and stop at the first rung that answers the question.

## 1. Diagnose before driving

Establish whether the app is broken, logged out, or simply never started —
the answer is in the host's own records, not in the UI.

```bash
open -a "<App>"                     # launch/raise; also relaunches a stuck client
pgrep -lf "<App>.app/Contents/MacOS" # main pid, plus helper processes
lsof -nP -i -a -p <pid> | grep -v 127.0.0.1   # established connections to vendor servers
```

An established TLS connection to the vendor's servers rules out networking as
the cause. Then read the client's own state files narrowly: a timestamp field
narrows it to authentication versus service.

```bash
plutil -p ~/Library/Preferences/<bundle-id>.plist        # non-secret prefs only
ls -la ~/Library/Application\ Support/<Vendor>/accounts/  # per-account dirs
```

- **Never dump an account or session store whole.** They carry auth tokens;
  `strings -a <file> | grep -o` a named field instead, and keep tokens out of
  the reply. If a token did reach the transcript, say so plainly and note that
  a fresh login supersedes it.
- A stored "last login" timestamp days old plus a UI showing "log in / sign
  up" means authentication, not connectivity: the token expired and auto-login
  failed. Restarting alone will not fix it, and no amount of network checking
  will either.

## 2. Reach the handoff screen, then hand off

If the app needs a login the user must perform, get it to the screen carrying
the QR or the code and send that image. Do not type passwords, SMS codes or
2FA values for the user, and do not accept them in chat.

1. Open the login form: click the account row, or the login button, with
   `delivery_mode="foreground"` if background clicking was ignored.
2. Choose the QR mode (e.g. 扫码登录) and wait for the code to render.
3. Capture with `mode="vision"`, `pid=`, `window_id=`.
4. Crop to the code plus quiet zone, upscale, and check it before sending —
   a code clipped on one edge, or one with an "expired" overlay, cannot be
   scanned.
5. Send the file with `MEDIA:/absolute/path.png` and tell the user how to scan
   it from their phone (WeChat: 扫一扫 → album → pick the image).

### Cropping the code exactly

`sips` is always present on macOS. Note the argument order: **`--cropOffset`
takes top then left; `-c` takes height then width** — the reverse of the usual
`x, y, w, h`.

```bash
sips --cropOffset <top> <left> -c <height> <width> in.png --out crop.png
sips -Z 800 crop.png --out qr.png          # upscale so modules stay crisp after re-encoding
sips -g pixelWidth -g pixelHeight qr.png   # confirm what you produced
```

Iterate the offsets against the rendered image rather than estimating from a
description of the layout: a QR needs all three finder patterns and a quiet
zone on every side, and it fails visually in an obvious way (one corner
missing, black modules touching the crop edge). Load the crop with the vision
tool and ask a yes/no question about completeness before sending.

### Freshness

Login QRs expire in roughly one to two minutes and the app overlays "二维码失效"
with a refresh button. When it does, press the refresh control (an `AXButton`
named 点击刷新 — an AXPress, no approval needed), capture immediately, crop and
send in the same pass. Re-send a refreshed image rather than resending the
stale one, and expect the user to see the code a few seconds after you send it.

## 3. What to tell them afterwards

One line on what was blocking (authentication, not network), one line on what
they must do (scan), and what remains unverified until they do. If a permission
grant is the likely next blocker — screen recording, accessibility, input
monitoring — say so as a hypothesis and name the exact pane, because those
TCC lists are not readable without Full Disk Access.
