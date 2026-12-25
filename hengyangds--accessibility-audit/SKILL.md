---
name: accessibility-audit
description: "Use when auditing UI accessibility, WCAG criteria, keyboard and focus behavior, contrast, labels, screen-reader semantics, or a remediation plan; not as proof of legal or whole-product conformance from a screenshot or source-only review."
---

# Accessibility Audit Skill

Host adaptation (1 October 2026) of the complete `mohitagw15856/pm-claude-skills` v80.2.0 procedure at `2335f59c5cd370cafd928b0e91015338a6ec18c6`, with the original MIT notice retained. Keeps every audit mode, report category, remediation and quality procedure; corrects standards/evidence and implicit tool acquisition below. This is a forward replacement, not proof of the previous local card's historical ancestry.

This skill produces a structured accessibility audit based on WCAG 2.2 guidelines. It covers visual, motor, cognitive, and screen reader accessibility — with prioritised remediation for each issue found.

## Required Inputs

Resolve these from the request and exact target first. If any other item is missing, still produce the complete audit: fill the gap with a reasonable assumption marked *(assumed, confirm)* and list those assumptions at the end. Ask first only when the audited target itself is missing:
- **What is being audited** (screen, component, full product, design spec)
- **Description or image** of the UI
- **Target WCAG version and level** (A / AA / AAA — use WCAG 2.2 AA as a technical review baseline only when none is specified; applicable legal obligations need their actual jurisdiction and contract)
- **Known assistive technology users?** (Yes/No — if yes, which: screen reader / switch access / voice control / magnification)
- **Platform** (Web / iOS / Android / Desktop app)

## Programmatic Helper

Contrast ratios cannot be eyeballed. `#777777` on white is about 4.478:1 (fails normal-text AA) while `#767676` is about 4.542:1 (passes); never round a failing value up to the threshold. Use an already installed browser or contrast tool to obtain actual foreground/background, opacity, font size/weight and state before calculating. Do not download `notugly`, axe, Lighthouse, a plugin or another runtime merely because the publisher lists it.

For WCAG 2.x sRGB contrast, normalize each channel to [0, 1], linearize with `c / 12.92` when `c <= 0.04045`, otherwise `((c + 0.055) / 1.055) ** 2.4`; relative luminance is `0.2126 R + 0.7152 G + 0.0722 B`, and contrast is `(L_lighter + 0.05) / (L_darker + 0.05)`. Resolve actual compositing and nonuniform backgrounds; APCA is a separate metric, not a substitute for WCAG 2.2 SC 1.4.3 or 1.4.11.

For those contrast criteria, each applicable finding carries measured input values, state, method, unrounded ratio and threshold. A screenshot or source token without the rendered styles remains unmeasured, not a pass/fail finding. Prefer a native semantic control before adding ARIA, and preserve the existing project/issue owner. Source review, DOM inspection, computed measurements, keyboard testing and assistive-technology testing are separate evidence.

Do not change a foreign UI, create tickets, upload private screenshots, start a service, install tools or take over the user's foreground without the exact task authorization. Record unavailable checks rather than replacing them with an estimate.

## Output Structure

---

# Accessibility Audit: [Component or Screen Name]
**Target standard:** WCAG 2.2 Level [AA]
**Platform:** [Platform]
**Date:** [Date]

---

## Audit Summary

| Category | Issues Found | Critical | Moderate | Minor |
|---|---|---|---|---|
| Perceivable | | | | |
| Operable | | | | |
| Understandable | | | | |
| Robust | | | | |
| **Total** | | | | |

**Assessment status:** Verified failures in tested scope / No failures observed in tested scope / Incomplete assessment
**Evidence scope:** [Source, DOM, measured styles, keyboard, screen reader; exact states/pages tested]
**Untested or not applicable:** [Criterion and reason]. This report does not by itself establish full-page, complete-process, whole-product or legal conformance.

---

## Perceivable

