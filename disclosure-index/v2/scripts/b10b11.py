import sys,json; sys.path.insert(0,'/workspace/kbgdi-v2-work')
from lib import *
from dirseq import best_window
from dens import densest
L=long()
A=json.load(open('/workspace/kbgdi-v2-work/seqall.json'))
NUM={'one':1,'two':2,'three':3,'four':4,'five':5,'six':6,'seven':7,'eight':8,'nine':9,'ten':10}
CNT=re.compile(r"\b(one|two|three|four|five|six|seven|eight|nine|ten|\d{1,2})\s*(?:\(\d+\))?\s*(?:other |of the (?:non-?executive directors|NEDs?) (?:are|is) )?(?:INEDs?\b|independent non-?\s?executive directors?|independent directors?|independent NEDs?|Non-?Executive \(?Independent\)? Directors?)",re.I)
def cnt_stmt(doc):
    out=[]
    for i,t in enumerate(pages(doc)[:200]):
        for m in CNT.finditer(t):
            v=m.group(1).lower(); v=int(v) if v.isdigit() else NUM[v]
            if 1<=v<=10: out.append((i+1,v,t[max(0,m.start()-80):m.end()+60]))
    return out
res={}
for k in KEYS:
    fy=int(k[1]); mn=2 if fy<=2019 else 3
    st=cnt_stmt(DOC[k]); v=A['|'.join(k)]
    I=v[2].count('I'); src=v[0]
    res['|'.join(k)]=dict(stmts=[(p,c) for p,c,_ in st][:6],I=I,src=src,n=len(v[2]),mn=mn)
json.dump(res,open('/workspace/kbgdi-v2-work/b10stm.json','w'))
man=[]
for ks,v in res.items():
    mn=v['mn']; best=max([c for p,c in v['stmts']],default=0)
    ok = best>=mn or (v['src']=='D' and v['I']>=mn)
    if not ok: man.append(ks.replace('|','')[:4]+ks[-2:]+'(%s/%d)'%(','.join(str(c) for p,c in v['stmts'][:3]),v['I']))
print(len(man),'manual'); print(' '.join(man))
