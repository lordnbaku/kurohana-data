# Rating-agency check for blank NPLR bank-years

Run date: 21 Dec 2026 (Europe/London). Panel read: `panel/verified_panel_2009_2026.xlsx`, `Data` and `Notes` sheets. **The panel was not modified.**

## 1. Summary

| Item | Count |
|---|---|
| Blank `NPLR (%)` bank-years checked (2026 interim rows excluded: First, Unity, Jaiz) | **60** across 18 banks |
| ...of which already have a candidate NPLR in Notes | 21 (marked (c) in section 2) |
| Blank bank-years with a bank-level rating-agency figure found | **3** (Zenith 2009, Zenith 2010, Union 2022) |
| ...IFRS-compatible (IAS 39 impaired / IFRS 9 Stage 3) | **1** (Union 2022, GCR, Stage 3 7.4%) |
| ...CBN-prudential or unspecified basis | **2** figures on a non-IFRS or unspecified basis (Zenith 2009, 2010), plus Union 2022's 4.0% "NPL ratio", which is the bank-reported prudential-type ratio |
| Corroboration of an existing candidate (not a new ratio) | 1 (Jaiz 2019 NPLV, GCR) |
| Blank bank-years with no usable public agency figure | 57 |

Two of the 60 are non-calendar first periods (Skye 2009, 15 months; Union 2009, 9 months). They are counted as blanks.

Agusto reports are paywalled. No bank-level Agusto ratio was found in public press releases. Local files: the only rating item under `/workspace/kurohana-data/` is `expansion/facts/gcr_ubn.html`, which contains no NPL figure. Fitch and GCR bank-level text is mostly available only from 2013 onward, and most blank years are 2009-2013.

## 2. Blank NPLR bank-years by bank (60)

Candidates already in Notes are marked (c).

| Bank | Blank years |
|---|---|
| Zenith | 2009, 2010, 2011, 2012, 2013 (c: 2.42 computed), 2023 (c: 4.40 restated / 3.93 as reported) |
| First HoldCo | 2009, 2010, 2011, 2014 (c: 2.92) |
| Fidelity | 2010 (c: 22.63) |
| Stanbic IBTC | 2010, 2011, 2012, 2013, 2014 (c: 4.34) |
| FCMB | 2009, 2010, 2011, 2012 |
| Wema | 2009, 2010, 2013 |
| Diamond | 2011 (c: 9.8 / 9.3), 2017 (c: 14.73), 2018 (c: 34.20) |
| Unity | 2009, 2012, 2014, 2015, 2023 (c: 1.97 IFRS), 2024, 2025 |
| Skye | 2009 (c: 20), 2014 (c: 4.9 / 4.99), 2015 (c: 14.14), 2016, 2017, 2018 |
| Union | 2009 (c: 50.06 old printed), 2010 (c: 40.42), 2011 (c: 14.49), 2012 (c: 17.36), 2013 (c: 5.86), 2022 (c: 4.02 printed; 7.40 Stage 3) |
| Jaiz | 2016, 2018, 2019 (c: 7.22) |
| Ecobank NG | 2011 |
| Oceanic | 2010 (c: 40.74) |
| Bank PHB | 2009 (c: 70), 2010 |
| Afribank | 2009, 2010 |
| Intercontinental | 2009, 2010 |
| Finbank | 2009, 2010 |
| Spring | 2009, 2010 |

## 3. Verified rating-agency figures for blank bank-years

