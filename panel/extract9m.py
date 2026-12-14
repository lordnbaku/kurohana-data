import sys,json,re
sys.argv.append('noannual')
src=open('/workspace/kurohana-data/v2/extract2.py').read().split('import sys\nif')[0]
exec(src)
T1='/workspace/kurohana-data/txt/'
cfg={'access':('access_9m26_fs',0),'fcmb':('fcmb_9m26_fs',0),'first':('first_9m26_fs',1),'stanbic':('stanbic_9m26_fs',1),'sterling':('sterling_9m26_fs',0),'uba':('uba_9m26_fs',0),'zenith':('zenith_9m2026',1),'fidelity':('../v2/q3/fidelity_9m26',2),'wema':('../v2/q3/wema_9m26',1)}
out={}
for b,(f,c) in cfg.items():
    R=extract(T1+f+'.txt',cols=(c,None),allow_q=True)
    out[b]=dict(file=f,R=R)
    I=R.get('IS',{}); print(b, 'TA',round(R.get('TA',{}).get('cy',0),1),'TLV',round(R.get('TLV',{}).get('cy',0),1),'p',R.get('TA',{}).get('page'),'| IS p',I.get('page'),I.get('cy'),I.get('cy_rep_oi'))
    print('    ',I.get('opex_lines'),I.get('imp_lines'))
json.dump(out,open('/workspace/kurohana-data/v2/extract9m.json','w'))
