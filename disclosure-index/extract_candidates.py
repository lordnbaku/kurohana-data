import re, json, sys
sys.path.insert(0,'/workspace/kurohana-data/disclosure-index')
from items import ITEMS
DOCS = {
 'Zenith':'zenith_ar2025', 'GTCO':'gtco_fy25_ar', 'Access':'access_fy25_ar_full', 'UBA':'uba_fy25_ar',
 'First HoldCo':'first_fy25_fs', 'Fidelity':'fidelity_fy25_ar', 'Stanbic IBTC':'stanbic_fy25_ar_full',
 'FCMB':'fcmb_fy25_ar_full', 'Sterling':'sterling_fy25_ar_holdco', 'Wema':'wema_fy25_ar'}
out={}
for bank,doc in DOCS.items():
    pages=open(f'/workspace/kurohana-data/txt/{doc}.txt',errors='ignore').read().split('\f')
    res={}
    for it in ITEMS:
        pats=[re.compile(p.replace('fi','(?:fi|)').replace('fl','(?:fl|)'),re.I) for p in it['pat']]
        scored=[]
        for i,p in enumerate(pages):
            flat=re.sub(r'\s+',' ',p)
            hits=[len(pt.findall(flat)) for pt in pats]
            if sum(hits)==0: continue
            cover=sum(1 for h in hits if h)
            scored.append((cover, sum(hits), i+1))
        scored.sort(reverse=True)
        tops=[s[2] for s in scored[:4]]
        snips=[]
        for pg in tops[:2]:
            flat=re.sub(r'\s+',' ',pages[pg-1])
            for pt in pats:
                m=pt.search(flat)
                if m:
                    a=max(0,m.start()-70); snips.append(f'p{pg}: '+flat[a:m.end()+90]); break
        res[it['id']]=dict(npages=len(scored), tops=tops, snips=snips)
    out[bank]=dict(doc=doc, n=len(pages), items=res)
json.dump(out, open('/workspace/kurohana-data/disclosure-index/candidates.json','w'))
print('ok')
