#!/usr/bin/env python3
"""KBGDI v2 machine-assisted first-pass scorer (expansion banks).
score_doc(pages, fy) -> {item: dict(score, flag, page, quote, note)}.
Regex rules per item, tuned/calibrated against the hand-coded 157 first-wave bank-years (see calibrate.py)."""
import re,collections
I=re.I
def norm(t): return re.sub(r'\s+',' ',t)
class Doc:
    def __init__(s,pages,fy):
        s.pg=[norm(p) for p in pages]; s.fy=fy; s.n=len(s.pg)
        for i in range(min(12,s.n)):
            t=s.pg[i]
            if len(re.findall(r'[A-Za-z\)] \d{1,3} (?=[A-Z•Ÿ])',t))>=10 and re.search(r'contents',t,re.I): s.pg[i]=''
        s.low=[p.lower() for p in s.pg]
    def find(s,pat,flags=I,rng=None,maxn=200):
        r=re.compile(pat,flags); out=[]
        for i,t in enumerate(s.pg):
            if rng and not(rng[0]<=i+1<=rng[1]): continue
            for m in r.finditer(t):
                out.append((i+1,m)); 
                if len(out)>=maxn: return out
        return out
    def q(s,pg,m,w=110):
        t=s.pg[pg-1]
        if m is None: return t[:240]
        return ('… ' if m.start()>w else '')+t[max(0,m.start()-w):m.end()+w].strip()
def res(d,hits,score=None,flag=0,note=''):
    if hits:
        pg,m=hits[0]; return dict(score=1 if score is None else score,flag=flag,page=pg,quote=d.q(pg,m)[:400],note=note)
    return dict(score=0,flag=flag,page='',quote='',note=note)
def pagect(d,pats,minhits=1,flags=I):
    """pages where all patterns match; returns first (pg,m)"""
    out=[]
    for i,t in enumerate(d.pg):
        ms=[re.search(p,t,flags) for p in pats]
        if all(ms): out.append((i+1,ms[0]))
    return out
