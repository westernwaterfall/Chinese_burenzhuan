# -*- coding: utf-8 -*-
"""《中国历代卜人传》开源数据库构建脚本
从 source/全书.md 与 book/ 整理本 PDF 生成 SQLite、CSV/JSON 与检索网页数据。
运行：python build_database.py
依赖：pymupdf, opencc-python-reimplemented
"""
from __future__ import annotations
import csv, io, json, re, sqlite3, sys, time
from collections import Counter, defaultdict
from pathlib import Path
import fitz
from opencc import OpenCC
from locality_overrides import LOCALITY_OVERRIDES, EXTRA_COUNTY_ALIASES

BASE = Path(__file__).resolve().parents[1]
MD_PATH = BASE / 'source' / '全书.md'
PDF_PATH = BASE / 'book' / '中国历代卜人传_简体横排_西川斋校对_2026-12-18.pdf'
DATA_DIR = BASE / 'data'
PDF_OFFSET = 48  # 物理页 = 书页 + 48（整理本封面、校对记录、目录等前置页共 48 页）

S2T = OpenCC('s2t')
T2S = OpenCC('t2s')

tag_s = re.compile(r'⟦s:([^⟧]+)⟧')
token_re = re.compile(r'⟦([dn]):([^⟧]+)⟧')
title_re = re.compile(r'《([^》]+)》')


def norm_ws(s):
    return re.sub(r'\s+', '', s or '')


def clean_marker_text(s):
    # remove d tags, unwrap n tags preserving names, s tags preserving citation text
    s = re.sub(r'⟦d:[^⟧]*⟧', '', s)
    s = re.sub(r'⟦n:([^⟧]+)⟧', r'\1', s)
    s = re.sub(r'⟦s:([^⟧]+)⟧', r'\1', s)
    return s.strip()


# ---------------------------------------------------------------------------
# 1. Parse markdown
# ---------------------------------------------------------------------------
md = io.open(MD_PATH, encoding='utf-8').read().splitlines()

# bibliography
bib = []
inbib = False
for i, l in enumerate(md, 1):
    if l.startswith('# 征引书目'):
        inbib = True
        continue
    if inbib and l.startswith('#'):
        break
    if inbib:
        bib += title_re.findall(l)

bib_unique = []
for t in bib:
    if t not in bib_unique:
        bib_unique.append(t)

mode = 'front'
volume = volume_no = province = county = category = heading3 = ''
table_province = table_county = ''
records = []       # biography markers + table rows
passages = []      # one passage per marker line (shared by all markers on that line)
locations = []     # h3 geographic sections in body
orphan_citations = []
loc_by_key = {}
cur_pid = None
cur_loc = None
intro_locked = False
last_dynasty = ''
COUNTY_RENAME = {'江苏县': '江宁县'}
# pre-register h3 locations map after parse; we'll append when seen

for idx, l in enumerate(md, 1):
    s = l.strip()
    if s.startswith('# 中国历代卜人表'):
        mode = 'table'; volume = '中国历代卜人表'; volume_no = ''
        province = county = category = heading3 = ''; table_province = table_county = ''
        cur_pid = None; cur_loc = None; continue
    if s.startswith('# 后跋'):
        mode = 'after'; cur_pid = None; cur_loc = None; continue
    if s.startswith('# '):
        title = s[2:].strip(); volume = title; volume_no = ''
        province = county = category = heading3 = ''; cur_pid = None; cur_loc = None
        if title == '卷首':
            mode = 'body'; category = '卷首'
        elif title.startswith('卷'):
            mode = 'body'; category = '列传'
            m = re.match(r'^卷([一二三四五六七八九十]+)\s*(.*)$', title)
            if m:
                volume_no = m.group(1)
                rest = m.group(2)
                if '列女' in rest:
                    category = '列女'
                elif '方外' in rest:
                    category = '方外'
                else:
                    p = re.sub(r'（附.*?）', '', rest).strip()
                    p = re.sub(r'(省|市)[一二三四五六七八九十]+$', r'\1', p)
                    province = p
        else:
            mode = 'front'
        continue
    if s.startswith('## '):
        h = s[3:].strip(); cur_pid = None; cur_loc = None
        if mode == 'table':
            table_province = h; table_county = ''
        elif s.startswith('## 附录'):
            category = '附录'; province = county = heading3 = ''
        elif s.startswith('## 补遗'):
            category = '补遗'; province = county = heading3 = ''
        elif h.endswith('省') or h.endswith('市'):
            province = h; county = heading3 = ''
        continue
    if s.startswith('### '):
        h = s[4:].strip(); cur_pid = None; intro_locked = False
        if mode == 'table':
            continue
        heading3 = h
        cur_loc = None
        if category == '卷首':
            county = ''
        elif h == '列女':
            category = '列女'; county = ''
        elif h in ('东洋', '西洋'):
            category = '附录·' + h; county = ''
        elif category in ('附录', '补遗'):
            county = ''
        elif province and re.search(r'(县|厅|州|市|卫|府|井)$', h):
            county = COUNTY_RENAME.get(h, h)
            cur_loc = dict(province=province, name=county, heading_line=idx, intro_parts=[], category=category, aliases=[])
            locations.append(cur_loc)
        else:
            county = ''
        continue
    if s.startswith('#### '):
        h = s[5:].strip(); cur_pid = None; cur_loc = None
        if mode == 'table':
            table_county = h
        continue
    if mode == 'table':
        if not s.startswith('|'):
            continue
        cells = [c.strip() for c in s.strip('|').split('|')]
        if len(cells) != 5:
            continue
        if cells[0] == '朝代' or cells[0].startswith('---') or set(cells[0]) <= set('-: '):
            continue
        records.append(dict(
            kind='table', name=cells[1], dynasty=cells[0], volume='中国历代卜人表', volume_no='',
            province=table_province, county=table_county, category='卷末表', heading3='',
            entry_type='表录', line=idx, passage_id=None,
            official=cells[2], specialty_raw=cells[3], citation_table=cells[4],
        ))
        continue
    if mode != 'body':
        continue
    if not s:
        continue
    cites = tag_s.findall(s)
    rest = tag_s.sub('', s).strip()
    tokens = list(token_re.finditer(rest))
    n_tokens = [(m.start(), m.group(2).strip()) for m in tokens if m.group(1) == 'n']

    if n_tokens:
        first_tok_pos = tokens[0].start()
        prefix = clean_marker_text(rest[:first_tok_pos]).strip()
        # 同一段中只作人名标引、而非独立传记条目的行（如孔子传内《汉书·儒林传》易学传承一段）
        if len(n_tokens) > 1 and first_tok_pos > 0 and cur_pid is not None:
            line_clean = clean_marker_text(rest).strip()
            if cites:
                passages[cur_pid - 1]['citations'].extend([c.strip() for c in cites])
            if line_clean:
                passages[cur_pid - 1]['paras'].append(line_clean)
            curdyn = last_dynasty
            occ = defaultdict(int)
            for m in tokens:
                typ, val = m.group(1), m.group(2).strip()
                if typ == 'd':
                    curdyn = val
                    last_dynasty = val
                else:
                    # 定位该名字在本行第 n 次出现，截取上下文
                    base = 0
                    for _ in range(occ[val] + 1):
                        pos = line_clean.find(val, base)
                        if pos < 0:
                            pos = line_clean.find(val)
                            break
                        base = pos + len(val)
                    occ[val] += 1
                    if pos < 0:
                        pos = 0
                    ctx = line_clean[max(0, pos - 58): pos + len(val) + 95].strip()
                    records.append(dict(
                        kind='mention', name=val, dynasty=curdyn, volume=volume, volume_no=volume_no,
                        province=province, county=county, category=category, heading3=heading3,
                        entry_type='文内提及', line=idx, passage_id=cur_pid,
                        token_pos=m.start(), context=ctx or line_clean[:160],
                    ))
            intro_locked = True
            if cur_loc is not None:
                cur_loc = None
            continue
        # 独立传记条目：前缀若为上一段正文或县邑小序，归回原处；新段落从第一个标记开始
        if prefix:
            if cur_pid is not None:
                passages[cur_pid - 1]['paras'].append(prefix)
            elif cur_loc is not None and not intro_locked:
                cur_loc['intro_parts'].append(prefix)
        entry_rest = rest[first_tok_pos:]
        token_positions = [(m.start() - first_tok_pos, m.group(1), m.group(2).strip()) for m in tokens]
        n_count = sum(1 for _, typ, _ in token_positions if typ == 'n')
        line_text = clean_marker_text(entry_rest).strip()
        pid = len(passages) + 1
        passages.append(dict(id=pid, text=None, paras=[], citations=[], line=idx,
                             volume=volume, volume_no=volume_no, province=province,
                             county=county, category=category, heading3=heading3))
        cur_pid = pid
        if cites:
            passages[pid - 1]['citations'].extend([c.strip() for c in cites])
        curdyn = last_dynasty
        for pos, typ, val in token_positions:
            if typ == 'd':
                curdyn = val
                last_dynasty = val
            else:
                et = '合传/附见' if n_count > 1 else '本传'
                if heading3 == val:
                    et = '本传'
                records.append(dict(
                    kind='bio', name=val, dynasty=curdyn, volume=volume, volume_no=volume_no,
                    province=province, county=county, category=category, heading3=heading3,
                    entry_type=et, line=idx, passage_id=pid, token_pos=pos,
                ))
        if entry_rest:
            passages[pid - 1]['paras'].append(line_text)
        intro_locked = True
        if cur_loc is not None:
            cur_loc = None
    else:
        if cur_pid is not None:
            if cites:
                passages[cur_pid - 1]['citations'].extend([c.strip() for c in cites])
            if rest:
                passages[cur_pid - 1]['paras'].append(clean_marker_text(rest).strip())
        else:
            if cites:
                orphan_citations.extend(dict(raw=c.strip(), line=idx) for c in cites)
            if rest and cur_loc is not None and not intro_locked:
                t = clean_marker_text(rest).strip()
                if t:
                    cur_loc['intro_parts'].append(t)

