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
- UBA: IN PROGRESS. FY2020-FY2025 scored (FY2025 carried over from the pilot). FY2009-FY2019 not yet scored (status not_yet_scored). FY2026 left blank (interim only).
  - Documents: 2025 pilot AR (uba_fy25_ar); 2024 uba_2024_c0; 2023 uba_2023_c1; 2022 uba_2022_c0; 2021 uba_2021_c1 (full annual reports with governance). 2020 uba_2020_c1 (249 pp annual report).
- Next: finish UBA (FY2019 back to FY2009), then First, Fidelity, Stanbic, FCMB, Union, Sterling, then the expansion banks.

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
