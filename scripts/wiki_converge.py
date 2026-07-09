#!/usr/bin/env python3
"""
Wiki 月度收敛脚本 (Layer 3)
功能: 合并重复 → 标记废弃 → 删除死页面 → 补全反向链接
运行: python wiki_converge.py
输出: 报告写入 log.md, 不自动删除, 所有操作需审批
"""

import os
import re
import shutil
import sys
from datetime import datetime, timedelta
from collections import defaultdict
from pathlib import Path

WIKI = Path(os.environ.get('WIKI_DIR', str(Path.home() / 'wiki')))
LOG = WIKI / 'log.md'
NOW = datetime.now()
TODAY = NOW.strftime('%Y-%m-%d')
STALE_DEAD_DAYS = 30   # stale>30天+0引用 → 报告候选
EVAPORATE_DAYS = 90    # stale>90天+0引用 → 知识蒸发归档候选

def all_md_files():
    result = []
    for root, dirs, files in os.walk(WIKI):
        skip = {'archive', 'scripts', '.git'}
        dirs[:] = [d for d in dirs if d not in skip]
        for f in files:
            if f.endswith('.md'):
                result.append(os.path.join(root, f))
    return result

def read_frontmatter(path):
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
            fm[key.strip()] = val.strip()
        i += 1
    return fm, content

def relative_path(path):
    return os.path.relpath(path, WIKI)

def find_stale_dead():
    """找 stale >30天 + 0 inbound 的死页面"""
    all_files = all_md_files()
    file_set = set(all_files)
    
    # inbound links
    inbound = defaultdict(set)
    for fpath in all_files:
        with open(fpath, 'r', encoding='utf-8') as f:
            content = f.read()
        links = re.findall(r'\[\[([^\]]+)\]\]', content)
        for link in links:
            # resolve
            for subdir in ['', 'concepts', 'entities', 'comparisons', 'queries', 'diagnostics', 'raw', 'raw/sources']:
                p = os.path.join(WIKI, subdir, link + '.md')
                if p in file_set:
                    inbound[p].add(fpath)
                    break
    
    exempt = {os.path.join(WIKI, 'index.md'), os.path.join(WIKI, 'log.md'), os.path.join(WIKI, 'SCHEMA.md')}
    candidates = []
    
    for fpath in all_files:
        if fpath in exempt:
            continue
        fm, _ = read_frontmatter(fpath)
        status = fm.get('status', '')
        updated = fm.get('updated', '')
        
        # 条件: status=stale 或 >30天未更新
        is_stale = status == 'stale'
        if not is_stale and updated:
            try:
                upd_date = datetime.strptime(updated, '%Y-%m-%d')
                if (NOW - upd_date).days > STALE_DEAD_DAYS:
                    is_stale = True
            except:
                pass
        
        if is_stale and fpath not in inbound:
            candidates.append(fpath)
    
    return candidates


def find_evaporation_candidates():
    """知识蒸发候选：stale>90天+0 inbound → 建议归档（Karpathy知识编译原则）"""
    all_files = all_md_files()
    file_set = set(all_files)
    inbound = defaultdict(set)
    for fpath in all_files:
        with open(fpath, 'r', encoding='utf-8') as fh:
            c = fh.read()
        for link in re.findall(r'\[\[([^\]]+)\]\]', c):
            for sub in ['', 'concepts', 'entities', 'comparisons', 'raw', 'raw/sources']:
                p = os.path.join(WIKI, sub, link + '.md')
                if p in file_set: inbound[p].add(fpath); break
    exempt = {os.path.join(WIKI, f) for f in
        ['index.md', 'log.md', 'SCHEMA.md', 'OBSIDIAN-GUIDE.md', 'SKILL.md', '知识进化看板.md', '自进化知识库指南.md']}
    candidates = []
    for fpath in all_files:
        if fpath in exempt: continue
        fm, _ = read_frontmatter(fpath)
        updated = fm.get('updated', '')
        if not updated: continue
        try:
            days = (NOW - datetime.strptime(updated, '%Y-%m-%d')).days
        except: continue
        if days > EVAPORATE_DAYS and fpath not in inbound:
            candidates.append((fpath, days))
    return candidates

def find_deprecated():
    """找标记了 superseded_by 的废弃页面"""
    deprecated = []
    for fpath in all_md_files():
        fm, _ = read_frontmatter(fpath)
        if fm.get('status') == 'deprecated' or fm.get('superseded_by'):
            deprecated.append((fpath, fm.get('superseded_by', 'N/A')))
    return deprecated

def find_merge_candidates():
    """找内容高度相似的页面 (基于标题归一化)"""
    groups = defaultdict(list)
    for fpath in all_md_files():
        fm, _ = read_frontmatter(fpath)
        title = fm.get('title', os.path.basename(fpath).replace('.md', ''))
        key = re.sub(r'\d{4}-\d{2}-\d{2}', '', title).strip().lower()
        key = re.sub(r'[\s\-_]+', '', key)
        key = re.sub(r'[^\w]', '', key)
        if len(key) > 3:
            groups[key].append((fpath, title))
    return {k: v for k, v in groups.items() if len(v) > 1}

