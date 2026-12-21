import sys,json; sys.path.insert(0,'/workspace/kbgdi-v2-work')
from lib import *
from inedname import ined_names
L=long()
res=json.load(open('/workspace/kbgdi-v2-work/b10stm.json'))
out={}
for ks,v in res.items():
    k=tuple(ks.split('|')); fy=int(k[1]); mn=v['mn']
    c,f=ined_names(DOC[k])
    names=[n for n,x in c.items() if n not in ('chairman','be','director','four','executive','engr','the','its','of','board','non')]
    nm=len(names)
    stmt=max([x for p,x in v['stmts']],default=0)
    seqI=v['I'] if v['src']=='D' else 0
    est=max(stmt,seqI,nm)
    out[ks]=dict(stmt=stmt,seqI=seqI,names=nm,est=est,mn=mn,namelist=names[:8],namepage=min([f[n] for n in names],default=None))
json.dump(out,open('/workspace/kbgdi-v2-work/b10auto.json','w'))
man=[ks for ks,v in out.items() if v['est']<v['mn']]
print(len(man),'unresolved (est<min)')
print(' '.join(ks.split('|')[0][:4]+ks[-2:]+'(%d/%d/%d)'%(out[ks]['stmt'],out[ks]['seqI'],out[ks]['names']) for ks in man))
