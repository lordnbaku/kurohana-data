import json, sys
sys.path.insert(0,'/workspace/kurohana-data/disclosure-index')
from items import ITEMS, CATS
import importlib.util
spec=importlib.util.spec_from_file_location('bo','/workspace/kurohana-data/disclosure-index/build_outputs.py')
src=open('/workspace/kurohana-data/disclosure-index/build_outputs.py').read()
ns={}
exec(src.split('wb=Workbook()')[0],ns)
PROTOCOL=ns['PROTOCOL']; REFS=ns['REFS']
S=json.load(open('/workspace/kurohana-data/disclosure-index/summary.json'))
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.section import WD_ORIENT
d=Document()
st=d.styles['Normal']; st.font.name='Calibri'; st.font.size=Pt(10)
sec=d.sections[0]; sec.orientation=WD_ORIENT.LANDSCAPE; sec.page_width, sec.page_height = sec.page_height, sec.page_width
for m in ('left_margin','right_margin','top_margin','bottom_margin'): setattr(sec,m,Cm(1.8))
d.add_heading('Kurohana Bank Governance Disclosure Index (KBGDI)',0)
d.add_paragraph('Disclosure checklist, scoring protocol and FY2025 pilot. Version 1.0, 13 December 2026. Prepared for Oluwaseun Isaiah Jimoh-Ibrahim, Kurohana Ltd (Advisory & Financial Intelligence Division).')
d.add_heading('1. Overview',1)
d.add_paragraph('The KBGDI is a 52-item, 10-category disclosure index for scoring Nigerian commercial banks from their published annual reports. Every item is tied to a citable Nigerian requirement (CBN Codes 2006/2014 and Corporate Governance Guidelines 2023, NCCG 2018, SEC Code 2011 and ICFR guidance, NGX rules, CAMA 2020, CBN circulars and Pillar III guidance, IFRS) or to established academic disclosure indices, and records the first financial year the requirement applied. Each item is scored 0/1 (primary) with an optional 0/1/2 partial-disclosure scale. Each score is backed by a PDF page number and a verbatim quote, so the index can be audited and published.')
d.add_heading('2. Design choices',1)
for b in [
 'Unweighted dichotomous index (Cooke 1989; Marston & Shrives 1991), the dominant approach in the bank-disclosure literature (Hossain 2008; Kribat et al. 2013; Isukul & Chizea 2017). An optional 0/1/2 scale gives finer scores for recent years, where most large banks hit the binary ceiling. Binary 1 means a partial score of 1 or 2.',
 'Items are grounded in the specific annual-report disclosure lists of Nigerian bank regulation: CBN 2014 Code s.5.1.2 and CBN 2023 Guidelines s.26.1 (A-N); NCCG 2018 Recommended Practice 28.2; the CAMA 2020 Fourth Schedule; IFRS 7 / IAS 24; and CBN circulars. Academic precedents (S&P Transparency & Disclosure, Patel et al. 2002; Botosan 1997; Linsley & Shrives 2006; Nier 2005; Basel Committee 1998) are recorded for each item.',
 'Ten categories: board structure, independence and evaluation (9); board committees (6); ownership and shareholder rights (4); remuneration (4); risk management and internal control (6); audit (4); related parties (3); financial and risk transparency (6); sustainability and ESG (5); whistleblowing, ethics and conduct (5).',
 'Requirement year treatment: two indices for every bank-year. KBGDI-T (transparency) uses all 52 items in every year, which keeps the series comparable over 2009-2026. KBGDI-C (compliance) only counts items whose requirement was in force in that financial year.',
 'Items avoid overlap (e.g. related-party approval policy, RPT-01, is separate from the securities trading policy, ETH-04). Where a generic statement could be mistaken for disclosure, the criterion says what does not count (e.g. a general statement about fraud controls is not disclosure of frauds and forgeries).',
 'Scoring is restricted to the annual report (integrated report preferred; otherwise audited financial statements with the governance and directors\' reports), so the source is the same document across banks and years.']:
    d.add_paragraph(b,style='List Bullet')
