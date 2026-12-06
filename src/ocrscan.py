import subprocess,glob,os,re,sys,tempfile,json
SUBJ={'MATHEMATICS':'Mathematics','MATHS':'Mathematics','PHYSICS':'Physics','CHEMISTRY':'Chemistry'}
res={}
for f in sorted(glob.glob('/home/sayantan/Ujaan/class12/JEEMAIN/_staging/2024/*.pdf')):
    n=int(subprocess.run(['pdfinfo',f],capture_output=True,text=True).stdout.split('Pages:')[1].split()[0])
    hits={}
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(['pdftoppm','-r','120','-gray','-png',f,os.path.join(td,'pg')],check=True)
        for p in range(1,n+1):
            png=os.path.join(td,f"pg-{p:02d}.png")
            if not os.path.exists(png):
                png=os.path.join(td,f"pg-{p}.png")
            if not os.path.exists(png): continue
            tsv=subprocess.run(['tesseract',png,'stdout','--psm','6','tsv'],capture_output=True,text=True).stdout
            H=None
            for line in tsv.splitlines()[1:]:
                c=line.split('\t')
                if len(c)<12: continue
                w=c[11].strip().upper().strip(':')
                if w in SUBJ:
                    top=int(c[7]); h=int(c[9]); page_h=None
                    hits.setdefault(SUBJ[w],(p,top))
    res[os.path.basename(f)]=(n,hits)
    print(os.path.basename(f), n, hits, flush=True)
json.dump({k:[v[0],{a:list(b) for a,b in v[1].items()}] for k,v in res.items()}, open('ocr2024.json','w'), indent=1)
