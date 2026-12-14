import re,json,os
D='/workspace/kurohana-data/v2/ngx/'
dates={"2014":"31-12-2014","2015":"29-12-2015","2016":"30-12-2016","2017":"29-12-2017","2018":"31-12-2018","2019":"31-12-2019","2020":"31-12-2020","2021":"31-12-2021","2022":"30-12-2022","2023":"29-12-2023","2024":"31-12-2024","2025":"31-12-2025","2026":"30-09-2026"}
pat={'zenith':r'ZENITH (INTERNATIONAL )?BANK','gtco':r'GUARANTY TRUST','access':r'ACCESS (BANK|HOLDINGS)','uba':r'UNITED BANK FOR AFRICA','first':r'(FBN HOLDINGS|FIRST HOLDCO)','fidelity':r'FIDELITY BANK','stanbic':r'STANBIC IBTC HOLDINGS','fcmb':r'FCMB GROUP','sterling':r'STERLING (BANK|FINANCIAL)','wema':r'WEMA BANK'}
sym={'zenith':'ZENITHBANK','gtco':'GUARANTY|GTCO','access':'ACCESS|ACCESSCORP','uba':'UBA','first':'FBNH|FIRSTHOLDCO','fidelity':'FIDELITYBK','stanbic':'STANBIC','fcmb':'FCMB','sterling':'STERLNBANK|STERLINGNG','wema':'WEMABANK'}
num=lambda s: float(s.replace(',',''))
out=[]
def rd(p): return open(p,errors='ignore').read() if os.path.exists(p) else ''
for y,d in dates.items():
    S=rd(D+f'sum_{d}.txt'); L=rd(D+f'dol_{d}.txt'); H=rd(D+f'sh_{d}.txt')
    for b,p in pat.items():
        rec={'bank':b,'year':y,'date':d}
        # shares file
        for line in H.split('\n'):
            if re.search(p,line) and not re.search('FUND|ETF|BOND',line):
                m=re.search(r'0\.50\s+([\d,]+\.?\d*)\s+([\d,]{9,})\s+([\d,]+\.\d+)',line)
                if m: rec['sh_price']=num(m.group(1)); rec['sh_shares']=num(m.group(2)); rec['sh_mc']=num(m.group(3)); rec['sh_line']=re.sub(r'\s+',' ',line.strip())[:160]; break
        for line in S.split('\n'):
            if re.search(p,line) and not re.search('FUND|ETF|BOND|%',line):
                l=re.sub(r'\s+',' ',line.strip())
                m=re.match(r'^\d+ .*?(PLC\.?|COMPANY PLC|HOLDINGS PLC) ([\d,]+\.\d\d) ([\d,]+\.\d+) ',l)
                if m: rec['sum_mc_m']=num(m.group(2)); rec['sum_price']=num(m.group(3)); rec['sum_line']=l[:160]; break
                m=re.match(r'^.*?(PLC\.?) ([A-Z]+) (\d+) ([\d,]+\.\d+) ',l)
                if m: rec['sum_price']=num(m.group(4)); rec['sum_line']=l[:160]; break
        for line in L.split('\n'):
            l=re.sub(r'\s+',' ',line.strip())
            if re.match(r'^('+sym[b]+r') ',l) and ' 0.50 ' in l:
                rec['dol_line']=l[:160]; break
        out.append(rec)
json.dump(out,open('/workspace/kurohana-data/v2/ngx_parsed.json','w'),indent=0)
miss=[(r['bank'],r['year']) for r in out if 'sum_price' not in r and 'sh_price' not in r]
print(len(out),'nodata:',miss)
bad=[(r['bank'],r['year'],r.get('sum_price'),r.get('sh_price')) for r in out if r.get('sum_price') and r.get('sh_price') and abs(r['sum_price']-r['sh_price'])>0.001]
print('price mismatch sum vs sh:',bad)
nodol=[(r['bank'],r['year']) for r in out if 'dol_line' not in r]
print('no dol:',nodol)
