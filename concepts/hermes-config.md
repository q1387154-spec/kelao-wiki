---
title: Hermes 技术配置
created: 2026-06-04
updated: 2026-06-04
type: concept
tags: [tech, hermes, configuration, tool]
sources: [raw/articles/daily_summary-2026-04-24.md]
---

# Hermes 技术配置

## 核心配置

| 项目 | 值 |
|------|-----|
| 主模型 | skywork-ai/skyclaw-v1（custom:skywork） |
| 辅助模型 | MiniMax-M3（compression/vision/web_extract） |
| 最大轮次 | 90 |
| 上下文压缩 | 启用，阈值 60%，目标保留 20% |
| 记忆字符限制 | memory 2200 / user 1375 |
| 语言 | 中文 |

## Skill 配置
- 外部目录：`~/wiki`（llm-wiki 操作）
- Skill 总数：~159（清理后）
- 核心 Skill：policy-tracker / stock-portfolio / health-tracker / plan / subagent-driven-development

## Cron 任务（7 个活跃）
详见 [[concepts/cron-system]]

## MCP 配置
- agentmemory：`npx @agentmemory/mcp`（需 iii-engine 完整运行）

## 消息平台
- 微信：已连接（o9cq801vkNPdOEg8UlkoZpB_pgiI@im.wechat）
- Telegram/Discord：未配置

## 子代理配置
- 模型：MiniMax-M3（custom:custom1）
- 最大并发：3
- 最大深度：1（禁止嵌套）
- 超时：600s

## 系统限制
- Windows bash：sed -i 失败
- config.yaml：受保护不可 patch
- gateway 内部禁止自重启
- 脚本 shebang：用 `#!/usr/bin/env python`

## Related
- [[concepts/cron-system]]
- [[concepts/wiki-overview]]
- [[index]]
