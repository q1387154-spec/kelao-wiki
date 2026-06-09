---
title: Obsidian CLI 操作规范
created: 2026-06-08
updated: 2026-06-08
type: concept
tags: [obsidian, cli, 操作规范, 知识管理]
---

# Obsidian CLI 操作规范

> 向 Hermes Memory 和 Wiki 存入信息时，优先通过 CLI 操作而非直接改文件。

## 核心原则

**先 CLI，后文件**：CLI 写入让 Obsidian 自动更新索引、反向链接、关系图，避免文件与索引不同步。

## 操作顺序

1. 写入内容 → `obsidian create name=<path> content=<text>`
2. 设置属性 → `obsidian property:set name=<key> value=<val> file=<path>`
3. 更新索引 → 更新 index.md 添加链接
4. 验证 → `obsidian search query=<关键词>` 确认存在

## 写入 Wiki 的标准流程

### 实体笔记（公司/股票/产品/人物）
1. 用 entity-template 创建结构
2. 填写基本信息、财务数据、投资逻辑
3. 设置属性：状态=观察中/已持仓/已清仓
4. 在 index.md 添加链接

### 概念笔记（方法论/系统/框架）
1. 用 concept-template 创建结构
2. 填写核心要点、逻辑推导
3. 关联思维人物笔记
4. 在 index.md 添加链接

### 日常记录
1. daily:append content=<text> 写入今日日记
2. 或直接 create name="entities/<topic>.md" 创建独立笔记

## 写入 Memory 的标准流程

Hermes memory（2200字符上限，只存事实）：
- 写入什么：环境事实、用户偏好、技术配置、工具坑
- 不写入什么：临时任务进度、PR编号、会话日志、过时会话细节

## 何时用 CLI vs 直接文件

| 场景 | 方式 | 理由 |
|------|------|------|
| 创建新笔记 | CLI | Obsidian 自动建索引 |
| 读取笔记 | CLI | 安全，无副作用 |
| 批量改写文件 | 直接文件 | CLI 逐个改效率低 |
| 更新 index.md | 直接文件 | 一次性重写比 append 干净 |
| 属性管理 | CLI | Obsidian 原生支持 |
| 搜索/链接 | CLI | Obsidian 内部逻辑 |

## 已知限制

- Obsidian GUI 必须运行中（桌面端）
- Windows 版 CLI 路径在 C:\Program Files\Obsidian
- 不支持创建文件夹，需在文件路径中包含路径
- 大型 vault（>1000页）可能响应慢
- 不支持批量创建，每次一条
