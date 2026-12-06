#!/usr/bin/env python3
"""Crop each question out of its paper as an image.

    python3 src/qimage.py <paper.pdf>        # try one, report what it found

**Why this exists.**  `pdftotext` cannot carry mathematics.  A square root, an
integral sign, a Greek letter, a fraction bar, a superscript -- all of them come
out as nothing, as a bare digit, or as a private-use glyph.  A question reading
"the value of x2 + 3 is" might be x squared or x times 2, and a solution full of
dropped operators is unreadable however carefully it is parsed.  No amount of
better text handling fixes that, because **the information is not in the text
layer**.

It is in the page.  So the question is cut out of the rendered page and shown as
the paper printed it: symbols, fractions, diagrams and all.  The extracted text
is kept alongside for searching and for the chapter classification, but what the
reader sees is the real thing.

How the crop is found, reusing `extract.py`'s measurements:

- `pdftotext -bbox` gives every word's rectangle, and `_gutter` says whether the
  page is one column or two and where the gap is.  These papers are mostly two
  column, and a crop that ignores that cuts through the middle of both.
- A question starts at a word that is just a number and a full stop sitting at
  the left edge of its column, and runs to the next such word in the same
  column, or to the bottom of it.
- The crop is widened by a small margin so no glyph on the edge is clipped, and
  rendered at 150 dpi, which is enough to read a subscript without making the
  files large.
"""
import os
import re
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extract import _gutter, _pages

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DPI = 150
OCR_DPI = 150          # what a scanned page is rendered at to be read
PAD_X, PAD_TOP, PAD_BOT = 6.0, 3.0, 3.0      # points
GAP = 2.5               # kept clear of the next question's first line, so a
                        # crop never shows a slice of its neighbour's stem
FOOTER = 52.0           # the running footer -- "JEE Exam Solution  www.esaral",
                        # a page number, an advertising band -- lives in the
                        # last three quarters of an inch.  The last question in
                        # a column otherwise runs to the foot of the page and
                        # swallows it.  Measured, not guessed: a 2025 Chemistry
                        # page sets its page number 42 points from the bottom,
                        # and a half-inch band left it in, which then dragged
                        # the crop down over an advertisement.
INNER = 10.0            # the crop stops this far short of the next column's
                        # own left edge
LEFT_EDGE = 26.0        # a question number sits within this many points of its
                        # column's left edge; anything further in is body text
# How a paper marks the start of a question.  The publishers do not agree:
# Allen and Aakash write "26." at the head of the column, eSaral writes "Q.61".
# A bare number is never accepted -- it has to carry either the Q or the stop,
# or every quantity in a solution becomes a question boundary.
QNO = re.compile(r'^(?:Q[.\s]?\s*(\d{1,3})\.?|(\d{1,3})[.)])$')


def qno(text):
    """The question number this word marks, or None."""
    m = QNO.match(text)
    return (m.group(1) or m.group(2)) if m else None


def _page_height(pdf):
    out = subprocess.run(['pdfinfo', pdf], stdout=subprocess.PIPE,
                         stderr=subprocess.DEVNULL, text=True).stdout
    m = re.search(r'Page size:\s+([\d.]+) x ([\d.]+)', out)
    return (float(m.group(1)), float(m.group(2))) if m else (595.0, 842.0)


