#!/usr/bin/env python3
"""Cut every question out of its paper as an image.

    python3 src/build_qimages.py            # the whole window
    python3 src/build_qimages.py --check    # match rate only, render nothing
    python3 src/build_qimages.py -j 8       # N papers at once (default: 6)

**Why.**  `pdftotext` cannot carry mathematics.  A square root, an integral, a
Greek letter, a fraction bar, a superscript -- each comes out as nothing, as a
bare digit, or as a private-use glyph, and a solution full of dropped operators
is unreadable however carefully it is parsed.  That is not a parsing problem:
**the information is not in the text layer at all.**  It is in the page.  So the
question is cut out of the rendered page and shown as the paper printed it,
symbols, diagrams, tables and all.  The extracted text stays alongside it for
searching and for the chapter classification.

**The scans are included.**  About a fifth of the collection is published as
page images -- most of 2022, some of 2023 and 2024 -- and those are the papers
whose extracted text is worst, so they are the ones that need this most.  They
have no text layer to find the question boundaries in, so the page is OCR'd for
the *positions* of the question numbers and cropped from that.  The OCR is never
shown; the crop is the page.

Images land in `site/qimg/<year>/<subject>/` and the manifest in
`corpus/qimages.json`, keyed exactly as the corpus keys a question --
`<subject>/<date>/<shift>/<qno>` -- so `build_pyq_pages.py` can look one up
without knowing anything about how it was cut.

**The question numbers need translating.**  A region is labelled with the number
the paper prints; the corpus labels Section B's questions with that number plus
1000, because Section B restarts at 1 and would otherwise collide with Section A
(see `qsplit.py`).  Regions are walked in reading order and a sharp drop in the
printed number is read as the section boundary, which is the same signal
`qsplit` uses.

**And the corpus's own numbering is sometimes wrong**, which the join has to
survive.  `qsplit` works on interleaved two-column text and on a 2023 Chemistry
paper it reads six spurious section restarts into a run of numbers that is
plainly 31 to 60, filing most of the paper as 1036, 1038, 1040 and so on.  The
regions, which are read off the page geometry rather than off the text order,
get that paper exactly right.  So a region offers both readings of its number --
with and without the thousand -- and takes whichever the corpus actually holds,
preferring its own, and never letting two regions claim one corpus row.
"""
import json, os, sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qimage import ocr_pages, regions, render

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WINDOW = (2022, 2026)
OUT = os.path.join(ROOT, 'site', 'qimg')


def numbered(regs):
    """[(region, corpus qno)] -- regions in reading order, sections resolved.

    A paper numbers its questions in one contiguous run, in reading order, and
    Section B sometimes restarts the run at 1.  The corpus pushes that second
    run up by 1000 so it cannot collide with the first (`qsplit.py`), and this
    has to reproduce the same decision from the page geometry.

    Two things make it harder than reading the numbers off in order:

    - **A stray marker.**  An OCR'd page turns a 7 in a solution into "1." at
      the head of a column, and a naive reading sees the numbering restart
      there.  A number that breaks the run on its own, with the run resuming
      straight after it, is dropped rather than believed.
    - **A restart has to look like one.**  A genuine Section B restart drops to
      a single digit and then counts up for several questions.  Requiring that
      -- rather than accepting any drop -- stopped a scanned 2022 Chemistry
      paper being filed as three sections, two of which did not exist.
    """
    order = sorted(regs, key=lambda r: (r[0], r[1], r[2]))
    vals = [int(r[5]) for r in order]
    keep = [True] * len(vals)
    # a lone number that breaks the run, with the run resuming after it
    for i in range(1, len(vals) - 1):
        if vals[i] < vals[i - 1] and vals[i + 1] > vals[i - 1]:
            keep[i] = False
    out, section, prev = [], 0, None
    for i, (r, v) in enumerate(zip(order, vals)):
        if not keep[i]:
            continue
        if prev is not None and v < prev:
            nxt = [u for j, u in enumerate(vals[i + 1:i + 5], i + 1) if keep[j]]
            restart = v <= 5 and len(nxt) >= 2 and nxt[0] > v and nxt[1] > nxt[0]
            if restart:
                section += 1000
            else:
                continue              # not a restart and not a lone stray
        out.append((r, v + section))
        prev = v
    return out


