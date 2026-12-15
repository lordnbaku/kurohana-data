# Phase 2, step 1: filling the NPL gaps in the verified panel

Started 15 Dec 2026 after Seun approved Phase 2. Scope: step 1 only (NPL gaps in the existing 10-bank panel). Step 2 (new bank-years) is not started.

Rules: group consolidated figures; NPLV = the bank's printed total non-performing/impaired loans (gross); holdcos continue their bank. Never overwrite an existing value. Record document, page and printed line for every fill in the Sources sheet. No interpolation.

Status rule applied (from the panel Notes): verified twice = FY report and next year's comparative agree; restated = they disagree by <=25%, and the later comparative is used with the original recorded; single source = only one report prints it.

Baseline before Phase 2: NPLR filled 56/180 (124 missing); NPLV filled 12/180.
Backup of the panel before Phase 2: kept outside the repo.

## Progress by bank

| Bank | NPLR gaps at start | NPLR filled | NPLR still blank | Status |
|---|---|---|---|---|
| access | 6 (2009, 2010, 2011, 2017, 2019, 2023) | 6 | 0 | done |
| gtco | 15 (2009-2023) | 15 | 0 | done |
| uba | 16 | | | not started |
| sterling | 14 | | | not started |
| wema | 15 | | | not started |
| first | 12 | | | not started |
| fidelity | 9 | | | not started |
| fcmb | 9 | | | not started |
| stanbic | 7 | | | not started |
| zenith | 15 | | | not started |

## Access (done)

| Year | NPLR | Status | Source | NPLV (NGN bn) | NPLV source |
|---|---|---|---|---|---|
| 2009 | 19.51 | single source | access_2010_c0 p79, comparative Group 9 months Dec-09 (FY2009 was a 9-month period) | 80.671438 | same page |
| 2010 | 8.10 | verified twice | access_2010_c0 p79; access_2011_c0 p87 comparative 8.10 | 37.673139 | same pages |
| 2011 | 8.99 | restated | access_2012_c0 p90 comparative Group Dec-11 | 56.229562 | same page |
| 2017 | 4.76 | verified twice | access_2017_c0 p109; access_2018_c0 p107 comparative 4.76 | 101.349866 | same pages |
| 2019 | 5.79 | verified twice | access_2019_c0 p109; access_2020_c0 p117 comparative 5.79 | 188.462451 | same pages |
| 2023 | 2.78 | verified twice | access_2023_c0 p97; access_2024_c0 p99 comparative 2.78 | 251.982 | same pages |

Conflict flagged: Access 2011. The FY2011 report (access_2011_c0 p87) prints 9.30% and NPL 59,184,623 thousand. The FY2012 report comparative (access_2012_c0 p90) prints 8.99% and 56,229,562 thousand. The panel's restated rule was applied, so 8.99 / 56.229562 is stored and the original is kept in Sources.

Access ratio basis: "Total (non-performing/impaired) loans and advances to gross risk assets (%)", Group column, the same line the existing Access values use.

## GTCO (done)

All 15 NPLR gaps filled. GTCO's NPL ratio appears in the directors' report highlights (2009-2011), the full-year results press releases / summary (abridged) results (2011-2022) and the FY2024 annual report NPL chart (2021-2024).

| Year | NPLR | Status | Source | NPLV (NGN bn) |
|---|---|---|---|---|
| 2009 | 11.84 | verified twice | gtco_2009_c0 p25; gtco_2010_c0 p19 comparative | 70.826085 |
| 2010 | 6.74 | verified twice | gtco_2010_c0 p19; gtco_2011_c0 p25 comparative | 42.96062 |
| 2011 | 3.45 | restated | gtco_2012_c2 p1 comparative (as reported 3.73) | 27.65301 (as reported, single source) |
| 2012 | 3.75 | restated | gtco_2013_c2 p2 comparative (as reported 3.43) | blank (not printed) |
| 2013 | 3.58 | verified twice | gtco_2013_c2 p2; gtco_2014_c1 p2 comparative | blank |
| 2014 | 3.15 | verified twice | gtco_2014_c2 p1; gtco_2015_c1 p1 comparative | 41.309 |
| 2015 | 3.21 | single source | gtco_2015_c1 p1 | 45.061 |
| 2016 | 3.66 | single source | gtco_2017_c1 p1 comparative (scanned, OCR checked against image) | 61.196 |
| 2017 | 7.66 | verified twice | gtco_2017_c1 p1; gtco_2018_c1 p2 comparative | 116.198 |
| 2018 | 7.30 | verified twice | gtco_2018_c1 p2; press releases 7.3 | 99.445 |
| 2019 | 6.53 | verified twice | gtco_2020_c2 p1 comparative; press release 6.5 | 102.453 |
| 2020 | 6.39 | verified twice | gtco_2020_c2 p1; FY2021 release 6.4 | 111.464 |
| 2021 | 6.0 | verified twice | gtco_2021_c1 p1 (IFRS basis); gtco_2022_c2 comparative 6.0 | blank |
| 2022 | 5.2 | verified twice | gtco_2022_c2 p1; gtco_2024_c1 p19 chart | blank |
| 2023 | 4.2 | single source | gtco_2024_c1 p19 NPL chart | blank |

Conflicts flagged:
- GTCO 2011: 3.73 as reported (gtco_2011_c0 p25) vs 3.45 in the FY2012 release comparative. Restated rule applied, 3.45 stored.
- GTCO 2012: 3.43 as reported (FY2012 release) vs 3.75 in the FY2013 release comparative. Restated rule applied, 3.75 stored.
- GTCO 2014: the FY2014 press release bullet says 3.18%, but its own ratio table and the summary statements say 3.15. 3.15 stored.
- GTCO 2021: prudential-guideline NPL ratio 6.92% vs IFRS 6.0%. IFRS basis used, matching the existing 2024-2026 GTCO values.
- Not GTCO's own figures: the 4.85%/6.01% NPL figures in the FY2021 and FY2020 annual reports (chairman's statement) are banking-industry ratios and were not used.
