# Operating Contract — Ponytail Review

## Intake

**Inputs:** the change the user names (diff, branch, PR or files; otherwise the
uncommitted changes, or the last commit when there are none), project
instructions, and evidence of actual callers, tests and expected load.

**Output:** the report format in `SKILL.md`: numbered findings that say what
goes wrong and how to fix it, ending with the verdict line, the lean line when
lean findings exist, and `Not checked:` when something mattered and could not
be checked.

## Procedure

1. Review what the user named, or the default the publisher entry sets; do not
   widen the review to unrelated code.
2. Trace each finding to evidence: a caller, a test, a configuration consumer,
   a dependency or the stated load. Do not infer a bug, dead code or load from
   appearance alone.
3. Order findings as the publisher entry does: correct, safe, holds under load,
   tested, fast, lean.
4. Retain smoke tests and assertions unless independent evidence shows they are
   obsolete.
5. Report once; do not apply edits or broaden scope.

## Evidence and stop conditions

Stop and say so when the diff or base is unavailable, or when generated or
vendor code makes ownership unclear. Name the load you assumed. A finding is
not authority to change code. Record the precise path and line and the evidence
used; do not manufacture usage, load or test facts.
