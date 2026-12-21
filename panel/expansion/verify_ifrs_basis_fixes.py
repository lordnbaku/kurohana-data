
import openpyxl, re, collections, sys
OLD='/workspace/kurohana-data/merge/panel_before_ifrs_fixes.xlsx'
NEW=sys.argv[1]
o=openpyxl.load_workbook(OLD); n=openpyxl.load_workbook(NEW)
ok=True
def fail(*a):
  global ok; ok=False; print('FAIL',*a)
assert o.sheetnames==n.sheetnames, (o.sheetnames,n.sheetnames)
Do,Dn=o['Data'],n['Data']; So,Sn=o['Sources'],n['Sources']
H={c.value:c.column for c in Dn[1]}
assert Do.max_row==Dn.max_row and Do.max_column==Dn.max_column
assert [c.value for c in Do[1]]==[c.value for c in Dn[1]]
# expected change set in Data
exp=set()
def E(b,y,*cols): 
  for c in cols: exp.add((b,y,c))
for b,ys in {'uba':[2012,2014]+list(range(2020,2026)),'access':range(2021,2026),'first':[2019,2020,2021,2022,2023,2025],'sterling':[2024],'stanbic':[2018,2019,2022],'wema':[2024],'gtco':[2014,2015,2016]}.items():
  for y in ys:
    E(b,y,'NPLR (%)','NPLR_status')
    if not (b=='access' and y==2023): E(b,y,'NPLV (NGN bn)','NPLV_status')
for b,y in [('stanbic',2018),('stanbic',2019),('stanbic',2022),('gtco',2014),('gtco',2015),('gtco',2016),('sterling',2024)]: E(b,y,'NPLR_CBN (%)','NPLR_CBN_status')
E('stanbic',2025,'TCAR (%)','TCAR_status','T1C (%)','T1C_status'); E('fcmb',2025,'TLV (NGN bn)','TLV_status')
rowkey={r:(Dn.cell(r,2).value,Dn.cell(r,3).value) for r in range(2,Dn.max_row+1)}
changed=[]
for r in range(1,Dn.max_row+1):
  for c in range(1,Dn.max_column+1):
    a,b=Do.cell(r,c).value,Dn.cell(r,c).value
    if a!=b: changed.append((r,c,a,b))
cnt=collections.Counter()
for r,c,a,b in changed:
  k=(rowkey[r][0],rowkey[r][1],Dn.cell(1,c).value)
  if k not in exp: fail('unexpected Data change',k,a,b)
  col=Dn.cell(1,c).value
  typ={'NPLR (%)':'NPLR value','NPLR_status':'NPLR status','NPLV (NGN bn)':'NPLV value','NPLV_status':'NPLV status','NPLR_CBN (%)':'NPLR_CBN value','NPLR_CBN_status':'NPLR_CBN status','TCAR (%)':'TCAR value','TCAR_status':'TCAR status','T1C (%)':'T1C value','T1C_status':'T1C status','TLV (NGN bn)':'TLV value','TLV_status':'TLV status'}[col]
  cnt[typ]+=1
print('Data changed cells:',len(changed),dict(cnt))
unchanged_expected=[k for k in exp if not any((rowkey[r][0],rowkey[r][1],Dn.cell(1,c).value)==k for r,c,_,_ in changed)]
print('expected-but-unchanged Data cells (value/status identical to before):',sorted(unchanged_expected))
# Sources diff
Ho=[c.value for c in So[1]]; assert Ho==[c.value for c in Sn[1]]
oldrows={}
for r in range(2,So.max_row+1): oldrows[(So.cell(r,2).value,So.cell(r,3).value,So.cell(r,4).value)]=r
newrows={}
for r in range(2,Sn.max_row+1): newrows[(Sn.cell(r,2).value,Sn.cell(r,3).value,Sn.cell(r,4).value)]=r
added=[k for k in newrows if k not in oldrows]; removed=[k for k in oldrows if k not in newrows]
print('Sources rows added:',added,'removed:',removed)
if removed or len(newrows)!=len(range(2,Sn.max_row+1)): fail('sources key problem')
allowed_src=set()
datakeys={'NPLR (%)':'NPLR','NPLV (NGN bn)':'NPLV','NPLR_CBN (%)':'NPLR_CBN','TCAR (%)':'TCAR','T1C (%)':'T1C','TLV (NGN bn)':'TLV'}
for (b,y,col) in exp:
  if col in datakeys: allowed_src.add((b,y,datakeys[col]))
