# Phase 2, step 2: new bank-years for the 12 new banks

Started 15 Dec 2026. Step 1 (NPL gaps in the existing 10-bank panel) was finished earlier today.

## Where the new rows go
New bank-years are written to separate sheets in `panel/verified_panel_2009_2026.xlsx`: **Expansion_Data**, **Expansion_Sources** and **Expansion_Notes**. They use the same column layout as Data and Sources. The verified Data, Sources, Coverage and Notes sheets are not modified; this is checked after every bank against a backup taken before step 2 (`panel_before_step2.xlsx`, kept outside the repo).

## Method
Same as the verified panel: group consolidated figures; TLV = net loans and advances to customers; OPEX as printed (total operating expenses, excluding impairment); OI = PBT + OPEX + net impairment charge - share of profit of associates; CIR = 100 x OPEX / OI; OPEFF = 100 - CIR. Status rules as in the panel Notes. Market data from the NGX lists for 2014 onwards. GDPPC copied from the verified panel.
Build script: `/workspace/kurohana-data/step2/exp.py` (outside the repo), with one JSON spec per bank.

## OCR
- Union FY2012 (af_ng-ubn-2012-ar-00.pdf): the first OCR (--skip-text) left the statement pages blank because those pages are rotated 90 degrees. Union FY2012 figures were taken instead from the NSE FY2012 audited statements (ngx_2597, text) and the FY2012 'results at a glance' page, then restated to the FY2013 comparatives. A re-OCR with --rotate-pages --deskew --force-ocr finished (expansion/ocr_step2/union2012.pdf/.txt) and confirms the FY2012 figures; it also gives the FY2012 comparative for 2011 TA (1,054,734), which replaces the FY2013 opening figure (1,047,269) used at first.
- Unity FY2014 (`af_ng-unityb-2014-ar-00.pdf`): OCR done the same way. Output in `ocr_expansion/unity/`.
- Unity FY2013 (`af_ng-unityb-2013-ar-00.pdf`): OCR output already existed from 14 Dec (`ocr_expansion/unity/af_ng-unityb-2013-ar-00.txt`, 807 KB), so it was not re-run.
- Diamond statement pages that are images (FY2014 p28, FY2015 p26, FY2017 p30, FY2018 p29) were rendered and OCR'd or read as images.

## Progress
| Bank | Bank-years in universe | Done | Notes |
|---|---|---|---|
| diamond | 10 (FY2009-FY2018) | 10 | done |
| skye | 10 (FY2009-FY2018) | 7 with statements (FY2009-FY2015); FY2016-FY2018 market data only | done |
| union | 14 (FY2009-FY2022) | 14 | done; TA, TLV, OPEX, OI for all 14 |
| unity | 18 (FY2009-FY2025 + 9M2026) | 15 with statements (FY2009-FY2023); FY2024, FY2025 market data only; 9M2026 missing | done |
| jaiz | 11 (FY2016-FY2025 + 9M2026) | 11 | done |
| oceanic | 2 (FY2009-FY2010) | 2 | done |
| bankphb | 2 | 1 with statements (FY2009 abridged); FY2010 missing | done |
| afribank | 2 | 0 with statements; FY2009 missing, FY2010 interim only | done (rows recorded as missing) |
| intercontinental | 2 | 0 with statements; FY2009 missing, FY2010 interim only | done (rows recorded as missing) |
| finbank | 2 | 0 with statements; FY2009 missing, FY2010 interim only | done (rows recorded as missing) |
| spring | 2 | 0 with statements; FY2009 missing, FY2010 interim only | done (rows recorded as missing) |
| ecobankng | 3 (FY2009-FY2011) | 3 | done |

