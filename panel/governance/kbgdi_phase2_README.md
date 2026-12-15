# KBGDI phase 2: scoring log

Checklist: KBGDI v1.0 in disclosure-index/ (52 items, binary 0/1). Conventions follow the checklist Protocol and the FY2025 pilot.

## Files
- kbgdi_items_long.csv: one row per bank-year-item. Columns: score (1/0/unclear, or partial, or blank), PDF page, quote, note.
- kbgdi_bank_year_summary.csv: one row per bank-year. Columns: status, KBGDI-T, KBGDI-C, category sub-indices, and KBGDI_CGDI_topics_proxy.

KBGDI_CGDI_topics_proxy is a PROXY. It is the share of 35 KBGDI items in the CGDI topic areas that score 1: board, risk, audit, remuneration, stakeholder engagement, and related party/conflicts. It is NOT the thesis CGDI. Unclear items count as 0 in every index, and items_unclear shows how many there are.

Status values: scored, partial, blank_no_report, blank_2026_interim_only, not_yet_scored.

## Progress
- Zenith: done. FY2014-FY2025 scored (FY2025 carried over from the pilot). FY2013 marked partial. FY2009-2012 and FY2026 left blank.
- Next: GTCO, then Access, UBA, First, Fidelity, Stanbic, FCMB, Union, Sterling, then the expansion banks.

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
