# Governance measures: phase 1 definitions and replicability

Prepared 15 Dec 2026 by Hoppi. Phase 1 only: nothing has been scored and the panel (`panel/verified_panel_2009_2026.xlsx`) has not been changed.

Seun chose to do both: (A) rebuild the thesis governance scores the way the thesis built them, and (B) score the new 52-item KBGDI checklist across all banks and years as a robustness check.

## 1. Sources checked

| Source | What it gave |
|---|---|
| `/workspace/thesis-corrections/revised-thesis.docx` (latest version, corrections submitted 13 Dec 2026) | Section 3.8 and Table 3.3 definitions; section 4.3 variable list; Appendix B data table; Appendix C "Variable Construction" |
| `/workspace/thesis-plan/thesis.txt`, `thesis2.txt`; `/workspace/thesis-papers/src/thesis_nov.txt`, `thesis_jul.txt`, `Thesis_Resubmission_13Jul.pdf` | Same definitions; checked for differences between versions (none on these variables, except July calls Regulatory Clarity a 6-item scale) |
| `/workspace/rmp/drive/3.0.tex.txt`, `/workspace/rmp/drive/txt/attached_thesis.txt` | Same definitions |
| Embedded images in the revised thesis (all 87 extracted and OCR'd) | Appendix A is the survey questionnaire, participant information, interview guide and ethics forms. **No disclosure checklist is among them.** |
| `/workspace/thesis-papers/data/sheets/Banks_Data__Table_1.csv` and `Bank_Data2__Table_1.csv` (from Seun's Numbers workbook, the original Bank_Data2) | Full column headings with the long names of every governance column, plus the 160 thesis values used for the checks in section 3 |
| `/workspace/kurohana-data-repo/panel/notes.txt` | Earlier note that these are researcher-constructed scores |
| Google Drive (read only): searched CGDI, checklist, disclosure index, disclosure, appendix, scoring, Bank_Data2, panel, governance index, Nigerian Banking Data, Disclosure Items, Best Practice Score, AML/CFT, 45 items, 60-item, scoring sheet | No checklist found in any readable file. Two files named **CHECKLIST.pdf** and **CHECKLIST_.jpeg** (both dated 1 Mar 2026) exist but could not be read: CHECKLIST.pdf is a CamScanner scan with no text layer, the jpeg is an image, and the Drive connector cannot download the raw bytes. **These two files are the most likely place for the original checklist and need to be opened by Seun or in a browser.** Several Drive .docx files (Paper 1 CGIJBS draft, Note 2.docx, 09.09.25 Discuss and Conclustion.docx, complete thesis 09.09.25, RQ1_Study_Guide.docx) also could not be read as text. |

Page numbers below are the thesis's own page numbers from the revised thesis table of contents. Line references are to the extracted text.

## 2. How the thesis defines each measure

### 2.1 The three indices used in the regressions

**CGDI: Corporate Governance Disclosure Index (0–100).** The thesis gives two different item counts:

- Section 3.8 (p. 185): "(i) Disclosure (CGDI): 60-item checklist based on OECD (2015) and CBN (2018) templates, scored 1 for disclosed items (e.g., board composition, risk policies) in annual reports/governance statements, scaled 0–100 for informational breadth and timeliness (see Appendix C below)."
- Table 3.3 (p. 187): "CGDI | Disclosure index (60-item checklist / 60 × 100) | Annual reports, OECD/CBN templates".
- Section 4.3 (RQ3): "governance indices manually extracted from annual reports and scored against the CBN 2014 Code. Variables include ... CGDI (0–100 scale across 45 items on board composition, risk committees, audit, remuneration, and stakeholder engagement)".
- Table notes in Chapter 4 and Appendix B: "CGDI = Corporate Governance Disclosure Index (0–100; 45 items)".
- Appendix C.2, "Variable Construction" (p. 414): "CGDI: Corporate Governance Disclosure Index (0–100); 45 items covering board composition, risk committee, audit, remuneration, and stakeholder engagement."
- Section 2.2.2 (p. 50) describes the content in prose: "detailed revelations on board composition and tenure dynamics, risk management protocols including stress testing outcomes, related-party transactions with valuation justifications, conflict-of-interest resolutions via independent committee reviews, and remuneration policies tied to long-term performance metrics".
- The cross-reference "(see Appendix C below)" does not lead to a checklist. Appendix C is "Detailed Regression Diagnostics", and Appendix A holds only the survey and interview instruments.

**The data settles the item count at 45.** In the Banks Data sheet the column next to CGDI is headed "Disclosure Items (45 max)" (DI). DI takes whole-number values from 26 to 44, and CGDI equals 100 × DI / 45 rounded to the nearest whole number in 159 of the 160 thesis bank-years (the one exception is a GTBank 2014 value of 95 where 43/45 = 95.6 would round to 96). So the scores used in the thesis were built on a 45-item checklist, and the "60-item" wording in section 3.8 and Table 3.3 is inconsistent with the data.

**The full CGDI item list was not found anywhere on the box or in readable Drive files.** Only the five topic areas (board composition, risk committee, audit, remuneration, stakeholder engagement) and the prose examples above are available. Items, wording and any weighting cannot be recovered from these sources.

**OPEFF: practice index in Table 4.1.**

- Section 3.8 (p. 185): "(ii) Practice (OPEFF): 100 × (1 – cost-to-income ratio); higher scores indicate efficient, controlled processes mitigating underwriting errors (COSO, 2013)."
- Table 3.3 (p. 187): "OPEFF | Practice index (100 × (1 – cost-to-income ratio)) | Bank income statements".
- Hypothesis 1 names "Practice Index (OPEFF)".
- In the thesis data, though, OPEFF is not the cost-to-income measure. It sits 6 points above PIND in 142 of 160 rows (5 points for all GTBank years to 2021 and 4 points for GTBank 2022–24 and Access 2023–24), and it ranges from 78 to 100. It correlates 0.999 with PIND. The revised thesis itself says: "Tables 4.2 and 4.6 use a related practice measure, PIND; the two coincide up to a bank-specific constant before 2015 but differ after it (Appendix B)" (Table 4.1 note). The panel notes already flag that the thesis OPEFF implies cost-to-income ratios of 0–6%.

**PIND: Practice Index (0–100).**

- Appendix C.2 (p. 414): "PIND: Practice Index (0–100); 30 implementation metrics (e.g., loan-monitoring frequency, digital credit scoring, customer-satisfaction scores)."
- Section 4.3: "PIND (0–100 scale with 30 implementation metrics like loan-monitoring and digital scoring)".
- Other notes say PIND is "the same measure as OPEFF in Table 4.1" (Table 4.5 note) or "labelled OPEFF in Table 4.1" (dynamic table note). The thesis is not consistent about whether PIND and OPEFF are one measure.
- The 30 metrics are not listed anywhere.
- In the data PIND rises by exactly 2 points a year for long runs in every bank (for example Zenith 72, 74, ..., 92 from 2009 to 2019; Sterling rises by 2 every year from 2009 to 2024).

**COMID: Compliance Index (0–100).**

- Section 3.8 (p. 185): "(iii) Compliance (COMID): Weighted composite (equal weights) of prudential-return timeliness (days late), CAMELS rating accuracy, and audit discrepancies remediation speed (days to resolve CBN findings), normalised 0–100 for behavioural adherence beyond binary compliance."
- Table 3.3 (p. 187): "COMID | Compliance index (Weighted composite of return accuracy, CAMELS, remediation speed (0–100)) | CBN supervision archives".
- Appendix C.2: "COMID: Compliance Index (0–100); regulatory filings adherence."
- Section 2.2.3 area describes a "Banking Compliance Index" built from "the accuracy and timeliness of prudential returns submitted to the Central Bank of Nigeria (CBN), the velocity and thoroughness of remediation for identified infractions ..., the integration of compliance training into board oversight agendas ..., and the embedding of compliance risk assessments within enterprise-wide risk management frameworks". This is literature-review prose, not a stated scoring rule.
- The three components named in section 3.8 (return timeliness, CAMELS accuracy, remediation speed) do not match the four component columns in the data (REGSCORE, AMSCORE, RIKMSC, OPSCORE; see 2.2).

### 2.2 Columns that appear only in the data table

Appendix B (p. 344) prints the panel with these columns: `No | Year | NPLR | NPLV | TLV | MC | SP | SOUT | TCAR | T1C | CGDI | DI | TRISK | PIND | CSAT | DADOP | OPEFF | BPSCORE | COMID | REGSCORE | AMSCORE | RIKMSC | OPSCORE | PENT | GDPPC | LnGDPPC | GDPPCUSD`. The thesis text never defines DI, TRISK, CSAT, DADOP, BPSCORE, REGSCORE, AMSCORE, RIKMSC or OPSCORE. Their long names come from the Banks Data sheet of the original workbook:

| Column | Heading in Banks Data sheet | Group heading |
|---|---|---|
| CGDI | Corporate Governance Disclosure Index (CGDI) Score (%) | Transparency Index |
| DI | Disclosure Items (45 max) | Transparency Index |
| TRISK | Transparency Rank (values such as "6th", "3rd") | Transparency Index |
| (text) | Key Disclosures (free text, e.g. "Moderate disclosure") | Transparency Index |
| PIND | Practice Index (%) | Banks Practice Indices |
| CSAT | Customer Satisfaction | Banks Practice Indices |
| DADOP | Digital Adoption | Banks Practice Indices |
| OPEFF | Operational Efficiency | Banks Practice Indices |
| BPSCORE | Best Practice Score | Banks Practice Indices |
| COMID | Compliance Index (%) | Compliance Measurement Framework Methodology |
| REGSCORE | Regulatory Score | Compliance Measurement Framework Methodology |
| AMSCORE | AML/CFT Score | Compliance Measurement Framework Methodology |
| RIKMSC | Risk Mgt Score | Compliance Measurement Framework Methodology |
| OPSCORE | Operational Score | Compliance Measurement Framework Methodology |
| PENT | Penalties (₦ Million) | Compliance Measurement Framework Methodology |

No items, weights, scales or sources are given for any of these components.

## 3. What the thesis values themselves show

These checks use the 160 thesis bank-years (10 banks, 2009–2024) in `Banks_Data__Table_1.csv`. They describe the stored numbers; they do not prove how the numbers were produced.

- **CGDI and DI:** CGDI = round(100 × DI / 45), as above. DI is a count out of 45.
- **TRISK** is not the within-year rank of CGDI (it matches in only 26% of rows; correlation 0.82). It runs from 1 to 8 while there are 10 banks.
- **Practice components are fixed offsets of PIND:** CSAT = PIND − 1 in all 160 rows; BPSCORE = PIND + 3 in all 160 rows; OPEFF = PIND + 6 in 142 rows (otherwise +5 or +4). CSAT, BPSCORE and OPEFF therefore carry no information beyond PIND.
- **Compliance components are near-fixed offsets of COMID:** REGSCORE = COMID + 2 (159 rows), AMSCORE = COMID − 3 (158), RIKMSC = COMID + 3 (159), OPSCORE = COMID − 2 (158). Correlations with COMID are 0.997–0.9998.
- **DADOP** rises smoothly every year for every bank (for example Sterling 32, 36, 40, 46, 52, 58, 62, ... 86), with the banks keeping almost the same order throughout.
- **PIND** moves in exact steps of 2 for long runs (section 2.1).

Taken together, the component columns are mechanical transforms of the index columns, and PIND and DADOP follow near-linear time trends. A rebuild from annual reports would not be expected to reproduce these series even with the original rules, so phase 2 should treat any thesis-style rebuild as a new scoring exercise validated against the thesis values, not as a recovery of them.

## 4. Can each measure be replicated from public annual reports alone?

| Measure | Thesis definition (short) | Replicable from annual reports? | Reason |
|---|---|---|---|
| CGDI | Disclosure index, 0–100; 60-item (§3.8, Table 3.3) or 45-item (§4.3, App. C.2); data shows 45 | **Partly** | Source is annual reports/governance statements, and scoring is binary per item, so it is replicable in principle. But the item list is not in any source found, and the item count conflicts (60 vs 45). Needs the original checklist (possibly CHECKLIST.pdf / CHECKLIST_.jpeg on Drive). Without it, only a proxy scored on a new, documented checklist is possible, and that would not be "the thesis CGDI". |
| DI | Disclosure Items (45 max) | **Partly** | Same checklist as CGDI; DI is the raw count behind CGDI. |
| TRISK | "Transparency Rank" (data heading only) | **No** | Never defined; not the within-year rank of CGDI. Ranking rule and source unknown. |
| PIND | Practice index, 30 implementation metrics (e.g. loan-monitoring frequency, digital credit scoring, customer-satisfaction scores) | **No** (as defined) | The 30 metrics are not listed; the examples include internal operating and customer data not published in annual reports. Also described as OPEFF in some notes. |
| CSAT | Customer Satisfaction (data heading only) | **No** | Undefined; customer-satisfaction scores are not annual-report disclosures; equals PIND − 1 in the data. |
| DADOP | Digital Adoption (data heading only) | **No** | Undefined; no scoring rule or source; smooth yearly trend in the data. |
| OPEFF | 100 × (1 − cost-to-income ratio) (§3.8, Table 3.3) | **Yes, for the stated formula** / **No, for the stored thesis series** | Cost-to-income comes from the income statement in annual reports. The panel already holds this as OPEFF for 198 of 258 bank-years. The stored thesis OPEFF is an offset of PIND, not 100 × (1 − CIR), so the formula version is a separate, documented series and must not be spliced onto the thesis column. |
| BPSCORE | Best Practice Score (data heading only) | **No** | Undefined; equals PIND + 3 in the data. |
| COMID | Equal-weighted composite of prudential-return timeliness, CAMELS rating accuracy and remediation speed; "CBN supervision archives" (Table 3.3) | **No** | CAMELS ratings and CBN supervisory records of return lateness and remediation times are not public. Only a public proxy (for example penalties disclosed in annual reports, PENT) could stand in, and that would be a different measure. |
| REGSCORE | Regulatory Score (data heading only) | **No** | Undefined; grouped under compliance; near-fixed offset of COMID. Likely supervisory in nature, but the thesis does not say. |
| AMSCORE | AML/CFT Score (data heading only) | **No** | Undefined; near-fixed offset of COMID. Some AML disclosures exist in annual reports, but no rule is given. |
| RIKMSC | Risk Mgt Score (data heading only) | **No** | Undefined; near-fixed offset of COMID. |
| OPSCORE | Operational Score (data heading only) | **No** | Undefined; near-fixed offset of COMID. |

## 5. Overlap between KBGDI and CGDI

KBGDI (`disclosure-index/checklist.xlsx`, `items.py`, v1.0 of 13 Dec 2026) has 52 items in 10 categories, scored from annual reports, with an FY2025 pilot on 10 banks. Because the CGDI item list is missing, the overlap can only be mapped at the level of the CGDI topic areas the thesis names: board composition, risk committee, audit, remuneration and stakeholder engagement (§4.3, Appendix C.2), plus the §2.2.2 prose examples (tenure, stress testing, related-party transactions, conflicts of interest, remuneration linked to long-term performance).

| CGDI topic area named in the thesis | KBGDI items that fall in it | Count |
|---|---|---|
| Board composition (and tenure) | BSI-01 composition and roles; BSI-02 independent directors; BSI-03 profiles; BSI-04 tenure; BSI-05 meetings and attendance; BSI-06 gender diversity; BSI-07 induction; BSI-08 evaluation; BSI-09 code compliance statement; BCM-01 committee membership; BCM-04 nomination and governance committee | 11 |
| Risk committee / risk management | BCM-03 risk management committee; BCM-06 credit committee; RSK-01 ERM framework; RSK-02 significant risks; RSK-03 internal control over financial reporting; RSK-04 capital adequacy; RSK-06 business continuity | 7 |
| Audit | BCM-02 audit committees; AUD-01 external auditor and fees; AUD-02 internal audit; AUD-03 audit committee report; AUD-04 key audit matters | 5 |
| Remuneration | BCM-05 remuneration committee; REM-01 remuneration policy; REM-02 NED remuneration; REM-03 executive compensation; REM-04 pay-for-performance and clawback | 5 |
| Stakeholder engagement | OWN-04 shareholder engagement and rights; ESG-05 donations and community; ETH-05 customer complaints | 3 |
| §2.2.2 examples outside the five areas: related parties, conflicts of interest | RPT-01 related-party policy; RPT-02 related-party transactions; RPT-03 insider-related credits; ETH-03 code of conduct and conflicts of interest | 4 |
| Not named for CGDI | OWN-01, OWN-02, OWN-03 (ownership); RSK-05 frauds and forgeries; FIN-01 to FIN-06 (loan quality, concentration, liquidity, market risk, ECL, penalties); ESG-01 to ESG-04; ETH-01, ETH-02 whistleblowing; ETH-04 securities trading policy | 17 |

So about 31 of the 52 KBGDI items sit inside the topic areas the thesis names for CGDI, and 35 if the related-party and conflict examples are included. The two indices measure the same broad idea (governance disclosure in annual reports) but cannot be shown to share items until the CGDI list is found. KBGDI also differs in design: it records partial disclosure (0/1/2) as well as binary scores, and it has a compliance-adjusted version (KBGDI-C) that counts an item only from the year it became mandatory.

## 6. Annual-report coverage for scoring

Checked: `/workspace/kurohana-data/pdfs`, `/workspace/kurohana-data/v2/pdfs` (the core banks' report collection), `/workspace/kurohana-data/pdfs_expansion`, the expansion inventory (`expansion/build/inventory_rows.json`) and the Sources sheet. A bank-year counts as "full AR with CG content" when a report of that year is on the box and its text contains a corporate governance report (at least 3 mentions of corporate governance and 2 of audit committee). The classification is automatic with manual checks of borderline files, so a few may move on inspection.

| Document available for the bank-year | Bank-years (of 258) |
|---|---|
| Full annual report with corporate governance content | 192 |
| Partial: abridged statements, short NSE releases, or an annual report/financial statements without a governance report section | 28 |
| No report on the box | 26 |
| 2026 (9M interim only; FY2026 annual reports not yet published) | 12 |

Partial bank-years (28): Fidelity 2010, 2012, 2015; FCMB 2012, 2013; First 2014, 2015, 2016; Stanbic 2013, 2014; Zenith 2013; Wema 2012, 2014; Skye 2009, 2010, 2012, 2013, 2015; Unity 2015, 2025 (2025 file is a creditors'/scheme document); Oceanic 2009, 2010; Afribank 2010; Bank PHB 2009, 2010; Finbank 2010; Intercontinental 2010; Spring 2010.

No report (26): Zenith 2009–2012; First 2009–2012; FCMB 2009–2011; Stanbic 2010–2012; Wema 2009–2011, 2013; Skye 2016–2018; Unity 2024; Afribank, Finbank, Intercontinental and Spring 2009. Some of these may still be obtainable from bank websites, NGX or the Wayback Machine (not searched in this phase).

Of the 160 thesis bank-years, 133 have a full annual report with governance content on the box, 11 have only partial documents and 14 have none. (Union 2023 and 2024 are in the thesis but not in the panel, which ends Union at 2022.) Those 133 are the set on which a rebuilt CGDI could be compared with the thesis CGDI.

Wema file note: `wema_2013_n0` is Wema's FY2012 annual report, not FY2013.

## 7. Work estimate

- **KBGDI (B):** 52 binary decisions per bank-year, each with a page reference. For 192 full reports that is about 10,000 item decisions. At roughly 20–40 minutes per report with keyword search plus manual reading, that is about 65–130 hours of scoring, plus time to score partial documents (only the items the document can support; the rest left blank and marked) and a second-coder check on a sample. Spread over executor runs of about 50 minutes, this is many runs, so results should be committed bank by bank.
- **Thesis CGDI (A):** cannot start until the 45-item list is found. Once found, it is one binary decision per item, so about 45/52 of the KBGDI effort on the same documents, and the 133 overlapping thesis bank-years can be checked against the thesis CGDI.
- **OPEFF by the stated formula:** already in the panel for 198 bank-years; no new scoring.
- **PIND, COMID and component columns:** cannot be rebuilt as defined.

## 8. Recommended phase 2 plan

1. Ask Seun for the original CGDI checklist: first open Drive CHECKLIST.pdf and CHECKLIST_.jpeg, and if they are not it, ask whether he still has the scoring sheet.
2. If the checklist turns up: score CGDI (and DI) on every bank-year with a usable annual report, record page and quote for each item, and compare with the thesis CGDI on the 133 overlapping thesis bank-years. Report agreement rather than forcing a match.
3. If it does not: do not invent a 45-item list. Use KBGDI, and optionally a KBGDI sub-score limited to the CGDI topic areas in section 5, labelled clearly as a proxy.
4. Score KBGDI across all bank-years with full annual reports (192), mark partial documents as partial, and leave 2026 and missing reports blank.
5. Keep the formula-based OPEFF already in the panel as the operational-efficiency measure, separate from the thesis OPEFF column.
6. Do not rebuild PIND, COMID, TRISK, CSAT, DADOP, BPSCORE, REGSCORE, AMSCORE, RIKMSC or OPSCORE; record them as not replicable, with COMID needing CBN supervisory data.
