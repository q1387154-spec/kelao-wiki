#!/usr/bin/env python3
"""
对话纪要自动沉淀 + Wiki Ingest 一体化脚本

工作流程：
1. 扫描 raw/sources/ 下未 ingest 的对话纪要
2. 读取每个纪要，提取关键信息
3. 生成或更新 wiki 页面（entities/concepts/comparisons）
4. 更新 index.md
5. 追加 log.md
6. 标记已 ingest

用法：python wiki_auto_ingest.py [--dry-run] [--force]
  --dry-run 只扫描不写入
  --force    强制重新 ingester 所有未标记文件
"""
import os
import re
import json
import shutil
from datetime import datetime
from pathlib import Path

WIKI_DIR = Path(os.environ.get('WIKI_DIR', str(Path.home() / 'wiki')))
RAW_DIR = WIKI_DIR / "raw" / "sources"
INDEX_FILE = WIKI_DIR / "index.md"
LOG_FILE = WIKI_DIR / "log.md"
SCHEMA_FILE = WIKI_DIR / "SCHEMA.md"
LEARNINGS_DIR = Path.home() / ".learnings"   # 自进化 v2：扫 ERRORS.md
ERRORS_FILE = LEARNINGS_DIR / "ERRORS.md"    # post_tool_failure hook 写入
ERROR_THRESHOLD = 3                          # >3条同类错误→生成 wiki 页

def get_marked_files():
    """获取已标记 ingest 的文件（文件名 + .ingested）"""
    marked = set()
    if RAW_DIR.exists():
        for f in RAW_DIR.iterdir():
            if f.name.endswith('.ingested'):
                marked.add(f.name.replace('.ingested', ''))
    return marked

def get_pending_files():
    """获取待 ingest 的文件（raw/sources/ + raw/articles/）"""
    pending = []
    scan_dirs = [
        RAW_DIR,
        WIKI_DIR / "raw" / "articles",
    ]
    for scan_dir in scan_dirs:
        if not scan_dir.exists():
            continue
        for f in scan_dir.iterdir():
            if not f.name.endswith('.md'):
                continue
            base = f.name.replace('.ingested', '')
            if base.endswith('.ingested'):
                continue
            if base in ('SOUL_WIKI_SCHEMA.md',) or base.startswith('daily_summary'):
                # 旧的 raw/articles 跳过
                continue
            pending.append(f)
    return pending

def read_schema():
    """读取 SCHEMA.md 获取领域分类"""
    if not SCHEMA_FILE.exists():
        return {}
    content = SCHEMA_FILE.read_text(encoding='utf-8')
    
    domains = {}
    current_domain = None
    current_pages = []
    
    lines = content.split('\n')
    for line in lines:
        if line.startswith('### 投资') or line.startswith('### 政策') or line.startswith('### 健康') or line.startswith('### 系统'):
            if current_domain and current_pages:
                domains[current_domain] = current_pages
            domain_match = re.match(r'### (.+)', line)
            if domain_match:
                current_domain = domain_match.group(1)
                current_pages = []
        elif current_domain and line.startswith('||') and '|' in line:
            pages = re.findall(r'\[\[(.+?)\]\]', line)
            for p in pages:
                page_match = re.match(r'(\[\[.+?\]\])\s*—', p)
                if page_match:
                    current_pages.append(page_match.group(1))
    if current_domain and current_pages:
        domains[current_domain] = current_pages
    
    return domains

def classify_content(content):
    """根据内容关键词分类"""
    keywords = {
        'investment': ['股票', '持仓', '估值', 'PE', '护城河', '七星级', '三轨', '巴菲特', '段永平', '投资'],
        'policy': ['政策', '申报', '补贴', '资金', '发改委', '经信委', '低空经济', '物流'],
        'health': ['体重', 'BMI', '饮食', '运动', '中医', '荨麻疹', '方剂'],
        'system': ['Hermes', 'Cron', '配置', 'Gateway', 'Agent', 'Skill'],
        'research': ['论文', '报告', '分析', '研究', 'K线'],
        'ai': ['AI', 'LLM', '模型', '训练', '认知', '记忆', 'Agent', '架构', 'J-space', '注意力', 'K-V缓存', '工作空间'],
        'other': [],
    }
    
    scores = {}
    for domain, words in keywords.items():
        count = sum(1 for w in words if w in content)
        scores[domain] = count
    
    if max(scores.values()) == 0:
        return 'other'
    
    best = max(scores, key=scores.get)
    return best

