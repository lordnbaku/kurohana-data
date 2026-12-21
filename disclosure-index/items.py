# Kurohana Bank Governance Disclosure Index (KBGDI) - checklist definition v1.0 (13 Dec 2026)
# year_req = first financial year in which the disclosure (or the practice the disclosure evidences) is required for Nigerian listed banks.
# None = voluntary / best practice (no binding requirement yet).
CATS = {
 'BSI':'Board structure, independence and evaluation',
 'BCM':'Board committees',
 'OWN':'Ownership and shareholder rights',
 'REM':'Remuneration',
 'RSK':'Risk management and internal control',
 'AUD':'Audit',
 'RPT':'Related parties',
 'FIN':'Financial and risk transparency',
 'ESG':'Sustainability and ESG',
 'ETH':'Whistleblowing, ethics and conduct',
}
S06='CBN Code of Corporate Governance for Banks in Nigeria Post-Consolidation 2006 (eff. 3 Apr 2006)'
ITEMS = [
# ---------------- BSI
dict(id='BSI-01',cat='BSI',name='Board composition and roles',
 crit='Names every director and classifies each as Chairman, MD/CEO, executive director, non-executive director or independent non-executive director, and shows the Chairman and MD/CEO are different people.',
 partial='0 = no list or no classification; 1 = list with some classification; 2 = full classification of every director AND an explicit statement that the Chairman and MD/CEO roles are separate.',
 src='CBN 2006 s.5.2-5.3.5; CBN Code 2014 s.2.2.3, 2.3.1, 5.1.2(d)(i); NCCG 2018 Principle 2.7 and RP 28.2(a); CBN CG Guidelines 2023 s.1.4, 26.1B',
 acad='S&P T&D (Patel et al., 2002) board structure items; Isukul & Chizea (2017)',
 year=2006, pat=[r'independent non-?executive director', r'non-?executive director', r'composition of the board']),
dict(id='BSI-02',cat='BSI',name='Independent directors identified',
 crit='Identifies by name the independent non-executive directors (INEDs).',
 partial='0 = INEDs not identified; 1 = INEDs named; 2 = INEDs named AND the independence criteria are stated or the board confirms each INED\'s continued independence for the year.',
 src='CBN 2006 s.5.3.6 (min. 2 independent directors); CBN Code 2014 s.2.2.4; CAMA 2020 s.275 (min. 3 for public companies); NCCG 2018 RP 7.2, 7.4; CBN 2023 s.1.5-1.6, 3.5.5',
 acad='Hossain (2008); Olowosegun & Moloi (2021)',
 year=2006, pat=[r'independen(t|ce) (non-?executive )?director', r'continued independence', r'confirm(ed|s)? .{0,40}independen']),
dict(id='BSI-03',cat='BSI',name='Director profiles',
 crit='Gives a profile for each director: qualifications and professional experience (beyond name and title).',
 partial='0 = none; 1 = profiles for all directors; 2 = profiles AND each director\'s other directorships / board positions.',
 src='NCCG 2018 RP 2.8.1, 12 and 28.2(a); CAMA 2020 s.278 (disclosure of multiple directorships), s.307; CBN 2023 s.26.1B(i)',
 acad='S&P T&D (Patel et al., 2002) "details about directors"; Botosan (1997)',
 year=2020, pat=[r'(profile|biograph).{0,40}director', r'other (directorships|board)', r'holds? a (bachelor|master|degree)']),
dict(id='BSI-04',cat='BSI',name='Director tenure',
 crit='Discloses the date of first appointment, or cumulative years of service, for every director (not just new appointees).',
 partial='0 = none, or only for newly appointed directors; 1 = date of first appointment or years of service for every director; 2 = as 1 AND a statement on compliance with tenure limits (or cumulative tenure shown against the limit).',
 src='NCCG 2018 RP 28.2(i); CBN 2023 s.26.1B(i), 3.4.2, 3.5.2, 8.1 (tenure limits); CBN 2006 s.5.3.10 (NED tenure limit)',
 acad='Olowosegun & Moloi (2021)',
 year=2020, pat=[r'date of (first )?appointment', r'(cumulative )?years of service', r'tenure', r'appointed (to the board )?(on|in) ']),
dict(id='BSI-05',cat='BSI',name='Board meetings and attendance',
 crit='Discloses the number of board meetings held in the year and the attendance of each director.',
 partial='0 = none; 1 = board meetings and individual attendance; 2 = board AND every board committee\'s meetings with individual attendance.',
 src='CBN Code 2014 s.2.6.3; NCCG 2018 RP 28.2(h); CBN 2023 s.26.1B(iii)',
 acad='Isukul & Chizea (2017); Olowosegun & Moloi (2021)',
 year=2014, pat=[r'attendance', r'number of (board )?meetings', r'meetings? (held|attended)']),
dict(id='BSI-06',cat='BSI',name='Board gender diversity',
 crit='Discloses the number or percentage of women on the board.',
 partial='0 = none; 1 = number/% of women on the board; 2 = also a board diversity policy or target and progress against it.',
 src='Nigerian Sustainable Banking Principles 2012 (Principle 4; CBN circular FPR/DIR/GEN/01/030, Sept 2012); NCCG 2018 RP 2.4, 28.2(b); CBN 2023 s.1.8-1.9',
 acad='Hossain (2008); NCCG gender items',
 year=2013, pat=[r'(female|women|woman|gender).{0,60}board', r'board.{0,60}(female|women|gender)', r'diversity policy']),
dict(id='BSI-07',cat='BSI',name='Induction and continuing education',
 crit='Describes director induction and/or training undertaken by directors during the year.',
 partial='0 = none; 1 = generic statement that training/induction exists; 2 = specific programmes, topics or a list of training attended in the year.',
 src='CBN 2006 s.5.3.3; NCCG 2018 Principle 13 and RP 28.2(c); CBN 2023 s.9, 26.1B(iv)',
 acad='Olowosegun & Moloi (2021)',
 year=2020, pat=[r'induction', r'(director|board).{0,40}training', r'continuing (education|professional)']),
dict(id='BSI-08',cat='BSI',name='Board evaluation by independent consultant',
 crit='Reports that an annual evaluation of the board, its committees and directors was carried out by a named independent external consultant.',
 partial='0 = none; 1 = statement that an external evaluation took place; 2 = consultant named AND the consultant\'s report/summary of findings is included.',
 src='CBN 2006 s.5.4.5-5.4.7; CBN Code 2014 s.2.8.1-2.8.3, 5.1.2(c)(v); NCCG 2018 Principle 14; CBN 2023 s.10.1-10.3, 26.1A(v)',
 acad='Olowosegun & Moloi (2021) (consultants\' reports); Isukul & Chizea (2017)',
 year=2006, pat=[r'board (performance )?(evaluation|appraisal)', r'report of the (independent |external )?consultant', r'evaluation of the board']),
dict(id='BSI-09',cat='BSI',name='Governance code compliance statement and CG evaluation',
 crit='Contains a board statement on the level of compliance with the applicable corporate governance codes (CBN code/guidelines, NCCG, SEC code), explaining any departures.',
 partial='0 = none; 1 = compliance statement; 2 = also an independent external corporate governance evaluation (consultant named and summary report included).',
 src='CBN 2006 s.6.1.15 (CG compliance status report in audited FS); SEC Code 2011; NCCG 2018 RP 15.1-15.2, 28.5-28.6; CBN 2023 s.18.2',
 acad='Olowosegun & Moloi (2021)',
 year=2006, pat=[r'corporate governance evaluation', r'compl(y|ied|iance) with .{0,80}(code of corporate governance|nccg|corporate governance guidelines)', r'appraisal of (corporate )?governance']),
# ---------------- BCM
dict(id='BCM-01',cat='BCM',name='Committee membership',
 crit='Lists each board committee with the names of its chairman and members.',
 partial='0 = none; 1 = members listed for some committees; 2 = chairman and members listed for every board committee.',
 src='CBN Code 2014 s.5.1.2(d)(ii); NCCG 2018 RP 28.2(f); CBN 2023 s.26.1B(ii)',
 acad='Isukul & Chizea (2017)',
 year=2014, pat=[r'committee.{0,30}(members|membership|composition)', r'chairman.{0,20}committee', r'board committees']),
dict(id='BCM-02',cat='BCM',name='Audit committees',
 crit='Describes the board audit committee and/or statutory audit committee: composition and responsibilities.',
 partial='0 = none; 1 = one audit committee described; 2 = composition AND terms of reference AND (where applicable) the statutory audit committee\'s shareholder and director members.',
 src='CAMA 1990 s.359(3)-(6) / CAMA 2020 s.404(3)-(7); CBN 2006 s.8.1.4-8.1.6; CBN Code 2014 s.2.5.1, 5.2.2-5.2.6; NCCG 2018 RP 11.4; CBN 2023 s.6.13',
 acad='Hossain (2008); Barako et al. (2006)',
 year=2006, pat=[r'(board |statutory )?audit committee']),
dict(id='BCM-03',cat='BCM',name='Risk management committee',
 crit='Describes the board risk management committee: composition and responsibilities.',
 partial='0 = none; 1 = committee named; 2 = composition AND responsibilities / activities in the year.',
 src='CBN 2006 s.5.3.12; CBN Code 2014 s.2.5.1(i); NCCG 2018 RP 11.5; CBN 2023 s.6.10, 6.14',
 acad='Hossain (2008)',
 year=2006, pat=[r'risk (management )?committee', r'BRMC|BRC\b']),
dict(id='BCM-04',cat='BCM',name='Nomination and governance committee',
 crit='Describes a board committee responsible for nomination and governance (or a combined committee carrying that mandate).',
 partial='0 = none; 1 = committee named; 2 = composition AND responsibilities.',
 src='CBN Code 2014 s.2.5.1(ii); NCCG 2018 RP 11.1.6, 11.2; CBN 2023 s.6.3, 6.7',
 acad='S&P T&D (Patel et al., 2002) "nominating committee"',
 year=2014, pat=[r'(nominat|governance).{0,40}committee']),
dict(id='BCM-05',cat='BCM',name='Remuneration committee',
 crit='Identifies the committee (of non-executive directors) that determines executive and board remuneration, with its composition.',
 partial='0 = none; 1 = committee or responsibility identified; 2 = composition AND responsibilities.',
 src='CBN 2006 s.5.3.7; CBN Code 2014 s.2.7.5, 2.7.12; NCCG 2018 RP 11.3; CBN 2023 s.6.3, 6.9',
 acad='S&P T&D (Patel et al., 2002) "remuneration committee"',
 year=2006, pat=[r'remuneration.{0,40}committee|committee.{0,40}remuneration', r'human resources?.{0,40}committee|nomination.{0,30}remuneration']),
dict(id='BCM-06',cat='BCM',name='Credit committee',
 crit='Describes the board credit committee: composition and responsibilities (including approval of insider-related credits).',
 partial='0 = none; 1 = committee named; 2 = composition AND responsibilities.',
 src='CBN 2006 s.5.3.12, 6.1.6-6.1.9; CBN 2023 s.6.5',
 acad='Bank-specific (CBN)',
 year=2006, pat=[r'credit committee', r'BCC\b']),
# ---------------- OWN
dict(id='OWN-01',cat='OWN',name='Substantial shareholders',
 crit='Names shareholders holding 5% or more of the shares with the number/percentage held, or states that no shareholder holds 5% or more.',
 partial='0 = none; 1 = 5%+ holders named; 2 = also discloses ultimate beneficial owners / parties acting in concert behind nominee or corporate holders.',
 src='CAMA 1990 s.95 / CAMA 2020 s.120 (substantial shareholder notices); CBN Code 2014 s.5.1.2(c)(vi); CBN 2023 s.26.1A(vii)',
 acad='S&P T&D (Patel et al., 2002) ownership items; Botosan (1997)',
 year=2009, pat=[r'substantial (interest|shareholding|shareholder)', r'(5%|5 per ?cent|five per ?cent)', r'beneficial owner']),
dict(id='OWN-02',cat='OWN',name='Directors\' shareholdings',
 crit='Discloses each director\'s direct and indirect interest in the company\'s shares at the year end.',
 partial='0 = none; 1 = direct holdings only; 2 = direct AND indirect holdings for each director (with comparatives).',
 src='CAMA 1990 Schedule / CAMA 2020 s.302-303 and Fourth Schedule Part I para 2; CBN Code 2014 s.2.7.11; CBN 2023 s.26.1A(vi)',
 acad='S&P T&D (Patel et al., 2002); Hossain (2008)',
 year=2009, pat=[r'directors.{0,5} interests? in (the )?shares', r'indirect (holding|interest|shareholding)', r'direct (holding|interest|shareholding)']),
dict(id='OWN-03',cat='OWN',name='Shareholding analysis and free float',
 crit='Gives an analysis of the shareholding (by range or by type of holder) and states the free float.',
 partial='0 = none; 1 = range/type analysis OR free float; 2 = both.',
 src='NGX (NSE) Rulebook 2015, Issuers\' Rules - Rules Governing Free Float Requirements (as amended 2019/2020)',
 acad='S&P T&D (Patel et al., 2002) "range of shareholdings"',
 year=2015, pat=[r'free ?float', r'shareholding (range|structure|analysis)', r'range of shareholding|share range']),
dict(id='OWN-04',cat='OWN',name='Shareholder engagement and rights',
 crit='Describes how the company engages shareholders (investor relations contact, shareholder engagement/communication policy, AGM participation rights).',
 partial='0 = none; 1 = generic statement or contact; 2 = a named policy (or link to it) AND an investor relations contact or channel.',
 src='CBN Code 2014 s.3.1-3.4; NCCG 2018 Principles 21-23 (RP 22.1 policy on website); CBN 2023 s.20, 25.2',
 acad='S&P T&D (Patel et al., 2002); Botosan (1997)',
 year=2014, pat=[r'shareholder.{0,20}(engagement|communication)', r'investor relations', r'rights of shareholders|shareholders.{0,5} rights']),
# ---------------- REM
dict(id='REM-01',cat='REM',name='Remuneration policy',
 crit='Describes the remuneration policy for directors and executives (principles, components).',
 partial='0 = none; 1 = brief statement; 2 = policy describing fixed and variable components for executives AND fee structure for non-executives.',
 src='CBN Code 2014 s.2.7, 5.1.2(c)(i); NCCG 2018 RP 16.8; CBN 2023 s.11.1, 26.1A(i)',
 acad='S&P T&D (Patel et al., 2002) "remuneration policy"; Hossain (2008)',
 year=2014, pat=[r'remuneration polic', r'(remuneration|compensation|reward) (philosophy|policy|framework|strategy)']),
dict(id='REM-02',cat='REM',name='Non-executive directors\' remuneration',
 crit='Discloses the fees and allowances paid to non-executive directors for the year (total amount, or the fee and sitting-allowance rates).',
 partial='0 = none (a total for all directors that cannot be split does not count); 1 = total NED fees/allowances, or the fee and sitting-allowance rates per NED; 2 = amount broken down by type (fees, sitting allowances) or by director.',
 src='CBN Code 2014 s.5.1.2(c)(ii), 2.7.7; NCCG 2018 RP 16.8, 16.13; CBN 2023 s.26.1A(ii), 11.5',
 acad='S&P T&D (Patel et al., 2002)',
 year=2014, pat=[r'(fees|sitting allowance)', r'non-?executive directors?.{0,40}(remuneration|emolument|fees)']),
dict(id='REM-03',cat='REM',name='Executive compensation',
 crit='Discloses the total compensation of executive directors / key management personnel, including bonuses (amount).',
 partial='0 = none; 1 = total amount; 2 = broken into salary, bonus/variable, post-employment and other benefits.',
 src='IAS 24 para 17 (IFRS adoption FY2012); CBN Code 2014 s.5.1.2(c)(iii); NCCG 2018 RP 16.8; CBN 2023 s.26.1A(iii)',
 acad='S&P T&D (Patel et al., 2002); Hossain (2008)',
 year=2012, pat=[r'key management (personnel|compensation)', r'executive directors?.{0,40}(remuneration|emolument|compensation)', r'emoluments']),
dict(id='REM-04',cat='REM',name='Pay-for-performance and clawback',
 crit='Explains how executive pay is linked to performance (variable pay, deferral, share-based awards) or discloses a clawback policy.',
 partial='0 = none; 1 = performance link OR clawback; 2 = both, or clawback cases disclosed.',
 src='CBN Code 2014 s.2.7.3; NCCG 2018 RP 16.6, 16.9-16.10, 28.2(m); CBN 2023 s.11.6',
 acad='S&P T&D (Patel et al., 2002) "performance-related pay"',
 year=2020, pat=[r'claw ?back', r'(linked|tied|aligned) to (individual |corporate |bank |company )?performance', r'deferr(ed|al).{0,30}(bonus|pay|remuneration)']),
# ---------------- RSK
dict(id='RSK-01',cat='RSK',name='Enterprise risk management framework',
 crit='Describes the risk management framework and the board\'s responsibility for it (risk governance structure, risk appetite).',
 partial='0 = none; 1 = framework described; 2 = also states risk appetite AND identifies the Chief Risk Officer and reporting line to the board risk committee.',
 src='CBN 2006 s.7.1.1-7.1.2; CBN Code 2014 s.2.5.1(i), 5.1.2(f)(ii); NCCG 2018 RP 17.1, 17.7-17.8; CBN 2023 s.12.1, 12.7, 26.1C(ii)',
 acad='Hossain (2008); Linsley & Shrives (2006)',
 year=2006, pat=[r'risk (management )?framework', r'risk appetite', r'chief risk officer|\bCRO\b']),
dict(id='RSK-02',cat='RSK',name='Significant risks',
 crit='Identifies and describes the significant risks faced (at least credit, market, liquidity and operational risk).',
 partial='0 = none; 1 = risks listed; 2 = each risk described with how it is managed/measured.',
 src='CBN Code 2014 s.5.1.2(f)(i); CBN 2023 s.26.1C(i); IFRS 7 para 31-33',
 acad='Linsley & Shrives (2006); Kribat et al. (2013)',
 year=2012, pat=[r'operational risk', r'liquidity risk', r'market risk', r'credit risk']),
dict(id='RSK-03',cat='RSK',name='Internal control over financial reporting',
 crit='Includes the MD/CEO and CFO certification of the financial statements / internal controls (ISA s.60-61) or a management report on internal control over financial reporting.',
 partial='0 = none; 1 = certification or management report; 2 = also the external auditor\'s assurance (attestation) report on ICFR.',
 src='Investments and Securities Act 2007 s.60-63 (now ISA 2025); SEC Guidance on Implementation of ss.60-63 ISA (8 Nov 2021; directors\' and auditors\' ICFR reports from FY2023); FRC Act 2011 (as amended 2023)',
 acad='Bank-specific/regulatory; cf. SOX-style ICFR disclosure literature',
 year=2009, pat=[r'internal control over financial reporting', r'section 60', r'certification']),
dict(id='RSK-04',cat='RSK',name='Capital adequacy and capital management',
 crit='Discloses the capital adequacy ratio and the components of regulatory capital, with the capital management policy.',
 partial='0 = none; 1 = CAR disclosed; 2 = CAR with capital components and a Pillar 3 disclosure (in the report or a referenced published Pillar 3 document).',
 src='IAS 1 para 134-136; CBN Code 2014 s.5.1.2(j); CBN 2023 s.26.1F; CBN Guidance Notes on Pillar III - Market Discipline (2013; Basel II effective Oct 2014)',
 acad='Basel Committee (1998) Enhancing Bank Transparency; Nier (2005)',
 year=2012, pat=[r'capital adequacy ratio', r'tier ?1|tier ?(one|ii|2)', r'pillar (3|iii)']),
dict(id='RSK-05',cat='RSK',name='Frauds and forgeries',
 crit='Discloses the number and/or amount of frauds and forgeries during the year (a generic statement about fraud controls does not count).',
 partial='0 = none or generic statement only; 1 = number OR amount; 2 = number AND amount, including actual loss.',
 src='CBN Code 2014 s.5.1.2(l); CBN 2023 s.26.1I',
 acad='Bank-specific (CBN)',
 year=2014, pat=[r'fraud(s)? and forger', r'forger(y|ies)']),
dict(id='RSK-06',cat='RSK',name='Contingency planning and business continuity',
 crit='Describes the contingency planning / business continuity (and disaster recovery) framework.',
 partial='0 = none; 1 = mention; 2 = description of the framework and testing in the year.',
 src='CBN Code 2014 s.5.1.2(m); CBN 2023 s.26.1J',
 acad='Bank-specific (CBN)',
 year=2014, pat=[r'business continuity', r'contingency (plan|funding|planning)', r'disaster recovery']),
# ---------------- AUD
dict(id='AUD-01',cat='AUD',name='External auditor and fees',
 crit='Names the external auditor and discloses the audit fee for the year.',
 partial='0 = none; 1 = auditor and audit fee; 2 = also non-audit services provided by the auditor and their fees (or a statement that none were provided).',
 src='CAMA 1990 / CAMA 2020 (auditors\' remuneration in accounts); CBN 2006 s.8.2.4; CBN Code 2014 s.5.2.11; NCCG 2018 RP 20.3; CBN 2023 s.18.8',
 acad='Hossain (2008); Barako et al. (2006)',
 year=2009, pat=[r'audit(ors?)?.{0,5} (fee|remuneration)', r'non-?audit services?']),
dict(id='AUD-02',cat='AUD',name='Internal audit function',
 crit='Describes the internal audit function: head, independence and reporting line to the audit committee.',
 partial='0 = none; 1 = function described; 2 = reporting line to the board audit committee AND an external quality assessment of internal audit.',
 src='CBN 2006 s.8.1.1-8.1.7; CBN Code 2014 s.2.5.1(i); NCCG 2018 Principle 18 (RP 18.6); CBN 2023 s.13, 13.5',
 acad='Hossain (2008)',
 year=2006, pat=[r'internal audit', r'chief (internal )?audit(or| executive)']),
dict(id='AUD-03',cat='AUD',name='Audit committee report',
 crit='Includes the report of the (statutory) audit committee to shareholders.',
 partial='0 = none; 1 = report included; 2 = report signed and lists members with meetings/attendance.',
 src='CAMA 1990 s.359(6) / CAMA 2020 s.404(7); NCCG 2018 RP 11.4.6',
 acad='Barako et al. (2006)',
 year=2009, pat=[r'report of the (statutory )?audit committee', r'audit committee.{0,5} report']),
dict(id='AUD-04',cat='AUD',name='Key audit matters',
 crit='The independent auditor\'s report communicates key audit matters (KAMs).',
 partial='0 = none; 1 = KAMs included; 2 = KAMs on loan impairment/ECL AND at least one other area, each with the audit response.',
 src='ISA 701; FRC Rule 9 (issued 15 Nov 2016; audits of periods ending on/after 15 Dec 2016)',
 acad='Audit-report transparency literature',
 year=2016, pat=[r'key audit matters?']),
# ---------------- RPT
dict(id='RPT-01',cat='RPT',name='Related party transactions policy and approval',
 crit='Describes the policy or procedure for reviewing and approving related party transactions (e.g. board/committee approval, arm\'s-length terms, interested parties abstaining, NGX Rules Governing Related Party Transactions general mandate).',
 partial='0 = none; 1 = policy or approval procedure mentioned; 2 = procedure described AND a published policy (or summary) referenced.',
 src='NGX Rulebook - Rules Governing Related Party Transactions (Rule 20); NCCG 2018 RP 28.3; CBN 2023 s.22.1; CBN 2006 s.6.1.2, 6.1.6',
 acad='Olowosegun & Moloi (2021)',
 year=2015, pat=[r'related part(y|ies) (transactions? )?polic', r'polic(y|ies).{0,40}related part', r'rules? governing related party|interested persons?', r'related party transactions?.{0,80}(approv|arm.?s length)']),
dict(id='RPT-02',cat='RPT',name='Related party transactions',
 crit='Discloses related party transactions: nature of relationship, types of transaction and amounts/balances.',
 partial='0 = none; 1 = aggregate amounts; 2 = parties/relationships named AND amounts, including directors\' interests in contracts.',
 src='IAS 24 para 18 (IFRS from FY2012); CBN Code 2014 s.5.1.2(e)(v), (k); NCCG 2018 RP 28.3; CBN 2023 s.26.1H',
 acad='S&P T&D (Patel et al., 2002); Hossain (2008)',
 year=2012, pat=[r'related part(y|ies)']),
dict(id='RPT-03',cat='RPT',name='Insider-related credits',
 crit='Discloses insider-related credits (loans to directors, staff and related parties) as required by CBN circular BSD/1/2004.',
 partial='0 = none; 1 = aggregate amount; 2 = by borrower/relationship with performance status (performing/non-performing).',
 src='CBN Circular BSD/1/2004 on disclosure of insider-related credits; CBN Code 2014 s.5.1.2(e)(vi)',
 acad='Bank-specific (CBN)',
 year=2009, pat=[r'insider[- ]related', r'BSD/1/2004']),
# ---------------- FIN
dict(id='FIN-01',cat='FIN',name='Loan quality',
 crit='Discloses non-performing loans (Stage 3 / impaired) and the NPL ratio or enough to compute it.',
 partial='0 = none; 1 = NPL amount or ratio; 2 = NPL ratio stated explicitly AND loans analysed by stage (IFRS 9) or credit grade.',
 src='CBN Code 2014 s.5.1.2(e)(ii); IFRS 7 para 35-36 (IFRS 9 staging from FY2018)',
 acad='Kribat et al. (2013); Nier (2005)',
 year=2012, pat=[r'non-?performing loans?', r'npl ratio|npl\b', r'stage 3']),
dict(id='FIN-02',cat='FIN',name='Credit concentration',
 crit='Analyses loans/credit exposure by economic sector and/or geography.',
 partial='0 = none; 1 = by sector OR geography; 2 = both.',
 src='CBN Code 2014 s.5.1.2(e)(i); IFRS 7 para 34(c), B8',
 acad='Linsley & Shrives (2006); Hossain (2008)',
 year=2012, pat=[r'concentration', r'by (economic )?sector', r'geographical (sector|concentration|region|area)']),
dict(id='FIN-03',cat='FIN',name='Liquidity risk',
 crit='Gives a maturity analysis of financial liabilities/assets and the liquidity ratio.',
 partial='0 = none; 1 = maturity analysis OR liquidity ratio; 2 = both.',
 src='IFRS 7 para 39; CBN prudential liquidity ratio',
 acad='Basel Committee (1998)',
 year=2012, pat=[r'maturity (analysis|profile|gap)', r'liquidity ratio', r'liquidity coverage']),
dict(id='FIN-04',cat='FIN',name='Market risk sensitivity',
 crit='Gives a sensitivity analysis for interest-rate and/or foreign-exchange risk.',
 partial='0 = none; 1 = one of interest-rate or FX sensitivity; 2 = both.',
 src='IFRS 7 para 40-41',
 acad='Linsley & Shrives (2006)',
 year=2012, pat=[r'sensitivity analysis', r'basis points?|\bbps\b', r'(foreign (exchange|currency)|interest rate).{0,30}sensitivity']),
dict(id='FIN-05',cat='FIN',name='Expected credit loss methodology',
 crit='Explains the IFRS 9 expected credit loss method (staging, significant increase in credit risk, forward-looking information).',
 partial='0 = none; 1 = method described; 2 = also macro-economic scenarios/weights disclosed.',
 src='IFRS 9 / IFRS 7 para 35A-35N (effective FY2018)',
 acad='IFRS 9 disclosure literature',
 year=2018, pat=[r'significant increase in credit risk', r'forward[- ]looking', r'expected credit loss']),
dict(id='FIN-06',cat='FIN',name='Regulatory contraventions and penalties',
 crit='Discloses contraventions of banking laws/regulations and the penalties paid during the year (or states there were none).',
 partial='0 = none; 1 = total penalties or statement; 2 = each penalty listed with date/subject and amount.',
 src='CBN Code 2014 s.5.1.2(h)-(i); NCCG 2018 RP 28.2(n); CBN 2023 s.26.1E',
 acad='Bank-specific (CBN)',
 year=2014, pat=[r'contravention', r'penalt(y|ies)']),
# ---------------- ESG
dict(id='ESG-01',cat='ESG',name='Sustainability reporting',
 crit='Includes a sustainability report or statement covering implementation of the Nigerian Sustainable Banking Principles / ESG performance.',
 partial='0 = none; 1 = sustainability statement; 2 = full report against a recognised framework (NSBP, GRI, ISSB) with metrics.',
 src='NSBP 2012 (CBN circular FPR/DIR/GEN/01/030, Sept 2012); NGX (NSE) Sustainability Disclosure Guidelines 2018; NCCG 2018 Principle 26, RP 28.2(l), 28.8; CBN 2023 s.24',
 acad='Hossain (2008) social items; Barako et al. (2006)',
 year=2013, pat=[r'sustainab(le|ility) banking principles|NSBP', r'sustainability report', r'\bGRI\b|global reporting initiative']),
dict(id='ESG-02',cat='ESG',name='Environmental and social risk in lending',
 crit='Describes the environmental and social risk management system applied to lending/investment decisions.',
 partial='0 = none, or E&S risk merely listed as a risk type; 1 = brief description of how E&S risk is assessed in lending; 2 = process described with numbers of transactions screened/categorised.',
 src='NSBP 2012 Principle 1; CBN 2023 s.24',
 acad='NSBP reporting template (CBN, 2014)',
 year=2013, pat=[r'environmental and social risk', r'\bE&S\b|\bESRM|ESMS', r'environmental.{0,20}social.{0,20}(screen|due diligence)']),
dict(id='ESG-03',cat='ESG',name='Workforce diversity and inclusion',
 crit='Discloses the gender composition of employees (and/or of senior management) and employment of persons with disabilities.',
 partial='0 = none; 1 = one of gender split or disability; 2 = gender split by level AND disability policy/numbers.',
 src='CAMA 1990 / CAMA 2020 Fourth Schedule (employment matters in directors\' report); NSBP 2012 Principle 4; NCCG 2018 RP 26.2.5, 26.2.7, 28.2(b)',
 acad='Hossain (2008); Barako et al. (2006)',
 year=2009, pat=[r'(physically challenged|disabilit|disabled)', r'(gender|female|women).{0,40}(staff|employee|workforce|management)']),
dict(id='ESG-04',cat='ESG',name='Climate-related disclosure',
 crit='Discloses climate-related governance, risks or metrics (e.g. TCFD / IFRS S2 disclosures, financed or operational GHG emissions).',
 partial='0 = none; 1 = narrative on climate risk; 2 = quantitative metrics (e.g. Scope 1/2 emissions) or IFRS S2/TCFD-aligned disclosure.',
 src='FRC Roadmap for adoption of IFRS S1/S2 (2024; voluntary early adoption, mandatory for PIEs later); NGX Sustainability Disclosure Guidelines 2018; NCCG 2018 RP 26.2.4',
 acad='Emerging (TCFD/ISSB)',
 year=None, pat=[r'climate', r'scope (1|2|3)', r'IFRS S2|TCFD|greenhouse']),
dict(id='ESG-05',cat='ESG',name='Donations and community investment',
 crit='Discloses donations / CSR spending with amounts (and confirms no political donations).',
 partial='0 = none; 1 = total amount; 2 = list of beneficiaries and amounts.',
 src='CAMA 1990 / CAMA 2020 Fourth Schedule Part I para 4(e); CAMA 2020 s.43(2) (no political donations)',
 acad='Hossain (2008) social items',
 year=2009, pat=[r'donations?', r'corporate social (responsibility|investment)|community investment']),
# ---------------- ETH
dict(id='ETH-01',cat='ETH',name='Whistleblowing policy and channels',
 crit='Describes the whistleblowing policy and the channels available (including assurance of confidentiality/anonymity).',
 partial='0 = none; 1 = policy mentioned; 2 = channels listed (e.g. hotline, email, CBN portal) AND protection of whistleblowers stated.',
 src='CBN 2006 s.6.1.12; CBN Code 2014 s.5.3 and Guidelines for Whistle-blowing (eff. 1 Oct 2014); NCCG 2018 Principle 19; CBN 2023 s.17',
 acad='Olowosegun & Moloi (2021)',
 year=2006, pat=[r'whistle[- ]?blow']),
dict(id='ETH-02',cat='ETH',name='Whistleblowing outcomes',
 crit='Reports the number of whistleblowing reports received/investigated and infractions uncovered, with actions taken.',
 partial='0 = none, or the procedure/channels only; 1 = numbers of reports received/investigated OR specific infractions uncovered and actions taken; 2 = numbers AND outcomes/actions.',
 src='CBN Code 2014 s.5.1.2(h); NCCG 2018 RP 19.4; CBN 2023 s.26.1E',
 acad='Bank-specific (CBN)',
 year=2014, pat=[r'whistle[- ]?blow.{0,80}(\d+|received|cases|reports|infraction)', r'infractions?']),
dict(id='ETH-03',cat='ETH',name='Code of conduct and conflicts of interest',
 crit='States that a code of business conduct and ethics applies to directors and staff.',
 partial='0 = none; 1 = code mentioned; 2 = code described AND conflict-of-interest declaration/management procedure.',
 src='CBN 2006 s.5.3.8; CBN Code 2014 s.7.1-7.2; NCCG 2018 Principles 24-25, RP 28.2(j); CBN 2023 s.21, 23',
 acad='S&P T&D (Patel et al., 2002) "code of ethics"',
 year=2006, pat=[r'code of (business )?(conduct|ethics)', r'conflicts? of interest']),
dict(id='ETH-04',cat='ETH',name='Securities trading policy',
 crit='States the policy on dealing in the company\'s shares by directors/insiders (closed periods) and compliance with it.',
 partial='0 = none; 1 = policy mentioned; 2 = policy plus explicit confirmation that directors complied during the year.',
 src='NGX (NSE) Rulebook 2015, Issuers\' Rules, Rule 17.15 (Disclosure of Dealings in Issuers\' Shares); CBN 2023 s.22.1',
 acad='Insider-trading disclosure literature',
 year=2015, pat=[r'17\.15', r'(securities|share) trading policy|insider trading|dealing in (the )?(company|bank|issuer).{0,10} (shares|securities)', r'closed period']),
dict(id='ETH-05',cat='ETH',name='Customer complaints',
 crit='Discloses the number and value of customer complaints received, resolved and unresolved (including those escalated to the CBN).',
 partial='0 = none, or narrative on complaints handling only; 1 = some numbers (e.g. complaints received/resolved); 2 = full table (number and amounts, received / resolved / unresolved / escalated to CBN).',
 src='CBN circular FPR/DIR/CIR/GEN/01/020 (16 Aug 2011) on consumer complaints; CBN Consumer Protection Framework 2016',
 acad='Bank-specific (CBN)',
 year=2011, pat=[r'customers?.{0,3} complaints?', r'complaints? (received|resolved)']),
]


