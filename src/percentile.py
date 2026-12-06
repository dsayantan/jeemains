# -*- coding: utf-8 -*-
"""Marks -> percentile for JEE Main, and what that estimate is worth.

**This is an estimate, and the page says so.**  A percentile is a rank among
everyone who sat that session; it cannot be computed from one candidate's score
without the whole cohort.  What *can* be done is to read a score off the
published marks-against-percentile tables for recent years, and that is what
this does.

The table below is the one NTA's results give rise to and which every coaching
site reproduces; it is taken from the two tables published for **JEE Main 2025**
and the **2026 expected** band, which agree with each other to within about
0.1 percentile over the whole range.  Rows are (marks at the top of the band,
percentile at the top of the band).  The curve is interpolated linearly between
them, which is accurate enough given that the real figure moves by a few
hundredths between shifts anyway.

Two things to keep in mind when reading the number:

- **It moves with the session.**  An easy shift pushes the whole curve right:
  the same 200 marks was about 99.75 in 2024 and about 99.78 in 2025.  So the
  page reports a band, not a point.
- **It assumes the paper is of NTA's standard.**  These papers are built to the
  measured chapter weightage of the 2025 and 2026 papers, but no mock is
  calibrated against a real cohort.  Treat the band as "roughly where this
  score would land", not as a prediction.

Rank is quoted too because it is what candidates actually think in, and because
a percentile above 99.9 is meaningless without one: 99.9 is still about 1,200
people ahead of you.
"""

# (marks, percentile, approximate All-India rank) -- JEE Main 2025, Paper 1 B.E./B.Tech
TABLE = [
    (300, 100.00000,        1),
    (281,  99.99989,       20),
    (271,  99.99468,       80),
    (263,  99.99099,       83),
    (250,  99.97721,      210),
    (241,  99.96016,      367),
    (231,  99.93498,      599),
    (221,  99.90111,      911),
    (211,  99.85162,     1367),
    (201,  99.79506,     1888),
    (191,  99.71083,     2664),
    (181,  99.59740,     3710),
    (171,  99.45694,     5003),
    (161,  99.27208,     6706),
    (151,  99.02861,     8949),
    (141,  98.73239,    11678),
    (131,  98.31741,    15501),
    (121,  97.81126,    20164),
    (111,  97.14293,    26321),
    (101,  96.20455,    34966),
    ( 91,  94.99859,    46076),
    ( 81,  93.47123,    60147),
    ( 71,  91.07213,    82249),
    ( 61,  87.51223,   115045),
    ( 51,  82.01606,   165679),
    ( 41,  73.28781,   246089),
    ( 31,  58.15149,   385534),
    ( 21,  37.69453,   608000),
    ( 11,  13.49585,   912001),
    (  0,   0.00000,  1400000),
]

# How far the curve itself moves between sessions, in percentile points.  Taken
# from the spread between the 2024, 2025 and 2026-expected tables at the same
# score; it is widest in the middle of the range, where the candidates are
# bunched most tightly.
def band(p):
    if p >= 99.9:
        return 0.02
    if p >= 99.0:
        return 0.08
    if p >= 97.0:
        return 0.20
    if p >= 90.0:
        return 0.50
    return 1.20


def estimate(marks):
    """(percentile, low, high, rank) for a total out of 300."""
    marks = max(0, min(300, marks))
    t = TABLE
    for i in range(len(t) - 1):
        hi_m, hi_p, hi_r = t[i]
        lo_m, lo_p, lo_r = t[i + 1]
        if lo_m <= marks <= hi_m:
            f = 0.0 if hi_m == lo_m else (marks - lo_m) / (hi_m - lo_m)
            p = lo_p + f * (hi_p - lo_p)
            r = lo_r + f * (hi_r - lo_r)
            b = band(p)
            return (round(p, 4), round(max(0.0, p - b), 4),
                    round(min(100.0, p + b), 4), int(round(r)))
    return (0.0, 0.0, 0.0, t[-1][2])


def js_table():
    """The same curve, for the page to evaluate in the browser."""
    return '[' + ','.join(f'[{m},{p},{r}]' for m, p, r in TABLE) + ']'


if __name__ == '__main__':
    for m in (300, 280, 250, 220, 200, 180, 160, 140, 120, 100, 80, 60, 40, 20, 0):
        p, lo, hi, r = estimate(m)
        print(f"{m:3d}/300  ->  {p:9.4f} percentile  ({lo:.3f}-{hi:.3f})   AIR ~{r:,}")
