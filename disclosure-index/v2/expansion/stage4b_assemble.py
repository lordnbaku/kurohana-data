#!/usr/bin/env python3
"""KBGDI v2 Stage 4b: add the expansion banks (11 new banks + Diamond FY2009) to the long file and summary.
Inputs: machine_first_pass.json (regex first pass), fin06_manual.json (hand-read FIN-06), page text json (not committed).
Usage: stage4b_assemble.py <bank,bank,...>   (appends/replaces those banks; run rebuild_summary.py afterwards)"""
import csv,json,re,sys,os,collections
sys.path.insert(0,'/workspace/kbgdi-v2-expansion')
import docmap,scorable
REPO='/workspace/kurohana-data-repo'; GOV=REPO+'/panel/governance'; X='/workspace/kbgdi-v2-expansion'
CODER='Hoppi (v2 expansion 2026-12-21)'
NEW=['BSI-10','BSI-11','BSI-12','BSI-13','BCM-07','RSK-07','AUD-05']
M=json.load(open(X+'/machine.json')); F6=json.load(open(X+'/fin06.json'))
YEARS=list(range(2009,2027))
NAMES={'wema':'Wema Bank Plc','unity':'Unity Bank Plc','jaiz':'Jaiz Bank Plc','skye':'Skye Bank Plc','ecobankng':'Ecobank Nigeria Ltd','diamond':'Diamond Bank Plc',
 'afribank':'Afribank Nigeria Plc','bankphb':'Bank PHB Plc','finbank':'Finbank Plc','intercontinental':'Intercontinental Bank Plc','oceanic':'Oceanic Bank International Plc','spring':'Spring Bank Plc'}
BANKS=['wema','unity','jaiz','skye','ecobankng','afribank','bankphb','finbank','intercontinental','oceanic','spring']
# ---- manual BSI-10 / BSI-11 overrides: (score, flag, note) ----
O10={}
def o10(bank,years,sc,fl,note):
    for y in years: O10[(bank,y)]=(sc,fl,note)
o10('diamond',[2009],0,0,'Audit report p20: no independent directors at year end; two INEDs appointed only after 31 Dec 2009')
o10('ecobankng',[2009],1,1,'Report states compliance with a minimum of two INEDs; INEDs not individually counted')
o10('ecobankng',[2010],1,0,'INEDs named: Belonwu, Denloye')
o10('ecobankng',[2011],1,1,'States compliance with minimum of two INEDs during the year; two further INEDs appointed Feb 2012')
o10('jaiz',[2016,2017,2018,2019],1,0,'Two of the Non-Executive Directors are Independent Directors (stated)')
o10('jaiz',[2020],0,1,'INED count not located in text; two INEDs stated in FY2019 and FY2021; 3 required from FY2020')
o10('jaiz',[2021,2022,2023,2024],0,0,'Two INEDs stated; 3 required from FY2020')
o10('jaiz',[2025],1,0,'Three NEDs assume the INED role (named: Umar, Kolawole, Bello)')
o10('skye',[2011],1,0,'Second Independent Director appointed 23 Aug 2011 (p167)')
o10('skye',[2014],1,0,'Two Independent Non-Executive Directors stated (p23, p27)')
o10('unity',[2009],0,0,'Bank "in the process of nominating two" independent directors (p28)')
o10('unity',[2010,2011],1,1,'Two independent directors (Asabia, Ibrahim; appointed 2010/2011 per FY2013 report); inferred')
o10('unity',[2012],1,0,'Note: 2 of 11 NEDs are Independent Directors')
o10('unity',[2013],1,1,'Independent Directors Ibrahim and Asabia listed')
o10('unity',[2014],1,0,'Bank states compliance with CBN Code s.2.2 (at least two independent directors)')
o10('unity',[2016,2017],1,1,'Okagbue and Asabia identified as Independent Directors')
o10('unity',[2018],0,0,'Report says an additional Independent director is needed to reach two (p48)')
o10('unity',[2019,2020,2021,2022,2023],0,1,'Only one Independent Director (Okagbue) identified')
o10('wema',[2012],0,1,'No INED statement located; flagged')
o10('wema',[2015],1,0,'Two NEDs are Independent Directors (p10)')
o10('wema',[2016],1,0,'Independent Directors: 2 (board of 12)')
o10('wema',[2017,2018,2019],1,0,'Board table: 7 NEDs inclusive of 2 Independent Directors')
o10('wema',[2020,2021],0,0,'Board table: 7 NEDs inclusive of 2 Independent Directors; 3 required from FY2020')
o10('wema',[2022],1,0,'8 NEDs inclusive of 3 Independent Directors')
o10('wema',[2023],1,1,'Three INEDs indicated by the machine pass; not hand-confirmed')
o10('wema',[2024],1,0,'Board: 3 Independent Directors (p7)')
o10('wema',[2025],1,0,'Board: 3 Independent Directors (p7)')
O11={}
def o11(bank,years,sc,fl,note):
    for y in years: O11[(bank,y)]=(sc,fl,note)
