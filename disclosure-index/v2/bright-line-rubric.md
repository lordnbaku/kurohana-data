# KBGDI v2 bright-line rubric

Purpose: make every score a yes/no call that two coders would make the same way. Companion files: kbgdi-v2-register.csv (59 items) and kbgdi-v2-checklist.md.

Every rule below is a proposal built from Hoppi's notes in kbgdi_phase2_README.md and the coded evidence in kbgdi_items_long.csv. Nothing has been re-coded. Seun and Hoppi should confirm before any re-scoring.

## 0. What the existing data shows

- kbgdi_items_long.csv holds only the values 1, 0, unclear, partial and blank. No 2 has ever been coded, so the 0/1/2 depth rules in items.py are defined but unused. The existing coding is a level-1 (binary) coding.
- 161 cells are "unclear". The README says unclear counts as 0 in every index. 67 of the 161 sit in three of the four borderline items: BSI-09 (40), RPT-01 (25), AUD-02 (2). BSI-04 has none, but 113 zeros and 44 ones, with a series break noted in the README.
- Proposal: retire "unclear" as a score. Every cell becomes 0 or 1 under the rules below, with an optional flag column (ambiguous = Y) so you can run a sensitivity check. Until re-coded, keep treating unclear as 0.

## 1. Global coding rules

1. Unit: one bank, one financial year, one item. Evidence needed for a 1: a page number and a short quote from the annual report (or from a document that the report includes).
2. Level 1 of each item is its binary rule. Level 2 is only coded if depth scoring is switched on.
3. A 1 needs positive evidence. Silence is 0 (or N/A where an item says so). A passing mention is 0.
4. "Required from FY" is the first financial year the item counts toward a compliance-adjusted score (KBGDI-C). Items are still coded in earlier years.
5. N/A is used only where an item says so. N/A cells are left out of the denominator.

## 2. The four borderline items

### BSI-09 Governance code compliance statement

Source of the edge cases: README lines on FY2009-FY2018 consultant reports, "largely complied", rating awards and "ensures compliance".

Rule. Score 1 if the annual report contains an overall statement of the level of compliance with an applicable code (CBN Code or Guidelines, NCCG, SEC Code). The statement may be made by the board, or by a named evaluator or consultant whose conclusion is reproduced in the report. Qualified wording still counts ("in all material respects", "largely complied", "complied except for ...").
Score 0 if any of these is all there is:
- a statement that the board "ensures compliance" or has a policy of compliance (intention, not a level);
- a consultant or rating that comments on one provision only (for example only the appraisal requirement, only board structure or composition);
- a performance rating or governance award with no compliance conclusion;
- a negative or limited assurance statement from the evaluator with no board statement.
Effect on existing coding: "largely complied" cells that Hoppi marked unclear (FY2018, FY2019, FY2024 in one bank) become 1 with ambiguous = Y. FY2009-style "structure conforms with the CBN Code, no overall statement" cells become 0. NCCG text read: RP 15.2 says a summary of the evaluation report should be in the annual report; RP 28.5 says the annual report should contain a board statement on the level of application of the Code.

### BSI-04 Director tenure (appointment dates)

Rule. Score 1 only if every director in office at the end of the reporting period has a date or year of first appointment to the board, or years of service, shown in the report. This follows NCCG RP 28.2(i): "cumulative years of service of each Director ... at the end of the reporting period". Year alone is enough. For executive directors, the date they joined the board counts; the date they joined the bank as an employee does not.
Directors who left during the year are not required. This replaces Hoppi's stricter rule used in some years ("0 where any director, including retired or resigned, has no date").
Score 0 if dates are given only for directors who joined or left in the year, or only some continuing directors have dates.
Level 2 (if used): as 1 plus a statement that tenure limits are met, or tenure shown against the limit (NED 12 years, INED two terms of four years, cumulative 24 years: CBN 2023 s.3.4.2, 3.5.2, 8.1).
Effect on existing coding: the README's series break (profiles with appointment years up to FY2018, none after) stays as it is. Re-check cells coded under the "including retirees" rule.

### AUD-02 Internal audit function

