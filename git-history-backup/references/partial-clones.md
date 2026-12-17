# Promisor partial clones

A clone made with `--filter=blob:none` holds commits and trees but not file contents. When a command
asks about an object the clone does not hold, git fetches it on demand. That is the design working;
the problem is how many commands qualify.

## Detecting one

```bash
git -C <repo> config --get-regexp '^remote\..*\.promisor$'   # remote.<name>.promisor true
git -C <repo> config --get remote.origin.partialclonefilter     # blob:none
```

Configuration only, no object access. Check every repository before writing anything that loops
over many of them.

## Which commands fetch

Fetch, because they resolve objects that may be absent:

- `git cat-file --batch-check` over a list of SHAs
- `git rev-list --not <remote tip SHAs>`
- `git for-each-ref` combined with history traversal
- `git bundle create` with no `--filter`, once it reaches for blobs

Safe, because they walk only what the clone already holds:

- `git rev-list --count --branches --tags --not --remotes`
- `git bundle verify <file>` against the same repository
- `git bundle list-heads <file>`
- `git config --get-regexp`
- `git ls-remote` (talks to the server, touches no local object)

## What going wrong looks like

The trigger is quiet: a plain-looking loop starts, produces no output, and the repository's pack
directory grows. A clone of a large upstream can begin pulling tens of millions of objects, and each
interrupted attempt leaves a `tmp_pack_*` file behind. Killing the parent is not enough — `git fetch`
re-spawns it and orphaned children keep going.

Recovery, in order: kill the whole descendant tree and re-check with `pgrep`; delete
`.git/objects/pack/tmp_pack_*`; confirm `git count-objects -vH` shows `size-garbage: 0`; confirm
`git fsck --connectivity-only` passes and the HEAD tree reads.

## Bundling one anyway

```bash
git bundle create <name>.bundle --filter=blob:none --branches --tags --not --remotes
```

The bundle records `@filter=blob:none` in its header. It verifies against the source repository and
fetches into a clone of the same repository, which supplies file content on demand — the same
arrangement the source repository already relies on. Commits, trees and metadata all arrive; only
blobs are deferred.

Skipping these repositories instead looks tidy and is silent data loss: their local-only commits are
precisely the ones with no copy anywhere else.
