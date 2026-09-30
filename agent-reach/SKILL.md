---
name: agent-reach
description: >
  MUST USE for internet research, web/GitHub search, platform content, RSS,
  video transcripts, social/career research, or any shared URL. Trigger on
  调研/research/搜索/search/查/找/look up and named web platforms. Route through
  Agent Reach, OpenCLI, platform CLIs, public APIs, and web readers; not for
  offline analysis, rewriting/translation, or posting, commenting, liking, or
  other write actions.
compatibility: Requires the locally admitted Agent Reach tooling; network access remains governed by the Run Envelope.
---

# Agent Reach — 互联网能力路由器

Agent Reach CLI currently registers 13 routes. Facebook and Instagram below are separate installed OpenCLI host extensions, not Agent Reach doctor routes. Use this Skill's read-only route guidance rather than inventing a new backend.

## 常驻规则（全程适用）

1. **Check the owning route**: For registered multi-backend Agent Reach platforms (Xiaohongshu, Reddit, Bilibili, Twitter), run `agent-reach doctor --json` and select that platform's `active_backend`. For Facebook or Instagram, use the separate installed OpenCLI read-only route in `references/social.md`; do not expect either name in Agent Reach's doctor output or infer a working login from CLI help.
2. **声明你在用什么**：开始干活前说一句「使用 agent-reach 的 X 平台 / Y 后端」。
3. **失败按 references 里的重试链处理**，不要瞎猜命令。
4. **全网调研类任务**：组合多平台（Exa 搜索 + Twitter/Reddit 看讨论 + 小红书/B站看中文场景），并行收集再汇总。
5. **版本检查只读且可选**：完成一次较大的调研/多平台任务后，可运行
   `agent-reach check-update` 识别候选版本；报告版本与官方更新指引即可。不得安装、更新、配置或重启。

## 路由表

| 用户意图 | 分类 | 详细文档 |
|---------|------|---------|
| 网页搜索/代码搜索 | search | [references/search.md](references/search.md) |
| 小红书/推特/B站/V2EX/Reddit/Facebook/Instagram | social | [references/social.md](references/social.md) |
| 招聘/职位/LinkedIn | career | [references/career.md](references/career.md) |
| GitHub/代码 | dev | [references/dev.md](references/dev.md) |
| 网页/文章/RSS | web | [references/web.md](references/web.md) |
| YouTube/B站/播客字幕 | video | [references/video.md](references/video.md) |

## 零配置快速命令

```bash
# Exa 网页搜索
mcporter call exa.web_search_exa --args '{"query":"query","objective":"Find relevant primary sources and their exact URLs.","numResults":5}' --no-oauth

# Public webpage content through the configured Exa server
mcporter call exa.web_fetch_exa --args '{"urls":["https://agentskills.io/specification"],"maxCharacters":6000}' --no-oauth

# GitHub 搜索
gh search repos "query" --sort stars --limit 10

# YouTube 字幕（注意：B站不要用 yt-dlp，见 video.md）
yt-dlp --write-sub --skip-download -o "/tmp/%(id)s" "URL"

# V2EX 热门
curl -s "https://www.v2ex.com/api/topics/hot.json" -H "User-Agent: agent-reach/1.0"

# B站搜索（bili-cli，无需登录）
bili search "query" --type video -n 5
```

## 需登录态的平台（按 doctor 的 active_backend 选命令）

```bash
# Twitter 搜索（twitter-cli 首选；失败重试链见 social.md）
twitter search "query" -n 10

# Reddit（无零配置路径：OpenCLI 或 rdt-cli，必须登录态）
opencli reddit search "query" -f yaml   # 桌面
rdt search "query" --limit 10            # 存量/服务器

# 小红书（桌面首选 OpenCLI）
opencli xiaohongshu search "query" -f yaml

# Facebook / Instagram（桌面 OpenCLI，复用浏览器登录态）
opencli facebook search "query" -f yaml
opencli facebook groups -f yaml
opencli instagram search "query" -f yaml       # 搜用户
opencli instagram user USERNAME -f yaml        # 读指定用户最近帖子
```

## 环境检查

```bash
# 检查可用 channel 与每个平台当前激活的后端
agent-reach doctor --json
```

## 工作区规则

**不要在 agent workspace 创建文件。** 使用 `/tmp/` 存放临时输出，`~/.agent-reach/` 存放持久数据。

## 详细文档

根据用户需求，阅读对应的详细文档：

- [搜索工具](references/search.md) — Exa AI 搜索
- [社交媒体](references/social.md) — 小红书, Twitter, B站, V2EX, Reddit, Facebook, Instagram（多后端/登录态命令组）
- [职场招聘](references/career.md) — LinkedIn
- [开发工具](references/dev.md) — GitHub CLI
- [网页阅读](references/web.md) — Exa Web Fetch and RSS boundaries
- [视频播客](references/video.md) — YouTube, B站, 小宇宙

## 包边界

- 只执行读取、搜索、抓取、提取和综合；不发帖、评论、点赞、关注、私信或执行任何其他外部写操作。
- 登录态仅可被既有、用户已授权的本地工具读取用于检索；不得索取、写入、导出、迁移或配置 cookies、令牌和凭据。
- 需要安装、更新、配置、重启或修复 Agent Reach / OpenCLI / 平台 CLI 时，停止并交由软件供应链或宿主控制面；报告缺失能力与阻塞证据。
- 输出须标注来源 URL、采集时间、平台/后端、证据摘录与不确定性。搜索结果不是结论，读取原始内容后再作判断。

Read [`references/operating-contract.md`](references/operating-contract.md) for the read-only research contract, failure routing, and evidence ledger.
