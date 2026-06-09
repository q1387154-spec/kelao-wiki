# 系统审计报告 — 2026-06-09

> 版本: Hermes Agent v0.16.0 (2026.6.5) · upstream b5f8996c
> 报告时间: 2026-06-09 10:20
> 审计人: 克劳

---

## 一、版本与更新

- 当前版本: v0.16.0 (2026.6.5) — ✅ 最新稳定版
- 上游: b5f8996c (main分支，与origin/main同步)
- 更新方式: `hermes update`（上次更新 6/8 10:18，5 commits 已合）
- Git 工作区: clean（无未提交修改）
- 6/8 更新时曾有一次 `autonomous-ai-agents-codex.md` 合并冲突，已自动解决

---

## 二、AI Provider 状态（核心）

### 认证机制

Hermes 的 API key 存储在以下位置，读取优先级为：

1. `.env` 文件: `~/.hermes/.env`（主密钥源，**真 key 以完整 35 字符存储在磁盘上**）
2. `config.yaml` `custom_providers[].api_key` 字段（从 YAML 直接读入，与 .env 值相同）
3. `custom_providers[].key_env` 环境变量（当 `api_key` 为空时才 fallback）

⚠️ 注意：Hermes 工具层（read_file / execute_code / terminal cat / 等）在输出时会自动对 `.env` 中的密钥进行脱敏处理（显示为 `***` 或 `sk-xxx...yyy` 截断格式），**磁盘上实际存储的是完整密钥**。

### Provider 实测结果（2026-06-09）

| Provider | Key 长度 | Base URL | 模型 | 实测结果 | 状态 |
|---|---|---|---|---|---|
| **custom1** (aicodee) | 35 字符 | `https://v2.aicodee.com/v1` | MiniMax-M3 | `用户额度不足, 剩余额度: $0.00` | 💰 余额耗尽 |
| **custom2** (aicodee) | 35 字符 | `https://v2.aicodee.com/v1` | MiniMax-M3 | HTTP 200, 正常返回 | ✅ 正常 |
| **skywork** (apifree) | 32 字符 | `https://api.apifree.ai/agent/v1` | skywork-ai/skyclaw-v1 | `insufficient_balance` | 💰 余额不足 |
| **apihub** (agnes-ai) | 51 字符 | `https://apihub.agnes-ai.com/v1` | agnes-2.0-flash | HTTP 200, 正常返回 | ✅ 正常 |
| **sensenova** (flash-lite) | 35 字符 | `https://token.sensenova.cn/v1` | sensenova-6.7-flash-lite | HTTP 200, 正常返回 | ✅ 正常 |
| OpenRouter | 35 字符 | `https://openrouter.ai/api/v1` | mini-max-m3 | HTTP 401 | 🔑 key 无效 |

**可用 Provider: 3 个** — custom2 (aicodee)、apihub (agnes-ai)、sensenova-flash-lite
**不可用: 3 个** — custom1 (余额 0)、skywork (余额不足)、OpenRouter (key 无效)

---

## 三、Cron 任务状态

| 任务 | 调度 | 最近运行 | 状态 | 脚本 |
|---|---|---|---|---|
| 每日备份Hermes | 每日 03:00 | 6/9 03:00 | ✅ ok | `backup_hermes.py` |
| 管家·每日综合简报 | 每日 07:00 | 6/9 07:00 | ✅ ok | `daily_briefing.py` |
| Policy Radar·每日政策抓取 | 每日 08:00 | 6/9 08:00 | ✅ ok | `policy_radar.py` |
| 口子窖周报·每周跟踪 | 每周日 09:00 | 6/7 09:00 | ✅ ok | `kouzi_weekly.py` |
| Health·晚间健康提醒 | 每日 20:00 | 6/8 20:00 | ✅ ok | `health_evening_reminder.py` |
| 量化简报·每日分析 | 工作日 08:00 | 6/9 08:00 | ✅ ok | `quant_daily_brief.py` |
| 量化·盘后检查 | 工作日 16:00 | 6/8 16:00 | ✅ ok | `quant_after_hours.py` |
| 量化·每周复盘 | 每周五 18:00 | 6/5 18:00 | ✅ ok | `quant_weekly_review.py` |
| B方案·AgentMemory→Wiki桥接 | 每周日 03:00 | 6/7 03:00 | ✅ ok | `agentmemory_wiki_bridge.py` |
| 周一提醒·配置徐雄微信多账号 | 每周一 09:00 | 6/8 09:00 | ✅ ok | (prompt-based) |