### 1.1 Text Alternatives
- [ ] All images have descriptive alt text (not filename or "image")
- [ ] Decorative images have `alt=""` to be skipped by screen readers
- [ ] Icons without visible labels have accessible names
- [ ] Complex images (charts, diagrams) have extended descriptions

**Issues found:** [List specific issues or "None"]

### 1.3 Adaptable
- [ ] Content structure uses semantic HTML (headings, lists, landmarks) — not just visual formatting
- [ ] Reading order in DOM matches visual order
- [ ] Form inputs have associated labels (not placeholder text as label)
- [ ] Data tables have proper headers and scope

**Issues found:**

### 1.4 Distinguishable
- [ ] Text contrast ratio ≥ 4.5:1 (normal text), or ≥ 3:1 for large text: at least 18pt (24 CSS px) regular or 14pt (about 18.67 CSS px) bold; record actual size/weight and applicable SC 1.4.3 exceptions
- [ ] Necessary visual boundaries/states of author-styled UI components and required graphical objects meet ≥ 3:1 against adjacent colors under SC 1.4.11; record applicable exceptions instead of applying a blanket text rule
- [ ] Information is not conveyed by colour alone
- [ ] Text can be resized to 200% without loss of content under SC 1.4.4
- [ ] Check reflow at 320 CSS px width / 400% zoom and text-spacing overrides where applicable; record the SC 1.4.10 two-dimensional-content exception rather than banning all horizontal scroll
- [ ] If audio starts automatically for more than 3 seconds, provide the independent pause/stop or volume control required by SC 1.4.2; do not confuse a design preference with that criterion

**Issues found:**

---

## Operable

### 2.1 Keyboard Accessible
- [ ] All interactive elements are reachable by keyboard (Tab key)
- [ ] No keyboard traps
- [ ] Custom components have keyboard interactions (arrow keys for menus, Escape to close modals)
- [ ] Skip navigation link available for pages with repeated navigation

**Issues found:**

### 2.4 Navigable
- [ ] Focus is visible (not removed with `outline: none` without replacement); focused controls are not entirely obscured by author-created content under SC 2.4.11
- [ ] Focus order is logical and predictable
- [ ] Page/screen has a descriptive title
- [ ] Link purpose is determinable from link text and programmatically determined context under SC 2.4.4; prefer specific wording, but do not invent an AA failure solely from the words "read more"
- [ ] Headings and labels convey the intended structure and purpose; record semantic relationship failures under SC 1.3.1 / 2.4.6, not an automatic failure for every skipped visual heading level

**Issues found:**

### 2.5 Input Modalities
- [ ] Under WCAG 2.2 AA SC 2.5.8, pointer targets are at least 24×24 CSS px, or qualify for its spacing, equivalent, inline, user-agent-control or essential exception; verify actual geometry
- [ ] 44×44 CSS px is the stronger SC 2.5.5 AAA target (with its own exceptions), not a universal AA failure threshold
- [ ] Verify dragging alternatives under SC 2.5.7 where applicable; a passing touch size does not prove keyboard operability
- [ ] No functionality requires complex gestures (pinch, multi-touch) without a simple alternative
- [ ] Motion or dragging interactions have button alternatives

**Issues found:**

---

## Understandable

### 3.1 Readable
- [ ] Language of the page is set (`lang` attribute)
- [ ] Unusual words, abbreviations, or jargon are explained

### 3.2 Predictable
- [ ] Navigation is consistent across screens
- [ ] Components behave consistently (same button does the same thing)
- [ ] No unexpected context changes on focus or input

### 3.3 Input Assistance
- [ ] Error messages identify the field and describe the error in plain language (not just "Invalid input")
- [ ] Required fields are labelled (not just with colour or asterisk alone)
- [ ] Forms provide suggestions for correcting errors where possible
- [ ] Check accessible authentication under SC 3.3.8 when the scoped flow includes authentication; do not assume this criterion applies to every component