# assign stable ids by source order (bio / mention / table)
kind_order = {'bio': 0, 'mention': 1, 'table': 2}
all_records = sorted(records, key=lambda x: (x['line'], kind_order[x['kind']], x.get('token_pos', 0)))
bio_seq = mention_seq = table_seq = 0
for i, r in enumerate(all_records, 1):
    r['id'] = i
    if r['kind'] == 'bio':
        bio_seq += 1
        r['uid'] = 'B%04d' % bio_seq
        r['source_type'] = '正文'
    elif r['kind'] == 'mention':
        mention_seq += 1
        r['uid'] = 'M%04d' % mention_seq
        r['source_type'] = '正文提及'
    else:
        table_seq += 1
        r['uid'] = 'T%04d' % table_seq
        r['source_type'] = '卷末表'

# finalized passages text
for p in passages:
    p['text'] = '\n\n'.join(x for x in p['paras'] if x and x.strip())

entry_records = [r for r in records if r['kind'] == 'bio']
mention_records = [r for r in records if r['kind'] == 'mention']
table_records = [r for r in records if r['kind'] == 'table']
bio_records = entry_records + mention_records  # 所有正文人名标引（含文内提及）
assert len(entry_records) == 2636, len(entry_records)
assert len(mention_records) == 24, len(mention_records)
assert len(table_records) == 783, len(table_records)
assert len(passages) == 2619, len(passages)

# attach passage text/citations to independent biography records
for p in passages:
    p['text'] = p['text'].strip()
for r in entry_records:
    p = passages[r['passage_id'] - 1]
    r['bio_text'] = p['text']
    r['citations'] = p['citations']
    r['citation_text'] = '\n'.join(p['citations'])
for r in mention_records:
    r['bio_text'] = r.get('context', '')
    r['citations'] = []
    r['citation_text'] = ''

# ---------------------------------------------------------------------------
# 2. Page mapping (PDF physical page)
# ---------------------------------------------------------------------------
pdf = fitz.open(PDF_PATH)
pages_norm = [norm_ws(pdf[i].get_text()) for i in range(pdf.page_count)]
assert pdf.page_count == 1487, pdf.page_count


def find_page_in_order(items, start_page, snippet_fn, name_fn):
    """Sequentially map each item to PDF physical page (1-based)."""
    cur = start_page
    out, weak = [], []
    for it in items:
        sn = snippet_fn(it) or ''
        nm = name_fn(it) or ''
        found, strong = None, False
        for q in range(cur, min(len(pages_norm), cur + 8)):
            if sn and sn in pages_norm[q]:
                found, strong = q, True
                break
        if found is None and nm:
            for q in range(cur, min(len(pages_norm), cur + 8)):
                if nm in pages_norm[q]:
                    found = q
                    break
        if found is None:
            for q in range(cur, len(pages_norm)):
                if (sn and sn in pages_norm[q]) or (nm and nm in pages_norm[q]):
                    found = q
                    break
        if found is None:
            found = cur
            weak.append((it.get('id') or it.get('name'), sn[:20]))
        cur = found
        out.append(found + 1)
        if not strong:
            weak.append((it.get('id') or it.get('name'), sn[:20]))
    return out, weak


# 2a. passages in order
p1 = [0] + [p['id'] for p in passages]
# find first record per passage for fallback name
first_rec_by_pid = {}
for r in entry_records:
    first_rec_by_pid.setdefault(r['passage_id'], r)
passage_pages, p_weak = find_page_in_order(
    passages, 87,
    lambda p: norm_ws(p['text'])[:22],
    lambda p: norm_ws(first_rec_by_pid[p['id']]['name']),
)
passages_by_id = {p['id']: p for p in passages}
for p, pg in zip(passages, passage_pages):
    p['page_physical'] = pg
    p['page_printed'] = pg - PDF_OFFSET
for r in entry_records:
    p = passages_by_id[r['passage_id']]
    r['page_physical'] = p['page_physical']
    r['page_printed'] = p['page_physical'] - PDF_OFFSET

# 2a-bis. 文内提及：按上下文/姓名顺序在所属篇章起始页之后的页面中定位
mention_by_passage = defaultdict(list)
for r in mention_records:
    mention_by_passage[r['passage_id']].append(r)
