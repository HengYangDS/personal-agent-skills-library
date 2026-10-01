---
name: docs-whisperer
description: Use when reconstructing missing or stale documentation for an existing system, or checking developer docs, runbooks and API references against source and actual runtime evidence. Not for silently rewriting approved requirements or unrelated code fixes.
---

# Docs Whisperer

**Background:** load the existing `technical-writing-architect` package for full kind, truth, style and prose-review guidance when it is selected and available. If not available, disclose that reader boundary and preserve current project policy; do not install another writing suite.

Host adaptation (1 October 2026): based on the complete `documenting-legacy-codebases` and `documenting-contracts` procedures from `riekelt/technical-writer` stable `v1.8.4`, commit `85e53729dd959a2795d593d6769068e342cf3486`. All survey, surface-depth, evidence, reachability, document-kind, quirks, coverage and assembly phases remain. Shared writing truth/style live at the existing foundation owner; exact carriers, source/runtime authority and delegation rules are adapted without creating another documentation framework.

Resolve the requested document tree or exact file, source/runtime scope, project-local policy and allowed outputs first. A documentation task permits only the selected document repair, not code, service, account, memory or unrelated image operations. Preserve generated shapes, accepted intent and dated history. Use the existing task/review/evidence carrier; create a separate coverage tree or findings file only when the task actually requests and owns it.

## Overview

Source read at a fixed revision proves implementation at that revision; native runtime evidence proves installed behavior in its observed context. Names, comments, old documents, diagrams and recollection are testimony that needs verification. Core principle: **describe how the system works and what to look out for, verified against the code; explicit project policy controls intended commitments, while code and native evidence establish their respective observed states.** The deliverable is a docs tree the next engineer trusts and the next refactor leaves untouched: only changed behavior or a new feature sends anyone back to edit it.

## When to invoke, and not

Invoke when documenting a system that exists and is under-documented: an inherited or acquired codebase, a system whose authors left, a docs tree that no longer matches the code. A "what does this actually do" investigation that must end in documents also qualifies. For documentation accompanying an authorized change, apply only the relevant survey/verification phases to that changed surface; the existing foundation and output owner cover drafting. Not for arguing an implementation rewrite, which belongs to the requested design owner. And not for fixing what the grounding finds: the code fix sits outside this plugin; noting the oddity does not (see quirks and defects).

## Survey before prose

Do not start writing at the first interesting file. First enumerate the system's surfaces:

- **Entry points and processes**: executables, services, scheduled jobs, queue consumers, request handlers.
- **Commands and endpoints**: everything an operator or client can invoke.
- **Configuration**: every key, flag, and environment variable the code reads.
- **Data**: schemas, tables, migrations, files on disk, external stores.
- **Integrations**: every external system touched, with direction and protocol.
- **Build and deploy**: how the artifact is produced and where it lands.

Each count is a claim: apply the selected foundation's truth reference, print the command, bind it to the exact requested commit or installed/runtime context, and date mutable observations. Commands, counts, dates and scope land in the existing requested evidence carrier; the document states what that evidence supports. A single-file repair does not require a new coverage ledger. Derive the docs tree from the inventory, not from reading order.

## Depth follows the surface

The tree describes the generic system; the code states its own implementation, and prose never re-documents it. Kind decides the depth:

- **Contract surfaces are exhaustive.** What outside parties bind to and cannot read the code for: HTTP endpoints, message payloads, commands, file formats, config keys. These are reference kind, so the core Reference rule applies: every endpoint, every field, every key. [`references/documenting-contracts.md`](references/documenting-contracts.md) carries the complete template for endpoints, messages, commands, and payloads; config keys follow the core Reference rule in `config-reference.md`.
- **Internals get the gist.** A descriptive document states the mechanism and its consequences ("the store is append-only; reads take the tip of the chain; an update replaces the whole record"). The classes, database keys, mappings, and call chains that implement the mechanism stay in the code.
- **The refactor test.** A finished document sits still while the code is refactored, and changes only when behavior changes or a feature lands. A sentence that a rename would falsify (a method name, a line number, a list of classes) is implementation detail in prose form; lift it to the behavior it implements or cut it.
- **Prose carries no code references.** A document names the module or path it describes once, in its opening: the drift anchor the selected foundation's truth reference requires. Running prose stays free of paths, class names, and line numbers; exact `file:line` belongs in the existing evidence or findings carrier where the owner can act on it; keep necessary operational paths in reference/runbook material.
- **The boundary check:** a paragraph that only helps a reader who already has the file open is transcription; delete it or reduce it to its anchor. A detail that survives the check is usually a quirk, and quirks are content (below).

