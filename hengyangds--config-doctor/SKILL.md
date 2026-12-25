---
name: config-doctor
description: Use when diagnosing configuration drift, environment variables, profiles, feature flags or generated settings, or designing application configuration and validation across environments. Not authority to read secrets, replace an existing configuration owner or change active services.
---

# Config Doctor — Complete Configuration Management Source

Complete host integration of `aj-geddes/useful-ai-prompts` `skills/configuration-management` at `3f5182cfd739fc113f4af5244a1cf342ad7f7911`. All ten original package files and the full MIT notice are retained, including every original reference, executable helper and template. No official release was observed; this fixed source is not an invented stable tag. Read the [unmodified full entry](references/upstream-SKILL.md) for source comparison. This is a forward same-task adaptation, not proof of the earlier card's ancestry.

## Trace the effective configuration before changing it

1. Establish the actual user/project contract, exact consumer/runtime, native installation owner and configuration authority. Inventory defaults, files, environment, profile selection, generated projections and explicit overrides. A similarly named directory or parsed file is not evidence that a running consumer used it.
2. Resolve precedence through the installed product's source/help/current native status, not a generic hierarchy. Preserve explicit false, zero, empty, absent and null distinctions according to that contract. Read only relevant non-secret metadata; do not dump process environments, keys, tokens, decrypted stores or secret hashes.
3. Validate with the repository's existing schema/tests or the installed native parser and type validator. A parser can accept a wrong path, duplicate ID or inconsistent consumer selection, so also compare the exact effective root, source bindings and consumer results. [Native validation and semantic checks](references/native-config-validation.md) documents the existing Python/Pydantic route without another validator installation.
4. Fix the owning input, not a derived projection. Preview exact source/target, preserved fields/files/modes, active holders and rollback. Keep current models, credentials, disabled choices, stricter policies, service state and lockfiles. Regenerate only through the existing native owner and verify the actual consumer immediately.
5. For new application configuration, select the relevant complete guides below. Their Node, Python, cloud, tenant and feature-flag examples are optional design material, not permission to install their dependencies, migrate stores, fetch secrets, rotate credentials, write data, start services or schedule polling.

## Original-example boundaries

- `scripts/validate-schema.sh` is a preserved database-schema TODO, not a configuration validator. Its original `${{1:...}}` fails actual shell execution with bad substitution; `bash -n` and its printed success text do not validate anything. Do not use it for acceptance or repair its publisher bytes here. Use the actual project's native checks.
- Plain YAML loaders do not expand `${NAME}`. Dotenv expansion/override behavior is loader-specific; verify the installed owner rather than copy the illustrated substitution or merge hierarchy. `parseInt` and non-null assertions do not enforce complete numeric/required-field validity.
- The original feature flag allows restricted flags when context is absent; these examples are not authorization controls. Require the exact user/environment/rollout contract and fail safely on missing context where it is restrictive. Do not assume a flag replaces authentication or access policy.
- The remote example logs complete values, polls on initialization and lacks a complete deletion/failure contract. Preserve it for review only. Do not run its logger or poller on private config; use the existing owner's bounded status and redacted diagnostics. A new scheduler, service or fallback needs the task's own authorization.
- Secret-manager clients and migration SQL are illustrative, not executable host setup. Preserve the existing authoritative credential store; no provider switch, cloud deployment or broad `.env` copy. Missing required configuration is a typed failure or an explicit documented fallback, never permission to invent values.

## Complete original configuration guides


## Table of Contents

- [Overview](#overview)
- [When to Use](#when-to-use)
- [Quick Start](#quick-start)
- [Reference Guides](#reference-guides)
- [Best Practices](#best-practices)

## Overview

Comprehensive guide to managing application configuration across environments, including environment variables, configuration files, secrets, feature flags, and following 12-factor app methodology.

## When to Use

- Setting up configuration for different environments
- Managing secrets and credentials
- Implementing feature flags
- Creating configuration hierarchies
- Following 12-factor app principles
- Migrating configuration to cloud services
- Implementing dynamic configuration
- Managing multi-tenant configurations

## Quick Start

Illustrative configuration inputs; loader behavior and values must be qualified against the current consumer:

```bash
# .env.development
NODE_ENV=development
PORT=3000
DATABASE_URL=postgresql://localhost:5432/myapp_dev
REDIS_URL=redis://localhost:6379
LOG_LEVEL=debug
API_KEY=dev-api-key-12345

# .env.production
NODE_ENV=production
PORT=8080
DATABASE_URL=${DATABASE_URL}  # From environment
REDIS_URL=${REDIS_URL}
LOG_LEVEL=info
API_KEY=${API_KEY}  # From secret manager

# .env.test
NODE_ENV=test
DATABASE_URL=postgresql://localhost:5432/myapp_test
LOG_LEVEL=error
```

## Reference Guides

Detailed implementations in the `references/` directory:

| Guide | Contents |
|---|---|
| [Environment Variables](references/environment-variables.md) | Environment Variables |
| [Configuration Hierarchies](references/configuration-hierarchies.md) | Configuration Hierarchies |
| [Secret Management](references/secret-management.md) | Secret Management |
| [Feature Flags](references/feature-flags.md) | Feature Flags |
| [12-Factor App Configuration](references/12-factor-app-configuration.md) | 12-Factor App Configuration |
| [Configuration Validation](references/configuration-validation.md) | Configuration Validation |
| [Dynamic Configuration (Remote Config)](references/dynamic-configuration-remote-config.md) | Dynamic Configuration (Remote Config) |

## Best Practices

### ✅ DO

- Store configuration in environment variables
- Use different config files per environment
- Validate configuration on startup
- Use secret managers for sensitive data
- Never commit secrets to version control
- Provide sensible defaults
- Document all configuration options
- Use type-safe configuration objects
- Implement configuration hierarchy (base + overrides)
- Use feature flags for gradual rollouts
- Follow 12-factor app principles
- Implement graceful degradation for missing config
- Cache secrets to reduce API calls

### ❌ DON'T

- Hardcode configuration in source code
- Commit .env files with real secrets
- Use different config formats across services
- Store secrets in plain text
- Expose configuration through APIs
- Use production credentials in development
- Ignore configuration validation errors
- Access process.env directly everywhere
- Store configuration in databases (circular dependency)
- Mix configuration with business logic
