# 系统使用统计 — 2026-06-09

> 数据来源: `state.db` (30 sessions)

---

## 总览

| 指标 | 数值 |
|---|---|
| Sessions | 39 |
| 总消息数 | 3,917 |
| 总工具调用 | 1,688 |
| 总 API 调用 | 2,427 |
| 总输入 Token | 75,248,632 |
| 总输出 Token | 1,093,337 |
| Cache Read | 175,651,944 |
| 首 session | ~6/2 |
| 末 session | 6/9 |

---

## 按模型分布

| 模型 | Sessions | 输入Token | 输出Token | API调用 |
|---|---|---|---|---|
| agnes-2.0-flash | 7 | 38,294,591 | 80,715 | 307 |
| skywork-ai/skyclaw-v1 | 21 | 33,583,696 | 717,281 | 1,540 |
| MiniMax-M3 | 6 | 2,251,778 | 148,512 | 232 |
| custom:apihub | 2 | 975,511 | 145,240 | 347 |
| sensenova-6.7-flash-lite | 1 | 143,056 | 1,589 | 1 |

**skywork 是主力**（21 sessions，1540 API 调用，输出 717K tokens）
**agnes-2.0-flash 输入量最大**（38M tokens，可能因为长对话）

---

## 按来源分布

| 来源 | Sessions |
|---|---|
| weixin（微信） | 24 |
| cron（定时任务） | 8 |
| cli（命令行） | 5 |
| api_server | 1 |

---

## 工具调用 Top 10

| 工具 | 调用次数 |
|---|---|
| terminal | 683 |
| execute_code | 244 |
| web_search | 218 |
| read_file | 118 |
| patch | 106 |
| write_file | 94 |
| search_files | 46 |
| skill_view | 45 |
| process | 30 |
| memory | 24 |

**terminal + execute_code + web_search 占 67%**（开发/调试为主）

---

## 消息角色分布

| 角色 | 数量 |
|---|---|
| assistant | 1,756 |
| tool | 1,746 |
| user | 406 |
| session_meta | 9 |

**User:Assistant ≈ 1:4.3**（典型 agent 对话比例）

---

## 日活跃度

| 日期 | Sessions | 消息 | API |
|---|---|---|---|
| 6/9 | 3 | 63 | 22 |
| 6/8 | 12 | 1,295 | 754 |
| 6/7 | 2 | 146 | 59 |
| 6/6 | 5 | 757 | 456 |
| 6/5 | 5 | 531 | 341 |
| 6/4 | 5 | 535 | 269 |
| 6/3 | 7 | 590 | 522 |

**6/8 是峰值日**（12 sessions, 1295 消息）
