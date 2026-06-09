---
title: Cron 任务体系
created: 2026-06-04
updated: 2026-06-04
type: concept
tags: [tech, cron, automation, workflow]
sources: [raw/articles/daily_summary-2026-04-24.md, raw/articles/daily_summary-2026-04-26.md]
---

# Cron 任务体系

> OpenClaw/Hermes 定时任务总览

## 当前活跃 Cron（7 个）

| 任务 | 调度 | 用途 |
|------|------|------|
| 每日备份 | 03:00 | 系统数据备份 |
| 每日简报 | 07:00 | 晨间信息汇总 |
| 政策雷达 | 08:00 | 上海/青浦政策搜索推送 |
| 口子窖周报 | 周一 09:00 | 投资周报 |
| 三轨猎手 | 周一 09:00 | 股票信号分析 |
| Health 刘理 | 20:00 | 健康日报 |
| 自选仓信号 | 工作日 09:00 | 股票持仓信号 |

## 历史 Cron（已清理/迁移）

根据 04-24 日志，曾管理 19 个 Cron 任务，包括：
- 徐雄的午餐/晚餐追踪（3 个）
- 徐雄的政策推送/岗位推送（2 个）
- 刘理的岗位推送（1 个）
- 每日会话沉淀 wiki（1 个，已停用，改用手动）

## 维护要点
- Cron 任务偶发 error 需手动触发恢复
- 会话沉淀 wiki 的 session_scanner.py 曾优化（限 10 文件+5000 行+120s 超时）
- 2026-04-24 编码故障后，部分 Cron 关联的 wiki 页面丢失

## Related
- [[concepts/wiki-overview]]
- [[index]]
