#!/usr/bin/env python3
"""KBGDI v2: rebuild kbgdi_bank_year_summary.csv from kbgdi_items_long.csv (all scores recomputed from the long file).
Status / doc_type / document / doc_flag are taken from the existing summary rows (new bank-years are appended to the summary by the scoring scripts before this runs).
Legacy columns use the v1 formulas; v2 columns include core41_ex_bsi12_score (40-item sensitivity: Core 41 without BSI-12)."""
import csv,sys,collections,os
GOV=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','panel','governance')
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
import items as I
NEW=set(I.NEW_ITEMS); EXB=set(I.CORE40_EX_BSI12_CODES)
L=list(csv.DictReader(open(GOV+'/kbgdi_items_long.csv',newline='')))
old=list(csv.DictReader(open(GOV+'/kbgdi_bank_year_summary.csv',newline='')))
cols=list(old[0].keys())
EXC='core41_ex_bsi12_score'
if EXC not in cols: cols.insert(cols.index('core41_score')+1,EXC)
by=collections.defaultdict(list)
for r in L: by[(r['bank'],r['year'])].append(r)
def pct(a,b): return '' if not b else str(round(100.0*a/b,2))
def pf(a,b): return '' if not b else '%.2f'%(100.0*a/b)
def app(r,fy):
    y=r['year_required']; return y.isdigit() and int(y)<=fy
out=[]
for s in old:
    key=(s['bank'],s['year']); row={c:s.get(c,'') for c in cols}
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
        row.update(new)
        core=[r for r in rows if r['in_core41']=='1']; br=[r for r in rows if r['in_broader55']=='1']
        row['core41_n_scored']=str(len(core)); row['core41_score']=pf(ones(core),len(core))
        c40=[r for r in core if r['item'] in EXB]
        row[EXC]=pf(ones(c40),len(c40))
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
chg=[(r['bank'],r['year'],c) for r,o in zip(out,old) for c in cols if c!=EXC and r[c]!=o.get(c,'')]
with open(GOV+'/kbgdi_bank_year_summary.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=cols); w.writeheader(); w.writerows(out)
print('rows',len(out),'changes to pre-existing columns:',len(chg),chg[:5])
