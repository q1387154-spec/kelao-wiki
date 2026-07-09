---
title: Wiki Schema
created: 2026-06-09
updated: 2026-07-07
type: meta
tags: [meta, wiki]
---

title: 页面标题
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: entity | concept | comparison | query | raw
tags: [domain-tag, sub-tag]
sources: [raw/sources/source-file.md]
confidence: high | medium | low
status: fresh | stale | deprecated   # 可选；stale >30天自动标记
superseded_by: [新页面路径]            # 可选；标记后自动归档
stale_reason: 说明文字                  # 可选；说明为何标记stale
---
```

| 字段 | 说明 | 必填 |
|------|------|------|
| title | 页面标题 | 是 |
| created | 首次创建日期 | 是 |
| updated | 最后更新日期 | 是 |
| type | 页面类型 | 是 |
| tags | 领域标签（见下方） | 是 |
| sources | 来源文件 | 否（手动创建时可空） |
| confidence | 置信度 | 否（政策/数据类推荐填写） |

## 5. Tag Taxonomy

```
领域标签: investment | policy | health | system
子标签:   stock | framework | scoring | method | deadline | TCM | config | cron
```

**规则**：每个页面的标签必须来自此列表。新增标签先在本文件添加。

## 6. Page Creation Thresholds

| 条件 | 操作 |
|------|------|
| 实体出现 ≥2 次或某次任务的中心 | 创建 entity 页面 |
| 方法论/框架/评分体系 | 创建 concept 页面 |
| 多源数据/方案对比 | 创建 comparison 页面 |
| 单次对话纪要/日报 | 写入 raw/sources/ |
| 传递性引用/临时话题 | **不创建页面** |
| 页面 > 200 行 | 拆分为多个子页面 |

## 7. Update Policy

新信息到来时：
1. **检查日期**：新来源覆盖旧内容
2. **冲突处理**：保留新旧两个版本，标注日期和来源
3. **标记过时**：超过 30 天未更新的页面加 `⚠️` 标记
4. **不直接删除**：过时内容标注 `⚠️ 已过期`，保留历史参考

## 8. Cross-Linking Rules

- 每个页面至少 2 个 outbound `[[wikilink]]`
- 更新页面时同时更新所有 inbound 链接
- `index.md` 每次 ingest 后必须更新

## 9. Log Format

每次操作追加到 `log.md`：

```markdown
## [YYYY-MM-DD] action | 标题
- 简短描述（谁做了什么，结果如何）
```

**action 类型**：`ingest` / `update` / `lint` / `cleanup` / `rebuild` / `system` / `layer1-hook`

**查询命令**：`grep "^## \[" log.md | tail -10`

**自动挂钩（2026-06-26 起）**：
- 每次 Wiki 改动后必须调用 `python ~/.hermes/scripts/wiki_layer1_hook.py <action> <path> --reason "..."`
- 脚本会自动写 `raw/sources/会话纪要_<日期>_<action>_<path>.md` 和追加 log.md
- 自动 ingester 每日 02:00 会拾取新写的纪要
- **不要 append 手动 log 到 log.md 末尾**——hook 脚本会处理，避免时间序列混乱

## 10. Ingest Workflow

每次处理新源文档时：
1. 读 `SCHEMA.md`（理解规范）
2. 读 `index.md`（确认是否已有相关页面）
3. 读已有相关页面（避免重复）
4. 分析新源文档，提取关键信息
5. 判断写入 `entities/` / `concepts/` / `comparisons/`
6. 如已有相关页面 → 更新（合并，不覆盖）
7. 如新页面 → 创建，带完整 frontmatter
8. 更新 `index.md`
9. 追加 `log.md`
10. 如有对比/矛盾 → 创建 `comparisons/` 页面

### 10.1 自动沉淀规则（对话→raw/sources/）

每次重要对话结束，自动写入 `raw/sources/会话纪要_YYYY-MM-DD-主题.md`：

**以下情况全部写入（不判断重要性）：**
1. 政策/申报/deadline 相关
2. 股票/持仓/评分/选股相关
3. 健康/饮食/运动/中医相关
4. 系统配置/技术/工具链相关
5. 任何超过 5 轮对话的深入讨论
6. 用户说"记下来"/"存入"/"这个要记住"
7. 每次 Cron 任务执行结果（Policy Radar/选股信号等）
8. Wiki/记忆/技能相关的任何操作
9. 用户发图片让我分析的对话
10. 任何我觉得"以后可能需要回溯"的内容

**写入格式：**
```markdown
# 会话纪要：YYYY-MM-DD-主题
## 摘要（3-5 句话概括）
## 关键决策
- 决策1
- 决策2
## 结论/方案
## 领域（investment/policy/health/system/research/other）
## 置信度（高/中/低）
```

**不写：** 普通闲聊/简单问答/天气查询/一次性确认

### 10.2 研究者循环（Researcher Loop）

> 核心：LLM 本身就是研究者。每次研究类任务自动走闭环，知识自动沉淀。

**循环流程：**

```
选题 → 假设 → 实验 → 分析 → 总结 → 回到选题
```

| 步骤 | 说明 | 输出 |
|------|------|------|
| 选题 | 判断问题是否值得研究 | 研究范围 |
| 假设 | 提出可验证的假设 | 假设列表 |
| 实验 | 搜索/代码/对比/读论文 | 数据/结果 |
| 分析 | 数据支持假设吗？置信度？ | 结论 |
| 总结 | 写入 Wiki + log | 可回溯记录 |

**触发条件（自动执行，不需要用户指定）：**
- 涉及论文/arxiv/技术趋势
- 涉及多方案对比/选型
- 涉及股票/政策/行业深度分析
- 涉及架构/系统设计的技术讨论
- 对话超过 3 轮且有实质内容
- 用户说"研究"/"分析"/"评估"/"存入 Wiki"

**内容价值判断（与触发条件叠加使用，2026-06-26 统一）**：
- ✅ 入 Wiki：新事实/新数据、新方法/新工具、新决策/新规则
- ❌ 不入 Wiki：闲聊、元讨论、纠错过程
- ⚠️ 例外：纠错过程如果产生最终结论（如发现 bug 根因 + 修复方案）→ 写入 wiki 记录

**输出路径：** `raw/sources/会话纪要_YYYY-MM-DD-主题.md`
**自动 ingest：** 每日 02:00 Cron 自动处理 raw/ → wiki 页面


## 11. 自动维护机制（三层进化）

### Layer 1：任务前后挂钩（每次对话，LLM 执行）

**前置检查**：
1. 读 `~/wiki/log.md` 最后 10 条 → 了解最近干了什么
2. 搜索 `~/wiki/` 相关页面 → 避免重复造轮
3. 如果已有相关页面 → 读内容，作为上下文

**后置更新**：
1. 新知识 → 先查已有页面，能更新就不新建
2. 更新旧页面 → bump `updated` 日期 + 追加内容
3. 新建页面 → 检查是否与已有页面重复/关联，加反向链接
4. 写一行到 `log.md`

**触发条件**（自动执行，不需要用户指定）：
- 任何涉及投资/政策/健康/系统配置的实质讨论
- 任何超过 3 轮对话的深入分析
- 任何 Cron 任务执行结果
- 任何新信息覆盖旧信息（矛盾/更新）

**内容价值判断（统一标准，见前文 AutoResearch Loop 部分）**：
- ✅ 新事实/新数据、新方法/新工具、新决策/新规则 → 写入
- ❌ 闲聊、元讨论、纠错过程 → 不写入（除非有最终结论）

### Layer 2：Cron 每周维护（周日 03:00）

脚本：`wiki_maintenance.py`（`~/.hermes/scripts/wiki_maintenance.py`）

| 检查项 | 动作 |
|---|---|
| 断链 | `[[xxx]]` 指向不存在的文件 → 报告列表 |
| 孤立页面 | 0 个 inbound link → 标记 `status: orphan` |
| 过时内容 | >7 天未更新 → 报告列表 |
| 重复检测 | 相似标题/内容 → 输出合并建议 |
| 缺失 frontmatter | 报告列表 |
| raw 清理 | ingest 后 >3 天的 raw 文件 → 归档到 archive/raw/ |
| index.md 重建 | 重新扫描全目录，更新索引 |

### Layer 3：月度知识收敛（每月 1 日 03:00）

脚本：`wiki_converge.py`（`~/.hermes/scripts/wiki_converge.py`）

| 动作 | 条件 |
|---|---|
| 死页面候选 | stale >30天 + 0 inbound → 报告 |
| **已废弃标记** | `superseded_by` 字段 → 自动归档到 `archive/deprecated/` |
| **合并候选** | 标题相似度 >70% → 报告（需人工审批） |
| **反向链接补全** | 新页面 → 扫描所有旧页面自动补全 |

> ✅ Layer 3 自动归档已废弃页面（`superseded_by` 标记），合并候选和死页面删除仍需人工审批。

## Tag Mapping (auto-migration)

When ingesting new pages, use the canonical tags above. If a page was
written with non-canonical tags (e.g., `A-share`, `hk-stock`, `karpathy`),
they are auto-mapped to canonical tags during lint:

- `A-share` → `investment`
- `hk-stock` → `investment`
- `karpathy` → `ai`
- `hermes` → `hermes` (already canonical)
- `csm` → `investment`
- `medication` → `health`
- (full mapping table in `wiki_lint_full.py`)