Rule (extends Hoppi's 15 Dec 2026 change log). Score 1 if the report gives a substantive description of the internal audit function: at least one of (a) it reports to the Board Audit Committee (CBN 2023 s.13.4 requires the head of internal audit to report directly to the BAC), (b) a statement of its mandate or scope in a full sentence about the function itself, (c) approval of the internal audit plan by the board or audit committee, where the text names internal audit (or the Chief Audit Executive) as the owner of the plan.
Score 0 for passing mentions: "assisted by the internal audit department", the head's name in a list of management, or an approved "group audit plan" that does not say whether it is the internal or external audit plan.
Why: Hoppi's README records that the same kind of passing reference scored 1 in FY2021-FY2023 and 0 in the FY2025 pilot (one bank, as recorded in the README). This rule removes that inconsistency.
Level 2 (if used): reporting line to the BAC AND an external quality assessment of internal audit (CBN 2023 s.13.5; NCCG RP 18.6).

### RPT-01 Related party transactions policy and approval

Rule. Score 1 if the report describes how related party transactions are reviewed or approved, with at least one of: (a) review or approval by a named body (board, committee or AGM) before the transaction; (b) interested directors or shareholders abstain or are recused; (c) a published RPT policy or a summary of it (CBN 2023 s.22.1 asks banks to publish the policy or a summary).
Score 0 for: "contracts were conducted at arm's length" with no procedure (the Zenith FY2016-FY2023 pattern, marked unclear in the README), a disclosure note that only lists the transactions, and a general AGM mandate stated with no conditions.
A general shareholder mandate counts as 1 only if the report or notice also states its conditions (for example arm's-length terms plus review by a named body, or abstention).
Conflict to resolve: the README treats general-mandate evidence inconsistently (lines 31 and 69: one place says FY2021 and FY2023 are unclear, another scores FY2023 and FY2025 as 1). The NGX related-party rule text was not read, so this rule does not rely on it. Hoppi should re-check those cells.
Level 2 (if used): procedure described AND a published policy or summary referenced.

## 3. The seven new items

Examples below are illustrative wording written for this rubric. They are NOT quotes from any bank report. Panel banks are listed, so the public-company INED rule applies to them.

### BSI-10 Independent directors: minimum number and non-executive majority

- Required from FY: 2014. Pillar: Compliance. Core: True. Thesis anchor: M01, M02 (and Table 2.2 CAMA row).
- 0: INED count cannot be worked out from the report, or fewer INEDs than the minimum in force for that financial year.
- 1: INED count is shown and meets the minimum in force. FY2014-FY2019: at least 2 (CBN 2014 s.2.2.4). FY2020-FY2022: at least 3 for public companies (CAMA 2020 s.275(1) as originally enacted). FY2023 onward: at least one-third of the total number of directors, i.e. ceil(board_size / 3), for publicly listed banks (CAMA 2020 s.275(1) as substituted by the Business Facilitation (Miscellaneous Provisions) Act 2022, Amendment 14, commenced 8 Feb 2023; applied to publicly listed banks by CBN 2023 s.1.6); at least 3 for unlisted commercial banks with international or national authorisation, merchant banks and non-interest banks with national authorisation (CBN 2023 s.1.5.1); at least 2 for PSBs, commercial banks with regional authorisation and non-interest banks with regional authorisation (CBN 2023 s.1.5.2). Financial holding companies: at least 3 or as prescribed by CAMA 2020 (CBN 2023 FHC Guidelines s.1.5).
- 2: As 1, AND the classification of directors shows non-executive directors outnumber executive directors (CBN 2014 s.2.2.3; CBN 2023 s.1.4).
- Binary: 1 if score >= 1 (meets the minimum INED count in force that year); otherwise 0.
- Clause: CAMA 2020 s.275(1) (as amended by BFA 2022, Amendment 14); CBN 2023 s.1.5.1, 1.5.2, 1.6, 1.4; CBN 2023 FHC Guidelines s.1.5; CBN 2014 s.2.2.3, 2.2.4 (verified).
- Effective-dated schedule (added 23 Dec 2026, Phase 1 step 2): FY2014-FY2019 >= 2; FY2020-FY2022 >= 3 (CAMA 2020 s.275(1) as enacted); FY2023 onward, publicly listed banks >= ceil(board size / 3), i.e. at least one-third (CAMA s.275(1) as substituted by the Business Facilitation (Miscellaneous Provisions) Act 2022, Amendment 14, commenced 8 Feb 2023; applied to listed banks by CBN 2023 s.1.6, effective 1 Aug 2023). Example: a listed bank with 12 directors in FY2024 needs 4 INEDs; with 9 directors it needs 3; a board of 6 needs 2. Unlisted banks keep the CBN 2023 s.1.5 counts (3, or 2 for PSBs and regional banks). Existing FY2023-25 scores are not yet recoded.
- Example: Pass: "The Board has 12 members: the Chairman, 3 executive directors, 5 non-executive directors and 3 independent non-executive directors." FY2021: 3 INEDs, NEDs outnumber EDs: score 2 (binary 1). Fail: a board showing only 2 INEDs in FY2022: score 0.
- N/A: none. If no breakdown can be read, score 0 (not N/A).

### BSI-11 Board size within the permitted range

- Required from FY: 2014. Pillar: Compliance. Core: True. Thesis anchor: M03 (Table 2.2 "7-15 directors").
- 0: Directors cannot be counted from the report, or the board at the financial year end is outside the permitted range.
- 1: Directors at the financial year end can be counted and the number is within the range in force: 5-20 for FY2014-FY2022 (CBN 2014 s.2.2.1); from FY2023 (CBN 2023 Guidelines effective 1 Aug 2023): 7-15 for commercial, merchant and non-interest banks (CBN 2023 CMNIB Guidelines s.1.3); 7-9 for financial holding companies (CBN 2023 Guidelines for Corporate Governance for Financial Holding Companies s.1.3); 7-13 for payment service banks (CBN 2023 s.1.3).
- 2: Not used (pass/fail item). Record 2 as not applicable.
- Binary: 1 if score = 1; otherwise 0.
- Clause: CBN 2014 s.2.2.1; CBN 2023 CMNIB Guidelines s.1.3; CBN 2023 FHC Guidelines s.1.3 (verified).
- Entity type (added 23 Dec 2026, Phase 1 step 2): from FY2023 use 7-9 when the board scored is a financial holding company board (CBN 2023 FHC Guidelines s.1.3), 7-13 for a PSB, otherwise 7-15 (CMNIB s.1.3). Holding-company boards in the panel: GTCO from FY2021, Access Holdings from FY2022, Sterling Financial Holdings from FY2022, FBN Holdings/First HoldCo, Stanbic IBTC Holdings, FCMB Group. Existing scores are not yet recoded.
- Example: Pass: 13 directors at year end in FY2024 (range 7-15): 1. Fail: 16 directors at year end in FY2024: 0.
- N/A: none. FY2023 is the first year-end tested against 7-15 because the Guidelines took effect on 1 Aug 2023. Note any board above 15 at that date as "transition" in the notes column.

### BSI-12 Extended-family limits and Chairman/CEO separation (statutory test)

- Required from FY: 2014. Pillar: Compliance. Core: True. Thesis anchor: M04.
- 0: No statement or table from which compliance can be seen, or a breach is evident (for example the Chairman and the MD/CEO are the same person, or the report names two relatives in the Chairman, MD/CEO or ED roles).
- 1: The report states that the Chairman and MD/CEO are different people AND states that the family limits are met or that no director is related to another.
- 2: As 1, AND the report lists any family relationships on the board (or states none) in a form that shows the limits are met (CBN 2023 s.1.12: at most two members of an extended family on a bank board; s.1.13: only one of them in the MD/CEO, Chairman or ED role).
- Binary: 1 if score >= 1 AND no breach is evident; a breach forces 0.
- Clause: CBN 2014 s.2.3.1, 2.3.2; CBN 2023 s.1.12, 1.13, 1.17 (verified).
- Example: Level 1: "The Chairman and the Managing Director are different persons and there is no extended-family relationship among the Directors." Level 2: also a short related-directors statement. Breach: two named directors described as brothers, one the Chairman and one an ED.
- N/A: none. "No evidence either way" is 0 with a flag, not a breach.

### BSI-13 Fit-and-proper vetting and regulator approval of directors

- Required from FY: 2014. Pillar: Compliance. Core: True. Thesis anchor: M06.
- 0: No statement on vetting or regulator approval of directors.
- 1: The report states that director appointments are subject to CBN approval and/or a fit-and-proper assessment (CBN 2014 s.2.2.2, 2.4.4; CBN 2023 s.1.2, 1.10, 1.11).
- 2: As 1, AND the report names the directors appointed in the year and says each was approved by the CBN (or describes the nomination committee criteria: integrity, track record, financial knowledge).
- Binary: 1 if score >= 1; otherwise 0.
- Clause: CBN 2014 s.2.2.2, 2.4.4; CBN 2023 s.1.2, 1.10, 1.11 (verified).
- Example: Level 1: "All Directors are appointed subject to CBN approval and a fit-and-proper assessment." Level 2: names directors appointed in the year and says CBN approval was received for each.
- N/A: no director joined during the year AND the report has no statement on vetting.

### BCM-07 ICT / cyber capability at board level

- Required from FY: 2023. Pillar: Compliance. Core: True. Thesis anchor: M11 (Table 1.1 "ICT").
- 0: No board member or board committee identified with ICT, fintech or cyber-security expertise.
- 1: The report identifies at least one director with ICT, fintech or cyber-security knowledge, or a board committee that covers technology / information security.
- 2: As 1, AND at least two NEDs (one an INED) are identified with that expertise (CBN 2023 s.1.7) AND at least one Board Audit Committee member is identified as ICT/cyber knowledgeable (s.6.13(c)).
- Binary: 1 if score >= 1; otherwise 0.
- Clause: CBN 2023 s.1.7, 6.13(c) (verified).
- Example: Level 1: a director profile states "cyber security and information technology experience", or the report lists a Board IT Committee. Level 2: two NEDs including one INED show such expertise and a BAC member does too.
- N/A: none. Coded in all years; counts toward the compliance-adjusted index from FY2023.

### RSK-07 Compliance function and compliance training

- Required from FY: 2023. Pillar: Compliance. Core: True. Thesis anchor: M24 (thesis 2.2.4: compliance training in board agendas).
- 0: No description of a compliance function and no compliance training mentioned.
- 1: The report names a Chief Compliance Officer or compliance unit and its reporting line, OR describes compliance training for directors or staff.
- 2: Both of the above, AND the report says regulatory infractions or compliance risk are reported to the Board or a Board committee.
- Binary: 1 if score >= 1; otherwise 0.
- Clause: CBN 2023 s.15.2-15.7, 9.2 (verified).
- Example: Level 1: "The Chief Compliance Officer reports to the Board through the Executive Compliance Officer" or "all directors attended compliance training in the year". Level 2: both, plus compliance breaches reported to the Board Risk Committee.
- N/A: none. Does not test return timeliness, CAMELS accuracy or remediation speed (see 4c).

### AUD-05 Audit committee structure and financial expertise (statutory test)

- Required from FY: 2014. Pillar: Compliance. Core: True. Thesis anchor: M07 (Table 2.3 financial expertise reform).
- 0: Committee composition not disclosed, or no statement of financial literacy / expertise.
- 1: The report states that members are financially literate OR names a member with accounting/finance qualifications.
- 2: As 1, AND the Board Audit Committee is stated to be all NEDs, chaired by an independent director, with at least three members (CBN 2014 s.5.2.2), AND from FY2020 the CAMA statutory audit committee has the composition in s.404(3) and a member of a Nigerian professional accounting body (s.404(5)).
- Binary: 1 if score >= 1; otherwise 0.
- Clause: CBN 2014 s.5.2.2-5.2.4; CAMA 2020 s.404(3),(5); CBN 2023 s.6.13(a),(b) (verified).
- Example: Level 1: "All members of the Committee are financially literate and one is a chartered accountant." Level 2: all NEDs, INED chair, at least three members, and (from FY2020) the statutory committee shape in CAMA 2020 s.404(3).
- N/A: none.

## 4. Methodology note

### (a) Binary version

Binary = 1 if the 0/1/2 score is at least 1; otherwise 0. For the Compliance items the binary is an item-specific pass/fail, written in the binary_rule column (for BSI-12 a breach forces 0; for BSI-11 the board size must be in range). The binary version is the one to compare with the thesis, because the thesis CGDI is built as a share of items disclosed (Hoppi's phase-1 note: CGDI = round(100 x DI / 45)).

### (b) Why FIN-01, FIN-02, FIN-05 and RSK-04 are excluded

FIN-01 (loan quality), FIN-02 (credit concentration), FIN-05 (expected credit loss method) and RSK-04 (capital adequacy) describe credit-quality and capital reporting. The thesis dependent variable is the NPL ratio and its capital control is TCAR. A bank that reports more on loan quality would score higher on the index and also shape the measured NPL, so the index would partly measure the outcome. They stay in the register, flagged Excluded_Circular_Control, and are out of the core and broader indices. Their clauses are unverified (RSK-04 is verified but excluded).

### (c) COMID, OPEFF and PIND

- COMID (thesis Compliance index: prudential-return timeliness and accuracy, CAMELS accuracy, remediation speed) draws on CBN supervision archives. These are not published in annual reports, so they are NOT replicable from public documents. The checklist does not try to reproduce them.
- FIN-06 (regulatory contraventions and penalties) is the nearest public signal. It is a separate, clearly labelled compliance proxy. Caution: FIN-06 as scored measures disclosure of penalties, and a bank that discloses a penalty also reveals a breach. For a usable proxy, record two extra non-scored fields next to FIN-06: penalty_count and penalty_amount_ngn (or "nil statement"). NCCG RP 28.2(n) and CBN 2023 s.26.1E are the verified disclosure clauses.
- RSK-07 and the other Compliance items test public, observable requirements. They do not stand in for COMID.
- OPEFF is the cost-to-income formula series already in the panel (thesis Table 3.3), and PIND is the thesis practice index (how the thesis defines it is in thesis-cg-mechanisms-map.md). Neither is a checklist item. The eight Practice-pillar items (BSI-05, BSI-07, BSI-08, AUD-02, RSK-05, RSK-06, ETH-02, ETH-05) record observable behaviour in reports and sit beside OPEFF/PIND, not in place of them.

### (d) Findings from the primary texts that contradict the thesis (for the thesis author to review)

- Independent directors: the thesis cites "at least 50% independent directors" (CBN Code 2014) and "at least one-third independent NEDs" (CAMA, Table 2.2). The CBN 2014 text requires at least two independent directors and more NEDs than EDs (s.2.2.3-2.2.4). CAMA 2020 s.275(1) says at least three independent directors for a public company. CBN 2023 s.1.5.1 says at least three for the bank categories named there. No 50% or one-third rule appears in these texts. Update 23 Dec 2026: the Business Facilitation (Miscellaneous Provisions) Act 2022 (commenced 8 Feb 2023) did amend CAMA 2020 s.275(1) to 'at least one-third of the total number of its directors as independent directors', and CBN 2023 s.1.6 applies CAMA's INED number to publicly listed banks, so the thesis 'at least one-third' wording is right for listed banks from FY2023 (see BSI-10).
- Tenure: CBN 2023 gives NED 12 years (s.3.4.2), INED two terms of four years (s.3.5.2), cumulative 24 years (s.8.1); CBN 2014 s.2.4.3 gave NEDs three terms of four years and s.2.4.5 capped a bank CEO at 10 years. The thesis "nine years" matches none of these.
- Risk committee: CBN 2023 s.6.14 says the Risk Management Committee is chaired by a NED; the thesis says "INED-chaired (Audit, Risk)". Section 6.3 says the Audit, Nomination and Governance, and Remuneration committees are chaired by INEDs (confirmed in the CBN text), so the thesis is right for Audit but not for Risk.
- ICT committee: mandatory only for Payment Service Banks (CBN 2023 s.6.6). For commercial banks the rule is expertise on the board (s.1.7) and on the BAC (s.6.13(c)).
- CAMA numbering: in the full-Act table of contents, s.279 is "Provisions as to insolvent persons acting as directors" and s.359 is "Inspectors' powers during investigation". The thesis cites s.279 for general director duties and s.359(4) for audit committee equal representation. The audit committee rule is s.404 in CAMA 2020; the older audit committee rule is commonly cited as s.359 of the repealed CAMA 1990 (not read here). Check each citation against the Act edition you intend.