# =====================================================================================
# KBGDI v2.0 (21 Dec 2026): 59-item clause-cited register. Everything above (ITEMS, CATS)
# is the v1.0 definition and is unchanged; the 52 v1 item IDs are preserved in v2.
# Source of truth for the v2 definitions: v2/kbgdi-v2-register.csv (copied unchanged from the
# Thesis Corrections work; coding rules in v2/bright-line-rubric.md, summary in v2/kbgdi-v2-checklist.md).
# =====================================================================================
import csv as _csv
import os as _os

V2_DIR = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'v2')
V2_REGISTER_CSV = _os.path.join(V2_DIR, 'kbgdi-v2-register.csv')
V2_RUBRIC_MD = _os.path.join(V2_DIR, 'bright-line-rubric.md')
V2_CHECKLIST_MD = _os.path.join(V2_DIR, 'kbgdi-v2-checklist.md')

# Locked scoring conventions (Isaiah, 21 Dec 2026)
SCORE_VALUES = (0, 1)            # binary only; no 0/1/2 depth scores; 'unclear' is retired
AMBIGUITY_VALUES = (0, 1)        # 0 = clear call, 1 = borderline call under the bright-line rubric
NEW_ITEMS = ['BSI-10', 'BSI-11', 'BSI-12', 'BSI-13', 'BCM-07', 'RSK-07', 'AUD-05']
EXCLUDED_CIRCULAR = ['FIN-01', 'FIN-02', 'FIN-05', 'RSK-04']   # credit-quality / capital items: circular with the NPL and TCAR variables
FIN06_PROXY_ITEM = 'FIN-06'
# FIN-06 carries two extra non-scored fields (the COMID-style compliance proxy; CBN supervision metrics are not public)
FIN06_FIELDS = ('penalty_count', 'penalty_amount_ngn')
FIN06_RULES = {
    'penalty_count': 'integer number of regulatory penalties / contraventions disclosed in the year; 0 if the report states there were none; blank if the report is silent',
    'penalty_amount_ngn': 'total amount of the disclosed penalties in full Naira (NGN, not thousands or millions); 0 if none; blank if silent or no amount given',
}


