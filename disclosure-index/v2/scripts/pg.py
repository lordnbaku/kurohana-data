import json,re,sys
# usage: pg.py doc 'regex' [pagelist like 80-100 or 5,6] [width]
doc=sys.argv[1]; pat=re.compile(sys.argv[2],re.I)
pages=json.load(open(f'/workspace/kurohana-data/gov_p2/pages/{doc}.json'))
rng=range(1,len(pages)+1)
if len(sys.argv)>3 and sys.argv[3]!='-':
    rng=[]
    for part in sys.argv[3].split(','):
        if '-' in part: a,b=part.split('-'); rng+=list(range(int(a),int(b)+1))
        else: rng.append(int(part))
w=int(sys.argv[4]) if len(sys.argv)>4 else 200
n=0
for p in rng:
    if p>len(pages): continue
    t=re.sub(r'\s+',' ',pages[p-1])
    for m in pat.finditer(t):
        print(f'p{p}: ...{t[max(0,m.start()-w):m.end()+w]}...'); n+=1
        if n>=12: sys.exit()
