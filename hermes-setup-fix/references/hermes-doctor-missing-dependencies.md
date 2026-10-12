---
# Hermes Doctor Output (Partial) – Missing Dependencies
---
```
┌───────────────────────────────────────────────────────────────────┐
│                 🩺 Hermes Doctor                                 │
└───────────────────────────────────────────────────────────────────┘

◆ Required Packages
  ✗ OpenAI SDK (missing)
  ✓ Rich (terminal UI)
  ✓ python-dotenv
  ✓ PyYAML
  ✓ HTTPX
  ✓ Croniter (cron expressions) (optional)
  ⚠ python-telegram-bot (optional, not installed)
  ⚠ discord.py (optional, not installed)

◆ Configuration Files
  ✓ ~/.hermes/.env file exists
  ⚠ No API key found in ~/.hermes/.env
  ✓ ~/.hermes/config.yaml exists
  ✓ Config version up to date (v33)
  ✓ No deprecated config keys or env vars

◆ Auth Providers
  ⚠ Nous Portal auth (not logged in)
  ⚠ OpenAI Codex auth (not logged in)
    → No Codex credentials stored. Run `hermes auth` to authenticate.
  ⚠ MiniMax OAuth (not logged in)
  ⚠ xAI OAuth (not logged in)
    → No xAI OAuth credentials stored. Select xAI Grok OAuth (SuperGrok / Premium+) in `hermes model`.

◆ Tool Availability
  ✗ OpenAI SDK (missing)
  ✗ OpenRouter API (not configured)
  ✗ XAI API (missing) – `x_search` tool

◆ Skills Hub
  ✗ No GITHUB_TOKEN (60 req/hr rate limit — set in ~/.hermes/.env for better rates)

─── Issues to address ───
1. Install OpenAI SDK: uv pip install openai
2. Run 'hermes setup' to configure API keys
3. Run 'hermes setup' to configure missing API keys for full tool access
```
