---
name: terminal-sense
description: Use when commands fail.
---

# Terminal Sense

Identify command, cwd, shell, env, profile, missing tools, path mismatch, auth, and process state.

## Capability-first recovery

Treat `unsupported`, `unknown command`, and `unknown option` as control-plane
routing failures, not as product failures.

1. Use only tools declared in the current turn. Do not call remembered, dynamic,
   or previously available tool names.
2. Route repository, process, and host work through `exec_command`. Use Codex App
   tools only for an App-owned action. An unattached App terminal is not a
   blocker: continue through `exec_command` instead of probing it repeatedly.
3. Resolve an unfamiliar CLI interface from version-matched documentation or
   its shipped parser. Execute a help spelling only after verifying that it
   returns before client creation, configuration writes or lifecycle effects;
   use a verified parent help route otherwise. Cache that exact contract for
   the current source/runtime version. A trailing `--help` is not an effect
   boundary.
4. On the first unsupported response, stop retrying that operation, record the
   rejected route or interface, select one supported route, and resume the
   original deliverable. Do not surface a recoverable routing mistake as a new
   project blocker.
5. Distinguish tool observation expiry from process failure. Continue a live
   command through its returned session or cell identifier; never infer failure
   from the observation window alone.

## Invocation state machine

Do not probe a continuation API speculatively. Continue only from the exact
identifier and protocol returned by the immediately preceding call:

- `exec_command` completed with an exit code: do not poll it.
- `exec_command` returned `session_id`: continue with `write_stdin(session_id)`.
- `exec` returned `Script running with cell ID`: continue with `wait(cell_id)`.
- no identifier was returned: there is no operation to wait for.

Never invent an identifier, reuse an identifier from another protocol, or call
`wait` merely to test availability. Before invoking an App-owned operation,
confirm that the operation is declared for the current turn and supports the
current collaboration mode and target object. If not, use the supported local
route or defer only that optional projection; do not interrupt repository work.

For a silent long-running `exec_command`, use the returned `session_id` with a
single long empty poll (normally 120-300 seconds) instead of repeated 30-second
polls. Do not spend a model turn narrating or repeatedly observing an unchanged
process. A generic upstream
`The requested operation is unsupported` after valid process continuation is a
provider/task failure: inspect whether the child process still exists, recover
its receipt or Git state, and continue locally. Never rerun a mutation merely
because its observing agent failed.

## Turn-failure containment

An assistant turn is not a durable execution boundary. Before a long or
stateful command:

1. make its inputs exact and reproducible;
2. direct machine output to a deterministic receipt path;
3. ensure the operation is idempotent or guarded by exact CAS;
4. after completion, observe Git, process, service, or receipt state before the
   next mutation.

Keep one turn bounded to one state transition plus its observation. If a turn
ends with a generic upstream error, start the next turn by observing the
durable state; do not replay the preceding command. This cannot prevent a
provider failure, but it prevents that failure from losing or duplicating
product progress.

## Shell discipline

- Prefer explicit argument arrays or simple quoted commands over shell-generated
  command strings.
- For portable automation, use POSIX `sh` syntax unless a repository explicitly
  owns a different shell contract. Do not rely on zsh word splitting.
- Never concatenate a shell variable directly with a Git refspec separator.
  Write `${oid}:refs/heads/dev`, pass the refspec as one explicit argument, or
  use the literal object ID. In zsh, `$oid:...` can be parsed as parameter
  expansion modifiers and silently corrupt the refspec.
- Preserve the exact cwd and use repository-locked entrypoints when available.
- Treat a repository CLI invocation as one four-part contract: exact binary,
  exact repository cwd or explicit root, required actor/environment identity,
  and a provisioned locked tool environment. A correct binary run from another
  repository is still the wrong operation.
- For governed Work Lanes, export the current Lease holder as `ETHOS_ACTOR` for
  every Git command that can invoke hooks, not only for explicit `ethos`
  commands. A successful manual prewrite does not authorize a later hook
  invocation with an empty actor.
- `uv run --no-sync` is an execution assertion, not a bootstrap mechanism. In a
  fresh worktree, provision the locked environment once with the repository's
  documented sync command before running gates; do not interpret a missing
  executable as a test failure.
- When verifying deletion, distinguish filesystem absence, staged deletion, and
  index absence. `git ls-files` continues to list an unstaged deletion by
  design; stage the deletion before using index membership as the proof.
- Prefer explicit option names when a CLI mixes boolean options and positional
  parameters. If the parser binds a positional token to the wrong option, stop
  varying order and rerun once with all semantic parameters named.
- After two failures at the same boundary, stop varying commands and re-check
  the capability model before another attempt.

## macOS SSH authority

Do not interpret `Could not open a connection to your authentication agent` as
a missing key or ask the user for a passphrase immediately. GUI-launched tools
often omit `SSH_AUTH_SOCK` even though the per-user launchd agent is healthy.

1. Read `launchctl getenv SSH_AUTH_SOCK`.
2. If it names a live socket, export that exact value for the bounded Git/SSH
   command and verify the required fingerprint with `ssh-add -l` or
   `ssh-add -T <public-key>`.
3. Reuse the repository-owned signing wrapper when configured. Do not create a
   new agent unless no authoritative agent exists.
4. Never infer transport authorization from the signing key, or signing
   availability from a transport key; verify each identity at its own boundary.
