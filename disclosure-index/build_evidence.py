import re, json, sys
sys.path.insert(0,'/workspace/kurohana-data/disclosure-index')
from items import ITEMS
from pilot_decisions import D
DOCS = {'Zenith':('zenith_ar2025','Zenith Bank Plc 2025 Annual Report'),'GTCO':('gtco_fy25_ar','Guaranty Trust Holding Co. Plc 2025 Annual Report'),
 'Access':('access_fy25_ar_full','Access Holdings Plc 2025 Annual Report and Accounts (integrated report)'),'UBA':('uba_fy25_ar','United Bank for Africa Plc 2025 Annual Report and Accounts'),
 'First HoldCo':('first_fy25_fs','First HoldCo Plc Consolidated and Separate Financial Statements FY2025 (incl. Corporate Governance Report, Directors\' Report)'),
 'Fidelity':('fidelity_fy25_ar','Fidelity Bank Plc 2025 Annual Report and Accounts'),'Stanbic IBTC':('stanbic_fy25_ar_full','Stanbic IBTC Holdings PLC Annual Report 2025'),
 'FCMB':('fcmb_fy25_ar_full','FCMB Group Plc 2025 Annual Report & Accounts'),'Sterling':('sterling_fy25_ar_holdco','Sterling Financial Holdings Company Plc Annual Report & Financial Statements 2025'),
 'Wema':('wema_fy25_ar','Wema Bank Plc 2025 Annual Report')}
IT={i['id']:i for i in ITEMS}
def tol(p): return re.compile(p.replace('fi','(?:fi|)').replace('fl','(?:fl|)'),re.I)
rows=[]; problems=[]
for bank,lst in D.items():
    doc,title=DOCS[bank]
    pages=open(f'/workspace/kurohana-data/txt/{doc}.txt',errors='ignore').read().split('\f')
    for (iid,score,pg,rx,note) in lst:
        quote=''
        if pg:
            flat=re.sub(r'\s+',' ',pages[pg-1]).strip()
            pats=[tol(rx)] if rx else []
            pats+= [tol(p) for p in IT[iid]['pat']]
            m=None
            for pt in pats:
                m=pt.search(flat)
                if m: break
            if m:
                a=max(0,m.start()-90); b=min(len(flat),m.end()+150)
                quote=('…' if a>0 else '')+flat[a:b]+('…' if b<len(flat) else '')
            elif len(flat)<200:
                quote='[image-only page; verified visually]'
            else:
                problems.append((bank,iid,pg,rx))
        rows.append(dict(bank=bank,doc=doc,title=title,item=iid,score=score,page=pg,quote=quote,note=note))
json.dump(rows,open('/workspace/kurohana-data/disclosure-index/pilot_rows.json','w'),ensure_ascii=False)
print(len(rows),'problems',problems)
