#!/usr/bin/env python3
"""
Wiki 每周维护脚本 (Layer 2)
功能: lint + stale 标记 + 重复检测 + raw 清理 + index 重建
运行: python wiki_maintenance.py
输出: 结果写入 log.md + 打印报告
"""

import os
import re
import glob
import argparse
from datetime import datetime, timedelta
from collections import defaultdict
from pathlib import Path

WIKI = Path(os.environ.get('WIKI_DIR', str(Path.home() / 'wiki')))
LOG = WIKI / 'log.md'
INDEX = WIKI / 'index.md'
NOW = datetime.now()
TODAY = NOW.strftime('%Y-%m-%d')
STALE_DAYS = 7
ARCHIVE_RAW_DAYS = 3

def all_md_files():
    """返回所有 .md 文件路径"""
    result = []
    for root, dirs, files in os.walk(WIKI):
        # 跳过 archive/ 和 scripts/
        skip = {'archive', 'scripts', '.git'}
        dirs[:] = [d for d in dirs if d not in skip]
        for f in files:
            if f.endswith('.md'):
                result.append(os.path.join(root, f))
    return result

def read_frontmatter(path):
    """解析 frontmatter, 返回 dict"""
    fm = {}
    try:
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
    except:
        return fm, ''
    
    lines = content.split('\n')
    if not lines or lines[0].strip() != '---':
        return fm, content
    
    i = 1
    while i < len(lines) and lines[i].strip() != '---':
        line = lines[i]
        if ':' in line:
            key, _, val = line.partition(':')
            key = key.strip()
            val = val.strip()
            fm[key] = val
        i += 1
    
    return fm, content

def extract_wikilinks(content):
    """提取所有 [[wikilink]]"""
    return re.findall(r'\[\[([^\]]+)\]\]', content)

def resolve_wikilink(link, base_dir):
    """将 [[wikilink]] 解析为可能的文件路径"""
    # 处理带路径的: [[concepts/xxx]]
    if '/' in link:
        return os.path.join(WIKI, link + '.md')
    # 处理子目录
    for subdir in ['', 'concepts', 'entities', 'comparisons', 'queries', 'diagnostics', 'raw', 'raw/sources', 'raw/notes', 'raw/articles']:
        p = os.path.join(WIKI, subdir, link + '.md')
        if os.path.exists(p):
            return p
    return None

def relative_path(path):
    """返回相对于 WIKI 的路径"""
    return os.path.relpath(path, WIKI)

def check_broken_links():
    """检查断链"""
    issues = []
    for fpath in all_md_files():
        with open(fpath, 'r', encoding='utf-8') as f:
            content = f.read()
        links = extract_wikilinks(content)
        for link in links:
            resolved = resolve_wikilink(link, os.path.dirname(fpath))
            if resolved is None:
                issues.append((relative_path(fpath), link))
    return issues

def check_orphan_pages():
    """检查孤立页面 (0 inbound links)"""
    all_files = all_md_files()
    file_set = set(all_files)
    
    # 收集所有 inbound links
    inbound = defaultdict(set)
    for fpath in all_files:
        with open(fpath, 'r', encoding='utf-8') as f:
            content = f.read()
        links = extract_wikilinks(content)
        for link in links:
            resolved = resolve_wikilink(link, os.path.dirname(fpath))
            if resolved and resolved in file_set:
                inbound[resolved].add(fpath)
    
    # 排除 index.md, log.md, SCHEMA.md
    exempt = {os.path.join(WIKI, 'index.md'), os.path.join(WIKI, 'log.md'), os.path.join(WIKI, 'SCHEMA.md')}
    
    orphans = []
    for fpath in all_files:
        if fpath in exempt:
            continue
        if fpath not in inbound or len(inbound[fpath]) == 0:
            orphans.append(fpath)
    
    return orphans

def check_stale_pages():
    """检查过时页面 (>7天未更新)"""
    stale = []
    for fpath in all_md_files():
        fm, _ = read_frontmatter(fpath)
        updated = fm.get('updated', '')
        if updated:
            try:
                upd_date = datetime.strptime(updated, '%Y-%m-%d')
                if (NOW - upd_date).days > STALE_DAYS:
                    stale.append((fpath, updated, (NOW - upd_date).days))
            except:
                pass
    return stale