def _b(x):
    return str(x).strip().lower() == 'true'


def load_v2_items(path=V2_REGISTER_CSV):
    """Return the 59 v2 items as dicts (register columns plus the v1 fields for the 52 legacy items)."""
    v1 = {d['id']: d for d in ITEMS}
    out = []
    with open(path, newline='', encoding='utf-8') as f:
        for r in _csv.DictReader(f):
            d = dict(r)
            d['id'] = r['item_id']
            d['cat'] = r['item_id'].split('-')[0]
            d['pillar'] = r['primary_pillar']
            d['in_core'] = _b(r['in_core_thesis_index'])
            d['in_broader'] = _b(r['in_broader_disclosure'])
            d['verified'] = r['clause_status'].strip().lower() == 'verified'
            d['clause'] = r['primary_clause']
            d['year_req'] = int(r['year_required']) if r['year_required'].strip().isdigit() else None
            d['is_new'] = r['source_status'] == 'new_7'
            d['excluded_circular'] = r['item_id'] in EXCLUDED_CIRCULAR
            d['legacy'] = r['item_id'] in v1
            if r['item_id'] in v1:
                d['v1'] = v1[r['item_id']]
            out.append(d)
    return out


V2_ITEMS = load_v2_items()
V2_IDS = [d['id'] for d in V2_ITEMS]
V2_BY_ID = {d['id']: d for d in V2_ITEMS}

