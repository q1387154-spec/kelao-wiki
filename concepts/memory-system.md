---
title: 记忆系统现状与优化
created: 2026-06-05
updated: 2026-06-05
type: concept
tags: [memory, hermes, knowledge-management, optimization]
sources: [finance/stock-portfolio/SKILL.md, raw/articles/daily_summary-2026-04-26.md]
---

# Hermes 记忆系统现状与优化

> 克劳在 Hermes Agent 上的多层级记忆体系 —— 解决"AI 失忆"问题的工程实践。

## 记忆层级（4层架构）

```
┌──────────────────────────────────────┐
│  L1: 主记忆 (MEMORY.md)              │  ← 2000+ chars 容量
├──────────────────────────────────────┤
│  L2: 用户画像 (USER.md)              │  ← 用户偏好/身份
├──────────────────────────────────────┤
│  L3: 会话记忆 (state.db)            │  ← SQLite 存储所有对话
├──────────────────────────────────────┤
│  L4: 知识库 (~/wiki/)               │  ← 结构化双向链接
└──────────────────────────────────────┘
```

### L1: 主记忆（MEMORY.md）
- **位置**：`~/AppData/Local/hermes/memories/MEMORY.md`
- **容量**：~2200 chars
- **内容**：跨会话需要的事实、决策、经验
- **生命周期**：永久保留
- **管理**：手动精简（不能自动）

### L2: 用户画像（USER.md）
- **位置**：`~/AppData/Local/hermes/memories/USER.md`
- **容量**：~1375 chars
- **内容**：刘理/徐雄的身份、偏好、风格
- **生命周期**：永久保留
- **管理**：手动精简
- **风险**：曾冲到 99%，需定期清理

### L3: 会话记忆（state.db）
- **位置**：`~/AppData/Local/hermes/state.db`
- **容量**：SQLite（无限增长）
- **内容**：所有对话的消息、工具调用、压缩记录
- **当前**：17MB / 27 sessions / 700+ messages
- **风险**：⚠️ 无限增长，FTS 索引会变慢

### L4: 知识库（~/wiki/）
- **位置**：`~/wiki/` （独立目录）
- **容量**：~30+ 页面（重建后）
- **内容**：结构化知识（entity/concept/comparison）
- **生命周期**：持续维护
- **管理**：双向链接 + index.md

## 记忆工具对比

| 工具 | 位置 | 优势 | 劣势 |
|------|------|------|------|
| memory tool | Hermes内置 | 跨会话、轻量 | 容量有限 |
| session_search | Hermes内置 | 全文检索 | 只查历史会话 |
| llm-wiki (本地) | ~/wiki/ | 高度结构化 | 需手动维护 |
| AgentMemory | MCP server | 跨profile隔离 | 需 iii-engine |
| MEMORY.md | 文本文件 | 简单透明 | 难检索 |

## 优化方案

### 短期（已实施）
- ✅ L1/L2 容量监控 + 警告
- ✅ 删除 18 条冗余求职记录（99% → 19%）
- ✅ L4 重建丢失页面（30 → 复原本周）

### 中期（待实施）
- 🔄 state.db 定期 VACUUM（每月）
- 🔄 session_search FTS5 索引优化
- 🔄 Wiki 双向链接密度检查

### 长期（探索中）
- 🚀 AgentMemory 跨 profile 记忆
- 🚀 自动从会话中提炼 entity/concept
- 🚀 Wiki 与 memory tool 双向同步

## 容量管理规则

### MEMORY.md 维护原则
- 容量警戒线：80% (1760/2200)
- 超过警戒线 → 自动精简低频信息
- 保留：高频引用的事实、当前活跃的项目
- 删除：过期任务、已完成且无需回顾的内容

### USER.md 维护原则
- 容量警戒线：80% (1100/1375)
- 保留：身份、职业、偏好、健康基础数据
- 删除：临时性的具体任务记录

### state.db 维护原则
- 每月一次 VACUUM
- 每年一次历史会话归档（> 1 年的会话单独备份）
- 单次会话 > 1000 消息时强制压缩

### ~/wiki/ 维护原则
- 新建页面 → 必须加 index.md
- 重大更新 → 必须 bump updated 日期
- 每月检查 → 删除/合并 1 年未引用的页面

## 已修复的关键问题

1. **USER.md 99% 满**（2026-06-04）
   - 18 条冗余求职记录删除
   - 合并为 1 条紧凑格式
   - 容量降至 19%

2. **state.db 16.7MB**（2026-06-05）
   - 当前 27 会话/700 消息合理
   - 长期需 VACUUM 计划

3. **Wiki 30 页丢失**（2026-04-24 编码故障）
   - 已重建 7 页核心内容
   - 复原本周新增 7 页（宁德/比亚迪/五维委员/段/巴/林/阿/记忆系统）

## Related
- [[concepts/karpathy-llm-wiki]]
- [[concepts/wiki-overview]]
- [[concepts/hermes-config]]
- [[comparisons/memory-tools]]
- [[index]]
