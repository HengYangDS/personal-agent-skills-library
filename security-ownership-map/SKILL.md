---
name: "security-ownership-map"
description: "Analyze git repositories to build a security ownership topology (people-to-file), compute bus factor and sensitive-code ownership, and export CSV/JSON for graph databases and visualization. Trigger only when the user explicitly wants a security-oriented ownership or bus-factor analysis grounded in git history (for example: orphaned sensitive code, security maintainers, CODEOWNERS reality checks for risk, sensitive hotspots, or ownership clusters). Do not trigger for general maintainer lists or non-security ownership questions."
---

# Security Ownership Map

## Overview

Build a bipartite graph of people and files from git history, then compute ownership risk and export graph artifacts for Neo4j/Gephi. Also build a file co-change graph (Jaccard similarity on shared commits) to cluster files by how they move together while ignoring large, noisy commits.

## Codex host adaptation

This package measures historical Git touches, not access authority. Treat `hidden_owners` as a concentration signal; a CODEOWNERS drift claim additionally requires the actual CODEOWNERS rules and an independently verified person-to-group mapping. Confirm the repository, immutable HEAD, time window, and sensitive paths before interpreting results; recheck HEAD and unrelated dirty paths after execution.

Use the absolute directory containing this installed `SKILL.md` as `SKILL_DIR`; never assume the caller repository contains the bundled scripts. Use a project-locked Python 3.12 environment with `networkx`, or a separately reviewed, pinned, isolated environment. Do not run the publisher's global `pip install` instruction, implicitly fetch dependencies, or use bare host `python`. If a suitable runtime is unavailable, stop with that limitation.

Always pass an absolute `--out` inside a task-owned private directory outside the target repository; the bundled CLI's relative default is not admitted on this host. Set a caller-owned execution deadline and clean up the owned process if it expires. The outputs include Git names, emails, timezone fields, and potentially sensitive file paths: keep raw artifacts private, read bounded aggregate queries first, omit `--emit-commits` and GraphML unless requested, and remove raw artifacts after accepted aggregate evidence is retained. Do not publish identities or import the graph into Neo4j without an explicit user request and authorized scope. Preserve unrelated dirty files without reading, copying, hashing, or exporting their contents merely to claim no mutation. By default compare the immutable HEAD and dirty-path status before and after; if byte equality is not proven under separately authorized handling, state that limit instead of moving sensitive data. A rerun must query bounded aggregate output before cleanup; a successful build alone is not an accepted finding. Never retain raw Git identities or secret hashes in receipts.

In the examples below, `PYTHON` is the resolved approved interpreter, `SKILL_DIR` the selected installed package directory, `REPO` the absolute target checkout, and `PRIVATE_OUT` the absolute task-owned output directory with mode `0700`. These must be resolved before running; do not copy placeholder paths literally.

## Requirements

- Python 3.12 and `networkx` in the approved isolated or project-locked environment.
- Read-only Git access to the exact target repository; no credentials or network are needed for local analysis.

## Workflow

1. Scope the repo and time window (optional `--since/--until`).
2. Decide sensitivity rules (use defaults or provide a CSV config).
3. Build the ownership map with `scripts/run_ownership_map.py` (co-change graph is on by default; use `--cochange-max-files` to ignore supernode commits).
4. Communities are computed by default; graphml output is optional (`--graphml`).
5. Query the outputs with `scripts/query_ownership.py` for bounded JSON slices.
6. Retain only task-authorized aggregate evidence and remove raw identity-bearing outputs. Persist or visualize with `references/neo4j-import.md` only on explicit request.

By default, the co-change graph ignores common “glue” files (lockfiles, `.github/*`, editor config) so clusters reflect actual code movement instead of shared infra edits. Override with `--cochange-exclude` or `--no-default-cochange-excludes`. Dependabot commits are excluded by default; override with `--no-default-author-excludes` or add patterns via `--author-exclude-regex`.

