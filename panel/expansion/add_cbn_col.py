
import openpyxl, shutil, copy, os
from openpyxl.utils import get_column_letter
REPO='/workspace/kurohana-data-repo'
P=REPO+'/panel/verified_panel_2009_2026.xlsx'
BK='/workspace/kurohana-data/merge/panel_before_cbn_col.xlsx'
if not os.path.exists(BK): shutil.copy(P,BK)
wb=openpyxl.load_workbook(P)
D=wb['Data'];S=wb['Sources'];C=wb['Coverage'];N=wb['Notes']
old=openpyxl.load_workbook('/workspace/kurohana-data/stage3_switch/panel_before_stage3.xlsx')
oldsrc={}
for row in old['Sources'].iter_rows(min_row=2,values_only=True):
  if row[3]=='NPLR' and row[4] is not None: oldsrc[(row[1],row[2])]=row
L_ABR='cbn prudential (abridged/directors report)'
L_AR='cbn prudential (annual report)'
L_UN='bank-reported directors report (basis not IFRS-confirmed)'
L_FIT='pre-IFRS / Fitch unspecified'
AF='https://africanfinancials.com/document/ng-%s/'
recs=[]  # (bank,year,value,status_label,src_status,doc,url,page,printed,xdoc,xurl,xpage,xval,note)
def add(*a): recs.append(a)
# ---- Zenith old printed ratios (from backup Sources) ----
same_ifrs={2014:'1.75',2015:'2.21',2016:'3.02',2017:'4.7',2021:'4.19',2025:'3.82'}
for y in list(range(2013,2020))+list(range(2021,2027)):
  r=oldsrc[('zenith',y)]
  note="Zenith's printed 'Non-performing loan ratio' (directors' report / results at a glance), a CBN prudential-type measure (FY2019 p81: NPL portion presented under CBN prudential guidelines). Moved out of Data in the 15 Dec 2026 Stage 3 switch; see Notes. Original Sources note: "+str(r[15])
  if y in same_ifrs: note+=" NB: numerically equal/near-equal to the IFRS NPLR cell in Data ("+same_ifrs[y]+"), so this year adds little as a robustness contrast."
  if y==2026: note+=" Interim 9M 2026."
  add('zenith',y,float(r[4]),L_ABR,r[6],r[7],r[8],r[9],r[10],r[11],r[12],r[13],r[14],note)
add('zenith',2009,6.4,L_FIT,'single source','Fitch Ratings: Fitch Affirms Nigeria\'s Zenith Bank at B+; Outlook Stable (rating action commentary, 1 Oct 2010)','https://www.fitchratings.com/research/banks/fitch-affirms-nigeria-zenith-bank-plc-b-outlook-stable-01-10-2010','n/a (web page)',"Zenith's asset quality indicators deteriorated significantly during FY09 ... resulting in an NPL ratio of 6.4% (FYE08: 2%).",'Fitch full rating report, 9 Sep 2011 (Zenith Bank Plc)','https://www.zenithbank.com/media/q00flr0l/fitchratings_2011_zenith_rating_full_report.pdf','n/a (search excerpt)','6.4',"Rating-agency figure, NOT confirmed CBN prudential: pre-IFRS (NGAAP) year, bank-reported NPL ratio, Fitch does not state the classification basis. NPLs NGN 48.4bn. From rating_agency_npl_check.md (21 Dec 2026). No Zenith annual report for 2009 in the collection.")
add('zenith',2010,5.7,L_FIT,'single source','Fitch Ratings: Zenith Bank Plc full rating report, 9 Sep 2011','https://www.zenithbank.com/media/q00flr0l/fitchratings_2011_zenith_rating_full_report.pdf','n/a (search excerpt)',"Zenith reported an NPL ratio of 5.7% at FYE10 (FYE09: 6.4%). NPLs NGN 44.3bn.",None,None,None,None,"Rating-agency figure, NOT confirmed CBN prudential: pre-IFRS (NGAAP) year, basis unspecified by Fitch. Fitch direct PDF fetch returned an HTML error page; text taken from a search excerpt. From rating_agency_npl_check.md (21 Dec 2026).")
# ---- Union ----
for y in (2009,2010,2011,2012):
  r=oldsrc[('union',y)]
  note="Old directors'-report value removed from Data on 15 Dec 2026 (no IAS 39 impaired figure for the year). Printed in the key financial information 'Total non-performing loans to total gross loans and advances'; the NPL analyses in these reports use the prudential substandard/doubtful/lost classification, but the printed table is headed IFRS in the 2012/2013 reports (Nigerian GAAP basis printed 27.13% for 2012), so the basis is flagged as not IFRS-confirmed. "
  if y==2009: note+="Period is the 9 months to 31 Dec 2009. "
  note+="Original Sources note: "+str(r[15])
  add('union',y,float(r[4]),L_UN,r[6],r[7],r[8],r[9],r[10],r[11],r[12],r[13],r[14],note)
