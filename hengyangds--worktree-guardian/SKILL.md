---
name: worktree-guardian
description: Use when working in git worktrees, multiple agent lanes, dirty repos, branch ownership boundaries, closeout readiness, or avoiding changes to another agent's work.
---

# Worktree Guardian

Protect current work and use the existing native worktree owner. This package retains the complete `using-git-worktrees` and `finishing-a-development-branch` procedures from obra/superpowers stable v6.4.2, commit `8ca22dba9a94f28898bbce59f2537ff4d87c747d`, with the full MIT notice. The original procedures remain byte-for-byte in this package; the host qualifications below are a reversible adaptation, not historical authorship proof or a new worktree controller.

## Choose the exact workflow

- Before implementation or when isolation is requested, read the complete [using-git-worktrees procedure](references/using-git-worktrees.md).
- For integration, publication or retirement, read the complete [finishing-a-development-branch procedure](references/finishing-a-development-branch.md).
- For a read-only ownership inventory, use the scope and decision checks below. Do not create, move, reset, stash, merge, push or remove a worktree merely because this Skill was selected.

Read the applicable full procedure before executing that mode. Existing native platform worktree tools take precedence over an invented shell wrapper. Preserve a working native or repository-owned worktree setup; no new installer, scheduler, lane database or repository framework is introduced here.

## Establish real ownership before a change

1. Resolve the current top-level path, actual Git directory and common directory, branch or detached HEAD, and superproject. Different Git/common directories can mean a linked worktree or a submodule; verify rather than infer isolation from the directory name.
2. Read native `git worktree list --porcelain` and each affected checkout's complete tracked/untracked status. Enumerate that way and never by scanning repository roots: a linked worktree can live outside the repository family. Three roots hold them on this host — `~/projects/<repo>-worktrees/`, `~/projects/.claude/worktrees/`, and `~/.codex/worktrees/`, where Codex CLI creates one per parallel window sharing that repository's object store, so a checkout there is the same repository and not a copy that drifted. `~/.codex/config.toml` sets `worktree-auto-cleanup-enabled = false`, so closed windows leave their trees behind: 56 trees and 3.2 GB on 2026-12-14, the oldest from 11-06. Keep source changes, generated disposable files, user-owned state, foreign work and unknown ownership separate. Clean or old does not mean abandoned; a dirty tree in any of these roots holds work nobody has committed, which no commit-only backup covers.
3. Identify the native platform attachment or explicit task owner, current users/holders, exact base and provider. A path under `.worktrees` is not ownership proof; a path elsewhere is not automatically foreign.
4. Before writing, preview the exact source, destination parent and destination path, selected refs/files, preserved siblings and reversible preimage. Use original native operations; do not move Git internals or copy an embedded `.git` directory.
5. If ownership, concurrent changes or the target branch is ambiguous, stop that change with the exact gap. Continue unrelated authorized work without seizing the foreign lane.

## Creation and implementation qualifications

Follow the complete creation procedure with these current-authority qualifications:

- An existing isolated lane is reused. Creation needs the user's actual isolation request or standing authorized lane policy, not this Skill's presence.
- Native app/platform worktree creation is preferred. Otherwise use `git worktree add` under the current declared repository layout. The publisher's fallback `.worktrees` location does not override an explicit repo-first/sibling layout.
- Ignore checks apply to an approved project-local worktree directory. A failed check is a proposed configuration change, not authority to edit and commit `.gitignore` automatically.
- Inspect the repository's locked tasks, Python/runtime constraints and installation owner before setup. The publisher's `npm install`, Poetry and similar examples are not automatic dependency-install authority; skip irrelevant setup and use existing declarative/native tasks.
- Verify the actual baseline and preserve pre-existing failures. No stash, reset, forced checkout, source rewrite or permission escalation hides them. Work only on the authorized task's files.

## Integration, publication and retirement qualifications

Follow the complete finish procedure, while preserving these exact boundaries:

- Bind validation to the actual tree/HEAD, approved acceptance and intended target. Source, local merge, remote push, release and active consumer are separate states.
- Honor an explicit current user integration/publication choice. If none exists, ask before merge, push, release or disposal. The publisher's menu does not revoke an already explicit choice or grant a missing one.
- Inspect the destination branch's clean/dirty state and exact source/base relation before integration. Use the repository's current native governance and signing configuration; do not force, rewrite history or change credentials/models.
- For multiple forges, verify each provider independently. Equal trees do not prove identical commits, reviews, CI, signatures or releases.
- Retire only a precisely owned, authorized lane with no active users/holders and proved absorption or redundancy. Check ancestry or exact patch equivalence against its intended provider; unpushed, dirty, unknown or foreign work is preserved until explicitly resolved.
- Use the platform's original archive/exit tool for platform-owned lanes, or `git worktree remove` for qualified Git-owned lanes. Never delete the checkout with a generic recursive removal or force a refused operation. Do not run global `git worktree prune` just to remove one registration.
- Delete a branch only after its exact commits are preserved and its removal is authorized. Preserve immutable evidence and recovery material. Metadata-only credential/store housekeeping never reads or hashes private values.

## Acceptance and handoff

A completed batch proves the exact target content, native registration/ref state, preserved sibling files, current reader where applicable and absence of only the named disposable residue. A successful source test or clean checkout alone is not publication, task benefit or complete workstation recovery.

Report facts, evidence, unproved items and next action. Record existing task/lane owners and rollback; do not add another progress ledger or declare unknown work disposable.
