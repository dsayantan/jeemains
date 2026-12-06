#!/usr/bin/env python3
"""Regenerate JEEMAIN/README.md from what is actually on disk.

Run after adding or removing any paper:  python3 src/build_readme.py
"""
import glob, os, re, subprocess, sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUBJECTS = ['Physics', 'Chemistry', 'Mathematics']

# Dates whose subject PDFs carry the questions only.  Everything else here
# prints the worked solution after each question.  Established by reading the
# files.  It is empty: every subject PDF here carries the solutions.
#
# Two sets of Full-Paper-All-Subjects files do NOT: the 2026 ones are eSaral's
# "Actual Paper" transcription and the 8-9 April 2024 ones its "Student copy",
# both questions only.  They are kept because they are the source the splits for
# other shifts came from, but the subject folders for those dates hold Allen's
# solved papers instead, so nothing is flagged below.
# Several 2022 files are image-only scans, so pdftotext returns almost nothing
# for them -- but OCR shows "Sol." and "Official Ans. by NTA" throughout, so
# they are not questions-only.
QUESTIONS_ONLY = set()

# How many sessions NTA ran, and in which months -- and it is NOT two every
# year.  2021 ran FOUR (February, March, July, August-September, the third
# having been postponed from April), and 2022's two fell in June and July.  So
# the month alone does not name the session: July is session 2 in 2022 and
# session 3 in 2021, which is why this is keyed by year as well.
SESSION_MONTHS = {
    2019: {1: 1, 4: 2},
    2020: {1: 1, 9: 2},
    2021: {2: 1, 3: 2, 7: 3, 8: 4, 9: 4},
    2022: {6: 1, 7: 2},
}
DEFAULT_SESSION = {1: 1, 4: 2}          # 2023 onward


def session_of(year, month):
    return SESSION_MONTHS.get(year, DEFAULT_SESSION).get(month)

# The Paper-1 (B.E./B.Tech) shifts NTA actually held, date -> number of shifts,
# so a missing file shows up as a gap instead of hiding.  Five days ran a single
# shift: 12 and 15 April 2023 (morning only) and 8 April 2025 / 8 April 2026
# (afternoon only).  In 2022 the first day of each session (23 June, 30 July)
# was Paper 2, so Paper 1 ran 24-29 June and 25-29 July.
CALENDAR = {
    # 2019 and 2020 ran two sessions; 2021 ran four, of which the April one was
    # postponed into July.  Taken from the eSaral year pages, which list every
    # shift, and confirmed against the header each paper prints for itself.
    2019: {f'2019-01-{d:02d}': 2 for d in (9, 10, 11, 12)} |
          {f'2019-04-{d:02d}': 2 for d in (8, 9, 10, 12)},
    2020: {f'2020-01-{d:02d}': 2 for d in (7, 8, 9)} |
          {f'2020-09-{d:02d}': 2 for d in (2, 3, 4, 5, 6)},
    # 22 July 2021 and 1 September 2021 ran a single Paper 1 sitting -- the
    # afternoon and the morning respectively -- so they are not gaps.
    2021: {f'2021-02-{d:02d}': 2 for d in (24, 25, 26)} |
          {f'2021-03-{d:02d}': 2 for d in (16, 17, 18)} |
          {f'2021-07-{d:02d}': 2 for d in (20, 25, 27)} |
          {'2021-07-22': 1} |
          {f'2021-08-{d:02d}': 2 for d in (26, 27, 31)} |
          {'2021-09-01': 1},
    2022: {f'2022-06-{d:02d}': 2 for d in (24, 25, 26, 27, 28, 29)} |
          {f'2022-07-{d:02d}': 2 for d in (25, 26, 27, 28, 29)},
    2023: {f'2023-01-{d:02d}': 2 for d in (24, 25, 29, 30, 31)} | {'2023-02-01': 2} |
          {f'2023-04-{d:02d}': 2 for d in (6, 8, 10, 11, 13)} |
          {'2023-04-12': 1, '2023-04-15': 1},
    2024: {f'2024-01-{d:02d}': 2 for d in (27, 29, 30, 31)} | {'2024-02-01': 2} |
          {f'2024-04-{d:02d}': 2 for d in (4, 5, 6, 8, 9)},
    2025: {f'2025-01-{d:02d}': 2 for d in (22, 23, 24, 28, 29)} |
          {f'2025-04-{d:02d}': 2 for d in (2, 3, 4, 7)} | {'2025-04-08': 1},
    2026: {f'2026-01-{d:02d}': 2 for d in (21, 22, 23, 24, 28)} |
          {f'2026-04-{d:02d}': 2 for d in (2, 4, 5, 6)} | {'2026-04-08': 1},
}

