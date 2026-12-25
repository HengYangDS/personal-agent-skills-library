#!/usr/bin/env python3
"""Apply staged skill-approval entries from $HERMES_HOME/pending/skills.

That queue is a human signature surface. Run this only once the owner has approved the
entries; dry run is the default, --write is what changes anything.

Usage:
    python3 scripts/apply-pending-skill.py <id-or-path> [<id>...] [--write]

The three things this refuses to guess at, each learned by losing a batch to it:

  * A patch must hit its anchor exactly once. Zero matches means an earlier edit in the
    same batch already consumed that anchor; several means the edit would land in a place
    the proposal never saw.
  * background_review re-proposes the same paragraph minutes later, so separate entries
    share one anchor. Only the latest proposal per anchor is applied; the rest are
    reported as superseded, because taking both restates one rule three times.
  * $HERMES_HOME/skills keeps archived copies under .archive/. A search that takes the
    first match by name edits the archive while the loader reads the live skill, so every
    hidden path component is excluded.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


SKILL_FILE = "SKILL.md"


def entry_path(raw: str) -> Path:
    p = Path(raw).expanduser()
    return p if p.suffix == ".json" else p.with_suffix(".json")


def live_skill_dir(skills_root: Path, name: str) -> Path | None:
    """The skill's real directory, never an archived copy."""
    for cand in skills_root.rglob(name):
        if not cand.is_dir() or not (cand / SKILL_FILE).is_file():
            continue
        if any(part.startswith(".") for part in cand.relative_to(skills_root).parts):
            continue
        return cand
    return None


def plan(entries):
    """Split operations into what to apply and what a newer copy replaces."""
    patches, other = {}, []
    for entry, path in entries:
        stamp = entry.get("created_at", 0)
        for index, op in enumerate(entry.get("payload", {}).get("operations", [])):
            if op.get("action") == "patch":
                key = (op.get("name", ""), op.get("file_path") or SKILL_FILE, op.get("old_string", ""))
                patches.setdefault(key, []).append((stamp, path, index, op))
            else:
                other.append((stamp, path, index, op))
    chosen, superseded = [], []
    for key, candidates in patches.items():
        candidates.sort(key=lambda c: c[0])
        chosen.append(candidates[-1])
        superseded.extend(candidates[:-1])
    chosen.sort(key=lambda c: c[0])
    return chosen, other, superseded


def apply_patch(skills_root: Path, name: str, rel: str, old: str, new: str, write: bool):
    """Return (state, detail); state is 'apply', 'plan' or 'skip'."""
    base = live_skill_dir(skills_root, name)
    if base is None:
        return "skip", f"no live skill named {name}"
    target = base / rel
    if not target.is_file():
        return "skip", f"{target.relative_to(skills_root)} does not exist"
    text = target.read_text(encoding="utf-8")
    hits = text.count(old)
    if hits != 1:
        return "skip", f"anchor occurs {hits}x in {target.relative_to(skills_root)}"
    if write:
        target.write_text(text.replace(old, new, 1), encoding="utf-8")
    return ("apply" if write else "plan"), f"{target.relative_to(skills_root)} {len(new) - len(old):+d} chars"

def apply_file_op(skills_root: Path, op: dict, write: bool):
    name = op.get("name", "")
    rel = op.get("file_path") or SKILL_FILE
    body = op.get("content") if op.get("action") == "create" else op.get("file_content")
    if body is None:
        return "skip", f"{name}: {op.get('action')} carries no body"
    base = live_skill_dir(skills_root, name)
    if base is None:
        if op.get("action") != "create":
            return "skip", f"{name}: skill absent, its supporting file has nowhere to go"
        target = skills_root / name / rel
        if write:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(body, encoding="utf-8")
        return ("apply" if write else "plan"), f"new skill {name}"
    target = base / rel
    if target.exists():
        return "skip", f"{target.relative_to(skills_root)} exists; a staged create must not overwrite it"
    if write:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(body, encoding="utf-8")
    return ("apply" if write else "plan"), f"{target.relative_to(skills_root)} {len(body)} chars"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entries", nargs="+", help="entry id or path, e.g. 699facee")
    ap.add_argument("--write", action="store_true", help="apply for real and consume the entries")
    ap.add_argument("--skills-root", type=Path, default=Path.home() / ".hermes/skills")
    ap.add_argument("--pending-root", type=Path, default=Path.home() / ".hermes/pending/skills")
    args = ap.parse_args()

    loaded = []
    unreadable = 0
    for raw in args.entries:
        p = entry_path(raw)
        if not p.is_absolute():
            p = args.pending_root / p.name
        if not p.is_file():
            print(f"  SKIP    no entry at {p}")
            unreadable += 1
            continue
        try:
            loaded.append((json.loads(p.read_text(encoding="utf-8")), p))
        except (json.JSONDecodeError, OSError) as exc:
            # A corrupt entry is a refusal, not a crash: the caller needs the other ids in the
            # same batch to still be examined.
            print(f"  SKIP    {p.name}: unreadable ({exc.__class__.__name__})")
            unreadable += 1
    if not loaded:
        print(f"nothing readable among {len(args.entries)} argument(s)")
        return 1

    chosen, other, superseded = plan(loaded)
    failures = unreadable
    # Which entries may be consumed: only those whose every operation was applied. Tracking
    # this per entry is what keeps a refused proposal in the queue — deleting on "was
    # selected" loses the one proposal a human still has to decide, which is worse than
    # leaving a resolved one behind.
    applied_here = {p for _s, p, _i, _o in superseded}
    dirty = set()

    for stamp, path, index, op in chosen:
        state, detail = apply_patch(
            args.skills_root, op.get("name", ""), op.get("file_path") or SKILL_FILE,
            op.get("old_string", ""), op.get("new_string", ""), args.write,
        )
        label = {"apply": "APPLIED", "plan": "WOULD APPLY", "skip": "SKIP"}[state]
        if state == "skip":
            failures += 1
            dirty.add(path)
        else:
            applied_here.add(path)
        print(f"  {label:12s} patch op{index} {detail}")

    # A create and the write_file that fills it can sit in one entry, so creations go first:
    # a supporting file whose skill the same batch is about to create is not "nowhere to go".
    ordered = sorted(other, key=lambda c: 0 if c[3].get("action") == "create" else 1)
    for stamp, path, index, op in ordered:
        state, detail = apply_file_op(args.skills_root, op, args.write)
        label = {"apply": "APPLIED", "plan": "WOULD APPLY", "skip": "SKIP"}[state]
        if state == "skip":
            failures += 1
            dirty.add(path)
        else:
            applied_here.add(path)
        print(f"  {label:12s} {op.get('action')} op{index} {detail}")

    for stamp, path, index, op in superseded:
        print(f"  SUPERSEDED   op{index} {op.get('name', '')} {op.get('file_path') or SKILL_FILE} (a later copy owns this anchor)")

    if args.write:
        consumed = []
        for entry, path in loaded:
            if path in applied_here and path not in dirty:
                path.unlink()
                consumed.append(path.name)
        kept = [p.name for _e, p in loaded if p.name not in consumed]
        print(f"\nconsumed {len(consumed)} of {len(loaded)} entr{'y' if len(loaded) == 1 else 'ies'}")
        if kept:
            print(f"kept (an operation was refused, decide it again): {', '.join(kept)}")
    else:
        print("\ndry run: pass --write to apply")
    print(f"refused or unhandled: {failures}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
