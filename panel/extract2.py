import re,os,json
T='/workspace/kurohana-data/v2/txt/'
def cells(line):
    parts=[p.strip() for p in re.split(r'\s{2,}|\t|\s\|\s',line.strip()) if p.strip()]
    pp=[]
    for p in parts:
        sp=p.split(' ')
        if len(sp)>1 and all(re.fullmatch(r'\(?-?[\d,]{3,}(\.\d+)?\)?',x) for x in sp): pp.extend(sp)
        else: pp.append(p)
    parts=pp
    lab=[];vals=[]
    for p in parts:
        q=p.replace('₦','').replace('N ','').strip()
        if re.fullmatch(r'\(?-?[\d,]+(\.\d+)?\)?|-+|–|nil',q,re.I):
            if re.fullmatch(r'-+|–|nil',q,re.I): vals.append(0.0); continue
            neg=q.startswith('(') or q.startswith('-')
            v=float(re.sub(r'[^\d.]','',q) or 0); vals.append(-v if neg else v)
        elif vals: vals.append(None)  # text after numbers
        else: lab.append(p)
    vals=[v for v in vals if v is not None]
    # note-ref column: odd count -> drop first
    if len(vals)>=3 and len(vals)%2==1 and abs(vals[0])<100: vals=vals[1:]
    return ' '.join(lab).lower(),vals
def unit(txt):
    p=txt.lower()
    if re.search(r"thousands|n'000|₦'000|n’000|₦’000|'000|n000|=n=.000",p): return 1e-6
    if re.search(r"millions?\b|n'm\b|₦'m\b|n’m\b|n'mn|₦m\b|nm\b",p): return 1e-3
    if re.search(r"billions?\b|n'bn|₦'bn|n’bn",p): return 1.0
    return None