d.add_heading('3. The checklist',1)
for c,cn in CATS.items():
    d.add_heading(f'{c} - {cn}',2)
    t=d.add_table(rows=1,cols=5); t.style='Light Grid Accent 1'
    for i,h in enumerate(['ID / item','Disclosed if (0/1)','Partial rule (0/1/2)','Source provision(s)','In force from']): t.rows[0].cells[i].text=h
    for it in [x for x in ITEMS if x['cat']==c]:
        r=t.add_row().cells
        r[0].text=f"{it['id']} {it['name']}"; r[1].text=it['crit']; r[2].text=it['partial']; r[3].text=it['src']+(('  Precedent: '+it['acad']) if it['acad'] else ''); r[4].text=str(it['year']) if it['year'] else 'Voluntary'
    for row in t.rows:
        for i,w in enumerate([Cm(4),Cm(6.5),Cm(6),Cm(7.5),Cm(2)]):
            row.cells[i].width=w
            for p in row.cells[i].paragraphs:
                for run in p.runs: run.font.size=Pt(8.5)
d.add_heading('4. Scoring protocol',1)
for s,tx in PROTOCOL:
    d.add_heading(s,2); d.add_paragraph(tx)
d.add_heading('5. FY2025 pilot results',1)
d.add_paragraph('All ten banks were scored on their FY2025 annual reports (binary scale; coder: Hoppi; 13 December 2026). The Pilot_scores sheet of checklist.xlsx holds all 520 bank-item decisions, each with a PDF page and quote. Wema Bank replaces Union Bank. KBGDI-C excludes the voluntary climate item ESG-04 (51 items).')
t=d.add_table(rows=1,cols=6); t.style='Light Grid Accent 1'
for i,h in enumerate(['Bank','Items disclosed /52','KBGDI-T %','KBGDI-C %','Equal-weighted %','Items not disclosed']): t.rows[0].cells[i].text=h
for s in sorted(S['summary'],key=lambda x:-x[3]):
    r=t.add_row().cells; r[0].text=s[0]; r[1].text=str(s[2]); r[2].text=str(s[3]); r[3].text=str(s[6]); r[4].text=str(s[7]); r[5].text=s[-1] or '-'
d.add_paragraph()
for b in [
 'Ceiling effect: on the binary scale, nine of the ten banks score between 88% and 100% for FY2025. The binary index will vary much more over 2009-2026 as requirements came in, but separating banks in recent years needs the 0/1/2 scale or stricter quality items.',
 'The items that separated banks most were whistleblowing statistics (ETH-02: only Zenith discloses them), per-director tenure (BSI-04), customer complaint statistics (ETH-05), the related-party approval policy (RPT-01), and the credit committee and frauds items at holding-company level.',
 'Holding-company effect: GTCO, Stanbic IBTC and First HoldCo move some bank-level disclosures (credit committee, frauds and forgeries, customer complaints) into the bank subsidiary\'s report. In the pilot these items score 0 for the HoldCo document. For the panel, choose the entity consistently and flag HoldCo years.',
 'First HoldCo was scored on its audited financial statements and governance report because the full integrated annual report could not be downloaded. Its ESG and ethics zeros may reflect the document, not non-disclosure, so it should be re-scored when the full report is obtained.']:
    d.add_paragraph(b,style='List Bullet')
d.add_heading('6. Extending to 2009-2026',1)
d.add_paragraph('Scoring the full panel needs about 170-180 annual reports (10 banks x 18 years). Older reports come from NGX doclib, company archives, AfricanFinancials and the Wayback Machine. Image-only PDFs need OCR. Each report takes about 1-1.5 hours for a trained human coder, or about 30-45 minutes with the semi-automated candidate search used in the pilot plus human confirmation. At least 20% of bank-years should be double-coded for reliability. Entity changes (HoldCo formations, e.g. FBN Holdings 2012, Stanbic IBTC Holdings 2012, FCMB Group 2012, GTCO 2021, Access Holdings 2022, Sterling HoldCo 2024) and pre-IFRS years (FY2009-2011) are handled by the rules in protocol sections 2 and 7.')
d.add_heading('References',1)
for x in REFS: d.add_paragraph(x,style='List Bullet')
d.save('/workspace/kurohana-data/disclosure-index/checklist.docx'); print('docx ok')
