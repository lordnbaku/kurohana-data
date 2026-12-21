# KBGDI phase 2: scoring log

Checklist: KBGDI v1.0 in disclosure-index/ (52 items, binary 0/1). Conventions follow the checklist Protocol and the FY2025 pilot.

## Files
- kbgdi_items_long.csv: one row per bank-year-item. Columns: score (1/0/unclear, or partial, or blank), PDF page, quote, note.
- kbgdi_bank_year_summary.csv: one row per bank-year. Columns: status, KBGDI-T, KBGDI-C, category sub-indices, and KBGDI_CGDI_topics_proxy.

KBGDI_CGDI_topics_proxy is a PROXY. It is the share of 35 KBGDI items in the CGDI topic areas that score 1: board, risk, audit, remuneration, stakeholder engagement, and related party/conflicts. It is NOT the thesis CGDI. Unclear items count as 0 in every index, and items_unclear shows how many there are.

Status values: scored, partial, blank_no_report, blank_2026_interim_only, not_yet_scored.

## Progress
- Zenith: done. FY2014-FY2025 scored (FY2025 carried over from the pilot). FY2013 marked partial. FY2009-2012 and FY2026 left blank.
- GTCO: done. FY2009-FY2025 scored (FY2025 carried over from the pilot). FY2026 left blank (interim only). No GTCO year is partial or missing.
  - Documents: 2025 pilot AR; 2021-2024 integrated reports; 2011-2020 annual reports / FS packs that include corporate governance; 2009-2010 FS packs with corporate governance (the only full-year documents available).
- Access: done. FY2009-FY2025 scored (FY2025 carried over from the pilot). FY2026 left blank (interim only). No Access year is partial or missing.
  - Documents: 2025 pilot AR; 2022-2024 Access Holdings annual reports (listed HoldCo from 2022); 2016-2021 Access Bank annual reports; 2014-2015 financial statements packs that include the corporate governance report; 2010-2013 annual reports; 2009 consolidated financial statements with a corporate governance report on pp3-8 (the only full-year document available).
- UBA: done. FY2009-FY2025 scored (FY2025 carried over from the pilot). FY2026 left blank (interim only). No UBA year is partial or missing.
  - Documents: 2025 pilot AR (uba_fy25_ar); 2020-2024 full annual reports (uba_2020_c1, uba_2021_c1, uba_2022_c0, uba_2023_c1, uba_2024_c0); 2016-2018 annual reports (uba_2016_c1, uba_2017_c0, uba_2018_c1); 2009-2015 annual reports (uba_2009_c0 to uba_2015_c0, English versions, not the French twins).
  - FY2019: only the Consolidated and Separate Financial Statements pack (uba_2019_c0, 151 pp) is available. It has the directors' report, corporate governance report, audit committee report and auditor's report, but no director profiles and no sustainability report. Items that live only in those missing sections (BSI-03, ESG-01, ESG-02, RSK-06, ETH-01) are scored 0 because they are not in the document, not because UBA did not disclose them. FY2019 is therefore understated against FY2018 and FY2020.
  - FY2009 covers the 9 months to 31 Dec 2009 after the year-end change (comparatives are to 30 Sep 2008).
- First: in progress. FY2025 to FY2017 scored (nine years) (FY2025 carried over from the pilot, with BSI-04 corrected to 1 and page references corrected for BSI-03, BSI-05, BCM-01, BCM-03). Still to score, newest back: FY2016-FY2013 (FY2014-FY2016 partial; FY2009-FY2012 blank). Document types differ by year: FY2025, FY2024, FY2022, FY2021, FY2019, FY2018, FY2017 are financial-statement packs with the Corporate Governance Report (no sustainability report, so ESG-01/ESG-04/ETH-01/ETH-02/ETH-05/RSK-06 are 0 because the pack does not contain them); FY2023 and FY2020 are full annual reports (two-column layout, text jumbled).
- Next: First (continue), Fidelity, Stanbic, FCMB, Union, Sterling, then the expansion banks.

## GTCO consistency issues (for review)
- ETH-03: FY2009-FY2015 describe a Code of Professional Conduct for employees only, with no statement that a code applies to directors. Marked unclear (counts as 0).
- BSI-09: FY2017 and FY2018 consultant reports comment only on compliance with the appraisal requirement (s.2.8.3), "largely complied" / "except as noted below". Marked unclear. FY2009 consultant says the Board structure conforms with the CBN Code but gives no overall compliance statement. Marked unclear. FY2010, FY2011, FY2014-FY2016 have only "ensures compliance" or a performance rating. Scored 0.
- BSI-03: GTCO often profiles only new or retiring directors. Scored 0 when not every director is profiled (e.g. 2018-2020, 2023-2024, 2009-2015).
- BSI-04: appointment dates are rarely given for every director. Mostly 0 in earlier years.
- RPT-01: FY2021 and FY2023 have only a general AGM mandate for related party transactions, with no approval procedure. Marked unclear. FY2022 scored 1 on an abstention provision ("Voting by Interested Persons").
- BCM-06: HoldCo years (FY2021 onward) have no HoldCo board credit committee, scored 0. Bank years FY2009-FY2020 have a Board Credit Committee, scored 1.
- BCM-04: FY2009-FY2010 have a Board Human Resources and Remuneration Committee with no stated nomination mandate. Scored 0. From FY2011 the committee is "Human Resources and Nominations", scored 1.
- BCM-02/BCM-03: FY2022 has a combined Board Risk Management and Audit Committee. Scored 1 for both.
- ETH-05: FY2024 integrated report has no complaints statistics (pilot scored 0). The FY2024 FS pack gtco_2024_c0 does have them. The pilot document (integrated report) was kept, so 0. Other years include complaints tables.
- REM-02: GTCO's combined "Fees as directors" is not split into NED fees. Scored 0, following the pilot.
- ESG-02: FY2013 says it abides by the NSBP but does not describe how E&S risk is assessed in lending. Scored 0. FY2011-FY2012 describe E&S due diligence on credit requests, scored 1.
- FIN-04: FY2009-FY2011 say sensitivity analysis is used but give no results. Scored 0.
- ETH-04: FY2009 has no securities trading policy. Scored 0.
- Image-only pages (auditor reports, 2012 complaints page) were read by OCR or visually before scoring.


## Consistency issues so far (for review)
- OWN-03: Zenith gives a shareholding analysis by range but never states the free float. Scored 1, following the FY2025 pilot, which scored the same analysis 1.
- RPT-01: for 2016-2023 the directors' report says related party contracts were "conducted at arm's length" but describes no approval procedure. Marked unclear.
- OWN-02: for 2014-2016 the directors' shareholding table is headed "direct interests" and has no indirect column. Marked unclear.
- ESG-01: the 2016 and 2017 "Sustainability Report" notes are short and point to a separate report on the website. Marked unclear.
- ESG-02: for 2023 the only mention is E&S impact assessments on the supply chain and investments. Marked unclear.
- RSK-05: for 2020 the only figure is a "Fraud and forgery write-off" amount in operating expenses. Scored 1. The 2021-2023 reports have no fraud figures (0).
- ETH-04: Zenith states that a securities trading policy exists but not that it was complied with. Scored 1, as in the pilot (weak).
- ETH-03: in 2014-2017 there is no "Codes of Conduct" section. Scored 1 on the committee duty to monitor the code of ethics for directors and staff.
- BCM-02/BCM-03: in 2014-2015 one combined "Board risk and audit committee" covers both. Scored 1 for both.


## Access consistency issues (for review)
- BSI-09: FY2018, FY2019 and FY2024 consultant says the Board "has largely complied" or comments on specific items only. Marked unclear. FY2010 consultant comments only on board composition complying with the CBN Code. Marked unclear. FY2009 has only a governance rating agency A* award and a general compliance statement. Scored 0.
- ETH-03: FY2009 Code of Conduct is described for staff only. Marked unclear, following GTCO FY2009-FY2015.
- REM-02: combined "Fees as directors" scored 0 (FY2010, FY2011, FY2014-FY2016, FY2018, FY2019, FY2009). Separate "Non-executive Directors Fees" scored 1 (FY2012, FY2013, FY2017) and separate NED fees from FY2020 onward scored 1.
- BSI-04: scored 0 where any director in the report (including directors who retired or resigned during the year) has no appointment date or years of service (FY2016, FY2017 and earlier).
- ESG-02: a signing or commitment (Equator Principles FY2009, general human-rights due diligence FY2016) without a description of how E&S risk is assessed in lending is 0.
- ESG-04: a "carbon trading" business opportunity mention (FY2013) is not climate-related governance, risks or metrics. Scored 0.
- RSK-05: scored 1 only where the number or amount of frauds is given.
- FIN-05: 0 for IAS 39 and Nigerian GAAP years (FY2016 and earlier).
- AUD-01: FY2009 financial statements show only "Professional fees" with no audit fee. Scored 0.
- FY2009 is a financial statements pack with no directors' report, so OWN-01, OWN-02, OWN-03, ESG-05 are 0.

