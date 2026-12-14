import json,math,re,collections
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
V2='/workspace/kurohana-data/v2/'
R={tuple(k.split('|')[:2])+(k.split('|')[2],):v for k,v in json.load(open(V2+'recon.json')).items()}
R={(k[0],int(k[1]),k[2]):v for k,v in R.items()}
ex=json.load(open(V2+'extract2.json')); urlmap=json.load(open(V2+'urlmap.json')); e9=json.load(open(V2+'extract9m.json'))
recs=json.load(open('/workspace/kurohana-data/records.json')); ngx=json.load(open(V2+'ngx_parsed.json')); wb=json.load(open(V2+'ngx/wb_cn.json'))[1]
BANKS=['zenith','gtco','access','uba','first','fidelity','stanbic','fcmb','sterling','wema']
BNAME={'zenith':'Zenith Bank Plc','gtco':'Guaranty Trust Holding Co Plc (GTBank Plc to 2020)','access':'Access Holdings Plc (Access Bank Plc to 2021)','uba':'United Bank for Africa Plc','first':'First HoldCo Plc (FBN Holdings Plc)','fidelity':'Fidelity Bank Plc','stanbic':'Stanbic IBTC Holdings Plc','fcmb':'FCMB Group Plc','sterling':'Sterling Financial Holdings Co Plc (Sterling Bank Plc to 2021)','wema':'Wema Bank Plc'}
RB={'Zenith Bank Plc':'zenith','Guaranty Trust Bank':'gtco','Access Bank Plc':'access','United Bank for Africa':'uba','First Bank of Nigeria':'first','Fidelity Bank Plc':'fidelity','Stanbic IBTC Bank':'stanbic','First City Monument Bank':'fcmb','Sterling Bank':'sterling'}
NEWS=re.compile(r'nairametrics|proshare|thenationonline|businessday|punchng|guardian\.ng|vanguardngr|thisdaylive|premiumtimes|techcabal')
# urls for task-1 copies and 9M docs
V1={}
for d in recs:
    b=RB.get(d['bank']); 
    if not b or not d.get('url'): continue
    if d['year']=='2025' and re.search(r'annual report|FS FY2025|financial statement|Q5|QUARTER_5',d['document']+d['url'],re.I) and b not in V1: V1[b]=(d['document'],d['url'])
V1['wema']=('Wema Bank Plc FY2025 audited FS (NGX)','https://doclib.ngxgroup.com/Financial_NewsDocs/46582_WEMA_BANK_PLC.-_QUARTER_5_-_FINANCIAL_STATEMENT_FOR_2025_FINANCIAL_STATEMENTS_APRIL_2026.pdf')
Q3={'access':'https://accessholdingsplc.com/wp-content/uploads/2026/11/Access-Holdings-September-2026-FS.pdf',
'uba':'https://doclib.ngxgroup.com/Financial_NewsDocs/48424_UNITED_BANK_FOR_AFRICA_PLC-_QUARTER_3_-_FINANCIAL_STATEMENT_FOR_2026_FINANCIAL_STATEMENTS_NOVEMBER_2026.pdf',
'first':'https://doclib.ngxgroup.com/Financial_NewsDocs/48133_FIRST_HOLDCO_PLC-_QUARTER_3_-_FINANCIAL_STATEMENT_FOR_2026_FINANCIAL_STATEMENTS_OCTOBER_2026.pdf',
'fcmb':'https://doclib.ngxgroup.com/Financial_NewsDocs/48421_FCMB_GROUP_PLC-_QUARTER_3_-_FINANCIAL_STATEMENT_FOR_2026_FINANCIAL_STATEMENTS_NOVEMBER_2026.pdf',
'stanbic':'https://doclib.ngxgroup.com/Financial_NewsDocs/48136_STANBIC_IBTC__HOLDINGS_PLC-_QUARTER_3_-_FINANCIAL_STATEMENT_FOR_2026_FINANCIAL_STATEMENTS_OCTOBER_2026.pdf',
'fidelity':'https://doclib.ngxgroup.com/Financial_NewsDocs/48502_FIDELITY_BANK_PLC-_QUARTER_3_-_FINANCIAL_STATEMENT_FOR_2026_FINANCIAL_STATEMENTS_DECEMBER_2026.pdf',
'wema':'https://doclib.ngxgroup.com/Financial_NewsDocs/48279_WEMA_BANK_PLC.-_QUARTER_3_-_FINANCIAL_STATEMENT_FOR_2026_FINANCIAL_STATEMENTS_OCTOBER_2026.pdf'}
for d in recs:
    b=RB.get(d['bank'])
    if b in ('zenith','sterling') and d['year'].startswith('2026') and d.get('url') and b not in Q3 and re.search(r'interim|unaudited|financial statement',d['document'],re.I) and not NEWS.search(d['url']): Q3[b]=d['url']
