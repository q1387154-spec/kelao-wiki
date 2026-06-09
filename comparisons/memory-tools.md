---
title: Agent 记忆工具对比
created: 2026-06-04
updated: 2026-06-04
type: comparison
tags: [tech, comparison, memory, agent]
sources: []
---

# Agent 记忆工具对比

## 四大方案

| 维度 | Hermes 内置 memory | ~/wiki (llm-wiki) | AgentMemory | Supermemory |
|------|-------------------|-------------------|-------------|-------------|
| **性质** | 短期偏好存储 | 深度结构化知识 | 编程会话记忆 | 通用记忆+RAG |
| **存储** | 2 个 Markdown 文件 | Markdown 文件目录 | SQLite + 向量索引 | 云端/自托管 DB |
| **容量** | ~3575 字符 | 无限 | 无限 | 无限 |
| **更新方式** | 手动 memory 工具 | 手动 ingest | Hook 自动捕获 | 对话自动提取 |
| **检索** | 全量注入 | BM25 搜索 | BM25+Vector+Graph | RAG+记忆混合 |
| **部署** | 零配置 | 零配置 | 需 iii-engine | npm 或云服务 |
| **适合场景** | 用户偏好/环境事实 | 投资/政策/健康深度分析 | Claude Code 编程上下文 | 通用对话记忆 |

## 三层记忆架构（当前方案）

```
Layer 1: Hermes 内置 memory
  ├─ 用户偏好（手机端/中文/执行型回复）
  ├─ 环境事实（Windows/bash/config 限制）
  └─ 健康/投资关键数据

Layer 2: ~/wiki (llm-wiki)
  ├─ entities/（股票/健康/公司档案）
  ├─ concepts/（方法论/体系/模板）
  ├─ comparisons/（方案对比）
  └─ raw/articles/（原始素材）

Layer 3: AgentMemory（待激活）
  └─ 编程会话自动捕获（需 iii-engine）
```

## 结论
当前两层（memory + wiki）已覆盖 90% 场景。AgentMemory 等 Windows 支持完善后再接入。Supermemory 暂不需要（与 wiki 功能重叠）。

## Related
- [[concepts/wiki-overview]]
- [[concepts/hermes-config]]
- [[index]]
