---
title: Obsidian 使用指南
type: guide
tags: [obsidian, tools, wiki, knowledge-management]
sources: []
created: 2026-06-09
updated: 2026-07-06
confidence: high
---

# 🎨 Obsidian 使用指南

> **最后更新**：2026-07-06
> **维护者**：克劳 🦞
> 克劳知识库：`~/wiki/`

## 0. 快速定位

| 任务 | 入口 |
|------|------|
| 打开知识库 | `C:\Program Files\Obsidian\Obsidian.exe ~/wiki` |
| 查看总览 | `queries/investment-overview.md` |
| 维护检查 | `Ctrl+P` → `wiki-maintenance`（或在 Hermes 里跑 `python ~/.hermes/scripts/wiki_maintenance.py`）|
| 查看知识网络 | `Ctrl+G` 打开关系图 |

## 1. 关系图分组配置

### 方法：在关系图设置中手动配置

1. 打开关系图（`Ctrl+G`）
2. 点击右上角齿轮图标（设置）
3. 找到 **"分组"** 部分
4. 添加以下分组：

| 分组名称 | 文件夹路径 | 颜色 |
| ---- | -------------- | ----- |
| 概念 | `concepts/` | 🔵 蓝色 |
| 实体 | `entities/` | 🟢 绿色 |
| 对比 | `comparisons/` | 🟡 黄色 |
| 查询 | `queries/` | 🟣 紫色 |
| 原始 | `raw/` | ⚪ 灰色 |

## 2. 推荐插件

### 2.1 Dataview（核心）

**用途**：用代码查询笔记，生成动态表格

**安装**：设置 → 社区插件 → 关闭"安全模式" → 搜索 "Dataview" → 安装 → 启用

**验证**：打开 `queries/investment-overview.md`，如果看到表格数据，说明安装成功

### 2.2 Templater（模板）

**用途**：快速创建带 frontmatter 的新笔记

**安装**：同上，搜索 "Templater"

**配置**：设置 → Templater → 模板文件夹 → 选择 `templates`

### 2.3 Graph Analysis（关系图分析）

**用途**：分析关系图的中心节点、发现孤立页面

**安装**：同上，搜索 "Graph Analysis"

### 2.4 Mind Map（思维导图）

**用途**：把页面转成思维导图

**快捷键**：`Ctrl+Shift+M`

## 3. 日常使用流程

### 3.1 查看知识网络

```
1. Ctrl+G 打开关系图
2. 右侧面板勾选"概念"和"实体"分组
3. 滚轮缩放，拖拽节点
4. 点击节点快速跳转
```

### 3.2 创建新笔记

```
1. Ctrl+N 新建笔记
2. 使用模板（Templater）
3. 填写 frontmatter（必填字段见 §5）
4. 添加 wikilink 链接到相关页面
5. 保存到对应文件夹（concepts/ 或 entities/）
6. 调 hook 记 log：
   python ~/.hermes/scripts/wiki_maintenance.py  # Layer 1 hook 已由 session-to-raw 自动处理
```

### 3.3 维护更新

```
1. 运行 wiki_maintenance.py 查健康度（断链/孤立/过时）
2. 补孤立页面的反向链接
3. 更新 frontmatter 中的 updated 日期
4. 不手动 append log.md（用 hook）
```

## 4. frontmatter 规范

每个 wiki 页面必须包含：

```yaml
---
title: 页面标题
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: entity | concept | comparison | query | raw
tags: [domain-tag, sub-tag]
sources: []
confidence: high | medium | low
---
```

**type 字段**：
- `entity`：公司/人物/系统组件
- `concept`：方法论/框架/评分体系
- `comparison`：多方案对比
- `query`：Dataview 查询页
- `raw`：原始素材

## 5. 快捷键速查

| 功能 | 快捷键 | 说明 |
|------|--------|------|
| 全局关系图 | `Ctrl+G` | 查看所有页面链接 |
| 快速搜索 | `Ctrl+O` | 跳转任意页面 |
| 命令面板 | `Ctrl+P` | 执行任何命令 |
| 新建笔记 | `Ctrl+N` | 创建新页面 |
| 插入链接 | `[[` | 自动弹出 wikilink |
| 反向链接 | 页面底部 | 谁链接了我 |
| 本地关系图 | 页面底部 | 单个页面的链接 |
| 思维导图 | `Ctrl+Shift+M` | 当前页转思维导图 |

## 6. 标签规范

**领域标签**：`investment` | `policy` | `health` | `system` | `research` | `ai` | `hermes` | `tools` | `tech` | `meta` | `nuwa` | `finance`

**子标签**：`stock` | `framework` | `scoring` | `method` | `deadline` | `tcm` | `config` | `cron`

## 7. 常见问题

### Q: Dataview 查询不显示数据？
A: 检查：1. Dataview 插件是否启用；2. 笔记是否有正确的 frontmatter；3. 文件夹路径是否正确

### Q: 关系图不显示节点？
A: 检查：1. 笔记是否有 wikilink 链接；2. 链接的目标页面是否存在；3. 关系图设置中是否勾选了相应分组

### Q: 模板不生效？
A: 检查：1. Templater 插件是否启用；2. 模板文件夹路径是否正确设置为 `templates`

## 8. 进阶技巧

### 8.1 过滤关系图
```
关系图设置 → 过滤 → 排除文件夹
→ 添加：raw/（排除原始素材）
→ 添加：templates/（排除模板）
```

### 8.2 自定义外观
```
设置 → 外观 → 主题
设置 → 社区主题 → 浏览
```

### 8.3 同步
```
设置 → 同步 → 启用 Obsidian Sync
或 Git 插件手动同步
```

## 9. 维护机制（Wiki 健康体系）

### 三层自动进化

| 层 | 触发 | 内容 |
|----|------|------|
| Layer 1 | 每次对话后（LLM 手动调 hook） | 写 raw/sources/ 会话纪要 + 追加 log.md |
| Layer 2 | 周日 03:00（Cron） | 断链/孤立/过时/重复/缺 fm 检查 |
| Layer 3 | 每月 1 日 03:00（Cron） | 归档废弃页 + 合并重复 + 收敛报告 |

### 关键脚本

| 脚本 | 作用 |
|------|------|
| `~/.hermes/scripts/wiki_maintenance.py` | Layer 2 lint 检查（Layer 1 hook 由 session-to-raw 自动处理） |
| `~/.hermes/scripts/wiki_maintenance.py` | Layer 2 lint 检查 |
| `~/.hermes/scripts/wiki_converge.py` | Layer 3 知识收敛 |
| `~/.hermes/scripts/fix_archive_stubs.py` | archive 后留 redirect stub |
| `~/.hermes/scripts/rebuild_index.py` | 重建 index.md |
| `~/AppData/Local/hermes/scripts/wiki_auto_ingest.py` | raw/sources → wiki 页面自动消化 |

### 当前健康状态（2026-07-06）

```
✅ 断链:       0
✅ 孤立页面:   0
✅ 过时页面:   0
✅ 重复组:     0
✅ 缺 frontmatter: 0
✅ 命名不规范: 0
✅ 位置错放:   0
```

> 上表为克劳知识库状态。Fork 后请运行 `python scripts/wiki_maintenance.py --dry-run` 查看你自己的状态。