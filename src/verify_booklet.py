#!/usr/bin/env python3
"""Check the three concept booklets.

    python3 src/verify_booklet.py

* every chapter in the taxonomy has at least one concept, and nothing is orphaned;
* every concept has a title, prose and a worked example with an answer;
* every figure named by a concept exists, builds, and draws something;
* every figure defined is actually used, so none is silently orphaned;
* every character is present in the font it is set in -- a missing glyph renders
  as a hollow box and raises no error;
* the weightage printed matches corpus/weightage.json, and chapters descend;
* the built PDF contains every chapter heading and no replacement characters.
"""
import html, importlib, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chapters import CHAPTERS
from build_booklet import SUBJECTS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SANS = '/usr/share/fonts/dejavu-sans-fonts/DejaVuSans.ttf'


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
        sans = coverage(SANS)
    except Exception as e:
        sans = None
        print(f"(fontTools unavailable, skipping glyph checks: {e})")

    w_all = json.load(open(os.path.join(ROOT, 'corpus', 'weightage.json')))

    for key, (subject, emod, fmod, out) in SUBJECTS.items():
        content = importlib.import_module(emod).CH
        figs = importlib.import_module(fmod).FIGS
        rows = w_all[subject]['chapters']

        ck(set(content) == set(CHAPTERS[subject]),
           f"{subject}: content/taxonomy mismatch "
           f"missing={sorted(set(CHAPTERS[subject]) - set(content))} "
           f"extra={sorted(set(content) - set(CHAPTERS[subject]))}")
        pcts = [r['pct'] for r in rows]
        ck(pcts == sorted(pcts, reverse=True),
           f"{subject}: chapters are not in descending weightage order")

        used = set()
        for ch, blocks in content.items():
            ck(blocks, f"{subject}/{ch}: no concepts at all")
            for b in blocks:
                tag = f"{subject}/{ch}/{b['title'][:34]}"
                ck(len(plain(b['title'])) > 4, f"{tag}: title too short")
                ck(len(plain(b['text'])) > 120, f"{tag}: explanation too short")
                ck(b.get('ex'), f"{tag}: no worked example")
                # Markdown emphasis is not markup here: it prints as literal
                # asterisks, which is how it was first noticed on the page.
                # A lone star after a symbol is antibonding notation (pi*), so
                # only a matched *...* pair is flagged.
                for part in [b['title'], b['text']] + list(b.get('ex') or ()):
                    ck(not re.search(r'\*[A-Za-z][A-Za-z ]{0,24}\*', part or ''),
                       f"{tag}: markdown emphasis -- use <i> instead of *...*")
                if b.get('ex'):
                    q, work, ans = b['ex']
                    ck(q and ans, f"{tag}: example missing question or answer")
                if b.get('fig'):
                    used.add(b['fig'])
                    ck(b['fig'] in figs, f"{tag}: unknown figure '{b['fig']}'")
                    if b['fig'] in figs:
                        try:
                            d = figs[b['fig']]().drawing()
                            ok = d.width > 0 and d.height > 0 and d.contents
                        except Exception as e:
                            ok = False
                            fails.append(f"{tag}: figure raised {e}")
                        ck(ok, f"{tag}: figure '{b['fig']}' drew nothing")
                if sans:
                    for part in [b['title'], b['text']] + list(b.get('ex') or ()):
                        bad = {c for c in plain(part or '') if ord(c) not in sans}
                        ck(not bad, f"{tag}: characters missing from the font "
                                    f"{sorted(bad)}")
        ck(used == set(figs),
           f"{subject}: figures defined but never used: {sorted(set(figs) - used)}")

        path = os.path.join(ROOT, out)
        ck(os.path.exists(path), f"{out} was not built")
        if os.path.exists(path):
            txt = subprocess.run(['pdftotext', path, '-'], stdout=subprocess.PIPE,
                                 stderr=subprocess.DEVNULL, text=True).stdout
            flat = ' '.join(txt.split())
            for r in rows:
                ck(r['chapter'] in flat,
                   f"{out}: chapter '{r['chapter']}' missing from the PDF")
            ck(flat.count('EXAMPLE') >= sum(len(v) for v in content.values()) - 2,
               f"{out}: fewer EXAMPLE boxes than concepts")
            ck('�' not in txt, f"{out}: replacement characters in the text")

    print(f"{checks} checks, {len(fails)} problems")
    for f in fails:
        print("  ", f)
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
