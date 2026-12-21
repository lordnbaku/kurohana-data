
import openpyxl, re, os, copy, json, collections
from openpyxl.styles import Font
REPO='/workspace/kurohana-data-repo'
SRC='/workspace/kurohana-data/merge/panel_before_ifrs_fixes.xlsx'
OUT=os.environ.get('OUTX','/workspace/hop16/panel_new.xlsx')
wb=openpyxl.load_workbook(SRC)
D=wb['Data'];S=wb['Sources'];C=wb['Coverage'];N=wb['Notes']
H={c.value:c.column for c in D[1]}
cNPLR,cNPLRs,cNPLV,cNPLVs=H['NPLR (%)'],H['NPLR_status'],H['NPLV (NGN bn)'],H['NPLV_status']
cTLV,cTLVs,cTCAR,cTCARs,cT1C,cT1Cs=H['TLV (NGN bn)'],H['TLV_status'],H['TCAR (%)'],H['TCAR_status'],H['T1C (%)'],H['T1C_status']
cCBN,cCBNs,cSS=38,39,37
SH={c.value:c.column for c in S[1]}
drow={(D.cell(r,2).value,D.cell(r,3).value):r for r in range(2,D.max_row+1)}
srow={}
for r in range(2,S.max_row+1): srow[(S.cell(r,2).value,S.cell(r,3).value,S.cell(r,4).value)]=r
sc=lambda name:SH[name]
cVal,cUnit,cStat,cDoc,cUrl,cPg,cFig,cXd,cXu,cXp,cXv,cNote=5,6,7,8,9,10,11,12,13,14,15,16
# doc meta map
docs={}
for r in range(2,S.max_row+1):
  for (cd,cu) in ((cDoc,cUrl),(cXd,cXu)):
    t=S.cell(r,cd).value
    if t:
      m=re.search(r'\[([a-z0-9_]+)\]',str(t))
      if m and m.group(1) not in docs: docs[m.group(1)]=(str(t),S.cell(r,cu).value)
TXT='/workspace/kurohana-data/v2/txt/'
def path(f):
  for d in (TXT,'/workspace/kurohana-data/txt/','/workspace/hop15/'):
    if os.path.exists(d+f+'.txt'): return d+f+'.txt'
pcache={}
def page(f,p):
  fp=path(f)
  if fp not in pcache: pcache[fp]=open(fp,errors='ignore').read().split(chr(12))
  return pcache[fp][p-1]
def line_with(f,p,*must):
  for l in page(f,p).split(chr(10)):
    if all(m in l for m in must): return re.sub(r'\s{2,}',' | ',l.strip())
  return None
MISSING=set()
URLMAP=json.load(open('/workspace/kurohana-data/v2/urlmap.json'))
BANKFULL={'uba':'United Bank for Africa Plc','access':'Access Holdings Plc (Access Bank Plc to 2021)','first':'First HoldCo Plc (FBN Holdings Plc)','sterling':'Sterling Financial Holdings Co Plc (Sterling Bank Plc to 2021)','stanbic':'Stanbic IBTC Holdings Plc','wema':'Wema Bank Plc','gtco':'Guaranty Trust Holding Co Plc (GTBank Plc to 2020)','fcmb':'FCMB Group Plc'}
def docmeta(code):
  if code in docs: return docs[code]
  m=re.match(r'([a-z]+)_(\d{4}|fy25)_?',code); b=m.group(1); y=m.group(2)
  y='2025' if y=='fy25' else y
  t='%s FY%s audited annual report / financial statements [%s]'%(BANKFULL[b],y,code)
  MISSING.add(code); return (t,URLMAP.get(code))
fmt=lambda x:'{:,.0f}'.format(x)
# ---------- cases ----------
# comps: list of (label,s3,total); unit div; primary (code,pages str); den page; cross
UB=lambda a,b,c,d,tot:[('Individuals overdrafts',a[0],None)]
cases=[]
def case(bank,year,comps,div,prim,pg,cross,xpg,expect,desc,den_desc,xval=None,quote=None):
  cases.append(dict(bank=bank,year=year,comps=comps,div=div,prim=prim,pg=pg,cross=cross,xpg=xpg,expect=expect,desc=desc,den_desc=den_desc,xval=xval,quote=quote))
# UBA (Group; individuals overdrafts, term loans; corporates overdrafts, term loans; others): (s3,total)
def uba(y,rows,prim,pg,den_pg,cross,xpg,expect,xval=None,note25='note 25'):
  labels=['Individuals overdrafts','Individuals term loans','Corporates overdrafts','Corporates term loans','Others']
  comps=[(labels[i],r[0],r[1]) for i,r in enumerate(rows)]
  case('uba',y,comps,1000,prim,pg,cross,xpg,expect,'Group IFRS 9 Stage 3 gross carrying amount, loans and advances to customers (credit-quality table, p%s: sum of the Stage 3 column over the loan rows)'%pg,'gross amount of loans and advances to customers (%s, p%s)'%(note25,den_pg),xval)
