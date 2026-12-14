#!/usr/bin/env python3
"""把 content/ 底下的 JSON 內容包組合起來，嵌入 index.html。
用法（在專案根目錄）：python3 tools/build_pack.py
只有要修改「內建預設台詞」時才需要執行；平常測試新台詞，直接在 App 的「我的 → 設定 → 內容包管理」匯入即可。"""
import json, re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
C = ROOT / 'content'
LANGS = ['zh-TW', 'en', 'ja', 'ko']

def load(p):
    try:
        return json.loads(p.read_text(encoding='utf-8'))
    except json.JSONDecodeError as e:
        sys.exit(f'✖ {p.name} 第 {e.lineno} 行第 {e.colno} 字附近格式錯誤：{e.msg}')

shared = load(C / 'shared.json')
pack = {'format': 'yiri-star-pack', 'version': 1, 'meta': shared.get('meta', {}),
        'fallback': shared.get('fallback', {}), 'shared': shared.get('shared', {}), 'languages': {}}
for code in LANGS:
    d = load(C / f'{code}.json')
    if d.get('lang') != code:
        sys.exit(f'✖ {code}.json 的 "lang" 應該是 "{code}"')
    pack['languages'][code] = {'ui': d.get('ui', {}), 'lines': d.get('lines', {})}

# 檢查：每個語言的介面文字 key 要對齊 zh-TW
base_ui = set(pack['languages']['zh-TW']['ui'])
for code in LANGS[1:]:
    miss = base_ui - set(pack['languages'][code]['ui'])
    if miss:
        print(f'⚠ {code} 缺少 {len(miss)} 個介面文字（會自動退回其他語言）：', ', '.join(sorted(miss)[:12]))

blob = json.dumps(pack, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
html = (ROOT / 'index.html').read_text(encoding='utf-8')
tag = '<script type="application/json" id="yiri-pack">'
new, n = re.subn(re.escape(tag) + r'.*?</script>', lambda m: tag + blob + '</script>', html, count=1, flags=re.S)
if n != 1:
    sys.exit('✖ index.html 裡找不到 <script type="application/json" id="yiri-pack">')
(ROOT / 'index.html').write_text(new, encoding='utf-8')
print(f'✔ 已嵌入內容包：{len(blob)//1024} KB，{len(LANGS)} 種語言')
