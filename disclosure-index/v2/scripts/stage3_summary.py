#!/usr/bin/env python3
"""KBGDI v2 Stage 3: rebuild kbgdi_bank_year_summary.csv from the 59-row long file.
Legacy columns are recomputed with the v1 formulas (and checked against the Stage 2 summary); v2 columns are appended."""
import csv,sys,collections
W='/workspace/kbgdi-v2-work'; GOV='/workspace/kurohana-data-repo/panel/governance'
NEW={'BSI-10','BSI-11','BSI-12','BSI-13','BCM-07','RSK-07','AUD-05'}
L=list(csv.DictReader(open(GOV+'/kbgdi_items_long.csv',newline='')))
old=list(csv.DictReader(open(W+'/stage2_summary.csv',newline='')))
by=collections.defaultdict(list)
for r in L: by[(r['bank'],r['year'])].append(r)
def pct(a,b): return '' if not b else str(round(100.0*a/b,2))
def pf(a,b): return '' if not b else '%.2f'%(100.0*a/b)
def app(r,fy):
    y=r['year_required']
    return y.isdigit() and int(y)<=fy
cols=list(old[0].keys())
NEWCOLS=['core41_n_scored','core41_score','core41_disclosure28_score','core41_practice6_score','core41_compliance7_score','core41_C_applicable_items','core41_C',
         'broader55_n_scored','broader55_score','full59_n_scored','full59_score','legacy52_score','ambiguity_flag_count','fin06_penalty_count','fin06_penalty_amount_ngn']
out=[]; changed=[]
for s in old:
    key=(s['bank'],s['year']); row=dict(s)
    for c in NEWCOLS: row[c]=''
    if s['status']=='scored':
        fy=int(s['year']); rows=[r for r in by[key] if r['score'] in ('0','1')]
        leg=[r for r in rows if r['item'] not in NEW]
        ones=lambda rs:sum(1 for r in rs if r['score']=='1')
        new={'items_total':str(len(leg)),'items_scored_1':str(ones(leg)),'items_unclear':'0','unclear_items':''}
        new['KBGDI_T']=pf(ones(leg),len(leg))
        ap=[r for r in leg if app(r,fy)]
        new['KBGDI_C_applicable_items']=str(len(ap)); new['KBGDI_C']=pf(ones(ap),len(ap))
        px=[r for r in leg if r['cgdi_topic_proxy_item']=='yes']
        new['KBGDI_CGDI_topics_proxy']=pct(ones(px),len(px)); new['proxy_items_unclear']='0'
        for cat in ['AUD','BCM','BSI','ESG','ETH','FIN','OWN','REM','RPT','RSK']:
            cs=[r for r in leg if r['category']==cat]; new['cat_'+cat]=pct(ones(cs),len(cs))
        for c,v in new.items():
            if row[c]!=v: changed.append((key,c,row[c],v))
            row[c]=v
        core=[r for r in rows if r['in_core41']=='1']; br=[r for r in rows if r['in_broader55']=='1']
        row['core41_n_scored']=str(len(core)); row['core41_score']=pf(ones(core),len(core))
        for lab,p in (('disclosure28','Disclosure'),('practice6','Practice'),('compliance7','Compliance')):
            ps=[r for r in core if r['pillar']==p]; row['core41_%s_score'%lab]=pf(ones(ps),len(ps))
        capp=[r for r in core if app(r,fy)]
        row['core41_C_applicable_items']=str(len(capp)); row['core41_C']=pf(ones(capp),len(capp))
        row['broader55_n_scored']=str(len(br)); row['broader55_score']=pf(ones(br),len(br))
        row['full59_n_scored']=str(len(rows)); row['full59_score']=pf(ones(rows),len(rows))
        row['legacy52_score']=pf(ones(leg),len(leg))
        row['ambiguity_flag_count']=str(sum(1 for r in rows if r['ambiguity_flag']=='1'))
        f=[r for r in by[key] if r['item']=='FIN-06'][0]
        row['fin06_penalty_count']=f['penalty_count']; row['fin06_penalty_amount_ngn']=f['penalty_amount_ngn']
    out.append(row)
with open(GOV+'/kbgdi_bank_year_summary.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=cols+NEWCOLS); w.writeheader(); w.writerows(out)
print('legacy-column changes vs stage 2:',len(changed))
for c in changed: print(c)