for y,n in {2016:13,2017:14,2018:14,2019:15,2021:16,2022:16}.items(): o11('jaiz',[y],1,0,'Board size %d stated'%n)
for y,n in {2023:13,2024:12,2025:13}.items(): o11('jaiz',[y],1,0,'Board size %d (Chairman + %d members) vs 7-15'%(n,n-1))
for y,n in {2009:15,2010:14,2011:12}.items(): o11('ecobankng',[y],1,0,'Board comprised %d directors stated'%n)
o11('unity',[2009],1,0,'15-member Board stated'); o11('unity',[2010],1,0,'14-member Board stated'); o11('unity',[2012],1,0,'16/17-member Board stated')
o11('unity',[2018],1,0,'Nine directors during the year (p48)')
o11('skye',[2011],1,0,'Board comprised 15 stated (p164)')
for y,n in {2016:12,2017:12,2018:11,2019:11,2020:12,2021:12,2022:13,2024:13,2025:12}.items(): o11('wema',[y],1,0,'Board of %d directors stated'%n)
# ---- helpers ----
def pagesof(k): return [re.sub(r'\s+',' ',t) for t in json.load(open(X+'/pages/'+docmap.P[k]+'.json'))]
def first(pgs,pat,after=None,win=170):
    for i,t in enumerate(pgs):
        m=re.search(pat,t,re.I)
        if m: return i+1,'… '+t[max(0,m.start()-30):m.start()+win]
    return None,''
def circular(k):
    bank,fy=k; pgs=pagesof(k); out={}
    # FIN-01
    best=None; weak=None
    for i,t in enumerate(pgs):
        for m in re.finditer(r'(non[- ]?performing (loans|financing|credit|assets)|\bNPLs?\b|stage 3|impaired (loans|financing)|loans? (that are )?past due)',t,re.I):
            pre=t[max(0,m.start()-30):m.start()]
            if re.search(r'interest|income|provision|charge',pre,re.I): continue
            seg=t[m.start():m.start()+200]
            if not (re.search(r'\d{1,3}(,\d{3})+|\d+(\.\d+)?\s?%',seg)): continue
            strong=re.match(r'non|NPL|stage',m.group(0),re.I)
            hit=(i+1,'… '+t[max(0,m.start()-30):m.start()+150])
            if strong:
                if best is None: best=hit
            elif weak is None: weak=hit
        if best: break
    if best: out['FIN-01']=(1,0,best[0],best[1],'')
    elif weak: out['FIN-01']=(1,1,weak[0],weak[1],'only impaired / past-due loan figures located (no explicit NPL ratio); flagged')
    else: out['FIN-01']=(0,1,None,'','no loan-quality figures located (searched non-performing, impaired, past due); flagged')
    best=None
    for i,t in enumerate(pgs):
        for m in re.finditer(r'concentration',t,re.I):
            seg=t[max(0,m.start()-250):m.start()+400]
            if re.search(r'sector|geograph|industry',seg,re.I) and re.search(r'\d{1,3}(,\d{3})+',seg): best=(i+1,'… '+t[max(0,m.start()-30):m.start()+150]); break
        if best: break
    out['FIN-02']=(1,0,best[0],best[1],'') if best else (0,1,None,'','no sector/geographic credit concentration analysis located; flagged')
    ecl=sicr=stg=None
    for i,t in enumerate(pgs):
        if ecl is None and re.search(r'expected credit loss',t,re.I) and re.search(r'significant increase in credit risk',t,re.I) and re.search(r'stage (1|2|3)',t,re.I): ecl=(i+1,'… '+t[max(0,re.search(r'expected credit loss',t,re.I).start()-30):][:170])
    if ecl: out['FIN-05']=(1,0,ecl[0],ecl[1],'')
    else: out['FIN-05']=(0,0,None,'','ECL method with staging / significant increase in credit risk not found (%s)'%('pre-IFRS 9 incurred-loss basis' if fy<2018 else 'searched expected credit loss, stage, SICR'))
    best=None
    for i,t in enumerate(pgs):
        for m in re.finditer(r'capital adequacy ratio|CAR\b|risk[- ]weighted (capital )?ratio|capital adequacy',t,re.I):
            seg=t[m.start():m.start()+260]
            if re.search(r'\d+(\.\d+)?\s?%',seg) or re.search(r'\d{1,3}(\.\d+)?\s*(per ?cent)',seg,re.I): best=(i+1,'… '+t[max(0,m.start()-30):m.start()+160]); break
        if best: break
    if best:
        tier=any(re.search(r'tier (1|one|2|two|i)\b|regulatory capital|qualifying capital',t,re.I) for t in pgs)
        out['RSK-04']=(1,0 if tier else 1,best[0],best[1],'' if tier else 'ratio found; components of regulatory capital not clearly shown; flagged')
    else: out['RSK-04']=(0,1,None,'','no capital adequacy ratio located; flagged')
    return out

