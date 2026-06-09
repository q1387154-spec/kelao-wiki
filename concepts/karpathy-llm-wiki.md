---
title: Karpathy LLM Wiki 方法论
created: 2026-06-05
updated: 2026-06-05
type: concept
tags: [llm, wiki, knowledge-management, methodology]
sources: [openclaw-imports/llm-wiki/SKILL.md, research/llm-wiki/SKILL.md]
---

# Karpathy LLM Wiki 方法论

> Andrej Karpathy 提出的"用 LLM 维护个人知识库"方法论。
> 让 AI 持续构建和检索你的个人知识库，而不是每次从原始材料重新推导。

## 核心理念

### 三个原则

1. **知识编译一次，持续维护**
   - 传统 RAG/聊天记录：每次问问题都从头阅读原始文件
   - Wiki 模式：知识被"编译"成结构化页面，LLM 维护更新
   - **价值** = 知识被组织的密度 × 检索效率

2. **结构化 + 双向链接**
   - markdown 文件 + YAML frontmatter
   - `[[wikilinks]]` 在页面间建立双向引用
   - 形成知识图谱，而非孤立文档

3. **可执行（Executable）**
   - 每个 Skill 都对应可执行流程
   - 不只是文档，而是"如何做某事"的脚本化知识

## 三层架构

```
┌─────────────────────────────────────┐
│  Layer 3: 知识层 (Wiki)            │  ← 结构化页面，双向链接
├─────────────────────────────────────┤
│  Layer 2: 规则层 (Skill)           │  ← 何时用、如何用知识
├─────────────────────────────────────┤
│  Layer 1: 素材层 (Raw)             │  ← 原始素材：链接、文件、笔记
└─────────────────────────────────────┘
```

### Layer 1: 素材层
- 存放原始素材：URL、PDF、推特、博客、PDF
- **不整理、不摘要** —— 保持原始性
- 例子：`~/wiki/raw/articles/`、`~/wiki/raw/transcripts/`

### Layer 2: 规则层
- 决定**何时**把素材提升到知识层
- SKILL.md 形式的 skill 描述
- 例子：每隔 1 周消化一次 daily summary

### Layer 3: 知识层
- 实体（entity）：具体的人、公司、概念
- 概念（concept）：抽象的方法论、框架
- 比较（comparison）：A vs B 的多维对比
- 例子：`~/wiki/entities/`、`~/wiki/concepts/`

## 工作流

### 消化素材 → 知识

```
1. 用户提供素材（URL/文件/文本）
   ↓
2. Skill 触发（hermes-wiki / llm-wiki）
   ↓
3. 提取核心信息 → 写入 raw/
   ↓
4. 判断是否需要结构化：
   - 是 → 创建 entity/concept/comparison 页
   - 否 → 留在 raw 作为参考
   ↓
5. 更新 index.md（目录）
   ↓
6. 更新 log.md（操作记录）
```

### 查询知识

```
1. 用户问问题
   ↓
2. 在 wiki/ 下搜索相关页面（FTS5/grep）
   ↓
3. 加载相关页面到上下文
   ↓
4. 综合回答
   ↓
5. 如有缺口 → 反向补全到 wiki
```

## 关键决策点

### 何时创建新页面

- ✅ 出现**多次引用**的概念 → 创建 concept 页
- ✅ 重要的具体对象（公司/产品/人）→ 创建 entity 页
- ✅ 两个对象需要对比 → 创建 comparison 页
- ❌ 一次性信息 → 留在 raw/

### 何时合并/删除

- 1 年内未引用的页面 → 标记为"低频"
- 重复的页面 → 合并保留更全面的
- 错误的页面 → 直接删除（不归档）

## 与传统笔记的区别

| 维度 | 传统笔记 | LLM Wiki |
|------|----------|----------|
| 整理 | 人工 | AI 辅助 |
| 链接 | 手动 | AI 推荐 |
| 检索 | 关键词 | 语义+链接 |
| 维护 | 写完不动 | 持续迭代 |
| 知识密度 | 碎片化 | 高度结构化 |

## 在 Hermes 中的实现

- **路径**：`~/wiki/` （独立于 Hermes 安装目录）
- **配置**：`config.yaml` 中 `skills.external_dirs`
- **工具**：research/llm-wiki + openclaw-imports/llm-wiki
- **数据源**：6 篇 daily_summary + 1 份 schema

## Related
- [[concepts/wiki-overview]]
- [[concepts/hermes-config]]
- [[concepts/memory-system]]
- [[index]]
