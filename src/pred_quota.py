#!/usr/bin/env python3
"""How the 150 prediction questions of each subject are shared out.

    python3 src/pred_quota.py            # print the table, write pred_quota.json

Chapter share = 0.7 x (mean of the 2025 and 2026 shares) + 0.3 x (mean of the
2022-24 shares), the chapters NTA dropped in 2024 removed and the rest
renormalised.  The back-test (src/backtest.py) showed that the heaviest
chapters of the earlier years carry most of the next year, and recent years are
the better guide to the post-reduction syllabus, hence the 70/30 blend.

Shares become counts by largest remainder, with at least one question for every
chapter whose blend is 0.5% or more.  Of each subject's 150, 30 are numerical
(Section B style) and 120 multiple choice, shared out the same way.

**Tiers.**  Questions are written chapter by chapter, most-recurrent type first.
The k-th question of a chapter has priority  share / (k + 1)  -- the first
question in a chapter is worth more than the sixth -- and the top 60 priorities
of the subject are Tier A, the next 60 Tier B and the last 30 Tier C.
"""
import json, os
from paper_pyq import DROPPED
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOTAL, NUM = 150, 30
TIERS = (60, 60, 30)


def largest(shares, total, floor=None):
    keys = list(shares)
    base = {k: int(shares[k] * total) for k in keys}
    if floor:
        for k in keys:
            base[k] = max(base[k], floor.get(k, 0))
    while sum(base.values()) < total:
        k = max(keys, key=lambda k: shares[k] * total - base[k]); base[k] += 1
    while sum(base.values()) > total:
        k = max((k for k in keys if base[k] > (floor or {}).get(k, 0)),
                key=lambda k: base[k] - shares[k] * total); base[k] -= 1
    return base


def quotas():
    w = json.load(open(os.path.join(ROOT, 'corpus', 'weightage.json')))
    out = {}
    for sub, d in w.items():
        sc = {}
        for c in d['chapters']:
            if c['chapter'] in DROPPED: continue
            y = c['by_year']
            rec = (y.get('2025', 0) + y.get('2026', 0)) / 2
            mid = sum(y.get(str(i), 0) for i in (2022, 2023, 2024)) / 3
            sc[c['chapter']] = 0.7 * rec + 0.3 * mid
        tot = sum(sc.values()); share = {k: v / tot for k, v in sc.items()}
        floor = {k: 1 for k, v in sc.items() if v >= 0.5}
        n = largest(share, TOTAL, floor)
        nn = largest({k: n[k] / TOTAL for k in n}, NUM, {})
        nn = {k: min(v, n[k]) for k, v in nn.items()}
        while sum(nn.values()) < NUM:
            k = max((k for k in n if nn[k] < n[k]), key=lambda k: n[k] - nn[k]); nn[k] += 1
        pri = sorted(((share[k] / (i + 1), k, i) for k in n for i in range(n[k])), reverse=True)
        tier = {}
        for r, (_, k, i) in enumerate(pri):
            tier[(k, i)] = 'A' if r < TIERS[0] else 'B' if r < TIERS[0] + TIERS[1] else 'C'
        out[sub] = {k: dict(total=n[k], num=nn[k], mcq=n[k] - nn[k],
                            share=round(100 * share[k], 1),
                            tiers=[tier[(k, i)] for i in range(n[k])])
                    for k in sorted(n, key=lambda k: -n[k])}
    return out


if __name__ == '__main__':
    q = quotas()
    json.dump(q, open(os.path.join(os.path.dirname(__file__), 'pred_quota.json'), 'w'), indent=1)
    for s, d in q.items():
        print(f"\n{s}: {sum(v['total'] for v in d.values())} questions, "
              f"{sum(v['num'] for v in d.values())} numerical")
        for k, v in d.items():
            t = ''.join(v['tiers'])
            print(f"  {k:52s} {v['share']:5.1f}%  {v['total']:3d} (mcq {v['mcq']:2d}, num {v['num']})  {t}")
