import json,re,math,collections
V2='/workspace/kurohana-data/v2/'
ex=json.load(open(V2+'extract2.json')); urlmap=json.load(open(V2+'urlmap.json'))
e9=json.load(open(V2+'extract9m.json')); recs=json.load(open('/workspace/kurohana-data/records.json'))
ngx=json.load(open(V2+'ngx_parsed.json')); wb=json.load(open(V2+'ngx/wb_cn.json'))[1]
BANKS=['zenith','gtco','access','uba','first','fidelity','stanbic','fcmb','sterling','wema']
BNAME={'zenith':'Zenith Bank Plc','gtco':'Guaranty Trust Holding Co Plc (GTBank Plc to 2020)','access':'Access Holdings Plc (Access Bank Plc to 2021)','uba':'United Bank for Africa Plc','first':'First HoldCo Plc (FBN Holdings Plc)','fidelity':'Fidelity Bank Plc','stanbic':'Stanbic IBTC Holdings Plc','fcmb':'FCMB Group Plc','sterling':'Sterling Financial Holdings Co Plc (Sterling Bank Plc to 2021)','wema':'Wema Bank Plc'}
YEARS=list(range(2009,2027))
# extra urls for v1 and 9M docs
V1URL={}
for r in recs:
    pass
def url(f):
    if f in urlmap: return urlmap[f]
    return V1URL.get(f,'')
def rel(a,b): return abs(a-b)/max(abs(a),abs(b),1e-9)
def docfy(f): return ex[f]['fy']
# ---------- candidate building
C=collections.defaultdict(list)
for f,d in ex.items():
    R=d.get('R',{}); b=d['bank']; fy=d['fy']
    if b not in BANKS: continue
    for v in ('TA','TLV'):
        if v in R:
            x=R[v]
            C[(b,fy,v)].append(dict(val=x['cy'],file=f,role='current',page=x['page'],line=x['line']))
            C[(b,fy-1,v)].append(dict(val=x['py'],file=f,role='comparative',page=x['page'],line=x['line']))
    if 'IS' in R:
        I=R['IS']
        for tag,yy,role in (('cy',fy,'current'),('py',fy-1,'comparative')):
            x=I.get(tag)
            if not x: continue
            C[(b,yy,'PAIR')].append(dict(val=(x['opex'],x['oi']),x=x,file=f,role=role,page=I['page'],pbt_line=I['pbt_line'],opex_lines=I['opex_lines'],imp_lines=I['imp_lines'],assoc_lines=I['assoc_lines'],rep=I.get(tag+'_rep_oi'),rep_line=I.get('rep_oi_line')))
    for v in ('NPLR','TCAR','T1C'):
        for h in R.get(v,[]):
            if h['vals']: C[(b,fy,v)].append(dict(val=h['vals'][0],file=f,role='current',page=h['page'],line=h['line']))
            if len(h['vals'])>=2: C[(b,fy-1,v)].append(dict(val=h['vals'][1],file=f,role='comparative',page=h['page'],line=h['line']))
PL={'TA':lambda v:30<=v<=150000,'TLV':lambda v:5<=v<=80000,'PAIR':lambda v:v[0]>=1 and v[1]>=1 and 0.15<=v[0]/v[1]<=1.3,
    'NPLR':lambda v:0<v<60 and v not in (5.0,10.0,15.0,16.0),'TCAR':lambda v:2<=v<=90 and v not in (5.0,10.0,15.0,16.0),'T1C':lambda v:2<=v<=90 and v not in (5.0,10.0,15.0,16.0)}
def same(var,a,b):
    if var=='PAIR': return rel(a[0],b[0])<=0.005 and rel(a[1],b[1])<=0.005
    if var in ('NPLR','TCAR','T1C'): return abs(a-b)<=0.051
    return rel(a,b)<=0.005
def clusters(var,cs):
    cl=[]
    for c in cs:
        for k in cl:
            if same(var,k[0]['val'],c['val']): k.append(c); break
        else: cl.append([c])
    # rank by number of distinct files
    cl.sort(key=lambda k:-len(set(c['file'] for c in k)))
    return cl
