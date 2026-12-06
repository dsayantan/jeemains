"""Extract a paper's text in true reading order.

These papers are two-column, and plain `pdftotext` interleaves the columns.  The
question numbers come out 31, 32, 34, 33, 35 ... and, worse, each question's
body is scattered, so cutting the text between two markers yields a fragment:
measured on a sample, the median "question" recovered that way was 208
characters and many were nothing but the marker.

Cropping each page into left and right halves fixes the two-column papers and
breaks the single-column ones -- the crop puts the question numbers in one half
and their text in the other.  The collection contains both, and some files are
mixed (a two-column body with a full-width figure page).

So the layout is *measured* instead.  `pdftotext -bbox` gives every word's
rectangle; a page is two-column when there is a clear vertical gutter with no
words in it near the middle.  Words are then read column by column, top to
bottom -- which is what a person does.
"""
import re, subprocess
from collections import defaultdict
from xml.sax.saxutils import unescape

WORD = re.compile(
    r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>')
PAGE = re.compile(r'<page width="([\d.]+)" height="([\d.]+)">')

LINE_TOL   = 3.0     # words whose tops differ by less than this are one line
MIN_GUTTER = 12.0    # a narrower blank band is word spacing, not a column gap
MIDDLE     = (0.38, 0.62)   # the gutter must sit near the centre of the page


def _pages(pdf):
    out = subprocess.run(['pdftotext', '-bbox', pdf, '-'], stdout=subprocess.PIPE,
                         stderr=subprocess.DEVNULL, text=True).stdout
    for chunk in out.split('<page ')[1:]:
        m = PAGE.match('<page ' + chunk[:120])
        if not m:
            continue
        width = float(m.group(1))
        words = [(float(a), float(b), float(c), float(d), unescape(t))
                 for a, b, c, d, t in WORD.findall(chunk)]
        yield width, words


def _gutter(width, words):
    """x of the column gap, or None when the page is a single column."""
    if len(words) < 40:
        return None
    bins = [False] * 101                      # 1% of the page width each
    for x0, _, x1, _, _ in words:
        for i in range(max(0, int(100*x0/width)), min(100, int(100*x1/width)) + 1):
            bins[i] = True
    best, run_start = None, None
    for i in range(101):
        if not bins[i]:
            run_start = i if run_start is None else run_start
        else:
            if run_start is not None:
                best = max(best or (0, 0), (i - run_start, run_start), key=lambda r: r[0])
                run_start = None
    if run_start is not None:
        best = max(best or (0, 0), (101 - run_start, run_start), key=lambda r: r[0])
    if not best or best[0] == 0:
        return None
    span, start = best
    centre = (start + span/2) / 100
    if span * width / 100 < MIN_GUTTER or not (MIDDLE[0] <= centre <= MIDDLE[1]):
        return None
    return centre * width


def text(pdf):
    """Full document text, in reading order."""
    out = []
    for width, words in _pages(pdf):
        if not words:
            continue
        g = _gutter(width, words)
        cols = [[], []] if g else [[]]
        for w in words:
            cols[1 if (g and w[0] >= g) else 0].append(w)
        for col in cols:
            lines = defaultdict(list)
            for x0, y0, x1, y1, t in col:
                lines[round(y0 / LINE_TOL)].append((x0, t))
            for key in sorted(lines):
                out.append(' '.join(t for _, t in sorted(lines[key])))
    return '\n'.join(out)


def norm(s):
    """Collapse every run of whitespace to one space.

    Essential before any keyword match: lines break at word boundaries, so a
    paper reading "Moment of\\ninertia" does not match the pattern
    `moment of inertia` until this is done.
    """
    return ' '.join(s.split())


def plain_text(pdf):
    return subprocess.run(['pdftotext', pdf, '-'], stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL, text=True).stdout


def crop_text(pdf):
    """Left half then right half of every page, assuming two columns."""
    info = subprocess.run(['pdfinfo', pdf], stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL, text=True).stdout
    m = re.search(r'Page size:\s+([\d.]+) x ([\d.]+)', info)
    n = re.search(r'Pages:\s+(\d+)', info)
    if not m or not n:
        return ''
    w, h, pages = float(m.group(1)), float(m.group(2)), int(n.group(1))
    half, pad, out = w / 2, 8, []
    for p in range(1, pages + 1):
        for x in (0, half - pad):
            out.append(subprocess.run(
                ['pdftotext', '-f', str(p), '-l', str(p), '-x', str(int(x)), '-y', '0',
                 '-W', str(int(half + pad)), '-H', str(int(h) + 2), pdf, '-'],
                stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True).stdout)
    return '\n'.join(out)


METHODS = (('bbox', text), ('crop', crop_text), ('plain', plain_text))


def questions(pdf, expect=None, want_method=False):
    """-> [(qno, body)], whitespace normalised, from whichever layout reads best.

    All three extractions are tried and the *single* best is kept whole.  They
    are deliberately not merged question by question: the section-restart
    offsets differ between layouts, so merging by question number invents
    duplicates -- it turned a 25-question paper into 40.

    The layouts are ranked by **how close the question count is to the number the
    paper actually has**, and only then by body length.  Ranking on body length
    alone rewards exactly the wrong thing: the cropping method overlaps the two
    columns by a few points so that no glyph on the gutter is lost, which makes
    every body longer by bleeding in the neighbouring column's text.  Questions
    scored that way were being labelled from their neighbour's words.
    """
    from qsplit import split
    import statistics
    best, best_key, best_name = [], None, None
    for name, fn in METHODS:
        try:
            qs = [(n, norm(b)) for n, b in split(fn(pdf))]
        except Exception:
            continue
        if not qs:
            continue
        med = statistics.median(len(b) for _, b in qs)
        # Counts within two of the real paper are treated as equally good, so
        # that a layout which finds every question but only fragments of each
        # body does not beat one that is a question or two short but complete.
        miss = max(0, abs(len(qs) - expect) - 2) if expect else 0
        key = (miss, -med)
        if best_key is None or key < best_key:
            best, best_key, best_name = qs, key, name
    return (best, best_name) if want_method else best