def docinfo(f):
    b=f.split('_')[0]
    if f.endswith('_v1'): return (V1.get(b,('',''))[0] or BNAME[b]+' FY2025 annual report / audited FS'), V1.get(b,('',''))[1]
    fy=ex[f]['fy'] if f in ex else f.split('_')[1]
    kind='NGX filing (doclib)' if '_n' in f else 'annual report/FS copy'
    return '%s FY%s audited annual report / financial statements - %s [%s]'%(BNAME[b],fy,kind,f), urlmap.get(f,'')
rows=[];src=[]
def S(b,y,var,val,unit,status,doc='',url='',page='',printed='',cdoc='',curl='',cpage='',cval='',note=''):
    src.append([BNAME[b],b,y,var,val,unit,status,doc,url,page,printed,cdoc,curl,cpage,cval,note])
UNIT={'TA':'NGN bn','TLV':'NGN bn','NPLR':'%','NPLV':'NGN bn','TCAR':'%','T1C':'%','OPEX':'NGN bn','OI':'NGN bn','CIR':'%','OPEFF':'index (0-100)','SP':'NGN','SOUT':'bn shares','MC':'NGN bn','PENT':'NGN m','GDPPC':'NGN (current LCU)','LnGDPPC':'ln NGN'}
recmap={}
for d in recs:
    b=RB.get(d['bank'])
    if b: recmap[(b,d['year'][:4],d['variable'])]=d
