---
name: wiki
version: 1.1.0
description: Wiki 入口与路由——指引 LLM 找到正确的 wiki 子页面，避免把整个知识库注入上下文。
tags: [wiki, knowledge, routing, entry-point]
changelog: |
  - 1.1.0 (2026-07-07): session-to-raw hook 取代 wiki_layer1_hook; 会话沉淀自动化; 更新路径常量
  - 1.0.0 (2026-06-09): 初始版本
---

# Wiki 入口（外部 Skills 路由）

> 这是 `config.yaml` `skills.external_dirs: ~/wiki` 配置下的入口 skill。
> 作用：**路由 + 索引**——告诉 LLM 哪些 skill 处理什么任务，**不复制 Wiki 内容**。
> 真正的内容查询/编辑用 `obsidian-vault` 或 `wiki-maintenance` skill。

## 1. 核心路由

| 任务类型 | 用哪个 skill | 不用什么 |
|---------|-------------|---------|
| 读/写/搜索 Wiki 笔记 | **`obsidian-vault`** | 不直接读 `~/wiki/*.md` |
| 维护（断链/孤立/过期/index 重建） | **`wiki-maintenance`** | 不手撸脚本 |
| Wiki 自动进化机制（4 层架构） | **`wiki-maintenance`** | — |
| 在 Wiki 里查具体知识（公司/方法论） | **`obsidian-vault` → `obsidian search`** | 不要 `cat ~/wiki/concepts/X.md` |
| 写入 Wiki（创建/更新页面） | **`obsidian-vault` → CLI/Python + Hook** | 不要手动 append log.md |

## 2. 关键约束（所有 Wiki 操作的硬规则）

### 写日志 + 会话沉淀

**会话沉淀（自动）**：
```
session:end → session-to-raw hook → raw/sources/ → ingester → wiki
```
不需要手动。

**Wiki 改动记 log**：追加一行到 log.md（找时间顺序位置，不 append 到末尾）：
```
## [YYYY-MM-DD HH:MM] <action> | <页面> | <说明>
```

**旧 hook 已删除**：`wiki_layer1_hook.py`（2026-07-03 清理，被 session-to-raw 取代）。

### 不直接编辑
- ❌ `index.md`（自动生成，会被覆盖）
- ❌ `log.md` 末尾（必须用 hook）
- ❌ `raw/` 下任何文件

### 创建/更新必查 index.md
- 路径：`~/wiki/index.md`
- 避免重复造轮

### frontmatter 必填字段
```yaml
---
title: 页面标题
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: meta
tags: [domain-tag]
---
```

## 3. 目录速查

```
~/wiki/
├── SCHEMA.md           ← 完整规范（301 行，schema/命名/tag/frontmatter）
├── index.md            ← 自动生成的目录索引
├── log.md              ← 时间序操作日志（append-only）
├── CLAUDE.md           ← Wiki 操作的红线清单
├── OBSIDIAN-GUIDE.md   ← Obsidian 五件套使用指南
├── entities/           ← 公司/人物/系统组件
├── concepts/           ← 方法论/框架/评分体系
├── comparisons/        ← 多方案对比
├── queries/            ← Dataview 查询
├── diagnostics/        ← 诊断报告
├── raw/                ← 原始素材（不被自动编辑）
│   ├── sources/        ← 会议纪要/报告/论文
│   ├── articles/       ← 抓取的文章
│   ├── papers/         ← 论文
│   ├── notes/          ← 临时笔记
│   └── transcripts/    ← 视频/音频转录
├── templates/          ← 页面模板
├── archive/            ← 归档（deprecated/raw）
└── scripts/            ← wiki_maintenance.py + wiki_converge.py（与 ~/.hermes/scripts/ 同步）
```

## 4. 标签体系（来自 SCHEMA.md §5）

**领域标签**：`investment` | `policy` | `health` | `system` | `research` | `ai` | `hermes` | `tools` | `tech` | `meta` | `nuwa` | `finance` | `architecture` | `automation` | `comparison` | `diagnostics`

**类型字段**：`entity` | `concept` | `comparison` | `query` | `raw` | `meta` | `guide` | `daily` | `summary` | `session`

## 5. 常见操作的标准流

### 5.1 创建新页面
```bash
# 1. 查 index.md 确认无重复
# 2. 写文件（带完整 frontmatter）
# 3. 追加一行到 log.md（找时间顺序位置插入）
# 4. 触发 ingest（手动 or 等 02:00 Cron）
python ~/AppData/Local/hermes/scripts/wiki_auto_ingest.py
```

### 5.2 更新现有页面
```bash
# 1. 读现有内容（避免覆盖）
# 2. bump updated 字段 + 追加内容（不覆盖）
# 3. 追加一行到 log.md（找时间顺序位置插入）
```

### 5.3 批量维护（用户说"全部处理"时）
→ **完整加载** `wiki-maintenance` skill，按 Layer 4 流程跑（5 轮级联）

### 5.4 查询某领域知识
→ 用 `obsidian-vault` skill 的 `obsidian search` 或 Dataview，不要 `cat` 大文件

## 6. 三个不变量（违反会污染 Wiki）

1. **log.md 时间序**：永远用 hook（按时间戳插入），不手动 append
2. **raw 保护**：`raw/sources/` 下已 `.ingested` 的文件不会被重复处理（hook 自带后缀保护）
3. **archive 双向引用**：deprecated 页面移到 archive 后，必须在原位置留 stub 或更新所有反向链接（276 处断链的真实教训）

## 7. 相关 Skill 索引

- `obsidian-vault` — 17KB，Wiki 全部操作（读写/CLI/CANVAS/Bases/defuddle）
- `wiki-maintenance` — 26KB，四层进化机制 + 全部 Pitfall + 修复脚本
- `session-to-raw-hook` — 会话→raw 自动沉淀管道
- `knowledge-base` — 知识系统顶层入口

## 8. 路径常量

```bash
# Linux/macOS/WSL/Git Bash
export WIKI_DIR=~/wiki

# Windows (PowerShell)
$env:WIKI_DIR = "$HOME\wiki"
```

所有脚本自动读取 `WIKI_DIR` 环境变量，未设置时默认 `~/wiki`。

## 9. 触发条件（什么时候该加载本 skill）

- 用户提到"Wiki"/"知识库"/"Obsidian"/"~/wiki"
- 需要创建/更新/搜索 wiki 页面
- 需要查询某公司/某方法论的笔记
- 不确定该用什么 skill 时（路由作用）