uba(2020,[(25942,33209),(2641,167184),(85075,600759),(15143,1863651),(0,1519)],'uba_2020_c0','61',109,'uba_2021_c0','61',4.83)
uba(2021,[(27602,53523),(4585,190433),(67084,406447),(4837,2126559),(0,121)],'uba_2021_c0','60',100,'uba_2022_c1','68',3.75)
uba(2022,[(25309,28001),(5120,277107),(70290,826988),(8445,2076607),(0,11012)],'uba_2022_c1','67',106,'uba_2023_c0','75',3.39,xval=3.50)
uba(2023,[(33182,41242),(8988,354468),(216126,1159428),(80530,3902243),(0,12883)],'uba_2023_c0','75',116,'uba_2024_c1','75',6.19)
uba(2024,[(50770,77750),(20830,535687),(247612,1121669),(118414,5534218),(0,6019)],'uba_2024_c1','75',117,'uba_2025_c0','93',6.02)
uba(2025,[(67600,80281),(24771,557749),(212159,940516),(310864,5997932),(0,0)],'uba_fy25_ar','134',193,None,None,8.12,note25='note 26')
case('uba',2012,[('Group individually impaired (IAS 39)',13439,674726)],1000,'uba_2013_c0','107',None,None,1.99,'Group IAS 39 individually impaired gross loans and advances to customers (FY2013 report, p107, 31 Dec 2012 comparative column)','gross loans and advances to customers (same table, p107, 31 Dec 2012 comparative column)')
case('uba',2014,[('Group individually impaired (IAS 39)',17711,1095369)],1000,'uba_2015_c0','103',None,None,1.62,'Group IAS 39 individually impaired gross loans and advances to customers (FY2015 report, p103, 31 Dec 2014 comparative column)','gross loans and advances to customers (same table, p103, 31 Dec 2014 comparative column)')
# Access
def acc(y,R,Cc,prim,pg,cross,xpg,expect,hdr):
  case('access',y,[('Loans to retail customers',R[2],sum(R)),('Loans to corporate customers',Cc[2],sum(Cc))],1000,prim,pg,cross,xpg,expect,'Group IFRS 9 Stage 3 gross amount, loans to retail + corporate customers (%s, p%s)'%(hdr,pg),'gross amount of loans to retail + corporate customers (Stage 1 + 2 + 3, same tables)')
acc(2021,(356920,27285,31817),(3352189,393328,149724),'access_2022_c0','267',None,None,4.21,'Group, December 2021 comparative in the FY2022 report')
acc(2022,(444334,20464,35915),(4148275,409855,140906),'access_2022_c0','265','access_2023_c1','274',3.40,'Group, December 2022')
acc(2023,(864987,40000,67619),(6464249,572995,184362),'access_2023_c1','272','access_2024_c0','234',3.08,'Group, December 2023')
acc(2024,(1332559,30809,61110),(9101702,953069,286843),'access_2024_c0','229','access_2025_c0','236',2.96,'Group, December 2024')
acc(2025,(1747525,49769,72707),(10898447,570806,343617),'access_2025_c0','234',None,None,3.04,'Group, December 2025')
# First
def fst(y,R,Cc,prim,pg,cross,xpg,expect):
  case('first',y,[('Loans and Advances to Customers - Retail Portfolio',R[0],R[1]),('Loans and Advances to Customers - Corporate Portfolio',Cc[0],Cc[1])],1000,prim,pg,cross,xpg,expect,'Group IFRS 9 Stage 3 gross carrying amount (Default grade), loans and advances to customers retail + corporate portfolios (p%s)'%pg,'gross carrying amount of the same retail + corporate portfolios (all stages incl. POCI, same tables)')
fst(2019,(11376,154079),(185626,1777242),'first_2019_n0','74','first_2020_n0','82',10.20)
fst(2020,(10150,188220),(182138,2103325),'first_2020_n0','80','first_2021_n0','83',8.39)
fst(2021,(9484,236370),(192258,2767807),'first_2021_n0','81','first_2022_n0','75',6.72)
fst(2022,(4554,266549),(180378,3662660),'first_2022_n0','74','first_2023_n0','86',4.71)
fst(2023,(7822,395001),(314094,6238832),'first_2023_c1','176-177','first_2024_n0','100',4.85)
fst(2025,(16825,487907),(1111959,8740890),'first_2025_n1','101',None,None,12.23)
case('sterling',2024,[('Loans and advances to corporate customers',27786,1040348),('Loans to individuals',33794,101096)],1000,'sterling_2024_c0','229, 231','sterling_2025_n1','88, 90',5.40,'Group IFRS 9 Stage 3 gross, loans to corporate entities (p229) + loans to individuals (p231)','gross loans to corporate customers + individuals (Stage 1 + 2 + 3, same tables)')
# Stanbic
case('stanbic',2019,[('Gross loans and advances',21594,556383)],1000,'stanbic_2019_c0','51',  'stanbic_2020_c0','45',3.88,'Group Stage 3 gross loans and advances (credit-quality table, p51)','gross loans and advances (same row)')
case('stanbic',2018,[('Gross loans and advances',17714,458946)],1000,'stanbic_2018_n0','157','stanbic_2019_c0','53',3.86,'Group Stage 3 gross loans and advances (FY2018 credit-quality table, p157)','gross loans and advances (same row)')
case('stanbic',2022,[('Gross loans and advances',28585,1240395)],1000,'stanbic_2022_n0','137','stanbic_2023_c0','154',2.30,'Group Stage 3 gross loans and advances (credit-quality table, p137)','gross loans and advances (same row)')
case('wema',2024,[('Total gross loans by segment',64992773,1237023252)],1000000,'wema_2025_c0','142',None,None,5.25,"Stage 3 gross loans (31-Dec-24 comparative table in the FY2025 report, p142, N'000)","total gross loans (same table, N'000)")
case('gtco',2014,[('Individually impaired / Gross Loans and Advances',38982312,1311996999)],1000000,'gtco_2014_c0','139','gtco_2015_c0','128',2.97,"IAS 39 individually impaired loans and advances to customers (Group, N'000, p139)","gross loans and advances to customers (same table, N'000)")
case('gtco',2015,[('Individually impaired / Gross Loans and Advances',41638700,1403326350)],1000000,'gtco_2015_c0','128','gtco_2016_n0','137',2.97,"IAS 39 individually impaired loans and advances to customers (Group, N'000, p128)","gross loans and advances to customers (same table, N'000)")
case('gtco',2016,[('Individually impaired / Gross Loans and Advances',60397669,1670732510)],1000000,'gtco_2016_n0','137','gtco_2017_c0','144',3.61,"IAS 39 individually impaired loans and advances to customers (Group, N'000, p137)","gross loans and advances to customers (same table, N'000)")
assert len(cases)==27
logs=[]
def L(*a): logs.append(' '.join(str(x) for x in a))
json.dump({'n':len(cases)},open('/workspace/hop16/cases_ok.json','w'))



