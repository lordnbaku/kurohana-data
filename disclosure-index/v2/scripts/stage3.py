#!/usr/bin/env python3
"""KBGDI v2 Stage 3: score the 7 new items + FIN-06 penalty fields, 59 rows per bank-year.
usage: stage3.py <bank,bank,...|all>   (reads stage2_long.csv snapshot, writes repo long csv)"""
import csv,json,re,sys,os
W='/workspace/kbgdi-v2-work'; sys.path.insert(0,W)
REPO='/workspace/kurohana-data-repo'
GOV=REPO+'/panel/governance'
CODER='Hoppi (v2 scoring 2026-12-21)'
NEW=['BSI-10','BSI-11','BSI-12','BSI-13','BCM-07','RSK-07','AUD-05']
reg={r['item_id']:r for r in csv.DictReader(open(REPO+'/disclosure-index/v2/kbgdi-v2-register.csv',encoding='utf-8-sig'))}
b10a=json.load(open(W+'/b10auto.json')); b10s=json.load(open(W+'/b10stm.json')); n5=json.load(open(W+'/new5.json'))
from fin6_manual import M as FIN6, NOTES as FIN6NOTES

# ---------- BSI-10 ----------
def mn_for(fy): return 3 if fy>=2020 else 2
# (score, flag, note)
O10={}
def o(bank,years,sc,fl,note):
    for y in years: O10[(bank,str(y))]=(sc,fl,note)
o('gtco',range(2021,2026),0,0,'HoldCo board: "Two (2) of the Non-Executive Directors are Independent Directors" (<3 required from FY2020)')
o('gtco',[2009,2010,2011],1,1,'Two independent directors stated; automatic count unreliable')
o('gtco',[2020],1,0,'Three INEDs on the bank board')
o('fidelity',[2020],0,0,'Two INEDs stated; third appointment in progress')
o('fidelity',[2021,2022,2023],1,0,'Three INEDs stated')
o('fidelity',[2024],1,1,'Three INEDs inferred from director list')
o('fidelity',[2025],0,1,'Two INEDs identified')
o('access',[2022,2023],1,0,'Three INEDs identified')
o('access',[2024],0,1,'Two INEDs identified (Jimoh, Bello-Ismail)')
o('access',[2025],1,0,'Three INEDs identified (Jimoh, Bello-Ismail, Olatokunbo)')
o('access',[2013],0,1,'FY2013 note lists a CBN penalty for "not appointing at least two independent directors"; treated as 0, flagged because the year-end board may differ')
o('access',[2009,2010,2011],0,1,'INED count not identifiable (or fewer than 2); flagged')
o('stanbic',[2009],0,1,'Only one INED named')
o('stanbic',[2015,2016,2018],1,1,'Two INEDs (Suleiman, Edozien)')
o('stanbic',[2017,2019],1,1,'Two INEDs identified; weak automatic evidence')
o('stanbic',[2020,2021,2022],0,0,'Two INEDs (3 required from FY2020)')
o('stanbic',[2023,2024,2025],1,1,'Third INED (Nwuneli, appointed 24 Mar 2023)')
o('fcmb',[2013,2014],0,1,'Fewer than 2 INEDs identified')
o('fcmb',[2015,2016,2017,2018,2019],1,1,'Two INEDs (Rewane, Odubogun)')
o('fcmb',[2020],0,1,'Two INEDs identified (3 required)')
o('fcmb',[2021],0,1,'INEDs not identified')
o('fcmb',[2022,2023,2024],1,1,'Three INEDs inferred from director list (Ijaiya, Sofowora, Ero); uncertain')
o('fcmb',[2025],0,1,'Fewer than 3 INEDs identified; uncertain')
o('union',[2009,2010,2011,2014,2015,2016],0,1,'INEDs not identified / fewer than 2')
o('union',[2020,2021],0,0,'Two INEDs stated (3 required)')
o('union',[2022],1,0,'Statement of three INEDs')
o('sterling',[2009],0,1,'INEDs not identified')
o('sterling',[2020,2021,2023],0,1,'Two INEDs identified (3 required)')
o('sterling',[2024,2025],1,1,'Three or more independent directors identified')
o('uba',[2009],0,1,'INEDs not identified')
o('uba',[2015,2016],1,1,'Two/three INEDs counted but not clearly named')
o('first',[2012],0,0,'Report records a breach: "no independent director"')
o('first',[2013],0,1,'One INED stated')
o('diamond',[2011],0,1,'Only one INED identified (Johnson, who resigned)')
def bsi10(k):
    bank,y=k; kk=bank+'|'+y; fy=int(y); a=b10a[kk]; mn=mn_for(fy)
    if (bank,y) in O10:
        sc,fl,nt=O10[(bank,y)]
        return sc,fl,'',  nt+' [minimum in force: %d]'%mn
    est=a['est']; sc=1 if est>=mn else 0
    robust = a['stmt']>=mn or (a['seqI']>=mn+1 and a['names']>=mn+1)
    fl=0 if (robust and sc==1) else 1
    src='stated count %d'%a['stmt'] if a['stmt'] else ('director/title sequence %d, names %d'%(a['seqI'],a['names']))
    return sc,fl,'','INED count %d from %s [minimum in force: %d]%s'%(est,src,mn,'' if sc else '; below minimum')
# ---------- BSI-11 ----------
N11={('zenith','2024'):14,('access','2025'):9,('uba','2014'):16,('uba','2015'):16,('uba','2017'):19,('uba','2020'):16,('uba','2024'):15,('uba','2025'):15,('first','2019'):10,('first','2020'):12,('fidelity','2023'):14,('union','2015'):17,
     ('gtco','2021'):6,('gtco','2022'):6,('gtco','2023'):6,('gtco','2024'):6,('gtco','2025'):6}