def auto_merge_pages(primary_path: str, secondary_path: str) -> bool:
    """
    自动合并两个页面。
    primary: 保留的页面（内容完整）
    secondary: 被合并的页面（内容会追加到 primary，然后移入 archive）
    前提：secondary 已被标记 superseded_by 或明确是旧版
    返回: 是否成功
    """
    import hashlib
    try:
        # 读取两个文件
        fm_primary, content_primary = read_frontmatter(primary_path)
        fm_secondary, content_secondary = read_frontmatter(secondary_path)

        # 生成合并说明
        merge_note = (
            f"\n\n---\n"
            f"> 📦 内容合并自 `[[{os.path.basename(secondary_path).replace('.md','')}]]` "
            f"({datetime.now().strftime('%Y-%m-%d')})\n\n"
        )

        # 找 ## Related 节的位置
        lines_secondary = content_secondary.split('\n')
        related_idx = -1
        for i, line in enumerate(lines_secondary):
            if line.strip().startswith('## Related') or line.strip().startswith('## related'):
                related_idx = i
                break

        # 取正文部分（不要 Related）
        if related_idx > 0:
            body_secondary = '\n'.join(lines_secondary[:related_idx]).rstrip()
        else:
            body_secondary = content_secondary.rstrip()

        # 合并内容
        merged_content = content_primary.rstrip() + merge_note + body_secondary

        # 写入合并后的 primary
        with open(primary_path, 'w', encoding='utf-8') as f:
            f.write(merged_content)

        # 移动 secondary → archive/
        archive_dir = os.path.join(WIKI, 'archive', 'auto_merged')
        os.makedirs(archive_dir, exist_ok=True)
        archive_name = os.path.basename(secondary_path)
        archive_path = os.path.join(archive_dir, archive_name)

        # 如果已存在，加 hash 后缀
        if os.path.exists(archive_path):
            hash_suffix = hashlib.md5(secondary_path.encode()).hexdigest()[:6]
            archive_path = os.path.join(archive_dir, f"{archive_name.replace('.md','')}_{hash_suffix}.md")

        shutil.move(secondary_path, archive_path)

        # 写 redirect stub（避免断链）
        stub = f"""---
title: {os.path.basename(secondary_path).replace('.md','')}（已合并）
type: redirect
merged_into: {os.path.basename(primary_path).replace('.md','')}
status: merged
updated: {TODAY}
---

# 已合并

> 此页面已合并至 `[[{os.path.basename(primary_path).replace('.md','')}]]`。

"""
        with open(secondary_path + '.bak', 'w', encoding='utf-8') as f:
            f.write(stub)

        # 真的替换原文件为 stub
        import os as os_module
        os_module.remove(secondary_path)
        with open(secondary_path, 'w', encoding='utf-8') as f:
            f.write(stub)

        log_msg = f"✅ 自动合并: {os.path.basename(secondary_path)} → {os.path.basename(primary_path)} (保存至 {archive_path})"
        print(log_msg)
        write_log('auto_merge | 页面自动合并', [log_msg])
        return True

    except Exception as e:
        err = f"❌ 合并失败 {secondary_path}: {e}"
        print(err)
        write_log('auto_merge | 合并失败', [err])
        return False
    """找内容高度相似的页面 (基于标题归一化)"""
    groups = defaultdict(list)
    for fpath in all_md_files():
        fm, _ = read_frontmatter(fpath)
        title = fm.get('title', os.path.basename(fpath).replace('.md', ''))
        # 归一化: 去日期、去空格、去标点
        key = re.sub(r'\d{4}-\d{2}-\d{2}', '', title).strip().lower()
        key = re.sub(r'[\s\-_]+', '', key)
        key = re.sub(r'[^\w]', '', key)
        if len(key) > 3:  # 太短的不算
            groups[key].append((fpath, title))
    
    return {k: v for k, v in groups.items() if len(v) > 1}

def find_missing_backlinks():
    """找新页面缺少的反向链接"""
    all_files = all_md_files()
    file_set = set(all_files)
    
    # 收集所有 wikilinks
    outbound = {}
    for fpath in all_files:
        with open(fpath, 'r', encoding='utf-8') as f:
            content = f.read()
        outbound[fpath] = set(re.findall(r'\[\[([^\]]+)\]\]', content))
    
    # 收集 inbound
    inbound = defaultdict(set)
    for fpath in all_files:
        for link in outbound[fpath]:
            for subdir in ['', 'concepts', 'entities', 'comparisons', 'queries', 'diagnostics', 'raw', 'raw/sources']:
                p = os.path.join(WIKI, subdir, link + '.md')
                if p in file_set:
                    inbound[p].add(fpath)
                    break
    
    # 找孤立页面 (排除模板/根文件)
    exempt = {os.path.join(WIKI, 'index.md'), os.path.join(WIKI, 'log.md'), os.path.join(WIKI, 'SCHEMA.md')}
    exempt_dirs = {'templates'}
    
    orphans = []
    for fpath in all_files:
        if fpath in exempt:
            continue
        rel = relative_path(fpath)
        if rel.split(os.sep)[0] in exempt_dirs:
            continue
        if fpath not in inbound or len(inbound[fpath]) == 0:
            # 检查是否被 index.md 引用
            if os.path.join(WIKI, 'index.md') in inbound.get(fpath, set()):
                continue
            orphans.append(fpath)
    
    return orphans