gdp={int(x['date']):x['value'] for x in wb if x['value']}
ngxm={(x['bank'],int(x['year'])):x for x in ngx}
VARS=['TA','TLV','NPLR','NPLV','TCAR','T1C','OPEX','OI','CIR','OPEFF','SP','SOUT','MC','PENT','GDPPC','LnGDPPC']
for b in BANKS:
    for y in range(2009,2027):
        row={'bank':BNAME[b],'id':b,'year':y,'period':'9M to 30 Sep 2026 (unaudited interim)' if y==2026 else 'FY to 31 Dec %d'%y}
        st={}
        def put(var,val,status,**kw):
            row[var]=val; st[var]=status; S(b,y,var,val,UNIT[var],status,**kw)
        if y<=2025:
            for var in ('TA','TLV'):
                d=R[(b,y,var)]; s=d.get('src') or {}; c=d.get('chk') or {}
                if d.get('value') is None: put(var,None,'missing',note=d['note']); continue
                doc,u=docinfo(s['file']); cd,cu=docinfo(c['file']) if c else ('','')
                put(var,round(d['value'],3),d['status'],doc=doc,url=u,page=s['page'],printed=s['line'],cdoc=cd,curl=cu,cpage=c.get('page',''),cval=round(c['val'],3) if c else '',note=('Group consolidated, first value column; ' if True else '')+s['role']+' column. '+d['note'])
            d=R[(b,y,'PAIR')]
            if d.get('value') is None:
                for var in ('OPEX','OI','CIR','OPEFF'): put(var,None,'missing',note=d['note'])
            else:
                s=d['src']; c=d.get('chk') or {}; doc,u=docinfo(s['file']); cd,cu=docinfo(c['file']) if c else ('','')
                x=s['x'] if s['role']=='current' else s['x']
                op,oi=s['val']; cir=100*op/oi
                pr='PBT: %s | OPEX lines: %s | IMPAIRMENT lines: %s%s'%(s['pbt_line'],' ; '.join(s['opex_lines']),' ; '.join(s['imp_lines']) or 'none',(' | ASSOC: '+' ; '.join(s['assoc_lines'])) if s['assoc_lines'] else '')
                nt='%s column. Inputs (NGN bn): PBT %.3f, opex %.3f, net impairment %.3f, share of associates %.3f. '%(s['role'],s['x']['pbt'],s['x']['opex'],s['x']['imp'],s['x']['assoc'])+d['note']
                if s.get('rep'): nt+=' | Statement also prints an operating-income line (%s) = %.3f'%(s.get('rep_line'),s['rep'])
                cv=('opex %.3f / OI %.3f'%tuple(c['val'])) if c else ''
                put('OPEX',round(op,3),d['status'],doc=doc,url=u,page=s['page'],printed=pr,cdoc=cd,curl=cu,cpage=c.get('page',''),cval=cv,note=nt)
                put('OI',round(oi,3),d['status'],doc=doc,url=u,page=s['page'],printed=pr,cdoc=cd,curl=cu,cpage=c.get('page',''),cval=cv,note='Derived: OI = PBT + opex + net impairment - share of associates. '+nt)
                put('CIR',round(cir,2),d['status'],doc=doc,url=u,page=s['page'],note='Computed 100 x OPEX / OI')
                put('OPEFF',round(100-cir,2),d['status'],doc=doc,url=u,page=s['page'],note='Computed 100 x (1 - OPEX/OI)')
            for var in ('NPLR','TCAR','T1C'):
                rr=recmap.get((b,str(y),var)) if y>=2024 else None
                if rr and rr.get('value') is not None and not NEWS.search(rr.get('url') or ''):
                    put(var,rr['value'],rr['status'],doc=rr['document'],url=rr['url'],page=rr['page'],printed=rr['printed'],note='Manually verified in task 1. '+(rr.get('note') or ''))
                    continue
                d=R[(b,y,var)]; s=d.get('src') or {}; c=d.get('chk') or {}
                if d.get('value') is None: put(var,None,'missing',note=d['note']); continue
                doc,u=docinfo(s['file']); cd,cu=docinfo(c['file']) if c else ('','')
                put(var,d['value'],d['status'],doc=doc,url=u,page=s['page'],printed=s['line'],cdoc=cd,curl=cu,cpage=c.get('page',''),cval=c.get('val',''),note='Auto-extracted from a line containing the ratio label; basis (group/bank) as printed. '+d['note'])
        else:
            E=e9.get(b,{}).get('R',{})
            for var in ('TA','TLV'):
                x=E.get(var)
                if x: put(var,round(x['cy'],3),'interim',doc=BNAME[b]+' unaudited interim FS 30 Sep 2026',url=Q3.get(b,''),page=x['page'],printed=x['line'],note='30 Sep 2026 balance (group). Single source.')
                else: put(var,None,'missing',note='no full 9M 2026 statement of financial position parsed' + (' (GTCO only published an abridged statement in the retrieved copy)' if b=='gtco' else ''))
            I=E.get('IS')
            if I and I.get('cy'):
                x=I['cy']; cir=100*x['opex']/x['oi']
                pr='PBT: %s | OPEX lines: %s | IMPAIRMENT lines: %s'%(I['pbt_line'],' ; '.join(I['opex_lines']),' ; '.join(I['imp_lines']) or 'none')
                nt='9M 2026 year-to-date column. Inputs (NGN bn): PBT %.3f, opex %.3f, net impairment %.3f, associates %.3f.'%(x['pbt'],x['opex'],x['imp'],x['assoc'])
                for var,val in (('OPEX',x['opex']),('OI',x['oi']),('CIR',cir),('OPEFF',100-cir)):
                    put(var,round(val,3 if var in('OPEX','OI') else 2),'interim',doc=BNAME[b]+' unaudited interim FS 30 Sep 2026',url=Q3.get(b,''),page=I['page'],printed=pr if var in ('OPEX','OI') else '',note=nt)
            else:
                for var in ('OPEX','OI','CIR','OPEFF'): put(var,None,'missing',note='9M 2026 income statement not available/parsed')
            for var in ('NPLR','TCAR','T1C'):
                rr=recmap.get((b,'2026',var))
                if rr and rr.get('value') is not None and not NEWS.search(rr.get('url') or ''):
                    put(var,rr['value'],'interim',doc=rr['document'],url=rr['url'],page=rr['page'],printed=rr['printed'],note='Manually verified in task 1. '+(rr.get('note') or ''))
                elif rr and rr.get('value') is not None:
                    put(var,None,'missing',note='Only a news report gives %s (%s: %s); not found in the 9M 2026 filing, so left blank'%(rr['value'],var,rr['url']))
                else: put(var,None,'missing',note='not printed in the retrieved 9M 2026 filing')
        # NPLV, PENT from task-1 records (2024-2026)
        for var in ('NPLV','PENT'):
            rr=recmap.get((b,str(y),var))
            if rr and rr.get('value') is not None and not NEWS.search(rr.get('url') or ''):
                put(var,rr['value'],'interim' if y==2026 else rr['status'],doc=rr['document'],url=rr['url'],page=rr['page'],printed=rr['printed'],note='Manually verified in task 1. '+(rr.get('note') or ''))
            elif rr and rr.get('value') is not None: put(var,None,'missing',note='news-only value %s (%s) not confirmed in filings'%(rr['value'],rr['url']))
            else: put(var,None,'missing',note=('not compiled for this year: requires manual reading of the credit-risk note (Stage 3 gross loans)' if var=='NPLV' else 'not compiled for this year: requires manual reading of the contraventions/penalties note in the annual report'))
        # market data
        m=ngxm.get((b,y))
        dt={2014:'31-12-2014',2015:'29-12-2015',2016:'30-12-2016',2017:'29-12-2017',2018:'31-12-2018',2019:'31-12-2019',2020:'31-12-2020',2021:'31-12-2021',2022:'30-12-2022',2023:'29-12-2023',2024:'31-12-2024',2025:'31-12-2025',2026:'30-09-2026'}.get(y)
        if not m or y<2014:
            for var in ('SP','SOUT','MC'): put(var,None,'missing',note='NGX daily price/shares lists before 2014 are not online (doclib returns 404); not taken from secondary sources')
        else:
            us='https://doclib.ngxgroup.com/DownloadsContent/DAILY%20SUMMARY%20FOR%20'+dt+'.pdf'; ush='https://doclib.ngxgroup.com/DownloadsContent/SHARES%20OUTSTANDING%20FOR%20'+dt+'.pdf'
            ist='interim' if y==2026 else None
            sp=m.get('sum_price') or m.get('sh_price')
            two=m.get('sum_price') and m.get('sh_price') and abs(m['sum_price']-m['sh_price'])<0.006
            put('SP',sp,ist or ('verified twice' if two else 'single source'),doc='NGX Daily Summary '+dt,url=us,page=1,printed=m.get('sum_line') or '',cdoc='NGX Shares Outstanding list '+dt if m.get('sh_price') else '',curl=ush if m.get('sh_price') else '',cval=m.get('sh_price') or '',note='Closing price on last trading day of the period')
            if m.get('sh_shares'):
                put('SOUT',round(m['sh_shares']/1e9,6),ist or 'single source',doc='NGX Shares Outstanding list '+dt,url=ush,page='',printed=m.get('sh_line') or '',note='Listed shares outstanding')
            else: put('SOUT',None,'missing',note='NGX shares-outstanding list for this date not available')
            mc=(m['sum_mc_m']/1000) if m.get('sum_mc_m') else (m['sh_mc']/1e9 if m.get('sh_mc') else None)
            if mc:
                two=m.get('sum_mc_m') and m.get('sh_mc') and abs(m['sum_mc_m']*1e6-m['sh_mc'])/m['sh_mc']<0.005
                put('MC',round(mc,3),ist or ('verified twice' if two else 'single source'),doc='NGX Daily Summary '+dt if m.get('sum_mc_m') else 'NGX Shares Outstanding list '+dt,url=us if m.get('sum_mc_m') else ush,printed=(m.get('sum_line') if m.get('sum_mc_m') else m.get('sh_line')) or '',cdoc='NGX Shares Outstanding list (price x shares)' if two else '',curl=ush if two else '',cval=round(m['sh_mc']/1e9,3) if two else '',note='Market capitalisation = price x listed shares as published by NGX')
            else: put('MC',None,'missing',note='NGX list for this date has no market-cap column and the shares list is unavailable')
        if y in gdp:
            put('GDPPC',round(gdp[y],2),'single source',doc='World Bank WDI NY.GDP.PCAP.CN (GDP per capita, current LCU), Nigeria',url='https://api.worldbank.org/v2/country/NGA/indicator/NY.GDP.PCAP.CN?format=json',page='',printed='%s %s'%(y,gdp[y]),note='Country-level; same for all banks. WDI last updated 2026-11-11')
            put('LnGDPPC',round(math.log(gdp[y]),6),'single source',doc='computed',note='ln(GDPPC)')
        else:
            put('GDPPC',None,'missing',note='WDI has no 2026 value; forecasts not used'); put('LnGDPPC',None,'missing',note='no GDPPC')
        row['st']=st; rows.append(row)