## The evidence hierarchy

What a claim may rest on before it is written, in descending order of trust. The hierarchy binds the writer's verification; the page shows one opening anchor per document, and the depth rules above decide the rest:

1. **Selected source/runtime owner.** Read code at the exact revision for source behavior and the actual native consumer for installed behavior. Project policy controls normative intent; there is no universal code-over-spec or source-over-runtime precedence.
2. **Tests that cover the path.** Test source states expected behavior; only an executed result proves the selected check ran. It does not by itself establish production wiring or remote acceptance.
3. **Runtime evidence**, where it exists and reading it is authorized and safe: narrow metadata, exact native configuration and bounded traces. Preserve secret values and private data; date the context because it is perishable.
4. **Commit history.** Evidence for the historical document and for when behavior changed; never a substitute for reading the current code.
5. **Names, comments, existing docs, and human memory.** Testimony: quote it, verify it, and only then repeat it. When a name contradicts the behavior, document the behavior and call out the contradiction; the reader who greps the name must land on the warning.

A briefing from the previous owner, an architecture diagram, a "the sync service handles that" all get verified in code before they enter a document; only what the selected source/runtime evidence confirms is asserted; missing evidence is disclosed.

## Dead or alive

Code that looks load-bearing can be unreachable, and code that looks dead can be the production path. Never assume; prove:

- **Alive** is shown by wiring: the reference search, the registration (dependency container, router, scheduler, exported symbol), and where checkable the runtime trace.
- **Dead** requires scoped wiring/registration/reference evidence, with dynamic and external consumers accounted for. A no-hit text search alone cannot prove global absence; name the checked boundary and remaining possible consumers.
- **Dormant** is its own state: wired but disabled, or reachable only from a dead path. Describe it in the past tense or with an explicit wired-but-disabled qualifier; the tense rule in the selected foundation's truth reference forbids present-tense prose about code that cannot currently run.
- **Config keys are checked for binding.** A key the code never reads is a dead knob. The config reference marks it dead.

The proof and its command go in the existing requested evidence carrier; the document states the bounded outcome. Dead code earns prose only where a reader would trip over it, and that mention is a quirk.

## Kind discipline while grounding

The core skill's classification table governs every document you touch or create. Reference kind is settled by the depth rules above, and a runbook you touch follows the selected foundation/runbook owner; the remaining kinds:

- **Descriptive documents match the code's behavior exactly**, in current tense, each naming the code it describes in its opening so drift checks have an anchor (the selected foundation's truth reference).
- **Normative documents found violated are never watered down.** When the code breaks a stated contract, the contract stands, and the violation goes in the findings note. Writing "the system does X" where X is a bug, without flagging it, canonizes the bug as specification.
- **History is excavated and labeled.** What `git log` shows goes in the historical document as history. Inferred intent ("this appears to have been a workaround for...") is labeled as inference and carries what it is inferred from.
- **Obsolete documents get a banner**, never silent deletion, per the core classification rule; the owner decides removal.

## Quirks and defects

- **Quirks are content.** Surprising but real behavior is the "what to look out for" the tree exists to carry: an update that replaces the whole record, a table that breaks the pattern. A quirk goes in the owning document, stated plainly as behavior, however odd it looks.
- **Defects are noted, not hunted.** The campaign documents; it does not audit. Something that looks broken (a swallowed error, a gate that cannot fire) is still documented as the behavior it actually has. The suspicion itself gets one line with `file:line` in the findings note for the owner to pick up, and the documents link that line rather than repeating it: no severity triage, no verification pipeline. Judging and fixing belong to the owner, and an audit is its own engagement.
- **Deliberate or broken is often undecidable from the code alone.** Do not decide it: state the behavior, mark the intent unknown, and let the owner classify.
- The read-only rule below applies even to a typo: note it, never fix it mid-campaign.

