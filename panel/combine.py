import json,collections
ex=json.load(open('/workspace/kurohana-data/v2/extract2.json'))
C=collections.defaultdict(list)  # (bank,year,var) -> list of (value, file, role, page, line)
for f,d in ex.items():
    R=d.get('R',{}); b=d['bank']; fy=d['fy']
    for v in ('TA','TLV'):
        if v in R:
            C[(b,fy,v)].append((R[v]['cy'],f,'current',R[v]['page'],R[v]['line']))
            C[(b,fy-1,v)].append((R[v]['py'],f,'comparative',R[v]['page'],R[v]['line']))
    if 'IS' in R:
        I=R['IS']
        for tag,yy,role in (('cy',fy,'current'),('py',fy-1,'comparative')):
            x=I[tag]
            line='PBT: '+I['pbt_line']+' | OPEX lines: '+' ; '.join(I['opex_lines'])+' | IMPAIRMENT lines: '+(' ; '.join(I['imp_lines']) or 'none')+(' | ASSOC: '+' ; '.join(I['assoc_lines']) if I['assoc_lines'] else '')
            C[(b,yy,'OPEX')].append((x['opex'],f,role,I['page'],line))
            C[(b,yy,'OI')].append((x['oi'],f,role,I['page'],line))
            C[(b,yy,'PBT')].append((x['pbt'],f,role,I['page'],I['pbt_line']))
            C[(b,yy,'IMP')].append((x['imp'],f,role,I['page'],' ; '.join(I['imp_lines'])))
    for v in ('NPLR','TCAR','T1C'):
        for h in R.get(v,[]):
            vals=h['vals']
            if vals: C[(b,fy,v)].append((vals[0],f,'current(first % on line)',h['page'],h['line']))
            if len(vals)>=2: C[(b,fy-1,v)].append((vals[1],f,'comparative(second % on line)',h['page'],h['line']))
json.dump({'|'.join(map(str,k)):v for k,v in C.items()},open('/workspace/kurohana-data/v2/cands.json','w'))
def show(b,y,v):
    print(b,y,v,[(round(x[0],2),x[1],x[2]) for x in C.get((b,y,v),[])][:6])
for k in [('zenith',2025,'OPEX'),('zenith',2025,'OI'),('uba',2025,'OPEX'),('uba',2025,'OI'),('access',2019,'OPEX'),('access',2019,'OI'),('access',2018,'OI'),('gtco',2024,'TA'),('fidelity',2025,'TA'),('wema',2024,'TA'),('zenith',2024,'TCAR'),('gtco',2025,'NPLR')]: show(*k)
