#!/usr/bin/env python3
"""Extract every question in the collection into corpus/questions.json.

    python3 src/build_corpus.py

Text-layer papers are read straight from the PDF (see extract.py for how the
two-column layout is handled).  The image-only ones are read from the OCR
written by src/ocr_corpus.sh into corpus/text/.
"""
import json, os, re, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extract import questions, norm
from qsplit import split

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def ocr_path(rel):
    return os.path.join(ROOT, 'corpus', 'text',
                        rel.replace('/', '_').replace('.pdf', '.txt'))

def main():
    fl = json.load(open(os.path.join(ROOT, 'corpus', 'filelist.json')))
    out, missing = [], []
    for rel in fl['text'] + fl['scan']:
        year, subject, base = rel.split('/')
        m = re.match(r'(\d{4}-\d{2}-\d{2})-Shift-(\d)', base)
        date, shift = m.group(1), int(m.group(2))
        # How many questions a subject's section actually carries, which is
        # what extract.py ranks its three methods against.  It is not the same
        # every year:
        #   2019        30 multiple-choice, no numerical section yet
        #   2020        25 -- the numerical section arrives, 20 + 5 compulsory
        #   2021-2023   30 -- 20 + 10 numerical, of which 5 were to be attempted
        #   2024-       25 -- the optional choice in Section B is withdrawn
        expect = {2019: 30, 2020: 25}.get(int(year),
                                          30 if int(year) <= 2023 else 25)
        if rel in fl['text']:
            qs = questions(os.path.join(ROOT, rel), expect=expect)
            src = 'pdf'
        else:
            p = ocr_path(rel)
            if not os.path.exists(p) or os.path.getsize(p) < 500:
                missing.append(rel); continue
            qs = [(n, norm(b)) for n, b in split(open(p, errors='replace').read())]
            src = 'ocr'
        for n, body in qs:
            out.append(dict(year=int(year), subject=subject, date=date, shift=shift,
                            qno=n, src=src, text=body))
        print(f"  {len(qs):3} {rel}", flush=True)
    json.dump(out, open(os.path.join(ROOT, 'corpus', 'questions.json'), 'w'))
    print(f"\n{len(out)} questions from {len(fl['text'])+len(fl['scan'])-len(missing)} papers")
    if missing:
        print(f"{len(missing)} papers have no OCR yet:")
        for r in missing[:10]: print("   ", r)

if __name__ == '__main__':
    main()
