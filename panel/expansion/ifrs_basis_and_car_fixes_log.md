# IFRS basis and CAR fixes log (21 Dec 2026)

Approved by Seun. Workbook: panel/verified_panel_2009_2026.xlsx (backup of the pre-edit file: /workspace/kurohana-data/merge/panel_before_ifrs_fixes.xlsx on the box). Work done strictly from local report text files; no web searches. Working audit copied to panel/expansion/npl_headline_basis_audit.md.

## 1. Stage 3 / IAS 39 NPLR switch (27 bank-years)
NPLR (%) = Group IFRS 9 Stage 3 gross loans (IAS 39 individually impaired gross loans for UBA 2012, 2014 and GTCO 2014-16) / gross loans to customers, rounded to 2 decimals. NPLV (NGN bn) = the same numerator, so NPLR = NPLV / gross loans holds. Every changed NPLR / NPLV cell has its Sources row rewritten (document, URL, page, numerator and denominator with the component rows, cross-check, old value and its fate). Status is "verified twice" where the following year's report reproduces the same Stage 3 rows, otherwise "single source".

| Bank | Year | Old NPLR | New NPLR | Old NPLV | New NPLV (NGN bn) | Status | Old headline |
|---|---|---|---|---|---|---|---|
| uba | 2020 | 4.7 | **4.83** | (blank) | 128.801 | verified twice | parked in Notes |
| uba | 2021 | 3.6 | **3.75** | (blank) | 104.108 | verified twice | parked in Notes |
| uba | 2022 | 2.95 | **3.39** | (blank) | 109.164 | single source | parked in Notes |
| uba | 2023 | 5.85 | **6.19** | (blank) | 338.826 | verified twice | parked in Notes |
| uba | 2024 | 5.58 | **6.02** | (blank) | 437.626 | verified twice | parked in Notes |
| uba | 2025 | 7.67 | **8.12** | (blank) | 615.394 | single source | parked in Notes |
| uba | 2012 | 1.9 | **1.99** | (blank) | 13.439 | single source | parked in Notes |
| uba | 2014 | 1.55 | **1.62** | (blank) | 17.711 | single source | parked in Notes |
| access | 2021 | 4 | **4.21** | (blank) | 181.541 | single source | parked in Notes |
| access | 2022 | 3.15 | **3.4** | (blank) | 176.821 | verified twice | parked in Notes |
| access | 2023 | 2.78 | **3.08** | 251.982 | 251.982 kept | verified twice | parked in Notes |
| access | 2024 | 2.76 | **2.96** | 368.216 | 347.953 | verified twice | parked in Notes |
| access | 2025 | 2.68 | **3.04** | 468.041 | 416.324 | single source | parked in Notes |
| first | 2019 | 9.9 | **10.2** | (blank) | 197.002 | verified twice | parked in Notes |
| first | 2020 | 7.7 | **8.39** | (blank) | 192.288 | verified twice | parked in Notes |
| first | 2021 | 6.1 | **6.72** | (blank) | 201.742 | verified twice | parked in Notes |
| first | 2022 | 4.3 | **4.71** | (blank) | 184.932 | verified twice | parked in Notes |
| first | 2023 | 4.7 | **4.85** | (blank) | 321.916 | verified twice | parked in Notes |
| first | 2025 | 12 | **12.23** | (blank) | 1128.784 | single source | parked in Notes |
| sterling | 2024 | 5 | **5.39** | (blank) | 61.58 | verified twice | -> NPLR_CBN |
| stanbic | 2019 | 3.77 | **3.88** | (blank) | 21.594 | verified twice | -> NPLR_CBN |
| stanbic | 2018 | 4 | **3.86** | (blank) | 17.714 | verified twice | -> NPLR_CBN |
| stanbic | 2022 | 2.38 | **2.3** | (blank) | 28.585 | verified twice | -> NPLR_CBN |
| wema | 2024 | 3.86 | **5.25** | (blank) | 64.992773 | single source | parked in Notes |
| gtco | 2014 | 3.15 | **2.97** | 41.309 | 38.982312 | verified twice | -> NPLR_CBN |
| gtco | 2015 | 3.21 | **2.97** | 45.061 | 41.6387 | verified twice | -> NPLR_CBN |
| gtco | 2016 | 3.66 | **3.62** | 61.196 | 60.397669 | verified twice | -> NPLR_CBN |