for y in (2018,2019,2020,2021):
  r=oldsrc[('union',y)]
  note="Union directors'-report 'Total non-performing loans to total gross loans and advances' (Group), the pre-switch Data series; Stage 3 is about twice as large (Notes). Old Data value replaced 15 Dec 2026. Original Sources note: "+str(r[15])
  if y==2021: note+=" GCR also quotes 4.3% for 2021 (comparative in its 2022 NPL ratio of 4%)."
  add('union',y,float(r[4]),L_ABR,r[6],r[7],r[8],r[9],r[10],r[11],r[12],r[13],r[14],note)
add('union',2022,4.02,L_ABR,'single source','Union Bank FY2022 annual report [af_ng-ubn-2022-ar-00]',AF%'ubn-2022-ar-00',29,"Total non-performing loans and advances 40,276; Total non-performing loans to total gross loans and advances 4.02% (Group 31 Dec. 2022)",'GCR rating-watch note on Union Bank (reported by time.com.ng, 26 Sep 2023)','https://time.com.ng/2023/09/26/gcr-puts-union-bank-of-nigeria-on-rating-watch-evolving/','n/a (press report)','4.0',"Single source in the annual reports (no FY2023 report in the collection); GCR corroborates the same measure as an NPL ratio of 4% (a decline from 4.3% in 2021). GCR's separate Stage 3 ratio of 7.4% corroborates the IFRS candidate 7.40% in Notes, which is NOT in this column. NPLV 40.276 (not stored).")
# ---- GTCO / FCMB ----
add('gtco',2021,6.92,L_ABR,'single source','GTCO FY2021 full-year results press release [gtco_2021_c1]; abridged gtco_2021_c2 p1','https://gtco-plc.files.svdcdn.com/production/financial-information/2021-Full-Year-Audited-Results-RNS-Press-Release.pdf',1,"Non-performing loans to total loans at 6.0% based on IFRS and 6.92% (based on CBN Prudential Guidelines)",None,None,None,None,"Explicit CBN Prudential Guidelines basis. IFRS ratio 6.0% (verified twice) is in Data NPLR. Printed in both the press release p1 and the abridged statement p1; treated as one source family.")
add('fcmb',2022,6.6,L_AR,'single source','FCMB Group Plc FY2022 annual report [fcmb_2022_c0]','https://cardinalstoneregistrars.com/wp-content/uploads/2023/01/2022%20FCMB%20ANNUAL%20REPORT%20AND%20ACCOUNTS.pdf',16,"In terms of asset quality, NPL ratio increased to 6.6% (in line with CBN's prudential guideline)",None,None,None,None,"Group Chief Executive's Report. Page 16 is as logged in the Sources note of the Data NPLR cell (3.97, directors'-report basis from the FY2023 comparative; that conflict was flagged in Phase 2). Document and page taken from that note; the FY2022 AR URL is the one used for FCMB 2022 TCAR.")
# ---- Unity PG ----
U=lambda y,k='ar':(AF%('unityb-%d-%s-00'%(y,k)))
add('unity',2014,48.56,L_ABR,'single source','Unity Bank FY2015 abridged audited statement [af_ng-unityb-2015-ab-00] (31 Dec 2014 comparative column)',U(2015,'ab'),1,"KEY FINANCIAL INFORMATION: Total non-performing loans (N'000) 129,242,620; Total non-performing loans to Total loans (%) 48.56",None,None,None,None,"Abridged-statement total NPL, same line as the PG total in later reports. Read from OCR, which shows only one value column; the column is the 2014 comparative (EPS 17.45 kobo = FY2014), as recorded in merge_decisions_log.md. IFRS NPLV 2014 in Data is 44.045 (individually impaired).")
add('unity',2015,77.0,L_AR,'single source','Unity Bank FY2016 annual report [af_ng-unityb-2016-ar-00] (2015 comparative)',U(2016),90,"Non performing Loans (PG) 369,139,834 241,317,690; NPL Ratio (%) 97% 77% (2016, 2015)",None,None,None,None,"PG NPL ratio (IFRS vs PG comparison note). Rounded to a whole percent as printed. PG NPL 241.318bn = FY2015 abridged total NPL; IFRS NPLV in Data 2015 is 109.910.")
add('unity',2016,97.0,L_AR,'verified twice','Unity Bank FY2016 annual report [af_ng-unityb-2016-ar-00]',U(2016),90,"Non performing Loans (PG) 369,139,834; NPL Ratio (%) 97%",'Unity Bank FY2017 abridged statement [af_ng-unityb-2017-ab-00]',U(2017,'ab'),101,'97',"Whole-percent ratio. CONFLICT: FY2017 annual report p120 prints 98% for the 2016 PG ratio (IFRS 56%); the 97% reading agrees across FY2016 AR and FY2017 abridged. IFRS candidate 56% in Notes.")
add('unity',2017,0.0,L_AR,'verified twice','Unity Bank FY2017 annual report [af_ng-unityb-2017-ar-00]',U(2017),120,"PG NPL Ratio (%) 0%",'Unity Bank FY2018 annual report [af_ng-unityb-2018-ar-00]',U(2018),121,'0.00',"PG NPL printed as '-'. Negative capital / restructured book; ratio is a genuine zero as printed.")
add('unity',2018,0.68,L_AR,'restated','Unity Bank FY2019 annual report [af_ng-unityb-2019-ar-00] (2018 comparative)',U(2019),84,"Non performing loans (PG) 966,871 306,371; PG NPL Ratio (%) 0.90% 0.68%",'Unity Bank FY2018 annual report [af_ng-unityb-2018-ar-00]',U(2018),121,'0.69',"Restated rule: as reported 0.69% (FY2018 p121, PG NPL 306,371), FY2019 comparative 0.68%; later comparative stored (difference 1.4%).")
add('unity',2019,0.90,L_AR,'verified twice','Unity Bank FY2019 annual report [af_ng-unityb-2019-ar-00]',U(2019),84,"PG NPL Ratio (%) 0.90% 0.68%",'Unity Bank FY2020 annual report [af_ng-unityb-2020-ar-00]',U(2020),44,'0.90',"PG = IFRS ratio (0.90%) in 2019.")
add('unity',2020,0.001,L_AR,'verified twice','Unity Bank FY2020 annual report [af_ng-unityb-2020-ar-00]',U(2020),44,"Non performing loans (PG) 1,876; PG NPL Ratio (%) 0.001%",'Unity Bank FY2021 annual report [af_ng-unityb-2021-ar-00]',U(2021),44,'0.001',"Printed as 0.001%.")
add('unity',2021,0.04,L_AR,'verified twice','Unity Bank FY2021 annual report [af_ng-unityb-2021-ar-00]',U(2021),44,"Non performing loans (PG) 118,236; PG NPL Ratio (%) 0.04%",'Unity Bank FY2022 annual report [af_ng-unityb-2022-ar-00]',U(2022),46,'0.04',"")
add('unity',2022,3.62,L_AR,'verified twice','Unity Bank FY2022 annual report [af_ng-unityb-2022-ar-00]',U(2022),46,"Non performing loans (PG) 10,595,043; PG NPL Ratio (%) 3.62% (IFRS 0.16%)",'Unity Bank FY2023 annual report [af_ng-unityb-2023-ar-00]',U(2023),92,'3.62',"")
add('unity',2023,49.17,L_AR,'single source','Unity Bank FY2023 annual report [af_ng-unityb-2023-ar-00]',U(2023),92,"Non performing loans (PG) 177,910,000; PG NPL Ratio (%) 49.17% (IFRS 1.97%)",None,None,None,None,"No FY2024 report in the collection. IFRS candidate 1.97% in Notes.")

