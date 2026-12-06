#!/usr/bin/env python3
"""Chapter weightage, measured from the 2022-2026 papers only.

**The window is deliberate and is enforced here, not by what happens to be in
the corpus.**  The corpus runs 2019-2026; this reads the last five years because
NTA cut the syllabus for 2024 and the older papers still examine chapters that
no longer appear.  See WINDOW below.

    python3 src/weightage.py            # print the tables
    python3 src/weightage.py --json     # write corpus/weightage.json

Counted are the questions the signatures placed outright plus those whose tie
between two chapters the learned tie-break resolved -- 73-80% of the corpus.
See classify.py for why the 20-way model pass is not used.

Two honest limits on these numbers, both stated in the documents they feed:

* The signatures are right about **87%** of the time on a 60-question hand
  audit (Physics 80%, Chemistry 95%, Maths 85%); most of the misses come from
  the facing column bleeding into a question's text.
* The 20-27% that stay unplaced are **not spread evenly**.  A question whose
  stem is a diagram or is nearly all symbols carries few words to match on, so
  chapters made of such questions are undercounted.  The share below is
  therefore a share *of what could be placed*.
"""
import json, os, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chapters import CHAPTERS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER_Q = 25          # questions per subject in the current pattern

# The years this measurement is allowed to see.  The corpus now runs 2019-2026,
# and this window is NOT the whole of it on purpose.
#
# NTA cut the syllabus for the 2024 session, and the cut is visible in the
# corpus as a cliff between the 2023 and 2024 papers: Communication Systems,
# Solid State and Surface Chemistry, metallurgy, environmental chemistry and
# Mathematical Reasoning all go from a few per cent to zero and stay there.
# Counting 2019-2021 would bring those chapters back into a measurement that
# decides what a 2027 candidate revises first, and would dilute every chapter
# that is still examined.
#
# 2022 and 2023 are kept because they are post-pattern-change and their
# chapters, bar the five dropped ones, are the ones still set.  The mock papers
# narrow further still, to 2025-2026 -- see paper_pyq.py.
WINDOW = (2022, 2026)

# Banding is on the share of the paper, not on a rank, so a subject with many
# small chapters does not get a spuriously long "High" list.
def band(pct):
    return 'HIGH' if pct >= 6.0 else ('MEDIUM' if pct >= 3.0 else 'LOW')

def compute(rows=None, window=WINDOW):
    rows = rows or json.load(open(os.path.join(ROOT, 'corpus', 'classified.json')))
    if window:
        lo, hi = window
        rows = [r for r in rows if lo <= int(r['year']) <= hi]
    out = {}
    for subj in CHAPTERS:
        mine = [r for r in rows if r['subject'] == subj
                and r['how'] in ('signature', 'tie-break')]
        papers = len({(r['date'], r['shift']) for r in rows if r['subject'] == subj})
        n = len(mine)
        total_q = len([r for r in rows if r['subject'] == subj])
        per_ch = Counter(r['chapter'] for r in mine)
        by_year = defaultdict(Counter)
        for r in mine:
            by_year[r['year']][r['chapter']] += 1
        year_tot = {y: sum(c.values()) for y, c in by_year.items()}
        rowsout = []
        for ch in CHAPTERS[subj]:
            c = per_ch.get(ch, 0)
            pct = 100 * c / n if n else 0
            rowsout.append(dict(
                chapter=ch, count=c, pct=round(pct, 1), band=band(pct),
                per_paper=round(pct / 100 * PAPER_Q, 2),
                by_year={y: round(100 * by_year[y].get(ch, 0) / year_tot[y], 1)
                         for y in sorted(by_year) if year_tot[y]}))
        rowsout.sort(key=lambda d: -d['pct'])
        out[subj] = dict(classified=n, total=total_q, papers=papers,
                         coverage=round(100*n/max(total_q, 1), 1), chapters=rowsout)
    return out

def main():
    w = compute()
    for subj, d in w.items():
        print(f"\n{'='*74}\n{subj.upper()}   {d['classified']} of {d['total']} questions placed "
              f"({d['coverage']}%), {d['papers']} papers\n{'='*74}")
        print(f"{'#':>3} {'Chapter':44} {'Band':7} {'%':>5} {'Q/paper':>8}")
        for i, r in enumerate(d['chapters'], 1):
            print(f"{i:3} {r['chapter']:44} {r['band']:7} {r['pct']:5.1f} {r['per_paper']:8.2f}")
    if '--json' in sys.argv:
        json.dump(w, open(os.path.join(ROOT, 'corpus', 'weightage.json'), 'w'), indent=1)
        print("\nwritten to corpus/weightage.json")

if __name__ == '__main__':
    main()