def extract_summary(content, max_len=150):
    """从内容中提取摘要（跳过 frontmatter）"""
    lines = content.split('\n')
    summary_parts = []

    # 跳过 frontmatter
    in_fm = False
    fm_found = False
    for i, line in enumerate(lines[:50]):
        if line.strip() == '---':
            if not fm_found:
                in_fm = True
                fm_found = True
                continue
            else:
                # frontmatter 结束，跳过已处理行
                rest = lines[i+1:]
                lines = rest + lines[:i]
                break
        if in_fm:
            continue

    for line in lines[:50]:
        line = line.strip()
        # 跳过空行和标题
        if not line or line.startswith('#') or line.startswith('|') or line.startswith('---'):
            continue
        # 跳过 > 开头的引用
        if line.startswith('> '):
            summary_parts.append(line[2:])
            continue
        summary_parts.append(line)
        if len('\n'.join(summary_parts)) > max_len:
            break

    summary = '\n'.join(summary_parts)[:max_len]
    return summary

def extract_entities(content):
    """提取实体名——只从 frontmatter 提取，防止正文 title: 干扰"""
    entities = []
    lines = content.splitlines()
    in_fm = False
    fm_lines = []
    for line in lines:
        if line == "---":
            if not in_fm:
                in_fm = True
                continue
            else:
                break  # end of frontmatter
        if in_fm:
            fm_lines.append(line)
    for line in fm_lines:
        if line.startswith("title:"):
            entities.append(line[6:].strip())
            break
    return entities

def determine_page_type(content):
    """判断应该创建 entity/concept/comparison 页面"""
    # comparison 特征
    comparison_keywords = ['对比', '比较', 'vs', '对比维度', '方案', '优劣势']
    concept_keywords = ['方法论', '体系', '框架', '评分', '系统', '流程', '思维']
    entity_keywords = ['分析', '档案', '持仓', '个股', '公司', '人物']
    
    content_lower = content.lower()
    
    comp_count = sum(1 for kw in comparison_keywords if kw in content)
    conc_count = sum(1 for kw in concept_keywords if kw in content)
    ent_count = sum(1 for kw in entity_keywords if kw in content)
    
    if comp_count > conc_count and comp_count > ent_count:
        return 'comparison'
    elif conc_count > ent_count:
        return 'concept'
    else:
        return 'entity'

def aggregate_errors_from_learnings():
    """自进化 v2：扫 .learnings/ERRORS.md，聚合高频错误模式

    触发：wiki_auto_ingest cron 每日运行
    阈值：同一工具错误指纹出现 >= ERROR_THRESHOLD 次 → 生成 wiki 页
    返回：生成的 wiki 页路径列表
    """
    if not ERRORS_FILE.exists():
        return []

    text = ERRORS_FILE.read_text(encoding="utf-8")
    # 解析 ## [ERR-YYYYMMDD-HHMMSS] ToolName 条目
    # 时间戳含连字符（如 ERR-20260701-095715），`\d+` 只能吃日期部分
    # 用 `[\d-]+` 一次性匹配 YYYYMMDD-HHMMSS
    entries = re.findall(
        r"## \[ERR-([\d-]+)\] (\S+).*?(?=## \[ERR-|\Z)",
        text, re.DOTALL
    )

    # 按工具名统计
    tool_counts = {}
    for ts, tool in entries:
        tool_counts[tool] = tool_counts.get(tool, 0) + 1

    generated = []
    for tool, count in tool_counts.items():
        if count < ERROR_THRESHOLD:
            continue

        # 检查是否已生成过该页（避免重复）
        # v3.2 改：已存在则**追加计数**而非跳过（让 wiki 页保持新鲜）
        safe_tool = re.sub(r'[^\w\-]', '_', tool)
        target = WIKI_DIR / "concepts" / f"已知错误-{safe_tool}.md"
        if target.exists():
            existing = target.read_text(encoding="utf-8")
            # 更新计数
            import re as _re
            existing = _re.sub(
                r"累计 \d+ 条失败记录",
                f"累计 {count} 条失败记录",
                existing
            )
            # 更新 frontmatter updated
            today = datetime.now().strftime('%Y-%m-%d')
            existing = _re.sub(
                r"^updated: \d{4}-\d{2}-\d{2}",
                f"updated: {today}",
                existing,
                flags=_re.MULTILINE
            )
            target.write_text(existing, encoding="utf-8")
            generated.append(f"{target.relative_to(WIKI_DIR)}（更新）")
            print(f"  📝 更新已知错误页: {target.name} (现 {count} 条)")
            continue

        ts = datetime.now().strftime('%Y-%m-%d')
        body = f"""---
title: 已知错误 - {tool}
created: {ts}
updated: {ts}
type: concept
tags: [errors, auto-generated, self-evolution]
sources: [.learnings/ERRORS.md]
confidence: high
status: fresh
---

## 概述

工具 `{tool}` 在 .learnings/ERRORS.md 中累计 {count} 条失败记录（阈值 {ERROR_THRESHOLD}）。

## 触发条件

由 `post_tool_failure` hook 自动捕获，详见 `wiki_auto_ingest.py: aggregate_errors_from_learnings()`。

## 处置建议

- 检查该工具的配置/调用方式
- 如属已知错误模式，更新对应 skill 或 CLAUDE.md
- 修复后跑 `wiki_auto_ingest.py` 重新评估阈值

## 原始错误记录

见 `~/.learnings/ERRORS.md`
"""
        target.write_text(body, encoding="utf-8")
        generated.append(str(target.relative_to(WIKI_DIR)))
        print(f"  ✅ 生成已知错误页: {target.name} ({count}条)")

    return generated




