# a human body from MakeHuman's public domain mesh and shaping controls (CC0, as packed in "anny" on PyPI): metres, y up, facing +z
import numpy as np,gzip,json,os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'mh/')
def base():
    V=[];T=[];F={};g=None
    for l in open(D+'3dobjs/base.obj'):
        s=l.split()
        if not s:continue
        if s[0]=='v':V.append(list(map(float,s[1:4])))
        elif s[0]=='vt':T.append(list(map(float,s[1:3])))
        elif s[0]=='g':g=s[1];F.setdefault(g,[])
        elif s[0]=='f':F[g].append([tuple(int(k or 0)-1 for k in (q+'/0').split('/')[:2]) for q in s[1:]])
    return np.array(V),np.array(T),F
def target(n):
    d=np.zeros((19158,3))
    for l in gzip.open(D+'targets/'+n+'.target.gz','rt'):
        s=l.split()
        if len(s)==4 and s[0]!='#':d[int(s[0])]=list(map(float,s[1:]))
    return d
def shape(mods):
    V,T,F=base();V=V.copy()
    for n,w in mods.items():
        for q in ([n.replace('*',c) for c in 'lr'] if '*' in n else [n]):V+=w*target(q)
    return V*.1,T,F
VG=json.load(open(D+'mesh_metadata/basemesh_vertex_groups.json'))
def joint(V,n):a,b=VG['joint-'+n][0];return V[a:b+1].mean(0)
def weights():
    w=json.load(open(D+'rigs/standard/weights.default.json'));return w['weights'] if 'weights' in w else w