def check_duplicate_titles():
    """检测相似标题的页面"""
    titles = {}
    for fpath in all_md_files():
        fm, _ = read_frontmatter(fpath)
        title = fm.get('title', os.path.basename(fpath).replace('.md', ''))
        # 归一化: 去空格、去日期
        key = re.sub(r'\d{4}-\d{2}-\d{2}', '', title).strip().lower()
        key = re.sub(r'\s+', '', key)
        if key not in titles:
            titles[key] = []
        titles[key].append((fpath, title))
    
    duplicates = {k: v for k, v in titles.items() if len(v) > 1}
    return duplicates

def check_missing_frontmatter():
    """检查缺少 frontmatter 的页面"""
    missing = []
    # 豁免：业务文件本身不带 frontmatter（log/index/schema/MEMORY 是系统文件，非 wiki 页面）
    exempt = {
        os.path.join(WIKI, 'log.md'),
        os.path.join(WIKI, 'index.md'),
        os.path.join(WIKI, 'SCHEMA.md'),
        os.path.join(WIKI, 'MEMORY.md'),          # Hermes memories 在 wiki 里的副本
        os.path.join(WIKI, 'OBSIDIAN-GUIDE.md'), # Obsidian 引导文档
        os.path.join(WIKI, '知识进化看板.md'),
        os.path.join(WIKI, '知识进化指南.md'),
        os.path.join(WIKI, 'session-to-raw-hook.md'),  # skill 文档，非 wiki 页面
    }
    for fpath in all_md_files():
        if fpath in exempt:
            continue
        fm, _ = read_frontmatter(fpath)
        if not fm:
            missing.append(fpath)
    return missing

def clean_raw():
    """清理 raw/ 中超过 3 天的文件"""
    raw_dir = os.path.join(WIKI, 'raw')
    archived = []
    if not os.path.exists(raw_dir):
        return archived
    
    archive_dir = os.path.join(WIKI, 'archive', 'raw')
    
    for f in os.listdir(raw_dir):
        if not f.endswith('.md'):
            continue
        fpath = os.path.join(raw_dir, f)
        mtime = datetime.fromtimestamp(os.path.getmtime(fpath))
        if (NOW - mtime).days > ARCHIVE_RAW_DAYS:
            os.makedirs(archive_dir, exist_ok=True)
            os.rename(fpath, os.path.join(archive_dir, f))
            archived.append(f)
    
    return archived