# ================= PART B =================
L_AR='cbn prudential (annual report)'; L_UN='bank-reported directors report (basis not IFRS-confirmed)'
changes=collections.OrderedDict()   # (sheet,cell)->desc  (informational)
def setD(r,c,v):
  D.cell(r,c).value=v
def oldrow(b,y,v):
  r=srow[(b,y,v)]; return r,[S.cell(r,i).value for i in range(1,18)]
parked=collections.defaultdict(list); cbnmoves=[]
summary=[]
def cut(s,n=170): 
  s=str(s) if s is not None else ''
  return s if len(s)<=n else s[:n-1]+'…'
FATE={}
for b,y in [('stanbic',2018),('stanbic',2019),('stanbic',2022)]: FATE[(b,y)]=('cbn',L_AR)
for b,y in [('gtco',2014),('gtco',2015),('gtco',2016),('sterling',2024)]: FATE[(b,y)]=('cbn',L_UN)
EXTRA={}
EXTRA[('uba',2012)]="IAS 39 individually impaired only (panel's pre-IFRS 9 convention, as for UBA 2017); collectively impaired excluded. Single source: only the FY2013 report's 31 Dec 2012 comparative column carries the Group table in the local collection; Notes row 11 (pre-2024 values need two reports) is relaxed here under Seun's approval of the Stage 3 / IAS 39 recompute."
EXTRA[('uba',2014)]="IAS 39 individually impaired only (panel's pre-IFRS 9 convention). Single source (FY2015 report comparative); Notes row 11 relaxed under Seun's approval of the Stage 3 / IAS 39 recompute."
EXTRA[('uba',2022)]="FY2023 report p75 restates the Dec 2022 gross amount to 3,115,337 (Stage 3 unchanged at 109,164), giving 3.50%. Data stores the as-originally-reported 3.39% as approved; the panel's 'restated' rule (later comparative stored) would store 3.50 instead. Open decision for Seun."
EXTRA[('uba',2025)]="Gross amount is the sum of the four printed total columns (80,281 + 557,749 + 940,516 + 5,997,932 = 7,576,478; the working audit used 7,576,477, same 8.12% result). Single source (FY2025 report p134 and p193 are the same document)."
for y in (2021,2022,2023,2024,2025): EXTRA[('access',y)]="Access prints the headline as impaired loans / gross risk assets (a wider denominator); Stage 3 / gross loans to customers is used here for panel-wide comparability, giving a ratio 0.2-0.4pp higher than the printed headline."
EXTRA[('access',2021)]+=" Single source: the Dec 2021 Group table is only in the FY2022 report (comparative); Notes row 11 relaxed under Seun's approval."
EXTRA[('access',2025)]+=" Single source (FY2025 report only)."
EXTRA[('first',2025)]="Single source (FY2025 report p101; first_fy25_fs is the same filing)."
EXTRA[('sterling',2024)]="Computed 61,580 / 1,141,444 = 5.395%, which rounds to 5.39 at two decimals (the FY2025 report's printed comparative is 5.4%; the working audit quoted 5.40). Stored 5.39. Seun earlier chose the printed 5.00% headline (Notes row 66); that is now moved to NPLR_CBN (%)."
EXTRA[('wema',2024)]="Wema's own FY2024 report (wema_2024_c0 p36) prints 'The Bank's NPL closed at 3.86%'; Wema's sector tables from FY2019 are prepared under CBN prudential guidelines. The FY2025 report's 31-Dec-24 comparative table is the only Stage 3 gross figure found for 2024 (single source). FY2025 Stage 3 / gross in the same table (88,059,670 / 1,796,319,857 = 4.90%) matches the 4.90% NPL ratio the FY2025 report states (p83)."
for y in (2014,2015,2016): EXTRA[('gtco',y)]="Old Data value numerator (impaired + past-due-but-not-impaired) was not an IFRS Stage 3 / IAS 39 impaired measure. "
EXTRA[('gtco',2014)]="Old Data numerator 41,309 = individually impaired 38,982 + past-due-but-not-impaired 2,327 (N million); the old headline ratio (3.15%) is a wider, non-IFRS measure."
EXTRA[('gtco',2015)]="Old Data numerator 45,061 = individually impaired 41,639 + past-due-but-not-impaired 3,422; old headline 3.21% is a wider, non-IFRS measure."
EXTRA[('gtco',2016)]="Old Data numerator 61,196 = individually impaired 60,398 + past-due-but-not-impaired 798; old headline 3.66% is a wider, non-IFRS measure."
EXTRA[('stanbic',2018)]="Old headline 4.00% is the printed 'Non-performing loan ratio (Regulatory)' (Basel / CBN regulatory basis), not Stage 3."
EXTRA[('stanbic',2019)]="Old headline 3.77% is the printed 'Non-performing loan ratio (Regulatory)'; the same row prints the Stage 3 ratio 3.88%."
EXTRA[('stanbic',2022)]="Old headline 2.38% is the printed 'Non-performing loan ratio (Regulatory)'; the same row prints the Stage 3 ratio 2.30%."
for y in (2019,2020,2021,2022,2023,2025): EXTRA[('first',y)]=EXTRA.get(('first',y),'')+" Old headline (FBNH results / presentation NPL ratio) basis not stated in the source line and runs 0.15-0.7pp below Stage 3 / gross loans; parked in Notes."
for y in (2012,2014,2020,2021,2022,2023,2024,2025):
  if ('uba',y) in EXTRA: EXTRA[('uba',y)]=EXTRA[('uba',y)]
