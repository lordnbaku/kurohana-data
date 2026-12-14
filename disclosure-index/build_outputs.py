import json, sys, re, datetime
sys.path.insert(0,'/workspace/kurohana-data/disclosure-index')
from items import ITEMS, CATS
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter
OUT='/workspace/kurohana-data/disclosure-index/'
rows=json.load(open(OUT+'pilot_rows.json'))
from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE
for _r in rows:
    _r['quote']=ILLEGAL_CHARACTERS_RE.sub('',_r['quote']).replace('\ufb01','fi').replace('\ufb02','fl')
    _r['note']=ILLEGAL_CHARACTERS_RE.sub('',_r['note'] or '')
IT={i['id']:i for i in ITEMS}
FY=2025
SEARCH={i['id']:'; '.join(i['pat']) for i in ITEMS}
LOC={'BSI':'Corporate governance report; board of directors pages; directors\' report','BCM':'Corporate governance report (committee sections, attendance tables)',
 'OWN':'Directors\' report (shareholding analysis, substantial interests, directors\' interests); shareholder information; AGM notice','REM':'Corporate governance report (remuneration section); notes: directors\' emoluments, related parties/key management',
 'RSK':'Risk management report / enterprise risk review; ICFR certifications; capital management note; directors\' report (frauds)','AUD':'Notes (operating expenses: auditors\' remuneration; non-audit services); audit committee report; independent auditor\'s report',
 'RPT':'Notes: related party transactions, insider-related credits; AGM notice (general mandate); directors\' report','FIN':'Financial risk management notes (credit, liquidity, market risk); IFRS 9 policies; contraventions note',
 'ESG':'Sustainability report; directors\' report (employment, donations); climate disclosures','ETH':'Corporate governance report (whistleblowing, code of conduct, securities trading); other national disclosures (customer complaints, whistleblowing compliance)'}