def bsi12(k):
    pgs=pagesof(k); A=B=None
    pa=r'no family ties|no (family )?relationship|(is|are) not related|not (a )?relative|nofamilyties'
    pb=r'(separate|distinct|seperate|different)[^.]{0,100}(managing director|MD|chief executive|CEO)|does not participate in (running|the daily|daily)|separation of (the )?(roles|functions|offices)|distinctandsep|doesnotparticipate'
    for i,t in enumerate(pgs):
        for form in (t, t.replace(' ','').lower()):
            ma=re.search(pa,form,re.I)
            if ma and re.search(r'chairman|board|directors?|hairman',form[max(0,ma.start()-400):ma.end()+300],re.I) and not re.search(r'insider|loans?|credit facilit',form[max(0,ma.start()-80):ma.end()+80],re.I):
                if A is None: A=(i+1,form[max(0,ma.start()-250):ma.end()+120])
            mb=re.search(pb,form,re.I)
            if mb and re.search(r'chairman|hairman',form[max(0,mb.start()-300):mb.end()+300],re.I):
                if B is None: B=(i+1,form[max(0,mb.start()-120):mb.end()+100])
    if A and B and abs(A[0]-B[0])<=3:
        return 1,0,A[0],'… '+A[1][-330:].strip(),'Chairman/MD separation (p%d) and no-family-ties statement (p%d) both found'%(B[0],A[0])
    return 0,1,None,'','Chairman/MD separation %s; no family/relations statement %s; rubric needs both -> 0, flagged'%('found' if B else 'not found','found' if A else 'not found')
# templates
L0=list(csv.DictReader(open(GOV+'/kbgdi_items_long.csv',newline='')))
cols=list(L0[0].keys())
tmpl={}
for r in L0:
    if r['bank']=='diamond' and r['year']=='2010': tmpl[r['item']]=r
ITEMS=[r['item'] for r in L0 if r['bank']=='diamond' and r['year']=='2010']
assert len(ITEMS)==59
def note_of(bank,year):
    for r in L0:
        if r['bank']==bank and r['year']==year: return r['note']
NOTE_BLANK=note_of('zenith','2009'); NOTE_PART=note_of('zenith','2013'); NOTE_INT=note_of('diamond','2026')
S0=list(csv.DictReader(open(GOV+'/kbgdi_bank_year_summary.csv',newline='')))
scols=list(S0[0].keys())
import openpyxl
inv={}
wb=openpyxl.load_workbook(REPO+'/panel/expansion/universe.xlsx',data_only=True)
for r in list(wb['Inventory'].iter_rows(values_only=True))[1:]:
    inv[(r[0],int(r[1][2:6]))]=r