wbk=Workbook(); ws=wbk.active; ws.title='Data'
hdr=['Bank','Bank_ID','Year','Period']+['%s (%s)'%(v,UNIT[v]) for v in VARS]+['%s_status'%v for v in VARS]
ws.append(hdr)
for r in rows: ws.append([r['bank'],r['id'],r['year'],r['period']]+[r.get(v) for v in VARS]+[r['st'].get(v) for v in VARS])
s2=wbk.create_sheet('Sources'); s2.append(['Bank','Bank_ID','Year','Variable','Value','Unit','Status','Primary document','URL','Page (PDF page)','Figure/line as printed','Cross-check document','Cross-check URL','Cross-check page','Cross-check value','Notes / reason if blank'])
CL=lambda v: re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]','',v) if isinstance(v,str) else v
for x in src: s2.append([CL(v) for v in x])
cov=wbk.create_sheet('Coverage')
STS=['verified twice','restated','single source','interim','missing']
cov.append(['Variable']+STS+['filled','total'])
cnt=collections.Counter((x[3],x[6]) for x in src)
for v in VARS: 
    a=[cnt[(v,s)] for s in STS]; cov.append([v]+a+[sum(a[:4]),sum(a)])
cov.append([]); bands=[(2009,2013),(2014,2019),(2020,2023),(2024,2025),(2026,2026)]
cov.append(['Filled share by year band']+['%d-%d'%b_ for b_ in bands])
for v in VARS:
    out=[v]
    for lo,hi in bands:
        xs=[x for x in src if x[3]==v and lo<=x[2]<=hi]; out.append('%d/%d'%(sum(1 for x in xs if x[4] is not None),len(xs)))
    cov.append(out)