def scan():
    have = defaultdict(set)
    for f in glob.glob(os.path.join(ROOT, '20*', '*', '*.pdf')):
        year, subj, base = f.split(os.sep)[-3:]
        if subj not in SUBJECTS:
            continue
        m = re.match(r'(\d{4}-\d{2}-\d{2})-Shift-(\d)', base)
        if m:
            have[(int(year), m.group(1), int(m.group(2)))].add(subj)
    return have

def main():
    have = scan()
    years = sorted({k[0] for k in have})
    out = []
    out.append('# JEE Main previous-year papers\n')
    out.append('Question papers with worked solutions, arranged **year -> subject**, each')
    out.append('subject holding every shift of every session for that year.\n')
    out.append('```')
    out.append('<year>/Physics/       <YYYY-MM-DD>-Shift-<n>-Physics.pdf')
    out.append('<year>/Chemistry/     <YYYY-MM-DD>-Shift-<n>-Chemistry.pdf')
    out.append('<year>/Mathematics/   <YYYY-MM-DD>-Shift-<n>-Mathematics.pdf')
    out.append('<year>/Full-Paper-All-Subjects/  the undivided paper, where the source')
    out.append('                                published one file per shift')
    out.append('```\n')
    out.append('The date is the exam date and the shift is NTA\'s: Shift 1 is the 9 am')
    out.append('paper, Shift 2 the 3 pm one.\n')

    total = 0
    out.append('## What is here\n')
    out.append('| Year | Shifts | Shifts per session | Files |')
    out.append('|---|---|---|---|')
    for y in years:
        ks = sorted(k for k in have if k[0] == y)
        per = {}
        for k in ks:
            ss = session_of(y, int(k[1][5:7]))
            per[ss] = per.get(ss, 0) + 1
        shape = ' &middot; '.join(
            f'S{ss}&nbsp;{c}' for ss, c in sorted(
                (k, v) for k, v in per.items() if k is not None))
        n = len(glob.glob(os.path.join(ROOT, str(y), '*', '*.pdf')))
        total += n
        out.append(f'| {y} | {len(ks)} | {shape} | {n} |')
    out.append(f'\n**{sum(len([k for k in have if k[0]==y]) for y in years)} shifts, '
               f'{total} PDFs.**\n')

    qo = sorted({k for k in have if k[1] in QUESTIONS_ONLY})
    if qo:
        out.append('Every paper here prints the worked solution after each question, '
                   f'except the {len(qo)} shifts flagged *questions only* below.\n')
    else:
        out.append('**Every paper here prints the worked solution after each '
                   'question.**\n')
    out.append('## Revision documents\n')
    out.append('Three chapter-wise formula and concept references, built from this '
               'corpus by `src/build_revision.py`:\n')
    import json as _json
    try:
        _w = _json.load(open(os.path.join(ROOT, 'corpus', 'weightage.json')))
    except Exception:
        _w = {}
    out.append('**Formula references** &#8212; what to memorise:\n')
    out.append('| Document | Chapters | Formulae | Weightage measured from |')
    out.append('|---|---|---|---|')
    for _f, _subj, _mod in (('JEE-Main-Physics-PYQ-Revision.pdf', 'Physics', 'content_physics'),
                            ('JEE-Main-Chemistry-PYQ-Revision.pdf', 'Chemistry', 'content_chemistry'),
                            ('JEE-Main-Mathematics-PYQ-Revision.pdf', 'Mathematics', 'content_maths')):
        try:
            import importlib, sys as _sys
            _sys.path.insert(0, os.path.join(ROOT, 'src'))
            _c = importlib.import_module(_mod).CH
            _nf = sum(len(v['formulae']) for v in _c.values())
            _d = _w.get(_subj, {})
            out.append(f"| `{_f}` | {len(_c)} | {_nf} | "
                       f"{_d.get('classified', '?')} of {_d.get('total', '?')} questions |")
        except Exception:
            out.append(f"| `{_f}` | | | |")
    out.append('')
    out.append('**Concept booklets** &#8212; what to understand, built by '
               '`src/build_booklet.py`:\n')
    out.append('| Document | Chapters | Concepts | Diagrams | Examples |')
    out.append('|---|---|---|---|---|')
    for _f, _mod in (('JEE-Main-Physics-Concept-Booklet.pdf', 'explain_physics'),
                     ('JEE-Main-Chemistry-Concept-Booklet.pdf', 'explain_chemistry'),
                     ('JEE-Main-Mathematics-Concept-Booklet.pdf', 'explain_maths')):
        try:
            import importlib, sys as _s
            _s.path.insert(0, os.path.join(ROOT, 'src'))
            _c = importlib.import_module(_mod).CH
            _n = sum(len(v) for v in _c.values())
            _g = sum(1 for v in _c.values() for b in v if b.get('fig'))
            _e = sum(1 for v in _c.values() for b in v if b.get('ex'))
            out.append(f"| `{_f}` | {len(_c)} | {_n} | {_g} | {_e} |")
        except Exception:
            out.append(f"| `{_f}` | | | | |")
    out.append('')
    out.append('Each chapter is marked **HIGH / MEDIUM / LOW** with its measured share '
               'of the paper, and chapters are printed in that order. How the weightage '
               'was measured, and what it is worth, is set out on the second page of '
               'each document.\n')
    out.append('## The website\n')
    out.append('`site/` is a self-contained revision site &#8212; open '
               '`site/index.html`. Nothing loads from the network.\n')
    out.append('| Page | What it is |')
    out.append('|---|---|')
    out.append('| `site/index.html` | landing page; links the three decks and '
               'carries the panel for mock tests |')
    for _k, _c in (('physics', 'Physics'), ('chemistry', 'Chemistry'),
                   ('maths', 'Mathematics')):
        out.append(f'| `site/{_k}.html` | {_c} revision deck &#8212; concept '
                   'slides, then every formula of the chapter explained on its '
                   'own slide with a diagram where one helps, a worked example '
                   'and, where one could be traced, a question from the papers |')
    out.append('')
    out.append('Built by `src/build_site.py`, checked by `src/verify_site.py '
               '--ui`. Chapters run heaviest first, the same order as the PDFs '
               'and from the same measurement, and the chapter menu in the bar '
               'carries each chapter\'s share and band so the heavy ones are '
               'pickable without leaving the slide you are on.\n')
    out.append('### Every past question, with its solution\n')
    out.append('| Page | What it is |')
    out.append('|---|---|')
    try:
        import importlib, sys as _s3, os as _o3
        _s3.path.insert(0, _o3.path.join(ROOT, 'src'))
        _bp = importlib.import_module('build_pyq_pages')
        for _k, _c in _bp.SUBJECTS.items():
            _p = _o3.path.join(ROOT, 'site', _c['out'])
            _n = _q = 0
            if _o3.path.exists(_p):
                _pg = open(_p, encoding='utf-8').read()
                _n = _pg.count('<article class="qa')
                _q = _pg.count('<section class="ch"')
            out.append(f"| `site/{_c['out']}` | PYQ {_c['name']} \u2014 "
                       f"**{_n}** questions over {_q} chapters, in NCERT order |")
    except Exception:
        pass
    out.append('')
    out.append('Every question the collection holds, grouped by chapter in '
               '**NCERT order**, each with the paper, shift and question number '
               'it came from and **that paper\'s own worked solution** \u2014 '
               'these files are "TEST PAPER WITH SOLUTION" documents, so the '
               'solutions are extracted, not written. A question too damaged by '
               'the extraction to read is left out and counted rather than '
               'shown half-eaten; the pages say how many. Build with '
               '`python3 src/build_pyq_pages.py`, check with '
               '`python3 src/verify_pyq_pages.py --ui`.\n')
    out.append('### Mock tests\n')
    out.append('Three full-length papers on the JEE Main pattern in force since '
               'the 2025 session \u2014 **75 questions, 300 marks, 180 minutes**, '
               'with 20 multiple-choice and 5 numerical questions a subject and '
               '**+4 / &minus;1 in both sections**. Each is timed, locks once '
               'started, marks itself, estimates a percentile from the published '
               '2025 tables and then works every question through.\n')
    out.append('| Page | What it is |')
    out.append('|---|---|')
    try:
        import importlib, sys as _s2
        _s2.path.insert(0, os.path.join(ROOT, 'src'))
        _bt = importlib.import_module('build_tests')
        for _k, _c in sorted(_bt.PAPERS.items()):
            out.append(f"| `site/{_c['out']}` | {_c['name']} \u2014 {_c['blurb']} |")
    except Exception:
        pass
    out.append('')
    out.append('')
    out.append('The first three are **written** to the measured chapter '
               'weightage; the three **PYQ papers** are assembled from '
               'questions actually set between 2022 and 2026, each carrying '
               'the paper, shift and question number it came from (216 of the '
               '225; the 9 slots the past papers could not fill are taken from '
               'the NCERT Exemplar and say so). Measured over all 225 '
               'questions of each set, a written stem runs 85 characters at '
               'the median against 152 for a real one, so **papers 1-3 are '
               'easier than the real thing** \u2014 sit them for pacing and '
               'coverage, and the PYQ papers for the real standard.\n')
    out.append('**Solution PDFs** for all six are in `site/solutions/`, each '
               'question in full with its answer, working and citation. They '
               'are deliberately **not linked from the site** \u2014 they are '
               'the answer key.\n')
    out.append('The chapter mix is **measured, not guessed**: it follows each '
               'chapter\'s share of the 2025 and 2026 papers, which is the '
               'syllabus as NTA has examined it since the 2024 reduction. Every '
               'answer is recomputed from the question\'s own data by '
               '`verify_tests.py`, which found six wrong keys while the papers '
               'were being written. Build with `python3 src/build_tests.py`, '
               'check with `python3 src/verify_tests.py --ui`.\n')
    out.append('**Nothing is hidden behind a control.** A past-paper question is '
               'shown as the paper set it \u2014 the full stem, then its four '
               'options with the one the paper marked correct ticked, then the '
               'answer, the working and the note. A numerical-value question has '
               'no options and says so by having none. `verify_site.py` checks '
               'every option against that question\'s own text in '
               '`corpus/classified.json`, so a paraphrased or invented option '
               'fails the build.\n')
    out.append('## Shift by shift\n')
    for y in years:
        ks = sorted(k for k in have if k[0] == y)
        out.append(f'### {y}\n')
        cal = CALENDAR.get(y, {})
        rows = []
        for k in ks:
            miss = [s for s in SUBJECTS if s not in have[k]]
            note = []
            if miss:
                note.append(f"**missing {', '.join(miss)}**")
            if k[1] in QUESTIONS_ONLY:
                note.append("questions only, no solutions")
            rows.append(f"- {k[1]} Shift {k[2]}" + (f"  — {'; '.join(note)}" if note else ""))
        out += rows
        gaps = [f'{d} Shift {s}' for d, nsh in sorted(cal.items())
                for s in ((2,) if nsh == 1 and d.endswith(('04-08',)) else range(1, nsh+1))
                if (y, d, s) not in have]
        extra = [f'{k[1]} Shift {k[2]}' for k in ks if k[1] not in cal]
        if gaps:
            out.append(f'\nMissing: {", ".join(gaps)}.')
        if extra:
            out.append(f'\nNot on the calendar recorded here: {", ".join(extra)}.')
        if not gaps and not extra and cal:
            out.append('\nComplete: every Paper-1 shift NTA held that year.')
        out.append('')

    open(os.path.join(ROOT, 'README.md'), 'w').write('\n'.join(out) + '\n')
    print(f'README.md written: {len(years)} years, {total} PDFs')

if __name__ == '__main__':
    main()
