"""Split combined JEE Main PDFs into per-subject PDFs.

Boundaries come from the subject headings printed in the PDF text ("PHYSICS",
"Phy Sec 1", "Mathematics Section A", ...).  A heading that sits partway down a
page means that page carries the tail of the previous subject as well, so the
page is included in BOTH parts rather than being cut in half.
"""
import subprocess, re, sys, os, json
from pypdf import PdfReader, PdfWriter

H = [('Mathematics', re.compile(r'^[ \t]*(?:MATH|MATHS|MATHEMATICS|Math|Maths|Mathematics)[ \t]*(?:Sec(?:tion)?[ \t]*[-–]?[ \t]*[AB0-9]?)?[ \t]*$', re.M)),
     ('Physics',     re.compile(r'^[ \t]*(?:PHY|PHYS|PHYSICS|Phy|Physics)[ \t]*(?:Sec(?:tion)?[ \t]*[-–]?[ \t]*[AB0-9]?)?[ \t]*$', re.M)),
     ('Chemistry',   re.compile(r'^[ \t]*(?:CHEM|CHEMISTRY|Chem|Chemistry)[ \t]*(?:Sec(?:tion)?[ \t]*[-–]?[ \t]*[AB0-9]?)?[ \t]*$', re.M))]

TOP = 0.15   # heading this far down the page or less == starts at the top

def page_texts(f, n):
    return [subprocess.run(['pdftotext','-f',str(p),'-l',str(p),f,'-'],
                           capture_output=True, text=True).stdout for p in range(1, n+1)]

def npages(f):
    return int(subprocess.run(['pdfinfo',f],capture_output=True,text=True).stdout.split('Pages:')[1].split()[0])

def starts(f, n, texts):
    """First occurrence of each subject heading -> (page, fraction down the page)."""
    out = {}
    for p, t in enumerate(texts, 1):
        for s, r in H:
            if s in out:
                continue
            m = r.search(t)
            if m:
                out[s] = (p, m.start()/max(len(t), 1))
    return out

def plan(f, cover=0):
    """-> [(subject, first_page, last_page)] 1-based inclusive, plus cover pages."""
    n = npages(f)
    texts = page_texts(f, n)
    st = starts(f, n, texts)
    if len(st) != 3:
        return None, n, st
    order = sorted(st.items(), key=lambda kv: (kv[1][0], kv[1][1]))
    segs = []
    for i, (subj, (pg, frac)) in enumerate(order):
        first = pg
        if i+1 < len(order):
            npg, nfrac = order[i+1][1]
            last = npg if nfrac > TOP else npg-1
        else:
            last = n
        if last < first:
            last = first
        segs.append((subj, first, last))
    return segs, n, st

def write(src, segs, outdir_for, base, cover=0, dry=False):
    rd = PdfReader(src)
    made = []
    for subj, a, b in segs:
        pages = list(range(1, cover+1)) + [p for p in range(a, b+1) if p > cover]
        pages = sorted(set(pages))
        d = outdir_for(subj)
        out = os.path.join(d, f"{base}-{subj}.pdf")
        if not dry:
            os.makedirs(d, exist_ok=True)
            w = PdfWriter()
            for p in pages:
                w.add_page(rd.pages[p-1])
            with open(out, 'wb') as fh:
                w.write(fh)
        made.append((subj, pages[0], pages[-1], len(pages), out))
    return made