for pid, mrs in mention_by_passage.items():
    start = passages_by_id[pid]['page_physical']
    cursor = start - 1
    for r in sorted(mrs, key=lambda x: x.get('token_pos', 0)):
        ctx = norm_ws(r.get('bio_text', ''))
        core = norm_ws(r['name'])
        found = None
        if ctx and ctx in pages_norm[cursor]:
            found = cursor
        if found is None and ctx:
            pos = ctx.find(core)
            cands = []
            if pos >= 0:
                for s in range(max(0, pos - 10), pos + 1):
                    for L in (26, 20, 14, 10, 8):
                        sub = ctx[s:s + L]
                        if sub and core in sub:
                            cands.append(sub)
            for q in range(cursor, min(len(pages_norm), cursor + 40)):
                if any(sub in pages_norm[q] for sub in cands):
                    found = q
                    break
        if found is None:
            for q in range(cursor, min(len(pages_norm), cursor + 40)):
                if core in pages_norm[q]:
                    found = q
                    break
        if found is None:
            found = start - 1
        cursor = found
        r['page_physical'] = found + 1
        r['page_printed'] = r['page_physical'] - PDF_OFFSET

# 2b. table rows
table_pages, t_weak = find_page_in_order(
    table_records, 1416,
    lambda r: norm_ws(r['dynasty'] + r['name']),
    lambda r: norm_ws(r['name']),
)
for r, pg in zip(table_records, table_pages):
    r['page_physical'] = pg
    r['page_printed'] = pg - PDF_OFFSET

# 2b-bis. 非省县章节人物地域归位（卷首、列女、方外、补遗、附录）
# 原书这些章节不以省县标题分卷；按 source/locality_overrides.py 逐条补全。
for r in all_records:
    if r.get('uid') in LOCALITY_OVERRIDES:
        prov, county = LOCALITY_OVERRIDES[r['uid']]
        r['province'] = prov
        r['county'] = county
    r['province'] = (r.get('province') or '').strip()
    r['county'] = (r.get('county') or '').strip()

# 同步补全这些人物所在篇章的省县字段（篇章索引不再出现空地域）
_passage_loc = {}
for r in all_records:
    if r.get('passage_id') and r.get('province') and r['passage_id'] not in _passage_loc:
        _passage_loc[r['passage_id']] = (r['province'], r['county'])
for p in passages:
    if p['id'] in _passage_loc and not p.get('province'):
        p['province'], p['county'] = _passage_loc[p['id']]

# 2c. location pages: use first record page near location, verify heading text
loc_page_by_key = {}
records_by_loc = defaultdict(list)
for r in records:
    if r.get('province') and r.get('county'):
        records_by_loc[(r['province'], r['county'])].append(r)

for loc in locations:
    key = (loc['province'], loc['name'])
    loc['intro'] = '\n\n'.join(loc['intro_parts']).strip()
    loc['intro_parts'] = []
    rs = records_by_loc.get(key, [])
    if rs:
        minp = min(r['page_physical'] for r in rs)
        nm = norm_ws(loc['name'])
        found = None
        for q in range(max(86, minp - 3), min(len(pages_norm), minp + 1)):
            if nm in pages_norm[q]:
                found = q + 1
                break
        loc['page_physical'] = found or minp
    else:
        loc['page_physical'] = None
    loc_page_by_key[key] = loc['page_physical']

# fallback for locations without page: search PDF globally
for loc in locations:
    if not loc.get('page_physical'):
        nm = norm_ws(loc['name'])
        hit = next((q + 1 for q in range(len(pages_norm)) if nm in pages_norm[q]), None)
        loc['page_physical'] = hit
    loc['page_printed'] = (loc['page_physical'] - PDF_OFFSET) if loc.get('page_physical') else None

# any table-only county missing from body locations -> add synthetic location
loc_keys = {(l['province'], l['name']) for l in locations}
for r in table_records:
    key = (r['province'], r['county'])
    if r['province'] and r['county'] and key not in loc_keys:
        # page = first table row page in this county; 若县名标题实际印在前一页，则取含县名的表页
        pg = min(x['page_physical'] for x in table_records if x['province'] == r['province'] and x['county'] == r['county'])
        nm = norm_ws(r['county'])
        hit = next((q + 1 for q in range(1418, min(len(pages_norm), 1487)) if nm in pages_norm[q]), None)
        if hit:
            pg = hit
        loc = dict(province=r['province'], name=r['county'], heading_line=0, intro='', category='卷末表',
                   page_physical=pg, page_printed=pg - PDF_OFFSET, aliases=[])
        locations.append(loc)
        loc_keys.add(key)

# 归位人物所在县若原书正文/卷末表均未立县目（如随县、北川县、江山县），补建地理条目
for r in all_records:
    if not (r.get('province') and r.get('county')):
        continue
    key = (r['province'], r['county'])
    if key in loc_keys:
        continue
    pages = [x['page_physical'] for x in all_records
             if (x.get('province'), x.get('county')) == key and x.get('page_physical')]
    pg = min(pages) if pages else 1
    nm = norm_ws(r['county'])
    hit = next((q + 1 for q in range(max(0, pg - 4), min(len(pages_norm), pg)) if nm in pages_norm[q]), None)
    pg = hit or pg
    loc = dict(province=r['province'], name=r['county'], heading_line=0, intro='', category='辑录',
               page_physical=pg, page_printed=pg - PDF_OFFSET, aliases=[])
    locations.append(loc)
    loc_keys.add(key)

# ---------------------------------------------------------------------------
# 3. Works / bibliography
# ---------------------------------------------------------------------------

def classify_work(t):
    t = t.strip()
    if re.search(r'(通志|府志|县志|州志|厅志|市志|区志|一统志|图志|山志|寺志|庙志|图经|乡志|县乘)$', t):
        return '方志'
    if t in {'易经','书经','诗经','礼记','春秋','左传','公羊传','谷梁传','论语','孟子','尔雅','说文解字'}:
        return '经部'
    if re.search(r'(史记|汉书|后汉书|三国志|晋书|宋书|南齐书|梁书|陈书|魏书|北齐书|周书|隋书|南史|北史|唐书|旧唐书|五代史|旧五代史|宋史|辽史|金史|元史|明史|清史稿|通鉴|战国策|国语|路史|竹书纪年|资治通鉴)$', t):
        return '正史、史书'
    if re.search(r'(图书集成|艺术典|博物志|永乐大典|通典|通考|文献通考|会典|通志堂|四库全书|类聚|御览|太平御览|册府元龟|玉海)', t):
        return '类书、政书'
    if re.search(r'(四库|提要|总目|书目|经籍志|艺文志|藏书志|读书志|絮录|题跋)', t):
        return '书目、提要'
    if re.search(r'(易|卜|筮|相|命|葬|地理|青乌|堪舆|风水|星|历|占|择|六壬|奇门|太乙|遁甲|五行|阴阳|滴天髓|三命|玉尺|洪范|术数|河洛|卦|爻|神相|麻衣|柳庄|水镜|冰鉴|星平|星命|禄命|玄微|玄机|法窍|指南|指迷|真诠|阐微|约言|秘旨|赋|诀)', t):
        return '术数、易学'
    if re.search(r'(诗|词|赋选|文集|集|文稿|文钞|文编|遗稿|遗集|文录|诗钞|诗存|诗话|词话|轩稿|堂集|斋集|楼集|居集)', t):
        return '文集、诗文'
    if re.search(r'(记|录|说|谈|话|笔|随笔|杂|丛|编|志|传|谱|闻见|识小|札|日记|游记)', t):
        return '笔记、杂著'
    return '其他'


