# IFRS NPL fill log (15 Dec 2026)

Basis: IFRS impaired loans for every bank (Stage 3 / impaired gross loans divided by gross loans), as Seun confirmed. The cancelled Unity switch to CBN prudential (PG) figures was **not** applied. Unity stays on the IFRS basis. NGAAP "Analysis by performance" non-performing totals (2009-2011) are treated as the predecessor of IFRS impaired loans.

Starting point: repo at 18b154d, clean. No leftovers from the cancelled run. Backup: `/workspace/kurohana-data/npl_ifrs/panel_before_npl_ifrs.xlsx` (outside the repo).

## Coverage

| | NPLR filled | missing | verified twice | restated | single source | interim |
|---|---|---|---|---|---|---|
| Before | 173 / 258 | 85 | 114 | 9 | 43 | 7 |
| After | 202 / 258 | 56 | 138 | 11 | 44 | 9 |

29 NPLR cells filled, and 16 NPLV cells filled. Diff against the backup: no previously filled Data cell was overwritten. The only Data changes are blank cells being filled and their status moving from "missing".

## Step 1: NPLR computed from NPLV already in the panel and gross loans from the credit-risk note

TLV is net loans, so gross loans were taken from the loans or credit-risk notes. Status follows the weaker of the two inputs. Pre-2024 results that are single source went to Notes as candidates.

Entered:
- Diamond 2009 19.67, 2010 15.63, 2014 5.11, 2015 6.91, 2016 9.54 (all verified twice)
- Unity 2010 15.26 (verified twice), 2011 5.77 (restated: IFRS gross 122,641,655 used, matching the IFRS-restated TLV), 2013 22.12, 2016 55.93 (verified twice)
- Jaiz 2017 8.20 (verified twice)
- Ecobank Nigeria 2009 39.95, 2010 24.31 (verified twice)

Candidates in Notes (pre-2024, single-source inputs):
- Diamond 2011 9.32, Diamond 2017 14.73
- Unity 2009 42.34, 2012 3.56, 2014 16.55, 2015 35.24, 2023 1.97
- Skye 2009 19.57
- Jaiz 2016 0.74
- Oceanic 2010 40.74 (candidate already in Notes)
- Ecobank Nigeria 2011 5.82

## Step 2: credit-risk and impairment notes

