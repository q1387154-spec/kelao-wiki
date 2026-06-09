---
title: 16 思维调度中心
created: 2026-06-05
updated: 2026-06-05
type: concept
tags: [mind, orchestrator, thinking, decision-making]
sources: [skills/knowledge/mind-orchestrator/SKILL.md, skills/openclaw-imports/nuwa/SKILL.md]
---

# 🧠 16 思维调度中心

> 解决"克劳 16 个人物思维怎么用"问题——一个 skill + 一个脚本，自动按场景调度合适的思维。

## 为什么需要调度

- 16 个 nuwa/examples（12 原 + 4 新增）人物 skill
- 每次都要记"用哪个思维"
- nuwa 本身的 SKILL.md 是"如何造人"，不是"如何用这些人物"
- 缺一个"问题 → 思维组合"的入口

## 解决方案

### 1. Skill 调度器（`mind-orchestrator`）

**位置**：`~/AppData/Local/hermes/skills/knowledge/mind-orchestrator/`

**功能**：
- 关键词检测（"逆向"/"护城河"/"本分"/"矛盾"...）
- 场景分类（投资/创业/产品/职业/战略/营销/AI...）
- 自动推荐 1-3 个人物组合
- 必要时组合多个人物

**触发词**：
- "这件事怎么想"
- "谁怎么看"
- "分析下这个决定"
- "用 X 的视角"

### 2. 推荐脚本（`pick_minds.py`）

**位置**：`scripts/pick_minds.py`

**使用**：
```bash
python pick_minds.py "中通吉要不要申报超长期国债？"
python pick_minds.py --list
```

**输出**：
- 场景分类
- 关键词命中
- top 3 人物推荐（按相关度）

## 16 位"虚拟顾问"全景图

### 🎯 投资类（5人）— 五维委员会
| 人物 | 核心思维 |
|------|----------|
| 段永平 | 本分 + 未来现金流 + Stop Doing |
| 芒格 | 逆向思考 + 认知偏误 + 激励结构 |
| 巴菲特 | 经济护城河 + 内在价值 + 安全边际 |
| 林园 | 嘴巴生意 + 人口结构 + 垄断 |
| 阿贝尔 | 现金为王 + 保守杠杆 + 周期位置 |

### 🔥 综合类（5人）
| 人物 | 核心思维 |
|------|----------|
| 毛泽东 | 矛盾分析 + 群众路线 + 实事求是 |
| 费曼 | 第一性原理 + 类比教学 + 简化 |
| 张雪峰 | 就业实用 + 教育 ROI + 寒门思维 |
| Naval | 杠杆 + 复利 + 特定知识 + 长期主义 |
| 马斯克 | 第一性 + 5步骤 + 长期时间表 |

### 🚀 商业/产品/AI（6人）
| 人物 | 核心思维 |
|------|----------|
| 乔布斯 | 极简 + 完美 + 跨学科 |
| Ilya | AI 安全 + 智能 + 长期主义 |
| 保罗·格拉汉姆 | 黑客精神 + 贫富分化 + 创业 |
| 塔勒布 | 反脆弱 + 凸性 + 尾部风险 |
| 川普 | 交易 + 谈判 + 注意力 |
| 孙宇晨 | 营销 + 热点 + 杠杆 |
| MrBeast | 注意力工程 + 极致测试 |
| X 大师 | Twitter 运营 |

## 场景 → 调度规则

| 场景 | 优先调度 | 备选 |
|------|----------|------|
| 投资决策 | 段+巴+芒 | 林+阿 |
| 创业决策 | Naval+PG+马斯克 | 塔勒布 |
| 产品技术 | 费曼+乔布斯+马斯克 | Ilya |
| 职业教育 | 张雪峰 | 段永平 |
| 战略博弈 | 毛泽东+塔勒布 | 川普+孙宇晨 |
| 营销传播 | MrBeast+孙宇晨 | 川普+X |
| 人生哲学 | 段永平+Naval+费曼 | 芒格 |
| 风险管理 | 芒格+塔勒布+阿贝尔 | |
| AI 技术 | Ilya+马斯克+费曼 | 乔布斯 |
| 组织管理 | 毛泽东+段永平 | 塔勒布 |

## 使用示例

### 示例 1：直接指定
> "用巴菲特视角看招行"
→ 直接加载 `buffett-perspective`

### 示例 2：自动调度
> "我想做个抖音号做知识博主"
→ 推荐：孙宇晨 + MrBeast + 川普

### 示例 3：场景分类
> "中通吉要不要申报超长期国债？"
→ 推荐：毛泽东（矛盾分析）+ 塔勒布（风险）+ 川普（谈判）

### 示例 4：职业决策
> "2024 届硕士应该考公还是进企业？"
→ 推荐：张雪峰（就业实用）+ 段永平（本分）+ 费曼（第一性）

## 调度算法（pick_minds.py 核心逻辑）

```python
def recommend(question):
    # 1. 关键词匹配（人物名权重 5，普通词 1）
    kw_scores = detect_keywords(question)

    # 2. 场景分类（10 个场景）
    scenarios = detect_scenario(question)

    # 3. 综合评分
    score = kw_score + scenario_primary(+3) + scenario_secondary(+1)

    # 4. 取 top 3
    return top_picks[:3]
```

## Related
- [[concepts/five-dimension-committee]] —— 五维投资委员会
- [[concepts/investment-framework]] —— 投资体系
- [[concepts/wiki-overview]] —— 知识库
- [[index]]