Notes on the table:
- Old NPLV is shown as (blank) where none existed (21 new NPLV cells). Replaced non-Stage-3 NPLV: Access 2024 368.216 -> 347.953, Access 2025 468.041 -> 416.324, GTCO 2014-16 41.309 / 45.061 / 61.196 (impaired + past-due-not-impaired) -> 38.982312 / 41.6387 / 60.397669. Access 2023 NPLV 251.982 was kept (printed total impaired; the Stage 3 sum is 251,981, rounding).
- Moved to NPLR_CBN (%) (7 cells, none overwritten): Stanbic 2018 4.00, 2019 3.77, 2022 2.38 (label "cbn prudential (annual report)", printed "Non-performing loan ratio (Regulatory)"); GTCO 2014 3.15, 2015 3.21, 2016 3.66 and Sterling 2024 5.00 (label "bank-reported directors report (basis not IFRS-confirmed)"). Matching Sources rows (Variable NPLR_CBN) added.
- Parked in Notes (one Notes row per bank, with old status, document, page and printed line): UBA, Access (headline is impaired loans / gross risk assets), First, Wema 2024.
- Deviation from the working audit: Sterling 2024 computes to 61,580 / 1,141,444 = 5.3949%, which is 5.39 at two decimals (the audit table said 5.40, which is the FY2025 report's one-decimal comparative). 5.39 is stored. GTCO 2016 likewise computes to 3.6150% = 3.62 (the audit table said 3.61, truncated); 3.62 is stored. All other 25 values equal the audit table.
- UBA 2022 is stored as originally reported (3.39%, 109,164 / 3,219,715) as approved. The FY2023 report restates the Dec 2022 gross loans to 3,115,337 (3.50%); the panel's "restated" rule would store 3.50. Status set to single source and 3.50 recorded as the cross-check value. Open decision.
- Single-source pre-2024 values (UBA 2012, 2014, Access 2021) are stored under the approval, although Notes row 11 would normally leave single pre-2024 readings blank.

## 2. Capital and loan fixes
- Stanbic 2025 TCAR 19.20 -> 18.46 and T1C 14.41 -> 13.87, status restated. Sources: 9M26 FS p64 (Dec-25 comparative column) with the audited FY2025 annual report p67 (18.5% / 13.9%) as cross-check; 19.20 / 14.41 came from the unaudited FY2025 statements (p62, Dec-25 retained earnings included).
- FCMB 2025 TLV filled with 2365.686, status verified twice: fcmb_fy25_ar.pdf p51 and the glossy FY2025 annual report p83 both print N'000 2,365,686,373.
- FCMB 2024 TCAR 17.86 and 2025 TCAR 17.91 kept (Banking Subsidiary without Day-1 relief; segment with relief 17.99 / 18.01; the glossy report's 2024 comparatives are 17.77 / 17.73). FCMB 2026 NPLR 6.4 kept (bank-only). Basis notes added to Sources and Notes.

## 3. FCMB 2024-25 NPLR / NPLV: left unchanged (genuine ambiguity)
The same audited report prints two different Group Stage 3 totals.
- Directors' report p28 and the concentration-by-sector table (p83/p84; FY2024 report p79): NPL = Stage 3 column, row by row, under the heading "non-performing loans (NPL) is presented in accordance with CBN prudential guidelines". Totals: Dec 2025 Stage 3 125,950,824 of 2,475,470,182 (5.09%); Dec 2024 147,979,386 of 2,485,078,216 (5.95%).
- Credit exposure by risk grade (p77; FY2024 report p72): Stage 3 118,624,821 of 2,475,470,186 (4.79%) for 2025 and 237,797,906 of 2,485,407,203 (9.57%) for 2024.
- 2024: Stage 2 agrees (543,100,640 vs 543,100,643) but Stage 1 and Stage 3 differ by about 89.5bn and 89.8bn. 2025: the risk-grade Stage 3 is 7.3bn below the NPL. So p77 is not unambiguously the Group IFRS 9 Stage 3 gross figure. Data stays 5.95 / 5.09 (NPLV 147.979386 / 125.950824); 9.57 / 4.79 (237.798 / 118.625) are recorded as unresolved candidates in Sources and Notes. 5.95 / 5.09 could also go into NPLR_CBN on the CBN-prudential heading; not done.

## 4. Coverage
Sheet rebuilt from Data with the same layout as coverage.py plus the NPLR_CBN block. Old Coverage had stale pre-existing counts (NPLR missing 62 vs actual 63, NPLR restated 13 vs 12, NPLR 2020-2023 band 49/51 vs 48/51, Zenith by-bank 145 vs 143); the new sheet is a full recount.
Variable rows (verified twice / restated / single source / interim / missing / filled / total): NPLR 137 / 11 / 38 / 9 / 63 / 195 / 258; NPLV 82 / 7 / 39 / 5 / 125 / 133 / 258; TLV 125 / 13 / 49 / 10 / 61 / 197 / 258; TCAR 81 / 10 / 12 / 6 / 149 / 109 / 258; T1C 7 / 1 / 5 / 1 / 244 / 14 / 258. NPLR_CBN filled 43 / 258 (cbn prudential (annual report) 13, cbn prudential (abridged/directors report) 20, bank-reported directors report (basis not IFRS-confirmed) 8, pre-IFRS / Fitch unspecified 2, missing 215).

## 5. Verification (verify script run against the backup)
Only intended Data cells changed (112 cells: NPLR value 27, NPLR status 14, NPLV value 26, NPLV status 25, NPLR_CBN value 7, NPLR_CBN status 7, TCAR 1+1, T1C 1+1, TLV 1+1); 64 existing Sources rows modified and 7 NPLR_CBN rows added, none unexpected; Data and Sources values agree for every bank-year; NPLR = round(numerator / gross loans) and NPLV = numerator verified for all 27; Coverage independently recounted and matches.