works = []
work_key_to_id = {}  # normalized title exact
for i, t in enumerate(bib_unique, 1):
    w = dict(id=i, title=t, title_trad=S2T.convert(t),
             category=classify_work(t), in_bibliography=1,
             bibliography_order=i, aliases=[], bio_mentions=0,
             table_mentions=0, person_ids=set(), table_person_ids=set())
    works.append(w)
    work_key_to_id[t] = i

bib_sorted = sorted([(len(norm_ws(t)), t.strip(), i + 1) for i, t in enumerate(bib_unique)], reverse=True)


def match_existing_work(title):
    title = title.strip()
    if title in work_key_to_id:
        return work_key_to_id[title], 'exact'
    # 篇卷标注：如《宋史·道学传》归入《宋史》，《图书集成·艺术典》归入《艺术典》
    if '·' in title:
        for part in [x.strip() for x in title.split('·') if x.strip()]:
            if part in work_key_to_id:
                return work_key_to_id[part], 'exact'
    nt = norm_ws(title)
    for _, bt, wid in bib_sorted:
        nbt = norm_ws(bt)
        # 只允许“版本前缀 + 完整书名”（如 光绪浙江通志 -> 浙江通志）；
        # 不再做“后汉书 -> 汉书”式反向截短，避免把《汉书》误并入《后汉书》或把各类县志并入《县志》。
        if len(nbt) >= 4 and nt.endswith(nbt):
            return wid, 'suffix'
    return None, None


def get_work_for_title(title):
    title = title.strip()
    if not title:
        return None, None
    wid, mtype = match_existing_work(title)
    if wid:
        w = works[wid - 1]
        if title != w['title'] and title not in w['aliases']:
            w['aliases'].append(title)
        return wid, mtype
    if title in work_key_to_id:
        return work_key_to_id[title], 'exact'
    wid = len(works) + 1
    w = dict(id=wid, title=title, title_trad=S2T.convert(title),
             category='正文引书（未入原书目）', in_bibliography=0,
             bibliography_order=None, aliases=[], bio_mentions=0,
             table_mentions=0, person_ids=set(), table_person_ids=set())
    works.append(w)
    work_key_to_id[title] = wid
    return wid, 'added'


# citations & citation_works
citation_rows = []
citation_work_rows = []
cid = 0
for p in passages:
    pid = p['id']
    linked_person_ids = [r['id'] for r in bio_records if r['passage_id'] == pid] if False else None
    for raw in p['citations']:
        cid += 1
        titles = [t.strip() for t in title_re.findall(raw) if t.strip()]
        citation_rows.append(dict(id=cid, passage_id=pid, line=p['line'], raw_text=raw,
                                  page_physical=p['page_physical'], parsed_titles=titles))
        for t in titles:
            wid, mtype = get_work_for_title(t)
            if wid:
                citation_work_rows.append(dict(citation_id=cid, work_id=wid, title_raw=t, match_type=mtype))
                w = works[wid - 1]
                w['bio_mentions'] += 1
for oc in orphan_citations:
    cid += 1
    titles = [t.strip() for t in title_re.findall(oc['raw']) if t.strip()]
    citation_rows.append(dict(id=cid, passage_id=None, line=oc['line'], raw_text=oc['raw'],
                              page_physical=None, parsed_titles=titles))
    for t in titles:
        wid, mtype = get_work_for_title(t)
        if wid:
            citation_work_rows.append(dict(citation_id=cid, work_id=wid, title_raw=t, match_type=mtype))
            works[wid - 1]['bio_mentions'] += 1

# map citation -> passage -> persons
citation_rows_by_passage = defaultdict(list)
for c in citation_rows:
    if c['passage_id']:
        citation_rows_by_passage[c['passage_id']].append(c)

# table citation -> works by substring
table_work_rows = []
for r in table_records:
    raw = r.get('citation_table', '')
    if not raw:
        continue
    nr = norm_ws(raw)
    matched = []
    for _, bt, wid in bib_sorted:
        nbt = norm_ws(bt)
        if len(nbt) >= 3 and nbt in nr:
            matched.append((wid, bt))
            break  # longest first; one primary match per table cell
    for wid, t in matched:
        table_work_rows.append(dict(person_id=r['id'], work_id=wid, title_raw=t))
        works[wid - 1]['table_mentions'] += 1

# ---------------------------------------------------------------------------
# 4. 原文术数标签（仅卷末《中国历代卜人表》「擅长术数」栏）
#    正文与文内提及不另作机器提取、不擅自归类。
# ---------------------------------------------------------------------------
def table_specialty_terms(raw):
    terms = [x.strip() for x in re.split(r'[、，,；;/\s]+', raw) if x.strip() and x.strip() not in ('—', '-')]
    return terms


# ---------------------------------------------------------------------------
# 5. Build unified persons
# ---------------------------------------------------------------------------
all_records = sorted(records, key=lambda x: (x['line'], 0 if x['kind'] == 'bio' else 1))

# fix special names/counties & aliases
COUNTY_ALIASES = {
    '江苏县': ['江宁县', '南京', '南京市', '江宁区'],
    '江宁县': ['南京', '南京市', '江宁区', '江苏县'],
    '上元县': ['南京', '南京市'],
    '丹徒县': ['镇江', '镇江市', '丹徒区'],
    '句容县': ['句容', '句容市'],
    '溧水县': ['溧水', '南京市溧水区'],
    '高淳县': ['高淳', '南京市高淳区'],
    '六合县': ['六合', '南京市六合区'],
    '丹阳县': ['丹阳', '丹阳市'],
    '金坛县': ['金坛', '常州市金坛区'],
    '溧阳县': ['溧阳', '溧阳市'],
    '上海县': ['上海', '上海市'],
    '华亭县': ['松江', '上海松江', '松江区'],
    '吴县': ['苏州', '苏州市', '吴中区'],
    '长洲县': ['苏州', '苏州市'],
    '常熟县': ['常熟', '常熟市'],
    '昭文县': ['常熟', '常熟市'],
    '昆山县': ['昆山', '昆山市'],
    '吴江县': ['吴江', '苏州市吴江区'],
    '武进县': ['常州', '常州市', '武进区'],
    '阳湖县': ['常州', '常州市'],
    '无锡县': ['无锡', '无锡市'],
    '金匮县': ['无锡', '无锡市'],
    '宜兴县': ['宜兴', '宜兴市'],
    '如皋县': ['如皋', '如皋市'],
    '泰兴县': ['泰兴', '泰兴市'],
    '江都县': ['扬州', '扬州市', '江都区'],
    '仁和县': ['杭州', '杭州市'],
    '钱塘县': ['杭州', '杭州市'],
    '山阴县': ['绍兴', '绍兴市'],
    '会稽县': ['绍兴', '绍兴市'],
    '鄞县': ['宁波', '宁波市'],
    '吴兴县': ['湖州', '湖州市'],
    '乌程县': ['湖州', '湖州市'],
    '嘉兴县': ['嘉兴', '嘉兴市'],
    '宛平县': ['北京', '北京市'],
    '大兴县': ['北京', '北京市'],
    '天津县': ['天津', '天津市'],
    '番禺县': ['广州', '广州市'],
    '南海县': ['广州', '广州市'],
    '长沙县': ['长沙', '长沙市'],
    '武昌县': ['武汉', '武汉市'],
    '江夏县': ['武汉', '武汉市'],
    '成都县': ['成都', '成都市'],
    '华阳县': ['成都', '成都市'],
    '闽县': ['福州', '福州市'],
    '侯官县': ['福州', '福州市'],
    '沈阳县': ['沈阳', '沈阳市'],
    '长安县': ['西安', '西安市'],
    '咸宁县': ['西安', '西安市'],
    '历城县': ['济南', '济南市'],
    '开封县': ['开封', '开封市'],
    '祥符县': ['开封', '开封市'],
    '洛阳县': ['洛阳', '洛阳市'],
    '南昌县': ['南昌', '南昌市'],
    '新建县': ['南昌', '南昌市'],
    '合肥县': ['合肥', '合肥市'],
    '昆明县': ['昆明', '昆明市'],
    '临桂县': ['桂林', '桂林市'],
    '清苑县': ['保定', '保定市'],
    '获鹿县': ['石家庄', '石家庄市'],
}
for _k, _v in EXTRA_COUNTY_ALIASES.items():
    COUNTY_ALIASES.setdefault(_k, _v)
