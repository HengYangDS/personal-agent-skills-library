# Local model runtime: download, load, exercise, eject

Hermes serves local GGUF models through a managed `llama-server` and an
OpenAI-compatible router, driven from `hermes_cli/web_routers/local_models.py`
and `hermes_cli/local_runtime/`. Everything below is reachable over the live
gateway's own HTTP API — the desktop UI and the CLI are both thin clients over
it, so when a UI path is unavailable the API is the first alternative, not the
last resort.

## 0. Calling the gateway API at all (one-shot tickets)

A bare `curl http://127.0.0.1:<port>/api/...` returns `{"detail":"Unauthorized"}`.
The gateway accepts a short-lived ticket instead of a credential, and mints it
without reading any secret:

```bash
hermes gateway tickets --serve --json    # reads JSON lines on stdin
# request: {"id":"x","purpose":"native-http"}
# hello line -> endpoint.api_origin, authority_epoch, code_sha, instance_id
# next line  -> {ok:true, id, ticket, expires_in:30}
```

Use the ticket in header `x-hermes-gateway-ticket`. It lives ~30 s, is 43 chars,
and is never written to a log — which is exactly why this is preferable to
reading anything out of `auth.json`. Mint a fresh one per request batch; a
cached ticket that expires mid-loop turns into a confusing 401.

The `api_origin` changes whenever the gateway restarts, so resolve it from the
hello line every run rather than storing the port.

## 1. Status and job fields

`GET /api/local-models/status` is the single source of truth. Fields that matter:

- `server_running`, `server_base_url`, `runtime_backend`, `tag` (installed
  build) vs `configured_tag` (what config pins) — a mismatch means an update
  landed but is not selected.
- `models[]` — every model the router knows, with `id` as the exact string to
  send as `model` in requests.
- `loaded_models` — `{}` until something is actually in memory;
  `{"<id>": "loaded"}` after.
- `placement.<id>` — `window`, `granted_window`, `spilled`. `spilled: true`
  means weights are on disk and every token pays for it; fix that before
  benchmarking anything.
- `active_model_id` — the default for new chats (a config value), not residency.

Download jobs at `GET /api/local-models/jobs`: `status`, `phase`, `done_bytes`,
`total_bytes`, `percent`, `error`, `pause_requested`, `can_pause`,
`can_resume`.

## 2. Loading is not downloading

Downloading a model leaves `active_model_id: null`, `server_running: false`,
`loaded_models: {}` — that is the normal finished state, not a defect. Three
distinct actions, do not conflate them:

| Goal | Call |
|---|---|
| Serve weights in memory | `POST /api/local-models/server {"action":"start"}` |
| Make it the default for new chats | `POST /api/local-models/activate` — **writes config.yaml**, needs explicit user consent |
| Free the memory | `POST /api/local-models/eject {"model_id": ...}` |

Residency is lazy: the router runs with `--models-autoload`, and a model is
loaded by the first inference that names it, not by starting the server. So to
load, start the server and send one small completion; `loaded_models` stays
empty until that request returns, and the request's wall time includes the
weight load (tens of seconds for a large GGUF — do not read that as a slow
machine).

Router address and key come from `$HERMES_HOME/runtimes/llamacpp/server.json`
(`base_url`, `api_key`, `pid`). Send `Authorization: Bearer <api_key>`; never
print the key — read it in-process and mask it in any report. This file goes
stale: after a runtime restart it can name a dead pid and an old port, so trust
`status.server_base_url` for "is it up" and only then read `server.json`.

Verify a load with all three, in this order:

1. `loaded_models` shows the id.
2. `ps -axo pid,rss,comm | grep llama-server` — the child's RSS is the real
   footprint (an MoE at IQ4_XS lands near the quantized weight size plus KV for
   the granted window).
3. A real completion returns content; read `timings.predicted_per_second` for
decode speed and `prompt_per_second` for prefill instead of dividing tokens by
wall time, which silently includes load and prefill.