## Diamond (done, 10 bank-years)
| Year | TA | TLV | OPEX | OI | NPLR | Notes |
|---|---|---|---|---|---|---|
| 2009 | 650.757117 (verified twice) | 302.486935 (verified twice) | 30.087301 | 42.45785 | | 8 months to 31 Dec 2009; NGAAP |
| 2010 | 594.795137 (verified twice) | 294.227900 (verified twice) | 46.564543 | 74.199886 | | NGAAP |
| 2011 | 796.231792 (restated) | 388.136486 (restated) | 56.472133 (restated) | blank | | IFRS-restated comparative in FY2012; original TA 803.706651 |
| 2012 | 1178.103754 | 585.200158 | 68.547944 | 113.060074 | 4.7 (verified twice) | |
| 2013 | 1518.856431 | 689.168335 | 84.183592 | 139.565341 | 3.5 (single source) | |
| 2014 | 1933.123374 | 791.094667 | 99.281958 | 153.754295 | | |
| 2015 | 1753.232280 | 763.634827 | 97.545557 | 159.810396 | | |
| 2016 | 2049.798756 | 995.334118 | 83.569271 (restated) | 143.953323 (restated) | | FY2017 restated 2016 for discontinued operations (Diamond Bank UK). Original OPEX 97.052871, PBT 5.034137 vs restated 3.368578 (33% difference, above the 25% band; flagged) |
| 2017 | 1714.807266 | 755.503162 | 88.847072 | 134.130531 | | continuing operations |
| 2018 | 1371.208736 | 567.896958 | 97.663032 | 121.755284 | | single source; includes held-for-sale assets |

Market data: SP 2014-2018; SOUT/MC 2014, 2016-2018 (2015 shares list unavailable, as in the verified panel).
Not yet extracted for Diamond: NPLR for most years (no ratio printed in text; NPL amounts by classification exist), NPLV, TCAR (printed CAR exists, e.g. 16.6% for 2010, 13.9% for 2011), T1C, PENT.

## Union (done, 14 bank-years)
NGN bn. OPEX/OI on continuing-operations basis for 2012-2022 (discontinued operations shown separately from FY2013).
| Year | TA | TLV | OPEX | OI | Notes |
|---|---|---|---|---|---|
| 2009 (9 months) | 1160.706 (verified twice) | 469.618 (verified twice) | 145.273 (restated) | 62.984 (restated) | Original OPEX 68.205; FY2010 comparative 145.273, difference 113%, above the 25% band; later figure used and flagged. CIR 230.7 |
| 2010 | 1000.691 (verified twice) | 202.381 (verified twice) | 81.227 (verified twice) | 93.892 (verified twice) | OI before the exceptional AMCON gain of 59.836 |
| 2011 | 1054.734 (restated) | 166.172 (restated) | 89.897 (restated) | 50.789 (restated) | Original NGAAP TA 1068.118, loans 158.565, OPEX 89.004. CIR 177.0 |
| 2012 | 1015.278 (restated) | 160.669 (restated) | 73.004 (restated) | 79.079 (restated) | Original TA 1033.047, loans 164.931, OPEX 77.037 |
| 2013 | 1002.756 (verified twice) | 229.542 (verified twice) | 58.593 (restated) | 79.662 (restated) | |
| 2014 | 1008.451 (verified twice) | 312.797 (verified twice) | 59.419 (restated) | 96.195 (restated) | Statement of financial position is an image page (OCR) |
| 2015 | 1049.731 (verified twice) | 366.721 (verified twice) | 57.850 (restated) | 81.850 (verified twice) | Image page (OCR) |
| 2016 | 1252.682 (verified twice) | 507.190 (verified twice) | 62.000 (verified twice) | 93.627 (verified twice) | Image page (OCR) |
| 2017 | 1455.540 (verified twice) | 517.103 (verified twice) | 66.728 (restated) | 105.964 (verified twice) | |
| 2018 | 1463.858 (verified twice) | 473.462 (verified twice) | 71.362 (restated) | 85.919 (restated) | |
| 2019 | 1872.231 (verified twice) | 550.613 (verified twice) | 71.017 (verified twice) | 95.357 (verified twice) | Image page (OCR) |
| 2020 | 2190.746 (verified twice) | 692.803 (verified twice) | 78.467 (verified twice) | 101.881 (verified twice) | |
| 2021 | 2595.769 (verified twice) | 868.840 (verified twice) | 79.451 (verified twice) | 100.432 (verified twice) | |
| 2022 | 2795.755 (single source) | 968.888 (single source) | 79.738 (single source) | 115.666 (single source) | |

