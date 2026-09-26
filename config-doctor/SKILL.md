---
name: config-doctor
description: Use when diagnosing config drift, env vars, profiles, feature flags, local settings, or generated config.
---

# Config Doctor

Trace configuration from source of truth to effective runtime state.

## Workflow

1. Identify config sources, generated projections, env vars, defaults, and overrides.
2. Determine which profile/runtime actually consumed the value.
3. Compare source, rendered files, and live behavior.
4. Fix the authoritative layer, then regenerate projections if needed.
5. Verify with the smallest runtime or status probe.
