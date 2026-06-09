---
title: Skill 库管理
created: 2026-06-04
updated: 2026-06-04
type: concept
tags: [tech, skill, hermes, automation]
sources: [raw/articles/daily_summary-2026-04-24.md]
---

# Skill 库管理

## 当前状态
- 总数：~159 个（从 176 清理到 159，删除 17 个重复）
- 待清理：~120 个不相关 skill（openclaw-imports 导入的）
- 核心 Skill：约 15-20 个高频使用

## Skill 分类

### 核心业务（必留）
| Skill | 用途 |
|-------|------|
| policy-tracker | 政策申报智能助手 |
| stock-portfolio | 股票分析与持仓追踪 |
| health-tracker | 健康追踪 |
| plan | 计划模式 |
| subagent-driven-development | 子代理开发 |
| systematic-debugging | 系统化调试 |
| writing-plans | 实施计划编写 |
| hermes-preferences | 回复风格与设备偏好 |

### 研究工具
| Skill | 用途 |
|-------|------|
| arxiv | 论文搜索 |
| blogwatcher | RSS/Blog 监控 |
| llm-wiki | 知识库构建 |

### 中医（已安装）
| Skill | 用途 |
|-------|------|
| nihaixia-tcm | 倪海厦经方（3041 文件） |

### 待清理（openclaw-imports）
- 大量与刘理业务无关的 skill（金融/写作/设计/视频等）
- 建议：定期用 skill-library-management 审计，标记不相关的使用 `curator prune`

## Skill 管理命令
```bash
hermes skills list          # 查看所有 skill
hermes curator prune        # 清理不相关 skill
```

## Related
- [[concepts/hermes-config]]
- [[concepts/wiki-overview]]
- [[index]]
