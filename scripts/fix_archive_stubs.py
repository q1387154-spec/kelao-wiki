#!/usr/bin/env python3
"""
Wiki archive stub 修复脚本 (Layer 4 辅助)
功能: 为 archive/deprecated/ 下的已废弃页面在原位置留 stub
     （保留 title + superseded_by 字段，让反向链接不报错）

调用:
    python fix_archive_stubs.py [--dry-run]

逻辑:
1. 扫描 archive/deprecated/ 所有 .md
2. 对每个废弃页面,在原位置(如 concepts/foo.md)写一个 redirect stub
3. stub 内容只保留 frontmatter + 简短 redirect 文本
4. 已存在的 stub 不覆盖
"""
import os
import re
import argparse
from pathlib import Path

WIKI = Path(os.environ.get('WIKI_DIR', str(Path.home() / 'wiki')))
DEPRECATED = WIKI / 'archive' / 'deprecated'


def find_original_path(deprecated_path: Path) -> Path | None:
    """根据文件名推测原位置"""
    name = deprecated_path.name
    # 手动映射表（archive 历史决定，未在文件名里保留原路径）
    MAPPING = {
        'five-dimension-committee.md': 'concepts/five-dimension-committee.md',
        'five-dimension-scoring.md': 'concepts/five-dimension-scoring.md',
        'global-stock-screening-2026-06-08.md': 'concepts/global-stock-screening-2026-06-08.md',
        '研究-2026-06-11-赛力斯深度研究.md': 'entities/研究-2026-06-11-赛力斯深度研究.md',
        '研究-2026-06-12-赛力斯K线分析与操作建议.md': 'entities/研究-2026-06-12-赛力斯K线分析与操作建议.md',
        '研究-2026-06-17-赛力斯深度分析.md': 'entities/研究-2026-06-17-赛力斯深度分析.md',
    }
    if name in MAPPING:
        return WIKI / MAPPING[name]
    # 7 个 part 文件是从 seven-star-china.md 拆出来的,映射到同一原位置
    if name.startswith('seven-star-china-part'):
        return WIKI / 'concepts' / 'seven-star-china.md'
    # 其余文件原位置就是 archive 同名原目录
    rel = deprecated_path.relative_to(DEPRECATED)
    candidates = [
        WIKI / 'concepts' / rel.name,
        WIKI / 'entities' / rel.name,
        WIKI / 'comparisons' / rel.name,
    ]
    for c in candidates:
        if c.exists():
            return c
    return None


def read_fm(path: Path) -> dict:
    try:
        content = path.read_text(encoding='utf-8')
    except Exception:
        return {}
    m = re.search(r'^---\s*\n(.*?)\n---', content, re.DOTALL)
    if not m:
        return {}
    fm = {}
    for line in m.group(1).split('\n'):
        if ':' in line:
            k, _, v = line.partition(':')
            fm[k.strip()] = v.strip()
    return fm


def make_stub(original_path: Path, dep_path: Path) -> str:
    """生成 stub 内容"""
    fm = read_fm(dep_path)
    title = fm.get('title', original_path.stem)
    superseded_by = fm.get('superseded_by', f'archive/deprecated/{dep_path.name}')
    return f"""---
title: {title}
created: {fm.get('created', '2026-06-04')}
updated: 2026-07-06
type: meta
tags: [redirect, deprecated, archived]
sources: []
confidence: high
status: deprecated
superseded_by: {superseded_by}
---

# {title} → Archive

> ⚠️ **此页面已被归档**
>
> 原页面已移到 `archive/deprecated/{dep_path.name}`
>
> 历史引用请直接访问 archive 路径。本 stub 仅用于保留反向链接。

## 跳转
- 完整内容: `[[{superseded_by}]]`

## 归档原因
{fm.get('stale_reason', '内容已过时,被新页面替代')}

---
*此 stub 由 `fix_archive_stubs.py` 于 2026-07-06 自动生成*
"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--dry-run', action='store_true', help='只扫描,不写入')
    args = parser.parse_args()

    print(f'=== Wiki archive stub 修复 ===\n')

    if not DEPRECATED.exists():
        print(f'❌ {DEPRECATED} 不存在')
        return

    created = []
    skipped = []
    failed = []

    for dep_file in sorted(DEPRECATED.glob('*.md')):
        original = find_original_path(dep_file)
        if original is None:
            skipped.append((dep_file.name, '无法推断原位置'))
            continue

        # 已存在原页面? 跳过(不需要 stub)
        if original.exists():
            skipped.append((dep_file.name, f'原页面仍存在:{original.name}'))
            continue

        if args.dry_run:
            print(f'  [DRY] 将创建 stub: {original.relative_to(WIKI)} ← {dep_file.name}')
            created.append(original)
            continue

        try:
            stub_content = make_stub(original, dep_file)
            original.parent.mkdir(parents=True, exist_ok=True)
            original.write_text(stub_content, encoding='utf-8')
            created.append(original)
            print(f'  ✅ {original.relative_to(WIKI)} ← {dep_file.name}')
        except Exception as e:
            failed.append((dep_file.name, str(e)))
            print(f'  ❌ {dep_file.name}: {e}')

    print(f'\n=== 汇总 ===')
    print(f'创建 stub: {len(created)}')
    print(f'跳过: {len(skipped)}')
    print(f'失败: {len(failed)}')

    if skipped:
        print('\n跳过详情:')
        for name, reason in skipped:
            print(f'  - {name}: {reason}')

    if failed:
        print('\n失败详情:')
        for name, err in failed:
            print(f'  - {name}: {err}')


if __name__ == '__main__':
    main()