Market data: SP 2014-2022; SOUT 2014, 2016-2021; MC 2014, 2016-2022 (2015 and 2022 shares lists unavailable, as in the verified panel).
Not yet extracted for Union: NPLR, NPLV, TCAR, T1C, PENT.
Plausibility note: Union CIR for 2009 (230.7) and 2011 (177.0) is above the 130 upper filter in the panel Notes. The figures come from the printed statements (large losses and restated expenses), so they are kept and flagged.

## Unity (done, 15 bank-years with statements; FY2024-FY2025 market data only; 9M2026 missing)
Unity statements from 2012 are separate (bank) statements; 2009-2010 are group. NGN bn.
| Year | TA | TLV | OPEX | OI | Notes |
|---|---|---|---|---|---|
| 2009 | 257.936 (verified twice) | 87.823 (verified twice) | 38.183 (verified twice) | 31.316 (verified twice) | Group, NGAAP; CIR 121.9 |
| 2010 | 305.478 (verified twice) | 113.975 (verified twice) | 32.101 (restated) | 52.306 (restated) | FY2010 statements read from page images; original OPEX 30.784 |
| 2011 | 372.927 (restated) | 117.875 (restated) | 32.331 (restated) | 37.112 (restated) | IFRS comparatives in FY2012; original NGAAP TA 370.606, loans 114.324 |
| 2012 | 395.720 (verified twice) | 189.041 (verified twice) | 29.670 (verified twice) | 37.786 (verified twice) | NSE FY2012 statements |
| 2013 | 403.629 (verified twice) | 195.230 (verified twice) | 51.886 (verified twice) | 40.775 (verified twice) | NSE audited extracts (scanned AR); CIR 127.2 |
| 2014 | 413.305 (verified twice) | 219.335 (verified twice) | 28.875 (restated) | 59.884 (restated) | Original OPEX 31.193 |
| 2015 | 443.321 (verified twice) | 246.143 (verified twice) | 29.090 (restated) | 58.555 (restated) | |
| 2016 | 492.682 (verified twice) | 277.215 (verified twice) | 26.346 (verified twice) | 64.111 (verified twice) | |
| 2017 | 156.507 (verified twice) | 8.958 (verified twice) | 24.461 (verified twice) | 54.473 (verified twice) | FY2019 later restated 1 Jan 2018 TA to 134.957; next-year comparative used per rule |
| 2018 | 210.801 (restated) | 44.097 (restated) | 20.713 (restated) | 19.118 (restated) | Original TA 235.979; FY2018 loans line for 2018 is blank in the printed statement; restated PBT differs >25%, flagged |
| 2019 | 293.052 (verified twice) | 104.018 (verified twice) | 19.569 (verified twice) | 25.133 (verified twice) | |
| 2020 | 492.020 (verified twice) | 202.081 (verified twice) | 23.241 (verified twice) | 21.337 (verified twice) | |
| 2021 | 538.869 (verified twice) | 269.270 (verified twice) | 25.081 (verified twice) | 25.850 (verified twice) | |
| 2022 | 510.144 (verified twice) | 289.356 (verified twice) | 27.087 (verified twice) | 27.269 (verified twice) | |
| 2023 | 472.585 (single source) | 221.976 (single source) | 33.750 (single source) | -26.889 (single source) | Negative OI (net trading loss 50.069); CIR -125.5 not meaningful |
| 2024, 2025 | statements missing | | | | SP, SOUT, MC filled from NGX lists (price 1.51 both years) |
| 9M2026 | missing | | | | merged into ProvidusUnity |

Market data: SP 2014-2025; SOUT 2014, 2016-2021, 2023-2025; MC 2014, 2016-2025.
Not yet extracted for Unity: NPLR, NPLV, TCAR, T1C, PENT.