Reasoning-capable GGUFs put the visible answer in `message.content` and the
thinking in `message.reasoning_content`. A response whose `content` looks empty
while `usage.completion_tokens` is large is almost always that split — inspect
`reasoning_content` before concluding the model is broken.

Choosing a window: `placement` grants what the machine can hold without
spilling. Do not raise context past `granted_window` by editing the model to get
"a bigger window"; that is what turns a resident model into a swapping one.

## 3. A download job stuck at `status: running`

Symptom set, all at once: `done_bytes` frozen for minutes, `.part` mtime frozen,
`pause_requested: true` that never becomes `status: paused`, and
`POST /download/resume` answering `{"ok":true,"resumed":false}`.

Diagnose the threads before touching anything, with `sample <pid> 3` on the
gateway pid:

- The download workers are named `hermes-download_<n>` and the job thread is
  `lr-quickstart`. Key on those names.
- A worker inside `_ssl__SSLSocket_read → PySSL_select → poll` with no timeout
  is a half-open TLS socket: it will never return and never raise.
- The job thread inside `lock_PyThread_acquire_lock → _PyParkingLot_Park` is
  waiting on a lock the wedged worker still holds.
- **`mcp-stderr` threads blocked in `FileIO_read` are red herrings** — those are
  pipe reads on the MCP child's stderr, unrelated to the transfer. Grepping a
  stack dump by frame name (`FileIO_read`) instead of by thread name produces a
  confident wrong answer; filter on the thread header first.

Why the public controls cannot recover it: `_spawn_job` takes
`guard.acquire(blocking=False)` before starting, so with the old worker still
alive `start()` returns immediately and `resume` reports `resumed: false`; and
`_run` only transitions on `DownloadPaused`, which a thread parked in `poll()`
never raises. In-process pause/resume is therefore not a recovery path for this
class of wedge — stop trying it after the first `resumed:false`.

Recovery, in one batch:

1. Restart the runtime: the gateway runs under launchd as
   `com.nousresearch.hermes.runtime.<hash>` with `runs=1` and no `KeepAlive`, so
   `launchctl kickstart -k gui/$(id -u)/<label>` replaces it (the hash changes
   on restart — re-read it from `launchctl print` rather than assuming).
2. Run the restart from a **detached** process (`start_new_session=True`, or
   `nohup ... &`), because the thing being restarted is the caller's own parent
   gateway: an ordinary child is killed alongside it and never completes step 3.
3. Poll for the new `api_origin`, then `POST /api/local-models/download` with
the same model id. No resume parameter is needed: the partial is keyed by
`sha256(url)` and the `.ranges` sidecar is intact, so the new job continues
from what is already on disk.

Confirm the resume numerically (api `done_bytes` and the `.ranges` sum both jump
from the pre-crash value, without starting at zero) before reporting success —
and warn the user first that restarting the runtime kills the session that is
being used to run the recovery.

Expect a retry gap of minutes inside an otherwise healthy transfer: the same
symptom with a timeout-free `poll()` in the path means transient stalls recur.
Wait through a stall of several minutes before declaring a second wedge; a
stall that clears on its own is not evidence the first diagnosis was wrong.

## 4. Confirming a finished download

`status: done` plus `done_bytes == total_bytes` plus an empty
`partials/` (only `.locks` left) is the check, and it is worth adding the two
cheap independent ones:

- Per file, allocated blocks ≥ apparent size: `st_blocks * 512 >= st_size`.
  Fewer allocated blocks than bytes means real holes, i.e. a file that claims a
  size it never wrote.
- The GGUF header of every shard parses and the split stubs look right: magic
  `GGUF`, version, tensor count, `split.no`/`split.count`. A first shard with
  0 tensors and a few MB is a metadata stub by design, not a truncated part.

An in-process `sha256` over ~100 GB costs far more than it proves here; block
accounting plus a parsed header plus the job's own byte total is the proportionate
check, and say plainly that a hash comparison against upstream was not done.
