---
title: 投资知识库总览
created: 2026-06-05
type: query
---

# 📊 投资知识库总览

## 概念页统计

```dataviewjs
const pages = dv.pages('"concepts"');
dv.table(
  ["页面", "被引用", "引用"],
  pages.map(p => [
    p.file.link,
    p.file.inlinks.length,
    p.file.outlinks.length
  ])
);
```

## 实体页统计

```dataviewjs
const pages = dv.pages('"entities"');
dv.table(
  ["页面", "被引用", "引用"],
  pages.map(p => [
    p.file.link,
    p.file.inlinks.length,
    p.file.outlinks.length
  ])
);
```

## 被引用 TOP 10

```dataviewjs
const pages = dv.pages('"concepts" or "entities"')
  .array()
  .sort((a, b) => b.file.inlinks.length - a.file.inlinks.length)
  .slice(0, 10);
dv.table(
  ["页面", "被引用次数"],
  pages.map(p => [p.file.link, p.file.inlinks.length])
);
```

## 孤立页面（无任何链接）

```dataviewjs
const pages = dv.pages('"concepts" or "entities"')
  .where(p => p.file.inlinks.length === 0 && p.file.outlinks.length === 0);
dv.table(
  ["页面", "类型"],
  pages.map(p => [p.file.link, p.file.folder])
);
```

## 思维人物一览

```dataviewjs
const pages = dv.pages('"concepts"')
  .where(p => p.file.name.includes("mind"));
dv.list(pages.map(p => p.file.link));
```

## 最近修改

```dataviewjs
const pages = dv.pages('"concepts" or "entities"')
  .sort(p => p.file.mtime, 'desc')
  .limit(10);
dv.table(
  ["页面", "修改时间"],
  pages.map(p => [p.file.link, p.file.mtime.toISOString().slice(0, 10)])
);
```

---

## 🔧 调试方法

如果查询仍然不显示数据，**先看 Obsidian 开发者控制台**：

1. `Ctrl+Shift+I` 打开开发者工具
2. 切换到 "Console" 标签
3. 重新打开本页
4. 把红色错误信息截给我看

或者直接在控制台执行：
```javascript
const pages = app.vault.getMarkdownFiles().filter(f => f.path.includes("concepts"));
pages.length
pages[0].inlinks
```
