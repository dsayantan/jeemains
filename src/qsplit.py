"""Split a paper's extracted text into questions.

Grepping for question numbers does not work.  Four things get in the way, each
of which cost a large slice of the corpus before it was handled:

* **Numbering differs by year and source** -- 1-30, 31-60, 61-90, 1-25, 26-50,
  51-75, and some papers restart at 1 for Section B.
* **The solutions are full of numbered lines** -- step numbers, option counts,
  years, atomic numbers -- that look exactly like question markers.
* **The papers are two-column and pdftotext interleaves the columns**, so the
  numbers come out 31, 32, 34, 33, 35, 38, 36 ...  Present, but not increasing.
  Anything assuming document order is monotonic (longest-increasing-subsequence,
  or a consecutive-run walk) throws away a third to two-thirds of a real paper.
* **Questions whose stem is an image have no number in the text at all** --
  common in organic chemistry -- so the run of numbers has holes in it.

So: identity comes from the *value*, boundaries come from the *position*, the
accepted values are those sitting in a dense band (which tolerates the holes),
and a large backward jump is read as Section B restarting rather than as noise.
"""
import re

# Two Allen templates are in use: "61." at line start, and "Q.61" -- the second
# is why one 2023 Chemistry paper yielded nothing at all before it was added.
CAND = re.compile(r'(?m)^[ \t]*(?:(\d{1,3})[.)](?=[ \t]|$)|Q\.?[ \t]*(\d{1,3})\b)')
NEAR = 3      # a real question number has neighbours within +/- this
MIN_DENSITY = 3
RESTART = 5   # a drop bigger than this is a new section, not column interleaving
SECTION = 1000  # keeps Section B's numbering from colliding with Section A's

def dense(values):
    """Values that sit in a populated band -- the exam's own numbering."""
    s = set(values)
    return {v for v in s
            if sum((v + d) in s for d in range(-NEAR, NEAR + 1)) >= MIN_DENSITY}

def split(text):
    """-> [(qno, body)] in the order the questions appear on the page."""
    m = list(CAND.finditer(text))
    if not m:
        return []
    val = lambda x: int(x.group(1) or x.group(2))
    ok = dense(val(x) for x in m)
    if not ok:
        return []
    # Section B restarts at 1 in the Aakash papers, so its numbers collide with
    # Section A's.  Each new section is pushed up by SECTION so the two stay
    # distinct -- without this, merging the two column layouts by question
    # number silently loses a third of such a paper.
    out, seen, run_max, offset = [], set(), None, 0
    for x in m:
        n = val(x)
        if n not in ok:
            continue
        if run_max is not None and n < run_max - RESTART:
            seen, run_max = set(), None
            offset += SECTION
        key = n + offset
        if key in seen:
            continue
        seen.add(key)
        run_max = n if run_max is None else max(run_max, n)
        out.append((key, x.start()))
    out.sort(key=lambda p: p[1])
    return [(n, text[a: out[k+1][1] if k+1 < len(out) else len(text)])
            for k, (n, a) in enumerate(out)]
