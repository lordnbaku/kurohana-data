# Panel expansion, phase 1: universe and document inventory

Phase 1 of adding every Nigerian deposit money bank (DMB), or its listed holding company, that was listed on the NSE/NGX at any time in 2009-2026, including banks that later failed, were nationalised or merged. The point is to avoid survivorship bias. No financial variables have been extracted yet, and `panel/verified_panel_2009_2026.xlsx` has not been modified.

## Files
- `universe.xlsx`
  - **Universe**: one row per listed bank or edge case, with legal names over time, tickers, listing and delisting facts, the delisting reason, the successor, the licence type, the include/exclude recommendation and a source.
  - **Inventory**: one row per new bank-year (FY2009-FY2025 plus 9M2026, only for years the bank was listed). It gives the status, the local file under `/workspace/kurohana-data/pdfs_expansion/<bank_id>/`, the source URL, page counts, whether the text came from the PDF or from OCR, whether OCR is needed, whether NPL terms appear in the text, and notes.
  - **Edge_cases**: ETI, Jaiz, Abbey, holdco switches, Unity, Skye, Union, the 2011 exits, fiscal year-end changes, unlisted DMBs and non-DMB listed institutions.
- PDFs are kept out of git (`.gitignore` has `*.pdf`). They are stored on the box in `/workspace/kurohana-data/pdfs_expansion/`.
- Build scripts and working data are in `/workspace/kurohana-data/expansion/` (`build/build_xlsx.py`, `build/universe_data.py`, `build/inventory_spec.py`).

## Universe decision
| group | banks |
|---|---|
| Existing panel (10) | Zenith, GTCO, Access, UBA, First HoldCo, Fidelity, Stanbic IBTC, FCMB, Sterling, Wema |
| New, include (12) | Diamond (delisted 1 Apr 2019, merged with Access), Skye (delisted 21 Aug 2019, regulatory, after the licence was revoked), Union (voluntarily delisted 27 Nov 2023), Unity (merged with Providus; delisting date not confirmed), Jaiz (non-interest; listed 9 Feb 2017), Afribank, Bank PHB, Spring (all nationalised 2011), Intercontinental (merged with Access, 2011), Oceanic (merged with Ecobank/ETI, 2011), Finbank (merged with FCMB, 2011), Ecobank Nigeria (absorbed by ETI, 2011) |
| Edge, exclude | ETI (pan-African holding company, HQ Lomé), Abbey (a mortgage bank until CBN approved its conversion in June 2026) |

Holdco switches (Stanbic IBTC Holdings, FBN Holdings, FCMB Group, GTCO, Access Holdings, Sterling Financial Holdings) are treated as continuations of the same listed bank.

## Inventory status definitions
- **found**: an audited annual report or full audited financial statements is available online and downloaded.
- **abridged/summary only**: only a one-page or short audited summary or abridged statement was found.
- **interim only**: only unaudited interim (for example NSE Q2/Q3 2010) announcements were found.
- **missing**: nothing suitable found online.

Inventory counts for the 78 new bank-years:

| band | found | abridged | interim only | missing | total |
|---|---|---|---|---|---|
| 2009-13 | 24 | 2 | 5 | 4 | 35 |
| 2014-19 | 23 | 0 | 0 | 3 | 26 |
| 2020-23 | 11 | 0 | 0 | 0 | 11 |
| 2024-26 | 2 | 0 | 1 | 3 | 6 |
| all | 60 | 2 | 6 | 10 | 78 |

Main gaps:
- Skye FY2016-FY2018: no statements found. Skye filed repeated late-filing notices.
- Unity FY2024, FY2025 and 9M2026: no standalone statements found. The africanfinancials "unity 2025 ar" is Providus Bank Ltd FY2025.
- Afribank, Intercontinental, Finbank and Spring, FY2009-FY2010: only NSE one-page interim announcements for 2010.
- Bank PHB: only the FY2009 abridged statement and a 2010 earnings forecast.
- Jaiz 9M2026: unaudited Q3 only.

## OCR
- tesseract 5.5.0 and ocrmypdf 16.7.0 are installed.
- Command: `ocrmypdf --skip-text --quiet in.pdf out.pdf`. Some files fail PDF/A conversion; add `--output-type pdf`.
- OCR output is in `/workspace/kurohana-data/expansion/ocr_expansion/<bank>/`.
- Many of the new banks' FY2009-FY2014 reports are scanned. The Inventory `ocr` column flags them.
- Some PDFs that look like text overall have image-only statement pages. Union FY2012 has 114 of 153 pages with almost no text, and Unity FY2014 has 110 of 193. Neither has been OCRed yet.
- OCR status at commit time: OCR text exists for the scanned Diamond, Oceanic, Skye (2009/2011/2014), Union (2009-2011, 2013, 2014) and Unity (2010, 2011) reports. A background batch is still working through the remaining Unity files. The Inventory `ocr` column records whether OCR text was available when the workbook was built.
- Existing panel: the 56 audit cells marked "could not verify (image-based PDF)" come from 17 source PDFs. Those PDFs are mostly text; only the cited pages are images. The cited pages were OCRed to `/workspace/kurohana-data/expansion/ocr_audit/`. 40 of the 56 cells have their printed figures in the OCR text. The other cells are computed ratios (CIR/OPEFF) whose input pages are now readable, or sterling 2025 PENT, whose text is on p258.
- Seven image-only local files from the existing panel were also OCRed, to `/workspace/kurohana-data/expansion/ocr_existing/`. FBN Holdings FY2015 and FY2016 contain NPL terms.

## Feasibility (quick estimate)
Of the 78 new bank-years, about 60 have full audited reports and 2 have abridged statements, so roughly 60-62 cells are realistically fillable for balance-sheet and income variables. The NPL ratio depends on the notes. Most full reports that have readable text mention NPL or impairment terms, but older Nigerian-GAAP reports and scanned reports need OCR and manual checking. The 2011-exit banks (Afribank, Intercontinental, Finbank, Spring, Bank PHB) are unlikely to be fillable from online sources beyond headline figures. Skye FY2009 is a 10-page document with the directors' report, balance sheet and five-year summary, but no NPL wording was found in its OCR text.

## Caveats
- The NGX delisted-companies list gives only the year 2011 for the seven 2011 exits. Exact dates were not found and have not been invented.
- Fiscal year-ends changed during the window: Diamond (April to December), Skye (September to December), Union (March to December; FY2009 is 9 months to 31 Dec 2009) and Bank PHB (June to December). Rows are labelled by the calendar year of the fiscal year-end.
- Some africanfinancials `-ab-` files are actually full audited statements (for example Diamond 2011/2012/2014/2015, Union 2014, Unity 2017). Status was judged by content.
