# NPLR basis audit (21 Dec 2026). Nothing in the repo or xlsx was modified.
Scripts and notes: /workspace/hoppi-npl-basis/. Text sources: /workspace/kurohana-data/v2/txt/<bank>_<FY>_*.txt and /workspace/kurohana-data/txt/ (page = form-feed page of the text extract).

## Counts (195 populated NPLR rows)
- 46 explicit Stage 3 / IAS 39 computed in Sources (Zenith 12, Union 8, Jaiz 7, Diamond 5, First 4, Unity 4, Ecobank NG 2, UBA 2017, Stanbic 2015, Fidelity 9M26, Wema 9M26)
- 149 headline-sourced: 34 (a) confirmed equal, 27 (b) differ, 8 source line is itself IFRS-labelled (Unity 2017-22, Diamond 2012-13), 80 (c) not confirmed

## (b) rows that differ (Data value -> recomputed Stage 3 or IAS 39 gross / gross loans, customers, Group)
UBA 2020 4.7 -> 4.83 (128,801/2,666,322; uba_2020_c0 p61)
UBA 2021 3.6 -> 3.75 (104,108/2,777,083; uba_2021_c0 p60)
UBA 2022 2.95 -> 3.39 (109,164/3,219,715; uba_2022_c1 p67; FY2023 restated comparative 3.50 = 109,164/3,115,337, uba_2023_c0 p75)
UBA 2023 5.85 -> 6.19 (338,826/5,470,264; uba_2023_c0 p75)
UBA 2024 5.58 -> 6.02 (437,626/7,275,343; uba_2024_c1 p75)
UBA 2025 7.67 -> 8.12 (615,394/7,576,477; uba_fy25_ar.txt p134 credit-quality table, p193 note 26)
UBA 2012 1.9 -> 1.99 (IAS39 individually impaired 13,439/674,726; uba_2013_c0 p107 comparative); UBA 2014 1.55 -> 1.62 (17,711/1,095,369; uba_2015_c0 p103 comparative)
Access 2021 4.00 -> 4.21 (181,541/4,311,263; access_2022_c0 p267); 2022 3.15 -> 3.40 (176,821/5,199,749; access_2023_c1 p274); 2023 2.78 -> 3.08 (251,981/8,194,212; access_2023_c1 p272); 2024 2.76 -> 2.96 (347,953/11,766,092; access_2025_c0 p236); 2025 2.68 -> 3.04 (416,324/13,682,871; access_2025_c0 p234). Access prints Stage 3 / gross risk assets, not gross loans.
First (FBNH retail+corporate Stage 3 / gross): 2019 9.9 -> 10.20 (197,002/1,931,321; first_2019_n0 p74); 2020 7.7 -> 8.39 (192,288/2,291,545; first_2020_n0 p80); 2021 6.1 -> 6.72 (201,742/3,004,177; first_2021_n0 p81); 2022 4.3 -> 4.71 (184,932/3,929,209; first_2022_n0 p74); 2023 4.7 -> 4.85 (321,916/6,633,833; first_2023_c1 p176-177); 2025 12.0 -> 12.23 (1,128,784/9,228,797; first_2025_n1 p101)
Sterling 2024 5.00 -> 5.40 (corp 27,786/1,040,348 p229 + indiv 33,794/101,096 p231 = 61,580/1,141,444; sterling_2024_c0)
Stanbic 2019 3.77 -> 3.88 (21,594/556,383; stanbic_2019_c0 p51); 2018 4.00 -> 3.86 (17,714/458,946; stanbic_2019_c0 p53); 2022 2.38 -> 2.30 (28,585/1,240,395; stanbic_2023_c0 p154). Stanbic's 2019-2023 headline is labelled "Non-performing loan ratio (Regulatory)".
Wema 2024 3.86 -> 5.25 (Stage 3 64,992,773/1,237,023,252; wema_2025_c0 p142 comparative)
GTCO 2014 3.15 -> 2.97 (IAS39 individually impaired 38,982,312/1,311,996,999; gtco_2014_c0 p139); 2015 3.21 -> 2.97 (41,638,700/1,403,326,350; gtco_2015_c0 p128); 2016 3.66 -> 3.61 (60,397,669/1,670,732,510; gtco_2016_n0 p137). Data numerators 41,309 / 45,061 / 61,196 = individually impaired + past-due-but-not-impaired.

## (a) confirmed equal
FCMB 2018-24 (Stage 3 = "NPL" column, concentration table); GTCO 2017-2025; UBA 2013, 2015, 2018 (6.45 vs 6.4), 2019 (5.31 vs 5.3); Sterling 2019-23, 2025; Stanbic 2020, 2021, 2023, 2024, 2025, 9M26; First 2024; Wema 2025.
## (c) not confirmed
GTCO 2009-13, 2026; Access 2009-20 (2018-20 tables look Bank-level: Stage 3 / gross 2.57 / 6.23 / 4.79, not used), 2026; UBA 2009-11, 2016, 2026; First 2012-13; Fidelity 2009-2025 (Stage 3 tables split corporate/individual, could not be matched to the headline); Stanbic 2009, 2016-17; FCMB 2013-17, 2025-26; Sterling 2009-18 (2018 approx 6.1 vs 8.69, individuals table partial), 2026; Wema 2011-12, 2014-23 (2019-23 headline = sector "NPL" table prepared "in accordance with CBN prudential guidelines"; Stage 3 gross not found); Skye 2010-13; Oceanic 2009 (NGAAP).