def matched(rel, have, regs=None):
    """[(region, corpus qno)] for one paper, joined to the corpus's numbering.

    `have` is the set of question numbers the corpus holds for this paper.  A
    region offers both readings of its printed number -- with and without the
    thousand that marks Section B -- and takes whichever the corpus actually
    holds, preferring its own; no two regions may claim the same corpus row.
    Regions whose number the corpus does not hold at all are dropped rather
    than guessed at.
    """
    keep, used = [], set()
    for r, q in numbered(regs if regs is not None else regions(rel)):
        alt = q - 1000 if q >= 1000 else q + 1000
        pick = next((c for c in (q, alt) if c in have and c not in used), None)
        if pick is None:
            continue
        used.add(pick)
        keep.append((r, pick))
    return keep


def papers():
    """[(relative path, is it a scan)] for every paper in the window."""
    fl = json.load(open(os.path.join(ROOT, 'corpus', 'filelist.json')))
    inwin = lambda r: WINDOW[0] <= int(r.split('/')[0]) <= WINDOW[1]
    return ([(r, False) for r in fl['text'] if inwin(r)]
            + [(r, True) for r in fl['scan'] if inwin(r)])


def one(job):
    """Cut up one paper.  -> (relative path, scan?, kept, found, {key: path})

    A module-level function taking one tuple, because that is what a process
    pool can pickle.  Papers are independent -- nothing is shared but the
    corpus, which is read-only -- so this parallelises exactly.  It is worth
    doing: the scans have to be rendered and OCR'd a page at a time, and in one
    process the whole collection takes about two hours.
    """
    rel, scan, have = job
    year, subject, base = rel.split('/')
    date, shift = base[:10], int(base[17])
    full = os.path.join(ROOT, rel)
    # A scanned paper has no text layer, so its word rectangles come from OCR
    # of the rendered page.  The OCR is used only to find the question numbers;
    # what the reader sees is still the page itself.
    regs = regions(full, ocr_pages(full) if scan else None)
    keep = matched(full, have, regs)
    out = {}
    if keep:
        names = render(full, [r for r, _ in keep],
                       os.path.join(OUT, year, subject), f"{date}-S{shift}")
        for r, q in keep:
            n = names.get((r[0], r[5]))
            if n:
                out[f"{subject}/{date}/{shift}/{q}"] = \
                    f"qimg/{year}/{subject}/{n}"
    return rel, scan, len(keep), len(regs), out


def main():
    check = '--check' in sys.argv
    jobs = 6
    if '-j' in sys.argv:
        jobs = int(sys.argv[sys.argv.index('-j') + 1])
    rows = json.load(open(os.path.join(ROOT, 'corpus', 'classified.json')))
    want = defaultdict(set)
    for r in rows:
        want[(r['subject'], r['date'], r['shift'])].add(r['qno'])

    todo = []
    for rel, scan in papers():
        _, subject, base = rel.split('/')
        todo.append((rel, scan, want[(subject, base[:10], int(base[17]))]))

    manifest, hit, miss, made = {}, 0, 0, 0
    if check:
        for rel, scan, have in todo:
            full = os.path.join(ROOT, rel)
            regs = regions(full, ocr_pages(full) if scan else None)
            keep = matched(full, have, regs)
            hit += len(keep)
            miss += len(regs) - len(keep)
            print(f"  {len(keep):3}{' ocr' if scan else '    '} {rel}",
                  flush=True)
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            for rel, scan, kept, found, out in ex.map(one, todo):
                hit += kept
                miss += found - kept
                made += len(out)
                manifest.update(out)
                print(f"  {kept:3}{' ocr' if scan else '    '} {rel}",
                      flush=True)

    print(f"\n{hit} regions matched a corpus question, {miss} did not "
          f"({hit/max(hit+miss,1)*100:.1f}% matched)")
    total = sum(len(v) for k, v in want.items()
                if WINDOW[0] <= int(k[1][:4]) <= WINDOW[1])
    print(f"{hit} of {total} corpus questions in the window have a region "
          f"({hit/max(total,1)*100:.1f}%)")
    if not check:
        json.dump(manifest,
                  open(os.path.join(ROOT, 'corpus', 'qimages.json'), 'w'))
        print(f"{made} images written to site/qimg/")


if __name__ == '__main__':
    main()
