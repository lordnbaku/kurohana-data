import re,os,json,collections
T='/workspace/kurohana-data/v2/txt/'
names={'zenith':'zenith','gtco':'guaranty','access':'access','uba':'united bank for africa','first':'(fbn|first bank|first holdco|firstholdco)','fidelity':'fidelity','stanbic':'stanbic','fcmb':'(fcmb|first city monument)','sterling':'sterling','wema':'wema'}
res=[]
for f in sorted(os.listdir(T)):
    if not f.endswith('.txt'): continue
    k=f[:-4]
    if not re.match(r'^[a-z]+_20[0-9][0-9]_(c|d|v|n)', k): continue
    bank,yr=k.split('_')[0],int(k.split('_')[1])
    t=open(T+f,errors='ignore').read(); pages=t.split('\f'); low=t.lower()
    yrs=collections.Counter(int(m) for m in re.findall(r'(?:31(?:st)?\s+december,?\s+|december\s+31,?\s+)(20[0-2]\d)',low))
    fy=yrs.most_common(1)[0][0] if yrs else None
    nm=len(re.findall(names[bank],low))
    ta=len(re.findall(r'^\s*total assets\s+[\(\d]',low,re.M))
    sep=len(re.findall(r'(nine|six|three) months|period ended',low))>len(re.findall(r'year ended',low))
    res.append(dict(file=k,bank=bank,target=yr,fy=fy,pages=len(pages),chars=len(t),name_hits=nm,ta_lines=ta,interim=sep,top=yrs.most_common(3)))
json.dump(res,open('/workspace/kurohana-data/v2/classify.json','w'))
ok=[r for r in res if r['fy']==r['target'] and r['name_hits']>20 and r['ta_lines']>0 and r['chars']>50000]
print(len(res),'usable',len(ok))
by=collections.defaultdict(list)
for r in ok: by[(r['bank'],r['target'])].append(r['file'])
print('bank-years with usable doc:',len(by))
miss=[(b,y) for b in names for y in range(2009,2026) if (b,y) not in by]
print('missing:',len(miss),miss)