def backfill_backlinks(new_page_path: Path, title: str):
    """
    反向链接补全：新页面创建后，扫描所有其他页面，
    把引用新页面的 wikilink 追加到新页面的 Related 节。
    实现 Karpathy 的"双向链接"原则。
    """
    if not new_page_path.exists(): return
    new_content = new_page_path.read_text(encoding="utf-8")
    slug = new_page_path.stem
    backlinks = []
    for p in WIKI_DIR.rglob("*.md"):
        if p.parent == new_page_path.parent and p.stem == slug: continue
        if "archive" in str(p): continue
        try: c = p.read_text(encoding="utf-8")
        except: continue
        for pat in [f"[[{title}]]", f"[[{slug}]]"]:
            if pat in c:
                heading = ""
                for line in c.splitlines():
                    if line.startswith("# "):
                        heading = line[2:].strip(); break
                backlinks.append((p, heading or p.stem)); break
    if not backlinks: return
    lines = ["", "---", "", "## Related"]
    for p, heading in backlinks:
        rp = p.relative_to(WIKI_DIR)
        lines.append(f"- [[{rp.parent.name}/{p.stem}]]")
    new_text = new_content + nl.join(lines) + nl
    if "## Related" not in new_content:
        new_page_path.write_text(new_text, encoding="utf-8")

def create_wiki_page(title, content_type, domain, summary, source_file, tags, raw_content):
    """创建 wiki 页面"""
    ts = datetime.now().strftime('%Y-%m-%d')

    frontmatter = f"---\ntitle: {title}\ncreated: {ts}\nupdated: {ts}\ntype: {content_type}\ntags: [{tags}]\nsources: [{source_file}]\n---\n"

    body = f"## 来源\n- {source_file}\n\n## 摘要\n{summary}\n\n## 原始内容\n\n{raw_content}"

    return frontmatter + body

def update_index(domain, title, page_type, page_path, summary):
    """更新 index.md，追加到对应领域"""
    if not INDEX_FILE.exists():
        return
    
    content = INDEX_FILE.read_text(encoding='utf-8')
    
    # 在对应领域区域追加
    # 找"### 投资" / "### 政策" 等区域
    domain_patterns = {
        'investment': '### 投资',
        'policy': '### 政策',
        'health': '### 健康',
        'system': '### 系统',
    }
    
    target_pattern = domain_patterns.get(domain, '### 投资')
    target_lines = content.split('\n')
    
    insert_idx = -1
    for i, line in enumerate(target_lines):
        if line.strip() == target_pattern:
            # 找到下一个分隔线或另一个 ### 标题
            for j in range(i + 1, len(target_lines)):
                if target_lines[j].strip() == '---' or (target_lines[j].strip().startswith('### ') and j > i + 1):
                    insert_idx = j
                    break
            else:
                insert_idx = len(target_lines)
            break
    
    if insert_idx == -1:
        insert_idx = len(target_lines)
    
    page_ref = f"[[{page_path}]]"
    insert_line = f"| {page_ref} | {page_type} | {summary} |"
    
    target_lines.insert(insert_idx, insert_line)
    
    new_content = '\n'.join(target_lines)
    
    # 更新页面数
    new_content = re.sub(
        r'(Last updated: )\d{4}-\d{2}-\d{2} \| Total pages: \d+',
        lambda m: f"{m.group(1)}{datetime.now().strftime('%Y-%m-%d')} | Total pages: {m.group(0).split(': ')[1].rsplit(' ', 1)[0]}",
        new_content, count=1
    )
    
    INDEX_FILE.write_text(new_content, encoding='utf-8')

