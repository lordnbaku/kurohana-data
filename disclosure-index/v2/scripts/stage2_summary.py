import csv
from collections import defaultdict
G='/workspace/kurohana-data-repo/panel/governance/'
L=list(csv.DictReader(open(G+'kbgdi_items_long.csv')))
S=list(csv.DictReader(open('/workspace/kbgdi-v2-work/v1_summary.csv')))
by=defaultdict(list)
for r in L: by[(r['bank'],r['year'])].append(r)
fn=list(S[0].keys())
chg=0
for s in S:
    if s['status']!='scored': continue
    rows=by[(s['bank'],s['year'])]; fy=int(s['year'])
    one=[r for r in rows if r['score']=='1']
    s['items_scored_1']=str(len(one)); s['items_unclear']='0'; s['unclear_items']=''; s['proxy_items_unclear']='0'
    s['KBGDI_T']='%.2f'%round(100*len(one)/len(rows),2)
    app=[r for r in rows if r['year_required'] not in ('','None') and int(r['year_required'])<=fy]
    s['KBGDI_C_applicable_items']=str(len(app)); s['KBGDI_C']='%.2f'%round(100*sum(r['score']=='1' for r in app)/len(app),2)
    px=[r for r in rows if r['cgdi_topic_proxy_item']=='yes']
    s['KBGDI_CGDI_topics_proxy']=str(round(100*sum(r['score']=='1' for r in px)/len(px),2))
    for c in ['AUD','BCM','BSI','ESG','ETH','FIN','OWN','REM','RPT','RSK']:
        cr=[r for r in rows if r['category']==c]
        s['cat_'+c]=str(round(100*sum(r['score']=='1' for r in cr)/len(cr),2))
# verify against v1 when computed on v1 data was exact for T/C/proxy; check cat formula on original
with open(G+'kbgdi_bank_year_summary.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fn); w.writeheader(); w.writerows(S)