If you want to exclude Linux build glue like `Kbuild` from co-change clustering, pass:

```bash
"$PYTHON" "$SKILL_DIR/scripts/run_ownership_map.py" \
  --repo "$REPO" \
  --out "$PRIVATE_OUT" \
  --cochange-exclude "**/Kbuild"
```

## Quick start

Run only after resolving `PYTHON`, `SKILL_DIR`, and `PRIVATE_OUT` as above:

```bash
"$PYTHON" "$SKILL_DIR/scripts/run_ownership_map.py" \
  --repo "$REPO" \
  --out "$PRIVATE_OUT" \
  --since "$SINCE" --until "$UNTIL"
```

Defaults: author identity, author date, and merge commits excluded. Use `--identity committer`, `--date-field committer`, or `--include-merges` if needed.

Example (override co-change excludes):

```bash
"$PYTHON" "$SKILL_DIR/scripts/run_ownership_map.py" \
  --repo "$REPO" \
  --out "$PRIVATE_OUT" \
  --cochange-exclude "**/Cargo.lock" \
  --cochange-exclude "**/.github/**" \
  --no-default-cochange-excludes
```

Communities are computed by default. To disable:

```bash
"$PYTHON" "$SKILL_DIR/scripts/run_ownership_map.py" \
  --repo "$REPO" \
  --out "$PRIVATE_OUT" \
  --no-communities
```

## Sensitivity rules

By default, the script flags common auth/crypto/secret paths. Override by providing a CSV file:

```
# pattern,tag,weight
**/auth/**,auth,1.0
**/crypto/**,crypto,1.0
**/*.pem,secrets,1.0
```

Use it with `--sensitive-config path/to/sensitive.csv`.

## Output artifacts

`$PRIVATE_OUT/` contains:

- `people.csv` (nodes: people)
- `files.csv` (nodes: files)
- `edges.csv` (edges: touches)
- `cochange_edges.csv` (file-to-file co-change edges with Jaccard weight; omitted with `--no-cochange`)
- `summary.json` (security ownership findings)
- `commits.jsonl` (optional, if `--emit-commits`)
- `communities.json` (computed by default from co-change edges when available; includes `maintainers` per community; disable with `--no-communities`)
- `cochange.graph.json` (NetworkX node-link JSON with `community_id` + `community_maintainers`; falls back to `ownership.graph.json` if no co-change edges)
- `ownership.graphml` / `cochange.graphml` (optional, if `--graphml`)

`people.csv` includes timezone detection based on author commit offsets: `primary_tz_offset`, `primary_tz_minutes`, and `timezone_offsets`.

## LLM query helper

The `people`, `person`, `hidden_owners`, and community-maintainer queries below expose identities. Run them only when the user explicitly requests person-level analysis and the scope permits disclosure; otherwise use bounded file counts and aggregate sections.

Use `scripts/query_ownership.py` to return small, JSON-bounded slices without loading the full graph into context.

Examples:

```bash
"$PYTHON" "$SKILL_DIR/scripts/query_ownership.py" --data-dir "$PRIVATE_OUT" people --limit 10
"$PYTHON" "$SKILL_DIR/scripts/query_ownership.py" --data-dir "$PRIVATE_OUT" files --tag auth --bus-factor-max 1
"$PYTHON" "$SKILL_DIR/scripts/query_ownership.py" --data-dir "$PRIVATE_OUT" person --person alice@corp --limit 10
"$PYTHON" "$SKILL_DIR/scripts/query_ownership.py" --data-dir "$PRIVATE_OUT" file --file crypto/tls
"$PYTHON" "$SKILL_DIR/scripts/query_ownership.py" --data-dir "$PRIVATE_OUT" cochange --file crypto/tls --limit 10
"$PYTHON" "$SKILL_DIR/scripts/query_ownership.py" --data-dir "$PRIVATE_OUT" summary --section orphaned_sensitive_code
"$PYTHON" "$SKILL_DIR/scripts/query_ownership.py" --data-dir "$PRIVATE_OUT" community --id 3
```