UNREL={('uba','2023'),('first','2018'),('fidelity','2024'),('fidelity','2025'),('stanbic','2025'),('fcmb','2025'),('union','2014'),('sterling','2009')}
def bsi11(k):
    bank,y=k; fy=int(y); lo,hi=(5,20) if fy<=2022 else (7,15)
    if k in UNREL:
        return 1,1,'','Directory count (%s) is outside the range or unreliable; assumed within %d-%d, flagged'%(b10s[bank+'|'+y]['n'],lo,hi)
    n=N11.get(k, b10s[bank+'|'+y]['n'])
    sc=1 if lo<=n<=hi else 0
    verified=k in N11
    fl=0 if (lo+2<=n<=hi-2) else 1
    if bank=='gtco' and fy in (2023,2024): fl=0
    return sc,fl,'','Board size %d at year end (%s) vs permitted range %d-%d'%(n,'statement/hand count' if verified else 'automatic directory count',lo,hi)+('; FY2023 first year tested against 7-15, board of 6 is below the minimum' if (bank=='gtco' and sc==0) else '')
# ---------- other five ----------
def other(k,item):
    x=n5['|'.join(k)][item]; sc,fl,pg,qt,nt=x
    if item=='BSI-12':
        sc=0; fl=1
        sep='separation' in nt and 'chair' in nt
        qt=(qt or '').split(' || ')[0] if ('chair/MD separation' in nt or nt.startswith('chair/MD')) else (qt or '')
        has_sep=bool(re.search(r'(?i)(separat|different|distinct)',qt)) and bool(pg)
        nt='Chairman/MD separation statement %s; no statement that family limits are met or that no director is related found; rubric needs both -> 0, flagged (no evidence either way)'%('found (p%s)'%pg if has_sep else 'not found')
        if not has_sep: pg=None; qt=''
    return sc,fl,pg,qt,nt

def fin6_fields(k):
    v=FIN6.get(k)
    return v
def run(banks):
    base=list(csv.DictReader(open(W+'/stage2_long.csv',newline='')))
    cols=list(base[0].keys())
    by={}
    order=[]
    for r in base:
        key=(r['bank'],r['year'])
        if key not in by: by[key]=[]; order.append(key)
        by[key].append(r)
    summ=list(csv.DictReader(open(W+'/stage2_summary.csv',newline='')))
    status={(s['bank'],s['year']):s['status'] for s in summ}
    out=[]
    for key in order:
        rows=by[key]; bank,y=key
        if bank in banks:
            scored=status[key]=='scored'
            doc=rows[0]['document']
            # FIN-06 fields
            for r in rows:
                if r['item']=='FIN-06' and scored:
                    v=FIN6.get(key)
                    if key==('first','2012'):
                        r['score']='1'; r['ambiguity_flag']='1'; r['v2_change']='recode:0->1'; r['pdf_page']='289'
                        r['quote']='A penalty of N2.1 million was paid by the Company for publishing a notice of the Court-Ordered Extraordinary General Meeting in respect of the business restructuring without prior consent from the Securities and Exchange Commission (SEC)'
                        r['coder']='Hoppi (v2 recode 2026-12-21)'
                        r['note']=(r['note']+'; ' if r['note'] else '')+'v1 scored 0 (not found); note 56 "Compliance with regulations" (p289) discloses a penalty, so FIN-06 = 1 (company-level note only)'
                    if v is not None and r['score']=='1':
                        r['penalty_count']='' if v[0] is None else str(v[0])
                        r['penalty_amount_ngn']='' if v[1] is None else str(v[1])
                        n=FIN6NOTES.get(key)
                        if n: r['note']=(r['note']+'; ' if r['note'] else '')+n
            # new rows
            for it in NEW:
                g=reg[it]
                nr={c:'' for c in cols}
                nr.update(bank=bank,year=y,document=doc,item=it,category=it.split('-')[0],pillar=g['primary_pillar'],
                          in_core41='1' if g['in_core_thesis_index']=='True' else '0',in_broader55='1' if g['in_broader_disclosure']=='True' else '0',
                          year_required=g['year_required'],cgdi_topic_proxy_item='no',cgdi_topic_area='')
                if scored:
                    if it=='BSI-10': sc,fl,pg,nt=bsi10(key)[0],bsi10(key)[1],bsi10(key)[2],bsi10(key)[3]; qt=''
                    elif it=='BSI-11': sc,fl,pg,nt=bsi11(key)[0],bsi11(key)[1],bsi11(key)[2],bsi11(key)[3]; qt=''
                    else: sc,fl,pg,qt,nt=other(key,it)
                    nr.update(score=str(sc),ambiguity_flag=str(fl),v2_change='new_item',pdf_page='' if pg is None else str(pg),quote=(qt or '')[:400],note=nt,coder=CODER)
                else:
                    nr['note']=rows[0]['note'] if rows[0]['note'] else ''
                rows.append(nr)
        out.extend(rows)
    with open(GOV+'/kbgdi_items_long.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=cols); w.writeheader(); w.writerows(out)
    print('rows',len(out))
if __name__=='__main__':
    arg=sys.argv[1]
    allb=['zenith','gtco','access','uba','first','fidelity','stanbic','fcmb','union','sterling','diamond']
    run(set(allb if arg=='all' else arg.split(',')))
