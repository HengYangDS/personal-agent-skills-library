---
name: hindsight-server-operations
description: "Self-hosted Hindsight server: daemon, models, paused pages."
---

# Self-Hosted Hindsight Server Operations

Operating the server behind the plugin: the `io.vectorize.hindsight.api` launchd daemon on `127.0.0.1:9077`, its profile env, the Ollama models it calls, and its banks, memories and mental models. The plugin's own configuration belongs to `hindsight-coding-agent`; this skill is the daemon side.

## Standing rules

- **Read the live process environment, not the file.** The plist starts the daemon through `dotenv --no-override`, so a profile value that collides with a plist key silently loses and the file stops describing reality. `ps eww -p <pid> | tr ' ' '\n' | grep HINDSIGHT_API_` is the honest source; quote it when reporting what is in effect.
- **Configuration is read once at start.** Nothing watches the env file, so an edit is unobservable until a restart, and a restart is the only way to test it.
- **Do not restart under in-flight work.** Poll the log until a consolidation reports `completed:` before kicking; `launchctl kickstart -k` mid-write loses that task.
- **Restart, then prove it.** `launchctl kickstart -k gui/$(id -u)/io.vectorize.hindsight.api`, then poll `/health` until 200 — the first probe after a kick commonly returns `000`, which is not a failed start.
- **Back up the profile env with its SHA-256 first**, keep the backup until the change is accepted, and change one concern per restart so the log segment stays attributable.
- **Never print the API token.** `~/.hindsight/coding-agent.json` holds `apiToken`; read it into a shell variable and send it as a Bearer header.
- **No new persistent services, no model removals, no GUI permissions without the owner's approval.** A batch repair runs as this session's background process, not as a launchd job.

## Reach the API

- The `hindsight` CLI defaults to port 8888 while this daemon listens on 9077. Set both variables explicitly every time:

  ```bash
  export HINDSIGHT_API_URL=http://127.0.0.1:9077
  export HINDSIGHT_API_KEY=$(python3 -c 'import json,os;print(json.load(open(os.path.expanduser("~/.hindsight/coding-agent.json")))["apiToken"])')
  ```

- Bank ids contain `::`; URL-encode them (`urllib.parse.quote(s, safe='')`) or the route misses and the miss looks like an empty bank.
- Pagination keys differ per endpoint: `/v1/default/banks` answers `{banks,total,limit,offset}`, `/v1/default/banks/<bank>/mental-models` answers `{items,total,limit,offset}`. Deriving the key from the endpoint's noun returns zero rows that read exactly like a real zero.

## Attribute a job to a model

Config can name a different model per job (`LLM_*`, `REFLECT_LLM_*`, `MENTAL_MODEL_REFRESH_LLM_*`), and each narrow level falls back field by field to the broader one — timeout is the documented exception and is not inherited. Verify instead of inferring:

1. `POST .../mental-models/{id}/dry-run-refresh` runs the real pipeline without persisting; confirm `last_refreshed_at` is unchanged afterwards to prove it wrote nothing.
2. Sample `curl -s 127.0.0.1:11434/api/ps` during the run. The `name` and `context_length` there are what actually executed; the env file is only a request.
3. Read the Ollama `server.log` over the same window: a second model loading with no eviction means both stayed resident, which is the answer to "will the small model push the big one out".

## Repair paused mental models

A model is paused when `last_refresh_failed_at` is newer than `last_refreshed_at`. The scheduler filters paused rows out of every automatic run, so **nothing retries them** — only an explicit refresh clears the flag. Field meanings, endpoints and the failure taxonomy are in `references/mental-models.md`.

1. **Enumerate and classify before repairing.** The newest `/history` entry gives `failure_reason`; the classes need different repairs, so a single uniform sweep either wastes hours or fails in bulk.
2. **Probe one page** with `dry-run-refresh` and read `effective_mode`, `mode_fallback_reason` and `outcome`. A requested `delta` silently becomes `full` when the page has no baseline content, which you want to know before choosing a repair mode.
3. **Repair with an explicit mode**: `POST .../mental-models/{id}/refresh` with body `{"mode":"full"}`. Persist the mode — `update --trigger-mode full` — only when the engine's own error text asks for it, and expect that update to patch only the trigger fields you pass, leaving the rest of the trigger intact.
4. **Run long sweeps in the background with a JSONL ledger** keyed by page id, recording before/after character counts. On restart, skip ids already recorded as successes so a killed sweep resumes instead of re-burning hours. Tens of pages of this is hours, not minutes.
5. **Re-read the paused count from the API at the end**, not from the ledger, and report the pages that never recovered with their size and their error.

A failed refresh preserves the previous content (`Previous content preserved in DB`); after a failure, verify the content is intact and repair the trigger, never "restore" the document.

## Pitfalls

- **A field a list endpoint omits is not an empty field.** Mental-model list rows return `content` and `trigger` as null even when the stored object has both. Statistics taken from the list endpoint measure the projection, not the pages — fetch one object with `GET .../mental-models/{id}` before concluding anything about its size or mode. Skipping this can invert a whole conclusion.
- **`OutputTooLongError` is a truncated generation, not a timeout.** The provider reports it as `done_reason="length"`. Raising a per-page `max_tokens` helps only while prompt plus output still fit the context window; on a page already tens of thousands of characters the binding constraint is the window, so test that hypothesis before promising a fix.
- **The per-page `max_tokens` is unset by default**, and the effective cap is then the server setting (`REFLECT_MAX_COMPLETION_TOKENS`). Quote that value, not an assumed default, when explaining a truncation.
- **A bank-level config field raises instead of answering.** Reading something like the minimum refresh interval from global config fails with `ConfigFieldAccessError`; resolve it per bank, or trust the scheduler's own counters in the log.
- **Paused is sticky, and paused is not broken.** A paused page keeps its old content and stays readable; the fault is in the refresh, so report it as stale rather than lost.

## Reporting

Give counts as total / paused / repaired / unrecoverable, each with how it was measured, and quote a repair rate only over the pages actually attempted. State which conclusions rest on a sample — a repair mode that worked on a few small pages is not yet evidence for the large ones. Say which configuration changed and that it is reversible per page, rather than describing the sweep as finished.

References: `references/mental-models.md`.
