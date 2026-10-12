---
name: agentic-mac-workbench
description: Use this Mac's existing local agentic stack, auth helpers, vault workflows, and model entrypoints instead of creating parallel workflows.
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [macos]
metadata:
  hermes:
    tags: [macOS, local-ai, Ollama, Goose, Vault, OCR, auth, productivity]
---

# Agentic Mac Workbench

Use this skill for tasks about this specific Mac workstation, local agent workflows, auth, knowledge capture, and daily productivity.

## First Checks

Run these before making changes:

```bash
agent status all
```

## Core Paths

- Vault: `~/Knowledge/AgenticVault`
- Inbox: `~/Knowledge/AgenticVault/00 Inbox`
- Inbox assets: `~/Knowledge/AgenticVault/00 Inbox/Assets`
- Local scripts: `~/.local/bin`
- Hermes home: `~/.hermes`

## Local Model Entrypoints

Prefer the unified `agent` surface for daily work:

```bash
agent chat
agent chat --strong
agent code
agent code --strong
agent run coding
agent run vision
agent embed --query "hello"
agent model warm qwen3.8:27b-mlx
agent model live
agent runtime status
agent runtime start orbstack
```

For status and routing:

```bash
agent models all
ollama ps
ollama-best-model coding
ollama-best-model strong
ollama-best-model vision
```

## Knowledge Capture

Use the vault-first capture workflow:

```bash
agent vault daily
agent capture clip "Quick Capture"
agent capture pdf /path/to/file.pdf
agent ocr image /path/to/image.png
agent ocr pdf /path/to/file.pdf
```

## Auth, SSH, and Network

Prefer existing auth state:

```bash
agent status auth
gh auth status
glab auth status
ssh-add -l
agent ssh
agent ssh hosts
```

Network helpers:

```bash
tsapp status
xvpnon
xvpnoff
```

## Workbench Commands

```bash
agent work open
agent status workbench
agent status stack
agent explain
agent evolve run
agent evolve status
agent supervisor bootstrap
agent supervisor status
agent feedback "..."
agent review
```

## Rules

1. Prefer local tools, local models, local files, and existing scripts.
2. If the task is about the Mac itself, do not edit project repositories.
3. Avoid adding login items, launch agents, or GUI permission prompts without clear user approval.
4. Reuse Touch ID sudo and existing Keychain or SSH agent state instead of storing passwords.
5. Keep changes reversible and observable through the existing status scripts.
6. Prefer the unified `agent` command surface over adding new top-level command names.
7. Treat learning as an explicit loop: feedback -> review artifact -> promotion into memory or skills.
8. When you want the Mac to keep supervising itself between chats, use `agent supervisor bootstrap` instead of inventing a parallel scheduler.
9. When you want explicit promotion candidates before editing memory or skills, use `agent evolve run` and review the generated report.