Use `--community-top-owners 5` (default) to control how many maintainers are stored per community.

## Basic security queries

Run these to answer common security ownership questions with bounded output:

```bash
# Orphaned sensitive code (stale + low bus factor)
"$PYTHON" "$SKILL_DIR/scripts/query_ownership.py" --data-dir "$PRIVATE_OUT" summary --section orphaned_sensitive_code

# Hidden owners for sensitive tags
"$PYTHON" "$SKILL_DIR/scripts/query_ownership.py" --data-dir "$PRIVATE_OUT" summary --section hidden_owners

# Sensitive hotspots with low bus factor
"$PYTHON" "$SKILL_DIR/scripts/query_ownership.py" --data-dir "$PRIVATE_OUT" summary --section bus_factor_hotspots

# Auth/crypto files with bus factor <= 1
"$PYTHON" "$SKILL_DIR/scripts/query_ownership.py" --data-dir "$PRIVATE_OUT" files --tag auth --bus-factor-max 1
"$PYTHON" "$SKILL_DIR/scripts/query_ownership.py" --data-dir "$PRIVATE_OUT" files --tag crypto --bus-factor-max 1

# Who is touching sensitive code the most
"$PYTHON" "$SKILL_DIR/scripts/query_ownership.py" --data-dir "$PRIVATE_OUT" people --sort sensitive_touches --limit 10

# Co-change neighbors (cluster hints for ownership drift)
"$PYTHON" "$SKILL_DIR/scripts/query_ownership.py" --data-dir "$PRIVATE_OUT" cochange --file path/to/file --min-jaccard 0.05 --limit 20

# Community maintainers (for a cluster)
"$PYTHON" "$SKILL_DIR/scripts/query_ownership.py" --data-dir "$PRIVATE_OUT" community --id 3

# Monthly maintainers for the community containing a file
"$PYTHON" "$SKILL_DIR/scripts/community_maintainers.py" \
  --data-dir "$PRIVATE_OUT" \
  --file network/card.c \
  --since 2025-01-01 \
  --top 5

# Quarterly buckets instead of monthly
"$PYTHON" "$SKILL_DIR/scripts/community_maintainers.py" \
  --data-dir "$PRIVATE_OUT" \
  --file network/card.c \
  --since 2025-01-01 \
  --bucket quarter \
  --top 5
```

Notes:
- Touches default to one authored commit (not per-file). Use `--touch-mode file` to count per-file touches.
- Use `--window-days 90` or `--weight recency --half-life-days 180` to smooth churn.
- Filter bots with `--ignore-author-regex '(bot|dependabot)'`.
- Use `--min-share 0.1` to show stable maintainers only.
- Use `--bucket quarter` for calendar quarter groupings.
- Use `--identity committer` or `--date-field committer` to switch from author attribution.
- Use `--include-merges` to include merge commits (excluded by default).

### Summary format (default)

Use this structure, add fields if needed:

```json
{
  "orphaned_sensitive_code": [
    {
      "path": "crypto/tls/handshake.rs",
      "last_security_touch": "2023-03-12T18:10:04+00:00",
      "bus_factor": 1
    }
  ],
  "hidden_owners": [
    {
      "person": "alice@corp",
      "controls": "63% of auth code"
    }
  ]
}
```

## Graph persistence

Only on an explicit, authorized request to persist the identity graph, read `references/neo4j-import.md` before loading CSVs into Neo4j. It includes constraints, import Cypher, and visualization tips.

## Notes

- `bus_factor_hotspots` in `summary.json` lists sensitive files with low bus factor; `orphaned_sensitive_code` is the stale subset.
- If `git log` is too large, narrow with `--since` or `--until`.
- Compare `summary.json` with CODEOWNERS as a risk lead; Git touches alone do not prove present maintainership or authority drift.