REFS=[
"Central Bank of Nigeria (2006) Code of Corporate Governance for Banks in Nigeria Post Consolidation. Effective 3 April 2006.",
"Central Bank of Nigeria (2014) Code of Corporate Governance for Banks and Discount Houses in Nigeria, and Guidelines for Whistle Blowing in the Nigerian Banking Industry. May 2014; effective 1 October 2014.",
"Central Bank of Nigeria (2023) Corporate Governance Guidelines for Commercial, Merchant, Non-Interest and Payment Service Banks in Nigeria (13 July 2023; effective 1 August 2023), issued with the Corporate Governance Guidelines for Financial Holding Companies.",
"Central Bank of Nigeria (2013) Guidance Notes on Pillar III - Market Discipline.",
"Central Bank of Nigeria (2012) Nigerian Sustainable Banking Principles (circular FPR/DIR/GEN/01/030, September 2012).",
"Central Bank of Nigeria (2004) Circular BSD/1/2004 (18 February 2004): Disclosure of insider related credits in the financial statements of banks.",
"Central Bank of Nigeria (2011) Circular FPR/DIR/CIR/GEN/01/020 (16 August 2011) on consumer complaints help desks and reporting.",
"Financial Reporting Council of Nigeria (2018) Nigerian Code of Corporate Governance 2018; and Regulation on the Adoption and Compliance with the NCCG 2018 (commencement 15 January 2019; reporting for financial years ending after 1 January 2020).",
"Financial Reporting Council of Nigeria (2016) Rule 9: Application of ISA 701 (Communicating Key Audit Matters) in Nigeria (issued 15 November 2016).",
"Securities and Exchange Commission, Nigeria (2011) Code of Corporate Governance for Public Companies in Nigeria (effective 1 April 2011).",
"Securities and Exchange Commission, Nigeria (2021) Guidance on the Implementation of Sections 60-63 of the Investments and Securities Act 2007 (circular of 8 November 2021; compliance date extended to FY2023).",
"Companies and Allied Matters Act 2020 (Act No. 3 of 2020), incl. ss.120, 257, 275, 278, 302-303, 307, 404 and the Fourth Schedule (matters to be dealt with in directors' report).",
"Investments and Securities Act 2007, ss.60-63 (replaced by the Investments and Securities Act 2025).",
"Nigerian Stock Exchange / Nigerian Exchange Ltd (2015) Rulebook of the Exchange, Issuers' Rules: Rule 17.15 (Disclosure of Dealings in Issuers' Shares); Rules Governing Free Float Requirements (as amended); Rules Governing Related Party Transactions (Rule 20).",
"Nigerian Stock Exchange (2018) Sustainability Disclosure Guidelines.",
"IASB: IFRS 7 Financial Instruments: Disclosures; IFRS 9 Financial Instruments; IAS 1 Presentation of Financial Statements (paras 134-136); IAS 24 Related Party Disclosures (para 17-18); ISSB IFRS S1/S2 (2023).",
"Basel Committee on Banking Supervision (1998) Enhancing Bank Transparency. Basel: BIS.",
"Barako, D.G., Hancock, P. and Izan, H.Y. (2006) Factors influencing voluntary corporate disclosure by Kenyan companies. Corporate Governance: An International Review, 14(2), 107-125.",
"Botosan, C.A. (1997) Disclosure level and the cost of equity capital. The Accounting Review, 72(3), 323-349.",
"Cohen, J. (1960) A coefficient of agreement for nominal scales. Educational and Psychological Measurement, 20(1), 37-46.",
"Cooke, T.E. (1989) Disclosure in the corporate annual reports of Swedish companies. Accounting and Business Research, 19(74), 113-124.",
"Hossain, M. (2008) The extent of disclosure in annual reports of banks: the case of India. European Journal of Scientific Research, 23(4), 659-680.",
"Isukul, A.C. and Chizea, J.J. (2017) Corporate governance disclosure in developing countries: a comparative analysis in Nigerian and South African banks. SAGE Open, 7(3). doi:10.1177/2158244017719112.",
"Kribat, M.M., Burton, B. and Crawford, L. (2013) Evidence on the nature, extent and determinants of disclosures in Libyan banks' annual reports. Journal of Accounting in Emerging Economies, 3(2), 88ff. doi:10.1108/20421161311288839.",
"Krippendorff, K. (2004) Content Analysis: An Introduction to Its Methodology (2nd ed.). Thousand Oaks, CA: Sage.",
"Landis, J.R. and Koch, G.G. (1977) The measurement of observer agreement for categorical data. Biometrics, 33(1), 159-174.",
"Linsley, P.M. and Shrives, P.J. (2006) Risk reporting: a study of risk disclosures in the annual reports of UK companies. The British Accounting Review, 38(4), 387-404.",
"Marston, C.L. and Shrives, P.J. (1991) The use of disclosure indices in accounting research: a review article. The British Accounting Review, 23(3), 195-210.",
"Nier, E.W. (2005) Bank stability and transparency. Journal of Financial Stability, 1(3), 342-354.",
"Olowosegun, O. and Moloi, T. (2021) Corporate governance disclosures in the annual reports of Nigerian banks. Acta Commercii, 21(1), a857.",
"Owusu-Ansah, S. (1998) The impact of corporate attributes on the extent of mandatory disclosure and reporting by listed companies in Zimbabwe. The International Journal of Accounting, 33(5), 605-631.",
"Patel, S.A., Balic, A. and Bwakira, L. (2002) Measuring transparency and disclosure at firm-level in emerging markets. Emerging Markets Review, 3(4), 325-337 (the S&P Transparency and Disclosure survey).",
]
PROTOCOL=[
("1. Purpose","The Kurohana Bank Governance Disclosure Index (KBGDI) measures how much governance, risk and sustainability information a Nigerian bank discloses in its annual report. It is a disclosure (transparency) measure, not a judgement of governance quality: an item scores when the information is disclosed, whatever it says."),
("2. Unit of analysis and document","One bank-year. Score the annual report and accounts of the listed entity for the financial year (FY ending 31 December). Use the full integrated annual report where one exists; if only the audited financial statements with governance and directors' reports are available, score that document and record it (flag = 'FS-only'). Use the same entity every year (the listed holding company from its formation, the bank before it). Record the entity type (bank / financial holding company) because some bank-level disclosures move to the bank subsidiary's report after a HoldCo restructuring."),
("3. Retrieving reports","Search in this order: company investor-relations site; NGX doclib (filings titled 'Quarter 5 / Year end financial statement'); AfricanFinancials; sustainabilityreports.com; the Wayback Machine. Record the URL, retrieval date, page count and file name in the Sources sheet. Convert to text (pdftotext -layout) for searching, but always confirm on the PDF page. Pages that are images (auditor's reports, profiles, charts) must be read visually or OCR'd before an item is scored 0."),
("4. Locating each item","Use the 'Typical location' and 'Search terms' columns as a starting point, then read the relevant section. A keyword hit is not evidence on its own: the disclosure must meet the item's wording. Search the whole report (governance report, directors' report, risk report, notes, other national disclosures, sustainability report, AGM notice)."),
("5. Evidence to record","For every bank-item: score (0/1, optionally 0/1/2), the PDF page number (the physical page in the PDF, not the printed folio), a short verbatim quote (about 20-40 words) showing the disclosure, and a note for any judgement call. For a 0, write 'not found', the terms searched and the sections reviewed. No score may be entered without a page and quote (or a 'not found' note)."),
("6. Scoring rules","Binary (primary): 1 if the disclosure meets the item's 'Disclosed if' wording, else 0. Binary 1 = partial-scale 1 or 2. Partial scale (optional, 0/1/2) follows the item's 'Partial-disclosure rule' and is recommended for recent years, where most large banks hit the binary ceiling. Substance over form: the disclosure can be anywhere in the annual report. A reference to a website or separate document does not count unless the item says so (RSK-04 level 2 accepts a separately published Pillar 3 report that the annual report names). A clear statement that something did not occur (e.g. 'no penalties were paid', 'no shareholder holds 5%') counts as disclosure."),
("7. Applicability and the year a requirement took effect","Each item records the first financial year in which the disclosure (or the practice it evidences) became required for Nigerian listed banks; 'voluntary' means no binding requirement yet. Two indices are computed for every bank-year: (a) KBGDI-T (transparency, fixed universe): all 52 items in every year, so scores are comparable over 2009-2026 and capture voluntary disclosure; (b) KBGDI-C (compliance): only items whose requirement was in force in that financial year (year_req <= FY). Items not yet required are still coded (they count in KBGDI-T) but are excluded from the KBGDI-C denominator. Pre-IFRS years (FY2009-FY2011, Nigerian GAAP/SAS): IFRS-referenced items are coded on their substance (e.g. a Nigerian GAAP related-party note counts for RPT-02) for KBGDI-T, and are excluded from KBGDI-C until FY2012. N/A is used only when an item cannot apply to the entity at all (to be documented in the decision log); it is removed from both denominators. For the pilot no item was set to N/A."),
("8. Index formulae","Binary: Index = (sum of item scores / number of applicable items) x 100. Partial: Index = (sum of 0/1/2 scores / (2 x number of applicable items)) x 100. Category sub-indices use the same formula within each category. Because categories have different numbers of items, also report an equal-weighted index = mean of the 10 category sub-indices. The unweighted (dichotomous) approach follows Cooke (1989) and Marston & Shrives (1991); the applicable-items denominator follows Owusu-Ansah (1998)."),
("9. Inter-coder reliability","Two trained coders code a stratified random sample of at least 20% of bank-years independently (cover FY2009-2013, FY2014-2019 and FY2020-2026, and every bank). Compute per-item and overall percentage agreement and Cohen's kappa (binary) and Krippendorff's alpha (ordinal 0/1/2). Targets: agreement >= 90%, kappa >= 0.80 ('almost perfect' >= 0.81, Landis & Koch 1977), alpha >= 0.80. Items with kappa < 0.70 are re-defined in the codebook and that item is re-coded for all bank-years. Disagreements are resolved by discussion and logged as decision rules (versioned codebook). The lead coder re-codes 10% of bank-years after 4+ weeks (test-retest). Coders should be blind to the banks' financial results."),
("10. Quality checks","Check every year-on-year change from 1 to 0 for the same bank (true change or a coding miss). Spot-check 10% of 1s for evidence quality. Keep the document, page and quote so any score can be audited and published."),
("11. Known limitations","Disclosure is not the same as governance quality. Binary scoring has a ceiling effect for large banks in recent years (use the partial scale or quality items). HoldCo restructurings (2016-2024) move bank-level disclosures (credit committee, customer complaints, frauds) to subsidiary reports. Text-layer extraction misses image-only pages and some ligatures, so coders must confirm 0s on the PDF."),
]
wb=Workbook()
H=Font(bold=True,color='FFFFFF'); HF=PatternFill('solid',fgColor='1F3864'); WR=Alignment(wrap_text=True,vertical='top')
def header(ws,cols,widths):
    ws.append(cols)
    for i,c in enumerate(cols,1):
        cell=ws.cell(row=1,column=i); cell.font=H; cell.fill=HF; cell.alignment=WR
        ws.column_dimensions[get_column_letter(i)].width=widths[i-1]
    ws.freeze_panes='B2'
