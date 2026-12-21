# kurohana-data

Private working data for Kurohana's Nigerian bank governance research.

- `panel/verified_panel_2009_2026.xlsx`: verified panel of 10 Nigerian banks (Zenith, GTCO, Access, UBA, First HoldCo, Fidelity, Stanbic IBTC, FCMB, Sterling, Wema), FY2009 to 9M2026. Group consolidated figures, net loans. OPEFF = 100 − CIR, where CIR = opex ÷ (PBT + opex + impairment − share of associates). Every value is cited in the Sources sheet. FY2009–13 coverage is thin, 2026 is nine months to September, and values were machine-read, so spot-check before use.
- `panel/*.py`: extraction and build scripts (source PDFs are not in the repo).
- `panel/archive_v1/`: superseded first version (2024–2026, compared against the thesis values).
- `disclosure-index/`: 52-item, 10-category governance disclosure checklist (KBGDI-T and KBGDI-C), with the FY2025 pilot scores and scripts. Rerunning `build_outputs.py` overwrites the manual notes in the Sources sheet.
- `disclosure-index/v2/`: KBGDI v2.0 (21 Dec 2026): the 59-item clause-cited register (`kbgdi-v2-register.csv`), the bright-line coding rubric (`bright-line-rubric.md`) and the review checklist (`kbgdi-v2-checklist.md`). `disclosure-index/items.py` loads the register (`V2_ITEMS`, `CORE_41`, `BROADER_55`, `FULL_59`, `LEGACY_52`) and validates it on import. Binary 0/1 scoring plus a separate `ambiguity_flag`; `unclear` is retired. Scoring log: `panel/governance/kbgdi_phase2_README.md`.
- `prompts/claude-verification-prompt.md`: prompt for Claude Code to audit the panel against its sources and write `audit_results.xlsx`.
- `thesis-papers/submission-requirements.md`: Emerald submission requirements for Corporate Governance and Managerial Auditing Journal.