def best(var,cs):
    cl=clusters(var,cs)
    if not cl: return None,cl
    if len(cl)>1 and len(set(c['file'] for c in cl[0]))==len(set(c['file'] for c in cl[1])): return 'tie',cl
    return cl[0],cl
OUT={}  # (b,y,var)-> dict(value, status, src(list of cand), note)
def reconcile(b,y,var):
    cs=[c for c in C.get((b,y,var),[]) if PL[var](c['val'])]
    cur=[c for c in cs if c['role']=='current']; com=[c for c in cs if c['role']=='comparative']
    rejected=len(C.get((b,y,var),[]))-len(cs)
    if var in ('NPLR','TCAR','T1C'):
        cv=collections.Counter(); 
        for c in cur: cv[round(c['val'],2)]+=0
        curvals=set(round(c['val'],2) for c in cur); comvals=set(round(c['val'],2) for c in com)
        both=[v for v in curvals if any(abs(v-w)<=0.051 for w in comvals)]
        if len(both)==1:
            v=both[0]; s1=[c for c in cur if abs(c['val']-v)<=0.051]; s2=[c for c in com if abs(c['val']-v)<=0.051]
            return dict(value=v,status='verified twice',src=s1[0],chk=s2[0],note='FY%d report and FY%d report comparative agree'%(y,y+1))
        if len(both)>1: return dict(value=None,status='missing',note='ambiguous: several %s figures printed in both reports (%s); not resolved automatically'%(var,', '.join(map(str,sorted(both)))))
        if len(curvals)==1 and not com:
            c=cur[0]; return dict(value=c['val'],status='single source',src=c,note='only the FY%d report; no comparative found'%y)
        if len(comvals)==1 and not cur:
            c=com[0]; return dict(value=c['val'],status='single source',src=c,note='comparative column of FY%d report only'%(y+1))
        if cur or com: return dict(value=None,status='missing',note='conflicting %s figures in the reports (current: %s; next-year comparative: %s); left blank'%(var,sorted(curvals),sorted(comvals)))
        return dict(value=None,status='missing',note='ratio not found in the retrieved reports')
    bc,clc=best(var,cur); bm,clm=best(var,com)
    def fmt(k): return k[0]['val'] if var!='PAIR' else 'opex %.2f / OI %.2f'%k[0]['val']
    if bc and bc!='tie' and bm and bm!='tie':
        if same(var,bc[0]['val'],bm[0]['val']):
            return dict(value=bc[0]['val'],status='verified twice',src=bc[0],chk=bm[0],note='FY%d report and FY%d report comparative agree'%(y,y+1))
        d=max(rel(bc[0]['val'][0],bm[0]['val'][0]),rel(bc[0]['val'][1],bm[0]['val'][1])) if var=='PAIR' else rel(bc[0]['val'],bm[0]['val'])
        if d<=0.25:
            return dict(value=bm[0]['val'],status='restated',src=bm[0],chk=bc[0],note='restated in FY%d report comparative; originally reported %s in FY%d report (diff %.1f%%)'%(y+1,fmt(bc),y,d*100))
        return dict(value=None,status='missing',note='conflict: FY%d report %s vs FY%d comparative %s (diff %.0f%%) - likely different basis/unit; left blank'%(y,fmt(bc),y+1,fmt(bm),d*100))
    if bc and bc!='tie':
        n=len(set(c['file'] for c in bc))
        return dict(value=bc[0]['val'],status='single source',src=bc[0],note='FY%d report only (%d copy/copies agree); no next-year comparative extracted'%(y,n)+('; other copies disagree' if len(clc)>1 else ''))
    if bm and bm!='tie' and not cur:
        return dict(value=bm[0]['val'],status='single source',src=bm[0],note='comparative column of FY%d report only (FY%d report not available)'%(y+1,y))
    if bc=='tie' or bm=='tie': return dict(value=None,status='missing',note='copies disagree and cannot be resolved automatically; left blank')
    return dict(value=None,status='missing',note=('no usable statement extracted' if not rejected else 'only implausible extractions (rejected)'))