PROVINCE_ALIASES = {
    '江苏省': ['江苏', '苏'], '浙江省': ['浙江', '浙'], '安徽省': ['安徽', '皖'],
    '江西省': ['江西', '赣'], '湖北省': ['湖北', '鄂'], '湖南省': ['湖南', '湘'],
    '四川省': ['四川', '川'], '河北省': ['河北', '冀'], '山东省': ['山东', '鲁'],
    '山西省': ['山西', '晋'], '河南省': ['河南', '豫'], '陕西省': ['陕西', '陕'],
    '甘肃省': ['甘肃', '甘', '陇'], '福建省': ['福建', '闽'], '广东省': ['广东', '粤'],
    '广西省': ['广西', '桂'], '云南省': ['云南', '滇', '云'], '贵州省': ['贵州', '黔'],
    '辽宁省': ['辽宁', '辽'], '吉林省': ['吉林', '吉'], '热河省': ['热河', '承德', '赤峰'],
    '察哈尔省': ['察哈尔', '张家口'], '宁夏省': ['宁夏', '宁'], '新疆省': ['新疆', '新'],
    '青海省': ['青海', '青'], '台湾省': ['台湾', '臺灣', '台'], '西康省': ['西康', '川西'],
}

COMPOUND_SURNAMES = [
    '欧阳', '司马', '上官', '诸葛', '东方', '皇甫', '尉迟', '公孙', '慕容', '令狐',
    '宇文', '长孙', '夏侯', '轩辕', '独孤', '南宫', '西门', '司徒', '司空', '端木',
    '申屠', '太史', '公冶', '宗政', '濮阳', '淳于', '单于', '鲜于', '钟离', '闾丘',
    '赫连', '澹台', '段干', '百里', '呼延', '东郭', '南门', '羊舌', '微生', '梁丘',
    '左丘', '东门', '乐正', '漆雕', '拓跋', '夹谷', '宰父', '谷梁', '第五',
]
TITLE_CHARS = set('帝王后祖宗侯公妃')


def derive_courtesy_and_aliases(r):
    """从原文「字 X」/卷末表「字 X」提取表字，并合成「姓+字」检索别名。

    - courtesy 只取原文第一句内紧随本名出现的「字/一字」；
    - search_aliases 仅供检索（表字、姓+表字），不参与页面正文展示。
    """
    name = r.get('name', '')
    courtesies = []
    if r.get('kind') == 'bio':
        bio = r.get('bio_text', '') or ''
        first = bio.split('。')[0][:90]
        m0 = re.match(r'^\s*' + re.escape(name) + r'(?:[，,、\s]|$)', first)
        if m0:
            tail = first[m0.end():]
            for m in re.finditer(
                r'(?:^|[，,；、])\s*(?:一字|字)\s*([\u4e00-\u9fff]{1,3})(?=[，,。；、\s（(]|$)',
                tail,
            ):
                courtesies.append(m.group(1))
    elif r.get('kind') == 'table':
        official = r.get('official', '') or ''
        for part in re.split(r'[\s\u3000]+', official):
            if part.startswith('字') and len(part) >= 2:
                token = part[1:]
                if len(token) <= 3:
                    courtesies.append(token)
                else:
                    m = re.match(r'^([\u4e00-\u9fff]{2})', token)
                    if m:
                        courtesies.append(m.group(1))
    courtesies = list(dict.fromkeys([x for x in courtesies if x and x != name]))
    surname = ''
    for cs in COMPOUND_SURNAMES:
        if name.startswith(cs):
            surname = cs
            break
    if not surname and name:
        surname = name[:1]
    aliases = []
    for c in courtesies:
        if c not in aliases:
            aliases.append(c)
        if surname and len(name) <= 3 and not (set(name) & TITLE_CHARS):
            full = surname + c
            if full != name and full not in aliases:
                aliases.append(full)
    return '、'.join(courtesies), '、'.join(aliases)


for r in all_records:
    if r['kind'] == 'bio':
        r['official'] = ''
        r['specialty_raw'] = ''
        r['specialty_norm'] = ''
    elif r['kind'] == 'mention':
        r['official'] = ''
        r['specialty_raw'] = ''
        r['specialty_norm'] = ''
    else:
        r['bio_text'] = ''
        terms = table_specialty_terms(r.get('specialty_raw', ''))
        # 原表「擅长术数」栏原词，不归并、不改写；specialty_norm 仅作兼容字段同步保存。
        r['specialty_raw'] = '、'.join(terms)
        r['specialty_norm'] = r['specialty_raw']
        r['citation_text'] = r.get('citation_table', '')
    r['courtesy'] = ''
    r['search_aliases'] = ''
    if r['kind'] in ('bio', 'table'):
        r['courtesy'], r['search_aliases'] = derive_courtesy_and_aliases(r)
    r['province'] = (r.get('province') or '').strip()
    r['county'] = (r.get('county') or '').strip()
    r['name_trad'] = S2T.convert(r['name'])
    r['dynasty_trad'] = S2T.convert(r.get('dynasty', ''))
    r['county_aliases'] = '、'.join(COUNTY_ALIASES.get(r['county'], []))
    r['province_aliases'] = '、'.join(PROVINCE_ALIASES.get(r['province'], []))
    if not r.get('page_physical'):
        r['page_physical'] = None
    if r.get('page_physical') and not r.get('page_printed'):
        r['page_printed'] = r['page_physical'] - PDF_OFFSET

# populate works person sets
work_by_id = {w['id']: w for w in works}
passage_person_ids = defaultdict(list)
for r in entry_records:
    passage_person_ids[r['passage_id']].append(r['id'])
cit_works_by_cid = defaultdict(list)
for cw in citation_work_rows:
    cit_works_by_cid[cw['citation_id']].append(cw)
for c in citation_rows:
    if not c['passage_id']:
        continue
    for cw in cit_works_by_cid.get(c['id'], []):
        w = work_by_id[cw['work_id']]
        for pid in passage_person_ids.get(c['passage_id'], []):
            w['person_ids'].add(pid)