NED=r'non[- ]?executive'
def rules(d):
    fy=d.fy; R={}
    def put(k,v): R[k]=v
    # ---- BSI
    NX=r'non[- ]?exec(?:utive)?'
    def win(i,k=3):
        return ' '.join(d.pg[i:i+k])
    h=[]
    for i in range(d.n):
        w=win(i)
        if len(re.findall(NX,w,I))>=3 and re.search(r'chairman|chairperson',w,I) and re.search(r'managing director|chief executive|MD/CEO|group managing|\bMD\b|\bCEO\b',w,I) and re.search(r'executive director|\bEDs?\b|executive',w,I):
            h.append((i+1,re.search(NX,d.pg[i],I) or re.search(NX,w,I) and re.search(NX,d.pg[min(i+1,d.n-1)],I))); break
    put('BSI-01',res(d,h))
    ined=[]
    for i in range(d.n):
        w=win(i)
        if len(re.findall(r'independent[ -]?(?:non[- ]?exec(?:utive)?[ -]?)?director|\bINEDs?\b|independent non[- ]?exec',w,I))>=2:
            m=re.search(r'independent[ -]?(?:non[- ]?exec(?:utive)?[ -]?)?director|\bINEDs?\b|independent non[- ]?exec',d.pg[i],I)
            if m: ined.append((i+1,m)); break
    nm=d.find(r'[A-Z][a-z]+ [A-Z][A-Za-z.\'-]+(?: [A-Z][A-Za-z.\'-]+)?,? ?[-–(]? ?(?:\(?an? )?independent (?:non[- ]?exec(?:utive)?[ -]?)?director',flags=0,maxn=20)
    put('BSI-02',res(d,nm or ined,flag=0 if nm else 1))
    qr=r'(B\.?Sc|M\.?Sc|MBA|degree in|graduate[d]? (from|in|with)|Fellow of|FCA|ACA|chartered (accountant|institute)|bachelor|master of|LL\.?B|Ph\.?D|holds an? |obtained (his|her) )'
    qc=[len(re.findall(qr,t,I)) if (len(re.findall(r'director',t,I))>=2) else 0 for t in d.pg]
    prof=[];bq=0
    for i in range(len(qc)):
        w=sum(qc[i:i+6])
        if w>bq: bq=w; bpi=i
    if bq>=12:
        k=[x for x in range(bpi,min(bpi+6,len(qc))) if qc[x]>0][0]
        prof=[(k+1,re.search(qr,d.pg[k],I))]
    put('BSI-03',res(d,prof,flag=1,note='machine: %d qualification mentions within a 6-page window (need >=12)'%bq))
    apdate=r"(appointed|joined|elected|date of (first )?appointment|director since|appointment date|first appointed)[^.]{0,70}?(january|february|march|april|may|june|july|august|september|october|november|december|\b\d{1,2}(st|nd|rd|th)?[ ,/-]|(19|20)\d\d)"
    cnts=[len(re.findall(apdate,t,I)) for t in d.pg]
    best=0;bi=None
    for i in range(len(cnts)):
        w=sum(cnts[i:i+8])
        if w>best: best=w;bi=i
    ten=[]
    if best>=9 and bi is not None:
        for k in range(bi,min(bi+8,len(cnts))):
            if cnts[k]>0:
                ten=[(k+1,re.search(apdate,d.pg[k],I))]; break
    put('BSI-04',res(d,ten,flag=1,note='machine: %d appointment-date mentions within an 8-page window (need >=9)'%best))
    att=[(i+1,re.search(r'attendance|attended',t,I)) for i,t in enumerate(d.pg) if re.search(r'attendance|attended',t,I) and re.search(r'board',t,I) and re.search(r'meetings?',t,I) and len(re.findall(r'\b\d{1,2}\b',t))>=12 and re.search(NED+r'|director|chairman',t,I)]
    att2=d.find(r"(board|directors)[^.]{0,80}(met|held|convened)[^.]{0,40}(\w+|\d+) ?(\(\d+\) )?times|(board|directors)[^.]{0,60}\b(\w+|\d+) ?(\(\d+\) )?(board )?meetings (were )?held|number of (board )?meetings",maxn=3)
    put('BSI-05',res(d,att) if att else res(d,att2,flag=1,note='meeting count only; no individual attendance table found'))
    g=d.find(r'(female|women|woman|gender)[^.]{0,80}(board|director)|(board|director)[^.]{0,80}(female|women|woman|gender)',maxn=5)
    put('BSI-06',res(d,g,flag=0))
    tr=[(p,m) for p,m in d.find(r"((directors?|board members?)[^.]{0,60}(attended|undergo|underwent|participated|received|trained|benefit)[^.]{0,80}(training|workshop|seminar|programme|course|induction)|induction (programme|for|of|session)[^.]{0,40}(directors|board)|(training|induction|orientation)(s)? (programme|session|for|of|to) (the )?(new )?(directors|board)|directors?['’]? (training|induction|education)|board (training|induction|development)|continuing (professional )?(education|development)[^.]{0,40}(director|board))",maxn=30) if not re.search(r'staff|employees',d.q(p,m,0)+d.pg[p-1][m.end():m.end()+30],I)]
    put('BSI-07',res(d,tr))
    ev=[(i+1,re.search(r'(evaluation|appraisal|assess)',t,I)) for i,t in enumerate(d.pg) if re.search(r'(board|director)[^.]{0,60}(evaluation|appraisal)|(evaluation|appraisal) of (the )?(board|directors)',t,I) and re.search(r'(independent|external)[^.]{0,40}(consultant|firm|evaluator)|consultant|KPMG|PricewaterhouseCoopers|PwC|Deloitte|Ernst|Akintola Williams|Jadeas|Aelex|Convergence Partners|Africa Governance|BDO|Grant Thornton|Pedabo|Stanbic|Ernst & Young|\bEY\b|SBC Consulting|Institute of Directors|Gaurav',t,I)]
    put('BSI-08',res(d,ev,flag=0))
    cc=d.find(r"((has|have|had|was|were) (fully |substantially |largely |generally |in all material respects )?(complied|compliant|in compliance)|(complied|compliant) (fully |substantially |largely |generally )?with|(fully|substantially|largely|generally) (compl(ied|iant)|in compliance)|statement of compliance|level of (compliance|application))[^.]{0,150}(code|CBN|NCCG|SEC|guidelines)|(code|CBN|NCCG|SEC|guidelines)[^.]{0,100}(has|have|had|was|were) (fully |substantially |largely |generally )?(complied|compliant)|(largely|substantially|generally) (in )?compliance",maxn=8)
    put('BSI-09',res(d,cc,flag=1))
    # ---- BCM
    def pcomm(name,extra=r'responsib|composition|members|mandate|terms of reference|functions|duties|role|chaired'):
        return [(i+1,re.search(name,t,I)) for i,t in enumerate(d.pg) if re.search(name,t,I) and re.search(extra,t,I)]
    put('BCM-01',res(d,[(i+1,re.search(r'committee',t,I)) for i,t in enumerate(d.pg) if len(re.findall(r'committee',t,I))>=5 and len(re.findall(r'chairman|chairperson|chaired',t,I))>=2 and len(re.findall(r'member',t,I))>=2 and len(re.findall(r'[A-Z][a-z]+ [A-Z][a-z]+',t))>=15]))
    put('BCM-02',res(d,pcomm(r'audit committee')))
    put('BCM-03',res(d,pcomm(r'risk[a-z ,&]{0,40}committee|committee on risk')))
    put('BCM-04',res(d,pcomm(r'(nomination|governance|nominations)[a-z ,&-]{0,40}committee|committee on (nomination|governance)')))
    put('BCM-05',res(d,pcomm(r'(remuneration|compensation|establishment|nomination|governance|personnel)[a-z ,&-]{0,40}committee|committee on (remuneration|compensation)')))
    put('BCM-06',res(d,[(i+1,re.search(r'credit',t,I)) for i,t in enumerate(d.pg) if re.search(r"(?<!management )(?<!executive )(?<!managment )(board |directors['’]? )(credit|lending|loan)[a-z ,&-]{0,25}committee|(credit|lending|loan)[a-z ,&-]{0,15}committee (of the board|members?|comprises|consists|chair|is chaired)|committee on credit",t,I) and not re.search(r'(management|executive) credit committee',t,I) or False]))
    # ---- OWN
    own=d.find(r'(substantial (interest|shareholder|shareholding)|shareholders? (holding|with|owning) (5|five)|(5|five)(\s?\(5\))?\s?(%|per ?cent|percent) (or more )?(of|shareholding)|holds? (5|\d+(\.\d+)?)\s?% ?(or more )?(of the)? ?(issued|share))',maxn=5)
    put('OWN-01',res(d,own))
    od=[(i+1,re.search(r'director',t,I)) for i,t in enumerate(d.pg) if re.search(r"directors?['’]?s?['’]? (interests?|shareholdings?|holdings?)|interests? of (the )?directors|directors?['’]? (direct|beneficial)|shareholding of (the )?directors|directors and their interests|directors['’]? share",t,I) and re.search(r'indirect',t,I) and re.search(r'\b\d{1,3}(,\d{3})+\b',t)]
    od2=[(i+1,re.search(r'director',t,I)) for i,t in enumerate(d.pg) if re.search(r"directors?['’]?s?['’]? (interests?|shareholdings?|holdings?)|interests? of (the )?directors|directors and their interests|shareholding of (the )?directors|directors['’]? share",t,I) and re.search(r'\b\d{1,3}(,\d{3})+\b',t)]
    put('OWN-02',res(d,od) if od else res(d,od2,flag=1))
    ra=pagect(d,[r'(range (analysis|of (share ?holding|shares))|share ?holding (analysis|structure|pattern|range|distribution)|analysis of share ?holding|distribution of share ?holding|share range|shareholders? by (range|size))',r'(no\.? of (share)?holders|number of (share)?holders|holders|shareholders)',r'(\d{1,3}(,\d{3})+[^A-Za-z]{1,12}){3,}'])
    ff=d.find(r'free float',maxn=1)
    put('OWN-03',res(d,ra,flag=0 if ff else 1,note='range analysis table'+('; free float stated' if ff else '; no free float stated (convention scores 1)')) if ra else dict(score=0,flag=1 if ff else 0,page='',quote='',note='no shareholding range analysis found'))
    put('OWN-04',res(d,d.find(r'(investor relations|shareholders?[’\' ]{0,2}(engagement|communication|relations|rights|association)|relationship with (the )?shareholders|communication with (the )?shareholders|engagement with (the )?shareholders|shareholders?[’\']? meeting)',maxn=5)))
    # ---- REM
    put('REM-01',res(d,pagect(d,[r"remuneration (policy|philosophy|framework|structure|principles)|compensation (policy|philosophy|framework)|policy on (executive |directors?['’]? )?(remuneration|compensation)|remuneration committee[^.]{0,100}(policy|recommend)",r'director|executive'])))
    strong=pagect(d,[r"(non[- ]?executive directors?['’]? ?(fees|remuneration|emoluments|allowances)|fees (paid )?to (the )?non[- ]?executive|directors?['’]? fees|fees (paid )?to directors|(?<![a-z])fees (and|&) (sitting )?allowances|sitting allowances?|fees as directors|\bfees\b[^.]{0,15}\b\d{1,3}(,\d{3})+)",r'\b\d{1,3}(,\d{3})+\b|N\s?\d|\d+ ?(million|m\b)'])
    comb=[x for x in strong if re.search(r'(fees (and|&) (sitting )?allowances|fees as directors)',d.pg[x[0]-1],I) and not re.search(r"non[- ]?executive directors?['’]? ?(fees|remuneration)|directors?['’]? fees|sitting allowances?\s+[\d(]",d.pg[x[0]-1],I)]
    put('REM-02',res(d,strong,flag=1 if (strong and len(comb)==len(strong)) else 0,note='only a combined fees line' if (strong and len(comb)==len(strong)) else ''))
    put('REM-03',res(d,pagect(d,[r"(emoluments|remuneration|compensation)[^.]{0,80}(executive directors?|key management|chief executive|managing director|highest paid|directors)",r'\b\d{1,3}(,\d{3})+\b'])))
    r4=[(i+1,re.search(r'clawback|malus|deferred|performance|incentive|variable',t,I)) for i,t in enumerate(d.pg) if re.search(r"clawback|malus|deferred (bonus|compensation|cash|remuneration|award)|performance[- ](based|related|linked|contingent)[^.]{0,30}(pay|bonus|remuneration|compensation|incentive)|pay[- ]for[- ]performance|variable (pay|remuneration|compensation)|performance bonus|long[- ]term incentive (plan|scheme)|(remuneration|bonus|pay|incentive)[^.]{0,80}(linked|tied|aligned|related) to (the )?(bank['’]?s? |individual |company['’]?s? |staff )?performance",t,I) and re.search(r'remuneration|executive|management|senior',t,I) and not re.search(r'cash flows from|equity-settled|statement of changes in equity|expected credit loss',t,I)]
    put('REM-04',res(d,r4,flag=1))
    # ---- RSK
    put('RSK-01',res(d,d.find(r'risk management framework|enterprise[- ]wide risk|enterprise risk management|\bERM\b|risk appetite|risk governance|risk management (structure|policy|process)',maxn=3)))
    rk=[all(re.search(p,' '.join(d.pg),I) for p in (r'credit risk',r'market risk',r'liquidity risk',r'operational risk'))]
    ps=d.find(r'credit risk',maxn=1)
    put('RSK-02',res(d,ps) if rk[0] else dict(score=0,flag=1,page='',quote='',note='not all four risks named'))
    cert=d.find(r"(certif(y|ied|ication)[^.]{0,200}(internal control|financial statements))|((managing director|chief executive|MD/CEO)[^.]{0,120}(chief financial officer|financial controller|CFO|group head, finance|head of finance)[^.]{0,250}(certif|internal control))|management report on internal control|report on internal control over financial reporting|section 60\(2\)|section 61|sections? 60",maxn=4)
    put('RSK-03',res(d,cert,flag=1))
    put('RSK-05',res(d,pagect(d,[r'fraud[s]?( and |/|, )forger(y|ies)|forgeries and fraud|attempted fraud|fraud incident|fraud cases',r'\b\d{1,3}(,\d{3})*\b[^.]{0,40}(cases|incidents|number|amount|N|₦)|(number|amount|loss)[^.]{0,60}\b\d'])))
    r6=[(i+1,re.search(r'business continuity|disaster recovery|contingency',t,I)) for i,t in enumerate(d.pg) if re.search(r'business continuity|disaster recovery|contingency (plan|planning)',t,I) and re.search(r'ISO ?22301|test(ed|s|ing)|drill|framework|policy|recovery site|steering committee|(management|continuity) (system|programme|program|plan)|BCM|BCP',t,I) and (len(re.findall(r'business continuity|disaster recovery|contingency (plan|planning)',t,I))>=2 or re.search(r'(business continuity|disaster recovery)[^.]{0,80}(framework|policy|ISO|tested|plan is|programme)',t,I))]
    weak6=d.find(r'business continuity|disaster recovery|contingency (plan|planning)',maxn=1)
    put('RSK-06',res(d,r6) if r6 else dict(score=0,flag=1 if weak6 else 0,page='',quote='',note='only a passing mention of business continuity/disaster recovery' if weak6 else ''))
    # ---- AUD
    put('AUD-01',res(d,pagect(d,[r"(auditors?['’]? ?(remuneration|fees?)|audit fees?|remuneration of (the )?auditors|external audit fees?)",r'\b\d{1,3}(,\d{3})+\b|\b\d+(\.\d+)? ?(million|m\b|billion)'])))
    ia=[(i+1,re.search(r'internal audit',t,I)) for i,t in enumerate(d.pg) if re.search(r'(internal audit(or)?s?|chief audit executive|head of internal audit)[^.]{0,200}(report(s|ing|ed)? (directly |functionally )?to|independen|mandate|scope|responsib|approv(ed|al) (of )?(the )?(annual )?(internal )?audit plan|audit plan)|(report(s|ing|ed)? to|independen|approv(ed|es)|mandate)[^.]{0,120}internal audit',t,I)]
    put('AUD-02',res(d,ia,flag=1))
    put('AUD-03',res(d,d.find(r"report of the (statutory )?audit committee|audit committee('s)? report|statutory audit committee (report|of)|we (the members of the audit committee|have reviewed)|members of the (statutory )?audit committee[^.]{0,120}(reviewed|considered|have|met)|section 359|section 404",maxn=5)))
    put('AUD-04',res(d,d.find(r'key audit matters?',maxn=2)))
    # ---- RPT
    rp=[(p,m) for p,m in d.find(r"related part(y|ies) (transactions?|dealings?|contracts?)[^.]{0,150}(approved|review(ed)? by|policy|procedure|framework|abstain|recus|general mandate|arm['’]?s[- ]length)|(approv|review|abstain|recus)[^.]{0,100}related part(y|ies) (transactions?|dealings?|contracts?)|abstain[^.]{0,120}interest",maxn=12) if not re.search(r'insider',d.q(p,m,60),I)]
    put('RPT-01',res(d,rp,flag=1))
    put('RPT-02',res(d,pagect(d,[r'related part(y|ies)',r'(transactions?|balances?|loans?|deposits?)',r'\b\d{1,3}(,\d{3})+\b'])))
    put('RPT-03',res(d,d.find(r"insider[- ]related|insider (credit|loan|abuse)|BSD/1/2004|loans? and advances to (directors|staff|related)|(credit|loans?|facilit(y|ies)) to (directors|staff|insiders|related part)|related part(y|ies)[^.]{0,40}(loans|credits|facilit)|directors?['’]? (loans|facilit)",maxn=3)))
    # ---- FIN
    put('FIN-03',res(d,pagect(d,[r'maturity (analysis|profile|gap|bucket)|liquidity (risk|ratio|gap)|residual maturit',r'(less than|up to|within|1 ?[-–] ?3|3 ?[-–] ?12|over 1|more than|0 ?[-–] ?\d+)\s?(months?|year|days?)|\d+ months'])))
    put('FIN-04',res(d,pagect(d,[r'sensitivity|basis points|\bbps\b|\b100 ?bp|(increase|decrease|change)[^.]{0,30}(\d+(\.\d+)?)\s?%',r'interest rate|foreign (currency|exchange)|currency risk|fx'])))
    fin=d.find(r"contravention|penalt(y|ies)|fines?\b[^.]{0,40}(CBN|regulat|SEC|NDIC)|(CBN|NDIC|SEC|NSE|regulat)[^.]{0,60}(penalt|fine|sanction)",maxn=5)
    put('FIN-06',res(d,fin,flag=1))
    # ---- ESG
    put('ESG-01',res(d,d.find(r'sustainab(le|ility) (banking|report|statement|principles|committee|framework|strategy)|nigerian sustainable banking|NSBP|ESG (report|performance|framework)|environmental,? social (and|&) governance',maxn=4)))
    put('ESG-02',res(d,d.find(r"(environmental (and|&|,) social|E&S|ESRM|ESMS|environmental,? social)[^.]{0,120}(risk|management system|assessment|screening|due diligence|categori)[^.]{0,200}(lend|credit|loan|project|financ|facilit|invest|transaction)|(lend|credit|loan|project|financ|facilit|invest)[^.]{0,150}(environmental (and|&|,) social|E&S)[^.]{0,60}(risk|assessment|screen|due diligence)",maxn=3),flag=1))
    put('ESG-03',res(d,d.find(r"(gender|male|female)[^.]{0,120}(employees|staff|workforce|management)|(employees|staff|workforce)[^.]{0,120}(gender|male|female)|(disabled|disabilit|physically challenged|persons? with special needs)[^.]{0,80}(employ|staff|recruit|persons)|employment of (disabled|physically)",maxn=3)))
    put('ESG-04',res(d,d.find(r'climate (change|risk|related|action|finance)|TCFD|IFRS S[12]\b|tCO2|greenhouse|carbon emission|scope [123] emissions',maxn=3),flag=1))
    put('ESG-05',res(d,pagect(d,[r'donations?|charitable (gifts?|contributions?)|corporate social responsibility|CSR (spend|expenditure)',r'(N|₦|=N=)\s?\d|\b\d{1,3}(,\d{3})+\b|million|thousand'])))
    # ---- ETH
    put('ETH-01',res(d,d.find(r'whistle[- ]?blow',maxn=3)))
    put('ETH-02',res(d,[(i+1,re.search(r'whistle[- ]?blow',t,I)) for i,t in enumerate(d.pg) if re.search(r"whistle[- ]?blow[^.]{0,250}\b(\d{1,4}|one|two|three|four|five|six|seven|eight|nine|ten)\b ?(\(\d+\) )?(reports?|cases|allegations|calls|disclosures|incidents|tip-?offs|whistle)|(number of|total) (whistle[- ]?blow\w*|reports|cases)[^.]{0,80}\b\d",t,I)],flag=1))
    e3=[(p,m) for p,m in d.find(r"code of (business )?(conduct|ethics)|code of (business )?(practice)|conflicts? of interest (policy|code)|ethics (policy|code)",maxn=30) if not re.search(r'(securities|share|dealing|trading|transactions?)',d.q(p,m,70)[len(d.q(p,m,70))//2-10:],I)]
    put('ETH-03',res(d,e3,flag=0))
    put('ETH-04',res(d,d.find(r"securities trading policy|insider (trading|dealing)|closed period|dealing in (the )?(bank|company|issuer)['’]?s? (shares|securities)|trading (in|of) (the )?(bank|company)['’]?s? (shares|securities)|(insider|price)[- ]sensitive|restrictions? on (trading|dealing)|share dealing",maxn=3)))
    put('ETH-05',res(d,pagect(d,[r'complaints?',r'(received|resolved|unresolved|outstanding|redress)',r'\b\d{1,3}(,\d{3})*\b[^.]{0,30}(N|₦|=N=|million|billion)|(number|total)[^.]{0,60}\d'])))
    # ---- new items
    mins=2 if fy<=2019 else 3
    # INED count
    names=set()
    for i,t in enumerate(d.pg):
        for m in re.finditer(r"([A-Z][A-Za-z.'’-]+(?: [A-Z][A-Za-z.'’-]+){1,3})[ ,(–-]{0,4}\s*(?:an? )?independent[ -]?(?:non[- ]?executive )?director",t):
            nm=re.sub(r'^(Mr|Mrs|Dr|Chief|Alhaji|Alhaja|Engr|Prof|Hajia|Sir|Dame|Ms|Barr|Hon|Amb|Senator|Chief Mrs)\.?\s+','',m.group(1))
            if len(nm.split())>=2 and not re.search(r'Independent|Director|Executive|Board|Committee',nm): names.add(nm.lower())
    pagecounts=[len(re.findall(r'independent[ -]?(?:non[- ]?executive )?director',t,I)) for t in d.pg]
    dirpages=[i for i,t in enumerate(d.pg) if re.search(r'chairman',t,I) and len(re.findall(r'director',t,I))>=4 and len(re.findall(r'executive',t,I))>=3]
    pc=max([pagecounts[i] for i in dirpages] or [0])
    wnum={'one':1,'two':2,'three':3,'four':4,'five':5,'six':6,'seven':7,'eight':8,'nine':9}
    st=0
    for m in re.finditer(r'\b(one|two|three|four|five|six|seven|eight|nine|\d)\b\s?(\(\d\))?\s+(are |being )?independent',' '.join(d.pg),I):
        v=m.group(1).lower(); v=wnum.get(v,int(v) if v.isdigit() else 0); st=max(st,v)
    cnt=max(len(names),min(pc,10),st)
    ok=cnt>=mins
    put('BSI-10',dict(score=1 if ok else 0,flag=1,page='',quote='; '.join(sorted(names))[:300],note='machine INED count=%d (named %d, board-page phrase count %d, stated %d; min %d)'%(cnt,len(names),pc,st,mins)))
    sz=d.find(r'board (of directors )?(consists|comprises|is composed|is made up|has|currently has) (of )?(?:[a-z-]+ ?)?\(?(\d{1,2})\)?[^.]{0,40}(members|directors)|(\d{1,2}|[a-z]+)[- ](member board|directors? on the board)|total of (\w+) (\(\d+\) )?directors',maxn=3)
    put('BSI-11',dict(score=1,flag=1,page=sz[0][0] if sz else '',quote=d.q(sz[0][0],sz[0][1])[:300] if sz else '',note='size stated' if sz else 'size not stated; machine default pending hand count'))
    fam=d.find(r"no (director|member of the board)[^.]{0,60}related to|none of the directors[^.]{0,60}related|not related to any (other )?director|extended famil|famil(y|ies) (limit|relationship|ties|members?)[^.]{0,40}(board|director)|related by (blood|marriage)|relatives? of (any|another|other) director",maxn=3)
    sep=d.find(r"(separate|distinct|different|segregat)[^.]{0,80}(chairman|chair)[^.]{0,80}(chief executive|managing director|MD|CEO)|(chairman|chair)[^.]{0,80}(chief executive|managing director)[^.]{0,80}(separate|distinct|different|segregat)",maxn=3)
    put('BSI-12',res(d,fam,flag=1) if (fam and sep) else dict(score=0,flag=1,page='',quote='',note='no statement that family limits are met / no relations (both statements needed)'+('; separation statement found' if sep else '')))
    c13=r"(CBN approval|approval of (the )?(CBN|Central Bank)|approved by (the )?(CBN|Central Bank)|(CBN|Central Bank of Nigeria)[^.]{0,40}approv|fit and proper|fit & proper|fit-and-proper|no[- ]objection)"
    put('BSI-13',res(d,[(i+1,re.search(c13,t,I)) for i,t in enumerate(d.pg) if re.search(r'(director|board member|appointment)[^.]{0,150}'+c13+'|'+c13+r'[^.]{0,150}(director|board member|appointment)',t,I)],flag=1))
    b7=[(i+1,re.search(r'cyber|technology|digital|information security',t,I)) for i,t in enumerate(d.pg) if re.search(r"(board|committee on|committee of)[^.]{0,15}(information technology|(?-i:IT|ICT)|technology|digital|cyber|information security)[^.]{0,20}committee|(information technology|(?-i:IT|ICT)|technology|digital|cyber|information security|fintech)( and [a-z]{3,20})?( steering)? committee|cyber[- ]?security (expert|expertise|oversight)|directors?[^.]{0,60}(information technology|cyber|fintech|digital)[^.]{0,20}(expert|experience|background)",t,I) and not re.search(r'\.{6,}',t[:600])]
    put('BCM-07',res(d,b7,flag=1))
    put('RSK-07',res(d,d.find(r'chief compliance officer|compliance (function|unit|department|officer|training|culture|programme|program|group)|head,? (of )?compliance|compliance (risk )?(and|&) |compliance training',maxn=3)))
    qual=r"(financial(ly)? (literate|literacy|expertise|expert)|literate in (financial|accounting)|ability to read and understand|basic financial|(?-i:FCA|ACA|FCCA|ICAN)\b|chartered accountants?|professional accounting body|institute of chartered accountants)"
    a5=[(i+1,re.search(r'audit committee',t,I)) for i,t in enumerate(d.pg) if len(re.findall(r'audit committee',t,I))>=1 and re.search(r'audit committee.{0,300}'+qual+'|'+qual+r'.{0,300}audit committee',t,I) and not re.search(r'(table of contents|contents)',t[:300],I)]
    put('AUD-05',res(d,a5,flag=1))
    return R
def score_doc(pages,fy):
    d=Doc(pages,fy); R=rules(d)
    for k in R:
        R[k]['page']=R[k].get('page','')
    return R
