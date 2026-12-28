# Turns roster.txt into list.json (for the simulator) and champions.md (to read). python3 make.py
import json,collections as C
from pathlib import Path
here=Path(__file__).parent;L=[];realm=None;R={}
for l in (here/'roster.txt').read_text().splitlines():
    if not l or l[0]=='#':continue
    if l[0]=='@':realm,n,c=l[1:].split('|');R[realm]=(n,c);continue
    f=l.split('|');assert len(f)==14,(len(f),l[:60])
    i,name,cost,kind,role,rng,ab,sp,made,sure,src,a,b,c=f;sn,st=sp.split(': ',1)
    L.append(dict(id=i,name=name,cost=int(cost),realm=realm,kind=kind,role=role,range=int(rng),ab=dict(name=sn,type=ab,txt=st),made=made,sure=sure,source=src,stars=[a,b,c]))
(here/'list.json').write_text(json.dumps(L,ensure_ascii=False,indent=1))
n=lambda k:dict(C.Counter(x[k] for x in L))
assert len(L)==64 and len({x['id'] for x in L})==64
for r in R:
    q=[x for x in L if x['realm']==r];assert {x['cost'] for x in q}=={1,2,3,4,5} and sum(x['cost']==5 for x in q)==1,r
    assert max(C.Counter(x['role'] for x in q).values())<=2,(r,C.Counter(x['role'] for x in q))
print(n('cost'),n('kind'),n('role'),n('made'),n('sure'),C.Counter(x['ab']['type'] for x in L),sep='\n')
S={'told':'Told in an ancient or named text','shown':'Shown in ancient art, story unknown','later':'From a later tale than the civilisation','thin':'Evidence is thin'}
M={'old':'In Agora now','ours':'Made for Concord','new':'New'}
o=[(here/'intro.md').read_text().strip(),'']
for k,(name,country) in R.items():
    q=sorted([x for x in L if x['realm']==k],key=lambda x:x['cost']);o+=[f'## {name}, {country}','']
    for x in q:
        o+=[f"### {x['name']} · {x['cost']} coin{'s'*(x['cost']>1)}",f"{x['kind'].title()}, {x['role'].title()}. {M[x['made']]}. *{S[x['sure']]}.*",'',f"{x['source']}.",'',f"- **Spell, {x['ab']['name']}:** {x['ab']['txt']}.",*(f"- **{w}:** {t}." for w,t in zip(('One star','Two stars','Three stars'),x['stars'])),'']
(here/'champions.md').write_text('\n'.join(o)+'\n')