# FCMB/notes-only rows and Access 2023 NPLV note
allowed_src|={('fcmb',2024,'TCAR'),('fcmb',2025,'TCAR'),('fcmb',2026,'NPLR'),('fcmb',2024,'NPLR'),('fcmb',2025,'NPLR'),('fcmb',2024,'NPLV'),('fcmb',2025,'NPLV'),('access',2023,'NPLV')}
chg_src=set()
for k,r in oldrows.items():
  for c in range(1,18):
    if So.cell(r,c).value!=Sn.cell(newrows[k],c).value: chg_src.add(k); break
bad=[k for k in chg_src if k not in allowed_src]
print('Sources rows changed:',len(chg_src),' unexpected:',bad)
if bad: fail('unexpected Sources rows')
if set(added)!={(b,y,'NPLR_CBN') for (b,y) in [('stanbic',2018),('stanbic',2019),('stanbic',2022),('gtco',2014),('gtco',2015),('gtco',2016),('sterling',2024)]}: fail('unexpected added rows')
# every changed Data value cell has matching Sources row (value + status)
stcol={'NPLR':'NPLR_status','NPLV':'NPLV_status','NPLR_CBN':'NPLR_CBN_status','TCAR':'TCAR_status','T1C':'T1C_status','TLV':'TLV_status'}
vcol={v:k for k,v in datakeys.items()}
bad=0
for (b,y,col) in exp:
  if col not in datakeys: continue
  var=datakeys[col]; r=[rr for rr,kk in rowkey.items() if kk==(b,y)][0]
  dv=Dn.cell(r,H[col]).value; ds=Dn.cell(r,H[stcol[var]]).value
  sr=newrows.get((b,y,var))
  if sr is None: fail('no Sources row',b,y,var); continue
  sv,ss=Sn.cell(sr,5).value,Sn.cell(sr,7).value
  if var=='NPLR_CBN': ds_ok=True  # Data status is the basis label; Sources status is the verification status
  else: ds_ok=(ds==ss)
  if sv!=dv or not ds_ok: fail('Data/Sources mismatch',b,y,var,dv,sv,ds,ss)
  if not Sn.cell(sr,16).value or not Sn.cell(sr,11).value or not Sn.cell(sr,8).value or not Sn.cell(sr,10).value: fail('Sources row incomplete',b,y,var)
  bad+=0
# global consistency Data vs Sources (all rows) in new workbook
mism=0
for r in range(2,Dn.max_row+1):
  b,y=rowkey[r]
  for col,var in datakeys.items():
    sr=newrows.get((b,y,var))
    dv=Dn.cell(r,H[col]).value
    if sr is None:
      if dv is not None and var!='NPLR_CBN': mism+=1
    else:
      if dv!=Sn.cell(sr,5).value and not (dv is None and Sn.cell(sr,5).value is None): mism+=1; print('global mismatch',b,y,var,dv,Sn.cell(sr,5).value)
print('Data vs Sources value mismatches over all banks/years (NPLR,NPLV,NPLR_CBN,TCAR,T1C,TLV):',mism)
if mism: fail('global mismatch')
# NPLR/NPLV internal consistency for the 27 from Sources figure text
chk=0
for (b,y,col) in sorted(exp):
  if col!='NPLR (%)': continue
  sr=newrows[(b,y,'NPLR')]; fig=Sn.cell(sr,11).value
  m=re.search(r'numerator ([\d,]+) / gross loans ([\d,]+) = ([\d.]+)% -> ([\d.]+)%',fig); assert m,(b,y,fig[:200])
  num=float(m.group(1).replace(',','')); den=float(m.group(2).replace(',',''))
  r=[rr for rr,kk in rowkey.items() if kk==(b,y)][0]
  nplr=Dn.cell(r,H['NPLR (%)']).value; nplv=Dn.cell(r,H['NPLV (NGN bn)']).value
  if round(num/den*100,2)!=nplr: fail('NPLR arithmetic',b,y)
  div=1000000 if b in('wema','gtco') else 1000
  if not (b=='access' and y==2023):
    if abs(nplv-num/div)>5e-7: fail('NPLV != numerator',b,y,nplv,num/div)
  else:
    if abs(nplv*1000/ (den) *100 - nplr)>0.01: fail('Access2023 NPLV inconsistency')
  # implied ratio from NPLV and gross loans
  chk+=1