LEGACY_52 = [d['id'] for d in V2_ITEMS if d['legacy']]
CORE_41 = [d['id'] for d in V2_ITEMS if d['in_core']]
# Sensitivity set (Isaiah, 21 Dec 2026): Core 41 without BSI-12. BSI-12 (family limits / Chairman-CEO separation) scored 0 in all 157 first-wave bank-years
# because no annual report states it explicitly, so it has zero variance; it is kept in Core 41 as-is and this 40-item score is reported beside it.
CORE40_EX_BSI12_CODES = [i for i in CORE_41 if i != 'BSI-12']
BROADER_55 = [d['id'] for d in V2_ITEMS if d['in_broader']]
FULL_59 = list(V2_IDS)
# Core index pillars: 28 Disclosure + 6 Practice + 7 Compliance
CORE_PILLARS = {p: [d['id'] for d in V2_ITEMS if d['in_core'] and d['pillar'] == p] for p in ('Disclosure', 'Practice', 'Compliance')}
# Items in the broader index but not the core (14: OWN-01/02/03, RSK-05, FIN-03/04/06, ESG-01..04, ETH-01/02/04)
BROADER_ONLY = [i for i in BROADER_55 if i not in CORE_41]
INDEX_SETS = {'core41': CORE_41, 'core41_ex_bsi12': CORE40_EX_BSI12_CODES, 'broader55': BROADER_55, 'full59': FULL_59, 'legacy52': LEGACY_52}


