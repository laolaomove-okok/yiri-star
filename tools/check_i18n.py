#!/usr/bin/env python3
"""檢查四種語言的內容包是否對齊：介面文字、台詞欄位、子分類都要齊全，且沒有空白。
用法：python3 tools/check_i18n.py"""
import json, pathlib, re
C = pathlib.Path(__file__).resolve().parent.parent / 'content'
LANGS = ['zh-TW', 'en', 'ja', 'ko']
D = {c: json.loads((C / f'{c}.json').read_text(encoding='utf-8')) for c in LANGS}
OPTIONAL_EMPTY = {'ui.num10k'}  # 英文用 K，不需要「萬」
problems = 0
def walk(v, path, out):
    if isinstance(v, dict):
        for k, x in v.items(): walk(x, f'{path}.{k}', out)
    elif isinstance(v, list):
        out[path] = v
        if not v: out[path + ' (空清單)'] = None
    else:
        out[path] = v
def shape(lang):
    o = {}
    for k, v in D[lang]['ui'].items(): o['ui.' + k] = v
    for sec, kv in D[lang]['lines'].items():
        for k, v in kv.items():
            if k == 'events':
                for e in v:
                    o[f'lines.{sec}.events#{e["id"]}'] = e
            elif isinstance(v, dict):
                for sk, sv in v.items():
                    if isinstance(sv, dict):
                        for ssk, ssv in sv.items(): o[f'lines.{sec}.{k}.{sk}.{ssk}'] = ssv
                    else: o[f'lines.{sec}.{k}.{sk}'] = sv
            else: o[f'lines.{sec}.{k}'] = v
    return o
S = {c: shape(c) for c in LANGS}
allk = set().union(*S.values())
for c in LANGS:
    miss = sorted(allk - set(S[c]))
    empty = sorted(k for k, v in S[c].items() if (v == '' or v == []) and k not in OPTIONAL_EMPTY)
    if miss: problems += len(miss); print(f'✖ {c} 缺少 {len(miss)} 項：', ', '.join(miss[:20]))
    if empty: problems += len(empty); print(f'✖ {c} 有 {len(empty)} 項是空的：', ', '.join(empty[:20]))
    # 變數一致性：介面文字的 {變數} 要跟 zh-TW 相同
    for k, v in S[c].items():
        if k.startswith('ui.') and isinstance(v, str) and k in S['zh-TW']:
            a = set(re.findall(r'\{(\w+)\}', S['zh-TW'][k])); b = set(re.findall(r'\{(\w+)\}', v))
            if a != b: problems += 1; print(f'✖ {c} {k} 變數不一致：zh-TW {sorted(a)} / {c} {sorted(b)}')
print('✔ 四種語言完全對齊' if not problems else f'共 {problems} 個問題')
