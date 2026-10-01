---
name: prompt-harness
description: Use when designing, testing, or comparing prompts, agent instructions, skill triggers, evaluation prompts, or benchmark scenarios. Includes full Promptfoo configuration, file-based assertions and model-free preview guidance; not an installer or automatic model benchmark.
---

# Prompt Harness

Host integration (2 October 2026): retains the complete `daymade/claude-code-skills` `promptfoo-evaluation` procedure, API reference and original Python helpers from stable `v1.64.0`, commit `e17e16137e4619f1c499f5d95cd5a8d1bcc395fa`, with its MIT notice. This is a full forward reference source for the existing prompt-testing role, not proof that the former local card descended from this publisher. Native installation, model/endpoint, effect, illustrative-example and full-output boundaries are source-mapped adaptations; originals remain in provenance.

Turn prompt changes into comparable scenarios and acceptance checks. Keep the existing task/evaluation owner; do not add a prompt store, manager, hook or scheduler.

## Core workflow

1. Define what the prompt should improve: routing, correctness, concision, tool use, safety, or style.
2. Create representative scenarios with expected behavior and failure modes.
3. Compare before and after outputs with the same inputs where practical.
4. Score results with explicit criteria.
5. Keep useful scenarios as reusable eval or benchmark material.

Test realistic edge cases as well as happy paths. Compare outcome quality and measured context/tool cost; do not bake one repo's transient state into a general prompt. Use an existing native evaluation runner when it fits. For Skill-source diagnostics, the installed original `plugin-eval` launcher is optional; its grade and token estimate do not replace task outcome or authorize shortening complete packages.

## Choose and admit the execution mode

- A design-only request gets a test specification, not an invented benchmark run. Use the complete guide below when an executable Promptfoo configuration, custom assertion, few-shot or provider/grader contract is actually needed.
- Resolve the installed `promptfoo` executable and its native `--version`/`eval --help` before running. No `npx @latest`, new global install, parallel runner or vendor patch follows from reading this Skill. Host software upgrades stay with the existing installation owner.
- Model-free preview uses only the native `echo` provider and reviewed deterministic assertions. Copy the supplied helper unchanged into the owned evaluation project if its semantics fit. Expected output must be explicit: `get_assert` with no expected text checks non-empty output only and does not prove correctness. Keep positive and negative controls.
- Real inference needs a requested task, the exact existing authorized provider/model/endpoint/grader, same inputs across arms, an owned deadline and a bounded budget. Do not change the conversation's model, substitute a fallback, read private sessions, widen scopes or start login. Authentication failure stops that dependent run. Echo success does not qualify LLM answers or natural Skill triggering.
- Preview config, file scripts, output paths and extensions before execution. Keep fixture state/cache and result files under the declared owner; exclude live credentials and unrelated files. Use native no-write/no-cache/no-share controls and an external caller deadline for an isolated replay. Never open `view`, upload `share`, run init/install, or create automatic reevaluations unless separately requested.
- Publisher model names, `max_tokens`, concurrency, thresholds and reduction-ratio examples below are samples, not this workstation's settings or default acceptance policy. A 70–90% reduction target applies only to an explicitly requested summarization task; it never applies to full Skill/source restoration. The retained `.security-scan-passed` file is historical publisher metadata, not a current safety gate.

# Complete Promptfoo Evaluation

## Overview

