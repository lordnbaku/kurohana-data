import sys,json,re; sys.path.insert(0,'/workspace/kbgdi-v2-work')
from lib import *
L=long(); old=json.load(open('fin6.json'))
HEAD=re.compile(r"(?:compliance with (?:banking|regulat\w*|bofia)|contraventions?\b|infraction|penalt(?:y|ies)|fines?\b)",re.I)
def snip(k,n):
    b,y=k; kk='|'.join(k); pg=pages(DOC[k]); r=L[(b,y,'FIN-06')]
    p=int(r['pdf_page']) if (r['pdf_page'] or '').isdigit() else None
    cands=[]
    if p: cands+= [p,p+1,p-1]
    if old[kk]['page']: cands.append(old[kk]['page'])
    for q in cands:
        if not(1<=q<=len(pg)): continue
        t=pg[q-1]
        ms=[m for m in re.finditer(r"compliance with (?:banking|regulat)\w*|contraventions?\b|infraction",t,re.I)]
        for m in ms:
            s=t[max(0,m.start()-10):m.start()+n]
            c=re.search(r'\s\d{2}\.?\s+(?:Events|Prudential|Prior|Comparative|Related|Contingen|Subsequent|Litigation|Segment|Going|Restate|Financial|Dividend|Earnings|Capital|Compliance with (?:IFRS|the))',s[60:]); s=s[:60+c.start()] if c else s
            if re.search(r'penalt|fine|contraven|infraction|did not|nil|no ',s,re.I): return q,s
    return None,''
if __name__=='__main__':
    bank=sys.argv[1]; n=int(sys.argv[2])
    for k in KEYS:
        if k[0]!=bank: continue
        q,s=snip(k,n); print('##',k[0][:4],k[1],'p%s'%q,s.replace('\n',' '))