def rebuild_index():
    """重建 index.md"""
    lines = [
        '---',
        'title: Wiki Index',
        '---',
        f'# Wiki Index',
        '',
        f'> 克劳知识库目录。最后更新：{TODAY} | 自动生成',
        '',
        '---',
    ]
    
    # 按子目录分组
    categories = defaultdict(list)
    for fpath in all_md_files():
        rel = relative_path(fpath)
        if rel in ('index.md', 'log.md', 'SCHEMA.md'):
            continue
        fm, content = read_frontmatter(fpath)
        title = fm.get('title', os.path.basename(fpath).replace('.md', ''))
        tags = fm.get('tags', '')
        page_type = fm.get('type', 'concept')
        summary = fm.get('summary', '')
        
        dirname = os.path.dirname(rel) or '.'
        categories[dirname].append((rel, title, page_type, tags, summary))
    
    for cat in sorted(categories.keys()):
        pages = categories[cat]
        display_cat = cat if cat != '.' else 'root'
        lines.append(f'\n## {display_cat}/ ({len(pages)} 页)\n')
        lines.append('| 页面 | 类型 | 标签 |')
        lines.append('|------|------|------|')
        for rel, title, ptype, tags, summary in sorted(pages):
            tag_str = tags if tags else '-'
            lines.append(f'| [[{rel.replace(".md", "")}]] | {ptype} | {tag_str} |')
    
    lines.extend([
        '',
        '---',
        f'> 自动生成于 {TODAY}。手动修改会被覆盖。',
    ])
    
    with open(INDEX, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')

def write_log(section, content_lines):
    """追加到 log.md"""
    entry = [f'\n## [{TODAY} {NOW.strftime("%H:%M")}] {section}']
    entry.extend(content_lines)
    entry.append('')
    with open(LOG, 'a', encoding='utf-8') as f:
        f.write('\n'.join(entry) + '\n')

def main(dry_run=False):
    print(f"=== Wiki 维护检查 ({TODAY}){' [dry-run — 不写入log/index]' if dry_run else ''} ===\n")
    report = []
    
    # 1. 断链
    broken = check_broken_links()
    report.append(f"### 断链 ({len(broken)} 个)")
    for f, link in broken[:20]:
        report.append(f"  {f} → [[{link}]]")
    if len(broken) > 20:
        report.append(f"  ... 还有 {len(broken)-20} 个")
    print(f"断链: {len(broken)}")
    
    # 2. 孤立页面
    orphans = check_orphan_pages()
    report.append(f"\n### 孤立页面 ({len(orphans)} 个)")
    for f in orphans[:20]:
        report.append(f"  {relative_path(f)}")
    if len(orphans) > 20:
        report.append(f"  ... 还有 {len(orphans)-20} 个")
    print(f"孤立页面: {len(orphans)}")
    
    # 3. 过时页面
    stale = check_stale_pages()
    report.append(f"\n### 过时页面 (> {STALE_DAYS} 天未更新, {len(stale)} 个)")
    for f, upd, days in stale[:15]:
        report.append(f"  {relative_path(f)} (上次更新: {upd}, {days} 天前)")
    if len(stale) > 15:
        report.append(f"  ... 还有 {len(stale)-15} 个")
    print(f"过时页面: {len(stale)}")
    
    # 4. 重复标题
    dups = check_duplicate_titles()
    report.append(f"\n### 疑似重复 ({len(dups)} 组)")
    for key, pages in dups.items():
        names = [f"{relative_path(p)} ({t})" for p, t in pages]
        report.append(f"  '{key}': {' | '.join(names)}")
    print(f"重复组: {len(dups)}")
    
    # 5. 缺失 frontmatter
    missing = check_missing_frontmatter()
    report.append(f"\n### 缺失 frontmatter ({len(missing)} 个)")
    for f in missing:
        report.append(f"  {relative_path(f)}")
    print(f"缺失 frontmatter: {len(missing)}")
    
    # 6. raw 清理
    archived = clean_raw()
    report.append(f"\n### raw 清理 (归档 {len(archived)} 个)")
    for f in archived:
        report.append(f"  {f} → archive/raw/")
    print(f"raw 归档: {len(archived)}")
    
    # 7. 重建 index（dry-run 跳过）
    if not dry_run:
        rebuild_index()
        report.append(f"\n### index.md 已重建")
        print("index.md 已重建")
    else:
        report.append(f"\n### index.md [dry-run 跳过]")
        print("index.md [dry-run 跳过]")
    
    # 写入 log（dry-run 跳过）
    total_issues = len(broken) + len(orphans) + len(stale) + len(dups) + len(missing)
    if not dry_run:
        write_log('maintenance | 每周 Wiki 健康检查', [
            f'⚠️ 发现 **{total_issues} 个待处理问题**',
            '',
            *report,
            '',
            f'总计: 断链 {len(broken)} / 孤立 {len(orphans)} / 过时 {len(stale)} / 重复 {len(dups)} / 缺frontmatter {len(missing)} / raw归档 {len(archived)}',
        ])
    print(f"\n总计: 断链 {len(broken)} / 孤立 {len(orphans)} / 过时 {len(stale)} / 重复 {len(dups)} / 缺frontmatter {len(missing)} / raw归档 {len(archived)}")
    if dry_run:
        print("⚠️ [dry-run 模式 — 未写入 log.md / 未修改 index.md]")
    else:
        print(f"\n=== 完成。共 {total_issues} 个问题，已写入 log.md ===")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Wiki 每周维护脚本 (Layer 2)')
    parser.add_argument('--dry-run', action='store_true', help='仅检查，不写入 log.md / 不重建 index.md')
    args = parser.parse_args()
    main(dry_run=args.dry_run)