## UBA consistency issues so far (for review)
- RSK-05: FY2021 and FY2022 reports have no fraud and forgeries report or fraud count (0). FY2023-FY2024 have a fraud and forgeries table (1), as in the FY2025 pilot.
- RPT-01: only FY2023 (NGX related party general mandate in the proxy form notes) and FY2025 (pilot) score 1. FY2021, FY2022 and FY2024 have no mandate or approval procedure found (0).
- ETH-03: FY2023-FY2024 scored 1 because the board directors are listed as attending the Code of Professional Conduct and Ethics attestation (weak, same as the FY2025 pilot). FY2022 has only a training topic "Ethics & Code of Conduct" (0). FY2021 mentions the Code of Professional Conduct and Ethics only in a staff grievance context (unclear).
- ETH-01: the whistleblowing platform is listed as a customer feedback channel (FY2022-FY2025). Scored 1, same as the pilot (weak).
- ESG-02: from FY2022 the sustainability report describes an Environmental and Social Risk Management team (scored 1, as in the pilot); FY2021 describes a review of the E&S risk management policy (1).
- BSI-04: only appointment dates of directors who joined or left in the year are given (0 every year).
- AUD-02: FY2021-FY2023 score 1 on the board approving the group audit plan (weak); FY2024 on the external assessment of internal audit by Deloitte. The FY2025 pilot scored 0 on the same kind of passing reference, so AUD-02 is not consistent between years and should be reviewed.
- AUD-01: UBA reports "Auditors' remuneration" as an expense line, not an audit fee statement. Scored 1 with the auditor named in the governance section.
- ESG-04: FY2021 scored 1 on the net zero strategy statement (narrative). FY2022 onward have climate narrative or metrics.
- UBA FY2020: RSK-03 = 0 (no management certification found, only the directors' responsibility statement). RSK-06 and ESG-04 unclear (COVID business continuity plan invoked but no BCM framework; CO2 initiatives narrative only). AUD-02 = 0 (no function description), which conflicts with the weaker FY2021-FY2023 scores of 1 and needs review.

## Change log: UBA AUD-02 re-scored under one rule (15 Dec 2026)
Rule: AUD-02 = 1 when the report gives a substantive description of the internal audit function (reporting line, mandate, or board / audit committee approval of the internal audit plan). A passing mention scores 0. If the text is ambiguous it is marked unclear (counts as 0).
- FY2025 (pilot carry-over): re-reviewed, kept at 0 (only passing references on pp62, 113, 117).
- FY2024: 1 (external assessment of internal audit by Deloitte; Chief Internal Auditor reports to BRMC and BAGNRC). FY2023: 1 (Board-approved Group Risk Based Internal Audit Plan).
- FY2022 and FY2021: changed from 1 to unclear. The Board approved a "Group Audit Plan and Budget" but the text does not say it is the internal audit plan.
- FY2020: kept at 0 (training topic and a named Chief Internal Auditor only).

## UBA consistency issues, FY2009-FY2019 (for review)
- FY2019 is a financial statements pack (see Progress); items from sections not in the pack are 0 by absence. BCM-04 FY2019 is unclear: a Board Governance Committee exists but no nomination remit is described.
- BSI-04: FY2009-FY2018 profiles give the year of appointment to the current board role for every director (year only, executive directors show their appointment as Executive Director). Scored 1. FY2019-FY2025 have no such profile data in the document (FY2019) or only for directors who joined or left (FY2020 onward), scored 0. This is a break in the series, so BSI-04 trends should be read with care.
- BSI-02: FY2013-FY2019 give the number of independent NEDs but never name them. Scored 0 (the item needs names).
- BSI-09: FY2009 unclear (evaluator's negative assurance only, no board statement). FY2010-FY2018 score 1 on the board's "in all material respects complied" statement and/or the consultant's report.
- BSI-07: scored 1 only for FY2009 (one orientation session for new directors). FY2010-FY2019 give no director induction or training disclosure (0).
- BCM-05: FY2011-FY2018 score 1 where the Nominations and Governance Committee mandate includes executive director remuneration. FY2010 and FY2015 list the committee with members only (0). FY2019 has no mandate (0).
- OWN-01: FY2011-FY2013 give only the 10% and above holders (unclear). FY2010 gives neither (0). FY2014-FY2015 say no holder above 5% or name holders (1).
- REM-01 and REM-04: no remuneration package table before FY2014 (REM-01 0 for FY2009-FY2013).
- AUD-02: FY2009 scored 1 (borderline) because the Director, Group Audit and Control reports to the Board Risk Management Committee on internal control exceptions; FY2010-FY2019 are passing mentions of the Chief Inspector / Chief Audit Executive / Chief Internal Auditor attending the audit committee (0).
- ESG-02: FY2013-FY2015, FY2017 and FY2018 describe E&S risk assessment in lending (1). FY2016 only commits to NSBP/IFC (0). FY2012 lists an Environmental Risk Management Policy (unclear). Earlier years 0. FY2019 0 by absence.
- ETH-01: FY2009 describes protection for staff reporting breaches under the fraud and whistle blowing policy (1). FY2011-FY2012, FY2016-FY2017 only name the policy or list a whistleblowing channel (unclear). FY2013-FY2015 and FY2018-FY2019 nothing found (0).
- RSK-06: FY2012 and FY2018 describe a business continuity programme (1). FY2009 and FY2013-FY2017 only a contingency liquidity plan (0). FY2011 passing statement that the BCP proved effective (unclear).
- RPT-01: FY2016 says related party contracts were at arm's length (CAMA s.277) but no approval procedure (unclear). Other years 0.
- FIN-05: 0 for FY2009-FY2017 (Nigerian GAAP or IAS 39). IFRS 9 from FY2018.
- FIN-04: FY2009-FY2011 have no sensitivity analysis (0).
- AUD-04: 0 up to FY2015 (no KAM section); 1 from FY2016.
- OCR: auditor's reports and board evaluation reports are image pages in FY2013-FY2019; they were OCR'd (pages recorded). OCR pages are marked [OCR] in the quote column where the anchor was found in OCR text.

## First consistency issues so far (for review)
- Document type changes the score: FY2023 (full AR) scores 1 on ESG-01, ESG-02, ETH-01 where the FS-pack years (FY2022, FY2024, FY2025) score 0. FY2024/FY2025 First HoldCo FS packs therefore understate First against FY2023.
- BSI-09: external evaluator wording differs by year: FY2025 "complied" (1); FY2024 "largely complied" (unclear); FY2023 "largely complied" (unclear); FY2022 "largely in compliance" (unclear).
- BSI-04: FY2025 and FY2024 give an appointment date for every director (1). FY2023 and FY2022 give dates for most directors but the GMD (Okonkwo) and some others were not located (unclear).
- BCM-03: FY2022 and FY2023 have a combined Board Audit and Risk Assessment Committee, scored 1 on BCM-02 and BCM-03; FY2024 onward has separate BAC and BRMC. BCM-06 (credit committee) is 0 in every year.
- AUD-03: FY2022 FS pack does not contain the Report of the Audit Committee text (unclear); FY2023 and FY2024 have it as a signed report (one page was an image read by OCR).
- ETH-03: FY2023 staff code of conduct is unclear (staff only); FY2022-FY2025 securities-dealing code only is 0.
- RSK-06: FY2023 has a one-line business continuity mention (unclear).
- ESG-04: FY2023 climate mentions only (unclear); voluntary item.
- FY2020 (full AR) scores 1 on ETH-05 (complaints table with numbers and amounts, p31), ESG-01, ESG-02 and ETH-01, which FS-pack years cannot show. FY2021 FS pack has a whistleblowing section (ETH-01 = 1) but no ETH-05.
- AUD-02 (First): scored 1 in FY2020-FY2025 mainly on the Group Executive Committee description naming the Head of Internal Audit and the audit committee's authority over the internal audit function. Under the uniform rule used for UBA (substantive description of reporting line / mandate / plan approval) this is borderline and should be reviewed for the whole First series.
- BSI-04 FY2020: board lists differ (Otudeko, Eke, Ayida, Osibogun, Bokkos); not all profiles give appointment dates in the jumbled text (unclear).
- RSK-03: FY2021 and FY2020 CEO/CFO certification not located (0); present in FY2022-FY2025 and FY2023 (companion pack).
- FY2019 pack has no director profile section, so BSI-03 and BSI-04 are 0 (not found) there, unlike FY2020-FY2025 (BSI-03 = 1). KPMG evaluator "largely in compliance" in FY2019 (BSI-09 unclear). Auditor and audit committee reports in the FY2019 pack are image pages read by OCR.
- FY2018 pack: no director profiles (BSI-03, BSI-04 = 0), no director training or donation disclosure found (BSI-07, ESG-05 = 0), directors report, audit committee report, auditor report and securities-trading statement are image pages read by OCR; KPMG evaluator "largely in compliance" (BSI-09 unclear). ESG-03 scored 1 on the disability employment policy only.
- FY2017 pack: IAS 39 year, so FIN-05 = 0 (convention). No director profiles (BSI-03, BSI-04 = 0) and no board gender statement found (BSI-06 = 0). BSI-07 = 1 (Board Training section, p12) whereas FY2018/FY2019 packs have no such section found. OWN-04 unclear (only a role statement on managing shareholder and investor relations). Directors report pp18 and auditor reports pp21-27 are image pages read by OCR.

## Update 16 Dec 2026 (about 01:15 London): consistency review, doc_type, full-report upgrades, First FY2012-FY2016

### doc_type column
Added `doc_type` to `kbgdi_bank_year_summary.csv` (after `status`). Values: `full annual report`, `financial-statements pack`, `partial`, `interim` (FY2026). Blank where no report.
Still scored from financial-statements packs (no full annual report found on the box or on the bank IR site):
- Zenith FY2014, FY2015, FY2016, FY2017, FY2024
- GTCO FY2010, FY2011, FY2015, FY2016 (FY2015/FY2016 are titled "Group Financial Statements Together with Directors' and Auditor's Reports" but contain governance, sustainability and complaints sections)
- Access FY2009 (IR link 404), FY2014 (not on the IR annual-report list)
- UBA FY2019 (the IR file is the same pack)

### Upgraded to full annual reports and re-scored (items scored 1 / unclear)
| Bank-year | Was | Now | Source |
|---|---|---|---|
| First FY2025 | pack 41/0 | full 47/0 | first-holdco.com IR annual reports |
| First FY2024 | pack 40/1 | full 46/1 | same |
| First FY2022 | pack 37/3 | full 44/1 | same |
| First FY2021 | pack 39/1 | full 44/2 | same |
| First FY2019 | pack 37/1 | full 45/1 | same |
| First FY2018 | pack 35/1 | full 44/1 | same |
| First FY2017 | pack 32/2 | full 40/0 | same |
| First FY2016 | partial | full 41/0 | same (was partial) |
| First FY2015 | partial | full 43/1 | same (was partial) |
| First FY2014 | partial | full 42/4 | same (was partial) |
| First FY2013 | to be scored from First Bank of Nigeria Ltd AR | full FBN Holdings 38/4 | same |
| First FY2012 | blank_no_report | full FBN Holdings 31/5 | same. Coverage change: FY2012 is now scored. |
| Access FY2015 | pack 40/0 | full 44/0 | accessbankplc.com IR (312 pp) |
| Zenith FY2018 | pack 43/.. | full 47/1 | annualreports.com LSE archive (zenithbank.com IR returned 403) |
| Zenith FY2019 | pack 42/.. | full 47/1 | same archive |
| Zenith FY2020 | pack 43/.. | full 48/1 | same archive |
| Zenith FY2021 | pack 42/.. | full 47/1 | same archive |
Page references for these years are physical PDF pages of the full report. The full-report PDFs are kept on the box in `/workspace/kurohana-data/gov_p2/ir_full/` (not committed, about 220 MB). doc_flag in the summary names the document and the pack it replaced.
Zenith archive files are scans for some sections; auditor and audit committee pages were OCR'd at 100 dpi.

### AUD-02 uniform rule applied to Zenith, GTCO, Access, First
Rule: 1 = substantive description of the internal audit function (reporting line, mandate, or board/audit committee approval of the audit plan); 0 = passing mention; unclear = ambiguous.
- Zenith FY2014-FY2025: all 1 (internal audit plan agreed with the internal auditor; internal audit reports to the Board Audit Committee). No change.
- GTCO FY2009-FY2025: all 1 (audit committee approves the internal auditors' annual audit plan). No change.
- Access FY2009-FY2025: all 1. FY2020, FY2021, FY2024 have no plan approval; kept 1 on the mandate ("Internal Audit function provides independent assessment", Chief Audit Executive quarterly presentations, board appoints/removes the CAE). Borderline.
- First FY2017-FY2025 (now full reports except FY2020, FY2023): all 1. FY2017-FY2018 have approval of the annual internal audit plan; other years rest on the third-line description of internal audit providing independent assurance. Borderline. First FY2012-FY2016 also 1 on the same basis.
- No AUD-02 score changed.

### BSI-04 every-director rule
Criterion: date of first appointment or cumulative years of service for every director, not only new appointees. 0 where any director (including retired/resigned) has no date.
- Zenith: 0 for FY2014-FY2021, 1 for FY2022-FY2025. Consistent, no change.
- GTCO: 0 for FY2009-FY2022, 1 for FY2023-FY2025. Consistent, no change.
- Access: 1 for FY2018-FY2023, 0 for FY2024-FY2025 (not every director dated). Consistent, no change.
- First changes: FY2020 unclear -> 0; FY2023 unclear -> 0 (dates not located for Okonkwo, Omodayo-Owotuga, Modibbo, Imam and others). First FY2021 and FY2022 re-scored from full reports are 0 (Adeduntan profile has no date). FY2012-FY2019 are 0 (Hassan-Odukale "pioneer Director", no date). FY2024-FY2025 = 1.

### Other judgement calls in the re-scores
- BSI-09: 1 where the board states compliance, even if the external evaluator says "largely complied". First FY2013 evaluator only ("largely in compliance") = unclear; First FY2012 "compliant save for a stated breach" = unclear.
- REM-04: First FY2019, FY2021, FY2022 = 1 where executive remuneration is described as performance-driven with performance bonuses. First FY2012 = unclear (board approves a "performance-based compensation policy", no explanation).
- REM-02: First FY2012 and FY2013 = 0 because fees and sitting allowances are combined in one line.
- REM-01: First FY2016 and FY2017 = 1, but the evidence is weak (BGNC mandate to maintain a remuneration policy; FY2017 quote is from the training section). Flag for review.
- RSK-06: First FY2017-FY2019 = 1 on "robust business continuity plan" statements; FY2021 unclear.
- ETH-03: First FY2015 and FY2016 = 1 on a code of ethics that "all stakeholders" must follow (borderline); FY2012-FY2014 unclear.
- RPT-01: First FY2012-FY2014 = 1 (related-party transaction policy named, or board approves related-party transactions); FY2015 onward 0.
- RPT-03: First FY2016 and FY2017 = 0 although the directors' report says insider credits are in the related party note; the note shows none.
- BCM-06: First FY2012-FY2014 unclear (Board Credit Committee named with roles but no composition, apparently the banking subsidiary's committee).
- AUD-03 First FY2012: unclear; only a "First Bank of Nigeria Audit Committee statement" in the appendix.
- First FY2012 BSI-06 = 1: the board is disclosed as "wholly male".

## Fidelity (16 Dec 2026)
Scored FY2009, FY2011, FY2013-FY2025 from full annual reports. FY2015 upgraded from a partial document to the full 2015 Annual Report from the annualreports.com archive (fidelity-bank-plc_2015; source recorded in doc_flag). FY2012 and FY2010 stay partial: the annualreports.com FY2012 copy is the same directors'-report-and-financial-statements document as the box copy, and FY2010 is a 1-page abridged account.

Judgement calls:
- BSI-09: 1 for FY2009, FY2011, FY2013 (board/bank "continues to comply"), FY2014 and FY2020 ("substantial compliance"); unclear elsewhere (external evaluator "largely" complied).
- RPT-01: unclear for FY2011-FY2025 (arm's-length / disclosed-to-Board statement, no approval procedure); 0 for FY2009.
- REM-02: 0 throughout ("Fees and sitting allowances" combined; FY2009 "As Directors' fees" total for all directors).
- FIN-04 FY2011: unclear (stress tests on rate movements described, no sensitivity results).
- AUD-02: 1 borderline for FY2009/FY2011/FY2025 (Corporate Audit Division assists the Board Audit Committee).
- BSI-04: 0 where retired directors show only retirement dates (FY2020, FY2021) or only new appointees are dated (FY2019 and earlier).
- FY2009: BSI-02 = 0 (consultant: no independent directors appointed), BSI-03 = 0 (names and titles only), OWN-01 = 0 (no substantial-interest statement).

## Stanbic IBTC (16 Dec 2026)
Scored: FY2009 and FY2015-FY2025. Not scored: FY2013 and FY2014 (only 1-page NGX result notices on the box, marked partial). FY2010-FY2012 have no report.
Archive search for FY2013/FY2014: annualreports.com slugs returned 404; DocsLib has a text preview of the "Stanbic IBTC Holdings PLC Annual report 2013" but the download page offers no PDF without sign-up, so FY2013 stays partial.
- FY2015 and FY2016: statutory "Consolidated and Separate Annual Report" (stanbic_2015_c0, stanbic_2016_c0) with directors' report and corporate governance report, no director profiles or AGM notice. Classed as full annual report; flag for review.
- FY2009: full Stanbic IBTC Bank PLC Annual Report 2009 (stanbic_2009_c0).
- FY2009 judgement calls: BSI-03 unclear (board pages give qualifications, appointment year and directorships for most of the 18 directors, but none for Moses Adedoyin, Bhagwan Mahtani or Ratan Mahtani). BSI-08 = 0 (evaluation by "an independent consultant", not named). BSI-09 unclear (only "fully complied ... in relation to independent directors" and a general "complies with all applicable legislation, regulations, standards and codes"). BCM-04 = 0 (no board nomination committee in the framework). BCM-06 = 1 (credit committee composition and responsibilities, including insider related credits). BSI-04 = 1 (appointment year for every director). BSI-06 = 0 (no number of women stated).
- FY2015: 38 ones; BCM-06 unclear; same conventions as FY2016. Diversity image page 24 viewed (board women 4 = 29%).
- FY2025 and FY2023: full Annual Reports (stanbic_2025_c0, stanbic_2023_c1).
- FY2024: only the statutory Consolidated and Separate Financial Statements are on the box (stanbic_2024_c0). It includes the directors' report, corporate governance report, CEO/CFO certifications and audit committee report, but no director profiles, AGM notice or sustainability section. Classed as full annual report; BSI-03, RPT-01, ESG-02, ESG-04 and RSK-05 are 0 partly because those sections are absent. Flag for review if a full FY2024 annual report is found.
- Stanbic judgement calls: BCM-06 unclear where a "board credit committee" is only named (FY2023, FY2024); 0 in FY2025 (only a management Credit Committee). REM-02 = 1 where fee and sitting-allowance rates are shown separately (FY2023, FY2024); 0 where combined (FY2025). RPT-01 = 1 on the AGM general mandate for recurrent related party transactions (FY2023, FY2025). ETH-05 = 0: complaints management policy only, no numbers. RPT-03 FY2023 unclear (narrative on director-affiliated loans, no amount; image page read by OCR).

## FCMB (16 Dec 2026)
Scored so far: FY2023, FY2024, FY2025, all on the full glossy Annual Report & Accounts (fcmb_2023_c0, fcmb_2024_c1, fcmb_2025_c1).
- FY2024: director profiles are not printed (p33 refers them to the FCMB Group website), so BSI-03 and BSI-04 = 0.
- FY2023: combined Board Risk, Audit and Finance Committee; its attendance table (p41) used for BCM-01, BCM-03 and RSK-02.
- FCMB judgement calls: BCM-06 unclear (Board Credit Committee named in the risk framework with responsibilities, no composition, and not among the HoldCo board committees). RPT-01 = 0 (no approval policy or AGM related party mandate). RSK-05 = 1 on the income-statement line "Fraud and forgery expense" (amount only; borderline, for review). BSI-09 = 1 on the board's own compliance statement although KPMG says "largely in compliance" (as First FY2024/FY2025).
- Archive copies found for later years: FCMB FY2013 full Annual Report and Accounts (156 pp) and FY2018 full Annual Report and Accounts (282 pp) from CardinalStone Registrars (cardinalstoneregistrars.com), saved as fcmb_2013_arc and fcmb_2018_arc. FY2013 will replace the partial document. The FCMB IR site (fcmbgroup.gcs-web.com) returned 403; the Wayback copy of the FY2016 glossy report is truncated at 1 MB.

FCMB finished (16 Dec 2026, about 01:45 London). Scored FY2013-FY2025.
- Ones by year: FY2013 32; FY2014 37; FY2015 38; FY2016 40; FY2017 43; FY2018 47; FY2019 49; FY2020 49; FY2021 48; FY2022 49; FY2023 49; FY2024 47; FY2025 49. BCM-06 is unclear in every year.
- Sources per bank-year: FY2025-FY2019 glossy full Annual Report & Accounts on the box; FY2018 full report (282 pp) from the CardinalStone Registrars archive (fcmb_2018_arc), preferred over the 148 pp statutory copy; FY2017 glossy (same as CardinalStone copy); FY2016 statutory Annual Report (124 pp) only, image pages 3-10 and 22-29 OCR-read (document id fcmb_2016_c0_ocr = fcmb_2016_c0 with OCR text merged); FY2015 and FY2014 glossy copies on the box (fcmb_2015_c1, fcmb_2014_c1; same as CardinalStone copies); FY2013 full report (156 pp) from CardinalStone Registrars (fcmb_2013_arc), which replaces the 3-page partial document, so FCMB FY2013 is no longer partial.
- FY2016: no director profiles or appointment dates, no sustainability section (ESG-01, ESG-02 = 0); BSI-09 = 1 on the board statement of compliance (OCR p9).
- FY2018: BSI-03 = 0 because profiles are given only for the three directors retiring by rotation (pp43-44); REM-04 = 0 (only a hypothetical share-option statement, p46); RSK-06 = 1 on the ISO 22301 business continuity certification in the awards list (p19), borderline.
- FY2017: BSI-03 = 0 (profiles only for newly appointed and retiring directors); REM-01 = 0; RSK-06 = 0; FIN-05 = 0 (IAS 39).
- FY2015 and FY2014: BSI-04 = 0 (appointment dates not given for every director), BSI-07 = 0, RSK-03 = 0 (no management certification), AUD-04 = 0 (pre-KAM); BSI-09 unclear (only the consultant says the Board "substantially complied"); ETH-01 = 0 in FY2015, 1 in FY2014 (whistle blowing policy mentioned, p29). FY2014 REM-02 = 0 (combined "Fees and sitting allowances"); same for FY2013. FY2014 ETH-03 = 0.
- FY2013: BSI-02 = 0 (no independent director named), BSI-03 = 0 (no profiles), RSK-05 = 0, ETH-04 = 0.
- FY2012 stays partial (6-page document). FY2009-FY2011 have no report.

## Union Bank (16 Dec 2026; scored to FY2022 only)

- FY2022-FY2009 scored (all full annual reports on the box, AfricanFinancials / NGX copies). Union is complete to FY2022; FY2023-FY2025 are blank (no report).
- FY2018: glossy 2018 Annual Report with board profiles (af_ng-ubn-2018-ar-00), preferred over the 171 pp NGX statutory copy; 41 ones.
- FY2017: statutory-style Annual Report (150 pp, af_ng-ubn-2017-ar-00; image pages 1, 35-44, 147 OCR-read); 38 ones. BSI-03/BSI-04 = 0 (no director profiles). BCM-04 = 0 (no nomination committee; Board Establishment and Services Committee covers staff appointments and succession only), judgement call.
- BSI-09: FY2022 unclear (consultant only, qualified wording); FY2021, FY2018, FY2017 = 0 (no board statement), borderline 0 vs unclear, for review.
- OWN-04 = 1 on the Complaints Management Policy for shareholders (weak, for review); RSK-05 FY2022 = 1 on "Provision for fraud and forgeries" (amount only), borderline.
- FY2016-FY2012: statutory-style full reports (AfricanFinancials copies), image pages OCR-read. Ones: FY2016 37, FY2015 32, FY2014 29, FY2013 29, FY2012 28.
- FY2011 (152 pp), FY2010 (144 pp) and FY2009 (120 pp, nine months to 31 Dec 2009) are image-only PDFs, OCR-read at 80 dpi with rotated pages re-read at 150 dpi; quotes contain OCR errors. Ones: FY2011 27, FY2010 26, FY2009 25.
- FY2011-FY2009: board pages give names/photos only, so BSI-03 and BSI-04 = 0. BCM-01 = 0 (only the statutory audit committee), BCM-04 = 0, BCM-05 = 0 (standing committees: Credit, Finance & General Purpose, Establishment & Services, Risk Management). BSI-02 = 0 (no independent director named). ETH-01 and ETH-04 = 0.
- AUD-02: FY2010 and FY2009 = 1 because the risk section describes the role/mandate of internal audit (provide an independent assessment and evaluation of the operational risk framework); borderline. FY2011 = 0 (only committee oversight of internal audit). FY2010 was changed from 0 to 1 for consistency with FY2009.
- FY2010: BSI-06 = 0 (no number of women on the board); ETH-05 = 0 (no complaint numbers).
- FY2009: REM-02 = 0 (combined Fees and sitting allowances); FIN-01 = 1 on the NPL amount in the GMD review (p10); RPT-03 = 1 on the aggregated insider credits in note 36 (p84); OWN-04 = 0, borderline (shareholders' fora mentioned, p31).

## Sterling (16 Dec 2026)

- FY2025 scored on the Sterling Bank Limited Annual Report & Financial Statements 2025 (266 pp, sterling_2025_c1), the bank-level full report, preferred over the holdings company reports. 46 ones, 1 unclear (BSI-09: "ensures compliance" wording, no clear board statement of level of compliance).
- BSI-04 = 0: profiles give joining dates for 9 of 11 directors; the profiles of Tunde Adeola and Raheem Owodeyi give none. OWN-02 = 0 and ETH-04 = 0: the Bank is wholly owned by Sterling Financial Holdings and neither is disclosed. RPT-01 = 0, ETH-02 = 0.
- FY2024 scored on the Sterling Bank Ltd Annual Report & Financial Statements 2024 (265 pp, sterling_2024_c1): 46 ones, 1 unclear (BSI-09). Same pattern of zeros as FY2025 (BSI-04, OWN-02, ETH-04, RPT-01, ETH-02).
- FY2023 scored on the Sterling Financial Holdings Company Plc Annual Report, Consolidated and Separate Financial Statements (189 pp, sterling_2023_c0), a statutory-style report and the only FY2023 Sterling report on the box. 41 ones, 2 unclear (BSI-06 group-wide gender table; BSI-09 compliance statement). Zeros: BSI-03 (no profiles), BSI-07 (borderline), BSI-08 (no external evaluation disclosed), BCM-06 (no board credit committee), ESG-01, ESG-02, ESG-04, REM-04, ETH-02. RPT-01 = 1 on the statutory audit committee considering related party transactions (weak).
- FY2022 scored on the Sterling Bank Plc 2022 Annual Report & Financial Statements (305 pp, sterling_2022_c0): 46 ones, 1 unclear (BSI-09). Zeros: BSI-04, BSI-07 (borderline), REM-04, RPT-01, ETH-02.
- FY2021 scored on the Sterling Bank Plc Annual Report, Consolidated and Separate Financial Statements (196 pp, sterling_2021_c0), statutory-style: 42 ones, 1 unclear (BSI-09). Zeros: BSI-03, BSI-04, BSI-07, BSI-08, ESG-01, ESG-02, ESG-04, REM-04, ETH-02. RPT-01 = 1 (weak, statutory audit committee considers related party transactions).
- FY2020 scored on the Sterling Bank Plc Annual Report, Consolidated and Separate Financial Statements (200 pp, sterling_2020_c0), statutory-style: 42 ones, 1 unclear (BSI-09). Same pattern as FY2021.
- FY2019 scored on the full statutory report (203 pp, sterling_2019_c0); the abridged c1 copy was not used. 40 ones, 1 unclear (BSI-09). RSK-03 = 0 (no s.405 certification) and RSK-05 = 0 (no fraud and forgeries report).
- FY2018 scored on the Sterling Bank Plc 2018 Annual Report and Financial Statements (317 pp, sterling_2018_c1), the full integrated report, preferred over the 203 pp statutory copies. 45 ones, 1 unclear (BSI-09). Zeros: RSK-03, RSK-05, BSI-04, BSI-07, REM-04, ETH-02. BSI-03 = 1: profiles (pp105-110) cover the 12 directors in office at year end, but not the five who left during 2018 (borderline, for review). ESG-04 = 1 on the discussion of the Paris Agreement, the low-carbon transition and climate-resilient project financing (borderline, no emissions data). REM-04 kept 0 for consistency with FY2019-FY2021, although the remuneration package table (p115) says the Productivity Bonus for Executive Directors is "tied to performance" (for review; the same wording is in FY2019-FY2021). FIN-01 = 1: directors' report NPL ratio 8.69%, but the performance review (p62) shows 3.1% for 2018.
- FY2017 scored on the Sterling Bank Plc 2017 Annual Report & Financial Statements (241 pp, sterling_2017_c0), the full integrated report, preferred over the 165 pp statutory copy. 43 ones, 1 unclear (BSI-09). Zeros: RSK-03, RSK-05, RSK-06 (only a liquidity contingency plan), FIN-05 (IAS 39 year), BSI-04, BSI-07, REM-04, ETH-02. BSI-03 = 1 as in FY2018: profiles cover the 14 directors in office at year end, but not Adesanya, who retired on 01/12/17 (borderline, for review).
- FY2016 scored on the Sterling Bank Plc Reports of the Directors and Statutory Audit Committee, Consolidated and Separate Financial Statements (142 pp, sterling_2016_c0), statutory-style and the only full FY2016 copy. 35 ones, 1 unclear (BSI-09). Zeros: BSI-03, BSI-04, BSI-07, BSI-08, OWN-04, RSK-03, RSK-05, RSK-06, AUD-04 (no key audit matters in the FY2016 auditors' report), RPT-01 (the statutory audit committee terms do not mention related party transactions), FIN-05 (IAS 39), ESG-01, ESG-02, ESG-04, REM-04, ETH-02.
- FY2015 scored on the Sterling Bank Plc Annual Report and Financial Statements 2015 (205 pp, sterling_2015_c0), the full integrated report, preferred over the statutory copies. 39 ones, 1 unclear (BCM-05: the only governance/nominations committee is the "Board Governance and Nominations Committee", with no remuneration mention and no committee terms). Zeros: BSI-04, BSI-07, BSI-09 (no compliance statement; the governance report only says the Board constituted committees in line with the revised CBN guidelines), REM-01 (no remuneration policy described), RSK-03, RSK-05, RSK-06, AUD-04, RPT-01, FIN-05, ETH-02. BSI-03 = 1 as in FY2017/FY2018 (profiles cover directors in office at year end, not two who left).
- FY2014 scored on the Sterling Bank Plc Annual Report and Financial Statements 2014 (165 pp, sterling_2014_c0), the full annual report, preferred over the statutory copies. 37 ones, 1 unclear (BCM-05, as FY2015). Zeros: BSI-04, BSI-07, BSI-09, REM-01, RSK-03, RSK-05, RSK-06, AUD-04, RPT-01, FIN-05, ESG-01 (the MD's statement says a sustainability report "has been provided", but none is in the annual report), ESG-04, ETH-02. OWN-04 = 1 on "communicate with our investors regularly via various channels" (p13); borderline, for review, since the Complaint Management Policy used for later years is absent.
- FY2013 scored on the Sterling Bank Plc Annual Report and Financial Statements 2013 (133 pp, sterling_2013_c0), the full annual report. 32 ones, 1 unclear (BCM-04: "Board Establishment Committee" with no nomination mention or terms; Union precedent scored its establishment committee 0). Zeros: BCM-01 (the only audit committee is the statutory one, as Union FY2009-FY2014), BCM-05, BSI-04, BSI-07, BSI-09, REM-01, RSK-03, RSK-05, RSK-06, AUD-04, RPT-01, FIN-05, ESG-01, ESG-02, ESG-04, ETH-04 (no securities trading policy), OWN-04, REM-04, ETH-02. FIN-03 = 1 on the liquidity gap table by maturity (pp97-98).
- FY2012 scored on the Sterling Bank Plc Annual Report & Financial Statements 2012 (153 pp, sterling_2012_c0), the full annual report. 32 ones, 1 unclear (BCM-04, Board Establishment Committee, as FY2013). Zeros as FY2013, plus BSI-03 (board pages show photos with names and titles only). ESG-01 = 1 on the Corporate Social Responsibility section (pp137-142).
- FY2011 scored on the Sterling Bank Plc Annual Report & Financial Statements 2011 (149 pp, sterling_2011_c0), the full annual report. 31 ones, 1 unclear (BCM-04, as FY2012/FY2013). Zeros as FY2012, plus AUD-02 (only passing mentions of internal audit) and ESG-01 (no CSR section). RSK-06 = 1 on "Business Continuity Management plans and procedures" listed among information security policies (p41); borderline, a list entry only, for review.
- FY2010 scored on the Sterling Bank Plc Annual Report & Financial Statements 2010 (125 pp, sterling_2010_c0), the full annual report. 28 ones, 1 unclear (BCM-04, as FY2011-FY2013). Zeros as FY2011, plus BSI-06 (no board gender analysis), RSK-06 (no business continuity mention) and ETH-05 (no customer complaints disclosure). ESG-03 = 1 on the disability employment policy (p23), as for other banks' earlier years.
- FY2009 scored on Sterling Bank Plc Group Financial Statements for the 15 months ended 31 December 2009 (105 pp, sterling_2009_c0). This is a statements pack (governance report, directors' report, financial statements) with no chairman/MD statements, board pages or external consultant appraisal, so doc_type is "financial-statements pack". 26 ones, 1 unclear (BCM-04, as FY2010-FY2013). Zeros as FY2010, plus BSI-02 (no independent directors named) and BSI-08 (no board appraisal). It is the only Sterling copy held for FY2009; a fuller annual report was not searched for.
- Sterling FY2009-FY2025 complete.

## Diamond Bank (expansion; 16 Dec 2026)

- FY2018 scored on Diamond Bank Plc and Subsidiary Companies Annual Report 31 December 2018 (169 pp, access_diamond_fy2018, the copy filed by Access Bank as successor): directors' report, corporate governance report and financial statements, with no chairman/MD statements or sustainability report. 45 ones, 0 unclear. Zeros: BSI-04 (appointment dates for some directors only), BSI-08 (evaluation of NEDs by "an independent external consultant", not named, no report), RSK-03, RSK-06 (liquidity contingency plans only), ESG-01 (the auditors' other-information paragraph mentions a CSR report, none is in the document), ESG-02, ESG-04.
  - BSI-09 = 1 on "Diamond Bank is managed in compliance with relevant Laws, Regulations, Codes of Corporate Governance and International Best Practices" (p11); borderline, for review.
  - AUD-02 = 1 borderline: Corporate Audit Group "performs an independent assessment" of the operational risk framework (p112), internal auditors listed as providing independent assurance (p59), and the Board Audit Committee reviews the scope of the internal audit function (p14).
  - RPT-01 = 1 weak: Governance and Personnel Committee "Monitor the procedures established for compliance with regulatory requirements for related party transactions" (p14).
- FY2017 scored on Diamond Bank Plc and Subsidiary Companies Annual Report 31 December 2017 (160 pp, af_ng-diamon-2017-ar-00), same format as FY2018. 43 ones, 0 unclear. Zeros as FY2018, plus RSK-05 (no fraud and forgeries analysis) and ETH-04 (no insider trading policy). AUD-02 = 1 on "Corporate Audit provides independent and objective assurance" (p20).
- FY2016 scored on the Diamond Bank Plc Annual Report 2016 (244 pp, wb_diamond_annual_report_2016), the full annual report with a sustainability report and the external consultant's board assessment. 45 ones, 0 unclear. Zeros: BSI-04, RSK-03, RSK-05, RSK-06, FIN-05 (IAS 39 year), ETH-02 (no whistleblowing outcomes), ESG-04 (only operational carbon footprint goals, as Sterling FY2014; borderline).
  - BSI-08 = 1: board assessment by PricewaterhouseCoopers (p76). ESG-01 = 1 and ESG-02 = 1 (sustainability report, E&S risk management, p223). ETH-04 = 1 (insider trading policy, p70).
- FY2015 scored on the Diamond Bank Plc Annual Report 2015 (205 pp, af_ng-diamon-2015-ar-00), the full annual report with a CSR/sustainability section and the PwC board assessment (p69). Many pages are images and were OCR-read at 110 dpi. 44 ones, 0 unclear. Zeros as FY2016, plus AUD-04 (no key audit matters before 2016).
- FY2014 scored on the Diamond Bank Plc Annual Report & Accounts 2014 (289 pp, af_ng-diamon-2014-ar-00), the full annual report with a CSR/sustainability section and the PwC board assessment (p89). All pages are images and were OCR-read at 110 dpi. 44 ones, 0 unclear. Zeros as FY2015: RSK-03, RSK-05, RSK-06, AUD-04, FIN-05, ESG-04, BSI-04, ETH-02. BSI-03 = 1 (profiles cover directors in office at year end; two directors who left during the year are not profiled), borderline.
- FY2013 scored on the Diamond Bank Plc Annual Report & Accounts 2013 (229 pp, af_ng-diamon-2013-ar-00), the full annual report with a sustainability/CSR report and the PwC board assessment (p68). All pages are images and were OCR-read at 110 dpi. 43 ones, 0 unclear. Zeros as FY2014, plus ETH-04 (no insider trading policy section). RPT-03 = 1 on the aggregate secured loans to key management in Note 48 (p211); the audit committee report does not state the aggregate.
- FY2012 scored on the Diamond Bank Plc Annual Report & Accounts 2012 (293 pp, af_ng-diamon-2012-ar-00), the full annual report with a sustainability report and the KPMG Advisory board appraisal (p74). Mostly text layer; image pages OCR-read at 110 dpi. 40 ones, 0 unclear. Zeros as FY2013, plus AUD-01 (auditors' remuneration not shown separately), AUD-02 (only passing mentions of Corporate Audit; borderline) and ESG-02 (NSBP commitment signed, ESRM only planned).
- FY2011 scored on the Diamond Bank Plc Annual Report and Accounts 2011 (156 pp, af_ng-diamon-2011-ar-00), the full annual report with governance report and KPMG Advisory board appraisal (p63), but no CSR/sustainability section. All pages are images and were OCR-read at 110 dpi. 37 ones, 0 unclear. Zeros as FY2012, plus REM-01 and REM-04 (no remuneration policy section), FIN-04 (no sensitivity analysis) and ESG-01 (no CSR section). AUD-02 = 1 (Corporate Audit responsibilities described, p61). BSI-02 = 1 borderline: the only independent-director label is for Mrs Omobola Johnson, who resigned in July 2011.
- FY2010 scored on the Diamond Bank Plc Annual Report and Accounts 2010 (129 pp, af_ng-diamon-2010-ar-00), the full annual report with governance report and KPMG board appraisal (p25), but no CSR/sustainability section. Mostly text layer. 36 ones, 0 unclear. Zeros as FY2011, except AUD-01 = 1 (auditors' remuneration shown, p76), plus BSI-06 (no board gender analysis) and ETH-05 (no customer complaints disclosure).
- Diamond FY2009 not yet scored.



## KBGDI v2 migration, Stage 2 (21 Dec 2026): all 161 `unclear` cells resolved
Decisions locked by Isaiah on 21 Dec 2026 (Thesis Corrections handoff): binary 0/1 scoring; bright-line rules in `disclosure-index/v2/bright-line-rubric.md`; `unclear` retired in favour of 0/1 plus a separate `ambiguity_flag`.

### What changed in the files
- `kbgdi_items_long.csv` has new columns: `pillar`, `in_core41`, `in_broader55`, `ambiguity_flag` (0 = clear call, 1 = borderline call under the rubric; blank on blank/partial rows), `orig_score_v1` (the v1 score, incl. `unclear`), `v2_change` (e.g. `unclear->1`, `recode:1->0`) and the placeholders `penalty_count`/`penalty_amount_ngn` (filled in Stage 3 for FIN-06). The v1 note is kept at the end of every changed cell's note, after the v2 reasoning ("v2: ... [v1 note: ...]"). Changed cells carry coder `Hoppi (v2 recode 2026-12-21)`.
- `kbgdi_bank_year_summary.csv`: `items_unclear`, `unclear_items` and `proxy_items_unclear` are now 0/blank; KBGDI_T, KBGDI_C, the proxy and category indices were recomputed (same formulas as v1; check: the v1 formulas reproduce the v1 summary exactly). Stage 3 adds the v2 index columns.
- The v1 files are kept unchanged in `archive_v1/`. Scripts: `disclosure-index/v2/scripts/`.

### How the 161 unclear cells resolved
| Item | unclear cells | -> 1 | -> 0 | ambiguity_flag = 1 |
|---|---|---|---|---|
| BSI-09 | 40 | 31 | 9 | 37 |
| BCM-06 | 26 | 0 | 26 | 15 |
| RPT-01 | 25 | 1 | 24 | 16 |
| ESG-04 | 15 | 0 | 15 | 15 |
| ETH-03 | 14 | 0 | 14 | 5 |
| BCM-04 | 6 | 0 | 6 | 6 |
| ESG-01 | 5 | 3 | 2 | 5 |
| RSK-06 | 5 | 0 | 5 | 5 |
| ETH-01 | 5 | 0 | 5 | 3 |
| OWN-02 | 3 | 0 | 3 | 3 |
| OWN-01 | 3 | 0 | 3 | 3 |
| ESG-02 | 2 | 0 | 2 | 2 |
| RSK-05 | 2 | 1 | 1 | 2 |
| AUD-02 | 2 | 0 | 2 | 0 |
| BCM-05 | 2 | 0 | 2 | 2 |
| REM-04 | 1 | 0 | 1 | 1 |
| AUD-03 | 1 | 0 | 1 | 1 |
| FIN-04 | 1 | 0 | 1 | 1 |
| BSI-03 | 1 | 0 | 1 | 1 |
| RPT-03 | 1 | 0 | 1 | 1 |
| BSI-06 | 1 | 1 | 0 | 1 |
| **Total** | **161** | **37** | **124** | **125** |

Cells are checked against the item's binary rule in the register; where the text was not already in the stored evidence, the PDF page text (`gov_p2/pages`) was re-searched. Global rule from the rubric: a 1 needs positive evidence meeting the binary rule; silence or a passing mention is 0. ambiguity_flag = 1 is used where a reasonable coder could go the other way (qualified wording such as "largely/substantially complied", partial evidence, a subsidiary-only table); it is 0 where the rubric itself gives the answer for that pattern (Zenith arm's-length-only = 0, "ensures compliance" is flagged because it was borderline, structure-only evaluator = 0, named-only committee = 0, staff-only code of conduct = 0).

### Rubric applied beyond `unclear`: 7 existing cells recoded (v2_change = recode)
- BSI-04 (rubric: only directors in office at year end need a date; the stricter "including retirees" rule retired): Access FY2017, Fidelity FY2020, Fidelity FY2021, Stanbic FY2024 0 -> 1 (every serving director dated; only directors who left in the year lack a date), flag 1. Access FY2016 stays 0 (a director in office at year end, Nwosu, has no date); First FY2013-FY2021 stay 0 (Hassan-Odukale / Adeduntan in office, no date).
- RPT-01 (rubric: an NGX general mandate counts only with stated conditions): Stanbic FY2019, Stanbic FY2021, UBA FY2025 1 -> 0 (notice gives only the nature of transactions, no abstention paragraph), flag 1. Other mandate-based 1s were checked and keep 1 because the same report carries an abstention paragraph (Zenith FY2025, GTCO FY2022/2024/2025 and the newly resolved FY2023, Access FY2022-2025, UBA FY2023, Stanbic FY2020/2023/2025; Stanbic FY2020 also reproduces the general mandate circular).
- Existing 0/1 cells whose v1 notes say "borderline", "for review", "weak" or "ambiguous" now carry ambiguity_flag = 1; all other existing 0/1 cells carry 0. This is a note-based flag, not a re-read.

### Edge cases to review
- Access FY2024 BSI-09: the visible EY statement covers board-evaluation provisions only (0, flag 1), but the page also carries overlaid FY2018 text "largely complied ... CCG 2014". The rubric expected 1 for this cell; flip it if you read the overlay as part of the report.
- Fidelity RPT-01 (all 14 years 0, flag 1): the Board Credit Committee terms of reference say it recommends "any Director, Shareholder and Insider-Related credits" for full Board approval. Read literally that meets rubric (a) for credits, but only Fidelity's Board Credit Committee terms of reference were read for this point; other banks' credit committee terms were not checked, and RPT-01 was left at 0 in every Fidelity year, so it was not counted. If Isaiah wants it counted, RPT-01 needs a panel-wide re-run.
- BSI-09 for Sterling FY2016-FY2021 and FY2023 is 1 on "The Bank complies with the relevant provisions of ..." (flag 1); FY2022/FY2024/FY2025 "ensures compliance" is 0 (flag 1).
- UBA FY2009-FY2011 ESG-01 = 1 on a CSR report (same basis as Diamond CSR sections); NSBP did not exist until 2012.
- Existing BSI-09 = 1 cells for Diamond FY2010, FY2017, FY2018 rest on "managed in compliance with ... Codes" / "ensures compliance" wording and were not re-coded; they are flagged 1.
- Existing non-unclear cells for the other three borderline items were not re-read panel-wide (only the cells listed above).


## KBGDI v2 migration, Stage 3 (21 Dec 2026): 7 new items and FIN-06 penalty fields scored on all 157 bank-years

### What changed in the files

- `kbgdi_items_long.csv` now has 59 rows per bank-year: 198 bank-years x 59 = 11,682 rows. 157 x 59 = 9,263 are scored 0/1 with an `ambiguity_flag`. The other 41 bank-years (no report, 2026 interim only, 6 partial packs, Diamond 2009 not yet scored) keep blank placeholders.
- The 7 new rows per bank-year sit after the 52 legacy rows: BSI-10, BSI-11, BSI-12, BSI-13, BCM-07, RSK-07, AUD-05. `orig_score_v1` is blank and `v2_change` = `new_item`; `coder` = "Hoppi (v2 scoring 2026-12-21)". All 7 are Compliance pillar, in Core 41 and Broader 55. Required-from years come from the register (BSI-10, -11, -12, -13 and AUD-05 from FY2014; BCM-07 and RSK-07 from FY2023). They are coded in every year; the compliance-adjusted index counts them only from the required year.
- FIN-06 stays a binary disclosure item. `penalty_count` and `penalty_amount_ngn` are filled on the FIN-06 row of each scored bank-year (full Naira; count = number of penalties or occurrences listed; 0 where the note says none; blank where the note is silent or unreadable).
- `kbgdi_bank_year_summary.csv`: all v1 columns kept (recomputed from the long rows with the v1 formulas; the only change versus Stage 2 is First FY2012, below), `doc_type` preserved, and these columns added: core41_n_scored, core41_score, core41_disclosure28_score, core41_practice6_score, core41_compliance7_score, core41_C_applicable_items, core41_C, broader55_n_scored, broader55_score, full59_n_scored, full59_score, legacy52_score (= KBGDI_T), ambiguity_flag_count, fin06_penalty_count, fin06_penalty_amount_ngn. Scores are ones / scored items in the set x 100; the "_C" column keeps only items whose year_required is numeric and <= FY.
- Scripts: `disclosure-index/v2/scripts/` (stage3.py, fin6_manual.py = the hand-extracted FIN-06 table, new5.py, b10auto.py, b10b11.py, fin6c.py, fcmbpairs.py). Verification: `python3 verify_v2.py` (kept in the work folder /workspace/kbgdi-v2-work and copied to the scripts folder).
- One v1 recode found while extracting FIN-06: First FY2012 FIN-06 was 0 ("not found"), but note 56 "Compliance with regulations" (p289) discloses a N2.1m SEC penalty. Now 1 (v2_change = recode:0->1, flag 1 because it is a company-level note only). First FY2012 KBGDI_T moves 61.54 -> 63.46.

### How the 7 new items were scored

| Item | Method | Notes |
|---|---|---|
| BSI-10 INED minimum | Statement of the INED count where one exists; otherwise a count from the director title sequence and named INEDs, with hand overrides for 34 bank-years where the automatic count fell short. Minimum 2 to FY2019, 3 from FY2020 (and 2 before FY2014, by extending CBN 2006 s.5.3.6). | Machine-assisted. Flag = 0 only when a stated count (or a count with a margin) meets the minimum, and for explicit statements of a shortfall. Count not recoverable = 0, flagged. |
| BSI-11 board size | Stated size or hand count where available; otherwise the automatic directory count. Range 5-20 to FY2022, 7-15 from FY2023. | Flag = 1 when the size is within 2 of a boundary or the count is unreliable. 8 bank-years where the directory count was outside the range but unreliable (UBA 2023, First 2018, Fidelity 2024/2025, Stanbic 2025, FCMB 2025, Union 2014, Sterling 2009) are scored 1 and flagged. |
| BSI-12 chair/CEO separation + family limits | Regex search for both statements; both needed for 1. | Scored 0 in all 157, flag 1: no report contains a statement that the extended-family limits are met or that no director is related. The Chairman/MD separation statement was found in some reports; the note field says whether it was. Treat BSI-12 as a non-discriminating item and consider a sensitivity run without it. |
| BSI-13 fit-and-proper / CBN approval | Regex for fit-and-proper wording or CBN approval of director appointments, with page and quote. | N/A was not applied: it cannot be established that no director joined in a year, so no-statement years are 0 with flag 1. |
| BCM-07 ICT/cyber at board level | Board technology/digital/cyber committee (strong) or a director profile citing ICT/cyber/fintech expertise (weaker, flagged). | Coded in all years; counts toward the compliance-adjusted index from FY2023. |
| RSK-07 compliance function/training | Regex for a Chief Compliance Officer, compliance unit/function or compliance training. | Almost all reports pass. |
| AUD-05 audit committee financial expertise | Financial-literacy statement in the audit committee context (strong) or an accounting qualification in that context (weaker, flagged). | Level-2 conditions not tested (binary only). |

### FIN-06 penalty extraction (hand-read from the notes)

- Source: the "Compliance with banking regulations / Contraventions" note of every scored bank-year (page and wording are in the FIN-06 quote). Amounts are converted to full Naira (N'000 and N million tables are scaled). Group notes (First, Stanbic, FCMB, GTCO HoldCo) include penalties on subsidiaries and non-CBN regulators (SEC, NGX, PenCom, FRC, NAICOM); foreign-subsidiary penalties are in the printed Naira amounts.
- Where a table gives a stated total, the amount is that total (or the sum of the listed rows when the total is missing). Where a list is split across a two-column OCR layout the rows were reassembled by hand; the per-year note records any approximation.
- Blanks: Access FY2009 (no note; FIN-06 = 0); First FY2015 (subsidiary fines reported without amounts); Union FY2011 to FY2014 (contravention lists are unreadable in the OCR); Stanbic FY2017 and FY2019-FY2025 (amount from the stated total, item count not recoverable from the multi-column OCR).

### Edge cases and limits (read before extending the panel)

- BSI-12 is 0 everywhere, which caps the Core 41 compliance sub-score at 6/7 and pulls Core 41 down by up to 2.4 points relative to a 40-item index. Decide on a rule change or a sensitivity run before the expansion banks.
- GTCO: from FY2021 the report is the HoldCo board (6 directors, 2 independent), so BSI-10 = 0 (needs 3) in FY2021-FY2025 and BSI-11 = 0 in FY2023-FY2024 (and FY2025, flagged), because the 7-15 range applies from FY2023.
- Access FY2013 BSI-10 = 0, flagged: the FY2013 contraventions note records a CBN penalty for "not appointing at least two independent directors".
- Zenith, UBA, GTCO and Stanbic group-wide penalties in FIN-06 are not split between bank and non-bank entities.
- The automatic INED and board-size counts are unreliable across layouts (two-column OCR, committee tables). 82 BSI-10 cells and 30 BSI-11 cells are flagged for that reason. A second coder should re-check the flagged cells first.
- Pack-limited items (13 financial-statements packs) stay 0 where the pack has no governance section for the item; no pack omits the corporate governance section altogether, so no item was set to NA.
- The Fidelity RPT-01 sentence in the Stage 2 section is a judgement, not a panel-wide finding: only Fidelity's Board Credit Committee terms of reference were read for this point; other banks' credit committee terms were not checked.
- Not done: the 11 expansion banks and Diamond FY2009.

## KBGDI v2, Stage 4a (21 Dec 2026): BSI-12 kept as-is, Core 41 ex-BSI-12 sensitivity column added

Decision (Isaiah, 21 Dec 2026): keep BSI-12 exactly as coded and add a sensitivity column rather than change the rubric.

- Finding, documented: BSI-12 (extended-family limits and Chairman/CEO separation) is 0 in all 157 first-wave bank-years. No report states that the family limits are met or that no director is related, so the item has zero variance. It stays in Core 41 (41 items; 28 Disclosure, 6 Practice, 7 Compliance).
- New column in kbgdi_bank_year_summary.csv: core41_ex_bsi12_score = share of the 40 Core 41 items other than BSI-12 that score 1 (placed right after core41_score). Definition in disclosure-index/items.py: CORE40_EX_BSI12_CODES (also INDEX_SETS['core41_ex_bsi12']).
- On the 157 first-wave bank-years: core41_score ranges 41.46-97.56, core41_ex_bsi12_score 42.50-100.00; the gap (core41 minus ex-BSI-12) is -2.44 to -1.04 points, mean -1.96.
- All other columns are unchanged (checked: 0 changes to pre-existing columns). The summary is now rebuilt by disclosure-index/v2/scripts/rebuild_summary.py (reads kbgdi_items_long.csv).

## KBGDI v2, Stage 4b (21 Dec 2026): expansion banks scored

Scope: Diamond FY2009 plus 11 expansion banks (Wema, Unity, Jaiz, Skye, Ecobank Nigeria, Afribank, Bank PHB, Finbank, Intercontinental, Oceanic, Spring), 18 years each (FY2009-FY2026). The panel is now 22 banks x 18 years = 396 bank-year rows (23,364 long rows = 396 x 59).

### Status of every expansion bank-year

| Status | Count | Which |
|---|---|---|
| scored | 42 | Unity 14 (FY2009-14, FY2016-23), Wema 12 (FY2012, FY2015-25), Jaiz 10 (FY2016-25), Ecobank Nigeria 3 (FY2009-11), Skye 2 (FY2011, FY2014), Diamond 1 (FY2009) |
| partial | 11 | Skye FY2009/10/12/13/15, Unity FY2015, Wema FY2013/14, Oceanic FY2009/10, Bank PHB FY2009: the file is financial statements or abridged accounts with no governance content, so the 52 legacy items are marked partial and the 7 new items are blank (same convention as Zenith FY2013) |
| blank_no_report | 145 | No annual report exists or was found: Skye FY2016-18 (not found; licence revoked 2018) and later years, Wema FY2009-11, Unity FY2024-26 (not found; merged into ProvidusUnity 2026), Jaiz FY2009-15 (listed 2017; first report FY2016), Afribank, Finbank, Intercontinental, Spring (no annual report in either year; the 2010 NSE one-page interim announcements are not scored), Bank PHB FY2010+, Oceanic FY2011+, and every year after each bank's last report. Wema FY2026 is blank because no 2026 interim was collected |
| blank_2026_interim_only | 1 | Jaiz FY2026 (9M, unaudited) |

doc_type is preserved per row: 40 full annual reports and 2 financial-statements packs (Jaiz FY2020: 61 pp with committee reports but no corporate governance report; Wema FY2012: financial statements and directors report only). Packs score 0 by absence, as in the first wave.

### Method (read before using these numbers)

- First-wave bank-years (157) were hand-coded. The 42 expansion bank-years use a machine-assisted first pass: a regex engine (disclosure-index/v2/expansion/engine.py) calibrated on the 157 hand-coded bank-years (89.8% cell agreement; false positives concentrate in REM-02, REM-04 and AUD-02). Manual checks were done for FIN-06 (every note read by hand), BSI-10 and BSI-11 (statement or count read for each bank-year), BSI-12 (detector below) and the four excluded circular items (separate detectors: FIN-01, FIN-02, FIN-05, RSK-04).
- Every machine-only cell with weak evidence carries ambiguity_flag = 1. Per expansion bank-year 15-21 of 59 cells are flagged (743 of 2,478 cells). A second coder should re-check flagged cells first. Only a small spot-check (about 15 cells) was done on unflagged cells; two defects found there were fixed (table-of-contents hits; a loose FIN-01 pattern).
- Unity FY2011 is a poor scan (garbled OCR; BSI-10 and FIN-06 inferred and flagged); Unity FY2014 was OCR-read with ocrmypdf/tesseract.
- Wema FY2012 uses the file labelled 2013 in the source set (it contains FY2012 statements). Wema FY2023 uses the corrected 240-page version, not the 191-page original.

### Results

- Core 41 on the 42 new bank-years: 34.15 to 95.12 (median 81.71). Core 41 ex-BSI-12: 35.00 to 97.50 (median 83.75). Broader 55: 30.91 to 92.73 (median 77.27). Full 59: 32.20 to 89.83. The low end is Jaiz FY2020 (34.15) and Wema FY2012 (39.02), both packs.
- BSI-12: 14 hits in the expansion banks, all Unity (FY2009-14, FY2016-23): the report states the Chairman is separate from the MD/CEO and that there are no family ties within the Board. All other expansion bank-years are 0 (flag 1). The first-wave 0/157 is unchanged; the same detector finds no hit in the 157 first-wave bank-years. For these 14 years core41_ex_bsi12_score is lower than core41_score; elsewhere it is higher (mean gap on the new 42 = +1.11 points).
- FIN-06 (disclosure binary): 42 of 42 bank-years disclose a contravention statement (score 1). penalty_count and penalty_amount_ngn are filled for 41; Unity FY2009 is blank (the note refers to note 39, which is not in the extracted text). 31 bank-years record at least one penalty and 10 record none. The 41 amounts total N1.476bn (largest: Jaiz FY2025 N530.9m, Skye FY2014 N330m, Wema FY2021 N124m). Count is the number of itemised penalties (Jaiz FY2017 uses the report's own events count of 6). Units: tables in N'000 or N million were scaled to full Naira.
- First-wave rows are unchanged (verified against the stage 4a commit), apart from Diamond FY2009, which moves from not_yet_scored to scored.

### Edge cases

- Jaiz FY2020 BSI-10 is 0, flagged: the INED count is not in the extracted text (two INEDs stated in FY2019 and FY2021; 3 required from FY2020). Jaiz FY2021-24 are 0 (two INEDs stated).
- Unity FY2018-FY2023 BSI-10 = 0 (only one independent director identified; the FY2018 report says another is needed); FY2019-23 flagged.
- Wema FY2020-21 BSI-10 = 0 (2 INEDs, 3 required).
- Skye FY2014 amounts are in N million (five penalties of N2m and one of N320m).
- Unity FY2018 FIN-06 uses the FY2018 column of the FY2019 comparatives because the FY2018 note table was split across columns.
- Ecobank Nigeria FY2009-11: ETI (the holding company) is excluded; these are the Nigerian standalone reports.
- Scripts: disclosure-index/v2/expansion/ (engine.py, calibrate.py, docmap.py, scorable.py, stage4b_assemble.py, machine_first_pass.json, fin06_manual.json); verification: disclosure-index/v2/scripts/verify_v2.py (counts are now derived, not hard-coded); summary rebuild: rebuild_summary.py. Source page text is not committed.
