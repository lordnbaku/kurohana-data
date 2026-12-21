import csv,re,json,sys
sys.path.insert(0,'/workspace/kurohana-data-repo/disclosure-index')
import items as I
G='/workspace/kurohana-data-repo/panel/governance/'
PG='/workspace/kurohana-data/gov_p2/pages/'
L=list(csv.DictReader(open('/workspace/kbgdi-v2-work/v1_items_long.csv')))
S=list(csv.DictReader(open(G+'kbgdi_bank_year_summary.csv')))
doc_of={(s['bank'],s['year']):s['document'] for s in S}
def rng(a,b): return [str(y) for y in range(a,b+1)]
D={}   # (bank,year,item) -> (score,flag,note)
def setd(bank,years,item,score,flag,note):
    for y in years: D[(bank,str(y),item)]=(score,flag,note)
R_BSI09_ONE='v2 bright-line BSI-09: overall statement of compliance level with an applicable code (qualified wording counts) = 1.'
# ---- BSI-09
setd('gtco',[2009],'BSI-09',0,0,'v2: evaluator comments on board structure/ratio only and rates performance; no overall compliance conclusion -> 0 (rubric: FY2009-style structure-only cells = 0).')
setd('gtco',[2017,2018],'BSI-09',0,1,'v2: evaluator conclusion ("largely complied"/"except as noted") covers s.2.8.3 (board appraisal) only; one provision only -> 0 (rubric). Flagged: qualified wording.')
setd('access',[2010],'BSI-09',0,0,'v2: consultant covers board composition/structures only; no overall compliance level -> 0.')
setd('access',[2018,2019],'BSI-09',1,1,'v2: evaluator reproduced in report says the Board "has largely complied" with the CBN Code 2014 (and SEC Code) -> 1 (qualified wording counts); flagged.')
setd('access',[2024],'BSI-09',0,1,'v2: visible EY statement covers CBN CGG 2023 ss.10.1/10.3 and NCCG 14.1/15.1 (evaluation provisions) only -> 0 (one-provision rule). The same page carries overlaid prior-year text ("largely complied ... CCG 2014 ... 31 December 2018"), which the rubric expected to read as 1; flagged for review.')
setd('uba',[2009],'BSI-09',0,0,'v2: evaluator gives negative assurance only and the board gives no overall compliance statement -> 0 (rubric).')
setd('first',[2012],'BSI-09',1,1,'v2: statement of compliance with the SEC Code save for a stated breach (minimum independent directors) = "complied except for ..." -> 1 (rubric); flagged.')
setd('first',[2013,2020,2023],'BSI-09',1,1,'v2: external appraisal (KPMG/PwC) reproduced in the report concludes practices "largely" comply with the key provisions of the codes -> 1 (qualified wording counts); flagged.')
setd('fidelity',[2015,2016,2017,2018,2021,2022,2023,2024,2025],'BSI-09',1,1,'v2: consultant conclusion reproduced in the report: practices "largely in compliance" with the key provisions of the codes -> 1 (qualified wording counts); board itself says it strives to comply. Flagged.')
setd('stanbic',[2009],'BSI-09',1,1,'v2: report states "The group complies with all applicable legislation, regulations, standards and codes" and "fully complied" with the CBN Code on independent directors -> overall compliance statement = 1; flagged (group-level wording).')
setd('stanbic',[2017,2019,2020,2021],'BSI-09',1,1,'v2: external evaluator conclusion reproduced in the report ("complied to a large extent" / "significantly" / "largely complied") with the applicable code -> 1 (qualified wording counts); flagged.')
setd('fcmb',[2013,2014,2015],'BSI-09',1,1,'v2: PwC evaluator conclusion reproduced in the report: Board "has substantially complied" with the Codes -> 1 (qualified wording counts); flagged.')
setd('union',[2022],'BSI-09',1,1,'v2: DCSL evaluator conclusion reproduced in the report: Union Bank "has substantially complied" with the SEC/NCCG/CBN codes -> 1; flagged.')
setd('sterling',[2016,2017,2018,2019,2020,2021,2023],'BSI-09',1,1,'v2: governance report opens with "The Bank/Company complies with the relevant provisions of" the SEC/FRCN/CBN codes (a present-tense compliance statement, not "ensures"); no departures discussed -> 1; flagged (maker of statement and departures not stated).')
setd('sterling',[2022,2024,2025],'BSI-09',0,1,'v2: wording is "The Bank ensures compliance with the relevant provisions" = commitment/intention, not a level of compliance -> 0 (rubric: "ensures compliance"); flagged.')
# ---- AUD-02
setd('uba',[2021,2022],'AUD-02',0,0,'v2: only an approved "Group Audit Plan and Budget" that does not say it is the internal audit plan, and no other substantive internal audit description found in the report (re-searched) -> 0 (rubric).')
# ---- RPT-01
setd('zenith',rng(2016,2023),'RPT-01',0,0,'v2: "all contracts with related parties ... conducted at arm\'s length" with no procedure -> 0 (rubric: Zenith pattern).')
setd('uba',[2016],'RPT-01',0,0,'v2: arm\'s-length statement only, no review/approval procedure -> 0 (rubric).')
setd('gtco',[2021],'RPT-01',0,1,'v2: AGM notice general mandate limited only to revenue/trading-nature or day-to-day transactions; no arm\'s-length, review or abstention conditions stated -> 0 (rubric: general mandate without conditions); flagged.')
setd('gtco',[2023],'RPT-01',1,1,'v2: AGM notice (p10, "Voting by Interested Persons") states interested persons undertake that proxies/associates abstain on the related party mandate resolution (NGX Rule 20.8(h)) -> 1 (abstention, rubric (b)); earlier note missed this paragraph. Flagged.')
setd('fidelity',[2011]+rng(2013,2025),'RPT-01',0,1,'v2: directors report only says related party transactions were disclosed to the Board (and, from FY2022, at arm\'s length): disclosure, not a review/approval procedure -> 0. Flagged: the Board Credit Committee terms of reference also "consider and recommend for full Board approval any Director, Shareholder and Insider-Related credits", which would meet rubric (a) if counted for credits (not applied panel-wide; see README edge cases).')
# ---- other items
Z=lambda bank,years,item,sc,fl,note: setd(bank,years,item,sc,fl,note)
Z('zenith',[2014,2015,2016],'OWN-02',0,1,'v2: table covers direct interests only; binary rule needs direct and indirect interests -> 0; flagged.')
Z('zenith',[2016,2017],'ESG-01',0,1,'v2: short sustainability note with a website reference only (website does not count) -> 0; flagged.')
Z('uba',[2009,2010,2011],'ESG-01',1,1,'v2: CSR/sustainable development report with environmental and social performance narrative counts as an ESG performance statement (same basis as Diamond FY2012-FY2018 CSR sections scored 1) -> 1; flagged (no NSBP statement; NSBP only issued 2012).')
Z('zenith',[2023],'ESG-02',0,1,'v2: only says human rights impacts are assessed within E&S impact assessments; no E&S risk management system for lending described -> 0; flagged.')
Z('uba',[2012],'ESG-02',0,1,'v2: lists an Environmental Risk Management Policy and sustainable lending as concepts without describing the lending E&S assessment -> 0; flagged.')
Z('gtco',rng(2009,2015),'ETH-03',0,0,'v2: code applies to employees only; no statement that it applies to directors (binary rule needs directors and staff) -> 0.')
Z('access',[2009],'ETH-03',0,0,'v2: code of conduct for staff only; no statement that it applies to directors -> 0.')
Z('uba',[2021],'ETH-03',0,1,'v2: code mentioned only within the staff grievance mechanism; whether it applies to directors not stated -> 0; flagged.')
Z('first',[2012,2013,2014,2020],'ETH-03',0,1,'v2: no clear statement that a general code of conduct applies to directors and staff (only a securities-dealing code for directors / jumbled staff-code text) -> 0; flagged.')
Z('first',[2023],'ETH-03',0,0,'v2: code of conduct and conflict-of-interest policies are described for employees only; directors have only a securities-dealing code -> 0.')
Z('uba',[2009],'RSK-05',1,1,'v2: operational loss table discloses internal and external fraud losses in N million (rule is "number and/or amount of frauds and forgeries") -> 1; flagged (no case counts).')
Z('first',[2014],'RSK-05',0,1,'v2: the fraud table covers a subsidiary (apparently the mortgage business), not the reporting group -> 0; flagged.')
Z('uba',[2011,2012,2013],'OWN-01',0,1,'v2: report gives holdings of 10% and above only (or that none holds 10%); the rule needs the 5% threshold -> 0; flagged.')
Z('uba',[2011,2020],'RSK-06',0,1,'v2: passing mention of the business continuity plan (effective in 2011 / invoked for COVID-19 in 2020) with no framework description -> 0; flagged.')
Z('first',[2020,2021,2023],'RSK-06',0,1,'v2: business continuity management is listed as a risk / one-line mitigant; no framework described -> 0; flagged.')
Z('uba',[2011,2012],'ETH-01',0,0,'v2: whistle-blowing policy only named in a list of policies -> 0 (passing mention).')
Z('uba',[2016,2017],'ETH-01',0,1,'v2: whistle-blowing channel only listed within the complaints channels, no policy described -> 0; flagged.')
Z('stanbic',[2016],'ETH-01',0,1,'v2: whistleblowing structure listed only in the consultant report; policy not described -> 0; flagged.')
Z('uba',[2014,2016,2017,2020],'ESG-04',0,1,'v2: carbon-footprint / emissions-reduction narrative without climate governance, risk or metrics -> 0; flagged.')
Z('first',[2013,2014,2015,2018,2019,2020,2021,2022,2023,2024],'ESG-04',0,1,'v2: NSBP footprint / commitment to reduce GHG emissions or climate-finance mentions without climate governance, risks or metrics -> 0; flagged (voluntary item).')
Z('stanbic',[2020],'ESG-04',0,1,'v2: clean-energy finance for climate mitigation/adaptation only; no climate risk, governance or metrics -> 0; flagged.')
Z('uba',[2019],'BCM-04',0,1,'v2: a Board Governance Committee exists but no nomination/governance mandate is described -> 0; flagged.')
Z('sterling',[2009,2010,2011,2012,2013],'BCM-04',0,1,'v2: no committee named or described as nomination/governance (Board Establishment Committee, mandate not stated) -> 0; flagged.')
Z('sterling',[2014,2015],'BCM-05',0,1,'v2: no committee named or described as remuneration committee (Board Governance and Nominations Committee, remuneration not mentioned) -> 0; flagged.')
Z('stanbic',[2015,2016,2017,2018,2019,2020,2021,2022,2023,2024],'BCM-06',0,0,'v2: board credit committee only named; rule needs composition and responsibilities -> 0.')
Z('first',[2012],'BCM-06',0,0,'v2: Board Credit Committee only named, no composition or responsibilities -> 0.')
Z('first',[2013,2014],'BCM-06',0,1,'v2: roles described but no composition, and it appears to be the banking subsidiary committee -> 0; flagged.')
Z('fcmb',rng(2013,2025),'BCM-06',0,1,'v2: Board Credit Committee described in the risk framework (responsibilities/limits in some years) but composition never given and it is not among the HoldCo board committees listed -> 0; flagged.')
Z('first',[2012],'REM-04',0,1,'v2: performance-based compensation policy approved by the Board, but how pay links to performance is not explained -> 0; flagged.')
Z('first',[2012],'AUD-03',0,1,'v2: only a subsidiary (First Bank of Nigeria) audit committee statement in the appendix; no HoldCo statutory audit committee report found -> 0; flagged.')
Z('fidelity',[2011],'FIN-04',0,1,'v2: stress-testing text but no sensitivity analysis results -> 0; flagged.')
Z('stanbic',[2009],'BSI-03',0,1,'v2: qualifications missing for three of 18 directors, so not a profile for each director -> 0; flagged.')
Z('stanbic',[2023],'RPT-03',0,1,'v2: Note describes loans to director-affiliated entities and says none are non-performing, but gives no amounts or borrower table -> 0; flagged.')
Z('sterling',[2023],'BSI-06',1,1,'v2: report discloses board gender analysis (8 women of 28 board positions across the Group boards, HoldCo board women named p12) -> 1; flagged (not HoldCo-only).')
# ---- recodes of existing non-unclear cells (rubric applied to cells it names)
RECODE={}
for (b,y) in [('access',2017),('fidelity',2020),('fidelity',2021),('stanbic',2024)]:
    RECODE[(b,str(y),'BSI-04')]=(1,1,'v2 recode (rubric BSI-04): was 0 under the stricter "including retirees" rule; every director in office at year end has an appointment date and only directors who left during the year lack one -> 1; flagged.')
