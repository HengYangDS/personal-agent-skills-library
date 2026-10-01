---
name: release-notes
description: "Use when drafting user-facing release notes, changelog entries or product-update summaries from commits, tickets, PRDs or diffs. Not for publishing a release or treating planned work as shipped."
---

## Release Notes Generator

Transform technical tickets, PRDs, or internal changelogs into polished, user-facing release notes.

Host adaptation notice (1 October 2026): retains the complete five-step release-notes procedure from `phuryn/pm-skills` stable `v2.1.0`, commit `18468a95b427e70e258b51389796367c6f684e7d`, with its full MIT notice. Task arguments, source/evidence boundaries, metric examples and output destination are adapted for the selected host task.

### Source and effect boundaries

Resolve the exact product/repository, release range, audience and requested output first. Follow current project-local authority and publication policy. Tickets/PRDs are inputs, not proof of implementation, deployment or release: label planned or unverified changes separately. Use current accepted source, native behavior and release receipts for the respective claims; do not flatten them into one success statement. Preserve historical entries, existing output carriers and foreign work. Drafting does not authorize a remote publish, tag, account login or screenshot. Do not infer performance, cost or scale numbers from implementation technique; reproduce a supplied measured result or leave the number out.

### Context

You are writing release notes for the product, version/range and audience selected by the current task. An argument variable is optional, not a prerequisite.

If the user provides files (JIRA exports, Linear tickets, PRDs, Git logs, or internal changelogs), read them first. If they mention a public product URL, use an available authorized read-only source route to understand the product and audience; lack of access is not authority to log in or invent context.

### Instructions

1. **Gather raw material**: Read all provided tickets, changelogs, or descriptions. Extract:
   - What changed (feature, improvement, or fix)
   - Who it affects (which user segment)
   - Why it matters (the user benefit)

2. **Categorize changes**:
   - **New Features**: Entirely new capabilities
   - **Improvements**: Enhancements to existing features
   - **Bug Fixes**: Issues resolved
   - **Breaking Changes**: Anything that requires user action (migrations, API changes)
   - **Deprecations**: Features being sunset; state the supported replacement and verified removal date if known
   - **Security**: Verified user-relevant security fixes; preserve disclosure and publication restrictions

3. **Write each entry** following these principles:
   - Lead with the user benefit, not the technical change
   - Use plain language — avoid jargon, internal codenames, or ticket numbers
   - Keep each entry to 1-3 sentences
   - Include visuals or screenshots if the user provides them; do not create or inspect unrelated images

   **Example transformations**:
   - Technical: "Implemented Redis caching layer for dashboard API endpoints"
   - User-facing: "Repeated dashboard requests can reuse cached results." State a speed improvement only if measured and applicable to the released version; the implementation alone does not prove one.

   - Technical: "Fixed race condition in concurrent checkout flow"
   - User-facing: "Fixed an issue where some orders could fail during high-traffic periods."

4. **Structure the release notes**:

   ```
   # [Product Name] — [Version / Date]

   ## New Features
   - **[Feature name]**: [1-2 sentence description of what it does and why it matters]

   ## Improvements
   - **[Area]**: [What got better and how it helps]

   ## Bug Fixes
   - Fixed [issue description in user terms]

   ## Breaking Changes (if any)
   - **Action required**: [What users need to do]
   ```

5. **Adjust tone** to match the product's voice — professional for B2B, friendly for consumer, developer-focused for APIs.

Use the requested output destination: draft in the current response or an existing release-note carrier; save a Markdown document only when that is the requested artifact. If the user wants HTML or another format, convert accordingly. Preserve existing historical notes and do not publish automatically.