for b in BANKS:
    for y in range(2009,2026):
        for var in ('TA','TLV','PAIR','NPLR','TCAR','T1C'):
            OUT[(b,y,var)]=reconcile(b,y,var)
# TLV must be < TA
for b in BANKS:
    for y in range(2009,2026):
        t=OUT[(b,y,'TA')]; l=OUT[(b,y,'TLV')]
        if t['value'] and l['value'] and not (0.05*t['value']<=l['value']<=0.95*t['value']):
            OUT[(b,y,'TLV')]=dict(value=None,status='missing',note='extracted loans %.1f inconsistent with total assets %.1f; left blank'%(l['value'],t['value']))
# anomaly filters for single-source / restated amounts
def val(b,y,var):
    d=OUT.get((b,y,var)); 
    if not d or d.get('value') is None: return None
    v=d['value']; return v[0]/v[1] if var=='PAIR' else v
for var in ('TA','TLV'):
    for b in BANKS:
        for y in range(2009,2026):
            d=OUT[(b,y,var)]
            if d.get('value') is None or d['status']=='verified twice': continue
            nb=[val(b,yy,var) for yy in (y-1,y+1) if 2009<=yy<=2025 and val(b,yy,var)]
            if nb and all(not (0.5<=d['value']/n<=2.2) for n in nb):
                OUT[(b,y,var)]=dict(value=None,status='missing',note='extracted %.1f rejected: implausible jump vs adjacent years (%s); likely wrong table/unit'%(d['value'],', '.join('%.0f'%n for n in nb)))
        for y in range(2009,2025):
            d1=OUT[(b,y,var)]; d2=OUT[(b,y+1,var)]
            if d1.get('value') and d2.get('value') and rel(d1['value'],d2['value'])<0.0005 and 'verified' not in d1['status']+d2['status']:
                for yy in (y,y+1): OUT[(b,yy,var)]=dict(value=None,status='missing',note='identical figure extracted for %d and %d - year attribution uncertain; left blank'%(y,y+1))
import statistics
for b in BANKS:
    ver=[OUT[(b,y,'PAIR')]['value'] for y in range(2009,2026) if OUT[(b,y,'PAIR')].get('value') and OUT[(b,y,'PAIR')]['status']=='verified twice']
    med=statistics.median([100*v[0]/v[1] for v in ver]) if ver else None
    for y in range(2009,2026):
        d=OUT[(b,y,'PAIR')]
        if d.get('value') and d['status']=='single source' and med is not None:
            c=100*d['value'][0]/d['value'][1]
            if abs(c-med)>25: OUT[(b,y,'PAIR')]=dict(value=None,status='missing',note='single-source extraction gives cost-to-income %.1f%%, >25 points from this bank\'s verified median %.1f%%; not confirmable, left blank (opex %.2f / OI %.2f NGN bn from %s p%s)'%(c,med,d['value'][0],d['value'][1],d['src']['file'],d['src']['page']))
    for var in ('NPLR','TCAR','T1C'):
        for y in range(2009,2024):
            d=OUT[(b,y,var)]
            if d.get('value') is not None and d['status']=='single source':
                OUT[(b,y,var)]=dict(value=None,status='missing',note='only one auto-extracted figure (%s from %s p%s: "%s"); period/column attribution could not be confirmed by a second report, so left blank'%(d['value'],d['src']['file'],d['src']['page'],d['src']['line'][:140]))
json.dump({'|'.join(map(str,k)):v for k,v in OUT.items()},open(V2+'recon.json','w'),default=str)
cnt=collections.Counter((k[2],v['status']) for k,v in OUT.items())
for var in ('TA','TLV','PAIR','NPLR','TCAR','T1C'): print(var,{s:cnt[(var,s)] for s in ('verified twice','restated','single source','missing')})
