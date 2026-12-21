import sys,json; sys.path.insert(0,'/workspace/kbgdi-v2-work')
from lib import *
from view import comp
L=long()
def q(t,m,w=130): return '… '+t[max(0,m.start()-w):m.end()+w].strip()
def firstmatch(doc,pat,flags=re.I,maxp=None,ctxfilter=None):
    pg=pages(doc); p=re.compile(pat,flags)
    for i,t in enumerate(pg[:maxp] if maxp else pg):
        for m in p.finditer(t):
            if ctxfilter and not re.search(ctxfilter,t[max(0,m.start()-300):m.end()+300],re.I): continue
            return i+1,q(t,m)
    return None
SEP=r"(?:(?:separat\w+|segregat\w+|distinct)\W+(?:\w+\W+){0,3}(?:roles?|positions?|offices?|functions?|powers|responsibilit\w+)\W+(?:\w+\W+){0,4}(?:chairman|chief executive|managing director)|(?:chairman|chief executive|managing director)[^.]{0,120}(?:roles?|positions?|offices?|functions?|powers)[^.]{0,60}(?:are|is|remain\w*|being|been)[^.]{0,30}(?:separate|distinct|different|segregated|held by different|assumed by different|performed by different)|(?:chairman|chief executive|managing director)[^.]{0,80}(?:are|is|be)\W+(?:\w+\W+){0,3}(?:different (?:persons|individuals|people)|separate (?:persons|individuals))|separate[^.]{0,30}(?:roles?|positions?|offices?)[^.]{0,40}(?:chairman|chief executive|managing director))"
FAM=r"(?:(?:no|none of the|not)\W+(?:\w+\W+){0,6}(?:directors?|board members?|members of the board)[^.]{0,80}(?:is |are |was |were )?(?:related|relationship|relative|family)|(?:directors?|board members?)[^.]{0,60}(?:is|are)\W+not\W+(?:\w+\W+){0,3}related (?:to|with)|extended famil\w+|famil(?:y|ies)\W+(?:\w+\W+){0,3}(?:relationship|ties|members?)\W+(?:\w+\W+){0,6}(?:board|directors?)|(?:board|directors?)\W+(?:\w+\W+){0,8}famil(?:y|ial) (?:relationship|ties|members?)|(?:no|not|none)\W+(?:\w+\W+){0,4}(?:related|relationship)\W+(?:\w+\W+){0,4}(?:among|between|with)\W+(?:\w+\W+){0,3}(?:directors?|board))"
FIT=r"(?:fit[- ](?:and|&)[- ]proper|(?:CBN|Central Bank)[^.]{0,200}(?:approv\w*|clearance|cleared|no[- ]objection|vett\w*|screen\w*)[^.]{0,200}(?:directors?|board members?|appointments?)|(?:directors?|board members?|appointments?)[^.]{0,200}(?:approv\w*|clearance|cleared|no[- ]objection|vett\w*|screen\w*)[^.]{0,100}(?:CBN|Central Bank)|(?:approv\w*|clearance|cleared|no[- ]objection)[^.]{0,40}(?:of|from|by) the (?:CBN|Central Bank)[^.]{0,150}(?:appoint\w*|directors?))"
BCM=r"(?:board (?:information (?:technology|security)|IT|technology|digital|cyber\w*|fintech|ICT|IT and digital)[^.]{0,50}committee|(?:information technology|ICT|IT|digital|technology|cyber\w*|information security)[^.]{0,40}(?:board )?(?:steering )?committee of the board|committee[^.]{0,40}(?:information technology|cyber|information security|digital)|(?:cyber ?security|information security|information technology|fintech|digital (?:banking|transformation))[^.]{0,100}(?:experience|expertise|knowledge|background|career|skills)|(?:experience|expertise|knowledge|background)[^.]{0,80}(?:cyber ?security|information security|information technology|fintech))"
BCMSTRICT=r"(?:board (?:information (?:technology|security)|IT|technology|digital|cyber\w*|fintech|ICT|IT and digital)[^.]{0,50}committee|committee of the board[^.]{0,60}(?:technology|digital|cyber)|(?:technology|digital|cyber\w*|ICT|information security)[^.]{0,30}committee[^.]{0,40}(?:board|director))"
RSK=r"(?:chief compliance officer|head of compliance|compliance (?:unit|function|department|division|group|office)|compliance officer|(?:compliance|AML|anti-money laundering)[^.]{0,40}training|training[^.]{0,60}(?:compliance|AML|anti-money laundering))"
AUDL=r"(?:financially literate|financial literacy|financial(?:ly)? (?:expert|expertise|knowledgeable|competen)|financial (?:and|or) accounting (?:expertise|knowledge)|ability to read and understand financial statements)"
ACC=r"(?:chartered accountant|\bFCA\b|\bACA\b|\bICAN\b|\bANAN\b|\bFCCA\b|\bACCA\b|\bFCTI\b|certified (?:public )?accountant|professional accounting body)"
out={}
for k in KEYS:
    b,y=k; d=DOC[k]; fy=int(y); r={}
    # BSI-12
    a=firstmatch(d,SEP,maxp=220); f=firstmatch(d,FAM,maxp=220)
    if a and f: r['BSI-12']=(1,0,a[0],a[1]+' || '+f[1][:140],'chair/MD separation stated (p%d) and family/relationship statement (p%d)'%(a[0],f[0]))
    elif a or f:
        x=a or f; r['BSI-12']=(0,1,x[0],x[1],'only one of the two statements found (%s); rubric needs both -> 0, flagged'%('chair/MD separation' if a else 'no-family-relationship'))
    else: r['BSI-12']=(0,1,None,'','neither chair/MD separation nor family-relationship statement found; no evidence either way = 0 with flag (rubric)')
    # BSI-13
    x=firstmatch(d,FIT,maxp=260)
    if x: r['BSI-13']=(1,0 if re.search('fit[- ]and[- ]proper|CBN|Central Bank',x[1],re.I) else 1,x[0],x[1],'statement on CBN approval / fit-and-proper vetting of directors (p%d)'%x[0])
    else: r['BSI-13']=(0,1,None,'','no statement on CBN approval or fit-and-proper vetting found; N/A not applied because it could not be established that no director joined in the year')
    # BCM-07
    x=firstmatch(d,BCMSTRICT,maxp=260)
    if x: r['BCM-07']=(1,0,x[0],x[1],'board committee covering technology/digital/cyber/information security (p%d)'%x[0])
    else:
        x=firstmatch(d,BCM,maxp=260)
        if x: r['BCM-07']=(1,1,x[0],x[1],'director/committee text mentions ICT/cyber/information-technology/fintech expertise (p%d); weaker evidence, flagged'%x[0])
        else: r['BCM-07']=(0,0 if fy<2023 else 1,None,'','no board member or board committee identified with ICT/fintech/cyber expertise')
    # RSK-07
    x=firstmatch(d,RSK,maxp=300)
    if x: r['RSK-07']=(1,0,x[0],x[1],'compliance function / compliance officer or compliance training described (p%d)'%x[0])
    else: r['RSK-07']=(0,1,None,'','no compliance function or compliance training description found')
    # AUD-05
    x=None
    pg=pages(d)
    for i,t in enumerate(pg[:300]):
        for m in re.finditer(AUDL,t,re.I):
            if re.search(r'audit committee',t[max(0,m.start()-500):m.end()+500],re.I): x=(i+1,q(t,m)); break
        if x: break
    if x: r['AUD-05']=(1,0,x[0],x[1],'audit committee members stated to be financially literate / have financial expertise (p%d)'%x[0])
    else:
        for i,t in enumerate(pg[:300]):
            for m in re.finditer(ACC,t,re.I):
                if re.search(r'audit committee',t[max(0,m.start()-600):m.end()+600],re.I): x=(i+1,q(t,m)); break
            if x: break
        if x: r['AUD-05']=(1,1,x[0],x[1],'accounting qualification appears in the audit committee context (p%d); no explicit financial-literacy statement, flagged'%x[0])
        else: r['AUD-05']=(0,1,None,'','no financial-literacy/expertise statement or accountant member identified in the audit committee context')
    out['|'.join(k)]=r
json.dump(out,open('/workspace/kbgdi-v2-work/new5.json','w'))
from collections import Counter
for it in ['BSI-12','BSI-13','BCM-07','RSK-07','AUD-05']:
    c=Counter((v[it][0],v[it][1]) for v in out.values()); print(it,dict(c))
