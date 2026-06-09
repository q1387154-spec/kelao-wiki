# Wiki Log

> 操作日志。每次重要 wiki 操作追加一行。
> 查询：`grep "^## \[" log.md | tail -10`

---

## [2026-06-09] lint | 断链修复
- `five-dimension-committee.md`：`[[七星评价系统·中国版]]` → `[[concepts/seven-star-china]]`
- `five-dimension-committee.md`：`[[七星评价系统·国际版]]` → `[[concepts/seven-star-global]]`
- `five-dimension-committee.md`：`replaced_by` 字段修复
- `hefei-guozi-new-frontiers.md`：`[[concepts/seven-star-evaluation-system]]` → `[[concepts/investment-framework]]`
- `investment-decision.md`：`[[concepts/seven-star-evaluation-system]]` → `[[concepts/seven-star-china]]`
- `investment-framework.md`：2 处 `[[concepts/seven-star-evaluation-system]]` → `[[concepts/seven-star-china]]`
- `karpathy-llm-wiki.md`：`[[wikilinks]]` → 忽略（模板文本）
- 断链总计：核心页面已修复，剩余为 raw/templates 历史占位符（不影响 Obsidian 使用）

## [2026-06-09] rebuild | Policy Radar 存入 Wiki
- 新建：`concepts/policy-radar-2026-06-09.md`（6 项政策 + deadline 汇总）
- 路径修正：先写到错误路径 `~/AppData/Local/hermes/wiki`，后复制到 `C:\Users\liuhanwen664\wiki\`

## [2026-06-09] ingest | 七星持仓评分 2026-06-08
- 新建：`concepts/portfolio-seven-star-report-2026-06-08.md`

## [2026-06-09] system | 系统审计
- 写入：`diagnostics/system-audit-2026-06-09.md` + `entities/克劳系统配置.md`
- 写入：`diagnostics/usage-stats-2026-06-09.md`（30 sessions, 75M input）

## [2026-06-09] cleanup | AgentMemory 完全删除
- 删除：`~/.agentmemory/` 目录、桥接脚本、npm 包
- 记忆架构降级为两层（Wiki + 内置 memory）

## [2026-06-07] ingest | 七星持仓评分 2026-06-07
- 新建：`concepts/portfolio-seven-star-report-2026-06-07.md`

## [2026-06-07] rebuild | 七星系统拆分为中国版/国际版
- 删除：`seven-star-evaluation-system.md`（原版）
- 新建：`seven-star-china.md`（中国版）
- 新建：`seven-star-global.md`（国际版）

## [2026-06-07] ingest | 七星系统增强：四位方法论融入子评分项
- D1 新增社保基金信号
- D2 新增王宁·情绪消费/IP 经济
- D3 新增 Serenity·供应链瓶颈
- D5 新增林园·人口结构
- D6 新增 Serenity·信息差套利

## [2026-06-05] ingest | 合肥国资新风口
- 新建：`concepts/hefei-guozi-new-frontiers.md`（核聚变/量子/低空经济）

## [2026-06-04] rebuild | P2 页面补全
- 新建：`concepts/health-tracking.md`
- 新建：`entities/xuxiong-health.md`
- 新建：`concepts/hermes-config.md`
- 新建：`concepts/skill-management.md`
- 新建：`comparisons/memory-tools.md`

## [2026-06-04] rebuild | P0/P1 Wiki 页面重建
- 新建：`entities/zhao-shang-bank.md` `entities/zhong-an-peace.md` `entities/zhong-ji-xu-chuang.md`
- 新建：`concepts/five-dimension-scoring.md` `concepts/investment-decision.md` `concepts/investment-framework.md`

## [2026-06-04] ingest | 旧 wiki 内容迁移
- 复制 6 篇会话日报到 `raw/articles/`
- 复制旧 Schema 到 `raw/articles/`

## [2026-06-04] ingest | Wiki 初始化
- 创建 `SCHEMA.md` `index.md` `log.md`
- 创建 entities/concepts/comparisons 目录结构
- 迁移 OpenClaw 旧 wiki 内容（30 页重建中）

## [2026-06-09 19:00] lint | 每周 Wiki 健康检查

### 断链 ⚠️
  index.md → [[concepts/munger-mind]]
  OBSIDIAN-GUIDE.md → [[wikilink]]
  OBSIDIAN-GUIDE.md → [[wikilink]]
  SCHEMA.md → [[wikilink]]
  SCHEMA.md → [[xxx]]
  concepts\five-dimension-committee.md → [[七星评价系统·中国版]]
  concepts\five-dimension-committee.md → [[七星评价系统·国际版]]
  concepts\hefei-guozi-new-frontiers.md → [[concepts/seven-star-evaluation-system]]
  concepts\investment-decision.md → [[concepts/seven-star-evaluation-system]]
  concepts\investment-framework.md → [[concepts/seven-star-evaluation-system]]
  concepts\investment-framework.md → [[concepts/seven-star-evaluation-system]]
  concepts\karpathy-llm-wiki.md → [[wikilinks]]
  raw\articles\daily_summary-2026-04-23.md → [[reply_to_current]]
  raw\articles\daily_summary-2026-04-23.md → [[reply_to_current]]
  raw\articles\daily_summary-2026-04-24.md → [[reply_to_current]]
  raw\articles\daily_summary-2026-04-24.md → [[reply_to_current]]
  raw\articles\daily_summary-2026-04-24.md → [[reply_to_current]]
  raw\articles\daily_summary-2026-04-24.md → [[reply_to_current]]
  raw\articles\SOUL_WIKI_SCHEMA.md → [[wikilink]]
  raw\articles\SOUL_WIKI_SCHEMA.md → [[karpathy-llm-wiki方法论]]
  raw\articles\SOUL_WIKI_SCHEMA.md → [[RAG对比]]
  raw\articles\SOUL_WIKI_SCHEMA.md → [[Farzapedia案例]]
  templates\concept-template.md → [[相关概念1]]
  templates\concept-template.md → [[相关概念2]]
  templates\entity-template.md → [[相关概念1]]
  templates\entity-template.md → [[相关概念2]]

### 过时页面(>30天) ⚠️
  raw\articles\daily_summary-2026-04-18.md (52 天未更新)
  raw\articles\daily_summary-2026-04-19.md (51 天未更新)
  raw\articles\daily_summary-2026-04-22.md (48 天未更新)
  raw\articles\daily_summary-2026-04-23.md (47 天未更新)
  raw\articles\daily_summary-2026-04-24.md (46 天未更新)
  raw\articles\daily_summary-2026-04-26.md (44 天未更新)
  raw\articles\SOUL_WIKI_SCHEMA.md (47 天未更新)

### 孤立页面 ⚠️
  index.md（无 inbound link）
  log.md（无 inbound link）
  OBSIDIAN-GUIDE.md（无 inbound link）
  SCHEMA.md（无 inbound link）
  知识进化看板.md（无 inbound link）
  comparisons\memory-tools.md（无 inbound link）
  concepts\abel-mind.md（无 inbound link）
  concepts\buffett-mind.md（无 inbound link）
  concepts\cron-system.md（无 inbound link）
  concepts\duan-yongping-mind.md（无 inbound link）
  concepts\five-dimension-committee.md（无 inbound link）
  concepts\five-dimension-scoring.md（无 inbound link）
  concepts\global-stock-screening-2026-06-08-v2.md（无 inbound link）
  concepts\global-stock-screening-2026-06-08.md（无 inbound link）
  concepts\health-tracking.md（无 inbound link）
  concepts\hefei-guozi-new-frontiers.md（无 inbound link）
  concepts\hermes-config.md（无 inbound link）
  concepts\investment-decision.md（无 inbound link）
  concepts\investment-framework.md（无 inbound link）
  concepts\karpathy-llm-wiki.md（无 inbound link）
  concepts\lin-yuan-mind.md（无 inbound link）
  concepts\memory-system.md（无 inbound link）
  concepts\mind-orchestrator.md（无 inbound link）
  concepts\obsidian-cli.md（无 inbound link）
  concepts\policy-radar-2026-06-09.md（无 inbound link）
  concepts\policy-system.md（无 inbound link）
  concepts\portfolio-seven-star-report-2026-06-07.md（无 inbound link）
  concepts\portfolio-seven-star-report-2026-06-08.md（无 inbound link）
  concepts\seven-star-china.md（无 inbound link）
  concepts\seven-star-global.md（无 inbound link）
  concepts\skill-management.md（无 inbound link）
  concepts\wiki-overview.md（无 inbound link）
  concepts\克劳三轨迭代选股方法论.md（无 inbound link）
  diagnostics\system-audit-2026-06-09.md（无 inbound link）
  diagnostics\usage-stats-2026-06-09.md（无 inbound link）
  entities\603589-口子窖.md（无 inbound link）
  entities\688017-绿的谐波.md（无 inbound link）
  entities\A股2026下半年三类收益预测.md（无 inbound link）
  entities\byd.md（无 inbound link）
  entities\liuli-health.md（无 inbound link）
  entities\ning-de-shi-dai.md（无 inbound link）
  entities\obsidian-cli.md（无 inbound link）
  entities\stock-portfolio.md（无 inbound link）
  entities\vibe-trading-screening-20260606.md（无 inbound link）
  entities\vibe-trading-screening-report.md（无 inbound link）
  entities\vibe-trading-全球股市筛选报告-20260606.md（无 inbound link）
  entities\xuxiong-health.md（无 inbound link）
  entities\zhao-shang-bank.md（无 inbound link）
  entities\zhong-an-peace.md（无 inbound link）
  entities\zhong-ji-xu-chuang.md（无 inbound link）
  entities\克劳系统配置.md（无 inbound link）
  queries\investment-overview.md（无 inbound link）
  queries\mind-network.md（无 inbound link）

### 缺少 frontmatter ⚠️
  log.md（无 frontmatter）
  OBSIDIAN-GUIDE.md（无 frontmatter）
  concepts\global-stock-screening-2026-06-08-v2.md（无 frontmatter）
  concepts\global-stock-screening-2026-06-08.md（无 frontmatter）
  concepts\policy-radar-2026-06-09.md（无 frontmatter）
  concepts\portfolio-seven-star-report-2026-06-08.md（无 frontmatter）
  concepts\克劳三轨迭代选股方法论.md（无 frontmatter）
  diagnostics\system-audit-2026-06-09.md（无 frontmatter）
  diagnostics\usage-stats-2026-06-09.md（无 frontmatter）
  entities\A股2026下半年三类收益预测.md（无 frontmatter）
  entities\vibe-trading-screening-20260606.md（无 frontmatter）
  entities\vibe-trading-screening-report.md（无 frontmatter）
  entities\vibe-trading-全球股市筛选报告-20260606.md（无 frontmatter）
  entities\克劳系统配置.md（无 frontmatter）
  raw\2026四档股票筛选与K线回测.md（无 frontmatter）
  raw\2026年美股港股A股筛选与K线回测.md（无 frontmatter）

⚠️ 发现 **98 个待处理问题**。

## [2026-06-09 20:02] lint | 每周 Wiki 健康检查

### 断链 ⚠️
  index.md → [[concepts/munger-mind]]
  log.md → [[七星评价系统·中国版]]
  log.md → [[七星评价系统·国际版]]
  log.md → [[concepts/seven-star-evaluation-system]]
  log.md → [[concepts/seven-star-evaluation-system]]
  log.md → [[concepts/seven-star-evaluation-system]]
  log.md → [[wikilinks]]
  log.md → [[concepts/munger-mind]]
  log.md → [[wikilink]]
  log.md → [[wikilink]]
  log.md → [[wikilink]]
  log.md → [[xxx]]
  log.md → [[七星评价系统·中国版]]
  log.md → [[七星评价系统·国际版]]
  log.md → [[concepts/seven-star-evaluation-system]]
  log.md → [[concepts/seven-star-evaluation-system]]
  log.md → [[concepts/seven-star-evaluation-system]]
  log.md → [[concepts/seven-star-evaluation-system]]
  log.md → [[wikilinks]]
  log.md → [[reply_to_current]]
  log.md → [[reply_to_current]]
  log.md → [[reply_to_current]]
  log.md → [[reply_to_current]]
  log.md → [[reply_to_current]]
  log.md → [[reply_to_current]]
  log.md → [[wikilink]]
  log.md → [[karpathy-llm-wiki方法论]]
  log.md → [[RAG对比]]
  log.md → [[Farzapedia案例]]
  log.md → [[相关概念1]]
  log.md → [[相关概念2]]
  log.md → [[相关概念1]]
  log.md → [[相关概念2]]
  OBSIDIAN-GUIDE.md → [[wikilink]]
  OBSIDIAN-GUIDE.md → [[wikilink]]
  SCHEMA.md → [[wikilink]]
  SCHEMA.md → [[xxx]]
  concepts\karpathy-llm-wiki.md → [[wikilinks]]
  raw\articles\daily_summary-2026-04-23.md → [[reply_to_current]]
  raw\articles\daily_summary-2026-04-23.md → [[reply_to_current]]
  raw\articles\daily_summary-2026-04-24.md → [[reply_to_current]]
  raw\articles\daily_summary-2026-04-24.md → [[reply_to_current]]
  raw\articles\daily_summary-2026-04-24.md → [[reply_to_current]]
  raw\articles\daily_summary-2026-04-24.md → [[reply_to_current]]
  raw\articles\SOUL_WIKI_SCHEMA.md → [[wikilink]]
  raw\articles\SOUL_WIKI_SCHEMA.md → [[karpathy-llm-wiki方法论]]
  raw\articles\SOUL_WIKI_SCHEMA.md → [[RAG对比]]
  raw\articles\SOUL_WIKI_SCHEMA.md → [[Farzapedia案例]]
  templates\concept-template.md → [[相关概念1]]
  templates\concept-template.md → [[相关概念2]]
  templates\entity-template.md → [[相关概念1]]
  templates\entity-template.md → [[相关概念2]]

### 过时页面 ✅
✅ 无过时页面

### 孤立页面 ⚠️
  index.md（无 inbound link）
  log.md（无 inbound link）
  OBSIDIAN-GUIDE.md（无 inbound link）
  SCHEMA.md（无 inbound link）
  知识进化看板.md（无 inbound link）
  comparisons\memory-tools.md（无 inbound link）
  concepts\abel-mind.md（无 inbound link）
  concepts\buffett-mind.md（无 inbound link）
  concepts\cron-system.md（无 inbound link）
  concepts\duan-yongping-mind.md（无 inbound link）
  concepts\five-dimension-committee.md（无 inbound link）
  concepts\five-dimension-scoring.md（无 inbound link）
  concepts\global-stock-screening-2026-06-08-v2.md（无 inbound link）
  concepts\global-stock-screening-2026-06-08.md（无 inbound link）
  concepts\health-tracking.md（无 inbound link）
  concepts\hefei-guozi-new-frontiers.md（无 inbound link）
  concepts\hermes-config.md（无 inbound link）
  concepts\investment-decision.md（无 inbound link）
  concepts\investment-framework.md（无 inbound link）
  concepts\karpathy-llm-wiki.md（无 inbound link）
  concepts\lin-yuan-mind.md（无 inbound link）
  concepts\memory-system.md（无 inbound link）
  concepts\mind-orchestrator.md（无 inbound link）
  concepts\obsidian-cli.md（无 inbound link）
  concepts\policy-radar-2026-06-09.md（无 inbound link）
  concepts\policy-system.md（无 inbound link）
  concepts\portfolio-seven-star-report-2026-06-07.md（无 inbound link）
  concepts\portfolio-seven-star-report-2026-06-08.md（无 inbound link）
  concepts\seven-star-china.md（无 inbound link）
  concepts\seven-star-global.md（无 inbound link）
  concepts\skill-management.md（无 inbound link）
  concepts\wiki-overview.md（无 inbound link）
  concepts\克劳三轨迭代选股方法论.md（无 inbound link）
  entities\603589-口子窖.md（无 inbound link）
  entities\688017-绿的谐波.md（无 inbound link）
  entities\A股2026下半年三类收益预测.md（无 inbound link）
  entities\byd.md（无 inbound link）
  entities\liuli-health.md（无 inbound link）
  entities\ning-de-shi-dai.md（无 inbound link）
  entities\obsidian-cli.md（无 inbound link）
  entities\stock-portfolio.md（无 inbound link）
  entities\vibe-trading-screening-20260606.md（无 inbound link）
  entities\vibe-trading-screening-report.md（无 inbound link）
  entities\vibe-trading-全球股市筛选报告-20260606.md（无 inbound link）
  entities\xuxiong-health.md（无 inbound link）
  entities\zhao-shang-bank.md（无 inbound link）
  entities\zhong-an-peace.md（无 inbound link）
  entities\zhong-ji-xu-chuang.md（无 inbound link）
  entities\克劳系统配置.md（无 inbound link）
  queries\investment-overview.md（无 inbound link）
  queries\mind-network.md（无 inbound link）

### 缺少 frontmatter ⚠️
  log.md（无 frontmatter）
  OBSIDIAN-GUIDE.md（无 frontmatter）
  concepts\global-stock-screening-2026-06-08-v2.md（无 frontmatter）
  concepts\global-stock-screening-2026-06-08.md（无 frontmatter）
  concepts\policy-radar-2026-06-09.md（无 frontmatter）
  concepts\portfolio-seven-star-report-2026-06-08.md（无 frontmatter）
  concepts\克劳三轨迭代选股方法论.md（无 frontmatter）
  diagnostics\system-audit-2026-06-09.md（无 frontmatter）
  diagnostics\usage-stats-2026-06-09.md（无 frontmatter）
  entities\A股2026下半年三类收益预测.md（无 frontmatter）
  entities\vibe-trading-screening-20260606.md（无 frontmatter）
  entities\vibe-trading-screening-report.md（无 frontmatter）
  entities\vibe-trading-全球股市筛选报告-20260606.md（无 frontmatter）
  entities\克劳系统配置.md（无 frontmatter）
  raw\2026四档股票筛选与K线回测.md（无 frontmatter）
  raw\2026年美股港股A股筛选与K线回测.md（无 frontmatter）

⚠️ 发现 **116 个待处理问题**。

## [2026-06-09 20:04] lint | 每周 Wiki 健康检查

### 断链 ⚠️
  index.md → [[concepts/munger-mind]]
  concepts\karpathy-llm-wiki.md → [[wikilinks]]

### 过时页面 ✅
✅ 无过时页面

### 孤立页面 ⚠️
  comparisons\memory-tools.md（无 inbound link）
  concepts\abel-mind.md（无 inbound link）
  concepts\buffett-mind.md（无 inbound link）
  concepts\cron-system.md（无 inbound link）
  concepts\duan-yongping-mind.md（无 inbound link）
  concepts\five-dimension-committee.md（无 inbound link）
  concepts\five-dimension-scoring.md（无 inbound link）
  concepts\global-stock-screening-2026-06-08-v2.md（无 inbound link）
  concepts\global-stock-screening-2026-06-08.md（无 inbound link）
  concepts\health-tracking.md（无 inbound link）
  concepts\hefei-guozi-new-frontiers.md（无 inbound link）
  concepts\hermes-config.md（无 inbound link）
  concepts\investment-decision.md（无 inbound link）
  concepts\investment-framework.md（无 inbound link）
  concepts\karpathy-llm-wiki.md（无 inbound link）
  concepts\lin-yuan-mind.md（无 inbound link）
  concepts\memory-system.md（无 inbound link）
  concepts\mind-orchestrator.md（无 inbound link）
  concepts\obsidian-cli.md（无 inbound link）
  concepts\policy-radar-2026-06-09.md（无 inbound link）
  concepts\policy-system.md（无 inbound link）
  concepts\portfolio-seven-star-report-2026-06-07.md（无 inbound link）
  concepts\portfolio-seven-star-report-2026-06-08.md（无 inbound link）
  concepts\seven-star-china.md（无 inbound link）
  concepts\seven-star-global.md（无 inbound link）
  concepts\skill-management.md（无 inbound link）
  concepts\wiki-overview.md（无 inbound link）
  concepts\克劳三轨迭代选股方法论.md（无 inbound link）
  entities\603589-口子窖.md（无 inbound link）
  entities\688017-绿的谐波.md（无 inbound link）
  entities\A股2026下半年三类收益预测.md（无 inbound link）
  entities\byd.md（无 inbound link）
  entities\liuli-health.md（无 inbound link）
  entities\ning-de-shi-dai.md（无 inbound link）
  entities\obsidian-cli.md（无 inbound link）
  entities\stock-portfolio.md（无 inbound link）
  entities\vibe-trading-screening-20260606.md（无 inbound link）
  entities\vibe-trading-screening-report.md（无 inbound link）
  entities\vibe-trading-全球股市筛选报告-20260606.md（无 inbound link）
  entities\xuxiong-health.md（无 inbound link）
  entities\zhao-shang-bank.md（无 inbound link）
  entities\zhong-an-peace.md（无 inbound link）
  entities\zhong-ji-xu-chuang.md（无 inbound link）
  entities\克劳系统配置.md（无 inbound link）
  queries\investment-overview.md（无 inbound link）
  queries\mind-network.md（无 inbound link）

### 缺少 frontmatter ⚠️
  log.md（无 frontmatter）
  OBSIDIAN-GUIDE.md（无 frontmatter）
  concepts\global-stock-screening-2026-06-08-v2.md（无 frontmatter）
  concepts\global-stock-screening-2026-06-08.md（无 frontmatter）
  concepts\policy-radar-2026-06-09.md（无 frontmatter）
  concepts\portfolio-seven-star-report-2026-06-08.md（无 frontmatter）
  concepts\克劳三轨迭代选股方法论.md（无 frontmatter）
  diagnostics\system-audit-2026-06-09.md（无 frontmatter）
  diagnostics\usage-stats-2026-06-09.md（无 frontmatter）
  entities\A股2026下半年三类收益预测.md（无 frontmatter）
  entities\vibe-trading-screening-20260606.md（无 frontmatter）
  entities\vibe-trading-screening-report.md（无 frontmatter）
  entities\vibe-trading-全球股市筛选报告-20260606.md（无 frontmatter）
  entities\克劳系统配置.md（无 frontmatter）
  raw\2026四档股票筛选与K线回测.md（无 frontmatter）
  raw\2026年美股港股A股筛选与K线回测.md（无 frontmatter）

⚠️ 发现 **61 个待处理问题**。

## [2026-06-09 20:14] lint | 每周 Wiki 健康检查

### 断链 ⚠️
  index.md → [[entities/stock-portfolio]]
  index.md → [[concepts/seven-star-china]]
  index.md → [[concepts/seven-star-global]]
  index.md → [[concepts/investment-framework]]
  index.md → [[concepts/investment-decision]]
  index.md → [[entities/liuli-health]]
  index.md → [[entities/zhao-shang-bank]]
  index.md → [[entities/byd]]
  index.md → [[entities/ning-de-shi-dai]]
  index.md → [[entities/603589-口子窖]]
  index.md → [[entities/688017-绿的谐波]]
  index.md → [[entities/zhong-an-peace]]
  index.md → [[entities/zhong-ji-xu-chuang]]
  index.md → [[concepts/duan-yongping-mind]]
  index.md → [[concepts/buffett-mind]]
  index.md → [[concepts/lin-yuan-mind]]
  index.md → [[concepts/abel-mind]]
  index.md → [[concepts/policy-system]]
  index.md → [[entities/603589-口子窖]]
  index.md → [[entities/liuli-health]]
  index.md → [[entities/xuxiong-health]]
  index.md → [[concepts/health-tracking]]
  index.md → [[concepts/cron-system]]
  index.md → [[concepts/hermes-config]]
  index.md → [[concepts/skill-management]]
  index.md → [[entities/obsidian-cli]]
  index.md → [[concepts/obsidian-cli]]
  index.md → [[concepts/memory-system]]
  index.md → [[concepts/karpathy-llm-wiki]]
  index.md → [[concepts/seven-star-china]]
  index.md → [[concepts/seven-star-global]]
  index.md → [[concepts/investment-framework]]
  index.md → [[concepts/karpathy-llm-wiki]]
  index.md → [[concepts/duan-yongping-mind]]
  index.md → [[concepts/buffett-mind]]
  index.md → [[concepts/lin-yuan-mind]]
  index.md → [[concepts/abel-mind]]
  index.md → [[concepts/cron-system]]
  index.md → [[concepts/hermes-config]]
  index.md → [[concepts/skill-management]]
  index.md → [[concepts/memory-system]]
  index.md → [[concepts/health-tracking]]
  index.md → [[concepts/policy-system]]
  index.md → [[entities/stock-portfolio]]
  index.md → [[entities/zhao-shang-bank]]
  index.md → [[entities/byd]]
  index.md → [[entities/ning-de-shi-dai]]
  index.md → [[entities/603589-口子窖]]
  index.md → [[entities/688017-绿的谐波]]
  index.md → [[entities/zhong-an-peace]]
  index.md → [[entities/zhong-ji-xu-chuang]]
  index.md → [[entities/liuli-health]]
  index.md → [[entities/xuxiong-health]]
  index.md → [[entities/obsidian-cli]]
  index.md → [[comparisons/memory-tools]]
  index.md → [[queries/investment-overview]]
  index.md → [[queries/mind-network]]
  index.md → [[templates/entity-template]]
  index.md → [[templates/concept-template]]
  知识进化看板.md → [[concepts/wiki-overview]]
  知识进化看板.md → [[concepts/karpathy-llm-wiki]]
  知识进化看板.md → [[concepts/memory-system]]
  comparisons\memory-tools.md → [[concepts/wiki-overview]]
  comparisons\memory-tools.md → [[concepts/hermes-config]]
  concepts\abel-mind.md → [[concepts/five-dimension-committee]]
  concepts\abel-mind.md → [[concepts/five-dimension-scoring]]
  concepts\abel-mind.md → [[concepts/buffett-mind]]
  concepts\abel-mind.md → [[concepts/lin-yuan-mind]]
  concepts\buffett-mind.md → [[concepts/five-dimension-committee]]
  concepts\buffett-mind.md → [[concepts/five-dimension-scoring]]
  concepts\buffett-mind.md → [[concepts/investment-framework]]
  concepts\buffett-mind.md → [[concepts/duan-yongping-mind]]
  concepts\cron-system.md → [[concepts/wiki-overview]]
  concepts\duan-yongping-mind.md → [[concepts/five-dimension-committee]]
  concepts\duan-yongping-mind.md → [[concepts/five-dimension-scoring]]
  concepts\duan-yongping-mind.md → [[concepts/investment-framework]]
  concepts\five-dimension-committee.md → [[concepts/seven-star-china]]
  concepts\five-dimension-committee.md → [[concepts/seven-star-global]]
  concepts\five-dimension-committee.md → [[concepts/seven-star-china]]
  concepts\five-dimension-committee.md → [[concepts/seven-star-global]]
  concepts\five-dimension-committee.md → [[concepts/five-dimension-scoring]]
  concepts\five-dimension-committee.md → [[concepts/investment-decision]]
  concepts\five-dimension-committee.md → [[concepts/investment-framework]]
  concepts\five-dimension-committee.md → [[concepts/hefei-guozi-new-frontiers]]
  concepts\five-dimension-committee.md → [[entities/zhao-shang-bank]]
  concepts\five-dimension-committee.md → [[entities/ning-de-shi-dai]]
  concepts\five-dimension-committee.md → [[entities/byd]]
  concepts\five-dimension-scoring.md → [[entities/stock-portfolio]]
  concepts\five-dimension-scoring.md → [[concepts/investment-decision]]
  concepts\health-tracking.md → [[entities/liuli-health]]
  concepts\health-tracking.md → [[concepts/wiki-overview]]
  concepts\hefei-guozi-new-frontiers.md → [[concepts/seven-star-china]]
  concepts\hefei-guozi-new-frontiers.md → [[concepts/investment-framework]]
  concepts\hefei-guozi-new-frontiers.md → [[entities/byd]]
  concepts\hermes-config.md → [[concepts/cron-system]]
  concepts\hermes-config.md → [[concepts/cron-system]]
  concepts\hermes-config.md → [[concepts/wiki-overview]]
  concepts\investment-decision.md → [[concepts/seven-star-china]]
  concepts\investment-decision.md → [[entities/stock-portfolio]]
  concepts\investment-framework.md → [[concepts/seven-star-china]]
  concepts\investment-framework.md → [[concepts/five-dimension-committee]]
  concepts\investment-framework.md → [[concepts/seven-star-china]]
  concepts\investment-framework.md → [[concepts/investment-decision]]
  concepts\investment-framework.md → [[concepts/five-dimension-committee]]
  concepts\investment-framework.md → [[entities/stock-portfolio]]
  concepts\karpathy-llm-wiki.md → [[wikilinks]]
  concepts\karpathy-llm-wiki.md → [[concepts/wiki-overview]]
  concepts\karpathy-llm-wiki.md → [[concepts/hermes-config]]
  concepts\karpathy-llm-wiki.md → [[concepts/memory-system]]
  concepts\lin-yuan-mind.md → [[concepts/five-dimension-committee]]
  concepts\lin-yuan-mind.md → [[concepts/five-dimension-scoring]]
  concepts\lin-yuan-mind.md → [[concepts/buffett-mind]]
  concepts\lin-yuan-mind.md → [[concepts/duan-yongping-mind]]
  concepts\memory-system.md → [[concepts/karpathy-llm-wiki]]
  concepts\memory-system.md → [[concepts/wiki-overview]]
  concepts\memory-system.md → [[concepts/hermes-config]]
  concepts\memory-system.md → [[comparisons/memory-tools]]
  concepts\mind-orchestrator.md → [[concepts/five-dimension-committee]]
  concepts\mind-orchestrator.md → [[concepts/investment-framework]]
  concepts\mind-orchestrator.md → [[concepts/wiki-overview]]
  concepts\policy-system.md → [[concepts/wiki-overview]]
  concepts\policy-system.md → [[entities/stock-portfolio]]
  concepts\portfolio-seven-star-report-2026-06-07.md → [[concepts/seven-star-china]]
  concepts\portfolio-seven-star-report-2026-06-07.md → [[concepts/seven-star-global]]
  concepts\portfolio-seven-star-report-2026-06-07.md → [[entities/stock-portfolio]]
  concepts\portfolio-seven-star-report-2026-06-07.md → [[concepts/investment-decision]]
  concepts\seven-star-china.md → [[concepts/seven-star-global]]
  concepts\seven-star-china.md → [[concepts/investment-decision]]
  concepts\seven-star-china.md → [[concepts/investment-framework]]
  concepts\seven-star-china.md → [[concepts/hefei-guozi-new-frontiers]]
  concepts\seven-star-global.md → [[concepts/seven-star-china]]
  concepts\seven-star-global.md → [[concepts/investment-decision]]
  concepts\seven-star-global.md → [[concepts/investment-framework]]
  concepts\skill-management.md → [[concepts/hermes-config]]
  concepts\skill-management.md → [[concepts/wiki-overview]]
  entities\688017-绿的谐波.md → [[concepts/wiki-overview]]
  entities\byd.md → [[entities/ning-de-shi-dai]]
  entities\byd.md → [[concepts/investment-framework]]
  entities\byd.md → [[concepts/five-dimension-scoring]]
  entities\liuli-health.md → [[concepts/wiki-overview]]
  entities\ning-de-shi-dai.md → [[entities/byd]]
  entities\ning-de-shi-dai.md → [[concepts/investment-framework]]
  entities\ning-de-shi-dai.md → [[concepts/five-dimension-scoring]]
  entities\stock-portfolio.md → [[concepts/wiki-overview]]
  entities\xuxiong-health.md → [[entities/liuli-health]]
  entities\xuxiong-health.md → [[concepts/health-tracking]]
  entities\zhao-shang-bank.md → [[entities/stock-portfolio]]
  entities\zhao-shang-bank.md → [[concepts/investment-framework]]
  entities\zhong-an-peace.md → [[entities/stock-portfolio]]
  entities\zhong-an-peace.md → [[entities/zhao-shang-bank]]
  entities\zhong-ji-xu-chuang.md → [[entities/stock-portfolio]]

### 过时页面 ✅
✅ 无过时页面

### 缺少 frontmatter ⚠️
  concepts\global-stock-screening-2026-06-08-v2.md（无 frontmatter）
  concepts\global-stock-screening-2026-06-08.md（无 frontmatter）
  concepts\policy-radar-2026-06-09.md（无 frontmatter）
  concepts\portfolio-seven-star-report-2026-06-08.md（无 frontmatter）
  concepts\克劳三轨迭代选股方法论.md（无 frontmatter）
  entities\A股2026下半年三类收益预测.md（无 frontmatter）
  entities\vibe-trading-screening-20260606.md（无 frontmatter）
  entities\vibe-trading-screening-report.md（无 frontmatter）
  entities\vibe-trading-全球股市筛选报告-20260606.md（无 frontmatter）
  entities\克劳系统配置.md（无 frontmatter）

⚠️ 发现 **159 个待处理问题**。

## [2026-06-09 20:15] lint | 每周 Wiki 健康检查

### 断链 ⚠️
  concepts\karpathy-llm-wiki.md → [[wikilinks]]

### 过时页面 ✅
✅ 无过时页面

### 缺少 frontmatter ⚠️
  concepts\global-stock-screening-2026-06-08-v2.md（无 frontmatter）
  concepts\global-stock-screening-2026-06-08.md（无 frontmatter）
  concepts\policy-radar-2026-06-09.md（无 frontmatter）
  concepts\portfolio-seven-star-report-2026-06-08.md（无 frontmatter）
  concepts\克劳三轨迭代选股方法论.md（无 frontmatter）
  entities\A股2026下半年三类收益预测.md（无 frontmatter）
  entities\vibe-trading-screening-20260606.md（无 frontmatter）
  entities\vibe-trading-screening-report.md（无 frontmatter）
  entities\vibe-trading-全球股市筛选报告-20260606.md（无 frontmatter）
  entities\克劳系统配置.md（无 frontmatter）

⚠️ 发现 **9 个待处理问题**。

## [2026-06-09 20:19] lint | 每周 Wiki 健康检查

### 断链 ⚠️
  concepts\karpathy-llm-wiki.md → [[wikilinks]]

### 过时页面 ✅
✅ 无过时页面

### 缺少 frontmatter ⚠️
  concepts\global-stock-screening-2026-06-08-v2.md（无 frontmatter）
  concepts\global-stock-screening-2026-06-08.md（无 frontmatter）
  concepts\policy-radar-2026-06-09.md（无 frontmatter）
  concepts\portfolio-seven-star-report-2026-06-08.md（无 frontmatter）
  concepts\克劳三轨迭代选股方法论.md（无 frontmatter）
  entities\A股2026下半年三类收益预测.md（无 frontmatter）
  entities\vibe-trading-screening-20260606.md（无 frontmatter）
  entities\vibe-trading-screening-report.md（无 frontmatter）
  entities\vibe-trading-全球股市筛选报告-20260606.md（无 frontmatter）
  entities\克劳系统配置.md（无 frontmatter）

⚠️ 发现 **9 个待处理问题**。

## [2026-06-09 20:51] ingest | 会话纪要 2026 06 09 wiki改造
- 新建concept页 → concepts/会话纪要_2026-06-09-wiki改造.md（investment）

## [2026-06-09 20:51] system | 自动 ingester
- 新建 0 页，更新 1 页，跳过 0 个文件

## [2026-06-09 20:58] ingest | 会话纪要 2026 06 09 wiki全自动改造
- 新建entity页 → entities/会话纪要_2026-06-09-wiki全自动改造.md（investment）

## [2026-06-09 20:58] system | 自动 ingester
- 新建 1 页，更新 0 页，跳过 0 个文件

## [2026-06-09 21:06] ingest | 会话纪要 2026 06 09 MemoryCachingRNN论文
- 新建comparison页 → comparisons/会话纪要_2026-06-09-MemoryCachingRNN论文.md（research）

## [2026-06-09 21:06] system | 自动 ingester
- 新建 1 页，更新 0 页，跳过 0 个文件

## [2026-06-09 21:37] ingest | 会话纪要 2026 06 09 Karpathyautoresearch
- 新建concept页 → concepts/会话纪要_2026-06-09-Karpathyautoresearch.md（research）

## [2026-06-09 21:37] system | 自动 ingester
- 新建 1 页，更新 0 页，跳过 0 个文件

## [2026-06-09 21:43] ingest | 会话纪要 2026 06 09 Karpathy项目全景
- 新建entity页 → entities/会话纪要_2026-06-09-Karpathy项目全景.md（research）

## [2026-06-09 21:43] system | 自动 ingester
- 新建 1 页，更新 0 页，跳过 0 个文件

## [2026-06-09 22:53] ingest | 会话纪要 2026 06 09 VisionBananaVsVJEPAXxx
- 新建concept页 → concepts/会话纪要_2026-06-09-VisionBananaVsVJEPAXxx.md（research）

## [2026-06-09 22:53] ingest | 会话纪要 2026 06 09 量化周度复盘Markdown排版
- 新建entity页 → entities/会话纪要_2026-06-09-量化周度复盘Markdown排版.md（investment）

## [2026-06-09 22:53] system | 自动 ingester
- 新建 2 页，更新 0 页，跳过 0 个文件

## [2026-06-09 23:45] ingest | 会话纪要 2026 06 09 投资委员会成员持仓追踪
- 新建entity页 → entities/会话纪要_2026-06-09-投资委员会成员持仓追踪.md（investment）

## [2026-06-09 23:45] ingest | 量化报告排版格式规范
- 新建entity页 → entities/量化报告排版格式规范.md（investment）

## [2026-06-09 23:45] system | 自动 ingester
- 新建 2 页，更新 0 页，跳过 0 个文件