print('NPLR/NPLV arithmetic checked for',chk,'bank-years')
# Notes diff
No,Nn=o['Notes'],n['Notes']
chn=[r for r in range(1,No.max_row+1) if any(No.cell(r,c).value!=Nn.cell(r,c).value for c in (1,2))]
print('Notes rows modified:',chn,'new rows:',Nn.max_row-No.max_row)
if set(chn)-{66}-{r for r in range(1,No.max_row+1) if str(No.cell(r,1).value).startswith('NPLR_CBN: considered')}: fail('unexpected Notes modification')
# Coverage independent recount
Cn=n['Coverage']
vals=[[c for c in row] for row in Cn.iter_rows(values_only=True)]
txt={}
for row in vals:
  if row[0]: txt.setdefault(row[0],row)
rows=[[Dn.cell(r,c).value for c in range(1,Dn.max_column+1)] for r in range(2,Dn.max_row+1)]
names=[c.value for c in Dn[1]]
bad=0
for var in ['TA','TLV','NPLR','NPLV','TCAR','T1C','OPEX','OI','CIR','OPEFF','SP','SOUT','MC','PENT','GDPPC','LnGDPPC']:
  vi=[i for i,nm in enumerate(names) if nm.split(' (')[0]==var and not nm.endswith('_status')][0]
  si=[i for i,nm in enumerate(names) if nm==var+'_status'][0]
  st=collections.Counter(r[si] for r in rows); filled=sum(1 for r in rows if r[vi] is not None)
  row=txt[var][:8]
  exp_row=[var,st.get('verified twice',0),st.get('restated',0),st.get('single source',0),st.get('interim',0),st.get('missing',0),filled,len(rows)]
  if list(row)!=exp_row: fail('Coverage row',var,row,exp_row); bad+=1
  # status/value consistency: missing iff None
  for r in rows:
    if (r[vi] is None)!=(r[si]=='missing'): fail('status/value inconsistent',var,r[1],r[2],r[vi],r[si]); break
cb=[names.index('NPLR_CBN (%)'),names.index('NPLR_CBN_status')]
fc=sum(1 for r in rows if r[cb[0]] is not None); lab=collections.Counter(r[cb[1]] for r in rows)
print('Coverage row NPLR:',txt['NPLR'][:8],'NPLV:',txt['NPLV'][:8],'TCAR:',txt['TCAR'][:8],'T1C:',txt['T1C'][:8],'TLV:',txt['TLV'][:8])
print('NPLR_CBN filled:',txt['NPLR_CBN (%) filled / total'][:3],'recount',fc,'labels',dict(lab))
if txt['NPLR_CBN (%) filled / total'][1]!=fc: fail('CBN filled')
for k,v in lab.items():
  if k and k in txt and txt[k][1]!=v: fail('CBN label count',k)
# band + bank tables
bands=[(2009,2013),(2014,2019),(2020,2023),(2024,2025),(2026,2026)]
yi=names.index('Year')
for var in ['TA','TLV','NPLR','NPLV','TCAR','T1C','OPEX','OI','CIR','OPEFF','SP','SOUT','MC','PENT','GDPPC','LnGDPPC']:
  vi=[i for i,nm in enumerate(names) if nm.split(' (')[0]==var and not nm.endswith('_status')][0]
  # second occurrence in Coverage is the band row; find by scanning
  band_rows=[row for row in vals if row[0]==var and isinstance(row[1],str) and '/' in row[1]]
  e=['%d/%d'%(sum(1 for r in rows if a<=r[yi]<=b and r[vi] is not None),sum(1 for r in rows if a<=r[yi]<=b)) for a,b in bands]
  if list(band_rows[0][1:6])!=e: fail('band row',var,band_rows[0][1:6],e)
for bn in sorted(set(r[0] for r in rows)):
  sub=[r for r in rows if r[0]==bn]; f=sum(1 for r in sub for k in range(14) if r[4+k] is not None)
  rr=[row for row in vals if row[0]==bn and row[2] and 'bank-years' in str(row[2])]
  if not rr or rr[0][1]!='%d/%d'%(f,14*len(sub)): fail('bank row',bn,rr[:1],f)
print('VERIFICATION', 'PASS' if ok else 'FAIL')