PARTIAL_WHY={('skye',2009):'financial statements only (no governance report)',('skye',2010):'financial statements only (no governance report)',('skye',2012):'financial statements only (no governance report)',('skye',2013):'abridged audited statements only',('skye',2015):'financial statements only (no governance report)',('oceanic',2009):'accounts only (no governance report)',('oceanic',2010):'accounts only (no governance report)',('bankphb',2009):'abridged accounts only',('unity',2015):'financial statements only (no governance report)',('wema',2013):'financial statements only (no governance report)',('wema',2014):'financial statements only (no governance report)'}
def status_of(bank,y):
    k=(bank,y)
    if k in scorable.SCORED_SET: return 'scored'
    if k in scorable.PARTIAL: return 'partial'
    if bank=='jaiz' and y==2026: return 'blank_2026_interim_only'
    return 'blank_no_report'
def doc_info(k):
    bank,y=k; n=docmap.P[k]; pg=json.load(open(X+'/pages/'+n+'.json')); i=inv.get(k)
    ocr=''
    if i and i[9] and str(i[9]).lower().startswith(('yes','partly')): ocr=' OCR-read where pages are images (text quotes may reflect OCR).'
    return n,len(pg),ocr
PACKS={('jaiz',2020):'61-pp Annual Report and Accounts with committee reports but no corporate governance report',('wema',2012):'financial statements and directors report only; no corporate governance report'}
def doc_flag(k,st):
    bank,y=k; n,np_,ocr=doc_info(k)
    nm=NAMES[bank]
    extra=''
    if k==('wema',2012): extra=' (file labelled 2013 in the source set; contains FY2012 statements)'
    if k==('wema',2023): extra=' (corrected re-filed version, 240 pp, used rather than the 191-pp original)'
    if k==('unity',2014): extra=' (scanned; OCR run with ocrmypdf/tesseract)'
    if k==('unity',2011): extra=' (scanned, poor OCR; governance text partly garbled)'
    if k in PACKS: return '%s FY%d: %s (%d pp, %s). Scored as a financial-statements pack: governance items absent from the document score 0 by absence (flagged where machine-only).%s'%(nm,y,PACKS[k],np_,n,ocr)
    if st=='partial': return '%s FY%d: %s (%d pp, %s). No governance content to score.%s'%(nm,y,PARTIAL_WHY[k],np_,n,ocr)
    return '%s FY%d report (%d pp, %s)%s. Machine-assisted first pass (regex engine calibrated on 157 hand-coded first-wave bank-years) with manual checks on BSI-10, BSI-11 and FIN-06; unverified cells flagged.%s'%(nm,y,np_,n,extra,ocr)
def mk(bank,y,item,doc,**kw):
    t=tmpl[item]; r={c:'' for c in cols}
    for c in ('category','pillar','in_core41','in_broader55','year_required','cgdi_topic_proxy_item','cgdi_topic_area'): r[c]=t[c]
    r.update(bank=bank,year=str(y),document=doc,item=item); r.update(kw); return r
