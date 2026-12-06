import os,sys,glob,json,re,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from split import plan, npages
from pypdf import PdfReader, PdfWriter

ROOT='/home/sayantan/Ujaan/class12/JEEMAIN'
ocr=json.load(open('ocr2024.json'))
report=[]

def emit(src, year, base, segs, cover=()):
    rd=PdfReader(src)
    for subj,a,b in segs:
        pages=sorted(set(list(cover)+list(range(a,b+1))))
        d=os.path.join(ROOT,str(year),subj); os.makedirs(d,exist_ok=True)
        out=os.path.join(d,f"{base}-{subj}.pdf")
        w=PdfWriter()
        for p in pages: w.add_page(rd.pages[p-1])
        with open(out,'wb') as fh: w.write(fh)
        report.append((year,base,subj,a,b,len(pages)))

# ---- 2024 April: subject headings sit at the top of a page (found by OCR) ----
for f in sorted(glob.glob(f'{ROOT}/_staging/2024/*.pdf')):
    bn=os.path.basename(f); n,h=ocr[bn]
    order=sorted(((s,v[0]) for s,v in h.items()), key=lambda x:x[1])
    segs=[(s,p,(order[i+1][1]-1 if i+1<len(order) else n)) for i,(s,p) in enumerate(order)]
    emit(f,2024,bn[:-4],segs)

# ---- 2025 (Aakash): page 1 is the cover/instructions, kept with every subject ----
for f in sorted(glob.glob(f'{ROOT}/_staging/2025/*.pdf')):
    segs,n,st=plan(f); assert segs, (f,st)
    segs=[(s,max(a,2),b) for s,a,b in segs]
    emit(f,2025,os.path.basename(f)[:-4],segs,cover=(1,))

# ---- 2026: headings fall mid-page, so a boundary page goes into both parts ----
for f in sorted(glob.glob(f'{ROOT}/_staging/2026/*.pdf')):
    segs,n,st=plan(f); assert segs, (f,st)
    emit(f,2026,os.path.basename(f)[:-4],segs)

# ---- keep the originals ----
for y in ('2024','2025','2026'):
    d=os.path.join(ROOT,y,'Full-Paper-All-Subjects'); os.makedirs(d,exist_ok=True)
    for f in glob.glob(f'{ROOT}/_staging/{y}/*.pdf'):
        os.replace(f,os.path.join(d,os.path.basename(f)))

for r in report: print(*r)
print("segments:",len(report))
