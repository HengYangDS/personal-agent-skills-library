# Native Configuration Validation

Use the current repository/product's own schema and validators first. For an isolated metadata task, the already installed Python runtime may provide `tomllib`, PyYAML and Pydantic. Verify their exact installation owner and versions; do not install another validator solely for a grade or change project Python constraints.

## Parsing, typing and semantics are separate

1. Parse the exact supplied JSON/TOML/YAML bytes with the installed native reader. YAML `${NAME}` remains a literal unless the actual owner implements interpolation. Reject parser errors; do not silently strip invalid fields or recover by rewriting a configuration.
2. Validate declared types and required fields against the existing contract. Pydantic's `TypeAdapter.validate_python` or `BaseModel.model_validate` can perform a strict check. No universal schema or validation framework is created by this guide.
3. Compare semantics with native status and actual consumers: selected profile, canonical root, IDs, source revisions, enabled state and real literal links. A readable or type-correct file can still select a different namespace or disagree with deployment state.
4. Preserve unrelated supported fields. Validation is not authority to materialize defaults, lower stricter settings, replace explicit choices or amend an approved contract. Use only supported native writers after an exact preview.

## Redacted Pydantic errors

For a contract-specific model, set `ConfigDict(strict=True, hide_input_in_errors=True)` as appropriate. Do not serialize the model or raw exception when it contains secrets. If using `ValidationError.errors`, explicitly pass `include_input=False`, `include_context=False` and `include_url=False`; `hide_input_in_errors` alone does not remove inputs from that structured method. Project safe field locations and error types only, without values or credential fragments.

## Workstation native metadata task

Resolve the original Skills Manager through its complete installed `manage-skills` Skill. Use its printed CLI, `--json` and the canonical physical `--skills-root`; `repo status`, `agents list` and `skills list` are the runtime metadata owner. Read only the non-secret native `repo-config.json` root selection and the existing `deployment-targets.json` recovery map when relevant.

Compare `repo_path`/canonical `skills_dir` and native state-namespace resolution; do not repair a mismatch by editing database rows or copying a database. Compare every recovery row's ID/name/source/selected targets to current native metadata and every actual link. Count shared compatibility discovery separately. Native settings, credentials, hooks, source files, runtime acceptance and running UI remain separate claims.

Positive controls use the real current files/native results. Synthetic wrong-root, duplicate-ID/target, malformed-number and missing-field controls must fail the relevant check, even when JSON/YAML parsing succeeds. Mark those perturbations as fixtures, not observed live defects. Keep one exact caller-owned result and cleanup; do not install a scanner, controller or scheduler.
