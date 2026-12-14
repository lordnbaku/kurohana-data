import re,os,json,sys
T='/workspace/kurohana-data/v2/txt/'
NUM=r'\(?-?[\d]{1,3}(?:[, ]\d{3})+(?:\.\d+)?\)?|\(?-?\d+\.\d+\)?|\(?\d{1,3}\)?'
def nums(line):
    # strip note refs: small ints right after label
    out=[]
    for m in re.finditer(r'\(?-?\d{1,3}(?:,\d{3})+(?:\.\d+)?\)?|\(?-?\d{1,3}(?: \d{3}){2,}\)?|\(?-?\d+\.\d+\)?',line):
        s=m.group(0); neg=s.startswith('(') or s.startswith('-')
        v=float(re.sub(r'[^\d.]','',s.replace(' ','')))
        out.append(-v if neg else v)
    return out
def unit(page):
    p=page.lower()
    if re.search(r"in thousands|n'000|₦'000|n’000|=n=.000|naira thousands|n '000|'000",p): return 1e-6
    if re.search(r"in millions|n'million|₦'million|n’million|n'm\b|millions of|naira millions|n 'million|₦ million|n million|n'mn",p): return 1e-3
    if re.search(r"in billions|n'billion|₦'billion|n’billion",p): return 1.0
    return None
def lab(l): return re.sub(r'\s+',' ',l.strip().lower())
def first_line(lines,rx,excl=None):
    for l in lines:
        s=lab(l)
        if re.match(rx,s) and (not excl or not re.search(excl,s)):
            n=nums(l)
            if len(n)>=1: return l,n
    return None,None
def extract(path):
    t=open(path,errors='ignore').read(); pages=t.split('\f'); R={}
    # SoFP
    for i,pg in enumerate(pages):
        lp=pg.lower()
        if not re.search(r'statement of financial position|balance sheet',lp): continue
        lines=pg.split('\n')
        l,n=first_line(lines,r'^total assets\b')
        if not l or len(n)<2: continue
        u=unit(pg) or unit(pages[i-1] if i else '')
        if not u: continue
        R['TA']=dict(cy=n[0]*u,py=n[1]*u,page=i+1,line=re.sub(r'\s+',' ',l.strip())[:180])
        l2,n2=first_line(lines,r'^(net )?loans and advances to customers\b',r'banks')
        if l2 and len(n2)>=2:
            # drop note number if first is small int
            vals=[x for x in n2 if abs(x)>=100] if len(n2)>2 else n2
            if len(vals)>=2: R['TLV']=dict(cy=vals[0]*u,py=vals[1]*u,page=i+1,line=re.sub(r'\s+',' ',l2.strip())[:180])
        break
    # Income statement
    for i,pg in enumerate(pages):
        lp=pg.lower()
        if not re.search(r'income statement|statement of profit or loss|statement of comprehensive income|profit and loss account',lp): continue
        lines=pg.split('\n')
        idx=[k for k,l in enumerate(lines) if re.match(r'^profit(/\(loss\))? before (income )?tax',lab(l)) and nums(l)]
        if not idx: continue
        u=unit(pg) or unit(pages[i-1] if i else '')
        if not u: continue
        body=lines[:idx[0]+1]
        def big(n): return [x for x in n if abs(x)>=100] if len(n)>2 else n
        pbt=big(nums(lines[idx[0]]))
        lo,no=first_line(body,r'^(total )?operating expenses\b|^total expenses\b|^operating expenses and',r'income|before')
        if not lo: continue
        no=big(no)
        imp=[];
        for l in body:
            s=lab(l)
            if re.search(r'impairment|credit loss|loan loss|allowance for',s) and not re.search(r'after|before|net interest income|operating income',s):
                n=big(nums(l))
                if len(n)>=2: imp.append((re.sub(r'\s+',' ',l.strip())[:140],n[0],n[1]))
        tot=[x for x in imp if 'total' in x[0].lower()]
        if tot: imp=tot
        ass=[big(nums(l)) for l in body if re.search(r'share of (profit|loss|results).*associate',lab(l)) and len(big(nums(l)))>=2]
        nii,_n=first_line(body,r'^net interest income\b',r'after|impairment')
        noi=None
        for l in body:
            s=lab(l)
            if re.match(r'^(total )?non.interest income\b|^operating income\b|^total operating income\b|^net operating income\b',s) and len(big(nums(l)))>=2: noi=(re.sub(r'\s+',' ',l.strip())[:140],big(nums(l))); break
        if len(pbt)<2 or len(no)<2: continue
        R['IS']=dict(page=i+1,unit=u,pbt=pbt[:2],pbt_line=re.sub(r'\s+',' ',lines[idx[0]].strip())[:160],opex=[abs(no[0]),abs(no[1])],opex_line=re.sub(r'\s+',' ',lo.strip())[:160],imp=imp,assoc=ass[0][:2] if ass else None,nii=(re.sub(r'\s+',' ',nii.strip())[:140],big(_n)[:2]) if nii else None,oi_line=noi)
        break
    # ratios
    for key,rx in [('NPLR',r'(npl ratio|non.performing loans? ratio|non.performing loans? to (total )?gross|impaired loans (and advances )?to gross|npl to (total |gross )?loans|stage 3 loans? ratio)'),('TCAR',r'(total capital adequacy ratio|^capital adequacy ratio|risk.weighted capital adequacy|total capital ratio|^car\b|capital adequacy ratio \(car\))'),('T1C',r'(tier ?(1|i) (capital )?(adequacy )?ratio|tier ?(1|i) car)')]:
        for i,pg in enumerate(pages):
            for l in pg.split('\n'):
                s=lab(l)
                if re.search(rx,s):
                    p=re.findall(r'(\d{1,3}(?:\.\d{1,2})?)\s?%',l)
                    if p:
                        R.setdefault(key,[]).append(dict(page=i+1,vals=[float(x) for x in p[:4]],line=re.sub(r'\s+',' ',l.strip())[:180]))
        if key in R: R[key]=R[key][:8]
    return R
out={}
cls=json.load(open('/workspace/kurohana-data/v2/classify.json'))
for r in cls:
    if r['fy'] and r['name_hits']>20 and r['chars']>50000 and not r['interim']:
        try: out[r['file']]=dict(bank=r['bank'],fy=r['fy'],R=extract(T+r['file']+'.txt'))
        except Exception as e: out[r['file']]=dict(bank=r['bank'],fy=r['fy'],err=str(e))
json.dump(out,open('/workspace/kurohana-data/v2/extract.json','w'))
n_ta=sum(1 for v in out.values() if 'R' in v and 'TA' in v['R']); n_is=sum(1 for v in out.values() if 'R' in v and 'IS' in v['R'])
print(len(out),'TA',n_ta,'IS',n_is)