| Bank | Year | NPLR % | Agency | Basis | Quote | URL |
|---|---|---|---|---|---|---|
| Zenith | 2009 | 6.4 (NPLs NGN48.4bn) | Fitch, rating action commentary, 1 Oct 2010 | **Unspecified** (bank-reported "NPL ratio", pre-IFRS NGAAP; Fitch does not say which classification) | "Zenith's asset quality indicators deteriorated significantly during FY09, primarily on the back of defaulted capital market exposures resulting in an NPL ratio of 6.4% (FYE08: 2%)." | https://www.fitchratings.com/research/banks/fitch-affirms-nigeria-zenith-bank-plc-b-outlook-stable-01-10-2010 |
| Zenith | 2009 | 6.4 (same figure, second Fitch document) | Fitch full rating report, 9 Sep 2011 | Unspecified | "Zenith reported an NPL ratio of 5.7% at FYE10 (FYE09: 6.4%)." "the absolute level of Zenith's NPLs decreased to NGN44.3bn at FYE10 from NGN48.4bn at FYE09." | Fitch page (summary only): https://www.fitchratings.com/research/banks/zenith-bank-plc-09-09-2011-1 . Full text (excerpt via search; direct fetch of the PDF returned an HTML error page): https://www.zenithbank.com/media/q00flr0l/fitchratings_2011_zenith_rating_full_report.pdf |
| Zenith | 2010 | 5.7 (NPLs NGN44.3bn) | Fitch full rating report, 9 Sep 2011 | Unspecified (same wording as above; coverage ratio 74% = NGN32.8bn reserves / NGN44.3bn) | "Zenith reported an NPL ratio of 5.7% at FYE10 (FYE09: 6.4%)." | same PDF as above |
| Union | 2022 | 7.4 (Stage 3) | GCR, rating-watch note reported 26 Sep 2023 | **IFRS-compatible (IFRS 9 Stage 3)**. Matches the Notes candidate 74,070 / 1,000,903 = 7.40% exactly, and GCR's prior-year 6.9% matches Data 2021 (6.9, verified twice). GCR's text says "from 6.9% in 2022", which looks like a typo for 2021. | "the bank's stage 3 loans – watchlist and impaired – as a percentage of gross loans rose to 7.4% from 6.9% in 2022" | https://time.com.ng/2023/09/26/gcr-puts-union-bank-of-nigeria-on-rating-watch-evolving/ (press report of GCR's note; GCR's own announcement not located) |
| Union | 2022 | 4.0 (NPL ratio) | GCR, same note | **CBN prudential-type / bank-reported** (matches the directors'-report 4.02% candidate; 2021 comparative 4.3% matches the old printed 4.3) | "UBN's asset quality metrics remained largely stable year on year, with a non-performing loans (NPL) ratio of 4%, a decline from 4.3% reported in 2021" | same URL |

Corroboration only (not a new ratio):

| Bank | Year | Item | Agency | Quote | URL |
|---|---|---|---|---|---|
| Jaiz | 2019 | Stage 3 non-performing financing NGN4.8bn (supports the Stage 3 table value 4,814,509; the Notes candidate 4.894746 adds 80,237 of other financing assets, which would round to 4.9) | GCR, reported 10 Jan 2022 | "stage 3 non-performing financing increased to N8.6 billion in 2020 from N4. 8 billion in 2019, translating to non-performing financing and investing ratio of 11.1% at the end of the financial year 2020." | https://ntm.ng/2022/01/10/jaiz-bank-gets-ratings-upgrade-on-improved-capitalisation/ |

## 4. Figures seen but NOT usable for blank bank-years (do not enter)

| Bank | Figure | Agency / date | Why not usable | URL |
|---|---|---|---|---|
| First (FBN) | NPL ratio 8.1% at end-Sep 2009; "FYE09: 4.7%" | Fitch, 23 Nov 2009 | The release pre-dates 31 Dec 2009, so "FYE09" cannot be Dec 2009 (probably a March year-end). Period mismatch. The 4.7% is not First 2009. | https://www.fitchratings.com/research/banks/fitch-downgrades-first-bank-of-nigeria-individual-rating-to-d-e-23-11-2009 |
| Union, Intercontinental, Oceanic (and two others) | "non-performing loans ranging from 19% to 48% of total loans" | Fitch, 19 Aug 2009 | A range across five banks from the CBN special exam. It is not bank-specific and not year-end. | https://www.fitchratings.com/research/banks/fitch-downgrades-individual-ratings-of-intercontinental-oceanic-union-bank-to-f-19-08-2009 |
| Diamond | impaired loans 9.6% of gross loans at end-9M17 (IFRS/IAS 39 as reported); about 20% impaired under prudential rules | Fitch via Business Post, Feb 2018 | Interim date, not FY2017. Also does not match the Notes FY2017 candidate (14.73% individually impaired), so it is not corroboration. | https://businesspost.ng/banking/fitch-affirms-diamond-bank-b-negative-outlook/ |
| Diamond | Stage 3 incl. past-due-not-impaired 37% of gross loans at end-1H18; IAS 39 impaired 13% at end-1H18 | Fitch, 7 Dec 2018 | Interim (H1 2018), and the 37% includes past-due-not-impaired. Not FY2018 and not the same measure as the 34.20% candidate. | https://www.fitchratings.com/research/banks/fitch-downgrades-diamond-bank-to-ccc-07-12-2018 |
| Zenith | NPL ratios 3.2% at end-H111; 6.6% at end-H110 | Fitch, 1 Oct 2010 and 9 Sep 2011 | Interim. | (Zenith URLs above) |
| Stanbic | NPL ratio 7.2% at end-Q111 | Fitch, 28 Jun 2011 | Interim. | https://www.fitchratings.com/research/banks/fitch-affirms-stanbic-ibtc-bank-at-aaa-nga-28-06-2011 |
| Skye | no audited statements published since 2015 | Fitch, 9 Oct 2018 | Supports leaving Skye 2016-2018 blank. | https://www.fitchratings.com/site/pr/10047734 |
| Union | impaired loans "around 9%-10% of gross loans" | Fitch via Business Post, 12 Feb 2018 | Refers to roughly FY2016/FY2017. Union 2016/2017 are not blank. | https://businesspost.ng/banking/union-bank-asset-quality-significantly-weak-fitch/ |
| Jaiz | "high impaired financing ratio" | Agusto, 2 Dec 2020 | No number given. | https://thenationonlineng.net/agusto-co-assigns-a-bbb-rating-to-jaiz-bank-plc-with-a-stable-outlook/ |

Wema (GCR FY17 4.9%, FY18 5.0%, FY20 4.7%, FY19 7.4%) and FCMB (Fitch end-2013 3.9% impaired) have agency figures only for years that are already filled. None of them fall in the blank years.

## 5. Banks and years with no public rating-agency figure found

- **Not rated or no public text for these years:** Afribank, Bank PHB, Finbank, Intercontinental, Oceanic, Spring (2009-2010), Unity (all blank years), Ecobank NG 2011, Wema 2009/2010/2013, Skye 2009 and 2014-2018, Jaiz 2016 and 2018, FCMB 2009-2012, Stanbic 2010-2014, First 2009-2011 and 2014, Union 2009-2013, Zenith 2011-2013 and 2023, Fidelity 2010, Diamond 2011/2017/2018 (FY).
- **Paywalled:** Agusto's bank rating reports and industry reports. Only press releases are public, and they carry no ratios. Fitch's full reports for Nigerian banks are paywalled, apart from the 2011 Zenith report hosted by Zenith. Fitch rating-action pages for 2012-2013 Nigerian peer reviews carry only system-level asset-quality text.
- **Searched and returned only qualitative text or system-level figures:** Fitch 2011-2014 peer reviews, S&P (out of scope: S&P puts Zenith at "approximately 6%" for year-end 2009, consistent with Fitch's 6.4%).

## 6. Non-agency leads spotted along the way (not counted above)

These are the banks' own press releases. They are bank-reported ratios (probably the CBN prudential basis), so they are leads for locating the primary reports, not verified Data values.

| Bank | Year | Figure | Source |
|---|---|---|---|
| FCMB | Dec 2009 / Dec 2010 | NPL ratio 9% / 5.5% | FCMB FY2010 audited results press release (30 Mar 2011): https://fcmbgroup.com/media-centre/press-releases/17-press-releases/103-fcmb-announces-fy-2010-audited-results-amended-version |
| FCMB | 2011 | 2.75% ("improved significantly ... following the write-offs") | FCMB FY2011 results press release (19 Mar 2012): https://fcmbgroup.com/media-centre/press-releases/17-press-releases/86-fcmb-announces-fy-2011-results |
| First | Dec 2009 / Dec 2010 | 8.2% / 7.7% | First HoldCo FY2010 press release: https://first-holdco.com/wp-content/uploads/2021/02/FY_2010_press_release.pdf |
| Zenith | 2012 | 3.15% (reported as 3.1% by Premium Times); FY2011 stated as 6.49% in one source and 4.0% in another, so 2011 is unreliable | Zenith 2012 presentation (africanfinancials.com); Premium Times 4 Apr 2013 |

## 7. Recommendation for Seun

1. **Add nothing new to `Data` yet.** No bank-year has two independent sources on the IFRS basis. The one IFRS-compatible agency figure (Union 2022 Stage 3 = 7.4%) already exists as a single-source candidate in Notes.
2. **Union 2022:** the GCR figure independently matches the candidate (7.40% computed from the FY2022 report). Seun can choose to enter 7.40 in `Data` as "single source plus agency corroboration". That would be an exception to the "verified twice" rule, so it is his call. The NPLV (74.07) is already in Data. I would record the corroboration in Sources and Notes either way.
3. **Zenith 2009 (6.4%) and 2010 (5.7%):** put in `Notes` / the future CBN-style robustness column only. The basis is unspecified and pre-IFRS, so they should not be mixed into the IFRS `Data` series. They do give useful numbers for the non-IFRS column and show Zenith's 2009-2010 ratios were on the bank-reported basis. Zenith's 2009-2012 years cannot be filled on the IFRS basis without a Zenith annual report for those years.
4. **Union 2022 NPL 4.0%:** goes to the robustness column. It matches the bank's printed 4.02%.
5. **Jaiz 2019:** GCR says Stage 3 NPF was NGN4.8bn, which supports the 4,814,509 Stage 3 table figure over the 4,894,746 used in the Notes candidate. If Seun wants Jaiz 2019, use 4.8145 / its Stage 3 gross financing instead. Needs a look at the denominator before entering.
6. **Better use of the next round:** the remaining 2009-2013 gaps are mostly missing annual reports, not missing agency data. The lead list in section 6 (FCMB, First, Zenith press releases) points to filings and annual reports to fetch, which would give primary IFRS or NGAAP-basis figures. Rating agencies will not fill them.
