#!/usr/bin/env python3
"""KBGDI v2 final verification (Stage 4: counts are derived from the summary, not hard-coded). Run: python3 verify_v2.py"""
import csv,sys,collections
import os
GOV=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','panel','governance')
L=list(csv.DictReader(open(GOV+'/kbgdi_items_long.csv',newline='')))
S=list(csv.DictReader(open(GOV+'/kbgdi_bank_year_summary.csv',newline='')))
NEW={'BSI-10','BSI-11','BSI-12','BSI-13','BCM-07','RSK-07','AUD-05'}
ok=True
def chk(name,cond,detail=''):
    global ok
    print(('PASS ' if cond else 'FAIL ')+name+(' '+str(detail) if detail else '')); ok&=bool(cond)
scored_keys={(s['bank'],s['year']) for s in S if s['status']=='scored'}
rows=[r for r in L if (r['bank'],r['year']) in scored_keys]
sc=[r for r in rows if r['score']!='']
NS=len(scored_keys)
chk('summary has one row per (bank,year), no duplicates',len({(x['bank'],x['year']) for x in S})==len(S),len(S))
chk('statuses are clean',all(x['status'] in ('scored','partial','blank_no_report','blank_2026_interim_only') for x in S),collections.Counter(x['status'] for x in S))
chk('scored bank-years',NS>=157,NS)
chk('total long rows = summary rows x 59',len(L)==len(S)*59,len(L))
chk('scored rows = scored bank-years x 59',len(sc)==NS*59 and len(rows)==NS*59,(len(sc),len(rows)))
chk('zero unclear / non 0-1 scores',all(r['score'] in ('0','1') for r in sc),collections.Counter(r['score'] for r in sc))
chk('ambiguity_flag in {0,1} on every scored row',all(r['ambiguity_flag'] in ('0','1') for r in sc))
keys=collections.Counter((r['bank'],r['year'],r['item']) for r in L)
chk('no duplicate (bank,year,item) keys',max(keys.values())==1)
chk('59 distinct items per bank-year',all(c==59 for c in collections.Counter((r['bank'],r['year']) for r in L).values()))
chk('every new-item row on scored bank-years is scored',all(r['score'] in ('0','1') for r in rows if r['item'] in NEW))
chk('FIN-06 penalty fields only on FIN-06 rows',all(r['penalty_count']=='' and r['penalty_amount_ngn']=='' for r in L if r['item']!='FIN-06'))
chk('"unclear" appears nowhere in score/flag columns',not any('unclear' in (r['score']+r['ambiguity_flag']).lower() for r in L))
by=collections.defaultdict(list)
for r in sc: by[(r['bank'],r['year'])].append(r)
def pf(a,b): return '' if not b else '%.2f'%(100.0*a/b)
def pct(a,b): return '' if not b else str(round(100.0*a/b,2))
bad=[]
for s in S:
    if s['status']!='scored': 
        if s['core41_score']!='': bad.append(('nonscored-has-score',s['bank'],s['year']))
        continue
    k=(s['bank'],s['year']); fy=int(s['year']); R=by[k]
    ones=lambda rs:sum(1 for r in rs if r['score']=='1')
    core=[r for r in R if r['in_core41']=='1']; br=[r for r in R if r['in_broader55']=='1']; leg=[r for r in R if r['item'] not in NEW]
    ap=lambda rs:[r for r in rs if r['year_required'].isdigit() and int(r['year_required'])<=fy]
    exp={'core41_n_scored':str(len(core)),'core41_score':pf(ones(core),len(core)),
         'core41_disclosure28_score':pf(ones([r for r in core if r['pillar']=='Disclosure']),len([r for r in core if r['pillar']=='Disclosure'])),
         'core41_practice6_score':pf(ones([r for r in core if r['pillar']=='Practice']),len([r for r in core if r['pillar']=='Practice'])),
         'core41_compliance7_score':pf(ones([r for r in core if r['pillar']=='Compliance']),len([r for r in core if r['pillar']=='Compliance'])),
         'core41_C':pf(ones(ap(core)),len(ap(core))),'broader55_score':pf(ones(br),len(br)),'full59_score':pf(ones(R),len(R)),
         'legacy52_score':pf(ones(leg),len(leg)),'KBGDI_T':pf(ones(leg),len(leg)),'KBGDI_C':pf(ones(ap(leg)),len(ap(leg))),
         'ambiguity_flag_count':str(sum(1 for r in R if r['ambiguity_flag']=='1')),
         'items_total':str(len(leg)),'items_scored_1':str(ones(leg))}
    for c,v in exp.items():
        if s[c]!=v: bad.append((k,c,s[c],v))
    f=[r for r in R if r['item']=='FIN-06'][0]
    if s['fin06_penalty_count']!=f['penalty_count'] or s['fin06_penalty_amount_ngn']!=f['penalty_amount_ngn']: bad.append((k,'fin06'))
chk('summary scores recompute exactly from long rows',not bad,bad[:5])
core_n=collections.Counter((r['bank'],r['year']) for r in L if r['in_core41']=='1')
chk('Core 41 = 28 D + 6 P + 7 C; Broader 55',all(v==41 for v in core_n.values()) and collections.Counter(r['pillar'] for r in L if r['bank']=='zenith' and r['year']=='2015' and r['in_core41']=='1')=={'Disclosure':28,'Practice':6,'Compliance':7} and sum(1 for r in L if r['bank']=='zenith' and r['year']=='2015' and r['in_broader55']=='1')==55)
chk('scored and partial/blank rows carry the right doc_type',all((x['doc_type']=='partial')==(x['status']=='partial') for x in S))
chk('doc_type preserved',all(s['doc_type'] in ('full annual report','financial-statements pack','interim','partial','') for s in S) and sum(1 for s in S if s['doc_type']=='full annual report')+sum(1 for s in S if s['doc_type']=='financial-statements pack')==NS and sum(1 for s in S if s['doc_type']=='financial-statements pack')>=13)
print('ALL CHECKS PASSED' if ok else 'SOME CHECKS FAILED'); sys.exit(0 if ok else 1)
