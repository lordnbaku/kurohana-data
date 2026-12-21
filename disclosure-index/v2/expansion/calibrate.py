import csv,json,sys,collections,os
sys.path.insert(0,'/workspace/kbgdi-v2-expansion')
import importlib,engine; importlib.reload(engine)
G='/workspace/kurohana-data-repo/panel/governance/'
S=[s for s in csv.DictReader(open(G+'kbgdi_bank_year_summary.csv')) if s['status']=='scored' and s['bank'] not in ('wema','unity','jaiz','skye','ecobankng','afribank','bankphb','finbank','intercontinental','oceanic','spring') and not (s['bank']=='diamond' and s['year']=='2009')]
L={}
for r in csv.DictReader(open(G+'kbgdi_items_long.csv')): L[(r['bank'],r['year'],r['item'])]=r
PG='/workspace/kurohana-data/gov_p2/pages/'
agree=collections.defaultdict(lambda:[0,0,0,0,0]) # n, match, fp(machine1 human0), fn(machine0 human1), 
res={}
only=sys.argv[1:] 
from multiprocessing import Pool
def work(s):
    doc=s['document']; p=PG+doc+'.json'
    if not os.path.exists(p): return (s,None)
    return (s,engine.score_doc(json.load(open(p)),int(s['year'])))
with Pool(8) as pool: outs=pool.map(work,S,chunksize=1)
for s,R in outs:
    if R is None: print('nodoc',s['document']); continue
    res[(s['bank'],s['year'])]=R
    for it,v in R.items():
        h=L[(s['bank'],s['year'],it)]['score']
        a=agree[it]; a[0]+=1
        if str(v['score'])==h: a[1]+=1
        elif v['score']==1: a[2]+=1
        else: a[3]+=1
print('item n agree% FP FN')
tot=0;m=0
for it,a in sorted(agree.items()):
    tot+=a[0];m+=a[1]
    print(it,a[0],round(100*a[1]/a[0]),a[2],a[3])
print('overall',round(100*m/tot,1))
import pickle; pickle.dump({k:{i:(v['score'],v['flag']) for i,v in R.items()} for k,R in res.items()},open('/workspace/kbgdi-v2-expansion/cal.pkl','wb'))
