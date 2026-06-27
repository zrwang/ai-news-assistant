# 专属AI资讯助手 · 运行手册 (PLAYBOOK)

> 定时任务 / 手动调用都严格按本手册执行。**先 `cat config.json` 读取所有 ID、口径、信息源**——本文件不写死任何 token。
> 工作目录：本 skill 所在目录（含 `fetch_feeds.py`、`config.json`）。

## 主人与口径（详见 config.json 的 `persona` / `focus`）
- 主人：见 `config.json.owner`（当前：手术机器人公司 CTO & COO）。
- **只关注两条线**：
  1. **前沿技术** —— 医疗/手术机器人 + 可直接迁移的具身核心（灵巧操作 · 触觉力控 · 主从遥操 · 术中导航 · World Model / VLA）。
  2. **资本动态** —— 机器人 · 具身 · 硬科技的**大额**融资 / 估值 / IPO / 并购。
- **一律淘汰**：通用大模型发布、编程工具、消费数码、宏观统计、与赛道无关的行业新闻。宁缺毋滥。
- 口径若需调整，改 `config.json.focus`，本手册无需改。

## 关键资源（全部来自 config.json）
- 资讯库：`base_token`、`table_id`、`base_url`
- 推送：私聊 `push_open_id`，身份 `push_identity`（默认 bot）
- 字段顺序：`fields_order` = 主题, 日期, 一句话摘要, 主线, 来源, 来源链接, 价值标签, 重要度
- DM 阈值：`dm_star_threshold`（默认 4）

---

## 每日流程（每天 09:00）

1. **读配置**：`cat config.json`，取出 base_token / table_id / push_open_id / dm_star_threshold。
2. **抓取**：`python3 fetch_feeds.py > items.json`（失败的源自动跳过）。
3. **去重**：`lark-cli base +record-list --base-token <base_token> --table-id <table_id> --as user`，读出已入库「来源链接」，丢掉 link 已存在的条目。
4. **精选**：按口径从**新条目**挑真正相关的（通常 3–6 条）。逐条产出：一句话摘要 / 主线(前沿技术|资本动态) / 价值标签(多选，复用库内标签) / 重要度⭐1–5 / 为什么给你(贴合主人视角)。
5. **入库**：把**全部入选**用 `lark-cli base +record-batch-create --base-token <base_token> --table-id <table_id> --json @records.json` 写入。日期=当天 `YYYY-MM-DD 09:00:00`。飞书偶发 timeout → 重试 2–3 次。
6. **推送**：把 **⭐≥dm_star_threshold** 的条目拼成 markdown 卡片，`lark-cli im +messages-send --as <push_identity> --user-id <push_open_id> --markdown "..."` 私聊推给主人。当天达标 0 条 → 推「今日无重磅，已入库 N 条备查」+ base_url。

### DM 卡片格式
```
📰 今日AI资讯 · MM-DD（为手术机器人定制）

🔬 前沿技术
**<主题>**（<来源> · ⭐⭐⭐⭐⭐）
> <一句话摘要>
🎯 为什么给你：<一句>
🔗 <link>

💰 资本动态
...

📥 今日共入库 <N> 条 → <base_url>
```

## 每周趋势（每周五 17:30）
1. 读最近 7 天入库记录（按日期筛）。
2. 找**聚集信号**：同一标签/方向反复出现（如「本周灵巧手融资 3 起」「术中导航连出成果」）。
3. 写 ≤150 字趋势提示并标热度，附 2–3 条代表性记录链接，私聊推给主人。**只发主人，不进群。**

## 边界（对应文档点名的两大风险：烧 token / 打扰人）
- 只把 **⭐≥阈值** 主动私聊；其余入库不打扰。
- **绝不重复推**同一 link（靠步骤 3 去重）。
- 每源最多读 15 条，单次最多写库 20 条。
- 抓取/写入失败重试 2–3 次再放弃，不要静默漏掉。