bankname={}
for c in cases:
  b,y=c['bank'],c['year']; r=drow[(b,y)]
  num=sum(x[1] for x in c['comps']); den=sum(x[2] for x in c['comps'])
  ratio=round(num/den*100,2); nplv=round(num/c['div'],6)
  if abs(ratio-c['expect'])>0.011: L('FLAG ratio differs from REPORT:',b,y,ratio,'vs',c['expect'])
  oldR,oldRs,oldV,oldVs=D.cell(r,cNPLR).value,D.cell(r,cNPLRs).value,D.cell(r,cNPLV).value,D.cell(r,cNPLVs).value
  bankname[b]=D.cell(r,1).value
  # cross-check validation
  cross=c['cross']; xstat='verified twice' if cross else 'single source'
  xv=None
  if cross:
    pages=[p.strip() for p in c['xpg'].split(',')]
    for p in pages:
      txt=page(cross,int(p))
      miss=[fmt(x[1]) for x in c['comps'] if x[1] and fmt(x[1]) not in txt]
      if miss: L('WARN cross-check page lacks S3 values',b,y,cross,p,miss)
  if c['xval'] is not None and abs(c['xval']-ratio)>0.005:
    xstat='single source'; xv=c['xval']
  status=xstat
  # primary page validation
  for p in re.split(r'[,\-]',c['pg']):
    p=p.strip()
    if p.isdigit():
      txt=page(c['prim'],int(p)); miss=[fmt(x[1]) for x in c['comps'] if x[1] and fmt(x[1]) not in txt]
      if miss and not (c['pg']=='176-177' or c['pg']=='229, 231'): L('WARN primary page lacks S3 values',b,y,c['prim'],p,miss)
  unit="N'000" if c['div']==1000000 else 'N million'
  comp_s='; '.join('%s: Stage 3 %s of %s'%(x[0],fmt(x[1]),fmt(x[2])) for x in c['comps'] if x[2])
  printed=None
  if b=='stanbic': printed=line_with(c['prim'],int(c['pg']),fmt(c['comps'][0][1]),fmt(c['comps'][0][2]))
  if b=='wema': printed=line_with('wema_2025_c0',142,'1,237,023,252')
  if b=='gtco':
    p1=line_with(c['prim'],int(c['pg']),fmt(c['comps'][0][1])); p2=line_with(c['prim'],int(c['pg']),fmt(c['comps'][0][2])); printed=(p1 or '')+' // '+(p2 or '')
  if b=='uba' and y in (2012,2014):
    p1=line_with(c['prim'],int(c['pg']),fmt(c['comps'][0][1])); p2=line_with(c['prim'],int(c['pg']),fmt(c['comps'][0][2])); printed=(p1 or '')+' // '+(p2 or '')
  fig="Computed (%s): %s: %s => Stage 3 / IAS 39 numerator %s / gross loans %s = %.4f%% -> %.2f%%."%(unit,c['desc'],comp_s,fmt(num),fmt(den),num/den*100,ratio)
  if printed: fig+=' Printed: '+cut(printed,420)
  # old sources
  rN,oN=oldrow(b,y,'NPLR')
  oldfig=oN[10]; olddoc=oN[7]; oldpg=oN[9]; oldnote=oN[15]
  fate=FATE.get((b,y))
  if fate:
    cbnmoves.append((b,y,oldR,oldRs,fate[1],oN))
    fatetxt="Old Data value %s (status %s; %s p%s: '%s') moved to NPLR_CBN (%%) (status label: %s)."%(oldR,oldRs,cut(olddoc,90),oldpg,cut(oldfig,110),fate[1])
  else:
    parked[b].append((y,oldR,oldRs,olddoc,oldpg,oldfig))
    fatetxt="Old Data value %s (status %s; %s p%s: '%s') parked in Notes (printed headline, basis not stated)."%(oldR,oldRs,cut(olddoc,90),oldpg,cut(oldfig,110))
  pm=docmeta(c['prim']); xm=docmeta(cross) if cross else (None,None)
  # Data
  setD(r,cNPLR,ratio); setD(r,cNPLRs,status)
  keepV=(b=='access' and y==2023)
  if not keepV:
    setD(r,cNPLV,nplv); setD(r,cNPLVs,status)
  # Sources NPLR
  def fillrow(row,val,unit_,st,fig_,note_):
    S.cell(row,cVal).value=val; S.cell(row,cUnit).value=unit_; S.cell(row,cStat).value=st
    S.cell(row,cDoc).value=pm[0]; S.cell(row,cUrl).value=pm[1]; S.cell(row,cPg).value=c['pg']
    S.cell(row,cFig).value=fig_
    S.cell(row,cXd).value=xm[0]; S.cell(row,cXu).value=xm[1]; S.cell(row,cXp).value=c['xpg'] if cross else None
    S.cell(row,cXv).value=(xv if xv is not None else (ratio if cross else None)) if val==ratio else ((nplv if cross else None))
    S.cell(row,cNote).value=note_
  note="Stage 3 / IAS 39 switch (21 Dec 2026, approved by Seun): Computed NPLR = %s / %s x 100, Group basis as printed. Denominator: %s. %s %s %s"%(fmt(num),fmt(den),c['den_desc'],fatetxt,EXTRA.get((b,y),''),('Cross-check: %s p%s prints the same Stage 3 rows (comparative); '%(cross,c['xpg']) if cross else 'Single source. ')+('FY next-year comparative ratio %.2f%%. '%xv if xv is not None else ''))
  note+=' | earlier note: '+str(oldnote)
  fillrow(rN,ratio,'%',status,fig,note)
  # Sources NPLV
  rV,oV=oldrow(b,y,'NPLV')
  if keepV:
    S.cell(rV,cNote).value=(str(S.cell(rV,cNote).value)+" | Stage 3 / IAS 39 switch (21 Dec 2026): kept. The Stage 3 numerator recomputed for NPLR (Group retail 67,619 + corporate 184,362 = 251,981, N million) differs by 1 from this printed total 251,982 (rounding); 251.982 / 8,194.212 = 3.08%, consistent with NPLR.")
    L('NPLV kept Access 2023',oV[4])
  else:
    nfig="Stage 3 / IAS 39 numerator: %s => %s (%s)"%(comp_s,fmt(num),unit)
    nnote="Stage 3 / IAS 39 switch (21 Dec 2026, approved by Seun): NPLV = Group Stage 3 gross (IAS 39 individually impaired for 2012-2016 UBA/GTCO) numerator used for NPLR (%s), so NPLR and NPLV are internally consistent (NPLR = NPLV / gross loans %s). Old NPLV: %s (status %s; %s). %s | earlier note: %s"%(ratio,fmt(den),oldV,oldVs,('Data value replaced; was the headline-basis numerator %s p%s: %s'%(cut(oV[7],80),oV[9],cut(oV[10],110)) if oldV is not None else 'previously blank'),EXTRA.get((b,y),'') if b=='gtco' else '',oV[15])
    fillrow(rV,nplv,'NGN bn',status,nfig,nnote)
  summary.append((b,y,oldR,ratio,oldV,None if keepV else nplv,status,cbn_flag:=bool(fate)))
  # CBN move
  if fate:
    assert D.cell(r,cCBN).value is None and D.cell(r,cCBNs).value in (None,'missing'), (b,y)
    D.cell(r,cCBN).value=oldR; D.cell(r,cCBNs).value=fate[1]
    new=list(oN); new[3]='NPLR_CBN'; new[5]='%'; new[16]=D.cell(r,cSS).value
    new[15]="Moved from NPLR (%%) in the Stage 3 / IAS 39 switch (21 Dec 2026, approved by Seun): the old Data headline, which is not an IFRS 9 Stage 3 / IAS 39 measure. %s Basis label '%s'. Verification status carried over from the old NPLR row. | Original Sources note: %s"%(EXTRA.get((b,y),''),fate[1],oN[15])
    S.append(new) if False else None
    nr=S.max_row+1
    for i,v in enumerate(new,1): S.cell(nr,i).value=v
    srow[(b,y,'NPLR_CBN')]=nr