# ---- write Data columns ----
hdr=[c.value for c in D[1]]; assert hdr[-1]=='Source_sheet' and len(hdr)==37
cV,cS=38,39
for col,name in ((cV,'NPLR_CBN (%)'),(cS,'NPLR_CBN_status')):
  c=D.cell(1,col,name); k=D.cell(1,37)
  c.font=copy.copy(k.font); c.fill=copy.copy(k.fill); c.border=copy.copy(k.border); c.alignment=copy.copy(k.alignment); c.number_format=k.number_format
  D.column_dimensions[get_column_letter(col)].width=max(14,len(name)+2) if col==cV else 48
rowidx={}
for r in range(2,D.max_row+1): rowidx[(D.cell(r,2).value,D.cell(r,3).value)]=r
for (b,y),r in rowidx.items():
  D.cell(r,cS,'missing')
srcsheet={}
sh=S.max_row
shdr=[c.value for c in S[1]]
for rec in recs:
  b,y,v,lab,st,doc,url,pg,pr,xd,xu,xp,xv,note=rec
  r=rowidx[(b,y)]
  assert D.cell(r,cV).value is None
  D.cell(r,cV,v); D.cell(r,cS,lab)
  sh+=1
  bank=D.cell(r,1).value
  vals=[bank,b,y,'NPLR_CBN',v,'%',st,doc,url,pg,pr,xd,xu,xp,xv,note,D.cell(r,37).value]
  for i,x in enumerate(vals,1): S.cell(sh,i,x)