for (b,y) in [('stanbic',2019),('stanbic',2021),('uba',2025)]:
    RECODE[(b,str(y),'RPT-01')]=(0,1,'v2 recode (rubric RPT-01): was 1 on an NGX general mandate in the AGM notice; the notice gives no conditions beyond transaction nature and no abstention paragraph was found -> 0 (general mandate counts only with stated conditions); flagged.')
BORDER=re.compile(r'borderline|for review|\bweak\b|ambiguous|judgement call|flag for review',re.I)
def getquote(doc,page,pat,w=160):
    pg=json.load(open(PG+doc+'.json')); t=re.sub(r'\s+',' ',pg[page-1]); m=re.search(pat,t,re.I)
    return '… '+t[max(0,m.start()-w):m.end()+w].strip() if m else None
NEWQ={('first','2020','BSI-09'):(88,r"largely in compliance"),('gtco','2023','RPT-01'):(10,r"have undertaken to ensure that their proxies"),}
out=[]; stats={'u1':0,'u0':0,'uflag':0,'rec':0}
unc=0
for r in L:
    key=(r['bank'],r['year'],r['item'])
    n=dict(r); n['orig_score_v1']=r['score']; n['v2_change']=''; n['ambiguity_flag']=''
    meta=I.V2_BY_ID[r['item']]
    n['pillar']=meta['pillar']; n['in_core41']=int(meta['in_core']); n['in_broader55']=int(meta['in_broader'])
    if r['score']=='unclear':
        unc+=1
        sc,fl,note=D.pop(key)
        n['score']=str(sc); n['ambiguity_flag']=str(fl); n['v2_change']='unclear->%d'%sc
        n['note']=(note+' [v1 note: '+r['note'].strip()+']').strip()
        if key in NEWQ:
            pgno,pat=NEWQ[key]; q=getquote(r['document'],pgno,pat)
            if q: n['pdf_page']=str(pgno); n['quote']=q
        n['coder']='Hoppi (v2 recode 2026-12-21)'
        stats['u%d'%sc]+=1; stats['uflag']+=fl
    elif key in RECODE:
        sc,fl,note=RECODE[key]
        n['v2_change']='recode:%s->%d'%(r['score'],sc); n['score']=str(sc); n['ambiguity_flag']=str(fl)
        n['note']=(note+' [v1 note: '+r['note'].strip()+']').strip(); n['coder']='Hoppi (v2 recode 2026-12-21)'; stats['rec']+=1
    elif r['score'] in ('0','1'):
        n['ambiguity_flag']='1' if BORDER.search(r['note']) else '0'
    out.append(n)
assert unc==161 and not D, (unc,list(D)[:5])
cols=['bank','year','document','item','category','pillar','in_core41','in_broader55','year_required','score','ambiguity_flag','orig_score_v1','v2_change','pdf_page','quote','note','penalty_count','penalty_amount_ngn','cgdi_topic_proxy_item','cgdi_topic_area','coder']
for n in out: n.setdefault('penalty_count',''); n.setdefault('penalty_amount_ngn','')
with open(G+'kbgdi_items_long.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=cols,extrasaction='ignore'); w.writeheader(); w.writerows(out)
print(stats, 'rows',len(out))