json.dump({'summary':[list(map(str,s)) for s in summary]},open('/workspace/hop16/summary.json','w'))
print('\n'.join(logs)); print('missing docs',MISSING)


# ================= PART C =================
def chk(f,p,*must):
  t=page(f,p); miss=[m for m in must if m not in t]
  if miss: L('WARN',f,p,'missing',miss)
chk('stanbic_2025_c0',67,'18.5%','13.9%'); chk('fcmb_2025_c0',51,'2 365 686 373'); chk('fcmb_2025_c1',83,'2,365,686,373')
FC_N0=docs['fcmb_2025_c1'] # glossy
# --- Stanbic 2025 TCAR / T1C ---
r=drow[('stanbic',2025)]
st9=docs.get('stanbic_2026_x') 
S9=('Stanbic IBTC Holdings Plc unaudited interim FS 30 Sep 2026 (NGX), Dec-2025 comparative column','https://doclib.ngxgroup.com/Financial_NewsDocs/48136_STANBIC_IBTC__HOLDINGS_PLC-_QUARTER_3_-_FINANCIAL_STATEMENT_FOR_2026_FINANCIAL_STATEMENTS_OCTOBER_2026.pdf')
AUD=docs['stanbic_2025_c0']
for var,old,new,colv,cols,fig,xf,xv_ in (('TCAR',19.2,18.46,cTCAR,cTCARs,'Stanbic IBTC Group Total capital adequacy ratio, Dec. 2025 comparative column: 18.46% (Basel II and Basel III columns, Group)','Total capital adequacy ratio 18.5% (Group, Dec 2025, Basel II and Basel III)',18.5),('T1C',14.41,13.87,cT1C,cT1Cs,'Stanbic IBTC Group Tier I capital adequacy ratio, Dec. 2025 comparative column: 13.87% (Group)','Tier I capital adequacy ratio 13.9% (Group, Dec 2025)',13.9)):
  assert D.cell(r,colv).value==old
  D.cell(r,colv).value=new; D.cell(r,cols).value='restated'
  sr=srow[('stanbic',2025,var)]; oldnote=S.cell(sr,cNote).value
  S.cell(sr,cVal).value=new; S.cell(sr,cStat).value='restated'
  S.cell(sr,cDoc).value=S9[0]; S.cell(sr,cUrl).value=S9[1]; S.cell(sr,cPg).value='p64'; S.cell(sr,cFig).value=fig
  S.cell(sr,cXd).value=AUD[0]; S.cell(sr,cXu).value=AUD[1]; S.cell(sr,cXp).value='p67'; S.cell(sr,cXv).value=xv_
  S.cell(sr,cNote).value=("Restated (21 Dec 2026, approved by Seun): earlier Data value %s came from the UNAUDITED FY2025 condensed FS (p62, [Jan 2026 NGX filing]) with Dec-25 retained earnings included. The 9M 2026 FS p64 comparative and the audited FY2025 annual report p67 (%s, printed to one decimal) both give the restated figure, so the later/audited figure is stored (status restated). Audited FY25 report prints the Basel II and Basel III Dec-25 columns identically. | earlier note: %s"%(old,xf.split(' (')[0].replace('Total capital adequacy ratio ','').replace('Tier I capital adequacy ratio ',''),oldnote))
