# Merge and decisions log (15 Dec 2026)

Seun's decisions (15 Dec 2026): merge the expansion sheets; switch Unity 2012-2014 NPL to the broader abridged totals; keep Jaiz 2024 CAR at 23.87%; use the verifiable report for Sterling 2024 NPLR.

Backup before any change: /workspace/kurohana-data/merge/panel_before_merge.xlsx (outside the repo).

## 1. Merge
- Expansion_Data (78 bank-years, 12 banks) appended to Data: 258 bank-years, 22 banks.
- Expansion_Sources (1,248 rows) appended to Sources: 4,128 rows.
- Expansion_Notes appended to Notes. "Why separate sheets" relabelled "Expansion sheets (merged 15 Dec 2026)".
- New column Source_sheet at the end of Data (AK) and Sources (Q): verified / expansion.
- Expansion_Data, Expansion_Sources, Expansion_Notes removed.
- Coverage rebuilt for the merged panel: status table, filled share by year band, filled cells by bank (denominator = 14 bank-specific variables x bank-years present).

## 2. Unity 2012-2014 NPLV: not switched
- Unity 2015 onwards uses "Impaired Loans (IFRS)" = gross individually impaired loans (FY2015 note 19d: 109,910,445 for 2015; 44,045,259 for 2014).
- The FY2015 abridged statement "Total non-performing loans" is 241,317,690 for 2015 = "Non performing Loans (PG)" 241,317,690 (FY2016 p90), and 129,242,620 for 2014 (48.56%).
- The FY2014 abridged "Total impaired loans and advances" 46,788,857 (2014) equals the 2014 loan impairment allowance; 2013 comparative 57,575,204 (allowance 30,405,386).
- No broader 2012 total found (FY2012 abridged statement has no key financial information).
- Left unchanged: 2012 6.941090, 2013 49.905289, 2014 44.045252. NPLR 2012-2014 still blank. Logged in Notes.

## 3. Jaiz 2024 TCAR
- Kept 23.87%. Sources note records Seun's confirmation.

## 4. Sterling 2024 NPLR
- 5.4 -> 5.00. Source: Sterling Financial Holdings Company Plc Annual Report & Financial Statements 2024, PDF p34, Performance Review: "the Group's non-performing loan (NPL) ratio stood at 5.00%".
- Previous 5.40% recorded as cross-check (FY2025 AR p28 comparative). Status single source.

## Diff against backup
- Original Data area: 1 changed cell, G161 (Sterling 2024 NPLR) 5.4 -> 5. Plus new column AK.
- Original Sources area: 10 changed cells, row 2552 (Sterling 2024 NPLR citation). Plus new column Q.
- Appended expansion rows identical to Expansion_Data / Expansion_Sources, except the Jaiz 2024 TCAR Sources note (confirmation sentence added).
- Existing Notes rows unchanged; new rows appended. Coverage rewritten.

## 15 Dec 2026: Unity NPL basis
Seun confirmed Unity stays on IFRS impaired-loan (Stage 3) basis for all years, consistent with the panel definition. PG basis not used.
