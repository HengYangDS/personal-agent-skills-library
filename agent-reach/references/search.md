# 搜索工具

Exa AI 搜索引擎。

## Exa AI 搜索

Use Exa for technical web search and source discovery.

```bash
mcporter call exa.web_search_exa --args '{"query":"query","objective":"Rank primary sources and report exact URLs.","numResults":5}' --no-oauth
```

The configured Exa server currently exposes `web_search_exa` and
`web_fetch_exa`. The current search schema declares `objective` required.
Check the live schema with `mcporter list exa --schema --json` if a signature
changes. An `offline` listing alone does not prove a no-OAuth call will fail.
Do not assume a code-context tool exists.

### 使用场景

| 场景 | 参数 |
|-----|------|
| Web search | `web_search_exa` with `query`, `objective`, and optional `numResults` |
| Code search | Use the GitHub CLI route in `dev.md` when it is authorized. |

### 特点

- 擅长英文内容和技术文档
- Search results are leads; open primary content before making claims.
- 结果质量高

## 与其他搜索工具对比

| 工具 | 来源 | 适用场景 |
|-----|------|---------|
| Exa | agent-reach | Technical web search |
| 智谱搜索 | my-mcp-tools | 中文搜索 |
| GitHub 搜索 | agent-reach (dev.md) | 仓库/代码搜索 |