## Skye (done, 7 bank-years with statements; FY2016-FY2018 market data only)
NGN bn. Group figures.
| Year | TA | TLV | OPEX | OI | Notes |
|---|---|---|---|---|---|
| 2009 (15 months) | 632.511 (single source) | 316.664 (single source) | 43.884 (verified twice) | 79.575 (verified twice) | FY2009 report is a 10-page scanned summary with only Bank balance sheet; TA/TLV from FY2010 comparative |
| 2010 | 705.859 (verified twice) | 385.584 (verified twice) | 40.096 (verified twice) | 60.749 (verified twice) | |
| 2011 | 914.265 (restated) | 486.905 (restated) | 42.315 (restated) | 71.712 (restated) | IFRS comparatives in FY2012; original NGAAP TA 927.102, loans 490.737, OPEX 44.135 |
| 2012 | 1073.828 (verified twice) | 540.380 (verified twice) | 40.214 (verified twice) | 69.845 (verified twice) | |
| 2013 | 1116.637 (verified twice) | 549.858 (verified twice) | 48.933 (restated) | 81.257 (verified twice) | abridged FY2013 group accounts; original OPEX 51.444 |
| 2014 | 1388.267 (restated) | 645.774 (restated) | 58.861 (verified twice) | 90.286 (verified twice) | original TA 1421.112, loans 651.261 |
| 2015 | 1199.397 (single source) | 704.896 (single source) | 88.049 (single source) | 85.084 (single source) | CIR 103.5 |
| 2016-2018 | statements missing | | | | SP, SOUT, MC from NGX lists |

Not yet extracted for Skye: NPLR, NPLV, TCAR, T1C, PENT.