for tw in table_work_rows:
    w = work_by_id[tw['work_id']]
    w['table_person_ids'].add(tw['person_id'])

# counts for works
for w in works:
    w['aliases'] = '；'.join(w['aliases'])
    w['bio_mentions'] = int(w['bio_mentions'])
    w['table_mentions'] = int(w['table_mentions'])
    w['total_mentions'] = w['bio_mentions'] + w['table_mentions']
    w['person_count'] = len(w['person_ids']) + len(w['table_person_ids'])
    w['person_ids'] = sorted(w['person_ids'])
    w['table_person_ids'] = sorted(w['table_person_ids'])

# merge duplicate (province, name) headings (source has repeated county headings)
_merged_locs = {}
for loc in locations:
    key = (loc['province'], loc['name'])
    prev = _merged_locs.get(key)
    if prev is None:
        _merged_locs[key] = loc
        continue
    if len(loc.get('intro') or '') > len(prev.get('intro') or ''):
        prev['intro'] = loc['intro']
    for fld in ('page_physical', 'page_printed'):
        if prev.get(fld) is None and loc.get(fld) is not None:
            prev[fld] = loc[fld]
        elif prev.get(fld) and loc.get(fld):
            prev[fld] = min(prev[fld], loc[fld])
    if not prev.get('category') and loc.get('category'):
        prev['category'] = loc['category']
locations = list(_merged_locs.values())

# locations enrich
loc_by_key = {}
for loc in locations:
    key = (loc['province'], loc['name'])
    bio_n = sum(1 for r in bio_records if r.get('province') == loc['province'] and r.get('county') == loc['name'])
    tab_n = sum(1 for r in table_records if r.get('province') == loc['province'] and r.get('county') == loc['name'])
    loc['bio_count'] = bio_n
    loc['table_count'] = tab_n
    loc['total_count'] = bio_n + tab_n
    loc['aliases'] = '、'.join(COUNTY_ALIASES.get(loc['name'], []))
    loc['name_trad'] = S2T.convert(loc['name'])
    loc['province_trad'] = S2T.convert(loc['province'])
    # primary source type page
    loc['page_physical'] = loc.get('page_physical')
    loc['page_printed'] = loc.get('page_printed')
    loc_by_key[key] = loc

# filter out non-county headings with no records (e.g. 安庆府 intro page, 附录 subsections)
locations = [l for l in locations if l['total_count'] > 0]

# provinces summary
province_rows = []
prov_names = []
for r in all_records:
    if r.get('province') and r['province'] not in prov_names:
        prov_names.append(r['province'])
for pv in prov_names:
    rs = [r for r in all_records if r.get('province') == pv]
    locs = [l for l in locations if l['province'] == pv]
    province_rows.append(dict(
        name=pv, name_trad=S2T.convert(pv),
        aliases='、'.join(PROVINCE_ALIASES.get(pv, [])),
        bio_count=sum(1 for r in rs if r['source_type'] in ('正文', '正文提及')),
        table_count=sum(1 for r in rs if r['source_type'] == '卷末表'),
        county_count=len(locs),
        total_count=len(rs),
    ))

# 原文术数标签统计（仅卷末表「擅长术数」栏原词）
spec_counter = Counter()
for r in all_records:
    for t in [x for x in r['specialty_raw'].split('、') if x]:
        spec_counter[t] += 1

# ---------------------------------------------------------------------------
# 6. Stats
# ---------------------------------------------------------------------------
all_names = [r['name'] for r in all_records]
bio_unique = sorted(set(r['name'] for r in bio_records))
table_unique = set(r['name'] for r in table_records)
union_names = set(all_names)
stats = {
    'book_title': '中国历代卜人传',
    'edition': '术数西川斋校对（简体横排整理本，2026-12-18）',
    'source_book_pdf': PDF_PATH.name,
    'pdf_pages': pdf.page_count,
    'pdf_page_offset': PDF_OFFSET,
    'native_pages': 1533,
    'bio_markers': len(bio_records),
    'bio_entries': len(entry_records),
    'bio_inline_mentions': len(mention_records),
    'bio_unique_names': len(bio_unique),
    'table_rows': len(table_records),
    'table_unique_names': len(table_unique),
    'union_unique_names': len(union_names),
    'passages': len(passages),
    'citation_lines': len(citation_rows),
    'citation_lines_attached': sum(1 for c in citation_rows if c['passage_id']),
    'citation_lines_orphan': sum(1 for c in citation_rows if not c['passage_id']),
    'bibliography_original_title': 928,
    'bibliography_listed_entries': len(bib),
    'bibliography_unique_works': len(bib_unique),
    'works_total': len(works),
    'works_bibliography': sum(1 for w in works if w['in_bibliography']),
    'works_added': sum(1 for w in works if not w['in_bibliography']),
    'works_cited': sum(1 for w in works if w['total_mentions'] > 0),
    'locations': len(locations),
    'provinces': len(province_rows),
    'provinces_bio': len({r['province'] for r in bio_records if r.get('province')}),
    'specialty_categories': dict(spec_counter.most_common()),
    'source_markdown_sha256': None,
}
import hashlib
stats['source_markdown_sha256'] = hashlib.sha256(MD_PATH.read_bytes()).hexdigest()
stats['pdf_sha256'] = hashlib.sha256(PDF_PATH.read_bytes()).hexdigest()

print('Parsed:', len(bio_records), len(table_records), len(passages), len(citation_rows))
print('Page mapping weak passages:', len(p_weak), p_weak[:5], 'table weak:', len(t_weak))
print('Missing dynasties:', [(r['line'], r['name']) for r in bio_records if not r.get('dynasty')])
print('Locations:', len(locations), 'provinces:', len(province_rows), 'works:', len(works))
print('Specialties:', spec_counter.most_common(20))

# ---------------------------------------------------------------------------
# 7. Write SQLite
# ---------------------------------------------------------------------------
DATA_DIR.mkdir(exist_ok=True)
DB_PATH = DATA_DIR / '卜人传数据库.sqlite'
if DB_PATH.exists():
    DB_PATH.unlink()
