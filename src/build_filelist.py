#!/usr/bin/env python3
"""Decide which papers can be read directly and which need OCR.

    python3 src/build_filelist.py

Writes corpus/filelist.json as {"text": [...], "scan": [...]}.  The test is the
LETTER count of what `pdftotext` returns, not its character count: two 2021
Chemistry papers return 13,500 characters of which only ~400 are letters, the
rest being private-use glyphs from a broken font encoding.  A length test calls
those readable and then the extractor gets nothing out of them.
"""
import glob, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUBJECTS = ('Physics', 'Chemistry', 'Mathematics')
MIN_LETTERS = 2000


def main():
    text, scan = [], []
    for f in sorted(glob.glob(os.path.join(ROOT, '20*', '*', '*.pdf'))):
        rel = os.path.relpath(f, ROOT).replace(os.sep, '/')
        if rel.split('/')[1] not in SUBJECTS:
            continue
        t = subprocess.run(['pdftotext', '-q', f, '-'], stdout=subprocess.PIPE,
                           stderr=subprocess.DEVNULL).stdout.decode('utf-8', 'replace')
        (text if len(re.findall(r'[A-Za-z]', t)) >= MIN_LETTERS else scan).append(rel)
    out = dict(text=text, scan=scan)
    json.dump(out, open(os.path.join(ROOT, 'corpus', 'filelist.json'), 'w'), indent=1)
    byyear = {}
    for k in ('text', 'scan'):
        for r in out[k]:
            byyear.setdefault(r.split('/')[0], {'text': 0, 'scan': 0})[k] += 1
    print(f"{len(text)} readable, {len(scan)} need OCR")
    for y in sorted(byyear):
        d = byyear[y]
        print(f"   {y}: {d['text']:3d} readable, {d['scan']:3d} to OCR")


if __name__ == '__main__':
    main()
