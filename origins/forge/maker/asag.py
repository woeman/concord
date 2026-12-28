# Asag, the sickness in the mountain, whose children are stones (Ninurta's Exploits, Sumer): python asag.py STAR
# He is a pile of boulders over something molten. Ten boulders are carved and painted once; every stone in him is one of those ten, turned,
# stretched and coloured by itself, so a hundred stones cost one picture. Each is rigid and rides one bone: they grind past each other.
import bpy,sys,os,time,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from clay import *
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);rng=np.random.default_rng(40+STAR);G_=lambda *c:np.array(c,float)/255;v3=lambda *a:np.array(a,float)
class P_:pass
P=P_();P.B=['root'];P.UP={'root':None};P.J={'root':v3(0,0,0)};J=P.J
def add(n,up,at):P.B.append(n);P.UP[n]=up;J[n]=np.array(at,float);return n
# ------------------------------------------------------------------ bones. Legs: where each leaves the body, its knee, its ankle and its foot
if STAR==1:
    HIPS=v3(0,.60,-.12);SP=[v3(0,.72,.0),v3(0,.76,.20)];HEAD=v3(0,.66,.46)
    LEG={k:(v3(m*.30,.60,z),v3(m*(.47),.36,z+dz),v3(m*.46,.12,z+dz*1.1)) for k,m,z,dz in (('FL',1,.30,.12),('FR',-1,.30,.12),('HL',1,-.42,-.06),('HR',-1,-.42,-.06))};RL=(.20,.155,.15)
elif STAR==2:
    HIPS=v3(0,1.24,-.02);SP=[v3(0,1.48,0),v3(0,1.80,.0)];HEAD=v3(0,2.10,.0)
    LEG={k:(v3(np.sin(a)*.27,1.14,np.cos(a)*.24-.02),v3(np.sin(a)*.56,.64,np.cos(a)*.50-.02),v3(np.sin(a)*.76,.15,np.cos(a)*.66-.02)) for k,a in (('FL',1.08),('FR',-1.08),('H',np.pi))};RL=(.25,.205,.19)
else:
    HIPS=v3(0,1.0,-.02);SP=[v3(0,1.25,0),v3(0,1.55,0)];HEAD=v3(0,1.95,-.02)
    LEG={k:(v3(np.sin(a)*.34,.92,np.cos(a)*.30-.02),v3(np.sin(a)*.54,.52,np.cos(a)*.46-.02),v3(np.sin(a)*.62,.14,np.cos(a)*.54-.02)) for k,a in (('FL',1.05),('FR',-1.05),('H',np.pi))};RL=(.27,.21,.20)
add('hips','root',HIPS);add('spine_01','hips',SP[0]);add('spine_02','spine_01',SP[1]);add('head','spine_02',HEAD)
for k,(a,b,c) in LEG.items():add(f'leg_{k}_1','hips',a);add(f'leg_{k}_2',f'leg_{k}_1',b);add(f'leg_{k}_3',f'leg_{k}_2',c)
SEG=[('hips',HIPS,HIPS+[0,.01,0],1.),('spine_01',SP[0],SP[1],1.),('spine_02',SP[1],HEAD,1.),('head',HEAD,HEAD+([0,.25,0] if STAR>1 else [0,-.02,.16]),1.)]+[q for k,(a,b,c) in LEG.items() for q in ((f'leg_{k}_1',a,b,1.),(f'leg_{k}_2',b,c,1.),(f'leg_{k}_3',c,c*[1,0,1]+v3(0,.03,0),1.))]
KIDS=[]
if STAR==2:
    KIDS=[(v3(.10,0,.80),.52),(v3(-.30,0,.92),.37),(v3(.46,0,1.0),.40),(v3(-.62,0,.18),.30),(v3(.70,0,-.10),.34)]
    for i,(p,h) in enumerate(KIDS):add(f'child_{i}','root',p);add(f'child_{i}_top',f'child_{i}',p+[0,h*.42,0])
