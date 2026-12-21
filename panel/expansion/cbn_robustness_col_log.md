# CBN prudential NPL robustness column (21 Dec 2026)

Added `NPLR_CBN (%)` (Data AL) and `NPLR_CBN_status` (Data AM) after `Source_sheet`. Existing IFRS `NPLR (%)` / `NPLV (NGN bn)` and every cell in Data A:AK are unchanged. No web searches or PDF re-reads for the Zenith, Union, GTCO and FCMB figures. Unity PG ratios were read from the local extracted report text (page-split) in /workspace/kurohana-data/expansion/.

Backup: /workspace/kurohana-data/merge/panel_before_cbn_col.xlsx. Build script: panel/expansion/add_cbn_col.py.

## Result: 36 populated bank-years (of 258)

| Bank | Years | n | Status |
|---|---|---|---|
| Zenith | 2013-2019, 2021-2026 | 13 | cbn prudential (abridged/directors report) |
| Zenith | 2009, 2010 | 2 | pre-IFRS / Fitch unspecified (NOT confirmed CBN) |
| Union | 2018-2022 | 5 | cbn prudential (abridged/directors report) |
| Union | 2009-2012 | 4 | bank-reported directors report (basis not IFRS-confirmed) |
| Unity | 2015-2023 | 9 | cbn prudential (annual report) (PG ratio) |
| Unity | 2014 | 1 | cbn prudential (abridged/directors report) |
| GTCO | 2021 | 1 | cbn prudential (abridged/directors report), 6.92% vs IFRS 6.0% |
| FCMB | 2022 | 1 | cbn prudential (annual report), 6.6% vs Data 3.97% |

By status: annual report 10, abridged/directors report 20, bank-reported (unconfirmed basis) 4, Fitch unspecified 2, missing 222.

## Sources, Notes, Coverage
- Sources: 36 new rows, Variable `NPLR_CBN` (document, URL, page, printed line, cross-check, note). Verification status (verified twice / restated / single source / interim) is in the Sources Status column.
- Notes: 7 rows appended (definition, labels, rules, Zenith equals-IFRS years, Union 2022 GCR corroboration, Zenith 2009-10 Fitch flag, considered-but-not-entered list).
- Coverage: new block below the existing tables (no formulas anywhere in the workbook, all values static; nothing existing shifted).

## Union 2022 / GCR
Union 2022 4.02% (FY2022 AR p29, single source) enters NPLR_CBN with GCR's 4.0% as cross-check. GCR's 7.4% Stage 3 ratio is recorded in Notes as corroboration of the existing IFRS candidate 7.40% (74,070 / 1,000,903). Data IFRS `NPLR (%)` for Union 2022 stays blank.

## Flags
- Unity 2016: AR FY2016 p90 and FY2017 abridged p101 print 97%; FY2017 AR p120 prints 98%. 97 stored (two agree).
- Unity 2018: 0.69% as reported, 0.68% in the FY2019 comparative; restated rule stores 0.68.
- Unity 2014: 48.56% read from OCR of the FY2015 abridged, which shows one value column (the 2014 comparative); consistent with merge_decisions_log.md.
- Zenith 2014-2017, 2021 and 2025: printed ratio equals or nearly equals the IFRS cell, so little contrast.
- Union 2009-2012: printed table is headed IFRS in some reports while the NPL analyses use prudential classification, so the basis is not confirmed CBN. Union 2009 is a 9-month period.
- FCMB 2022 page (16) is taken from the Phase 2 Sources note for the Data cell; not re-read.
- Zenith 2020 has no printed ratio (blank). Zenith 2026 is interim 9M.

## Not entered (listed in Notes; can be added)
Union 2013-2017 (printed ratio is IFRS-labelled and equals Data); Sterling 2024 5.4 vs 5.00 (not documented as CBN); Skye 2009 20, Oceanic 2010 40.74, Bank PHB 2009 70, Unity 2010 14.73 / 2011 5.39 (NGAAP-era abridged ratios, same measure as the NGAAP Data values); Diamond 9.8 / 9.3 / 5.0 and Skye 4.9 (basis not stated).
