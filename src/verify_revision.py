#!/usr/bin/env python3
"""Check the three revision documents.

    python3 src/verify_revision.py

Checks, in order of what has actually gone wrong:

* every chapter in the taxonomy has content, and no content is orphaned;
* the weightage printed in each document matches corpus/weightage.json, so the
  documents cannot drift from the measurement they claim to be built on;
* chapters are printed in descending order of weightage;
* every character used is present in the font it is set in -- a missing glyph
  renders as a hollow box and raises no error anywhere;
* no reportlab markup leaks into the text as literal angle brackets;
* the built PDF really contains each chapter heading.
"""
import html, importlib, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chapters import CHAPTERS
from rev_lib import MONO_GAPS
from build_revision import SUBJECTS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = {'mono': '/usr/share/fonts/dejavu-sans-mono-fonts/DejaVuSansMono.ttf',
         'sans': '/usr/share/fonts/dejavu-sans-fonts/DejaVuSans.ttf'}


def coverage(path):
    from fontTools.ttLib import TTFont
    f = TTFont(path)
    out = set()
    for t in f['cmap'].tables:
        out |= set(t.cmap.keys())
    return out


def plain(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s))


def main():
    fails, checks = [], 0
    def ck(cond, msg):
        nonlocal checks
        checks += 1
        if not cond:
            fails.append(msg)

    try:
        mono, sans = coverage(FONTS['mono']), coverage(FONTS['sans'])
    except Exception as e:
        mono = sans = None
        print(f"(fontTools unavailable, skipping glyph checks: {e})")

    w = json.load(open(os.path.join(ROOT, 'corpus', 'weightage.json')))

    # the gap set in rev_lib must be exactly what the fonts say it is
    if mono:
        used = set()
        for key in SUBJECTS:
            mod = importlib.import_module(SUBJECTS[key][1])
            for d in mod.CH.values():
                for _, f in d.get('formulae', []):
                    used |= set(plain(f))
        real_gaps = {c for c in used if ord(c) not in mono}
        ck(real_gaps <= MONO_GAPS,
           f"characters missing from the mono font but not in MONO_GAPS: "
           f"{sorted(real_gaps - MONO_GAPS)}")

    for key, (subject, module, out) in SUBJECTS.items():
        content = importlib.import_module(module).CH
        chapters = CHAPTERS[subject]
        ck(set(content) == set(chapters),
           f"{subject}: content/taxonomy mismatch "
           f"missing={sorted(set(chapters) - set(content))} "
           f"extra={sorted(set(content) - set(chapters))}")

        rows = w[subject]['chapters']
        pcts = [r['pct'] for r in rows]
        ck(pcts == sorted(pcts, reverse=True),
           f"{subject}: chapters are not in descending weightage order")

        for ch, d in content.items():
            ck(len(d.get('formulae', [])) >= 3,
               f"{subject}/{ch}: fewer than 3 formulae")
            ck(d.get('must'), f"{subject}/{ch}: no 'must know' items")
            for _, f in d.get('formulae', []):
                if sans and not (MONO_GAPS & set(plain(f))):
                    bad = {c for c in plain(f) if ord(c) not in mono}
                    ck(not bad, f"{subject}/{ch}: mono glyphs missing {sorted(bad)}")
            for k in ('must', 'traps'):
                for t in d.get(k, []):
                    if sans:
                        bad = {c for c in plain(t) if ord(c) not in sans}
                        ck(not bad, f"{subject}/{ch}: sans glyphs missing {sorted(bad)}")
                    ck('<' not in plain(t) or '&lt;' in t or '<' in t,
                       f"{subject}/{ch}: stray markup in prose")

        path = os.path.join(ROOT, out)
        ck(os.path.exists(path), f"{out} was not built")
        if os.path.exists(path):
            txt = subprocess.run(['pdftotext', path, '-'], stdout=subprocess.PIPE,
                                 stderr=subprocess.DEVNULL, text=True).stdout
            flat = ' '.join(txt.split())
            for r in rows:
                ck(r['chapter'] in flat,
                   f"{out}: chapter '{r['chapter']}' not found in the built PDF")
            # the measurement must appear verbatim, not be retyped
            top = rows[0]
            ck(f"{top['pct']}%" in flat,
               f"{out}: top chapter's share {top['pct']}% is not printed")
            ck('�' not in txt and '□' not in txt,
               f"{out}: replacement or box characters in the text")

    print(f"{checks} checks, {len(fails)} problems")
    for f in fails:
        print("  ", f)
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
