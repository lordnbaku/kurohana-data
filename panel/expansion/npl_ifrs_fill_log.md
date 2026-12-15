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
