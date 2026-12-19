# -*- coding: utf-8 -*-
"""把 data/web_data.json 内联进 source/page_template.html，生成项目根目录 index.html。"""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
data_path = BASE / 'data' / 'web_data.json'
derived_path = BASE / 'data' / 'derived' / '派生统计摘要.json'
tpl_path = BASE / 'source' / 'page_template.html'
out_path = BASE / 'index.html'

data = json.loads(data_path.read_text(encoding='utf-8'))
derived = json.loads(derived_path.read_text(encoding='utf-8'))
# 防止正文出现 </script> 提前截断脚本
json_text = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
derived_text = json.dumps(derived, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
html = tpl_path.read_text(encoding='utf-8')
assert '__WEB_DATA__' in html and '__DERIVED_STATS__' in html, 'template placeholders missing'
html = html.replace('__WEB_DATA__', json_text).replace('__DERIVED_STATS__', derived_text)
out_path.write_text(html, encoding='utf-8')
print('Generated', out_path, f'{out_path.stat().st_size/1024/1024:.2f} MiB')
print('Derived stats:', derived.get('身份分类', {}).get('总人数'), 'persons;', len(derived.get('术数标签', {}).get('统一标签人数', {})), 'tags')