# --- FCMB 2025 TLV ---
r=drow[('fcmb',2025)]
assert D.cell(r,cTLV).value is None
D.cell(r,cTLV).value=2365.686; D.cell(r,cTLVs).value='verified twice'
sr=srow[('fcmb',2025,'TLV')]; oldnote=S.cell(sr,cNote).value
NGX47=docs['fcmb_2025_c0'] if 'fcmb_2025_c0' in docs else ('FCMB Group Plc FY2025 audited annual report / financial statements [fcmb_2025_c0]',URLMAP['fcmb_2025_c0'])
S.cell(sr,cVal).value=2365.686; S.cell(sr,cStat).value='verified twice'; S.cell(sr,cDoc).value=NGX47[0]; S.cell(sr,cUrl).value=URLMAP['fcmb_2025_c0']; S.cell(sr,cPg).value=51
S.cell(sr,cFig).value="Loans and advances to customers 26 2,365,686,373 2,357,303,173 (N'000, Group, 31 Dec 2025 / 31 Dec 2024) = NGN 2,365.686 bn"
S.cell(sr,cXd).value=FC_N0[0]; S.cell(sr,cXu).value=FC_N0[1]; S.cell(sr,cXp).value=83; S.cell(sr,cXv).value=2365.686
S.cell(sr,cNote).value="Filled (21 Dec 2026, approved by Seun): the two local copies of the FY2025 annual report (NGX filing fcmb_fy25_ar.pdf p51 and the glossy annual report p83) now agree on N'000 2,365,686,373 (Group statement of financial position, net loans and advances to customers; same line as the 2024 comparative 2,357,303,173 already in Data). The earlier 'copies disagree' blank was an extraction problem. | earlier note: "+str(oldnote)
# --- FCMB 2024-25 TCAR, 2026 NPLR notes ---
tc="Basis note (21 Dec 2026): Data keeps the Banking Subsidiary (First City Monument Bank Ltd) ratio computed WITHOUT the adjusted Day-1 relief. FY2025 annual report p117 table: Commercial & Retail Banking Business Segment (with Day-1 relief) 18.01% (2025) / 17.99% (2024); Banking Subsidiary 17.91% (2025) / 17.86% (2024). The glossy FY2025 annual report (fcmb_2025_c1) p178 prints 18.01% / 17.91% for 2025 but different 2024 comparatives, 17.77% (segment) / 17.73% (subsidiary), with segment RWA 3,455,543,622 vs 3,473,793,909 in the NGX copy. Not Group (the Group ratio is not printed in the year-end note). Kept unchanged."
for y in (2024,2025):
  sr=srow[('fcmb',y,'TCAR')]; S.cell(sr,cNote).value=str(S.cell(sr,cNote).value)+' | '+tc
