---
name: knowledge-distillation-writer
description: >-
  Distill supplied discussion notes, project history, or text into durable,
  source-linked knowledge notes with atomic insights, decisions, arguments,
  caveats, and retrieval cues. Use for lessons learned and reusable knowledge;
  not ordinary meeting recaps, live status claims, or unrequested memory writes.
---

# Knowledge Distillation Writer

This maintained package retains the complete four-stage knowledge-distillation procedure from JaimeParker/stable-jarvis, commit `cb2c7078e8b76a3125ae504aeb1ffa9c1ee2dc4b`, with its original MIT notice. The full original and exact adaptation are retained in versioned provenance. This is a complete same-task forward replacement, not proof that the former local card originated in that repository.

## Scope and source authority

The supplied material and requested destination govern this work. Use an already available native reader or knowledge-store tool for the selected sources. The procedure can produce Markdown directly; it does not require Obsidian, another model, a new knowledge service, or access to historical conversations. Existing source, knowledge, decision, task, and memory owners remain authoritative.

Keep confirmed decisions, proposed ideas, current observations, disputed claims, and open questions distinct. Preserve source dates, citations, counterarguments, uncertainty, and freshness boundaries; a durable note does not make a drift-prone fact permanently true. Choose the lens, note count, length, and structure that fit the user's request. Ask only for consequential missing source or destination choices, not details the request already resolves. Writing guidance does not authorize additional source collection, publication, memory ingestion, index edits, or moving the input.

## Description

Distills a raw, text-based discussion (e.g., meeting notes, user-AI conversations in Markdown) into one or more structured, permanent 'evergreen' knowledge notes. This skill transforms a chronological 'fleeting note' into conceptual 'permanent notes', following the Zettelkasten/Evergreen methodology. It is designed to extract key insights, decisions, and concepts for a user's personal knowledge base (PKB).

**Trigger:** Use when the user wants to process a text-based discussion, conversation, or meeting notes to extract durable knowledge.

**Input:** User-supplied text or exact authorized source notes, files, or project artifacts; an Obsidian discussion note is one supported source, not a prerequisite.
**Output:** One or more source-linked, atomic knowledge notes with declarative titles. Return the complete notes inline unless the user has selected a writable destination. Relevant Maps of Content (MOCs) or equivalent indexes can be updated within that authorized destination; archive the source only when the user explicitly requests it.

---

## Workflow

Follow this 4-stage process to execute the skill.

### 1. Isolate the Source (Fleeting Note)

1.  **Confirm Source:** Identify the text or exact files already supplied for this task. If the intended source remains ambiguous, ask one concise question for the missing text or path. Do not scan a vault, session archive, or home directory to manufacture source material.
2.  **Read Content:** Read the complete selected material through its native reader. Treat it as a "fleeting note" for analysis, not as permission to delete or move it. Record the source identity and date; if an input is unavailable or truncated, preserve that gap rather than silently fill it.

### 2. Distill with AI-Powered Interrogation

1.  **Select Distillation Lens:** The goal is to extract specific types of insights, not just a generic summary. Apply the lens already implied by the user's goal; ask only when choosing among the following would materially change the result:
    *   **Core Concepts:** "Find the fundamental principles, arguments, and counter-arguments."
    *   **Outcomes & Decisions:** "Identify the central problem, the final decision, and any unresolved issues or action items."
    *   **Strategic Implications:** "Analyze the discussion for strategic trade-offs, risks, and long-term benefits."
2.  **Execute Distillation:** Apply the corresponding analytical instruction to the complete material from Step 1 in the current task. These prompts describe the work; they do not require calling another model or service.

    *   **If "Core Concepts":**
        > "Analyze this discussion and extract its core principles or 'atomic ideas' at the scope requested; one to three is a useful starting point, not a quota or ceiling. For each idea, provide a one-sentence summary. Then detail the supporting argument and any counterarguments that were raised. Format the output so it can be structured into 'Core Insight' and 'Supporting Arguments' sections."
    *   **If "Outcomes & Decisions":**
        > "Review this discussion transcript. Clearly separate the 'Problem', confirmed 'Final Decision' if any, proposals, and 'Action Items'. Explain only consensus supported by the source; record disagreement or no decision explicitly. List supported action items as a Markdown checklist, keeping unknown owners and dates unknown."
    *   **If "Strategic Implications":**
        > "Act as a CTO reviewing a technical discussion. Structure the output to clearly distinguish between 'Strategic Implications', 'Trade-offs', and 'Risks', based on the content of the discussion."