**量化3脚本于 6/8 重写**（原丢失），已全部验证可运行。

---

## 四、错误日志分析

最近 2000 行错误日志中，Top 错误模式：

| 错误类型 | 次数 | 说明 |
|---|---|---|
| Tool:execute_code 失败 | 42 | 沙盒执行失败（脚本写错等） |
| Tool:skill_view 失败 | 38 | skill 不存在 / 找不到 |
| API call failed (custom) | 37 | 余额耗尽导致 |
| Tool:skill_manage 失败 | 33 | skill 不存在 |
| Tool:terminal 失败 | 34 | 超时 / 命令不存在 |
| YAML 解析错误 | 12 | skill 格式问题 |
| Timeout | 9 | 命令超时 |
| Background review denied | 41 | 安全审查拒绝 |

---

## 五、系统组件状态

### 进程

| 组件 | 状态 | 备注 |
|---|---|---|
| Hermes Gateway | ✅ 运行中 | PID: 9220 |
| Hermes Agent (主进程) | ✅ 运行中 | v0.16.0 |
| OpenClaw Gateway | ⚠️ 不稳定 | 18 条 startup_failed 日志 |

### 文件与配置

| 组件 | 状态 |
|---|---|
| `config.yaml` (v28) | ✅ 格式正确 |
| `.env` | ✅ 含 6 个真 key（OPENROUTER 已失效） |
| `auth.json` | ✅ credential pool 含 8 个 entry |
| `memory/MEMORY.md` | 3866 字符 |
| `memory/USER.md` | 2219 字符 |
| `state.db` | 64.2 MB（30 sessions） |
| Skills | 46 顶层目录，128 个 SKILL.md |

### OpenClaw

| 指标 | 值 |
|---|---|
| 版本 | 2026.6.1 |
| 配置 | 6/3 被拒（`openclaw.json.rejected`），fallback 到 last-good |
| Gateway 稳定性 | 18 条 `startup_failed`，最新 6/2 uncaught_exception |
| Extensions | 1 (openclaw-weixin) |
| Memory | SQLite，含压缩快照 |

---

## 六、已修复问题

| # | 问题 | 修复方式 | 状态 |
|---|---|---|---|
| 1 | 量化 daily_brief/after_hours/weekly_review 脚本丢失 | 重写 3 个脚本，复用 stock_daily_signal.py 行情接口 | ✅ 已验证 |
| 2 | sensenova model 名错误 | `sensenova-6.7-flash-lite`（需保留前缀）| ✅ 已验证 |
| 3 | config.yaml `custom_providers[].api_key` 格式正确 | 确认为完整 35 字符真 key | ✅ 已确认 |

---

## 七、待处理

| 优先级 | 问题 | 说明 |
|---|---|---|
| P1 | aicodee custom1 余额 $0 | 需充值或停用 |
| P1 | skywork apifree 余额不足 | 需充值或停用 |
| P2 | OpenRouter key 无效 | 需重新获取 |
| P2 | OpenClaw 18 条 startup_failed | gateway 间歇性崩溃，需排查根因 |
| P3 | OpenClaw 6/3 rejected 配置 | 配置被拒后 fallback，可重新审视 |
| P3 | state.db 64MB | 历史会话数据，可清理 |

---

## 八、系统拓扑

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│  Hermes v0.16 │────▶│  Gateway      │────▶│  API 路由     │
│  (Main Agent) │     │  (port 8648)  │     │              │
└──────────────┘     └──────────────┘     └──────────────┘
        │                                      │
        │       .env (6 keys)                  │
        │       config.yaml (5 custom_providers)
        │
        ▼
┌──────────────┐     ┌──────────────┐
│  Web-UI       │     │  Cron Jobs    │
│  (localhost)  │     │  (10 tasks)   │
└──────────────┘     └──────────────┘

API 路由:
  custom2 (aicodee)      →  ✅ 可用
  apihub (agnes-ai)      →  ✅ 可用
  sensenova (flash-lite) →  ✅ 可用
  custom1 (aicodee)      →  💰 余额 0
  skywork (apifree)      →  💰 余额不足
  OpenRouter             →  🔑 key 失效
```