# Checklist
ws=wb.active; ws.title='Checklist'
header(ws,['Item ID','Category','Item','Disclosed if (binary 0/1)','Partial-disclosure rule (0/1/2)','Source provision(s)','Requirement in force from (FY)','Treatment in index','Academic precedent','Typical location','Search terms (regex)'],[9,24,26,48,48,48,12,30,26,30,30])
for it in ITEMS:
    yr=it['year'] if it['year'] else 'Voluntary'
    treat=('Counts in KBGDI-T every year; in KBGDI-C from FY%s'%it['year']) if it['year'] else 'Voluntary: KBGDI-T only'
    ws.append([it['id'],CATS[it['cat']],it['name'],it['crit'],it['partial'],it['src'],yr,treat,it['acad'],LOC[it['cat']],SEARCH[it['id']]])
for r in ws.iter_rows(min_row=2):
    for c in r: c.alignment=WR
# Protocol
wp=wb.create_sheet('Protocol'); header(wp,['Section','Guidance'],[34,140])
for s,t in PROTOCOL: wp.append([s,t])
for r in wp.iter_rows(min_row=2):
    for c in r: c.alignment=WR
wp.freeze_panes='A2'
# Pilot scores
ps=wb.create_sheet('Pilot_scores')
header(ps,['Bank','FY','Document scored','Item ID','Category','Item','Score (0/1)','Required in FY2025?','PDF page','Evidence quote','Coder note'],[14,6,40,9,22,26,9,10,8,90,50])
for r in rows:
    it=IT[r['item']]
    req='Yes' if (it['year'] and it['year']<=FY) else 'No (voluntary)'
    q=r['quote'] if r['score']==1 else (r['quote'] if r['quote'] else 'not found')
    note=r['note'] if r['note'] else ''
    if r['score']==0 and not note: note='not found'
    ps.append([r['bank'],FY,r['title'],r['item'],CATS[it['cat']],it['name'],r['score'],req,r['page'] or '',q,note])
