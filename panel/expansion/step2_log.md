# Phase 2, step 2: new bank-years for the 12 new banks

Started 15 Dec 2026. Step 1 (NPL gaps in the existing 10-bank panel) was finished earlier today.

## Where the new rows go
New bank-years are written to separate sheets in `panel/verified_panel_2009_2026.xlsx`: **Expansion_Data**, **Expansion_Sources** and **Expansion_Notes**. They use the same column layout as Data and Sources. The verified Data, Sources, Coverage and Notes sheets are not modified; this is checked after every bank against a backup taken before step 2 (`panel_before_step2.xlsx`, kept outside the repo).

## Method
Same as the verified panel: group consolidated figures; TLV = net loans and advances to customers; OPEX as printed (total operating expenses, excluding impairment); OI = PBT + OPEX + net impairment charge - share of profit of associates; CIR = 100 x OPEX / OI; OPEFF = 100 - CIR. Status rules as in the panel Notes. Market data from the NGX lists for 2014 onwards. GDPPC copied from the verified panel.
Build script: `/workspace/kurohana-data/step2/exp.py` (outside the repo), with one JSON spec per bank.

## OCR
- Union FY2012 (`af_ng-ubn-2012-ar-00.pdf`): OCR done with `ocrmypdf --skip-text --output-type pdf`. Output: `/workspace/kurohana-data/expansion/ocr_expansion/union/af_ng-ubn-2012-ar-00.pdf/.txt`.
- Unity FY2014 (`af_ng-unityb-2014-ar-00.pdf`): OCR done the same way. Output in `ocr_expansion/unity/`.
- Unity FY2013 (`af_ng-unityb-2013-ar-00.pdf`): OCR output already existed from 14 Dec (`ocr_expansion/unity/af_ng-unityb-2013-ar-00.txt`, 807 KB), so it was not re-run.
- Diamond statement pages that are images (FY2014 p28, FY2015 p26, FY2017 p30, FY2018 p29) were rendered and OCR'd or read as images.

## Progress
| Bank | Bank-years in universe | Done | Notes |
|---|---|---|---|
| diamond | 10 (FY2009-FY2018) | 10 | done |
| skye | 10 | | not started |
| union | 14 | | not started |
| unity | 18 | | not started |
| jaiz | 11 | | not started |
| oceanic | 2 | | not started |
| bankphb | 2 | | not started |
| afribank | 2 | | not started |
| intercontinental | 2 | | not started |
| finbank | 2 | | not started |
| spring | 2 | | not started |
| ecobankng | 3 | | not started |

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