### 3. Synthesize New, Atomic Notes (Evergreen Notes)

1.  **Propose Title:** Based on the distilled output from the LLM, formulate a **declarative title** for a new, permanent note. The title should be a full sentence that captures the core insight (e.g., "Decoupling navigation and manipulation simplifies aerial grasping policies").
2.  **Resolve Title and Path:** Use the requested title and already selected canonical destination, or propose a declarative title in the inline result. Ask before a consequential unresolved write location; do not create another knowledge hierarchy or require confirmation of every routine title. An Obsidian folder such as `30 Zettelkasten/32 Permanent/` is only an example.
3.  **Structure Content:** Map the insights from the selected lens into the relevant sections of the complete template below. Follow an existing destination schema or the user's requested format when it differs. The retained `assets/knowledge-note.md` is an optional alternate starter, not authority to invent an owner, confidence level, review date, or next action.

    **Template:**
    ```markdown
    ---
    tags: [distilled-insight, relevant-topic-tags]
    date: {{current_date}}
    type: evergreen
    ---
    # {{The Declarative Title}}

    **TL;DR:** [Write a one-sentence summary of the core insight or decision.]

    ### Context / Problem
    [Based on the distilled output, briefly describe the context or the problem that was being discussed.]

    ### Core Insight / Decision
    [Place the primary distilled knowledge here. For 'Outcomes & Decisions', include the confirmed decision or clearly state that none was reached; distinguish proposals. For 'Core Concepts', state the principle and its scope.]

    ### Supporting Arguments / Caveats
    [Place secondary information here. For example, supporting arguments, counter-arguments, unresolved issues, or identified risks and trade-offs.]

    ---
    Source: {{exact source link or artifact reference, with source date}}
    ```
    The note date is its actual creation or revision date, not the date of every source event. Use real source links; do not fabricate a future archive location. Record freshness triggers for current facts only when supported or label them as proposed.
4.  **Write or Return Note:** Return the complete Markdown note, or use the existing native writer for the authorized destination. Before changing an existing note, read it completely and merge supported knowledge without erasing relevant evidence, conflicts, or history. After an authorized write, reread the saved note through that same native owner.

### 4. Integrate and, When Requested, Archive

1.  **Update MOCs:**
    *   **Search:** Within the selected knowledge store, use its existing index or native search to find relevant MOCs or equivalent topic indexes. No index is required for an inline deliverable.
    *   **Identify:** Select the already authorized relevant index; ask only if a consequential destination choice remains unresolved. Link to the canonical note rather than duplicate its content in several stores.
    *   **Patch:** Read the selected index, add the appropriate native link and a brief contextual summary, and verify the saved result. Preserve unrelated entries and privacy boundaries; inline link proposals are not completed index updates.
2.  **Archive Original Note Only When Requested:** Preserve the source by default. If the user explicitly requests archival, resolve the actual source and archive directory, check collisions and current references, preview the exact move, then use that store's supported move operation.
    *   **Destination Path:** The user-selected archive plus the original filename; `50 Archive/Discussions/` is only an Obsidian example.
    *   **Verification:** Confirm the complete destination and repaired source references before reporting the move. Do not claim archival from a proposed path or delete the original as a side effect of distillation.
3.  **Confirm Completion:** Report back to the user, confirming that:
    *   Which complete notes were returned or actually saved, with their source references.
    *   Which MOCs or indexes were actually updated, or which links remain proposals.
    *   Whether the source was preserved or an explicitly requested archive move was verified.
    *   What source gaps, disagreements, drift-prone facts, and unresolved decisions remain.