for row in ps.iter_rows(min_row=2):
    for c in row: c.alignment=WR
    if row[6].value==0:
        for c in row: c.fill=PatternFill('solid',fgColor='FCE4D6')
ps.auto_filter.ref=ps.dimensions
# Summary
sm=wb.create_sheet('Summary')
banks=list(dict.fromkeys(r['bank'] for r in rows))
cats=list(CATS)
cols=['Bank','Document scored','Items disclosed (of 52)','KBGDI-T % (all 52 items)','Mandatory items in force FY2025','Mandatory items disclosed','KBGDI-C % (compliance)','Equal-weighted category index %']+[CATS[c]+' %' for c in cats]+['Items not found']
header(sm,cols,[14,40,11,11,11,11,11,12]+[12]*len(cats)+[60])
summary=[]
for b in banks:
    br=[r for r in rows if r['bank']==b]
    tot=sum(r['score'] for r in br); n=len(br)
    mand=[r for r in br if IT[r['item']]['year'] and IT[r['item']]['year']<=FY]
    msc=sum(r['score'] for r in mand)
    catv=[]
    for c in cats:
        cr=[r for r in br if IT[r['item']]['cat']==c]; catv.append(round(100*sum(r['score'] for r in cr)/len(cr),1))
    nf=', '.join(r['item'] for r in br if r['score']==0)
    rowv=[b,br[0]['title'],tot,round(100*tot/n,1),len(mand),msc,round(100*msc/len(mand),1),round(sum(catv)/len(catv),1)]+catv+[nf]
    sm.append(rowv); summary.append(rowv)
sm.append([])
sm.append(['Mean','',round(sum(s[2] for s in summary)/len(summary),1),round(sum(s[3] for s in summary)/len(summary),1),'','',round(sum(s[6] for s in summary)/len(summary),1),round(sum(s[7] for s in summary)/len(summary),1)])
sm.append([])
sm.append(['Notes','Pilot scored FY2025 annual reports (no FY2025 report was missing). Binary scoring. KBGDI-T denominator = 52 items; KBGDI-C denominator = 51 items in force in FY2025 (ESG-04 climate disclosure is voluntary). Holding companies (GTCO, Access, First HoldCo, Stanbic IBTC, FCMB, Sterling) were scored on the listed HoldCo report; Wema replaces Union Bank (next-largest NGX-listed Nigerian commercial bank by FY2025 total assets, N5.07trn). First HoldCo was scored on its audited financial statements with governance report because the full annual report could not be downloaded, which likely understates its ESG and ethics items.'])
for row in sm.iter_rows(min_row=2):
    for c in row: c.alignment=WR
