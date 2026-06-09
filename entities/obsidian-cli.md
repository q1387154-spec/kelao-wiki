---
title: Obsidian CLI
created: 2026-06-08
updated: 2026-06-08
type: entity
tags: [obsidian, cli, 工具]
---

# Obsidian CLI

> Obsidian 1.8+ 内置命令行工具，1.12.7 正式可用，通过 GUI 实例控制 vault。

## 基本信息

| 项目 | 内容 |
|------|------|
| 版本 | 1.12.7 |
| 命令 | `obsidian` |
| Vault | wiki（C:\Users\liuhanwen664\wiki） |
| 文件数 | 56 文件 / 10 文件夹 / 276KB |
| 前提 | Obsidian GUI 必须运行中 |

## 核心命令分类

### 文件操作
- `read path=<path>` — 读取文件内容
- `append content=<text> path=<path>` — 追加内容
- `prepend content=<text> path=<path>` — 前置内容
- `delete path=<path>` — 删除文件
- `move path=<path> to=<dest>` — 移动/重命名
- `files folder=<path>` — 列出文件

### 搜索
- `search query=<text> limit=<n>` — 全文搜索
- `search:context query=<text>` — 搜索带上下文
- `backlinks file=<name>` — 反向链接

### 属性
- `property:set name=<n> value=<v> file=<f>` — 设置属性
- `property:read name=<n> file=<f>` — 读取属性
- `properties file=<f>` — 列出属性

### 笔记/日记
- `daily` — 打开今日日记
- `daily:append content=<text>` — 追加到日记
- `daily:read` — 读取日记
- `random` — 随机打开笔记
- `recents` — 最近打开的文件

### 模板
- `templates` — 列出模板
- `template:insert name=<t>` — 插入模板
- `template:read name=<t>` — 读取模板内容

### 标签/链接
- `tags total` — 标签总数
- `tag name=<tag> total` — 标签使用次数
- `unresolved` — 未解析链接

### 历史/版本
- `history file=<f>` — 文件版本历史
- `history:read file=<f> version=<n>` — 读取历史版本
- `history:restore file=<f> version=<n>` — 恢复历史版本

### 同步
- `sync:status` — 同步状态
- `sync:restore file=<f> version=<n>` — 恢复同步版本

### 插件/主题
- `plugins filter=core|community` — 列出插件
- `plugin:install id=<id>` — 安装社区插件
- `plugin:enable id=<id>` — 启用插件
- `theme:set name=<name>` — 设置主题

### 开发者
- `dev:screenshot path=<f>` — 截图
- `dev:dom selector=<css>` — DOM 查询
- `dev:console` — 控制台日志
- `eval code=<js>` — 执行 JS

## 对 Hermes 的意义

1. 安全操作：CLI 替代直接文件读写，Obsidian 自动维护索引/链接/版本
2. 结构化写入：通过 properties 设置元数据，自动构建 Dataview 查询
3. 搜索增强：全文搜索 + 反向链接，比 grep 更智能
4. 自动索引：写入后 Obsidian 自动更新关系图、插件索引

## 使用示例

```bash
# 设置属性
obsidian property:set name="状态" value="观察中" file="entities/赛力斯.md"
obsidian property:set name="代码" value="601127" file="entities/赛力斯.md"

# 搜索
obsidian search query="赛力斯" limit=5

# 读取
obsidian read path="entities/stock-portfolio.md"
```

## 约束

- 必须在 Obsidian GUI 运行时才能用
- Windows 版 CLI 路径在 C:\Program Files\Obsidian
- 创建笔记时 name 包含文件路径，如 entities/xxx.md
- 大文件读取可能超时，分批处理