OPX=r'personnel|staff cost|employee benefit|depreciation|amorti[sz]|rent expense|other operating expense|^operating expenses|^total operating expenses|general and admin|administrative expense|insurance premium|ndic|amcon|resolution cost|regulatory levies|levies|directors.{0,3} emolument|^total expenses|^other expenses|operating lease'
IMP=r'impairment|credit loss|loan loss|allowance for credit|provision for (credit|loan|risk)'
def extract(path,cols=(0,1),allow_q=False):
    t=open(path,errors='ignore').read(); pages=t.split('\f'); R={}
    for i,pg in [(i,pg) for pas in (0,1) for i,pg in enumerate(pages) if (pas==0)==bool(re.search(r'statements? of financial position|balance sheet',pg.lower()))]:
        lp=pg.lower()
        if 'TA' in R: break
        if re.search(r'segment|five.year|5.year|value added',lp): continue
        if not re.search(r'statements? of financial position|balance sheet',lp) and not (re.search(r'\n\s*total liabilities',lp) and re.search(r'total equity',lp)): continue
        ta=None;tl=None;tl2=None
        for l in pg.split('\n'):
            lab,v=cells(l)
            if ta is None and re.match(r'^total assets$',lab) and 2<=len(v)<=8 and all(x>=0 for x in v) and v[0]>0 and v[1]>0 and v[0]>=0.5*max(v): ta=(l,v)
            if tl is None and re.match(r'^(net )?loans and advances to customers?$|^loans and advances to customers? \(net\)$',lab) and len(v)>=2 and v[0]!=0: tl=(l,v)
            if tl2 is None and re.match(r'^loans and advances$',lab) and len(v)>=2 and v[0]!=0: tl2=(l,v)
        if not ta: continue
        if tl is None and tl2 is not None: tl=tl2
        u=unit(pg[:3000]) or unit(pages[i-1][-1500:] if i else '')
        if not u: continue
        R['TA']=dict(cy=ta[1][0]*u,py=ta[1][1]*u,page=i+1,line=re.sub(r'\s+',' ',ta[0].strip())[:180],unit=u)
        if tl: R['TLV']=dict(cy=tl[1][0]*u,py=tl[1][1]*u,page=i+1,line=re.sub(r'\s+',' ',tl[0].strip())[:180],unit=u)
        break
    for i,pg in enumerate(pages):
        lp=pg.lower()
        if not re.search(r'income statements?|statements? of profit or loss|statements? of comprehensive income|profit and loss account|statements? of profit and loss',lp) or re.search(r'segment|five.year|5.year|value added'+('' if allow_q else '|three months|quarter'),lp): continue
        lines=pg.split('\n'); parsed=[(l,)+cells(l) for l in lines]
        pi=[k for k,(l,lab,v) in enumerate(parsed) if re.match(r'^profit(\s*/\s*\(loss\))? before (windfall |minimum |income |and |, ?)*tax(es|ation)?',lab) and len(v)>=2 and len(v)<=8 and 'discontinued' not in lab and '%' not in l]
        if not pi: continue
        si=[k for k,(l,lab,v) in enumerate(parsed[:pi[0]]) if re.search(r'interest (and similar )?income|gross earnings',lab)]
        start=si[0] if si else 0
        body=parsed[start:pi[0]]
        u=unit(pg[:3000]) or unit(pages[i-1][-1500:] if i else '')
        if not u: continue
        tot=[x for x in body if re.match(r'^(total )?operating expenses$|^total expenses$|^total operating expenses',x[1]) and len(x[2])>=2]
        if tot: opl=[tot[0]]
        else: opl=[x for x in body if re.search(OPX,x[1]) and not re.search(r'fee and commission|interest expense|income|commission expense|tax|derecognition|amortised cost|fair value|net loss|net gain|revenue|%',x[1]+x[0]) and len(x[2])>=2]
        iml=[x for x in body if re.search(IMP,x[1]) and not re.search(r'after|before|amorti|depreciation|net interest income|operating income|intangible|property',x[1]) and len(x[2])>=2]
        itot=[x for x in iml if 'total' in x[1]]
        if itot: iml=itot[:1]
        asl=[x for x in body if re.search(r'share of .*associate|share of .*joint',x[1]) and len(x[2])>=2]
        if not opl: continue
        if len(opl)==1 and re.match(r'^other (operating )?expenses',opl[0][1]): continue
        def ssum(L,j): return sum(x[2][j] for x in L)
        res={}
        pbt=parsed[pi[0]][2]
        rol=[x for x in body if re.match(r'^(total )?operating income$|^net operating income$|^total income$|^operating income before impairment',x[1]) and len(x[2])>=2]
        res['rep_oi_line']=re.sub(r'\s+',' ',rol[0][0].strip())[:140] if rol else None
        for j,tag in [(cols[0],'cy'),(cols[1],'py')]:
            if j is None or any(len(x[2])<=j for x in opl+iml+asl) or len(pbt)<=j: continue
            conv_neg=any(x[2][j]<0 for x in opl)
            op=ssum(opl,j); op=-op if op<0 else (op if all(x[2][j]>=0 for x in opl) else -op)
            iml2=[x for x in iml if not (conv_neg and x[2][j]>0 and x[2][j]>abs(pbt[j]))]
            im=(-ssum(iml2,j) if conv_neg else ssum(iml2,j)) if iml2 else 0.0
            res[tag+'_rep_oi']=abs(rol[0][2][j])*u if rol and len(rol[0][2])>j else None
            asc=ssum(asl,j) if asl else 0.0
            oi=pbt[j]+abs(op)+im-asc
            res[tag]=dict(opex=abs(op)*u,imp=im*u,assoc=asc*u,pbt=pbt[j]*u,oi=oi*u)
        R['IS']=dict(page=i+1,unit=u,cy=res.get('cy'),py=res.get('py'),rep_oi_line=res.get('rep_oi_line'),cy_rep_oi=res.get('cy_rep_oi'),py_rep_oi=res.get('py_rep_oi'),opex_lines=[re.sub(r'\s+',' ',x[0].strip())[:120] for x in opl],imp_lines=[re.sub(r'\s+',' ',x[0].strip())[:120] for x in iml],assoc_lines=[re.sub(r'\s+',' ',x[0].strip())[:100] for x in asl],pbt_line=re.sub(r'\s+',' ',parsed[pi[0]][0].strip())[:140])
        break
    for key,rx in [('NPLR',r'(npl ratio|non.performing loans? ratio|non.performing loans? to (total )?gross|impaired loans (and advances )?to gross|npl to (total |gross )?loans|stage 3 loans? ratio|non.performing loans? \(npl\) ratio)'),('TCAR',r'(total capital adequacy ratio|^capital adequacy ratio|risk.weighted capital adequacy|total capital ratio|capital adequacy ratio \(car\)|total regulatory capital expressed as a percentage)'),('T1C',r'(tier ?(1|i) (capital )?(adequacy )?ratio|tier ?(1|i) car\b)')]:
        for i,pg in enumerate(pages):
            for l in pg.split('\n'):
                s=re.sub(r'\s+',' ',l.strip().lower())
                if re.search(rx,s):
                    p=re.findall(r'(\d{1,3}(?:\.\d{1,2})?)\s?%',l)
                    if p: R.setdefault(key,[]).append(dict(page=i+1,vals=[float(x) for x in p[:4]],line=re.sub(r'\s+',' ',l.strip())[:180]))
        if key in R: R[key]=R[key][:10]
    return R
import sys
if 'noannual' in sys.argv: raise SystemExit
out={}
cls=json.load(open('/workspace/kurohana-data/v2/classify.json'))
for r in cls:
    if '_n' in r['file'] and r['chars']>5000 and not r['interim']:
        r['fy']=r['fy'] or int(r['file'].split('_')[1])
    if r['fy'] and ((r['name_hits']>20 and r['chars']>50000) or ('_n' in r['file'] and r['chars']>5000)) and not r['interim']:
        try: out[r['file']]=dict(bank=r['bank'],fy=r['fy'],R=extract(T+r['file']+'.txt'))
        except Exception as e: out[r['file']]=dict(bank=r['bank'],fy=r['fy'],err=str(e))
json.dump(out,open('/workspace/kurohana-data/v2/extract2.json','w'))
print(len(out),'TA',sum('TA' in v.get('R',{}) for v in out.values()),'TLV',sum('TLV' in v.get('R',{}) for v in out.values()),'IS',sum('IS' in v.get('R',{}) for v in out.values()),'NPLR',sum('NPLR' in v.get('R',{}) for v in out.values()),'TCAR',sum('TCAR' in v.get('R',{}) for v in out.values()))