ORB=[]
if STAR==3:     # two rings of stones round him, each turning about the middle of him on a pivot of its own
    C0=v3(0,1.42,0);ORB=[(.35,.72,1.05,.165),(1.45,.60,1.16,.12),(2.65,.76,1.02,.10),(3.70,.66,1.10,.175),(5.05,.74,1.06,.12),(.80,-.42,1.24,.175),(2.05,-.34,1.22,.12),(3.20,-.46,1.20,.15),(4.40,-.36,1.24,.165),(5.55,-.44,1.26,.13)]
    for i,o in enumerate(ORB):add(f'orb_{i}','root',C0)
    MAW=[(v3(-.40,1.60,.36),n_(v3(-.62,.10,.80)),.235,.26),(v3(.44,1.46,.36),n_(v3(.66,.02,.76)),.27,.24),(v3(-.06,1.13,.42),n_(v3(-.10,-.05,1.)),.245,.235),(v3(.30,.96,.38),n_(v3(.36,-.25,.95)),.125,.12),(v3(.02,1.45,-.44),n_(v3(.0,.05,-1.)),.27,.25)]      # centre, way it faces, half its width, half its height
    for i,(c,d,a,b) in enumerate(MAW):add(f'maw_{i}_a','spine_01' if c[1]<1.3 else 'spine_02',c-d*.16);add(f'maw_{i}_b','spine_01' if c[1]<1.3 else 'spine_02',c-d*.16)
FG=Figure(f'a{STAR}',P.B,P.J);NB=len(P.B);W1=lambda n:FG.bone(n,1)[0];ix=P.B.index;NZ=[Noise(20+i) for i in range(4)]
def nearest(p,sharp=9.,names=None):      # how much each bone holds a place, by how near its length is
    S_=[q for q in SEG if names is None or q[0] in names];D=[]
    for n,a,b,k in S_:d=b-a;t=np.clip(((p-a)@d)/(d@d),0,1);D.append(np.linalg.norm(p-a-t[:,None]*d,axis=1)*k)
    D=np.array(D).T;w=np.exp(-(D-D.min(1,keepdims=True))/D.mean()*sharp);W=np.zeros((len(p),NB))
    for j,(n,*_) in enumerate(S_):W[:,ix(n)]+=w[:,j]
    return W/W.sum(1,keepdims=True)
# ------------------------------------------------------------------ the ten boulders: six to look at closely, four small. Broken faces, worn edges, knobs and pits
def ball(k):
    import bmesh;b=bmesh.new();bmesh.ops.create_icosphere(b,subdivisions=k,radius=1);V=np.array([v.co for v in b.verts]);F=np.array([[v.index for v in f.verts] for f in b.faces]);b.free();return V,F
def boulder(s,faces):
    import fast_simplification as fs
    V,F=ball(6);r=np.random.default_rng(100+s);nr=thinned(n_(r.normal(size=(300,3))),.74,s);h=r.uniform(.78,1.0,len(nr));d=(V@nr.T)/h;k=15;R=1/(np.log(np.exp(np.clip(k*d,-40,60)).sum(1))/k);R=R/R.mean();R=np.minimum(1+.98*(R-1),1.22)      # flat faces with the edges worn off
    z=Noise(200+s);q=V*1.;c=n_(r.normal(size=(9,3)));kn=(np.exp(-((1-V@c.T)/r.uniform(.03,.10,9)))*r.uniform(.05,.13,9)).sum(1);R=R*(1+.05*z(q,.35,2))+kn+.035*z(q,.9,3)-.05*np.exp(-(z(q,.28)/.10)**2);V=V*R[:,None]
    v,f=fs.simplify(V.astype(f4),F.astype(np.int32),target_count=faces,agg=5);v,f=v.astype(float),f.astype(int);v-=v.mean(0);return v/np.abs(v).max(1).mean()/1.12,f
