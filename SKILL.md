---
name: ai-news-assistant
description: 专属AI资讯助手——多源抓取、按主人画像精选、总结打标评⭐，私聊推送到飞书并归档到多维表格，含每周趋势。Use when the user wants to run today's AI-news digest, get the weekly trend report, or set up / adjust this personal Feishu AI-news assistant. Triggers include 跑今天的资讯, 出今天的AI资讯, 资讯助手, 每日资讯推送, 每周趋势, AI news digest, run my news assistant.
---

# 专属AI资讯助手 (ai-news-assistant)

每天抓多个信息源 → 按主人画像精选 → 一句话总结·打标签·评重要度⭐ → **飞书私聊推送** + 归档到**多维表格**；每周一份趋势提示。全程对话驱动，无需写代码。

来历：按飞书实战题《打造你的专属 AI 资讯助手》的 L1 收到 → L2 懂我 → L3 记住 → L4 自主 四关搭成。

## 何时使用
- 主人说「跑今天的资讯 / 出今天的AI资讯 / 推送今天的」→ 执行 **每日流程**。
- 主人说「来一份本周趋势 / 每周趋势」→ 执行 **每周趋势**。
- 主人要改口径 / 时间 / 字段 / 推送对象 → 改 `config.json`（或 `PLAYBOOK.md`）。
- 首次在新机器（如 VPS）部署 → 见 **安装与配置**。

## 前置条件
- `lark-cli` 已安装并完成 `lark-cli auth login`（user 身份，能访问主人飞书）。
- `python3` 可用。
- 本目录 `config.json` 已按主人信息填好（参考 `config.example.json`）。

## 运行
严格按本目录 [`PLAYBOOK.md`](PLAYBOOK.md) 执行——口径、去重、入库、推送命令、卡片格式、边界都在里面。所有 ID / 口径 / 信息源从 `config.json` 读取（**先 `cat config.json`**，不要硬编码）。

- **每日流程**：抓取 → 去重 → 精选 → 入库（全部） → 私聊推送（⭐≥阈值）。
- **每周趋势**：扫最近 7 天库存 → 找聚集信号 → 私聊一条 ≤150 字趋势提示。

## 安装与配置（新机器 / VPS）
```bash
# 1. 克隆到 Claude Code 的 skills 目录
git clone https://github.com/zrwang/ai-news-assistant.git ~/.claude/skills/ai-news-assistant
cd ~/.claude/skills/ai-news-assistant

# 2. 安装 lark-cli 并登录（按提示授权 user 身份）
#    安装方式见 lark-cli 官方说明
lark-cli auth login

# 3. 准备配置
cp config.example.json config.json   # 若仓库未自带；然后填入你的 base/表/推送对象/口径

# 4. 验证通道：在 CC 会话里说「用 ai-news-assistant 跑今天的资讯」，确认飞书收到卡片
```

## 在 VPS 上「自动每天跑」
Claude Code 的会话级定时（CronCreate）会随会话退出而停止、且 7 天过期；要在 VPS 上**真正长期自动**，用**系统级 cron 唤起无头 Claude Code**：

```cron
# 每天 09:03 —— 出今天的资讯
3 9 * * *  cd ~/.claude/skills/ai-news-assistant && claude -p "用 ai-news-assistant skill 跑今天的资讯" >> run.log 2>&1
# 每周五 17:33 —— 本周趋势
33 17 * * 5 cd ~/.claude/skills/ai-news-assistant && claude -p "用 ai-news-assistant skill 出本周趋势" >> run.log 2>&1
```
注意：cron 的 PATH 要能找到 `claude` 与 `lark-cli`（必要时写绝对路径）；VPS 上需先完成 `lark-cli auth login` 与 Claude Code 登录。

## 文件
| 文件 | 作用 |
|---|---|
| `PLAYBOOK.md` | 每日/每周**精确剧本**（source of truth） |
| `fetch_feeds.py` | RSS 抓取器，输出清洗后的 JSON 条目 |
| `config.json` | 主人专属配置（base/表/推送对象/口径/源） |
| `config.example.json` | 配置模板 |