**Issues found:**

---

## Robust

### 4.1 Compatible
- [ ] Names, roles, values and status relationships are valid; general HTML validation remains useful practice, but removed SC 4.1.1 is not a WCAG 2.2 conformance failure on its own
- [ ] ARIA roles and attributes are used correctly (not to fix broken semantics)
- [ ] Status messages (success, error, loading) are announced to screen readers without focus change

**Issues found:**

---

## Prioritised Remediation List

| Priority | Issue | WCAG Criterion | Fix | Effort |
|---|---|---|---|---|
| 🔴 Critical | [Issue] | [e.g. 1.4.3 Contrast] | [Specific fix] | [Low/Med/High] |
| 🟡 Moderate | [Issue] | | | |
| 🟢 Minor | [Issue] | | | |

**Priority definitions:**
- 🔴 Critical: Blocks an actual required task for users with disabilities; prioritize under the existing release/remediation owner. Applicable legal risk needs separately established context.
- 🟡 Moderate: Significant friction. Prioritize in the current remediation owner's plan.
- 🟢 Minor: Best practice. Address in roadmap.

---

## Quick Wins (Estimate from the actual implementation)

[List any issues that are trivially fixable — e.g. adding alt text, fixing contrast with a colour swap, adding a `lang` attribute. These are easy to ship immediately.]

---

## Testing Recommendations

- **Manual keyboard test:** Tab through the entire flow. Can you complete every task without a mouse?
- **Screen reader test:** VoiceOver (Mac/iOS), NVDA or JAWS (Windows). Is every piece of content and every action accessible?
- **Colour contrast check:** Use a currently admitted native checker or the sRGB method above; optional Stark/WebAIM use does not authorize a new installation or private-design upload
- **Automated scan:** Use an existing admitted Axe, Lighthouse or equivalent runner if available. It covers only its supported checks; no fixed coverage percentage or clean scan establishes conformance.

---

## Quality Checks

- [ ] Issues are mapped to specific WCAG criteria
- [ ] Every critical issue has a specific fix recommendation
- [ ] Quick wins are separated from larger fixes
- [ ] Effort estimates are included for prioritisation, with unknowns explicit rather than invented durations
- [ ] Each scoped criterion/state is Pass, Fail, Not tested, or Not applicable with evidence and reason
- [ ] Cross-check the applicable complete WCAG version: this checklist is not an exhaustive conformance certificate; conformance requires full pages and complete processes
- [ ] Testing recommendations are included

## Anti-Patterns

- [ ] Do not rely solely on automated scanning tools or their publisher coverage estimates; record which manual keyboard and screen reader checks were actually completed and which remain unavailable
- [ ] Do not label an issue "minor" simply because it only affects a small percentage of users — for those users it may block all access
- [ ] Do not add ARIA roles to fix broken semantics — use correct semantic HTML first; ARIA is a last resort
- [ ] Do not confuse colour contrast of text with colour contrast of UI components — they have different minimum ratios (4.5:1 vs 3:1)
- [ ] Do not audit only the happy path — error states, empty states, and loading states must also meet accessibility requirements

## Example Trigger Phrases

- "Audit this design for accessibility"
- "Check WCAG compliance for [screen/component]"
- "Give me an a11y audit of [UI description]"
- "What accessibility issues does this design have?"

## Standards and acceptance

Use the requested platform standard; WCAG is a technical web-content standard, not an automatic legal conclusion for every native App. For WCAG 2.2, the normative [Recommendation](https://www.w3.org/TR/WCAG22/) owns success criteria, exceptions, full-page and complete-process conformance. The WAI explanations for [SC 2.5.8](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html), [SC 2.5.5](https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced.html), and [SC 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) clarify the corrected thresholds above. A source-only/modal review names probable defects and runtime checks still required; retest exact issues after an authorized repair using the existing runner. Never label untested screen-reader or focus behavior as observed.
