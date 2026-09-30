# 开发工具

GitHub CLI 的只读研究路径：仓库、Issue、PR、Actions、Release 和 API 的检索。

## GitHub（gh CLI）

```bash
# 已有登录态的只读状态检查
gh auth status

# 搜索
gh search repos "query" --sort stars --limit 10
gh search code "query" --language python

# 仓库
gh repo view owner/repo
gh repo clone owner/repo

# Issues / Pull Requests
gh issue list -R owner/repo --state open
gh issue view 123 -R owner/repo
gh pr list -R owner/repo --state open
gh pr view 123 -R owner/repo
gh pr checks 123 --repo owner/repo

# Actions / CI
gh run list --repo owner/repo --limit 10
gh run view <run-id> --repo owner/repo
gh run view <run-id> --repo owner/repo --log-failed
gh workflow list --repo owner/repo

# Releases / API
gh release list -R owner/repo
gh api /user
gh api repos/owner/repo

# JSON 输出
gh issue list --repo owner/repo --json number,title --jq '.[] | "\(.number): \(.title)"'
```

> 若 `gh auth status` 表明未登录，记录阻塞并使用公开网页/搜索回退；不得执行登录、创建、fork、同步、发布或其他外部写操作。

## 选择指南

| 工具 | 来源 | 用途 |
|-----|------|------|
| gh CLI | agent-reach | GitHub 只读研究 |
| zread | my-mcp-tools | 读仓库内容 |
| context7 | my-mcp-tools | 查技术文档 |
