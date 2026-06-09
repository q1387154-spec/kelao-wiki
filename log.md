# Wiki Log

> 操作日志。每次重要 wiki 操作追加一行。
> 查询：`grep "^## \[" log.md | tail -10`

---

## [2026-06-09] lint | 发现 2 个断链（七星级页面）
- 发现：`concepts/five-dimension-committee.md` 引用了不存在的 `../seven-star-evaluation-system`
- 已修复：删除断链引用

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