## Jaiz (done, 11 bank-years incl. 9M2026 interim)
NGN bn. Jaiz is a non-interest bank: TLV = net customer Islamic financing assets (sum of Musharaka, Murabaha, Istisna, Ijara, Qard Hassan, Bai Mu'ajjal, Salam up to 2021; from 2022 "Financing Assets" + "Inventory Financing"). Interbank Murabaha and Sukuk excluded.
| Year | TA | TLV | OPEX | OI | Notes |
|---|---|---|---|---|---|
| 2016 | 66.054 (restated) | 32.776 (restated) | 4.535 (restated) | 4.783 (restated) | original TA 67.620 |
| 2017 | 87.313 (verified twice) | 38.515 (verified twice) | 5.403 (restated) | 6.458 (restated) | |
| 2018 | 108.462 (verified twice) | 42.692 (restated) | 6.161 (verified twice) | 6.828 (verified twice) | original TLV 40.238 (Ijara restated in FY2019) |
| 2019 | 167.273 (verified twice) | 55.620 (verified twice) | 8.551 (verified twice) | 11.807 (verified twice) | |
| 2020 | 233.596 (verified twice) | 71.620 (verified twice) | 9.731 (verified twice) | 15.825 (verified twice) | |
| 2021 | 279.276 (verified twice) | 134.055 (restated) | 12.810 (verified twice) | 20.689 (restated) | original TLV 113.288 (no Inventory Financing line); original OI 20.903 |
| 2022 | 379.819 (verified twice) | 173.579 (verified twice) | 15.859 (verified twice) | 26.381 (verified twice) | |
| 2023 | 580.131 (verified twice) | 200.114 (verified twice) | 20.764 (verified twice) | 36.137 (verified twice) | |
| 2024 | 1080.747 (verified twice) | 273.594 (verified twice) | 37.310 (verified twice) | 61.589 (verified twice) | |
| 2025 | 1287.341 (verified twice) | 308.550 (verified twice) | 43.316 (verified twice) | 75.951 (verified twice) | cross-checked to Q3 2026 comparative |
| 9M2026 | 1694.220 (interim) | 397.705 (interim) | 39.458 (interim) | 64.426 (interim) | statement of financial position read from page image |

Market: SP/MC 2017-2025 and 9M2026; SOUT 2017-2021, 2023, 2024, 9M2026 (2022 and 2025 shares lists unavailable / Jaiz not listed in the 2025 list). 2016: not in NGX lists.
Not yet extracted: NPLR, NPLV, TCAR, T1C, PENT.

## Oceanic (done, 2 bank-years)
NGN bn. Group consolidated, NGAAP. Source: scanned Wayback copies of the Oceanic accounts (OCR).
| Year | TA | TLV | OPEX | OI | CIR | Notes |
|---|---|---|---|---|---|---|
| 2009 | 901.090 (verified twice) | 387.804 (verified twice) | 98.797 (verified twice) | 121.477 (verified twice) | 81.3 | 12 months to 31 Dec 2009. FY2010 comparative loans OCR lost the leading digit (87,803,734); confirmed 387,803,734 from the FY2010 group financial summary. |
| 2010 | 978.598 (single source) | 280.271 (single source) | 68.063 (single source) | 57.899 (single source) | 117.6 | Oceanic was merged into Ecobank Nigeria in 2011, so no later report exists. |

Market: 2009-2010 blank (pre-2014). Not yet extracted: NPLR, NPLV, TCAR, T1C, PENT.

## Ecobank Nigeria (done, 3 bank-years)
NGN bn. The Ecobank Nigeria reports for 2009-2011 print only Bank statements (no group), so the bank figures are used.
| Year | TA | TLV | OPEX | OI | CIR | Notes |
|---|---|---|---|---|---|---|
| 2009 | 355.662 (verified twice) | 183.719 (verified twice) | 30.614 (verified twice) | 40.764 (verified twice) | 75.1 | The balance sheet is on the right half of p22; read from the page image. |
| 2010 | 454.239 (verified twice) | 231.108 (verified twice) | 30.521 (verified twice) | 43.008 (verified twice) | 71.0 | |
| 2011 | 1085.058 (restated) | 410.150 (restated) | 43.481 (restated) | 46.244 (restated) | 94.0 | Originals: TA 1,102.027, TLV 401.807, OPEX 43.174, OI 52.288. IFRS comparatives from the FY2012 report are used. Original PBT was -4.249 and the restated PBT is +18.023, far beyond the 25% band, so this is flagged. 2011 includes Oceanic Bank after the merger. |

Market: 2009-2011 blank (pre-2014). Not yet extracted: NPLR, NPLV, TCAR, T1C, PENT.

## Bank PHB (done, 2 bank-years; 1 with statements)
NGN bn. Group consolidated, from the abridged audited FY2009 statement.
| Year | TA | TLV | OPEX | OI | CIR | Notes |
|---|---|---|---|---|---|---|
| 2009 | 558.044 (single source) | 186.844 (single source) | 130.045 (single source) | 82.874 (single source) | 156.9 | 18 months to 31 Dec 2009. OI subtracts the associate loss of 0.413. CIR is above the panel's 130 upper filter; kept and flagged. The abridged statement prints NPL 335.597 and NPLR 70%, but only from this single source, so they are not entered under the verified-twice rule for pre-2024 ratios; they are candidates for review. |
| 2010 | missing | missing | missing | missing | | Only an NSE earnings forecast announcement (14 Sep 2010) was found. |

## Afribank, Intercontinental, Finbank, Spring (done, 8 bank-years, all missing)
- FY2009: no report found online, so every statement variable is missing.
- FY2010: only NSE unaudited interim announcements (Q2/Q3 2010) were found. These are not full-year statements, so the FY rows are recorded as missing with that reason. The announcements do carry 31 Dec 2009 comparative balance-sheet lines (loans and advances, net assets, and so on), but they do not print total assets or the income-statement split, and they are unaudited. They were not used; they could be reviewed later as a partial source.
- Rows were added for all 8 bank-years so the expansion sheets cover the whole universe.

## Step 2 status
All 78 universe bank-years across the 12 new banks now have rows in Expansion_Data / Expansion_Sources. The verified Data, Sources, Coverage and Notes sheets were checked against the pre-step-2 backup after each bank and are unchanged.

# Phase 2 continuation: ratios and amounts (NPLR, NPLV, TCAR, T1C, PENT), Diamond 2011 OI, step 3

Rule applied for ratios: pre-2024 NPLR, TCAR and T1C are entered only when verified twice or restated. Pre-2024 single-source ratios are left blank and listed as candidates in Expansion_Notes with the printed value, document, page and line. NPLV and PENT are amounts and follow the ordinary status rules, as in step 1. Existing filled cells are never overwritten. Fills are made with step2/patch.py, which only writes into blank cells.

## Diamond (done)
- 2011 OI reconciled: 93.921091 (restated). IFRS comparative in the FY2012 income statement p77: PBT (17,964,929) + OPEX 56,472,133 + impairment 55,408,691 + associate loss 5,196 = 93,921,091, which equals printed Total operating income 38,512,400 + impairment. Originally reported (FY2011 p79, NGAAP) Operating income 83,444,295; difference 12.6%, within the 25% band. CIR 60.13, OPEFF 39.87.
- NPLV (NGN bn): 2009 68.141, 2010 51.122, 2011 39.391, 2012 28.683, 2013 25.445, 2014 42.456, 2015 56.684, 2016 100.412 (all verified twice); 2017 119.976, 2018 154.819 (single source). Basis: NGAAP Substandard + Doubtful + Lost to 2011; IFRS "Individually impaired" 2012-2017; IFRS 9 Stage 3 for 2018. The FY2018 Stage 3 comparative for 2017 (281.966) is not comparable and was not used.
- TCAR: 2009 19.5, 2010 16.6, 2012 17.3, 2013 17.29, 2014 17.48, 2016 15.01 (Bank), 2017 16.74 (Bank), all verified twice; 2011 13.5 restated (original 13.9). 2015 (16.3 Group, single source) and 2018 (2.51 after IFRS 9, single source) are candidates only.
- NPLR: no new entries. Candidates: 2011 9.8% (FY2011, including technical write-off) vs 9.3% (FY2012 CEO letter); 2014 5.0%.
- T1C: not printed in any Diamond report (only Tier 1 capital amounts).
- PENT (NGN m): 2009 0, 2010 0, 2011 0 (no contraventions stated); 2012 2.765; 2013 7.995; 2014 8; 2015 76; 2016 31; 2017 30.025; 2018 274.831. All single source.

## Union (done)
- NPLR / NPLV from the Group key financial information (Total non-performing loans and advances, and its ratio to gross loans, IFRS basis from 2012). NPLR: 2009 50.06, 2010 40.42, 2012 17.36, 2013 5.86, 2014 5.03, 2015 6.67, 2016 6.91, 2017 19.78, 2018 8.74, 2019 5.84 (verified twice); 2011 14.49 restated (original 14.42). 2020 4.00 is single source, so candidate only. 2021-2022 not printed.
- NPLV (NGN bn): 2009 355.197, 2010 118.140, 2012 33.290, 2013 14.607, 2014 16.934, 2015 25.937, 2016 37.026, 2017 110.911, 2018 45.434, 2019 34.760 (verified twice); 2011 27.699 restated (original 27.361); 2020 29.445 single source. 2021-2022: only IFRS 9 gross Stage 3 (62.064, 74.070) is printed, which differs from the printed NPL total (2020: NPL 29.445 vs Stage 3 61.895), so not used.
- TCAR: 2010 -9.51, 2012 22, 2014 16.39, 2015 15.3, 2016 13.3, 2017 17.8, 2018 16.4, 2019 19.73, 2020 17.46, 2021 14.61 (verified twice); 2009 -13.30 restated (original -13.04); 2011 21 restated (original 20.79); 2013 24.80 restated (original 25). Group 2009-2013, Bank basis from 2014 as printed. 2022 14.42 single source, candidate only.
- T1C: not printed.
- PENT (NGN m): 2009 0, 2010 0, 2011 351.25, 2012 4, 2013 135, 2014 9, 2015 46, 2016 27.72, 2017 12.04, 2018 12, 2019 124.25, 2020 10, 2021 207, 2022 20 (single source).

## Unity (done for NPLV, NPLR, PENT; CAR candidates only)
- NPLV (NGN bn, IFRS impaired loans from the IFRS vs PG comparison note): 2009 59.396 (NGAAP classification, single source), 2015 109.910 (single source), 2016 211.847, 2017 0, 2018 0, 2019 0.967, 2020 0.069, 2022 0.473 (verified twice); 2021 0.014 restated (original 0.106, 86% lower, flagged); 2023 7.110 (single source). 2010-2014 not extracted (OCR / note not found).
- NPLR (IFRS NPL ratio): 2017 0.00, 2018 0.00, 2019 0.90, 2020 0.03, 2022 0.16 (verified twice); 2021 0.01 restated (original 0.04). Candidates: 2016 56% (IFRS; the FY2016 report prints only the PG ratio 97%), 2023 1.97%.
- TCAR: not entered. Printed Unity CAR figures conflict between highlights, regulatory capital notes and going-concern notes. Candidates recorded: 2017 -198.07/-198.37, 2018 -198.18/-198.40, 2019 -200.88, 2020 -101.47, 2021 -86.18, 2022 -86.55/-89.69, 2023 -76.14/-63.93.
- T1C: not entered. The FY2017/FY2018 ICAAP pages print "Tier 1 Risk Based Capital" equal to the CAR; not reviewed.
- PENT (NGN m): 2009 0, 2010 0, 2012 8.513, 2013 24.799, 2014 7.25, 2015 6.995, 2016 20.075, 2017 18.588, 2018 7, 2019 18, 2020 35, 2021 17, 2022 0, 2023 9. 2011 not extracted.

## Jaiz (done for TCAR and PENT; NPLV 2016-2017 only)
- NPLV (NGN bn, Investment Classification (IFRS) non-performing total): 2016 0.263 (single source), 2017 3.349 (verified twice; FY2018 note headed 2017). 2018-2025 not found (classification note no longer printed; IFRS 9 stage analyses not yet reviewed).
- NPLR: not printed.
- TCAR: 2018 21.13, 2019 16.44, 2020 20.02 (verified twice); 2021 23.66 restated (original 22.91); 2022 18.81 restated (original 19.50); 2023 17.96, 2024 23.87 (verified twice); 2025 26.89 (single source, 2025). 2017 27.00 single source, candidate only. 2016 not printed. FY2025 p6 highlights prints 2024 CAR 29.78%, conflicting with the 23.87 in the FY2024 and FY2025 regulatory notes; flagged in Sources.
- T1C: not printed.
- PENT (NGN m): 2016 22.175, 2017 8.05, 2018 0, 2019 34, 2020 0, 2022 11.25 (verified twice); 2021 0, 2024 45, 2025 495 (single source); 2023 3.85 restated (original 3.725; SEC amount 1.125m vs 1.25m).

## Skye (done for what the available documents print; FY2009 annual report OCR unreadable, FY2016-2018 no statements)
- NPLV (NGN bn, Group): 2009 69.345, 2010 49.729 (NGAAP classification sum in FY2010 p13, matched by the 2010 abridged key financial information), 2011 32.813 (2011 and 2012 abridged), all verified twice; 2012 17.262 restated (original 28.066 in the 2012 abridged, 38.5% lower, flagged); 2013 18.002 single source. 2014-2018 not found.
- NPLR (Group, total non-performing loans to total loans): 2010 12, 2011 6.39, 2013 3.14 (verified twice; 2013 cross-checked to the FY2014 chairman statement 3.1%); 2012 3.05 restated (original 4.95). Candidates: 2009 20%, 2014 4.9% (chairman statement).
- TCAR (Group): 2010 16.99 restated (original 20.81); 2011 16.55 restated (original 16.05). Candidates: 2009 16.83%, 2012 16.89%, 2014 17% and 2015 12% (FY2015 p72, rounded).
- T1C candidates: 2014 14%, 2015 9% (FY2015 p72, rounded).
- PENT (NGN m): 2010 0, 2011 0 (no contravention, verified twice); 2012 139 (CBN penalties line, single source); 2013 6, 2014 330 (verified twice); 2015 4,065 (single source). 2009 not extracted.

## Oceanic (done)
- NPLV (NGN bn, Group, classification sum): 2009 634.047 (verified twice), 2010 161.777 (single source; after AMCON purchase of N553bn NPLs).
- NPLR (Group): 2009 71.56 (verified twice; FY2009 prints 71.6). 2010 40.74 single source, candidate only.
- TCAR: not entered. Candidates: 2009 15% (FY2009 p59; sign doubtful because regulatory capital is negative) vs 33% (FY2010 comparative); 2010 46% single source.
- PENT (NGN m): 2009 15.29 (sum of listed penalties), 2010 2.4; single source.

## Ecobank Nigeria (done)
- NPLV (NGN bn, Bank): 2009 89.620, 2010 64.539 (classification sum, verified twice); 2011 24.889 restated (IFRS individually impaired comparative in FY2012; original NGAAP sum 24.818).
- NPLR: not printed.
- TCAR: 2009 24, 2010 23 (verified twice); 2011 12 restated (original 11).
- PENT (NGN m): 2009 0, 2010 0 (no contravention, single source); 2011 4 (verified twice).

## Bank PHB (done)
- NPLV 2009 335.597 (Group, single source). NPLR 2009 70% single source, candidate only. CAR, T1C, PENT not printed.
- Afribank, Intercontinental, Finbank, Spring: no statements, nothing to extract.

## Step 3 (started): NDIC annual reports and CBN publications
- NDIC annual reports downloaded (copies from the Internet Archive, because ndic.gov.ng returned an HTML page instead of the PDF for the older uploads): 2010, 2013, 2014, 2015, 2020 (two versions), 2021, 2022, 2023 (financial statements only), 2024, 2025, plus the 2012 highlights and 2018 executive summary. Saved in /workspace/kurohana-data/step3/.
- Checked for pages that list several banks together with NPL or CAR figures. The bank-level tables found are shareholders' funds and ownership structure (for example NDIC 2020 Table 12.3, Bank Shareholders' Funds). Asset quality and capital adequacy tables are industry totals. No bank-level NPL or CAR figures were found in these NDIC reports, so nothing was added.
- NDIC 2016, 2017, 2018 and 2019 downloads were truncated at 1 MB and not checked. NDIC 2009, 2011 and 2012 full reports were not found.
- CBN: the December 2025 Financial Stability Report (122 pages) names no individual banks. Older FSRs and banking supervision reports not yet checked; the Internet Archive CDX search returned 503 (temporarily offline) and the guessed CBN document index pages returned 404.
- No values were added to Data or Expansion_Data in step 3.