NF={1:(430,130),2:(400,120),3:(560,130)}[STAR];KIND=[boulder(s,NF[0] if s<6 else NF[1]) for s in range(10)];OFF=np.arange(10)*3.;now('boulders')
def rockface(p,n):      # river stone: grey, speckled, veined, pitted where water has sat, with old lichen
    a,b,c,e,g=NZ[0](p,.55,3),NZ[1](p,1.5,3),NZ[2](p,5.,2),NZ[3](p,14.,2),NZ[0](p+9,40.);cr=np.exp(-(NZ[1](p+5,.42,2)/.035)**2)*smooth(a,-.6,.5);cr2=np.exp(-(NZ[2](p+3,1.1,2)/.05)**2)*smooth(b,-.2,.9);st=NZ[3](np.c_[p[:,0]*.4,p[:,1]*3.2,p[:,2]*.4],1.7,3)
    pit=smooth(e+.4*c,1.0,1.9);li=smooth(NZ[0](p+21,.95,4)+.35*e,.75,1.35)*(n[:,1]>-.6);h=.030*b+.017*c+.008*e+.0035*g-.055*cr-.026*cr2-.022*pit+.012*st+.012*li*(1+.6*g)
    v=(.60+.085*a+.085*b+.055*c+.045*e+.035*g+.05*st)*(1-.62*cr)*(1-.36*cr2)*(1-.35*pit);C=v[:,None]*np.array([1.,.965,.90]);C=C*(1-.35*li[:,None])+np.array([.74,.74,.58])*(.85+.12*g+.1*e)[:,None]*.35*li[:,None];return np.clip(C*1.12,0,1),h*.9,None
V_=np.vstack([v+[o,0,0] for (v,f),o in zip(KIND,OFF)]);n0=np.r_[0,np.cumsum([len(v) for v,f in KIND])];F_=np.vstack([f+o for (v,f),o in zip(KIND,n0)]);KEY='silk|rock'
RM,RI,RUV=coat(FG,'rock',V_,F_,None,normals(V_,F_),rockface,n=2048,size=1024 if STAR<3 else 768,bumps=1024,rough=.62,cav=3.4,bump=1.15);RV=V_[RM];which=(RV[:,0]/3.+.5).astype(int);LIB=[]
for k in range(10):
    m=which==k;i=np.where(m)[0];r_=np.full(len(RV),-1);r_[i]=range(len(i));f=r_[RI];f=f[(f>=0).all(1)];v=RV[i]-[OFF[k],0,0];LIB.append((v,f,RUV[i],normals(V_,F_)[RM[i]]))
now('painted');STONES=[]
WET={1:G_(120,108,90),2:G_(112,98,82),3:G_(120,104,86)}[STAR];MOSS=G_(120,122,40)
def turn(r):q=r.normal(size=4);q/=np.linalg.norm(q);w,x,y,z=q;return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def stone(c,r,W,ax=None,flat=1.,big=None,moss=1.,tone=1.,seed=None):      # one boulder at c, about r across, flattened along ax
    s=np.random.default_rng(seed) if seed is not None else rng;k=int(s.integers(0,6) if (big if big is not None else r>.085) else s.integers(6,10));v,f,uv,n=LIB[k];R=turn(s);S_=1+s.uniform(-.14,.16,3);v=(v*S_)@R.T;n=n_((n/S_)@R.T)
    if ax is not None:ax=n_(np.asarray(ax,float));v=v-np.outer(v@ax,ax)*(1-flat);n=n_(n+np.outer(n@ax,ax)*(1/flat-1))
    STONES.append(dict(c=np.array(c,float),r=float(r),V=c+v*r,F=f,U=uv,N=n,W=W1(W) if isinstance(W,str) else W,moss=moss,tone=tone*s.uniform(.80,1.16),hue=s.normal(0,.03)))