| Bank | Filled | Candidates in Notes | Still blank |
|---|---|---|---|
| Zenith | 2020: NPLV 187.226, NPLR 6.41 (Stage 3, verified twice) | | 2009-2012 (no Zenith documents for those years) |
| UBA | 2017: NPLV 114.753, NPLR 6.72 (individually impaired, verified twice) | | none |
| First HoldCo | 2015: 353.526 / 18.06; 2016: 584.197 / 24.39; 2017: 520.028 / 22.80 (verified twice). 2018: 521.672 / 25.37 (restated: FY2019 comparative; first reported 535.008 / 25.85) | 2014: 64.784 / 2.92 | 2009-2011 (no reports); 2026 9M (only Stage allowances printed) |
| Fidelity | 9M 2026: NPLV 593.184, NPLR 11.77 (Stage 3 corporate + individual, Group, interim) | 2010: 46.859 / 25.41 (NGAAP non-performing) | none other |
| Stanbic IBTC | 2015: NPLV 27.036, NPLR 7.13 (specifically impaired; the table prints 7.1; verified twice) | 2014: 17.951 / 4.34 | 2010-2013 (no annual reports with notes) |
| FCMB | none | | 2009-2012 (no reports with notes) |
| Wema | 9M 2026: NPLV 69.330, NPLR 2.69 (Stage 3, interim). Method check: 2025 computes to 4.90, matching the stored 4.9 | | 2009, 2010, 2013 (no notes covering those years) |
| Jaiz | 2020 10.20, 2021 7.49, 2022 10.89, 2023 10.61, 2024 4.25 (verified twice); 2025 3.70 (single source). Stage 3 financing + inventory/other financing | 2019: 4.895 / 7.22 | 2018 (no Stage 3 table); 2026 9M (no stage table); 2016 (candidate) |
| Union | 2020 NPLR 4.00 (verified twice: FY2021 directors' report comparative); 2021 NPLV 38.660, NPLR 4.30 (verified twice) | 2022: 40.276 / 4.02 | none other |
| Skye | none | 2014: 33.430 / 4.99; 2015: 104.805 / 14.14 | 2016-2018 (no reports) |
| Unity | none new | | 2024-2025 (no Unity statements; the file af_ng-unityb-2025-ar-00 is a Providus Bank report); 2026 (merged into ProvidusUnity) |
| Bank PHB, Afribank, Intercontinental, Finbank, Spring | none | | no statements with credit-quality notes |

Definitions used:
- First HoldCo: impaired = Individually impaired + Collectively impaired. FBN describes collectively impaired loans as insignificant impaired loans assessed collectively. From 2018, Stage 3 Retail + Corporate.
- Jaiz: the denominator is the sum of Stage 1+2+3 gross, before deferred profit. This matches Jaiz's printed 4.25% for 2024.
- Union: the printed directors'-report "Total non-performing loans", the same measure as Union 2013-2019. Union's Stage 3 gross is about twice as large (2020: 61,895 vs 29,445).

## Flags

1. **Diamond 2018 NPLV**: the stored 154.818520 comes from FY2018 p69, the Stage 3 collateral table. FY2018 p62 and p70 print impaired gross loans of 269.393345. It was not changed, because filled cells are not overwritten. NPLR 2018 is left blank. The candidate computed from the correct figure is 34.20%. Seun needs to decide.
2. **Union**: earlier notes said the FY2021/FY2022 reports do not print the NPL table. They do, in the directors' report (FY2021 p24, FY2022 p29). Stage 3 was not used for Union.
3. **Zenith**: the printed "Non-performing loan ratio" looks like the CBN prudential basis. For 2019, Stage 3 gives 6.82% against the printed 4.30%. The existing printed Zenith ratios were left unchanged. The 2020 fill uses Stage 3.
4. **Fidelity 9M 2026**: the Group Stage 3 tables for the Automobile and SME portfolios are printed for the Bank only. Group Stage 3 was taken from the note 22.1 reconciliations instead.
5. **Unity 2025 file**: af_ng-unityb-2025-ar-00 is a Providus Bank Limited FY2025 report. It was not used.

## Commits (pushed to origin/main)

- 2649101: step 1 (Diamond, Unity, Jaiz, Ecobank Nigeria), plus Zenith 2020 and UBA 2017
- 1f30c19: First HoldCo
- 7c244a0: Fidelity and Stanbic
- 61e6a48: Wema, plus notes on FCMB, Wema and Zenith blanks
- d6a8712: Jaiz and Skye
- 83080c8: Union, plus notes on the remaining blanks

## Stage 3 switch: Union, Zenith, Diamond 2018 (15 Dec 2026, approved by Seun: "Yes please")

Backup before the change: panel at 53dbab5. Overwrites were limited to the Union and Zenith NPLV/NPLR cells, Diamond 2018 NPLV, and the matching Sources rows. Every old value is recorded in Notes. The diff against the backup shows changes only in those Data cells and their status cells, the matching Sources rows, Notes (rows appended only) and Coverage.

Basis: IFRS impaired loans. For 2018 onward this is the Stage 3 gross carrying amount. For IAS 39 years it is individually impaired + collectively impaired gross loans, as for First HoldCo.

### Diamond 2018

| Year | NPLV old | NPLV new | NPLR old | NPLR new |
|---|---|---|---|---|
| 2018 | 154.818520 (single source; Stage 3 line of the collateral table, p69) | 269.393345 (single source; FY2018 p62 lifetime ECL credit-impaired gross and p70 impaired gross carrying amount) | blank | blank; 34.20% (269,393,345 / 787,802,570) is a candidate in Notes because it is pre-2024 and single source |

The Sources citation now points to p62/p70.

### Union

Union's IAS 39 note labels "Collectively impaired" the grade 1-5 loans (low-fair risk and watch list) that are assessed collectively. These are not impaired loans, so they were not added. Union's impaired gross loans are the "Individually impaired" gross amount (grades 6-8). That amount equals the directors'-report NPL.

| Year | NPLV old (status) | NPLV new (status) | NPLR old (status) | NPLR new (status) |
|---|---|---|---|---|
| 2009 | 355.197 (verified twice) | blank | 50.06 (verified twice) | blank |
| 2010 | 118.14 (verified twice) | blank | 40.42 (verified twice) | blank |
| 2011 | 27.699 (restated) | blank | 14.49 (restated) | blank |
| 2012 | 33.29 (verified twice) | blank | 17.36 (verified twice) | blank |
| 2013 | 14.607 (verified twice) | 14.607 (single source) | 5.86 (verified twice) | blank; 5.86 candidate in Notes (IFRS figure single source, pre-2024) |
| 2014 | 16.934 (verified twice) | 16.934 (verified twice) | 5.03 (verified twice) | 5.03 (verified twice) |
| 2015 | 25.937 (verified twice) | 25.937 (verified twice) | 6.67 (verified twice) | 6.67 (verified twice) |
| 2016 | 37.026 (verified twice) | 37.026 (verified twice) | 6.91 (verified twice) | 6.91 (verified twice) |
| 2017 | 110.911 (verified twice) | 110.912 (verified twice) | 19.78 (verified twice) | 19.78 (verified twice) |
| 2018 | 45.434 (verified twice) | 130.266 (restated) | 8.74 (verified twice) | 23.99 (restated) |
| 2019 | 34.76 (verified twice) | 58.769 (verified twice) | 5.84 (verified twice) | 9.87 (verified twice) |
| 2020 | 29.445 (single source) | 61.895 (verified twice) | 4.00 (verified twice) | 8.40 (verified twice) |
| 2021 | 38.66 (verified twice) | 62.064 (verified twice) | 4.30 (verified twice) | 6.90 (verified twice) |
| 2022 | blank | 74.070 (single source) | blank | blank; 7.40 candidate in Notes (pre-2024, single source) |

- 2009-2012: no IAS 39 impaired gross loans figure was found. The OCR reports give only prudential NPL analyses. These years are now blank, and the old values are kept as candidates in Notes.
- 2018: FY2018 p103 gives gross loans of 519,668 (ratio 25.07%). The FY2019 p97 comparative restates gross loans to 543,092 while Stage 3 stays at 130,266. The later comparative is stored, so the ratio is 23.99%.

### Zenith

| Year | NPLR old (status) | NPLR new (status) | NPLV old | NPLV new (status) |
|---|---|---|---|---|
| 2013 | 3.00 (single source) | blank; 2.42 candidate in Notes (single source, pre-2024) | blank | 30.917 (single source) |
| 2014 | 1.80 (verified twice) | 1.75 (verified twice) | blank | 30.770 (verified twice) |
| 2015 | 2.20 (verified twice) | 2.21 (restated) | blank | 44.896 (restated) |
| 2016 | 3.02 (verified twice) | 3.02 (verified twice) | blank | 71.374 (verified twice) |
| 2017 | 4.70 (verified twice) | 4.70 (verified twice) | blank | 105.865 (verified twice) |
| 2018 | 4.98 (verified twice) | 9.01 (verified twice) | blank | 181.770 (verified twice) |
| 2019 | 4.30 (single source) | 6.82 (verified twice) | blank | 168.017 (verified twice) |
| 2020 | 6.41 (verified twice, already Stage 3) | unchanged | 187.226 | unchanged |
| 2021 | 4.19 (single source) | 4.19 (verified twice) | blank | 146.821 (verified twice) |
| 2022 | 4.30 (verified twice) | 1.93 (verified twice) | blank | 79.465 (verified twice) |
| 2023 | 4.82 (single source) | 4.40 (restated; FLAG) | blank | 310.347 (restated; FLAG) |
| 2024 | 4.70 (single source) | 3.13 (verified twice) | blank | 344.635 (verified twice) |
| 2025 | 3.82 (verified twice) | 3.82 (single source) | blank | 422.408 (single source) |
| 2026 (9M) | 3.80 (interim) | 4.90 (interim) | blank | 600.557 (interim) |

- 2015: collectively impaired was restated from 19,165 to 19,748 in the FY2016 comparative.
- 2023 FLAG: FY2023 reported Stage 3 211,269 / gross 5,381,021 (3.93%). The FY2024 comparative restates this to 310,347 / 7,055,448 (4.40%). That is a 47% / 31% change, beyond the 25% restated band. The restated figures were stored because restated gross less ECL equals the verified TLV 2023 (6,556.470).
- Zenith 2017 relies on two copies of the FY2017 report, because FY2018 gives no IAS 39 comparative.

### Coverage after the switch

NPLR filled: 196 of 258 (was 202). The switch removed 6 ratios: Union 2009-2013 and Zenith 2013.

### Commits for the switch (pushed to origin/main)

- 0d5fdfd: Diamond 2018
- c477212: Union
- 832fac1: Zenith

## 15 Dec 2026: Zenith 2023 left blank
Seun chose blank: FY2024 restatement beyond the 25% band. Candidates (restated 4.40%, as-reported 3.93%) in Notes.