# item difficulty
idf=wb.create_sheet('Item_results')
header(idf,['Item ID','Category','Item','Banks disclosing (of 10)','Banks not disclosing'],[9,26,30,12,60])
for it in ITEMS:
    ir=[r for r in rows if r['item']==it['id']]
    idf.append([it['id'],CATS[it['cat']],it['name'],sum(r['score'] for r in ir),', '.join(r['bank'] for r in ir if r['score']==0)])
for row in idf.iter_rows(min_row=2):
    for c in row: c.alignment=WR
# Sources
so=wb.create_sheet('Sources')
header(so,['Bank','Document','File (box)','Source URL'],[14,60,40,90])
urls={}
for f in ['urls.tsv','urls2.tsv','urls3.tsv','urls4.tsv','urls_disclosure.tsv']:
    try:
        for line in open('/workspace/kurohana-data/pdfs/'+f):
            p=line.rstrip('\n').split('\t')
            if len(p)==2: urls[p[0]]=p[1]
    except FileNotFoundError: pass
docmap={'zenith_ar2025':'zenith_ar2025.pdf','gtco_fy25_ar':'gtco_fy25_ar.pdf','access_fy25_ar_full':'access_fy25_ar_full.pdf','uba_fy25_ar':'uba_fy25_ar.pdf','first_fy25_fs':'first_fy25_fs.pdf','fidelity_fy25_ar':'fidelity_fy25_ar.pdf','stanbic_fy25_ar_full':'stanbic_fy25_ar_full.pdf','fcmb_fy25_ar_full':'fcmb_fy25_ar_full.pdf','sterling_fy25_ar_holdco':'sterling_fy25_ar_holdco.pdf','wema_fy25_ar':'wema_fy25_ar.pdf'}
for b in banks:
    r=[x for x in rows if x['bank']==b][0]; f=docmap[r['doc']]
    so.append([b,r['title'],'/workspace/kurohana-data/pdfs/'+f,urls.get(f, urls.get('stanbic_fy25_ar.pdf','') if 'stanbic' in f else (urls.get('first_fy25_ar.pdf','see urls.tsv') if 'first' in f else 'see urls.tsv'))])
so.append([]); so.append(['Regulatory texts used to verify provisions (saved in /workspace/kurohana-data/disclosure-index/sources)'])
for k,u in [('CBN 2006 Code','https://www.cbn.gov.ng/OUT/PUBLICATIONS/BSD/2006/CORPGOV-POSTCONSO.PDF'),('CBN 2014 Code + Whistle-blowing Guidelines','https://www.cbn.gov.ng/out/2014/fprd/circular%20on%20code%20of%20circular%20on%20corporate%20governance%20and%20whistle%20blowing-may%202014%20(3).pdf'),('CBN 2023 CG Guidelines','https://www.cbn.gov.ng/Out/2023/FPRD/Circular%20and%20Guidelines%20for%20Corporate%20Governance.pdf'),('NCCG 2018','https://frcnigeria.gov.ng/wp-content/uploads/2025/04/Nigerian-Code-of-Corporate-Governance-2018.pdf'),('CAMA 2020','https://nipc.gov.ng/assets/resources/companies-and-allied-matters-act-2020/cama-2020-gazetted.pdf'),('CBN Pillar III Guidance Notes','https://www.cbn.gov.ng/Out/2013/BSD/7Guidance%20Notes%20Disclosure%20Requirement%20Revised.pdf')]:
    so.append(['',k,'',u])
for row in so.iter_rows(min_row=2):
    for c in row: c.alignment=WR
# References
rf=wb.create_sheet('References'); header(rf,['Reference'],[160])
for x in REFS: rf.append([x])
for row in rf.iter_rows(min_row=2):
    for c in row: c.alignment=WR
wb.save(OUT+'checklist.xlsx')
json.dump(dict(summary=summary,cats=[CATS[c] for c in cats]),open(OUT+'summary.json','w'))
print('xlsx ok')
for s in summary: print(s[0],s[2],s[3],s[6],s[7],'|',s[-1])
