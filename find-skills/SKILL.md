---
name: find-skills
description: Use when a user asks to find an existing agent skill or explore whether a specialized capability already exists.
---

# Find Skills

This skill helps you discover skills from the open agent skills ecosystem and prepare a source-backed installation decision. Discovery is read-only; installation, updates and projection remain with the designated native package owner.

## When to Use This Skill

Use this skill when the user:

- Asks "how do I do X" where X might be a common task with an existing skill
- Says "find a skill for X" or "is there a skill for X"
- Asks "can you do X" where X is a specialized capability
- Expresses interest in extending agent capabilities
- Wants to search for tools, templates, or workflows
- Mentions they wish they had help with a specific domain (design, testing, deployment, etc.)

## What is the Skills CLI?

The official Skills CLI (`skills`) searches the open agent skills ecosystem. Use the already installed executable; do not download another CLI through `npx`. Skills are modular packages that extend agent capabilities with specialized knowledge, workflows, and tools. The designated Skills Manager owns this workstation's selected deployments; the discovery CLI does not replace it.

**Key commands:**

- `skills find [query] [--owner <owner>]` - Search by keyword, optionally scoped to a GitHub owner.
- `skills add <package>` - Official installation syntax; use only when this installer is the reviewed owner for the exact package and targets.
- `skills-manager-cli skills install <reference>` - Stage a selected complete package through the existing Manager; no automatic `--sync`.
- `skills-manager-cli skills update <exact-skill>` - Review and update one selected package after source, consumer and rollback checks. Do not run an unattended bulk update.

**Browse skills at:** https://skills.sh/

## How to Help Users Find Skills

### Step 1: Understand What They Need

When a user asks for help with something, identify:

1. The domain (e.g., React, testing, design, deployment)
2. The specific task (e.g., writing tests, creating animations, reviewing PRs)
3. Whether this is a common enough task that a skill likely exists

### Step 2: Check the Leaderboard First

Before running a CLI search, check the [skills.sh leaderboard](https://skills.sh/) to see if a well-known skill already exists for the domain. The leaderboard ranks skills by reported total installs, surfacing popular options. Popularity is a discovery signal, not proof of source identity, safety or local task value. Read the complete candidate at a known revision.

For example, top skills for web development include:
- `vercel-labs/agent-skills` — React, Next.js, web design (100K+ installs each)
- `anthropics/skills` — Frontend design, document processing (100K+ installs)

These counts are publisher examples, not current observations; check the live source before reporting them as facts.

### Step 3: Search for Skills

If the leaderboard doesn't cover the user's need, run the find command:

```bash
skills find [query] [--owner <owner>]
```

For example:

- User asks "how do I make my React app faster?" → `skills find react performance`
- User asks "can you help me with PR reviews?" → `skills find pr review`
- User asks "I need to create a changelog" → `skills find changelog`

### Step 4: Verify Quality Before Recommending

**Do not recommend a skill based solely on search results.** Always verify:

1. **Source and completeness** — Read the full package, references, scripts, license and immutable revision. Compare the actual content and installation history; a same-name result is not proof of ancestry, and a local Add is not proof of independent authorship.
2. **Task fit and safety** — Compare the candidate with capabilities already installed, including its dependencies, external writes, credentials and permissions. A specialized same-name package may solve a different task.
3. **Maintenance and signals** — Check publisher activity, install counts and repository stars as supporting signals only. Do not accept or reject a package solely at a popularity threshold.
4. **Search coverage** — Inspect every returned exact-name result, not only the highest-installed entries. Try aliases, similar names and `--owner` queries; native catalogs may cap results. No hit in one list does not prove no upstream exists.

### Step 5: Present Options to the User

When you find relevant skills, present them to the user with:

1. The skill name and what it does
2. The install count and source
3. The designated owner's scoped install or update path, with affected consumers and rollback
4. A link to learn more at skills.sh

Example response:

```
I found a skill that might help! The "react-best-practices" skill provides
React and Next.js performance optimization guidelines from Vercel Engineering.
(185K installs)

Proposed source and Skill (not installed):
vercel-labs/agent-skills@react-best-practices

Stage the complete package with the existing Manager only after source, task, exact-target and rollback checks.

Learn more: https://skills.sh/vercel-labs/agent-skills/react-best-practices
```

The example count is illustrative. Report only measurements you actually checked.

### Step 6: Offer to Install

If installation is authorized, preserve the full current preimage and resolve the exact source package, target parent, selected consumers and native owner. Stage through that owner, preview the exact deployment, then verify package file hashes, modes, actual consumer loading and rollback. Keep native built-ins and agent-specific choices.

```bash
skills-manager-cli --skills-root <resolved-central-library> skills install <reviewed-package-reference>
skills-manager-cli --skills-root <resolved-central-library> skills deploy --dry-run --agent <selected-agent> <exact-skill>
```

This preview is not deployment or task acceptance. Do not add `--sync`, expose all agents, replace publisher instructions with a short summary, or invoke a global `skills add/update` as an automatic next step. Installation refusal or an auth failure stops the dependent operation without login or password retry loops.

## Common Skill Categories

When searching, consider these common categories:

| Category        | Example Queries                          |
| --------------- | ---------------------------------------- |
| Web Development | react, nextjs, typescript, css, tailwind |
| Testing         | testing, jest, playwright, e2e           |
| DevOps          | deploy, docker, kubernetes, ci-cd        |
| Documentation   | docs, readme, changelog, api-docs        |
| Code Quality    | review, lint, refactor, best-practices   |
| Design          | ui, ux, design-system, accessibility     |
| Productivity    | workflow, automation, git                |

## Tips for Effective Searches

1. **Use specific keywords**: "react testing" is better than just "testing"
2. **Try alternative terms**: If "deploy" doesn't work, try "deployment" or "ci-cd"
3. **Check popular sources**: Many skills come from `vercel-labs/agent-skills` or `ComposioHQ/awesome-claude-skills`. Also check applicable native agent catalogs and the named publisher rather than stopping at one market.

## When No Skills Are Found

If no relevant Skill was verified in the checked sources:

1. State which queries and catalogs were checked and that no matching source was verified within that scope; do not conclude that no upstream exists
2. Offer to help with the task directly using your general capabilities
3. If repeated work justifies a locally maintained Skill, use the existing native Skill creator and version its full source; do not call it an upstream original

Example:

```
I checked the named catalogs and queries for "xyz" but did not verify a matching source in those results.
I can still help you with this task directly! Would you like me to proceed?

If this is something you do often, a source-versioned local Skill may be worthwhile after broader name/alias and task-fit checks.
```
