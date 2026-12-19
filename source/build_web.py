# -*- coding: utf-8 -*-
"""把 data/web_data.json 内联进 source/page_template.html，生成项目根目录 index.html。"""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
data_path = BASE / 'data' / 'web_data.json'
tpl_path = BASE / 'source' / 'page_template.html'
out_path = BASE / 'index.html'

data = json.loads(data_path.read_text(encoding='utf-8'))
# 防止正文出现 </script> 提前截断脚本
json_text = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
html = tpl_path.read_text(encoding='utf-8').replace('__WEB_DATA__', json_text)
out_path.write_text(html, encoding='utf-8')
print('Generated', out_path, f'{out_path.stat().st_size/1024/1024:.2f} MiB')