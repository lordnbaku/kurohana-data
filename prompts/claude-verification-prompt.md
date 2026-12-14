# Claude verification prompt for the bank panel

Open Claude Code in the root of this repo and paste the prompt below. It works best in Claude Code, because it needs to open the report links and read the PDFs. In the web chat, upload the xlsx and start with the single-source cells.

```
You are auditing a bank panel dataset. Accuracy is the only goal. Never guess, estimate or fill in a value from memory.

FILE: panel/verified_panel_2009_2026.xlsx in this repo. Sheets: Data (one row per bank-year), Sources (one row per bank/year/variable with source URL, document, page, the line as printed, cross-check status and reason for blanks), Notes (definitions and formulas).

SCOPE: 10 Nigerian banks (Zenith, GTCO, Access, UBA, First HoldCo/FBN Holdings, Fidelity, Stanbic IBTC, FCMB, Sterling, Wema), 2009-2026. 2026 = 9 months to 30 Sep 2026, unaudited. All figures are group consolidated; loans are net loans to customers.

DEFINITIONS (check every row follows them):
- CIR = 100 x operating expenses / operating income
- Operating income = profit before tax + operating expenses + net impairment charge - share of associates' profit
- Operating expenses = the income statement's total opex line, or the sum of personnel, depreciation, amortisation, rent/lease, G&A, other opex and NDIC/AMCON levies (exclude impairment, interest, fees, tax)
- OPEFF = 100 - CIR
- Market cap = share price x shares outstanding at year end
- LnGDPPC = natural log of World Bank GDP per capita (current US$)

TASKS:
1. Internal checks (all rows): recompute CIR, OPEFF, market cap and LnGDPPC from the stored inputs and flag any mismatch over 0.1. Flag impossible values (ratios outside 0-100, negative assets), year-on-year jumps over 50% in total assets or loans, and unit errors (thousands vs millions vs billions of naira).
2. Source verification: for EVERY cell marked "single source", and a random sample of at least 25% of the cells marked "verified twice" or "restated" (stratified so every bank and every year band 2009-13, 2014-19, 2020-23, 2024-26 is covered), open the cited source URL, go to the cited page, and confirm the figure as printed matches the value in Data. Where the link is dead, find the same report on the bank's investor-relations site, ngxgroup.com, africanfinancials.com or the Wayback Machine.
3. Blanks: for a sample of blank cells, check whether the value is actually available in the bank's annual report. If you find it, record it as a proposed fill with URL, page and exact quote. Do not write it into Data.
4. Basis checks: confirm group vs bank and net vs gross loans are consistent. Flag any row where the source is on a different basis.

OUTPUT: a new workbook audit_results.xlsx with:
- Checked: bank, year, variable, value in Data, value found, source URL, page, exact quote, verdict (match / mismatch / could not verify), note
- Proposed_fills: blank cells you found verified values for
- Formula_errors: rows failing task 1
- Summary: counts by verdict, by variable and by year band, plus the overall error rate
Do not modify the original file. If a value cannot be verified, say "could not verify". Never mark something a match without opening the source. At the end, give me a short plain-English summary: how many cells you checked, the error rate, the worst problems and what to fix.
```