## Coverage and review evidence

Use the one existing task/review/evidence owner. For a requested whole-tree campaign without such a carrier, `coverage.md` is an optional native document, not a mandatory second ledger:

- Documented counts against the inventory denominators, per surface, each with its command and date.
- Per-document status: distinguish drafted, self-reviewed and independently reviewed. Independent acceptance requires an actual second reader; absent capacity is a limit, not permission to call self-review independent.
- Work lands in the ledger before anyone builds on it: a writer's report that a document is grounded is a claim, and the ledger entry points at the document and its review.
- On interruption, the ledger states exactly what is done and what is outstanding, so the resumer redoes nothing and skips nothing.
- When several writers ground documents in parallel, one writer owns each document; two writers in one document produce a merge that re-decides both halves.

## Campaign execution

Keep the full survey, grounding, review and assembly sequence. A bounded single-document repair runs these phases on its selected surface; a requested whole-system campaign may parallelize only with explicit task or applicable native Skill authorization. Keep one writer per document and actual installed model ownership; do not force a new orchestration plugin or model setting.

1. **Survey.** Enumerate each in-scope surface with exact commands, source/runtime identity and current denominators. Independent authorized enumerators may return separate facts.
2. **Merge and plan.** Dedupe inventories and derive the requested document shape. Resolve one progress/evidence owner before writing; don't derive structure from file-reading order.
3. **Ground and review.** Compare each document with its actual source and consumer evidence; preserve unrelated source and approved prose. A reviewer must see the complete material and report concrete defects. After two failed same-boundary attempts, rescope or disclose the hold rather than launch equivalent retries.
4. **Assemble.** Build overview/index and cross-references from accepted leaves. Trace a real scenario end to end across relevant subsystem boundaries. Diagram only a requested semantic flow; rendering and natural Skill benefit remain separate evidence.

## The docs tree

Shape the tree from the inventory; a serviceable default:

```
docs/
  README.md            # index of this tree, one line per document, how to read this
                       # (confidence tiers: Measured / Sourced / Estimated)
  overview.md          # system boundary and the real dependency map, from imports and
                       # wiring, never from an old diagram
  <subsystem>.md       # one descriptive doc per subsystem; its module named once
                       # in the opening, no code references in the prose
  config-reference.md  # every key with default, binding evidence, and Usage; dead
                       # knobs marked dead
  api-reference.md     # every endpoint, command, and message payload, written
                       # per documenting-contracts; file formats included
  integrations.md      # every external system, direction, protocol, failure behavior
  data-model.md        # what is stored, who owns it, its lifecycle, and its
                       # quirks; the migrations own the columns and keys
  processes.md         # the end-to-end business processes: prose with the
                       # diagrams in diagrams/ (see diagramming-processes)
  diagrams/            # one source file per process, plus the diagram index
  history.md           # what git log shows, dated; inference labeled as inference
  findings.md          # the findings note: suspected defects, one line each with
                       # file:line, for the owner
  coverage.md          # the coverage ledger: denominators, counts, per-document status
  unknowns.md          # what was not determined, and what was checked before giving up
```

Record unknowns in the selected carrier, including the scope checked. A separate unknowns document is optional for a requested tree; do not create an empty file or claim no unknowns without evidence.

## Rules

- **The documentation task is read-only on implementation.** Only authorized document/evidence outputs may change; discovered code defects go to the existing owner and are not silently fixed.
- **No delivery narrative.** The tree describes the system, not the campaign that documented it; the campaign lives in its existing task/evidence carrier and the commits, per the core hard rules.
- **Extend the owner** (core skill, read-first rule): a legacy campaign that starts a rival beside the one good living document makes the tree worse; ground and extend that document instead.
