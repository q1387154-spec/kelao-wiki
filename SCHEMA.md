---
title: Wiki Schema
---
# Wiki Schema

> 克劳 Wiki 结构与操作规范。LLM 是程序员，人是审核者。

## 1. Domain

覆盖四大领域：

| 领域 | 内容范围 | 示例 |
|------|---------|------|
| 投资 | 持仓分析/选股方法论/思维人物框架/市场研判 | 七星评分/三轨猎手/段永平心智 |
| 政策 | 申报窗口/deadline/关联度评分/行业政策 | 青浦服务业引导资金/低空经济措施 |
| 健康 | 体重/饮食/运动/中医方剂/用药记录 | BMI追踪/荨麻疹方案/防风通圣丸 |
| 系统 | Hermes 配置/Cron/Skill/Gateway/技术栈 | config.yaml/gateway 编码/agent 配置 |

**领域标签**：`investment` / `policy` / `health` / `system`

## 2. Directory Structure

```
C:\Users\liuhanwen664\wiki/
├── SCHEMA.md              ← 本文件，规则定义
├── index.md               ← 内容索引（目录+摘要）
├── log.md                 ←  chronological 操作日志
├── entities/              ← 具体实体（公司/人物/系统组件/个股）
├── concepts/              ← 方法论/框架/流程/评分体系
├── comparisons/           ← 多方案/多源对比（A vs B）
├── queries/               ← Dataview 查询（可选）
├── templates/             ← 页面模板
└── raw/
    └── sources/           ← 原始文档（论文/报告/会话纪要）
```

**规则**：
- 具体实体（股票/人物/系统）→ `entities/`
- 方法论/框架/评分体系 → `concepts/`
- 多源对比/冲突 → `comparisons/`
- 原始文档 → `raw/sources/`

## 3. Naming Convention

- 文件名：全小写，连字符分隔，无空格
- 格式：`snake-case.md` 或 `kebab-case.md`
- 示例：`liuli-health.md` / `policy-radar-2026-06-09.md`
- 日期格式：`YYYY-MM-DD`
- 个股：`600519-贵州茅台.md`（代码-名称）

## 4. Frontmatter

每个 wiki 页面必须包含：

```yaml
---
title: 页面标题
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: entity | concept | comparison | query | raw
tags: [domain-tag, sub-tag]
sources: [raw/sources/source-file.md]
confidence: high | medium | low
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

**action 类型**：`ingest` / `update` / `lint` / `cleanup` / `rebuild` / `system`

**查询命令**：`grep "^## \[" log.md | tail -10`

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
- 对话超过 5 轮且有实质内容
- 用户说"研究"/"分析"/"评估"/"存入 Wiki"

**输出路径：** `raw/sources/会话纪要_YYYY-MM-DD-主题.md`
**自动 ingest：** 每日 02:00 Cron 自动处理 raw/ → wiki 页面


## 11. Lint Checklist（定期执行）

每次 lint 检查：
- [ ] 断链（`[[xxx]]` 指向不存在的文件）
- [ ] 孤立页面（0 个 inbound link）
- [ ] 过时内容（> 30 天未更新的政策/股价页面）
- [ ] 重复页面（相似内容的 entity/concept）
- [ ] 缺失交叉引用
