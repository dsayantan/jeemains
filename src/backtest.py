"""Back-test: how predictable is a JEE Main year from the earlier years?
Train 2022..Y-1, test on Y. (1) chapter share, (2) near-duplicate questions."""
import json,re,collections as C,math,sys
d=json.load(open('corpus/classified.json'))
def stem(t):
    t=re.sub(r'^\d+\.\s*','',t); t=re.split(r'\(\s*[1Aa]\s*\)|Answer|Sol\.',t)[0]
    return t
def toks(t): return re.findall(r'[a-z]{3,}',t.lower())
def run(Y):
    out={}
    for s in ('Physics','Chemistry','Mathematics'):
        tr=[x for x in d if x['subject']==s and x['year']<Y and x.get('chapter')]
        te=[x for x in d if x['subject']==s and x['year']==Y and x.get('chapter')]
        ct=C.Counter(x['chapter'] for x in tr); ce=C.Counter(x['chapter'] for x in te)
        # per-year-weighted recency share vs flat share
        tot=sum(ct.values()); tt=sum(ce.values())
        chs=set(ct)|set(ce)
        mae=sum(abs(ct[c]/tot-ce[c]/tt) for c in chs)/2   # total-variation distance
        top=lambda c_,k:set(c for c,_ in c_.most_common(k))
        ov10=len(top(ct,10)&top(ce,10))
        # share of test questions lying in chapters that train ranked top-10 / top-15
        cov10=sum(ce[c] for c in top(ct,10))/tt; cov15=sum(ce[c] for c in top(ct,15))/tt
        # near duplicates
        df=C.Counter(); docs=[]
        for x in tr:
            tk=set(toks(stem(x['text']))); docs.append(tk); df.update(tk)
        N=len(docs); idf=lambda w: math.log(N/(1+df[w]))+1
        inv=C.defaultdict(list)
        for i,tk in enumerate(docs):
            for w in tk: inv[w].append(i)
        best=[]
        for x in te:
            q=set(toks(stem(x['text'])))
            if len(q)<8: continue
            sc=C.Counter()
            for w in q:
                if df[w] and df[w]<N*0.05:
                    for i in inv[w]: sc[i]+=idf(w)
            if not sc: best.append(0);continue
            i,_=sc.most_common(1)[0]
            a=docs[i]; wq=sum(idf(w) for w in q)
            best.append(sum(idf(w) for w in q&a)/max(wq,1e-9))
        n=len(best)
        out[s]=dict(n_test=tt,tv=round(mae,3),top10_overlap=ov10,cov10=round(cov10,3),cov15=round(cov15,3),
            q_scored=n,sim50=round(sum(b>=.5 for b in best)/n,3),sim70=round(sum(b>=.7 for b in best)/n,3),sim85=round(sum(b>=.85 for b in best)/n,3))
    return out
if __name__=='__main__':
    res={}
    for Y in (2025,2026):
        res[Y]=run(Y); print(Y)
        for s,v in res[Y].items(): print(' ',s,v)
    json.dump(res,open('src/pred_backtest.json','w'),indent=1)
