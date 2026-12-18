#!/usr/bin/env python3
"""Build data-choukai.json from data/*.txt and inline nothing (page fetches it).

Usage: python3 build.py <data_dir> <out_json>
Text format:
  === <day number>
  # <type>|<title>|<中文说明>
  <F|M>|<日文句子>|<中文翻译>
Furigana / kana readings come from SudachiPy (pip install sudachipy sudachidict_core).
"""
import json, re, sys, glob, os
from sudachipy import dictionary

KANJI = re.compile(r'[\u4e00-\u9fff々〆ヶ]')
NUM = re.compile(r'^[一二三四五六七八九十百千万億〇]+$')
TOK = dictionary.Dictionary().tokenizer()
FIX = {'日本': 'にほん', '一回': 'いっかい', '十分': 'じゅうぶん'}


def hira(s):
    return ''.join(chr(ord(c) - 0x60) if 'ァ' <= c <= 'ヶ' else c for c in s)


def split_okuri(o, h):
    """厳し/きびし -> [['厳','きび'],['し']]"""
    pre = suf = ''
    while o and h and not KANJI.match(o[-1]) and hira(o[-1]) == h[-1]:
        suf = o[-1] + suf; o = o[:-1]; h = h[:-1]
    while o and h and not KANJI.match(o[0]) and hira(o[0]) == h[0]:
        pre += o[0]; o = o[1:]; h = h[1:]
    r = []
    if pre: r.append([pre])
    if o: r.append([o, h] if h and KANJI.search(o) else [o])
    if suf: r.append([suf])
    return r


def ruby(jp):
    out, kana = [], []
    prev_num = False
    for m in TOK.tokenize(jp):
        o = m.surface()
        h = FIX.get(o) or (hira(m.reading_form()) if KANJI.search(o) else o)
        kana.append(FIX.get(o) or (hira(m.reading_form()) if m.reading_form() else o))
        if NUM.match(o):
            # 数字和紧跟的量词读音容易连读变音（一分=いっぷん），不标注音
            out.append([o]); prev_num = True; continue
        if prev_num and len(o) == 1 and KANJI.match(o):
            out.append([o]); prev_num = False; continue
        prev_num = False
        out.extend(split_okuri(o, h) if KANJI.search(o) else [[o]])
    # merge adjacent plain chunks
    m = []
    for x in out:
        if len(x) == 1 and m and len(m[-1]) == 1:
            m[-1][0] += x[0]
        else:
            m.append(x)
    return m, ''.join(kana)


def main(src, dst):
    days, day, psg = [], None, None
    for f in sorted(glob.glob(os.path.join(src, '*.txt'))):
        for ln in open(f, encoding='utf-8'):
            ln = ln.strip()
            if not ln:
                continue
            if ln.startswith('==='):
                day = {'n': int(ln[3:]), 'p': []}
                days.append(day)
            elif ln.startswith('#'):
                ty, ti, zh = [x.strip() for x in ln[1:].split('|')]
                psg = {'type': ty, 'title': ti, 'zh': zh, 'l': []}
                day['p'].append(psg)
            else:
                s, jp, zh = ln.split('|')
                r, k = ruby(jp)
                psg['l'].append({'s': s, 'jp': jp, 'zh': zh, 'r': r, 'k': k})
    days.sort(key=lambda d: d['n'])
    assert [d['n'] for d in days] == list(range(1, len(days) + 1)), 'day numbers must be 1..N'
    json.dump({'days': days}, open(dst, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    n = sum(len(p['l']) for d in days for p in d['p'])
    print(len(days), 'days', n, 'sentences', [sum(len(p['l']) for p in d['p']) for d in days])


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
