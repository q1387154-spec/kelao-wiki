# Kelao Wiki — Obsidian Knowledge Base Architecture

> 四层自动进化 Wiki 架构，可移植到任何 Hermes Agent 或独立 Obsidian 用户。
> Fork 后填入自己的路径，30 分钟内可运行。

---

## 架构总览

```
会话结束 (on_session_finalize)
  → session-to-raw hook
  → raw/sources/           原始纪要
  → wiki-auto-ingest       每日 02:00
  → concepts/ | entities/ 结构化页面
  → wiki-maintenance       每周日 03:00 — 断链/孤立/stale 检测
  → wiki-converge          每月 1 日 03:00 — 归档/合并
```

---

## 目录结构

```
kelao-wiki/
├── README.md                 ← 本文件
├── SCHEMA.md                 ← Wiki 规范：frontmatter / 目录协议 / 四层机制
├── SKILL.md                  ← 入口路由：LLM 何时该用 Wiki
├── OBSIDIAN-GUIDE.md         ← Obsidian + 插件配置指南
├── index.md                  ← 自动生成的页面索引（勿手动编辑）
├── log.md                    ← 时间序操作日志（自动追加，勿手动编辑）
│
├── concepts/                 ← 方法论 / 框架 / 评分体系
├── entities/                 ← 公司 / 人物 / 系统组件
├── comparisons/              ← 多方案对比
├── queries/                  ← Dataview 预编译查询
├── raw/                      ← 原始素材（不被直接编辑）
│   └── sources/            ← 会议纪要 / 报告 / 论文
├── templates/                ← Obsidian 页面模板
├── archive/                  ← 已归档页面
└── scripts/                  ← 维护工具链
    ├── wiki_maintenance.py      ← Layer 2：lint + stale 标记
    ├── wiki_auto_ingest.py      ← raw → wiki 结构化提炼
    ├── wiki_converge.py        ← Layer 3：月度归档合并
    ├── rebuild_index.py        ← 重建 index.md
    └── fix_archive_stubs.py    ← 废弃页面归档辅助
```

---

## 快速开始（移植步骤）

### 第一步：Fork + 克隆

```bash
git clone https://github.com/YOUR_NAME/kelao-wiki.git
cd kelao-wiki
```

### 第二步：设置环境变量

```bash
# Linux/macOS/WSL
export WIKI_DIR=/path/to/your/wiki

# Windows (Git Bash)
export WIKI_DIR=/c/Users/yourname/wiki

# 或写入 shell 配置 (.bashrc / .zshrc) 使其永久生效
```

### 第三步：安装依赖

```bash
# 仅需 Python 3.9+，无第三方依赖（纯标准库）
python3 --version  # 确认 >= 3.9
```

### 第四步：配置 Obsidian

1. 下载 [Obsidian](https://obsidian.md)
2. 打开 Obsidian → 「打开本地仓库」→ 选择 `WIKI_DIR` 所在目录
3. 安装社区插件：Dataview、Templater、Graph Analysis

### 第五步：验证

```bash
# 检查 index.md 是否能生成
python scripts/rebuild_index.py --dry-run

# 运行健康检查（不写入任何文件）
python scripts/wiki_maintenance.py --dry-run
```

### 可选：接入 Hermes Agent

如果你是 Hermes Agent 用户，在 `config.yaml` 中添加：

```yaml
skills:
  external_dirs:
    - $WIKI_DIR
```

---

## 核心脚本

### wiki_maintenance.py（Layer 2 — 每周日 03:00）

```bash
# 检查模式（只读，不写入 log/index）
python scripts/wiki_maintenance.py --dry-run

# 真实检查（写入 log.md + 重建 index.md）
python scripts/wiki_maintenance.py
```

**检查项**：断链 / 孤立页面 / 过时 >7 天 / 重复标题 / 缺 frontmatter

---

### wiki_auto_ingest.py（每日 02:00 Cron）

```bash
# 扫描 raw/sources/ 下未 ingest 的 .md 文件
python scripts/wiki_auto_ingest.py --dry-run

# 真实执行
python scripts/wiki_auto_ingest.py
```

---

### wiki_converge.py（每月 1 日 03:00）

```bash
python scripts/wiki_converge.py --dry-run
python scripts/wiki_converge.py
```

**动作**：归档 >30 天 stale 页面 / 合并相似标题 / 反向链接补全

---

## frontmatter 规范

每个页面必须包含：

```yaml
---
title: 页面标题
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: entity | concept | comparison | query | raw
tags: [domain-tag, sub-tag]
sources: []        # 可选
confidence: high   # 可选
status: fresh      # 可选：fresh | stale | deprecated
---
```

**类型**：
- `entity` — 公司 / 人物 / 系统组件
- `concept` — 方法论 / 框架 / 评分体系
- `comparison` — 多方案对比
- `query` — Dataview 查询页
- `raw` — 原始素材

**领域标签**：`investment` | `policy` | `health` | `system` | `ai` | `hermes` | `meta`

---

## 四层进化机制

| 层 | 触发 | 功能 |
|----|------|------|
| Layer 1 | 每次对话后（LLM 调 hook） | raw/sources/ 纪要 + 追加 log.md |
| Layer 2 | 每周日 03:00（Cron） | 断链 / 孤立 / 过时 / 重复检测 |
| Layer 3 | 每月 1 日 03:00（Cron） | 归档废弃页 + 合并重复 |
| Layer 4 | 人工批量修复 | 5 轮级联修复脚本 |

---

## 路径常量

所有脚本通过环境变量 `$WIKI_DIR` 读取路径。默认值：

| 变量 | 默认值（Windows） |
|------|-----------------|
| `WIKI_DIR` | `C:/Users/liuhanwen664/wiki` |

---

## FAQ

**Q: 可以不用 Hermes Agent 独立使用吗？**
可以。Scripts 纯 Python，无 Agent 依赖。只要设好 `WIKI_DIR`，Obsidian 打开即可。

**Q: 如何迁移已有笔记？**
把现有 `.md` 文件放入对应目录（concepts/ / entities/ / comparisons/），按 frontmatter 规范补充元数据，跑 `rebuild_index.py` 即可。

**Q: session-to-raw hook 是干什么的？**
自动把对话纪要写入 `raw/sources/`，供后续 `wiki_auto_ingest.py` 提炼结构化页面。不接入 Hermes 时可手动写入。

**Q: Dataview 查询不显示数据？**
确认：1) Dataview 插件已启用；2) 笔记有正确 frontmatter；3) 查询路径正确。

---

## License

MIT — Fork 后可自由改造。