# ---- Notes ----
n0=N.max_row
def note(t,x):
  global n0; n0+=1; N.cell(n0,1,t); N.cell(n0,2,x)
note('NPLR_CBN (%) / NPLR_CBN_status (added 21 Dec 2026)',"Robustness column, Data AL:AM, added after Source_sheet so no existing column letter moved. NPLR_CBN (%) = the bank's non-IFRS NPL ratio on the CBN prudential-guideline basis (or the bank-printed directors'-report / abridged 'Total non-performing loans to total loans' ratio that is a CBN prudential-type measure), in percent. It never replaces NPLR (%), which stays on the panel-wide IFRS basis (IFRS 9 Stage 3 / IAS 39 impaired gross loans over gross loans). Collected only from figures already documented in this workbook, the logs under panel/expansion/ and the local report text; no new web search. Blank = no CBN/PG figure recorded; this is not zero and not a statement that none exists.")
note('NPLR_CBN_status labels',"'cbn prudential (annual report)': explicit PG / CBN prudential ratio printed in an annual report (Unity 2015-2023, FCMB 2022). 'cbn prudential (abridged/directors report)': bank-printed NPL ratio in the directors' report, abridged statement, results-at-a-glance or press release, on a CBN prudential-type basis (Zenith 2013-2026, Union 2018-2022, Unity 2014, GTCO 2021). 'bank-reported directors report (basis not IFRS-confirmed)': Union 2009-2012, printed table is headed IFRS in some years but the underlying NPL analyses use the prudential classification, so do not treat as confirmed CBN prudential. 'pre-IFRS / Fitch unspecified': Zenith 2009 and 2010, rating-agency figures with no stated classification basis, never to be treated as confirmed CBN prudential. 'missing': no figure recorded.")
note('NPLR_CBN rules',"Verification status (verified twice / restated / single source / interim) is recorded in the Sources sheet (Variable NPLR_CBN) using the panel's usual rules: report and next year's comparative agree = verified twice; differ by 25% or less = later comparative stored (restated); one report only = single source. Pre-2024 single-source figures ARE entered in this column (unlike NPLR) because it is a documented robustness series, flagged by status. Unity 2018 (0.68, restated from 0.69) is the only restated entry. Unity PG ratios are printed to the precision in the report (some whole percents: 2015 77, 2016 97).")
note('NPLR_CBN: Zenith equals IFRS in some years',"Zenith's printed NPL ratio equals or nearly equals the IFRS NPLR cell in 2014 (1.8 vs 1.75), 2015 (2.2 vs 2.21), 2016 (3.02), 2017 (4.7), 2021 (4.19) and 2025 (3.82), so those years carry little contrast; the real gaps are 2018 (4.98 vs 9.01), 2019 (4.30 vs 6.82) and 2023-2026. Each Sources row flags this.")
note('NPLR_CBN: Union 2022, GCR corroboration (21 Dec 2026)',"GCR (rating-watch note, reported by time.com.ng 26 Sep 2023) quotes Union's 2022 IFRS 9 Stage 3 ratio as 7.4%, matching the existing Notes candidate 74,070 / 1,000,903 = 7.40% exactly (GCR's 6.9% comparative matches Data 2021). Union 2022 IFRS NPLR (%) in Data stays blank (single source, candidate only); a second agency source is not treated as a second report. GCR also quotes an NPL ratio of 4% (2021: 4.3%), which corroborates the bank-printed 4.02% now in NPLR_CBN (%). GCR's own announcement was not located; the figure is from a press report of GCR's note.")
note('NPLR_CBN: Zenith 2009 and 2010 (Fitch)',"Zenith 2009 6.4% (NPLs NGN 48.4bn) and 2010 5.7% (NGN 44.3bn) come from Fitch (rating action commentary 1 Oct 2010; full rating report 9 Sep 2011). Pre-IFRS NGAAP years, Fitch gives no classification basis, so the status is 'pre-IFRS / Fitch unspecified' and they are not confirmed CBN prudential figures. NPLR (%) for these years stays blank in Data.")
note('NPLR_CBN: considered but not entered',"Union 2013-2017: directors'-report ratio is labelled IFRS and equals the IAS 39 individually impaired amount already in Data, so no contrast. Sterling 2024 5.4% (FY2025 AR comparative) vs 5.00% in Data: both bank-reported, neither documented as CBN prudential. Skye 2009 20%, Oceanic 2010 40.74%, Bank PHB 2009 70%, Unity 2010 14.73% / 2011 5.39% (abridged 'Total non-performing loans to total loans', NGAAP era): single-source candidates for NPLR itself, same measure as the NGAAP-era Data values rather than a separate PG series. Diamond printed 9.8 / 9.3 (2011), 5.0 (2014) and Skye 4.9 (2014): basis not stated. GTCO and others: only IFRS ratios are printed except GTCO 2021. Any of these can be added if wanted.")
# ---- Coverage ----
from collections import Counter
cr=C.max_row+2
C.cell(cr,1,'NPLR_CBN (%) coverage (added 21 Dec 2026; basis labels, see Notes)'); C.cell(cr,1).font=copy.copy(C['A20'].font)
cr+=1
for i,h in enumerate(['NPLR_CBN_status','bank-years'],1):
  C.cell(cr,i,h); C.cell(cr,i).font=copy.copy(C['A2'].font)
tot=len(rowidx)
cnt=Counter(D.cell(r,cS).value for r in rowidx.values())
for lab in (L_AR,L_ABR,L_UN,L_FIT,'missing'):
  cr+=1; C.cell(cr,1,lab); C.cell(cr,2,cnt.get(lab,0))
filled=sum(v for k,v in cnt.items() if k!='missing')
cr+=1; C.cell(cr,1,'NPLR_CBN (%) filled / total'); C.cell(cr,2,filled); C.cell(cr,3,tot)
cr+=2; C.cell(cr,1,'NPLR_CBN (%) filled by bank'); C.cell(cr,1).font=copy.copy(C['A20'].font)
bc=Counter(); bt=Counter()
for (b,y),r in rowidx.items():
  bt[b]+=1
  if D.cell(r,cV).value is not None: bc[b]+=1
for b in bc:
  cr+=1; C.cell(cr,1,D.cell(next(r for (bb,yy),r in rowidx.items() if bb==b),1).value); C.cell(cr,2,'%d/%d'%(bc[b],bt[b]))
wb.save(P)
print('saved',len(recs),filled,dict(cnt),dict(bc))