def boundary(pages):
    """(gutter x, [column left edges]) for the whole document.

    Returns (None, []) if the document is one column.

    `extract._gutter` looks for a blank vertical band and on these papers often
    finds none -- a running header, a wide figure or a table spans the middle
    and fills the gap.  The question numbers are the better signal: each sits at
    the left edge of its own column, so their x positions cluster at one value
    per column.  On the 2026 Physics paper they cluster at 35 and 305 on every
    page while `_gutter` returns None for most of them.

    **It is measured once for the document, not once per page.**  A page carries
    only three or four question numbers, which is too few to cluster: one stray
    number inside a solution ("79." on a line of working) is then a third of the
    evidence and decides the answer.  Over nine pages the two real edges are
    seen thirty times and the strays are obviously strays.

    The other detail that cost an attempt: **the boundary goes just left of the
    right column, not halfway between the two left edges.**  Halfway between 35
    and 305 is 170, which is inside the left column's text and cuts every line
    of it in half.
    """
    width = max((w for w, _ in pages), default=0.0)
    if not width:
        return None, []
    xs = [n[0] for _, words in pages for n in words if qno(n[4])]
    if len(xs) < 6:
        return None, []
    bins = {}
    for x in xs:
        bins[int(x // 10) * 10] = bins.get(int(x // 10) * 10, 0) + 1
    # A real column is seen on most pages; a stray number inside a solution is
    # seen once or twice.  The bar is set against the *biggest* cluster rather
    # than against the total: a Mathematics paper whose solutions are full of
    # numbered steps has three times as many stray markers as a Physics one, and
    # a fraction-of-the-total threshold then rises above the right column's own
    # count and declares the paper single-column.
    top = max(bins.values())
    strong = {b: c for b, c in bins.items() if c >= max(3, 0.25 * top)}
    if not strong:
        return None, []
    # Choose the *pair* of clusters that best explains the page, rather than
    # the leftmost and the next one along.  A numbered list inside a solution
    # can cluster hard enough to pass the strength test -- a 2026 Mathematics
    # paper has five such at x=160 -- and taking the next strong bin to the
    # right then puts the gutter at a quarter of the page width.  Requiring the
    # gutter to land in the middle third and maximising the evidence behind it
    # picks 300 over 160 without any special case.
    best = None
    for lo in strong:
        for hi in strong:
            if hi <= lo + width * 0.15:
                continue
            e = hi - 12.0
            if not 0.30 < e / width < 0.70:
                continue
            score = strong[lo] + strong[hi]
            if best is None or score > best[0]:
                best = (score, lo, hi, e)
    def at(b):      # the bin is only accurate to 10 points; the numbers are not
        return min(x for x in xs if b <= x < b + 10)
    if best:
        _, lo, hi, e = best
        return e, [at(lo), at(hi)]
    return None, [at(min(strong))]      # a genuinely single-column paper


def columns(width, words, edge):
    """[(x0, x1)] for one page, preferring that page's own measured gutter."""
    g = _gutter(width, words)
    if g:
        return [(0.0, g), (g, width)]
    if edge and edge < width:
        return [(0.0, edge), (edge, width)]
    return [(0.0, width)]


def ocr_pages(pdf, dpi=OCR_DPI):
    """`_pages` for a paper that has no text layer: the same shape, from OCR.

    About a fifth of this collection is published as page images -- most of
    2022, some of 2023 and 2024.  `pdftotext` returns a few hundred characters
    of noise for those, so there are no word rectangles to find the question
    boundaries with and nothing can be cropped.  But the boundaries do not need
    *readable* text: they need to know where a short word that looks like "12."
    sits on the page, and OCR is good enough for that even where it is far too
    poor to quote.  So the page is rendered, read with tesseract's tsv output,
    and the boxes converted back into PDF points -- after which the ordinary
    column and region finding applies unchanged.

    Note what this does **not** do: the OCR text is used only to locate the
    question numbers.  What the reader sees is still the rendered page.
    """
    out, scale = [], 72.0 / dpi
    width = _page_height(pdf)[0]
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(['pdftoppm', '-r', str(dpi), '-gray', '-png', pdf,
                        os.path.join(td, 'p')], stderr=subprocess.DEVNULL)
        for f in sorted(os.listdir(td)):
            res = subprocess.run(
                ['tesseract', os.path.join(td, f), 'stdout', '--psm', '6',
                 'tsv'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                text=True).stdout
            words = []
            for line in res.splitlines()[1:]:
                c = line.split('\t')
                if len(c) < 12 or not c[11].strip():
                    continue
                try:
                    L, T, W, H = (int(c[6]), int(c[7]), int(c[8]), int(c[9]))
                except ValueError:
                    continue
                words.append((L * scale, T * scale, (L + W) * scale,
                              (T + H) * scale, c[11]))
            out.append((width, words))
    return out


def regions(pdf, pages=None):
    """[(page, x0, y0, x1, y1, qno)] -- one rectangle per question.

    Page numbers are 1-based, coordinates in PDF points with y from the top,
    which is what `pdftotext -bbox` reports and what the renderer needs.
    `pages` overrides where the word rectangles come from -- pass `ocr_pages`
    for a paper with no text layer.
    """
    pw, ph = _page_height(pdf)
    pages = list(pages if pages is not None else _pages(pdf))
    edge, lefts = boundary(pages)
    out = []
    for pno, (width, words) in enumerate(pages, 1):
        if not words:
            continue
        cols = columns(width, words, edge)
        for ci, (cx0, cx1) in enumerate(cols):
            col = [w for w in words if cx0 <= (w[0] + w[2]) / 2 < cx1]
            if not col:
                continue
            # The anchor is the column's *measured* left edge, not the leftmost
            # word in it.  A single wide word straddling the gutter -- a figure,
            # a table rule, a long formula -- puts min(w[0]) 70 points left of
            # where the question numbers actually sit, and then every one of
            # them fails the LEFT_EDGE test and the whole column is lost.
            inside = [l for l in lefts if cx0 <= l < cx1]
            left = inside[0] if inside else min(w[0] for w in col)
            # The crop runs from this column's own left edge to just short of
            # the next column's, rather than to the word-assignment boundary.
            # That boundary sits a little left of the right column's text so
            # that no word is mis-assigned, which is right for sorting words
            # and wrong for cutting pictures: cropping there shaves the tail of
            # every line of the left column into the right column's image.
            after = [l for l in lefts if l > left + 1]
            crop0 = max(0.0, left - PAD_X)
            crop1 = (after[0] - INNER) if after else width
            starts = sorted((w[1], qno(w[4])) for w in col
                            if qno(w[4]) and abs(w[0] - left) <= LEFT_EDGE)
            if not starts:
                continue
            # Where each question's own ink starts and stops.  Cutting at the
            # question number's own baseline is not enough: a stem that opens
            # with a stacked fraction has its numerator a whole line above the
            # number, and the crop then beheads it -- a 2023 Mathematics
            # question lost the two 1s over "tan 75" and "tan 105", which is the
            # entire difference between tan 75 and 1/tan 75.  So a question runs
            # from its topmost glyph to its lowest, and the padding is clamped
            # at the midpoint of the gap to the neighbour so two crops can never
            # overlap.
            segs = []
            for i, (y, label) in enumerate(starts):
                hi = starts[i + 1][0] - 2 if i + 1 < len(starts) else 1e9
                seg = [w for w in col
                       if y - 2 <= (w[1] + w[3]) / 2 < hi and w[1] < ph - FOOTER]
                if seg:
                    segs.append((min(w[1] for w in seg),
                                 max(w[3] for w in seg), label))
            for j, (t, b, label) in enumerate(segs):
                top, bot = t - PAD_TOP, b + PAD_BOT
                if j:
                    top = max(top, (segs[j - 1][1] + t) / 2)
                if j + 1 < len(segs):
                    bot = min(bot, (b + segs[j + 1][0]) / 2)
                if bot - top < 14:            # too thin to be a question
                    continue
                out.append((pno, crop0, max(0.0, top),
                            min(width, crop1), min(ph, bot), label))
    return out


def render(pdf, regs, outdir, prefix, dpi=DPI, quality=68):
    """Write one image per region.  -> {(page, qno): filename}

    `pdftoppm` crops itself (-x -y -W -H, in pixels at the output resolution),
    so the page is never materialised whole and no image tool is needed beyond
    poppler and Pillow.  The crop is rendered greyscale and saved as JPEG: these
    are black text on white, so colour buys nothing and costs three times the
    size.
    """
    from PIL import Image
    os.makedirs(outdir, exist_ok=True)
    scale = dpi / 72.0
    made = {}
    with tempfile.TemporaryDirectory() as td:
        for (pno, x0, y0, x1, y1, qno) in regs:
            w = int((x1 - x0) * scale)
            h = int((y1 - y0) * scale)
            if w < 40 or h < 20:
                continue
            stem = os.path.join(td, f'c{pno}_{qno}')
            subprocess.run(['pdftoppm', '-r', str(dpi), '-f', str(pno),
                            '-l', str(pno), '-gray', '-png',
                            '-x', str(int(x0 * scale)), '-y', str(int(y0 * scale)),
                            '-W', str(w), '-H', str(h), pdf, stem],
                           stderr=subprocess.DEVNULL)
            got = [f for f in os.listdir(td)
                   if f.startswith(os.path.basename(stem) + '-')]
            if not got:
                continue
            src = os.path.join(td, got[0])
            name = f"{prefix}-p{pno}-q{qno}.jpg"
            try:
                im = Image.open(src).convert('L')
                im.save(os.path.join(outdir, name), 'JPEG',
                        quality=quality, optimize=True)
                made[(pno, qno)] = name
            except Exception:
                pass
            os.remove(src)
    return made


if __name__ == '__main__':
    pdf = sys.argv[1]
    regs = regions(pdf)
    print(f"{len(regs)} question regions on {len({r[0] for r in regs})} pages")
    for r in regs[:8]:
        print(f"   p{r[0]} Q{r[5]:>4}  x {r[1]:6.1f}-{r[3]:6.1f}  y {r[2]:6.1f}-{r[4]:6.1f}")
    if '--render' in sys.argv:
        made = render(pdf, regs, '/var/tmp/qimg', 'test')
        tot = sum(os.path.getsize(os.path.join('/var/tmp/qimg', f))
                  for f in made.values())
        print(f"rendered {len(made)} images, {tot/1024:.0f} KB total, "
              f"{tot/max(len(made),1)/1024:.1f} KB each")
