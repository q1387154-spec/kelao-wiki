---
title: 思维人物关系图
created: 2026-06-05
type: query
---

# 🧠 思维人物关系图

## 所有思维人物

```dataviewjs
const pages = dv.pages('"concepts"')
  .where(p => p.file.name.includes("mind"));
dv.table(
  ["人物", "被引用", "引用"],
  pages.map(p => [
    p.file.link,
    p.file.inlinks.length,
    p.file.outlinks.length
  ])
);
```

## 五维投资委员会

```dataviewjs
const pages = dv.pages('"concepts"')
  .where(p => 
    p.file.name.includes("duan-yongping") ||
    p.file.name.includes("buffett") ||
    p.file.name.includes("munger") ||
    p.file.name.includes("lin-yuan") ||
    p.file.name.includes("abel")
  );
dv.table(
  ["人物", "被引用", "引用"],
  pages.map(p => [
    p.file.link,
    p.file.inlinks.length,
    p.file.outlinks.length
  ])
);
```

## 思维人物引用网络（按被引用数排序）

```dataviewjs
const pages = dv.pages('"concepts"')
  .where(p => p.file.name.includes("mind"))
  .sort(p => p.file.inlinks.length, 'desc');
dv.table(
  ["人物", "被引用", "引用"],
  pages.map(p => [
    p.file.link,
    p.file.inlinks.length,
    p.file.outlinks.length
  ])
);
```

## 跨人物引用关系

```dataviewjs
const minds = dv.pages('"concepts"')
  .where(p => p.file.name.includes("mind"))
  .array();

const rows = [];
for (const m of minds) {
  const targets = m.file.outlinks
    .map(l => l.path)
    .filter(p => p.includes("concepts") && p.includes("mind"))
    .map(p => dv.fileLink(p))
    .join("、");
  if (targets) {
    rows.push([m.file.link, targets]);
  }
}
dv.table(["人物", "引用了哪些思维人物"], rows);
```

---

> **提示**：在 Obsidian 中按 `Ctrl+G` 查看全局关系图，
> 在右侧面板中筛选 "concepts" 文件夹，可以看到思维人物之间的链接网络。
