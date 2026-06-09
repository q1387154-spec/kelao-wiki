---
title: 会话纪要 2026 06 09 Karpathyautoresearch
created: 2026-06-09
updated: 2026-06-09
type: concept
tags: [research]
sources: [会话纪要_2026-06-09-Karpathyautoresearch.md]
---
## 来源
- 会话纪要_2026-06-09-Karpathyautoresearch.md

## 摘要
Andrej Karpathy 在 GitHub 开源了 autoresearch 项目，5天获2.5万star。核心是让 AI 自主完成"想法→改代码→跑实验→分析结果"的科研循环。三文件架构极其极简：train.py（改）、prepare.py（只读）、program.md（指令）。每次实验限5

## 原始内容

# 会话纪要：Karpathy autoresearch 项目深度分析（2026-06-09）

## 摘要
Andrej Karpathy 在 GitHub 开源了 autoresearch 项目，5天获2.5万star。核心是让 AI 自主完成"想法→改代码→跑实验→分析结果"的科研循环。三文件架构极其极简：train.py（改）、prepare.py（只读）、program.md（指令）。每次实验限5分钟，通过 val_bpb 指标评估，优于当前则保留（git commit），差则回滚（git reset）。这是从"human in the loop"到"human owner loop"的范式转变。

## 项目信息
- **仓库**：https://github.com/karpathy/autoresearch
- **Star**：5天内 25,000+ stars
- **框架**：简化版 nanochat（单 GPU 训练）
- **指标**：val_bpb（验证 bits per byte，越低越好）
- **时间预算**：5 分钟/实验（wall clock，固定）

## 三文件架构

### 1. prepare.py（只读）
- 数据预处理、tokenizer、dataloader
- 固定常量：时间预算、序列长度等
- **AI 不允许修改**

### 2. train.py（唯一可修改文件）
- 模型架构、optimizer、训练循环
- 包括：注意力机制、MLP、残差连接、Value Embedding、RoPE 等
- AI 可以改任何参数/结构/优化器

### 3. program.md（AI 操作手册）
- 给 AI agent 的指令文件
- 定义：改什么文件、优化什么指标、实验预算、保留规则
- Karpathy 称之为"super lightweight skill"

## 实验循环（Ratchet Loop）

```
LOOP FOREVER:
1. 看 git 状态（当前分支/commit）
2. 修改 train.py（一个实验想法）
3. git commit
4. 跑实验：uv run train.py > run.log 2>&1
5. 读取结果：grep val_bpb run.log
6. 如果改进 → keep commit，分支前进
7. 如果变差 → git reset，分支回到上一步
8. 崩溃 → 读 stack trace，尝试修复
```

## 关键设计原则

1. **一个可修改文件** — 范围可控，diff 可审查
2. **固定时间预算** — 每次实验5分钟，结果可比较
3. **单一指标** — val_bpb，没有歧义
4. **保留或丢弃** — 二元决策，没有"也许以后用"
5. **循环无限** — AI 不停尝试，24 小时运行
6. **简单性标准** — 同等改进下，更简单的代码优先
7. **VRAM 软约束** — 可接受少量增加换取 val_bpb 提升

## 与传统方法对比

| 维度 | 传统研究 | Human in the loop | Human Owner Loop (autoresearch) |
|------|---------|-------------------|-------------------------------|
| 实验者 | 人类 | AI + 人类审批 | AI 自主 |
| 时间 | 天/周 | 小时 | 分钟（每次实验） |
| 迭代次数 | 每天几次 | 每天几十个 | 每天几百个 |
| 人类角色 | 全部操作 | 审批/指导 | 设定边界 |
| Git 版本控制 | 可选 | 可选 | 必需（每次 commit 可回滚） |

## 可扩展方向

1. **多 Agent 并行** — 多个 agent 同时改不同部分，竞争迭代
2. **跨文件修改** — 不只改 train.py，可改 prepare.py、添加新文件
3. **多指标** — val_bpb 只是开始，可以加推理速度、内存等
4. **更大模型** — 从 nanochat 扩展到更大模型
5. **领域泛化** — 不只做 LLM 训练，可应用到任何可测量的优化问题

## 与本研究的关系

- 我们的研究者循环（Researcher Loop）是 autoresearch 的**高版本**：我们做"研究→写分析→存 Wiki"，不做"改代码→跑实验→测指标"
- autoresearch 可以做我们的**实验引擎**：比如我们提出一个假设，用 autoresearch 跑实验验证
- 我们的 Wiki ingest 系统可以记录 autoresearch 的所有实验日志

## 置信度
高