def _validate_v2():
    assert len(V2_ITEMS) == 59 and len(set(V2_IDS)) == 59, 'v2 register must have 59 unique items'
    assert len(LEGACY_52) == 52 and set(LEGACY_52) == {d['id'] for d in ITEMS}, 'the 52 v1 IDs must be preserved unchanged'
    assert sorted(i for i in V2_IDS if i not in LEGACY_52) == sorted(NEW_ITEMS), 'new items must be exactly the 7 gap items'
    assert len(CORE_41) == 41 and len(BROADER_55) == 55
    assert len(CORE40_EX_BSI12_CODES) == 40 and 'BSI-12' not in CORE40_EX_BSI12_CODES and set(CORE40_EX_BSI12_CODES) < set(CORE_41)
    assert {p: len(v) for p, v in CORE_PILLARS.items()} == {'Disclosure': 28, 'Practice': 6, 'Compliance': 7}
    assert not (set(EXCLUDED_CIRCULAR) & set(CORE_41)), 'circular items must be outside the core index'
    assert set(EXCLUDED_CIRCULAR) == set(FULL_59) - set(BROADER_55), 'broader index = 59 minus the 4 circular items'
    assert set(CORE_41) <= set(BROADER_55)
    assert FIN06_PROXY_ITEM in BROADER_55 and FIN06_PROXY_ITEM not in CORE_41
    assert sum(1 for d in V2_ITEMS if d['verified']) == 47 and sum(1 for d in V2_ITEMS if not d['verified']) == 12


_validate_v2()