def scattered(sdf,lo,hi,gap,n=60000,seed=1):      # points spread evenly over the outside of a solid, no nearer than gap(p)
    r=np.random.default_rng(seed);p=lo+r.random((n,3))*(np.array(hi)-lo)
    for _ in range(5):d=sdf(p);g=facing(sdf,p,.006);p=p-g*d[:,None]*.95
    p=p[np.abs(sdf(p))<.01];g=gap(p);o=np.argsort(-g+r.normal(size=len(g))*.02);p,g=p[o],g[o];T=cKDTree(p);dead=np.zeros(len(p),bool);keep=[]
    for i in range(len(p)):
        if not dead[i]:keep.append(i);dead[T.query_ball_point(p[i],g[i])]=True
    return p[keep],facing(sdf,p[keep],.02),g[keep]
def legs(p,grow=0.):
    d=None
    for a,b,c in LEG.values():
        l=join(cap(p,a,b,RL[0]+grow,RL[1]+grow),cap(p,b,c*[1,0,1]+v3(0,.10,0),RL[1]+grow,RL[2]+grow),.05);d=l if d is None else join(d,l,.06)
    return d
if STAR==1:soul=lambda p:join(join(ell(p,(0,.74,-.10),(.44,.36,.60)),ell(p,(0,.70,.42),(.33,.28,.27)),.10),legs(p,-.055),.07)
elif STAR==2:soul=lambda p:join(join(cap(p,v3(0,1.26,-.01),v3(0,1.88,.0),.40,.27),cap(p,v3(0,1.8,0),v3(0,2.24,-.02),.27,.14),.08),legs(p,-.055),.12)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'asag_pile.py' if STAR<3 else 'asag_cliff.py')).read())
# ------------------------------------------------------------------ the stones: drop what is buried in another stone of the same bone, then moss on top, wet below
cs=np.array([s['c'] for s in STONES]);T=cKDTree(cs);tot=0
for i,s in enumerate(STONES):
    V,F=s['V'],s['F'];hid=np.zeros(len(V))
    for j in T.query_ball_point(s['c'],s['r']*2.4+.05):
        if j!=i:o=STONES[j];same=o['W'].argmax()==s['W'].argmax();hid=np.maximum(hid,(np.linalg.norm(V-o['c'],axis=1)<o['r']*(.80 if same else .45))*1.)
    if s.get('keep'):hid*=0
    elif STAR<3:hid=np.maximum(hid,(soul(V)<(-.035 if STAR==2 else -.035-.10*np.exp(-((V[:,2]-.34)/.14)**4)))*1.)
    F=F[hid[F].min(1)<.5]
    if not len(F):continue
    up=s['N'][:,1];m=np.clip(smooth(up+.42*NZ[0](V,3.2,3)+.20*NZ[1](V,14.),.42,1.05)*s['moss']*smooth(NZ[2](V,.9),-1.,.5),0,1);damp=1-.32*smooth(V[:,1],.42,.05);C=WET*s['tone']*np.array([1+s['hue'],1,1-s['hue']*1.4])*(1+.10*NZ[3](V,2.2))[:,None]*damp[:,None];C=C*(1-.80*m[:,None])+MOSS*(.86+.24*NZ[1](V,9.))[:,None]*.80*m[:,None];u=np.unique(F);r_=np.zeros(len(V),int);r_[u]=range(len(u));FG.put(KEY,V[u],r_[F],s['U'][u],s['W'],C[u],s['N'][u]);tot+=len(F)
now(f'{len(STONES)} stones, {tot} faces')
if not os.environ.get('QUICK'):settle(FG,14,.20,.24,skip=('silk|eye','silk|lava','silk|throat'))
FG.out();json.dump(dict(up=P.UP,order=P.B,legs=list(LEG),kids=len(KIDS),orbs=[list(o) for o in ORB],maws=MAWS if STAR==3 else []),open(FG.tag+'-bones.json','w'));now('done')
