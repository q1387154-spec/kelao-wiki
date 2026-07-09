#!/usr/bin/env python3
"""
Wiki index.md 重建脚本
- 扫描 ~/wiki 下所有 .md 文件
- 按目录分组,提取 frontmatter (title/type/tags)
- 生成新 index.md
- 不修改任何子文件
"""
import os
import re
import sys
from pathlib import Path
from collections import defaultdict
from datetime import datetime

WIKI = Path(os.environ.get('WIKI_DIR', str(Path.home() / 'wiki')))
INDEX = WIKI / 'index.md'
TODAY = datetime.now().strftime('%Y-%m-%d %H:%M')

# 根目录固定文件
ROOT_FILES = {'SCHEMA.md', 'index.md', 'log.md', 'CLAUDE.md', 'OBSIDIAN-GUIDE.md', 'SKILL.md', '知识进化看板.md'}

# 目录排序优先级
DIR_ORDER = ['root', 'concepts', 'entities', 'comparisons', 'queries', 'diagnostics',
             'raw', 'raw/articles', 'raw/notes', 'raw/sources', 'raw/papers', 'raw/transcripts',
             'templates']

# 豁免目录
SKIP_DIRS = {'archive', '.git', '.obsidian', 'scripts'}


def parse_frontmatter(content):
    m = re.search(r'^---\s*\n(.*?)\n---', content, re.DOTALL)
    if not m:
        return {}
    fm = {}
    for line in m.group(1).split('\n'):
        if ':' in line:
            k, _, v = line.partition(':')
            fm[k.strip()] = v.strip()
    return fm


def scan():
    by_dir = defaultdict(list)
    for f in WIKI.rglob('*.md'):
        if any(p in SKIP_DIRS for p in f.parts):
            continue
        rel = f.relative_to(WIKI)
        if f.name in ROOT_FILES:
            top = 'root'
        elif len(rel.parts) > 1:
            top = rel.parts[0]
        else:
            top = 'root'

        try:
            content = f.read_text(encoding='utf-8')
            fm = parse_frontmatter(content)
            title = fm.get('title', f.stem)
            tags = fm.get('tags', '-')
            ptype = fm.get('type', '-')
            created = fm.get('created', '-')
            by_dir[top].append({
                'rel': str(rel).replace('\\', '/'),
                'title': title,
                'type': ptype,
                'tags': tags,
                'created': created,
                'mtime': f.stat().st_mtime,
            })
        except Exception as e:
            print(f'  ⚠️ {rel}: {e}', file=sys.stderr)
    return by_dir


def fmt_tags(tags_str):
    if not tags_str or tags_str == '-':
        return '-'
    # tags: [a, b, c] -> [a, b, c]
    return tags_str


def build_index(by_dir):
    total = sum(len(v) for v in by_dir.values())
    lines = []
    lines.append('---')
    lines.append('title: Wiki Index')
    lines.append(f'updated: {TODAY}')
    lines.append('auto_generated: true')
    lines.append('---')
    lines.append('')
    lines.append('# Wiki Index')
    lines.append('')
    lines.append(f'> 克劳知识库目录。最后更新：{TODAY} | 自动生成')
    lines.append('')
    lines.append(f'**总计 {total} 页** | 手动修改会被覆盖，下次重建请运行 `python ~/.hermes/scripts/rebuild_index.py`')
    lines.append('')
    lines.append('---')
    lines.append('')

    # 按目录顺序输出
    for d in DIR_ORDER:
        if d not in by_dir:
            continue
        files = sorted(by_dir[d], key=lambda x: x['mtime'], reverse=True)
        lines.append(f'## {d}/ ({len(files)} 页)')
        lines.append('')
        lines.append('| 页面 | 类型 | 标签 |')
        lines.append('|------|------|------|')
        for f in files:
            # 转义管道符避免破坏表格
            title = f['title'].replace('|', '\\|')
            tags = fmt_tags(f['tags']).replace('|', '\\|')
            link = f'[[{f["rel"][:-3]}]]'  # 去 .md 加双链
            lines.append(f'| {link} | {f["type"]} | {tags} |')
        lines.append('')

    # 未在 DIR_ORDER 里的目录
    extras = set(by_dir.keys()) - set(DIR_ORDER)
    for d in extras:
        files = sorted(by_dir[d], key=lambda x: x['mtime'], reverse=True)
        lines.append(f'## {d}/ ({len(files)} 页)')
        lines.append('')
        lines.append('| 页面 | 类型 | 标签 |')
        lines.append('|------|------|------|')
        for f in files:
            title = f['title'].replace('|', '\\|')
            tags = fmt_tags(f['tags']).replace('|', '\\|')
            link = f'[[{f["rel"][:-3]}]]'
            lines.append(f'| {link} | {f["type"]} | {tags} |')
        lines.append('')

    lines.append('---')
    lines.append('')
    lines.append(f'> 自动生成于 {TODAY}。')
    lines.append('')
    return '\n'.join(lines)


def main():
    print(f'=== Wiki index.md 重建 ({TODAY}) ===\n')
    by_dir = scan()
    total = sum(len(v) for v in by_dir.values())

    if not total:
        print('没有找到任何 .md 文件')
        return

    print(f'扫描到 {total} 个文件:')
    for d in DIR_ORDER:
        if d in by_dir:
            print(f'  {d}/: {len(by_dir[d])}')
    extras = set(by_dir.keys()) - set(DIR_ORDER)
    for d in extras:
        print(f'  {d}/: {len(by_dir[d])} (未在 DIR_ORDER)')

    content = build_index(by_dir)
    INDEX.write_text(content, encoding='utf-8')
    print(f'\n✅ 已写入 {INDEX} ({len(content)} 字符)')


if __name__ == '__main__':
    main()