sr=srow[('fcmb',2026,'NPLR')]
S.cell(sr,cNote).value=str(S.cell(sr,cNote).value)+" | Basis note (21 Dec 2026): the 6.4% is bank-only. The 9M 2026 release (p1) states \"The Nigerian Bank's IFRS NPL ratio rose to 6.4% (June 2026: 4.7%)\", i.e. First City Monument Bank Ltd, not FCMB Group; no Group ratio is printed in that release. Interim; kept unchanged."
# --- FCMB 2024-25 NPLR/NPLV reconciliation: documented, unchanged ---
fnote="FCMB reconciliation (21 Dec 2026, approved scope: leave unchanged if ambiguous): this Data value is the directors' report ratio (FY2025 AR p28: total NPL 125,950,824 / 147,979,386 N'000 = 5.09% / 5.95% of gross loans). The concentration-by-sector table (FY2025 AR p83/p84; FY2024 AR p79) prints a Stage 3 column that equals the NPL column row by row, under the heading 'non-performing loans (NPL) is presented in accordance with CBN prudential guidelines', with Group totals Dec 2025 Stage 1 2,064,234,681 / Stage 2 285,284,678 / Stage 3 125,950,824 / gross 2,475,470,182 and Dec 2024 1,793,998,187 / 543,100,643 / 147,979,386 / 2,485,078,216. The credit-exposure-by-risk-grade table (FY2025 AR p77; FY2024 AR p72) gives different Stage 3 gross: 118,624,821 (Dec 2025; 4.79% of 2,475,470,186) and 237,797,906 (Dec 2024; 9.57% of 2,485,407,203). For 2024 Stage 2 agrees (543,100,640 vs 543,100,643) but Stage 1 and Stage 3 differ by about 89.5bn and 89.8bn; for 2025 the risk-grade Stage 3 is 7.3bn BELOW the NPL. The same audited report therefore prints two different Group Stage 3 totals, so no single figure is unambiguously 'Group IFRS 9 Stage 3 gross customer loans'. Data left at 5.95 / 5.09 (single source), NPLV unchanged; the risk-grade figures 9.57% (237.798) and 4.79% (118.625) are recorded here and in Notes as unresolved candidates."
for y in (2024,2025):
  for v in ('NPLR','NPLV'):
    sr=srow[('fcmb',y,v)]; S.cell(sr,cNote).value=str(S.cell(sr,cNote).value)+' | '+fnote
# ---------------- Notes sheet ----------------
n0=N.max_row
def note(t,x):
  global n0; n0+=1; N.cell(n0,1).value=t; N.cell(n0,2).value=x
note('NPLR / NPLV: Stage 3 / IAS 39 switch for 27 bank-years (21 Dec 2026)',"Seun approved replacing printed headline NPL ratios with the Group IFRS 9 Stage 3 (IAS 39 individually impaired for pre-2018 years) gross loans / gross loans to customers, recomputed from the credit-quality / loan notes: UBA 2012, 2014, 2020-2025 (8); Access 2021-2025 (5); First 2019-2023, 2025 (6); Sterling 2024; Stanbic 2018, 2019, 2022; Wema 2024; GTCO 2014-2016 (27 in total). NPLV was set to the matching Stage 3 / IAS 39 numerator (NGN bn) so NPLR = NPLV / gross loans holds; Access 2023 NPLV (251.982, printed total) was kept. Status: verified twice where the next report's comparative columns reproduce the same Stage 3 rows, else single source (UBA 2012, 2014, 2022, 2025, Access 2021, 2025, First 2025, Wema 2024 are single source; UBA 2012, 2014 and Access 2021 are pre-2024 single readings, which Notes row 11 would normally leave blank: kept under Seun's approval). Full working: panel/expansion/npl_headline_basis_audit.md and ifrs_basis_and_car_fixes_log.md.")
for b in ('uba','access','first','wema'):
  if parked.get(b):
    note('NPLR old headlines parked (21 Dec 2026): '+bankname[b],"Printed headline ratios replaced in Data by the Stage 3 / IAS 39 computed ratio (basis of the old printed ratio not stated or not Stage 3): "+'; '.join("%d %s (%s; %s p%s: '%s')"%(y,ov,os_,cut(od,70),op,cut(of,100)) for (y,ov,os_,od,op,of) in sorted(parked[b]))+("." if b!='access' else ". Access prints impaired loans / gross risk assets as the headline."))
note('NPLR_CBN (%) additions from the Stage 3 switch (21 Dec 2026)',"Old non-IFRS headline NPL ratios moved from NPLR (%) to NPLR_CBN (%): Stanbic 2018 4.00, 2019 3.77, 2022 2.38 (printed 'Non-performing loan ratio (Regulatory)', status 'cbn prudential (annual report)'); GTCO 2014 3.15, 2015 3.21, 2016 3.66 (abridged / summary-statement ratio on impaired + past-due-not-impaired loans, status 'bank-reported directors report (basis not IFRS-confirmed)', not confirmed CBN prudential); Sterling 2024 5.00 (Group NPL ratio from the Performance Review, FY2024 AR p34, same status label, basis not documented as CBN prudential). No existing NPLR_CBN value was overwritten.")
note('FCMB 2024-25 NPLR / NPLV: left unchanged (21 Dec 2026)',fnote+" Option for Seun: store 9.57 / 4.79 (NPLV 237.798 / 118.625) from the risk-grade table, or keep 5.95 / 5.09 from the concentration table. 5.95 / 5.09 could also be entered in NPLR_CBN (%) on the strength of the CBN-prudential heading; not done here.")
note('Stanbic 2025 TCAR / T1C restated (21 Dec 2026)',"TCAR 19.20 -> 18.46 and T1C 14.41 -> 13.87 (status restated). 19.20 / 14.41 came from the unaudited FY2025 condensed statements (NGX Jan 2026, p62) and included Dec-25 retained earnings; the 9M 2026 FS p64 comparative (18.46% / 13.87%) and the audited FY2025 annual report p67 (18.5% / 13.9%, one decimal) give the restated figures. Stanbic 2024 stays 16.16 / 13.43 (FY2025 audited report p67 prints Dec-2024 columns of 19.0% / 19.2% total and 16.2-16.5% Tier I that do not match the FY2024 values; not changed here, flagged for review).")
note('FCMB 2025 TLV filled (21 Dec 2026)',"TLV 2025 = 2,365.686 (NGN bn), verified twice: fcmb_fy25_ar.pdf p51 and the glossy FY2025 annual report p83 both print N'000 2,365,686,373 for Group loans and advances to customers.")
note('FCMB TCAR 2024-25 and NPLR 2026: basis notes (21 Dec 2026)',tc+" FCMB 2026 NPLR 6.4 is the Nigerian bank's IFRS ratio (bank-only), not Group.")
note('Access NPLV (21 Dec 2026)',"Access 2024 and 2025 NPLV were 368.216 and 468.041 (single source / verified twice, printed 'total impaired loans' on the headline's gross-risk-assets basis); replaced by the Stage 3 loans-to-customers numerators 347.953 and 416.324. Access 2023 NPLV 251.982 kept (printed total impaired equals the Stage 3 total to within 1 million).")
# append to existing Notes rows 66 and NPLR_CBN considered row
N.cell(66,2).value=str(N.cell(66,2).value)+" UPDATE 21 Dec 2026 (Stage 3 switch approved by Seun): NPLR (%) for Sterling 2024 is now the Stage 3 computed 5.39 (61,580 / 1,141,444, FY2024 AR p229 and p231; printed comparative in the FY2025 report is 5.4%); the 5.00 headline moved to NPLR_CBN (%)."
for rr in range(2,N.max_row+1):
  if str(N.cell(rr,1).value).startswith('NPLR_CBN: considered but not entered'):
    N.cell(rr,2).value=str(N.cell(rr,2).value)+" UPDATE 21 Dec 2026: Sterling 2024 5.00 is now entered in NPLR_CBN (%) (status 'bank-reported directors report (basis not IFRS-confirmed)') after the Stage 3 switch moved NPLR to 5.39."