cov.append([]); cov.append(['Filled cells by bank (bank-specific variables, 2009-2026)'])
for b in BANKS:
    xs=[x for x in src if x[1]==b and x[3] not in ('GDPPC','LnGDPPC')]; cov.append([BNAME[b],'%d/%d'%(sum(1 for x in xs if x[4] is not None),len(xs))])
json.dump([x for x in src],open(V2+'src_rows.json','w'),default=str)
for sh in (ws,s2,cov):
    for c in sh[1]: c.font=Font(bold=True); c.fill=PatternFill('solid',fgColor='DDEBF7')
    sh.freeze_panes='A2'

NOTES=[
('Purpose','New verified panel, 10 Nigerian banks, 2009-2026, built from primary documents only (annual reports / audited FS, NGX filings and daily lists, World Bank WDI). Thesis values were NOT used or copied. Governance variables (CGDI/DI, PIND, COMID and sub-scores) are deliberately excluded - a separate disclosure-index job covers them.'),
('Banks','Zenith, GTCO, Access, UBA, First HoldCo (FBN Holdings), Fidelity, Stanbic IBTC, FCMB, Sterling, plus Wema Bank Plc replacing Union Bank.'),
('Replacement bank: choice','Wema Bank Plc. Evidence: Wema FY2025 audited FS (NGX, doc 46582) total assets NGN 5,072,310,440 thousand (group, 31 Dec 2025; 31 Dec 2024: NGN 3,593,227,986 thousand). It is the largest remaining NGX-listed commercial bank outside the 9 retained banks and Union Bank (Polaris about NGN 2.06trn in its latest public statements 2023/Aug-2024; Keystone has no recent published FS found). Ecobank Nigeria Ltd is comparable or larger (NGN 4,996,605m at 30 Jun 2024, H1 2024 FS: https://www.ecobank.com/upload/publication/202408231228450955P2EEWCF9S/20240830015348122B.pdf) but it is an unlisted subsidiary of Ecobank Transnational, has no NGX price/shares/market cap and only a sparse public FS history for 2009-2026, so continuity (SP, SOUT, MC and annual reports for most years) forces Wema. This matches the bank chosen by the separate disclosure-index job.'),
('Reporting basis','All balance-sheet and income-statement values are the GROUP consolidated figures of the listed entity (first value column of the primary statement). Holding-company restructurings (GTCO 2021, Access Holdings 2022, Sterling Financial Holdings 2022, FBN Holdings/First HoldCo, Stanbic IBTC Holdings, FCMB Group) mean the listed entity changed for some banks; consolidated group figures are used throughout. Values are in NGN billions unless stated (converted from the thousands/millions printed in each statement; unit read from the statement header).'),
('TA','Total assets, statement of financial position, group, 31 Dec (30 Sep for 2026).'),
('TLV','NET loans and advances to customers, statement of financial position, group (gross loans are NOT used, to keep one basis for every bank-year).'),
('OPEX','Operating expenses as printed in the income statement: the "Total operating expenses"/"Operating expenses"/"Total expenses" line where the statement prints one; otherwise the sum of the expense lines printed between operating income and profit before tax: personnel/employee benefit, depreciation, amortisation, operating lease/rent, general and administrative, other operating expenses, NDIC/AMCON levies, insurance premium (deposit insurance). Impairment charges, interest/fee expenses and taxes are excluded.'),
('OI (operating income)','Operating income before impairment, derived from the same statement by the identity OI = Profit before tax + OPEX + Net impairment charge on financial assets - Share of profit of associates/JVs. Using the identity (rather than each bank\'s own "operating income" caption, which differs across banks and years) guarantees one definition for every bank-year. Where a statement also prints an operating-income line, it is recorded in Sources for comparison.'),
('CIR and OPEFF','CIR (%) = 100 x OPEX / OI. OPEFF = 100 x (1 - OPEX/OI) = 100 - CIR. OPEX, OI and the inputs (PBT, impairment, associates) are stored, so OPEFF can be recomputed exactly. CIR here is NOT the cost-to-income ratio each bank advertises (banks use differing denominators); it is a uniform recomputation. 2026 values use 9-month year-to-date figures.'),
('NPLR, TCAR, T1C','Ratios as printed (NPL ratio = non-performing/Stage 3/impaired loans to gross loans; TCAR = total capital adequacy ratio; T1C = tier 1 ratio). Pre-2024 values were machine-read from report text and are kept ONLY when the FY report and the next year\'s comparative print the same figure; single readings were left blank (the candidate figure and line are quoted in Sources for manual checking). 2024-2026 values come from the manually verified records of the earlier 2024-2026 job (primary documents only; news-only figures removed). Basis (bank vs group) is as printed and can differ between banks.'),
('NPLV, PENT','NPL amount (NGN bn, Stage 3/impaired gross loans) and regulatory penalties (NGN m, contraventions note) were compiled only where manually verified in the 2024-2026 job; other years need manual reading of the credit-risk and contraventions notes and are left blank.'),
('SP, SOUT, MC','NGX Daily Summary (price, market cap) and NGX Shares Outstanding lists for the last trading day of each year (2014: 31-12-2014; 2015: 29-12-2015; 2016: 30-12-2016; 2017: 29-12-2017; 2018-2021: 31-12; 2022: 30-12-2022; 2023: 29-12-2023; 2024-2025: 31-12; 2026: 30-09-2026). SOUT in billions of shares; MC in NGN bn = price x listed shares as published. NGX daily lists before 2014 are not online, so 2009-2013 market data are blank. For 2015 the shares list is unavailable and the summary has no market-cap column, so SOUT/MC 2015 are blank.'),
('GDPPC, LnGDPPC','World Bank WDI NY.GDP.PCAP.CN (GDP per capita, current local currency units), Nigeria, retrieved via the WDI API (last updated 2026-11-11); LnGDPPC = natural log. 2026 not yet published - blank.'),
('Status codes','verified twice = the FY report and the next year\'s report (comparative column) give the same figure (within 0.5%; 0.05 points for ratios). restated = the two disagree by <=25%; the LATER (restated) comparative figure is used consistently and the original is recorded in Sources. single source = only one report available/extracted (several copies of the same report do not count as a second source). interim = 9M 2026 unaudited figure. missing = blank, with the reason in Sources.'),
('Quality controls','Plausibility filters (e.g. loans between 5% and 95% of total assets; cost-to-income between 15% and 130%); single-source values that jump by more than about 2x against adjacent years were rejected; identical figures extracted for consecutive years were rejected (year attribution unclear); single-source cost-to-income values more than 25 points from the bank\'s verified median were rejected. Ratios equal to regulatory thresholds (5, 10, 15, 16%) were rejected as likely threshold text. Sources quotes the printed line and PDF page for every value.'),
('9M 2026 re-check','Fidelity 9M 2026 (NGX filing 48502) and First HoldCo 9M 2026 (NGX 48133/48134) interim FS were checked: neither prints an NPL ratio or a capital adequacy ratio. The earlier news-only figures (Fidelity NPL 9.85%; First HoldCo NPL 10.4%, CAR 18.6%) are therefore NOT used and those cells are blank. Balance sheet and income statement figures for both come from the filings. GTCO\'s 9M 2026 document retrieved is an abridged statement, so its 9M TA/loans/opex are blank.'),
('Caveats','Values were machine-read from pdftotext output of the PDFs, then reconciled across two reports; a manual spot-check against the printed statements is still advisable for single-source cells, especially pre-2014. Early years (2009-2011) mix Nigerian GAAP and IFRS (IFRS adoption 2012); 2011 comparatives in 2012 reports are IFRS-restated and are used where available. First HoldCo 2015-2016 NGX filings are scanned images (no text). Pre-2012 reports for several banks could not be found online.'),
]
ns=wbk.create_sheet('Notes'); ns.append(['Topic','Note'])
for t,n in NOTES: ns.append([t,n])
ns.column_dimensions['A'].width=28; ns.column_dimensions['B'].width=160
for c in ns[1]: c.font=Font(bold=True)
for row in ns.iter_rows(min_row=2):
    row[1].alignment=Alignment(wrap_text=True,vertical='top')
wbk._sheets.insert(2,wbk._sheets.pop(wbk._sheets.index(cov)))
wbk.save('/workspace/kurohana-data/verified_panel_2009_2026.xlsx')
for v in VARS: print(v,[cnt[(v,s)] for s in STS])