## Where to pick up
- Unity gaps: NPLV 2010-2014, PENT 2011, Tier 1 figures on the FY2017/FY2018 ICAAP pages.
- Jaiz NPLV 2018-2025 (review IFRS 9 stage analyses for a comparable NPL measure); Jaiz 2024 CAR conflict (FY2025 p6 highlights 29.78% vs 23.87%).
- Step 3: retry the truncated NDIC reports; find older CBN FSRs and banking supervision reports.

## Unity gaps (follow-up)
- NPLV 2010 19.630 and 2011 7.077 (NGN bn, Group, NGAAP classification Substandard + Doubtful + Lost), verified twice: FY2011 loans note p113 (read from the page image, OCR garbled) and the 2011 abridged statement key financial information (2010 classification sum 19,624,886 vs printed 19,630,442, 0.03% apart).
- NPLV 2012 6.941 (single source), 2013 49.905 (verified twice), 2014 44.045 (single source): gross individually impaired loans from the industry analysis of individually assessed loans. This is narrower than the later "Impaired Loans (IFRS)" series (2015 onwards), and the 2014 abridged statement prints broader totals (2013 57.575, 2014 46.789). Flagged in Sources as not strictly comparable.
- NPLR candidates added: 2010 14.73%, 2011 5.39% (2011 abridged statement, single source).
- PENT 2011 0: auditors' report p93 says the bank did not contravene BOFIA or CBN circulars in 2011 (single source).
- Unity Tier 1 figures on the FY2017/FY2018 ICAAP pages still not reviewed.

## Step 3 continued
- NDIC 2017 annual report retrieved in full from the Internet Archive: bank-level table is shareholders' funds (Table 12.3), no bank-level NPL/CAR. NDIC 2016, 2018 and 2019 files are still truncated at 1 MB in the archive.
- CBN: publication list from the CBN publications API. Downloaded Financial Stability Reports (June 2010 to December 2025, most editions), Banking Supervision Annual Reports (2007, 2008, 2015-2019, consolidated 2009-2014) and CBN annual reports (2007, 2008, 2011, 2014, 2015, 2018, 2019), saved in /workspace/kurohana-data/step3/cbn/. Searched for pages naming four or more banks together with NPL or CAR. None found; bank names appear only in licensing or ownership text. Nothing added to Data or Expansion_Data.
- Unity T1C: the ICAAP "Tier 1 Risk Based Capital Ratio" equals the CAR on the same page: 2017 -198.37%, 2018 -198.18% (FY2019 comparative -198%), 2019 -200.88%. Recorded as candidates in Expansion_Notes, not entered, consistent with leaving Unity CAR blank.
- Jaiz NPLV 2018 onwards: the IFRS 9 stage tables print gross Stage 3 exposures, a different measure from the earlier classification-based non-performing total, so not used.