def append_log(action, title, details):
    """追加到 log.md"""
    ts = datetime.now().strftime('%Y-%m-%d %H:%M')
    lines = [f"\n## [{ts}] {action} | {title}", f"- {details}", ""]
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write('\n'.join(lines))

def main():
    import sys
    
    dry_run = '--dry-run' in sys.argv
    force = '--force' in sys.argv
    
    marked = get_marked_files()
    pending = get_pending_files()

    if force:
        # 重新处理所有 markdown 文件
        pending = [f for f in RAW_DIR.iterdir() if f.name.endswith('.md') and not f.name.endswith('.ingested')]

    print(f"扫描到 {len(pending)} 个待 ingest 文件")

    # 自进化 v2：先扫 .learnings/ERRORS.md 聚合高频错误模式
    if not dry_run:
        error_pages = aggregate_errors_from_learnings()
        if error_pages:
            print(f"✅ 自进化: 生成 {len(error_pages)} 个错误聚合页")

    if not pending:
        print("暂无待 ingest 文件")
        if not dry_run:
            append_log('ingest', '自动 ingester', '无待处理文件')
        return
    
    created = 0
    updated = 0
    skipped = 0
    
    for src_file in pending:
        try:
            content = src_file.read_text(encoding='utf-8')
        except:
            print(f"  跳过 {src_file.name}（读不到）")
            skipped += 1
            continue
        
        # 分类
        domain = classify_content(content)
        summary = extract_summary(content)
        page_type = determine_page_type(content)
        _titles = extract_entities(content)
        title = _titles[0] if _titles else None
        
        # 从文件名提取 slug（始终需要，用于路径）（始终需要，用于路径）
        fname = src_file.name.replace('.md', '')
        
        # 从文件名提取标题（如果没有 frontmatter）
        if not title:
            title = fname.replace('-', ' ').replace('_', ' ')
        
        # 确定页面路径
        if page_type == 'entity':
            # 实体页
            page_path = f"entities/{fname.replace(' ', '-')}.md"
        elif page_type == 'comparison':
            page_path = f"comparisons/{fname.replace(' ', '-')}.md"
        else:
            # concept
            page_path = f"concepts/{fname.replace(' ', '-')}.md"
        
        if dry_run:
            print(f"  [dry-run] {src_file.name} → {page_path}（{domain}/{page_type}）")
            created += 1
            continue
        
        # 写入 wiki 页面
        full_path = WIKI_DIR / page_path
        tags = domain
        wiki_content = create_wiki_page(title, page_type, domain, summary, src_file.name, tags, content)
        
        # 检查是否已有页面（对比摘要相似度）
        if full_path.exists():
            try:
                existing = full_path.read_text(encoding='utf-8')
                # 简单判断：如果已有页面，追加到末尾
                new_content = existing + "\n\n---\n\n## 新更新 (ingest " + datetime.now().strftime('%Y-%m-%d') + ")\n\n" + wiki_content
                full_path.write_text(new_content, encoding='utf-8')
                updated += 1
                print(f"  更新: {page_path}")
            except:
                full_path.write_text(wiki_content, encoding='utf-8')
                created += 1
                print(f"  新建: {page_path}")
        else:
            full_path.write_text(wiki_content, encoding='utf-8')
            created += 1
            print(f"  新建: {page_path}")

        # 反向链接补全（Karpathy 双向链接）
        backfill_backlinks(full_path, title)

        # 更新 index
        update_index(domain, title, page_type, page_path, summary)
        
        # 标记已 ingest
        marked_file = src_file.with_suffix(src_file.suffix + '.ingested')
        src_file.rename(marked_file)
        
        # 记录 log
        append_log('ingest', title, f"新建{page_type}页 → {page_path}（{domain}）")
    
    # 完成记录
    append_log('system', '自动 ingester', f"新建 {created} 页，更新 {updated} 页，跳过 {skipped} 个文件")
    
    print(f"\n完成：新建 {created} 页，更新 {updated} 页，跳过 {skipped}")

if __name__ == '__main__':
    main()