This skill provides guidance for configuring and running LLM evaluations using [Promptfoo](https://www.promptfoo.dev/), an open-source CLI tool for testing and comparing LLM outputs.

## Quick Start

```bash
# Requested setup only: initialize inside the chosen owned evaluation project
promptfoo init

# Run evaluation
promptfoo eval

# Requested UI only: view results; do not open a browser as an automatic step
promptfoo view
```

## Configuration Structure

A typical Promptfoo project structure:

```
project/
├── promptfooconfig.yaml    # Main configuration
├── prompts/
│   ├── system.md           # System prompt
│   └── chat.json           # Chat format prompt
├── tests/
│   └── cases.yaml          # Test cases
└── scripts/
    └── metrics.py          # Custom Python assertions
```

## Core Configuration (promptfooconfig.yaml)

```yaml
# yaml-language-server: $schema=https://promptfoo.dev/config-schema.json
description: "My LLM Evaluation"

# Prompts to test
prompts:
  - file://prompts/system.md
  - file://prompts/chat.json

# Models to compare
providers:
  - id: anthropic:messages:claude-sonnet-4-6
    label: Claude-Sonnet-4.6
  - id: openai:gpt-4.1
    label: GPT-4.1

# Test cases
tests: file://tests/cases.yaml

# Concurrency control for the supplied guide; verify the installed schema/effective run
commandLineOptions:
  maxConcurrency: 2

# Default assertions for all tests
defaultTest:
  assert:
    - type: python
      value: file://scripts/metrics.py:custom_assert
    - type: llm-rubric
      value: |
        Evaluate the response quality on a 0-1 scale.
      threshold: 0.7

# Output path
outputPath: results/eval-results.json
```

## Prompt Formats

### Text Prompt (system.md)

```markdown
You are a helpful assistant.

Task: {{task}}
Context: {{context}}
```

### Chat Format (chat.json)

```json
[
  {"role": "system", "content": "{{system_prompt}}"},
  {"role": "user", "content": "{{user_input}}"}
]
```

### Few-Shot Pattern

Embed examples directly in prompt or use chat format with assistant messages:

```json
[
  {"role": "system", "content": "{{system_prompt}}"},
  {"role": "user", "content": "Example input: {{example_input}}"},
  {"role": "assistant", "content": "{{example_output}}"},
  {"role": "user", "content": "Now process: {{actual_input}}"}
]
```

## Test Cases (tests/cases.yaml)

```yaml
- description: "Test case 1"
  vars:
    system_prompt: file://prompts/system.md
    user_input: "Hello world"
    # Load content from files
    context: file://data/context.txt
  assert:
    - type: contains
      value: "expected text"
    - type: python
      value: file://scripts/metrics.py:custom_check
      threshold: 0.8
```

## Python Custom Assertions

Create a Python file for custom assertions (e.g., `scripts/metrics.py`):

```python
def get_assert(output: str, context: dict) -> dict:
    """Default assertion function."""
    vars_dict = context.get('vars', {})

    # Access test variables
    expected = vars_dict.get('expected', '')

    # Return result
    return {
        "pass": expected in output,
        "score": 0.8,
        "reason": "Contains expected content",
        "named_scores": {"relevance": 0.9}
    }

def custom_check(output: str, context: dict) -> dict:
    """Custom named assertion."""
    word_count = len(output.split())
    passed = 100 <= word_count <= 500

    return {
        "pass": passed,
        "score": min(1.0, word_count / 300),
        "reason": f"Word count: {word_count}"
    }
```

**Key points:**
- Default function name is `get_assert`
- Specify function with `file://path.py:function_name`
- Return `bool`, `float` (score), or `dict` with pass/score/reason
- Access variables via `context['vars']`

## LLM-as-Judge (llm-rubric)

```yaml
assert:
  - type: llm-rubric
    value: |
      Evaluate the response based on:
      1. Accuracy of information
      2. Clarity of explanation
      3. Completeness

      Score 0.0-1.0 where 0.7+ is passing.
    threshold: 0.7
    provider: openai:gpt-4.1  # Optional: override grader model
```

**When using a relay/proxy API**, each `llm-rubric` assertion needs its own `provider` config with `apiBaseUrl`. Otherwise the grader falls back to the default Anthropic/OpenAI endpoint and gets 401 errors:

```yaml
assert:
  - type: llm-rubric
    value: |
      Evaluate quality on a 0-1 scale.
    threshold: 0.7
    provider:
      id: anthropic:messages:claude-sonnet-4-6
      config:
        apiBaseUrl: https://your-relay.example.com/api
```

**Best practices:**
- Provide clear scoring criteria
- Use `threshold` to set minimum passing score
- The publisher supports several grader providers. Select the exact authorized grader and endpoint explicitly; do not rely on ambient API-key fallback.
- **When using relay/proxy**: configure every `llm-rubric` with its own exact authorized `provider` and `apiBaseUrl`; main-provider reachability is not grader authentication proof.

## Common Assertion Types

| Type | Usage | Example |
|------|-------|---------|
| `contains` | Check substring | `value: "hello"` |
| `icontains` | Case-insensitive | `value: "HELLO"` |
| `equals` | Exact match | `value: "42"` |
| `regex` | Pattern match | `value: "\\d{4}"` |
| `python` | Custom logic | `value: file://script.py` |
| `llm-rubric` | LLM grading | `value: "Is professional"` |
| `latency` | Response time | `threshold: 1000` |

## File References

All `file://` paths are resolved relative to `promptfooconfig.yaml` location (NOT the YAML file containing the reference). This is a common gotcha when `tests:` references a separate YAML file — the `file://` paths inside that test file still resolve from the config root.

```yaml
# Load file content as variable
vars:
  content: file://data/input.txt

# Load prompt from file
prompts:
  - file://prompts/main.md

# Load test cases from file
tests: file://tests/cases.yaml

# Load Python assertion
assert:
  - type: python
    value: file://scripts/check.py:validate
```

## Running Evaluations

```bash
# Basic run
promptfoo eval

# With specific config
promptfoo eval --config path/to/config.yaml

# Output to file
promptfoo eval --output results.json

# Filter tests
promptfoo eval --filter-metadata category=math

# View results
promptfoo view
```

## Relay / Proxy API Configuration

When using an API relay or proxy instead of direct Anthropic/OpenAI endpoints:

```yaml
providers:
  - id: anthropic:messages:claude-sonnet-4-6
    label: Claude-Sonnet-4.6
    config:
      max_tokens: 4096
      apiBaseUrl: https://your-relay.example.com/api  # Promptfoo appends /v1/messages

# Place concurrency under commandLineOptions for this example; verify native effective output
commandLineOptions:
  maxConcurrency: 1  # Respect relay rate limits
```

**Key rules:**
- `apiBaseUrl` goes in `providers[].config` — Promptfoo appends `/v1/messages` automatically
- Put concurrency under `commandLineOptions:` for the supplied examples. Current native `evaluateOptions` and CLI overrides are separate valid carriers; inspect the actual installed schema instead of treating a publisher example as the only accepted form.
- When using relay with LLM-as-judge, set `maxConcurrency: 1` to avoid concurrent request limits (generation + grading share the same pool)
- Keep relay tokens in their existing authoritative store. Use the exact consumer's supported credential route; do not print, export, migrate or widen access to credentials for an eval.

## Troubleshooting

**Python not found:**
```bash
export PROMPTFOO_PYTHON=python3
```

**Large outputs truncated:**
Do not assume a universal 30,000-character output cap or shorten source to satisfy one. The qualified native echo/JSON replay preserves a full literal above 30,000 characters with both end-marker and Python length assertions; this does not prove another transport has no cap. Console-table display and provider/transport limits are separate; verify the exact output file and actual consumer, retaining failed full-output evidence.

**File not found errors:**
All `file://` paths resolve relative to `promptfooconfig.yaml` location.

**maxConcurrency ignored (shows "up to N at a time"):**
Check the installed schema and CLI override precedence. These examples place concurrency under `commandLineOptions:`; verify the observed concurrent count. Do not infer effective settings from a visually present key.

**LLM-as-judge returns 401 with relay API:**
Each `llm-rubric` assertion must have its own `provider` with `apiBaseUrl`. The main provider config is not inherited by grader assertions.

**HTML tags in model output inflating metrics:**
Models may output `<br>`, `<b>`, etc. in structured content. Strip HTML in Python assertions before measuring:
```python
import re
clean_text = re.sub(r'<[^>]+>', '', raw_text)
```

## Echo Provider (Preview Mode)

Use the **echo provider** to preview rendered prompts without making API calls:

```yaml
# promptfooconfig-preview.yaml
providers:
  - echo  # Returns prompt as output, no API calls

tests:
  - vars:
      input: "test content"
```

**Use cases:**
- Preview prompt rendering before expensive API calls
- Verify Few-shot examples are loaded correctly
- Debug variable substitution issues
- Validate prompt structure

```bash
# Run preview mode
promptfoo eval --config promptfooconfig-preview.yaml
```

**Scope:** Echo rendering performs no model inference. Verify the exact echo provider and every assertion before calling the run model-free; an LLM grader, extension or file script can add effects even with echo.

## Advanced Few-Shot Implementation

### Multi-turn Conversation Pattern

For complex few-shot learning with full examples:

```json
[
  {"role": "system", "content": "{{system_prompt}}"},

  {"role": "user", "content": "Task: {{example_input_1}}"},
  {"role": "assistant", "content": "{{example_output_1}}"},

  {"role": "user", "content": "Task: {{example_input_2}}"},
  {"role": "assistant", "content": "{{example_output_2}}"},

  {"role": "user", "content": "Task: {{actual_input}}"}
]
```

**Test case configuration:**

```yaml
tests:
  - vars:
      system_prompt: file://prompts/system.md
      # Few-shot examples
      example_input_1: file://data/examples/input1.txt
      example_output_1: file://data/examples/output1.txt
      example_input_2: file://data/examples/input2.txt
      example_output_2: file://data/examples/output2.txt
      # Actual test
      actual_input: file://data/test1.txt
```

**Best practices:**
- Use 1-3 few-shot examples (more may dilute effectiveness)
- Ensure examples match the task format exactly
- Load examples from files for better maintainability
- Use echo provider first to verify structure

## Long Text Handling

For Chinese/long-form content evaluations (10k+ characters):

**Configuration:**

```yaml
providers:
  - id: anthropic:messages:claude-sonnet-4-6
    config:
      max_tokens: 8192  # Increase for long outputs

defaultTest:
  assert:
    - type: python
      value: file://scripts/metrics.py:check_length
```

**Python assertion for text metrics:**

```python
import re

def strip_tags(text: str) -> str:
    """Remove HTML tags for pure text."""
    return re.sub(r'<[^>]+>', '', text)

def check_length(output: str, context: dict) -> dict:
    """Check output length constraints."""
    raw_input = context['vars'].get('raw_input', '')

    input_len = len(strip_tags(raw_input))
    output_len = len(strip_tags(output))

    reduction_ratio = 1 - (output_len / input_len) if input_len > 0 else 0

    return {
        "pass": 0.7 <= reduction_ratio <= 0.9,
        "score": reduction_ratio,
        "reason": f"Reduction: {reduction_ratio:.1%} (target: 70-90%)",
        "named_scores": {
            "input_length": input_len,
            "output_length": output_len,
            "reduction_ratio": reduction_ratio
        }
    }
```

## Real-World Example

**Project:** Chinese short-video content curation from long transcripts

**Structure:**
```
tiaogaoren/
├── promptfooconfig.yaml          # Production config
├── promptfooconfig-preview.yaml  # Preview config (echo provider)
├── prompts/
│   ├── tiaogaoren-prompt.json   # Chat format with few-shot
│   └── v4/system-v4.md          # System prompt
├── tests/cases.yaml              # 3 test samples
├── scripts/metrics.py            # Custom metrics (reduction ratio, etc.)
├── data/                         # 5 samples (2 few-shot, 3 eval)
└── results/
```

`tiaogaoren/` is the publisher's illustrative project, not a resource shipped in this Skill or a requirement to create that project. Apply this layout only inside a requested existing evaluation owner.

## Resources

For detailed API reference and advanced patterns, see [references/promptfoo_api.md](references/promptfoo_api.md).
