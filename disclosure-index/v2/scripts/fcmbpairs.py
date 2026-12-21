import sys,re; sys.path.insert(0,'.')
from lib import *
for y in range(2013,2026):
    k=('fcmb',str(y))
    if k not in DOC: continue
    pg=pages(DOC[k])
    for i,t in enumerate(pg):
        m=re.search(r"(?i)\d+\s*Compliance With Banking",t)
        if m:
            blk=t[m.start():]+' '+(pg[i+1][:3500] if i+1<len(pg) else '')
            e=re.search(r"The penalties totall?ing[^.]*\.[^.]*\.",blk)
            if e: blk2=blk[:e.end()]
            else: blk2=blk[:6000]
            # cut at next numbered note
            e2=re.search(r"\s\d{2}\s+(?:Events after|Related part|Contingen|Comparativ|Subsequent|Prior|Dividend|Earnings)",blk2[100:])
            if e2: blk2=blk2[:100+e2.start()]
            pairs=re.findall(r"(?<![\d,.])(\d{1,2})\s+(\d{1,3}(?:,\d{3})*|\d+)(?![\d,])",blk2)
            ps=[(int(a),int(b.replace(',',''))) for a,b in pairs if int(a)<=40]
            print(y,'p',i+1,'n_pairs',len(ps),'sumN',sum(a for a,b in ps),'sumAmt',sum(b for a,b in ps),ps[:30])
            tt=re.search(r"The penalties totall?ing[^(]*",blk2); print('    stated:',tt.group(0)[:120] if tt else None)
            break