# ---------------- Coverage rebuild ----------------
from openpyxl.styles import PatternFill
rows=[r for r in D.iter_rows(min_row=2,values_only=True)]
Hn=[c.value for c in D[1]]
vars_=[h.split(' (')[0] for h in Hn[4:20]]
STAT=['verified twice','restated','single source','interim','missing']
for row in C.iter_rows():
  for cc in row: cc.value=None
bold=Font(bold=True); fill=PatternFill('solid',fgColor='DDEBF7')
def put(i,vals,b=False):
  for j,v in enumerate(vals,1):
    cc=C.cell(i,j,v)
    if b: cc.font=bold; cc.fill=fill
i=1
put(i,['Merged panel: 22 banks, %d bank-years (180 original verified panel + %d expansion). Source_sheet column in Data/Sources marks origin.'%(len(rows),sum(1 for r_ in rows if r_[36]=='expansion'))],True); i+=1
put(i,['Variable']+STAT+['filled','total'],True); i+=1
for k,v in enumerate(vars_):
  cnt=collections.Counter(r_[20+k] for r_ in rows); filled=sum(1 for r_ in rows if r_[4+k] is not None)
  put(i,[v]+[cnt.get(s_,0) for s_ in STAT]+[filled,len(rows)]); i+=1
i+=1
bands=[('2009-2013',2009,2013),('2014-2019',2014,2019),('2020-2023',2020,2023),('2024-2025',2024,2025),('2026-2026',2026,2026)]
put(i,['Filled share by year band']+[b_[0] for b_ in bands],True); i+=1
for k,v in enumerate(vars_):
  out=[v]
  for _,a_,b_ in bands:
    sub=[r_ for r_ in rows if a_<=r_[2]<=b_]; out.append('%d/%d'%(sum(1 for r_ in sub if r_[4+k] is not None),len(sub)))
  put(i,out); i+=1
i+=1
put(i,['Filled cells by bank (bank-specific variables, years present; 14 variables per bank-year)'],True); i+=1
order=[]
for r_ in rows:
  if r_[1] not in order: order.append(r_[1])
for b_ in order:
  sub=[r_ for r_ in rows if r_[1]==b_]; f_=sum(1 for r_ in sub for k in range(14) if r_[4+k] is not None)
  put(i,[sub[0][0],'%d/%d'%(f_,14*len(sub)),'%d bank-years'%len(sub),sub[0][36]]); i+=1
# CBN block (same layout as add_cbn_col.py)
cr=i+1
C.cell(cr,1,'NPLR_CBN (%) coverage (added 21 Dec 2026; basis labels, see Notes)').font=bold
cr+=1
for j,h in enumerate(['NPLR_CBN_status','bank-years'],1): C.cell(cr,j,h).font=Font(bold=True)
cntc=collections.Counter(r_[38] for r_ in rows)
for lab in (L_AR,'cbn prudential (abridged/directors report)',L_UN,'pre-IFRS / Fitch unspecified','missing'):
  cr+=1; C.cell(cr,1,lab); C.cell(cr,2,cntc.get(lab,0))
filled_c=sum(1 for r_ in rows if r_[37] is not None)
cr+=1; C.cell(cr,1,'NPLR_CBN (%) filled / total'); C.cell(cr,2,filled_c); C.cell(cr,3,len(rows))
cr+=2; C.cell(cr,1,'NPLR_CBN (%) filled by bank').font=bold
bc=collections.OrderedDict()
for r_ in rows:
  if r_[37] is not None: bc.setdefault(r_[0],[0,0])[0]+=1
bt=collections.Counter(r_[0] for r_ in rows)
for nm,(n_,_) in bc.items():
  cr+=1; C.cell(cr,1,nm); C.cell(cr,2,'%d/%d'%(n_,bt[nm]))
wb.save(OUT)
print('saved',OUT); print('\n'.join(logs)); print('missing docs',MISSING)

