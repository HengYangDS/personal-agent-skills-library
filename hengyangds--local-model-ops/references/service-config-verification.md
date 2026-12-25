# Verifying a model-serving service's real configuration

For any local service that holds a model behind a config file — a launchd job, a systemd unit, a
container — where the file and the running process are different states. Hindsight's self-hosted
daemon is the worked example below; the shape holds for any of them.

## File, launcher and process are three states

| State | How it can differ |
| --- | --- |
| Config file | What you just edited; nothing has read it yet |
| Launcher (plist / unit) | Its own environment can WIN over the file — `dotenv run --no-override`, `EnvironmentVariables`, `Environment=` |
| Process | Started at some past time from whatever held then |

So an edit is authoritative only for keys the launcher does not itself define. Check the launcher
before concluding an edit "didn't take", and read the process rather than the file:

```bash
launchctl print gui/$(id -u)/<label> | grep -m1 'pid ='
ps eww -p <pid> | tr ' ' '\n' | grep '^<PREFIX>_'
```

## Find the key by reading the installed package

Do not infer a key's name or fallback behaviour from a neighbouring key. The definitions and the
comments explaining them live in the installed package:

```bash
grep -rn '<KEY_FAMILY>\|<OTHER>' \
  "$HOME/Library/Application Support/uv/tools/<tool>/lib/python"*/site-packages/<pkg>/config.py
```

Env-var templates usually carry the same comments above each key group, so the surrounding lines of
the key you are about to change answer "what does this fall back to?" without opening code.

## Restart through the service manager, and time it

`launchctl kickstart -k gui/$(id -u)/<label>` — not a kill of the PID, which fights `KeepAlive` and a
throttle. Restart only when dependent work is quiet: an in-flight write or consolidation holds the
write path and a restart truncates it. Health-check the port the service actually binds, not the one
a client CLI defaults to; a CLI connection error against a wrong default port says nothing about the
service. (For example a bundled CLI defaulting to `:8888` while the daemon listens on `:9077`.)

Order matters whenever the config points at new content: **make the content exist, edit the config,
restart, verify**. Restarting first leaves the operation failing quietly on every tick.

## Read a timestamped log by line number

`awk '$0 >= "<timestamp>"' log` looks scoped and is not: stack-trace and other continuation lines
carry no timestamp, so they enter or leave the "window" by accident of their own text, and the
"since the restart" count can come out equal to the whole-file count. Two equal counts are a broken
filter, not a finding.

```bash
grep -n '<exact prefix of the first line after the restart>' log | head -1   # N
sed -n '<N>,$p' log                                                        # the real window
```

Then count a pattern narrow enough to name the event (`Starting agentic reflect`, `parked`), not a
bare keyword or a wide alternation — a wide pattern yields a number about nothing in particular, and
quoting it is worse than quoting none.

## Editing the profile

Back it up beside it, mode 600, before *each* round of edits, named for what it precedes: a backup
taken before the first edit does not cover the second. Verify an edit by re-reading the exact lines
you wrote and their neighbours' order, not by eyeballing a whole-file diff. Keys carrying tokens or
keys stay redacted in anything you write down.