conn = sqlite3.connect(DB_PATH)
c = conn.cursor()
c.executescript('''
CREATE TABLE metadata (key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE provinces (
  id INTEGER PRIMARY KEY, name TEXT UNIQUE, name_trad TEXT, aliases TEXT,
  bio_count INTEGER, table_count INTEGER, county_count INTEGER, total_count INTEGER
);
CREATE TABLE locations (
  id INTEGER PRIMARY KEY, province TEXT, county TEXT, county_trad TEXT,
  aliases TEXT, category TEXT, intro TEXT, bio_count INTEGER, table_count INTEGER,
  total_count INTEGER, page_physical INTEGER, page_printed INTEGER, heading_line INTEGER
);
CREATE TABLE passages (
  id INTEGER PRIMARY KEY, volume TEXT, volume_no TEXT, province TEXT, county TEXT,
  category TEXT, heading3 TEXT, text TEXT, page_physical INTEGER, page_printed INTEGER, source_line INTEGER
);
CREATE TABLE persons (
  id INTEGER PRIMARY KEY, uid TEXT UNIQUE, source_type TEXT,
  name TEXT, name_trad TEXT, dynasty TEXT, dynasty_trad TEXT,
  province TEXT, county TEXT, category TEXT, volume TEXT, volume_no TEXT,
  heading3 TEXT, entry_type TEXT, official_title TEXT,
  courtesy TEXT, search_aliases TEXT,
  specialty_raw TEXT, specialty_norm TEXT,
  bio_text TEXT, citation_text TEXT,
  passage_id INTEGER, page_physical INTEGER, page_printed INTEGER, source_line INTEGER
);
CREATE TABLE person_specialties (
  person_id INTEGER, term TEXT, category TEXT, source TEXT,
  PRIMARY KEY (person_id, term, source)
);
CREATE TABLE works (
  id INTEGER PRIMARY KEY, title TEXT, title_trad TEXT, category TEXT,
  in_bibliography INTEGER, bibliography_order INTEGER, aliases TEXT,
  bio_mentions INTEGER, table_mentions INTEGER, total_mentions INTEGER, person_count INTEGER
);
CREATE TABLE citations (
  id INTEGER PRIMARY KEY, passage_id INTEGER, source_line INTEGER, raw_text TEXT,
  parsed_titles TEXT, page_physical INTEGER
);
CREATE TABLE citation_works (
  citation_id INTEGER, work_id INTEGER, title_raw TEXT, match_type TEXT
);
CREATE TABLE table_works (
  person_id INTEGER, work_id INTEGER, title_raw TEXT
);
CREATE TABLE inline_mentions (
  person_id INTEGER PRIMARY KEY, name TEXT, dynasty TEXT, context TEXT,
  page_physical INTEGER, page_printed INTEGER, source_line INTEGER, passage_id INTEGER
);
CREATE INDEX idx_persons_name ON persons(name);
CREATE INDEX idx_persons_province_county ON persons(province, county);
CREATE INDEX idx_persons_dynasty ON persons(dynasty);
CREATE INDEX idx_citations_passage ON citations(passage_id);
CREATE INDEX idx_cw_work ON citation_works(work_id);
CREATE INDEX idx_person_spec ON person_specialties(term);
''')
for k, v in stats.items():
    c.execute('INSERT INTO metadata(key,value) VALUES(?,?)',
              (k, v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)))
for i, pv in enumerate(province_rows, 1):
    c.execute('INSERT INTO provinces(id,name,name_trad,aliases,bio_count,table_count,county_count,total_count) VALUES(?,?,?,?,?,?,?,?)',
              (i, pv['name'], pv['name_trad'], pv['aliases'], pv['bio_count'], pv['table_count'], pv['county_count'], pv['total_count']))
for i, loc in enumerate(sorted(locations, key=lambda x: (prov_names.index(x['province']) if x['province'] in prov_names else 999, x['name'])), 1):
    c.execute('INSERT INTO locations(id,province,county,county_trad,aliases,category,intro,bio_count,table_count,total_count,page_physical,page_printed,heading_line) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)',
              (i, loc['province'], loc['name'], loc['name_trad'], loc['aliases'], loc['category'], loc['intro'],
               loc['bio_count'], loc['table_count'], loc['total_count'], loc['page_physical'], loc['page_printed'], loc['heading_line']))
for p in passages:
    c.execute('INSERT INTO passages(id,volume,volume_no,province,county,category,heading3,text,page_physical,page_printed,source_line) VALUES(?,?,?,?,?,?,?,?,?,?,?)',
              (p['id'], p['volume'], p['volume_no'], p['province'], p['county'], p['category'], p['heading3'], p['text'], p['page_physical'], p['page_printed'], p['line']))
for r in all_records:
    c.execute('''INSERT INTO persons(id,uid,source_type,name,name_trad,dynasty,dynasty_trad,province,county,category,volume,volume_no,heading3,entry_type,official_title,courtesy,search_aliases,specialty_raw,specialty_norm,bio_text,citation_text,passage_id,page_physical,page_printed,source_line)
                 VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)''',
              (r['id'], r['uid'], r['source_type'], r['name'], r['name_trad'], r.get('dynasty', ''), r.get('dynasty_trad', ''),
               r.get('province', ''), r.get('county', ''), r.get('category', ''), r.get('volume', ''), r.get('volume_no', ''),
               r.get('heading3', ''), r.get('entry_type', ''), r.get('official', ''),
               r.get('courtesy', ''), r.get('search_aliases', ''),
               r.get('specialty_raw', ''), r.get('specialty_norm', ''), r.get('bio_text', ''),
               r.get('citation_text', ''), r.get('passage_id'), r.get('page_physical'), r.get('page_printed'), r.get('line')))
    for cat in [x for x in dict.fromkeys(r.get('specialty_raw', '').split('、')) if x]:
        c.execute('INSERT OR IGNORE INTO person_specialties(person_id,term,category,source) VALUES(?,?,?,?)',
                  (r['id'], cat, cat, '卷末表'))
for w in works:
    c.execute('INSERT INTO works(id,title,title_trad,category,in_bibliography,bibliography_order,aliases,bio_mentions,table_mentions,total_mentions,person_count) VALUES(?,?,?,?,?,?,?,?,?,?,?)',
              (w['id'], w['title'], w['title_trad'], w['category'], w['in_bibliography'], w['bibliography_order'],
               w['aliases'], w['bio_mentions'], w['table_mentions'], w['total_mentions'], w['person_count']))
for citer in citation_rows:
    c.execute('INSERT INTO citations(id,passage_id,source_line,raw_text,parsed_titles,page_physical) VALUES(?,?,?,?,?,?)',
              (citer['id'], citer['passage_id'], citer['line'], citer['raw_text'],
               json.dumps(citer['parsed_titles'], ensure_ascii=False), citer['page_physical']))
for cw in citation_work_rows:
    c.execute('INSERT INTO citation_works(citation_id,work_id,title_raw,match_type) VALUES(?,?,?,?)',
              (cw['citation_id'], cw['work_id'], cw['title_raw'], cw['match_type']))
for tw in table_work_rows:
    c.execute('INSERT INTO table_works(person_id,work_id,title_raw) VALUES(?,?,?)',
              (tw['person_id'], tw['work_id'], tw['title_raw']))
for r in mention_records:
    c.execute('INSERT INTO inline_mentions(person_id,name,dynasty,context,page_physical,page_printed,source_line,passage_id) VALUES(?,?,?,?,?,?,?,?)',
              (r['id'], r['name'], r.get('dynasty', ''), r.get('bio_text', ''), r.get('page_physical'), r.get('page_printed'), r.get('line'), r.get('passage_id')))
conn.commit(); conn.close()

# ---------------------------------------------------------------------------
# 8. CSV exports
# ---------------------------------------------------------------------------
def write_csv(path, fieldnames, rows):
    with io.open(path, 'w', encoding='utf-8-sig', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=fieldnames, extrasaction='ignore')
        wr.writeheader()
        for row in rows:
            wr.writerow(row)

write_csv(DATA_DIR / '人物.csv',
          ['id','uid','source_type','name','name_trad','dynasty','dynasty_trad','province','county',
           'category','volume','volume_no','heading3','entry_type','official_title','courtesy','search_aliases',
           'specialty_raw','specialty_norm','page_physical','page_printed','passage_id','source_line','bio_text','citation_text'],
          all_records)
