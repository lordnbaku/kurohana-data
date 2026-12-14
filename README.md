# kurohana-data

Private working data for Kurohana's Nigerian bank governance research.

- `panel/verified_panel_2009_2026.xlsx`: verified panel of 10 Nigerian banks (Zenith, GTCO, Access, UBA, First HoldCo, Fidelity, Stanbic IBTC, FCMB, Sterling, Wema), FY2009 to 9M2026. Group consolidated figures, net loans. OPEFF = 100 − CIR, where CIR = opex ÷ (PBT + opex + impairment − share of associates). Every value is cited in the Sources sheet. FY2009–13 coverage is thin, 2026 is nine months to September, and values were machine-read, so spot-check before use.
- `panel/*.py`: extraction and build scripts (source PDFs are not in the repo).
- `panel/archive_v1/`: superseded first version (2024–2026, compared against the thesis values).
- `disclosure-index/`: 52-item, 10-category governance disclosure checklist (KBGDI-T and KBGDI-C), with the FY2025 pilot scores and scripts. Rerunning `build_outputs.py` overwrites the manual notes in the Sources sheet.
- `prompts/claude-verification-prompt.md`: prompt for Claude Code to audit the panel against its sources and write `audit_results.xlsx`.
- `thesis-papers/submission-requirements.md`: Emerald submission requirements for Corporate Governance and Managerial Auditing Journal.
