# 专属 AI 资讯助手 · ai-news-assistant

一个 **Claude Code Skill**：每天为你抓取多源 AI 资讯 → 按你的画像精选 → 一句话总结·打标签·评重要度⭐ → **飞书私聊推送** + 自动归档到**多维表格**；每周再给你一份趋势提示。全程对话驱动，无需写代码。

> 按飞书实战题《打造你的专属 AI 资讯助手》四关搭成：**L1 收到 → L2 懂我 → L3 记住 → L4 自主**。

## 它能做什么
- ⏰ **定时收到**：每天固定时间，自动推送带总结和标签的资讯卡片。
- 🎯 **懂你**：按「你是谁、你只关心什么」精选，淘掉水货，并说明「为什么选这条给你」。
- 🗂️ **记住**：好内容自动写入飞书多维表格，越攒越厚，可随时基于库存问答、可溯源。
- 🤖 **自主**：每日全自动「抓→筛→入库→去重→推」，每周一份趋势提醒；带边界（⭐阈值 / 去重 / 不刷屏）。

## 依赖
- [Claude Code](https://claude.com/claude-code)
- [`lark-cli`](https://github.com/) + 一次 `lark-cli auth login`（user 身份）
- `python3`

## 安装
```bash
git clone https://github.com/zrwang/ai-news-assistant.git ~/.claude/skills/ai-news-assistant
cd ~/.claude/skills/ai-news-assistant
lark-cli auth login                 # 授权 user 身份
cp config.example.json config.json  # 若仓库未自带，填入你的 base/表/推送对象/口径
```
建表脚手架：用 `lark-base` 建一张多维表格，字段 = 主题 / 日期 / 一句话摘要 / 主线 / 来源 / 来源链接 / 价值标签(多选) / 重要度(★1-5)，把 base_token、table_id、base_url 填进 `config.json`；推送对象 `push_open_id` 用 `lark-cli contact +get-user` 取自己的 open_id。

## 使用（在任意 CC 会话里）
- 「**用 ai-news-assistant 跑今天的资讯**」→ 抓取·精选·入库·私聊推送。
- 「**出本周趋势**」→ 扫最近 7 天库存，私聊一条趋势提示。
- 「把口径收窄到只看融资」「改成早上 8 点」→ 改 `config.json` 即可。

## 在 VPS 上自动每天跑
用系统级 cron 唤起无头 Claude Code（详见 `SKILL.md`）：
```cron
3 9 * * *   cd ~/.claude/skills/ai-news-assistant && claude -p "用 ai-news-assistant skill 跑今天的资讯" >> run.log 2>&1
33 17 * * 5 cd ~/.claude/skills/ai-news-assistant && claude -p "用 ai-news-assistant skill 出本周趋势"   >> run.log 2>&1
```

## 结构
```
ai-news-assistant/
├── SKILL.md            # Skill 入口：何时用 / 怎么跑 / 安装 / VPS 定时
├── PLAYBOOK.md         # 每日·每周精确剧本（source of truth）
├── fetch_feeds.py      # 多源 RSS 抓取器
├── config.json         # 你的专属配置（ID/口径/源）—— 不提交时见 .example
└── config.example.json # 配置模板
```

## 隐私
所有飞书访问都靠本机 `lark-cli` 的登录态（不在本仓库内）。仓库只存表/推送对象的**标识**，没有访问凭证。公开仓库可不提交 `config.json`，改用 `config.example.json`。