def build(bank,y):
    k=(bank,y); st=status_of(bank,y); rows=[]
    if st=='scored':
        n,np_,ocr=doc_info(k); doc=n; m=M['%s|%d'%k]; circ=circular(k)
        for it in ITEMS:
            new=it in NEW
            if it in circ: sc,fl,pg,qt,nt=circ[it]
            else:
                d=m[it]; sc,fl,pg,qt,nt=d['score'],d['flag'],d['page'],d['quote'],d['note']
            if it=='BSI-12': sc,fl,pg,qt,nt=bsi12(k)
            if it=='BSI-10' and k in O10: sc,fl,nt=O10[k][0],O10[k][1],O10[k][2]+' [min in force: %d]'%(3 if y>=2020 else 2); pg=None
            if it=='BSI-11' and k in O11: sc,fl,nt=O11[k][0],O11[k][1],O11[k][2]+' [range %s]'%('7-15' if y>=2023 else '5-20'); pg=None
            kw=dict(score=str(int(sc)),ambiguity_flag=str(int(fl)),pdf_page='' if pg in (None,'') else str(pg),quote=(qt or '')[:400],note=nt or '',coder=CODER,v2_change='new_item' if new else '')
            if it=='FIN-06':
                f=F6['%s|%d'%k]; kw['score']='1'; kw['ambiguity_flag']=str(f['flag'])
                kw['penalty_count']='' if f['count'] is None else str(f['count']); kw['penalty_amount_ngn']='' if f['amount'] is None else str(f['amount'])
                kw['note']=('Contravention note: '+f['note']) if f['note'] else 'Contravention note read'
                if f['flag']: kw['note']+='; flagged'
                pgs=pagesof(k); pp=None; qq=''
                for i,t in enumerate(pgs):
                    mm=re.search(r'did not (contravene|pay)|not contravene|has not contravened|contraven\w+ (of|the|certain|some|extant)|contraventions?\b[^.]{0,80}penalt|penalt\w+ (paid|due)|(CBN|regulatory) penalt',t,re.I)
                    if mm and (re.search(r'penalt|contravene|fine',t[mm.start():mm.start()+500],re.I)) and not re.search(r'dividend is not in contravention',t[mm.start()-60:mm.start()+60],re.I):
                        if re.search(r'\d{1,3},\d{3}|did not|not contravene|has not|nil',t[mm.start():mm.start()+500],re.I): pp=i+1; qq='… '+t[max(0,mm.start()-20):mm.start()+260]; break
                kw['pdf_page']='' if pp is None else str(pp); kw['quote']=qq[:400]
            rows.append(mk(bank,y,it,doc,**kw))
    else:
        for it in ITEMS:
            if st=='partial':
                if it in NEW: kw=dict(note=NOTE_PART)
                else: kw=dict(score='partial',orig_score_v1='partial',note=NOTE_PART)
                rows.append(mk(bank,y,it,'',**kw))
            else:
                rows.append(mk(bank,y,it,'',note=NOTE_INT if st=='blank_2026_interim_only' else NOTE_BLANK))
    return st,rows
scorable.SCORED_SET=set(scorable.SCORED)
def srow(bank,y,st):
    r={c:'' for c in scols}; r.update(bank=bank,year=str(y),status=st)
    if st=='scored':
        r['doc_type']='financial-statements pack' if (bank,y) in PACKS else 'full annual report'; r['document']=docmap.P[(bank,y)]; r['doc_flag']=doc_flag((bank,y),st)
    elif st=='partial':
        r['doc_type']='partial'; r['document']=''; r['doc_flag']=doc_flag((bank,y),st)
    elif st=='blank_2026_interim_only': r['doc_type']='interim'
    return r
if __name__=='__main__':
    banks=sys.argv[1].split(',')
    Lnew={};Snew={}
    for b in banks:
        ys=[2009] if b=='diamond' else YEARS
        for y in ys:
            st,rows=build(b,y); Lnew[(b,str(y))]=rows; Snew[(b,str(y))]=srow(b,y,st)
    # replace diamond 2009 in place, else append
    out=[];seen=set()
    for r in L0:
        key=(r['bank'],r['year'])
        if key in Lnew:
            if key not in seen: out.extend(Lnew[key]); seen.add(key)
        else: out.append(r)
    for key,rows in Lnew.items():
        if key not in seen: out.extend(rows)
    with open(GOV+'/kbgdi_items_long.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=cols); w.writeheader(); w.writerows(out)
    so=[];seen=set()
    for s in S0:
        key=(s['bank'],s['year'])
        if key in Snew: so.append(Snew[key]); seen.add(key)
        else: so.append(s)
    for key,s in Snew.items():
        if key not in seen: so.append(s)
    with open(GOV+'/kbgdi_bank_year_summary.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=scols); w.writeheader(); w.writerows(so)
    print('long rows',len(out),'summary rows',len(so),collections.Counter(s['status'] for s in Snew.values()))