write_csv(DATA_DIR / '篇章.csv',
          ['id','volume','volume_no','province','county','category','heading3','page_physical','page_printed','source_line','text'],
          passages)
write_csv(DATA_DIR / '地域.csv',
          ['province','county','county_trad','aliases','category','bio_count','table_count','total_count','page_physical','page_printed','intro'],
          sorted(locations, key=lambda x: (prov_names.index(x['province']) if x['province'] in prov_names else 999, x['name'])))
write_csv(DATA_DIR / '省份.csv', ['name','name_trad','aliases','bio_count','table_count','county_count','total_count'], province_rows)
write_csv(DATA_DIR / '古籍.csv',
          ['id','title','title_trad','category','in_bibliography','bibliography_order','aliases','bio_mentions','table_mentions','total_mentions','person_count'],
          works)
write_csv(DATA_DIR / '出处标引.csv',
          ['id','passage_id','source_line','page_physical','raw_text','parsed_titles'],
          citation_rows)
write_csv(DATA_DIR / '术数分类.csv', ['category','person_count'],
          [dict(category=k, person_count=v) for k, v in spec_counter.most_common()])
write_csv(DATA_DIR / '文内提及.csv', ['id','uid','name','dynasty','page_physical','page_printed','passage_id','source_line','bio_text'],
          [dict(id=r['id'], uid=r['uid'], name=r['name'], dynasty=r.get('dynasty', ''), page_physical=r.get('page_physical'),
                page_printed=r.get('page_printed'), passage_id=r.get('passage_id'), source_line=r.get('line'), bio_text=r.get('bio_text', ''))
           for r in mention_records])
write_csv(DATA_DIR / '引用书目_原目.csv', ['order','title','title_trad','category'], [
    dict(order=i + 1, title=t, title_trad=S2T.convert(t), category=classify_work(t)) for i, t in enumerate(bib_unique)
])

# ---------------------------------------------------------------------------
# 9. Web data (inline into HTML later)
# ---------------------------------------------------------------------------
# t2s char map from entire md text
all_text_chars = set()
for l in md:
    for ch in l:
        if '\u4e00' <= ch <= '\u9fff' or '\u3400' <= ch <= '\u4dbf':
            all_text_chars.add(ch)
for r in all_records:
    for field in (r['name'], r.get('dynasty', ''), r.get('province', ''), r.get('county', '')):
        all_text_chars.update(ch for ch in field if ch)
for ch in list(all_text_chars):
    all_text_chars.update(ch for ch in S2T.convert(ch) if ch)
for w in works:
    t = w['title_trad']
    all_text_chars.update(ch for ch in t if ch)
for lc in locations:
    all_text_chars.update(ch for ch in lc.get('name_trad', '') if ch)
t2s_map = {}
for ch in all_text_chars:
    cv = T2S.convert(ch)
    if cv != ch:
        t2s_map[ch] = cv

# persons web compact
persons_web = []
for r in all_records:
    # citations list
    cits = []
    if r['kind'] == 'bio':
        for cc in citation_rows_by_passage.get(r['passage_id'], []):
            cits.append(dict(raw=cc['raw_text'], titles=cc['parsed_titles'], page=cc['page_physical']))
    else:
        if r.get('citation_table'):
            cits.append(dict(raw=r['citation_table'], titles=[], page=r.get('page_physical')))
    # work ids
    wids = set()
    if r['kind'] == 'bio':
        for cc in citation_rows_by_passage.get(r['passage_id'], []):
            for cw in citation_work_rows:
                if cw['citation_id'] == cc['id']:
                    wids.add(cw['work_id'])
    else:
        for tw in table_work_rows:
            if tw['person_id'] == r['id']:
                wids.add(tw['work_id'])
    persons_web.append(dict(
        id=r['id'], uid=r['uid'], source_type=r['source_type'], name=r['name'], name_trad=r['name_trad'],
        dynasty=r.get('dynasty', ''), province=r.get('province', ''), county=r.get('county', ''),
        county_aliases=r.get('county_aliases', ''), province_aliases=r.get('province_aliases', ''),
        category=r.get('category', ''), volume=r.get('volume', ''), entry_type=r.get('entry_type', ''),
        official=r.get('official', ''), courtesy=r.get('courtesy', ''), search_aliases=r.get('search_aliases', ''),
        specialty_raw=r.get('specialty_raw', ''), specialty_norm=r.get('specialty_norm', ''),
        bio=r.get('bio_text', ''), citation_text=r.get('citation_text', ''),
        citations=cits, page=r.get('page_physical'), page_book=r.get('page_printed'),
        source_line=r.get('line'), work_ids=sorted(wids),
    ))

locations_web = []
for loc in sorted(locations, key=lambda x: (prov_names.index(x['province']) if x['province'] in prov_names else 999, x['name'])):
    locations_web.append(dict(
        province=loc['province'], province_trad=loc.get('province_trad', S2T.convert(loc['province'])),
        county=loc['name'], county_trad=loc['name_trad'], aliases=loc['aliases'], category=loc.get('category', ''),
        intro=loc.get('intro', ''), bio_count=loc['bio_count'], table_count=loc['table_count'],
        total_count=loc['total_count'], page=loc.get('page_physical'), page_book=loc.get('page_printed'),
    ))

works_web = []
for w in works:
    works_web.append(dict(
        id=w['id'], title=w['title'], title_trad=w['title_trad'], category=w['category'],
        in_bib=w['in_bibliography'], order=w['bibliography_order'], aliases=w['aliases'],
        bio_mentions=w['bio_mentions'], table_mentions=w['table_mentions'], total_mentions=w['total_mentions'],
        person_count=w['person_count'], person_ids=w['person_ids'], table_person_ids=w['table_person_ids'],
    ))

provinces_web = []
for pv in province_rows:
    provinces_web.append(dict(
        name=pv['name'], name_trad=pv['name_trad'], aliases=pv['aliases'],
        bio_count=pv['bio_count'], table_count=pv['table_count'], county_count=pv['county_count'], total_count=pv['total_count'],
    ))

# write web_data.json
web_data = dict(
    meta=dict(
        title='中国历代卜人传', subtitle='开源人物与古籍引用数据库',
        edition=stats['edition'], pdf=PDF_PATH.name, pdf_pages=stats['pdf_pages'],
        page_offset=PDF_OFFSET, build_date='2026-12-19',
        stats=stats,
    ),
    t2s=t2s_map,
    persons=persons_web,
    locations=locations_web,
    provinces=provinces_web,
    works=works_web,
    specialties=[dict(name=k, count=v) for k, v in spec_counter.most_common()],
    orphans=[dict(line=c['line'], raw=c['raw_text'], titles=c['parsed_titles']) for c in citation_rows if not c['passage_id']],
)
with io.open(DATA_DIR / 'web_data.json', 'w', encoding='utf-8') as f:
    json.dump(web_data, f, ensure_ascii=False, separators=(',', ':'))
with io.open(DATA_DIR / 'stats.json', 'w', encoding='utf-8') as f:
    json.dump(stats, f, ensure_ascii=False, indent=2)

print('Done. DB:', DB_PATH, 'web_data bytes:', (DATA_DIR / 'web_data.json').stat().st_size)