def main(dry_run: bool = True):
    """
    dry_run=True: 只报告，不执行合并
    dry_run=False 时高置信自动合并已标记 superseded_by 的页面
    """

    mode_tag = "🔍 预演" if dry_run else "⚙️  执行"
    print(f"=== Wiki 月度收敛 ({TODAY}) [{mode_tag}] ===\n")
    report = []

    # 1. 死页面候选
    dead = find_stale_dead()
    report.append(f"### 死页面候选 (stale >{STALE_DEAD_DAYS}天 + 0引用, {len(dead)} 个)")
    for f in dead:
        report.append(f"  ⚠️ {relative_path(f)}")
    print(f"死页面候选: {len(dead)}")

    # 2. 知识蒸发候选
    evap = find_evaporation_candidates()
    report.append(f"### 知识蒸发候选 (stale >{EVAPORATE_DAYS}天+0引用, {len(evap)} 个)")
    for f, days in evap:
        report.append(f"  🌫️ {relative_path(f)} ({days}天无引用)")
    print(f"知识蒸发候选: {len(evap)}")

    # 3. 已废弃页面 → 高置信自动合并（仅 dry_run=False 时执行）
    deprecated = find_deprecated()
    report.append(f"\n### 已废弃/合并 ({len(deprecated)} 个)")
    auto_merged = 0
    auto_skipped = 0
    for secondary_path, supersedes in deprecated:
        fm_sec, _ = read_frontmatter(secondary_path)
        primary_name = supersedes if supersedes != 'N/A' else None

        # 找 primary 页面路径
        primary_path = None
        if primary_name:
            for sub in ['', 'concepts', 'entities', 'comparisons']:
                candidate = os.path.join(WIKI, sub, primary_name + '.md')
                if os.path.exists(candidate):
                    primary_path = candidate
                    break

        if not primary_path:
            report.append(f"  🗑️ {relative_path(secondary_path)} → superseded_by: {supersedes} ⚠️ 未找到目标页")
            auto_skipped += 1
            continue

        if dry_run:
            report.append(f"  🔗 {relative_path(secondary_path)} → {os.path.basename(primary_path)} 【预演：未执行】")
        else:
            ok = auto_merge_pages(primary_path, secondary_path)
            if ok:
                report.append(f"  ✅ {relative_path(secondary_path)} → {os.path.basename(primary_path)} 【已合并】")
                auto_merged += 1
            else:
                report.append(f"  ❌ {relative_path(secondary_path)} → {os.path.basename(primary_path)} 【合并失败】")
                auto_skipped += 1
    print(f"已废弃/自动合并: {auto_merged} 成功, {auto_skipped} 跳过")

    # 4. 合并候选（标题相似，仅报告，不自动执行）
    merge = find_merge_candidates()
    report.append(f"\n### 合并候选（标题相似, {len(merge)} 组）【需人工审批】")
    for key, pages in merge.items():
        names = [f"{relative_path(p)} ({t})" for p, t in pages]
        report.append(f"  🔗 '{key}': {' | '.join(names)}")
    print(f"合并候选: {len(merge)} 组")

    # 5. 缺失反向链接
    orphans = find_missing_backlinks()
    report.append(f"\n### 缺失反向链接 ({len(orphans)} 个)")
    for f in orphans[:20]:
        report.append(f"  {relative_path(f)}")
    if len(orphans) > 20:
        report.append(f"  ... 还有 {len(orphans)-20} 个")
    print(f"缺失反向链接: {len(orphans)}")

    # 写入 log
    action = "预演" if dry_run else "执行"
    write_log(f'converge | 月度知识收敛 [{action}]', [
        f'📊 收敛报告 [{mode_tag}]',
        '',
        *report,
        '',
        f'总计: 死页面 {len(dead)} / 知识蒸发 {len(evap)} / '
        f'自动合并 {auto_merged} / 跳过 {auto_skipped} / 合并候选 {len(merge)}组 / 缺反向链接 {len(orphans)}',
        '',
        '> ⚠️ 预演模式：只报告，不执行。dry_run=False 时才对已标记 superseded_by 的页面执行自动合并。',
    ])

    total = len(dead) + len(evap) + auto_merged + len(merge) + len(orphans)
    print(f"\n=== 完成 [{mode_tag}]。共 {total} 个问题，已写入 log.md ===")

    if dry_run:
        print("\n💡 提示：传入 --execute 参数可执行高置信自动合并")
    return total

def write_log(section, content_lines):
    entry = [f'\n## [{TODAY} {NOW.strftime("%H:%M")}] {section}']
    entry.extend(content_lines)
    entry.append('')
    with open(LOG, 'a', encoding='utf-8') as f:
        f.write('\n'.join(entry) + '\n')

if __name__ == '__main__':
    dry = True
    if '--execute' in sys.argv:
        dry = False
        sys.argv.remove('--execute')
    main(dry_run=dry)
