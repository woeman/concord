# The Gallu, officers of the underworld in Inana's Descent (Sumer): python gallu.py STAR      (KEEP=1 keeps the carved body, KEEP=2 its painting too)
import bpy,sys,os,time,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from person import *;from clay import *;from gear import *
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);rng=np.random.default_rng(70+STAR);KEEP=int(os.environ.get('KEEP') or 0)
FACE={'nose/nose-scale-vert-incr':.3,'nose/nose-scale-depth-incr':.25,'eyebrows/eyebrows-trans-forward':.6,'eyebrows/eyebrows-angle-down':.25,'cheek/*-cheek-bones-incr':.7,'cheek/*-cheek-volume-decr':.45,'chin/chin-width-incr':.5,'chin/chin-prominent-incr':.45,'chin/chin-height-incr':.25,'head/head-square':.25,'mouth/mouth-scale-horiz-incr':.15,'mouth/mouth-angles-down':.35}
big={1:.65,2:1.15,3:1.05}[STAR]
BODY={'neck/neck-scale-horiz-incr':.5*big+.2,'neck/neck-scale-depth-incr':.5*big,'torso/torso-vshape-incr':.75*big,'torso/torso-muscle-dorsi-incr':1.*big,'torso/torso-muscle-pectoral-incr':.95*big,'torso/torso-scale-depth-incr':.5*big-.1,'arms/*-upperarm-shoulder-muscle-incr':1.*big,'arms/*-upperarm-muscle-incr':1.15*big,'torso/torso-scale-horiz-incr':.6*big-.1,'arms/*-lowerarm-muscle-incr':1.1*big,'legs/*-lowerleg-muscle-incr':1.*big,'legs/*-upperleg-muscle-incr':.6*big,'stomach/stomach-tone-incr':.9}
P=Person(man(.2,{1:.10,2:.42,3:.40}[STAR],(.7,.3,0),FACE,BODY),head={1:1.12,2:1.06,3:1.10}[STAR],hand={1:1.22,2:1.32,3:1.40}[STAR]);J=P.J
CLAY={1:G_(186,168,144),2:G_(66,57,51),3:G_(60,53,50)}[STAR];EMBER=G_(255,112,28)
# ------------------------------------------------------------------ the body: his own shape in clay, with no ears and no eyes, only two holes pressed in with a thumb
MF=np.array(tri_([[c[0] for c in q] for q in P.F['body']]));S=P.S;V0=P.V;ex,ey,ez=(lambda E:(E.max(0)+E.min(0))/2)(S[np.unique([c[0] for q in P.F['helper-l-eye'] for c in q])])
EYE=[P.hd([m*ex,ey,ez]) for m in (1,-1)];hd_=lambda p:P.hd(p)
def carved():
    A=rings(V0,MF);hand=P.W[:,[i for i,b in enumerate(P.B) if b.startswith(('fist','index','thumb'))]].sum(1);head=P.W[:,[P.B.index('head'),P.B.index('jaw')]].sum(1);V=sharper(V0,MF,14,{1:.55,2:.85,3:.8}[STAR]*(1-.9*np.clip(hand*1.5,0,1))*(1-.9*head));N=normals(V,MF);t=bvh(V,MF);drop=np.zeros(len(V),bool)
    for i in np.unique(MF):
        if S[i][1]>.70 and S[i][2]>.03:h=t.ray_cast(tuple(V[i]+N[i]*.002),tuple(N[i]),.05);drop[i]=h[0] is not None and np.linalg.norm(S[i]-[0,.752,.12])<.05
    for m in (1,-1):drop|=np.linalg.norm(S-[m*ex,ey,ez],axis=1)<.0175
    drop|=(np.abs(S[:,0])>.068)&(S[:,1]>.745)&(S[:,1]<.862)&(S[:,2]>-.012)&(S[:,2]<.085)
    skin=flesh(V,MF,drop,soft=.0048);R=P.head
    def solid(p):
        d=skin(p)
        q=np.abs(p[:,0]);m=(p[:,1]>J['head'][1]-.02)&(np.abs(p[:,2]-EYE[0][2])<.09)
        if m.any():
            e=p[m].copy();e[:,0]=np.abs(e[:,0]);k=join(d[m],ell(e,EYE[0]-[0,0,.004],np.array([.0175,.0135,.0150])*R),.010);k=cut(k,cap(e,EYE[0]+[0,.001,.03],EYE[0]+[0,0,-.016],.0112*R,.0092*R),{1:.005,2:.004,3:.004}[STAR]);d[m]=k
        return d
    lo,hi=V.min(0)-.02,V.max(0)+.02;b=np.unique(MF);lo,hi=V[b].min(0)-.02,V[b].max(0)+.02;hi[1]=max(hi[1],1.86);v,f=carve(solid,lo,hi,.0045,{1:24000,2:24000,3:24000}[STAR]);return v,f,facing(solid,v),share(P.W,v,V0[b] if False else V0)
c_=f'/tmp/gallu-body{STAR}.pkl'
if KEEP and os.path.exists(c_):bv,bf,bn,bw=pickle.load(open(c_,'rb'))
else:bv,bf,bn,bw=carved();pickle.dump((bv,bf,bn,bw),open(c_,'wb'))
now(f'carved {len(bf)}');BF0=bf
FG=Figure(f'g{STAR}',P.B,P.J)
