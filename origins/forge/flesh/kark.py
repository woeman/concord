# The Karkadann, from his card paintings: python3 kark.py STAR
import bpy,sys;sys.path[:0]=['.','../bull']
from karkbody import *;from kit import *;import wear;from dump import G
from collections import defaultdict
STAR=int(sys.argv[1]);TAG=f'k{STAR}';G_=lambda *c:np.array(c,float)/255;rng=np.random.default_rng(STAR+40);nz=Noise(5);nz2=Noise(9)
g=G(f'../bull/kark-{STAR}.glb');Bn=[g.N[i]['name'] for i in g.j['skins'][0]['joints']];J={b:g.world(i)[:3,3].copy() for b,i in zip(Bn,g.j['skins'][0]['joints'])}
S,Hc,Rh,N0,N1,na=bodysdf(STAR);old={k:J[k].copy() for k in J}
for k,v in JN.items():J[k]=np.array(v,float)
H=lambda q:Hc+np.asarray(q,float)@Rh*HS;L_=lambda p:(p-Hc)@Rh.T/HS          # head units to world, and back
J['horn']=H((0,.55,1.20))
for k in Bn:       # the small bones follow the big one they hang from
    if k not in JN and k!='horn':
        p=g.par[g.j['skins'][0]['joints'][Bn.index(k)]];q=g.N[p]['name']
        if q in ('spine_01','spine_02','Croup_Cuirass'):J[k]=old[k]+[0,.10,0]
        elif k=='Beard':J[k]=H((0,-.55,.55))
        else:J[k]=J[q]+old[k]-old[q]
FG=Figure(TAG,Bn,J);ix=Bn.index
# ---------------------------------------------------------------- the flesh, in two parts that meet in a fold of the neck
seam=.262;isH=lambda c:((c-N0)@na>seam)&(c[:,1]>-.36)&(c[:,2]>.6)
def part(lo,hi,step,n,head):
    v,f=mesh(S,lo,hi,step,10**9);c=v[f].mean(1);k=isH(c);k=k if head else ~k|(((c-N0)@na<seam+.012)&(c[:,1]>-.36));f=f[k];u=np.unique(f);m=np.zeros(len(v),int);m[u]=range(len(u))
    import fast_simplification as fs;v,f=fs.simplify(v[u].astype('f4'),m[f].astype('i4'),target_count=n,agg=4);v=v.astype(float);return v,f,slope(S,v,.003)
bP,bF,bN=part((-.80,-.70,-1.10),(.36,.62,1.10),.0115,25000,False);hP,hF,hN=part((-.60,-.42,.66),(.45,.60,1.60),.0060,19000,True);print('carved',len(bF),len(hF),flush=True)
def chain(P):
    W=np.zeros((len(P),len(Bn)));x,y,z=P.T;t=(P-N0)@na;up=y>-.5
    k=[(-.62,'root'),(-.30,'spine_01'),(.10,'spine_02'),(.42,'spine_02')];zz=[a for a,_ in k];i=np.clip(np.searchsorted(zz,z)-1,0,2);u=smooth(z,np.array(zz)[i],np.array(zz)[i+1])
    for a in range(3):m=i==a;W[m,ix(k[a][1])]+=1-u[m];W[m,ix(k[a+1][1])]+=u[m]
    ln=np.linalg.norm(N1-N0);n=smooth(t,-.10,.10)[:,None];C=np.zeros_like(W);q=np.clip(t/ln,0,1);C[:,ix('neck_01')]=1-smooth(q,.15,.60);C[:,ix('neck_02')]=smooth(q,.15,.60)-smooth(q,.60,.98);C[:,ix('head')]=smooth(q,.60,.98);W=W*(1-n)+C*n
    for a,b,c in (('hind_leg_L_01','hind_leg_L_02','hind_leg_L_03'),('hind_leg_R_01','hind_leg_R_02','hind_leg_R_03'),('front_leg_L_01','front_leg_L_02','front_leg_L_03'),('front_leg_R_01','front_leg_R_02','front_leg_R_03')):
        A,B,D=J[a],J[b],J[c];d=cap(P,A+[0,.10,0],B,.13,.10);d=np.minimum(d,cap(P,B,D+[0,-.08,.03],.10,.11));sd=np.sign(A[0]+.24);o=smooth((x+.24)*sd,.02,.12);m=smooth(-d,-.13,.03)*smooth(-y,-.16,.22)*o;m=np.where(y<-.36,o*(d<.12),m)
        E=np.zeros_like(W);E[:,ix(a)]=1-smooth(-y,.30,.48);E[:,ix(b)]=smooth(-y,.30,.48)-smooth(-y,.53,.63);E[:,ix(c)]=smooth(-y,.53,.63);W=W*(1-m[:,None])+E*m[:,None]
    return W/W.sum(1,keepdims=True)
bW,hW=chain(bP),chain(hP)
trees=[bvh(bP,bF),bvh(hP,hF)];bA=ambient(bP,bN,None,trees,30,.20);hA=ambient(hP,hN,None,trees,30,.13)
def bending(P,N,F,it=1):
    import scipy.sparse as sp
    e=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);e=np.vstack([e,e[:,::-1]]);A=sp.csr_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(len(P),)*2);A.data[:]=1;D=np.asarray(A.sum(1)).ravel();q=(A@P)/D[:,None]-P;ed=np.asarray(np.linalg.norm(q,axis=1));o=-np.einsum('ij,ij->i',q,N)/np.sqrt(np.linalg.norm(np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]),axis=1).mean())
    for _ in range(it):o=.5*o+.5*(A@o)/D
    return o
bB,hB=bending(bP,bN,bF),bending(hP,hN,hF)
# ---------------------------------------------------------------- hide: plates of cracked skin, deep creases, dust, old scars
pal={1:dict(base=G_(134,102,80),pale=G_(178,142,112),dark=G_(58,38,30),blot=G_(112,78,60),scar=G_(150,62,50)),2:dict(base=G_(212,200,182),pale=G_(240,230,212),dark=G_(116,98,86),blot=G_(198,182,162),scar=G_(158,84,72)),3:dict(base=G_(60,52,52),pale=G_(112,98,92),dark=G_(22,18,20),blot=G_(52,44,46),scar=G_(110,40,30))}[STAR]
SC=[((.50,.34,.86),(.60,-.06,.60)),((.60,.10,.92),(.62,-.22,.52)),((.55,-.10,1.05),(.62,-.40,.62)),((.64,.02,.40),(.60,-.36,.30)),((.40,.44,.95),(.50,.12,1.00))] if STAR!=2 else [((.60,-.05,.70),(.62,-.26,.50)),((.62,-.02,.52),(.62,-.22,.36))]
SB=[((.20,.16,.30),(.20,-.10,.16)),((.20,.05,.40),(.20,-.16,.28)),((-.70,.10,.20),(-.70,-.12,.34)),((-.68,.16,-.30),(-.68,-.05,-.12)),((.18,.20,-.40),(.18,.02,-.22))]
def hide(P,N,A,B,Lg,n,tag,face):
    sh=P.shape[:2];p=P.reshape(-1,3);r=np.random.default_rng(3);cell=.0085 if face else .012;t,u=np.unique(np.floor(p/cell).astype(int),axis=0,return_index=True);se=p[u]+r.normal(size=(len(u),3))*cell*.32;D,_=cKDTree(se).query(p,2,workers=3);cr=((D[:,1]-D[:,0])/cell).reshape(sh);D=None
    W_=P+.012*np.stack([nz(P,9),nz2(P,9),nz(P+3,9)],-1);l=Lg[...,None]
    def ridg(f):
        a=nz(W_*[6,f,6],1,2);b=nz2(W_*[7,9,f],1,2)
        if face:q=((P-Hc)@Rh.T)+.010*np.stack([nz(P,14),nz2(P,14),nz(P+3,14)],-1);b=nz2(q*[9,12,f*1.2],1,2);a=nz(q*[9,f*1.2,14],1,2);b=np.where(nz(P,7)>.2,a,b);a=b
        return a*Lg+b*(1-Lg)
    r1,r2=ridg(38),ridg(80);c1=np.exp(-(r1/.17)**2);c2=np.exp(-(r2/.20)**2);m1,m2=nz(P,4,3),nz2(P,15,3);fi=nz(P,190,2);thick=smooth(nz(P,2.5,2),-.9,.6)
    pl=smooth(cr,.02,.30);h=.0012*pl-.0048*c1*(.35+.65*thick)-.0022*c2+.0014*m2+.0006*fi;sc=np.zeros(sh)
    q=((P-Hc)@Rh.T/HS) if face else P
    for a,b in (SC if face else SB):
        X=np.concatenate([np.abs(q[...,:1]),q[...,1:]],-1) if face else q;d=cap(X.astype('f4')+(.03 if face else .012)*np.stack([nz(P,18)]*3,-1).astype('f4'),a,b,0,0);w=.030 if face else .010;sc=np.maximum(sc,np.exp(-(d/w)**2)*((q[...,0]>0) if face and STAR==1 else 1))
    h=h*(1-.6*sc)+.0030*np.exp(-((sc-.5)/.25)**2)*(sc>.02)-.0025*sc
    c=np.ones(sh+(3,))*pal['base'];k=smooth(m1+.3*m2,-.5,1.1)[...,None];c=c*(1-k*.7)+pal['blot']*k*.7
    up=np.clip(smooth(B*2.2+.18*m2+.12*fi,.02,.34)+.30*smooth(N[...,1],.2,.95)*smooth(m2,-.6,.8),0,1)*(.70+.30*pl)*(1-.7*c1);c=c*(1-up[...,None]*.75)+pal['pale']*up[...,None]*.75
    dk=np.clip(.62*c1*(.4+.6*thick)+.30*c2+.13*(1-pl)+smooth(-B*2.4,.02,.40)*.75,0,.88)[...,None];c=c*(1-dk)+pal['dark']*dk;c=c*(1-.62*sc[...,None])+pal['scar']*.62*sc[...,None]
    low=smooth(-P[...,1],.40,.69)*smooth(m2+.5,-.6,.8);du={1:G_(150,118,86),2:G_(176,156,130),3:G_(96,82,74)}[STAR];c=c*(1-.55*low[...,None])+du*.55*low[...,None]
    if face:
        X,Y,Z=np.abs(q[...,0]),q[...,1],q[...,2];pk=np.exp(-(((X-.36)/.10)**2+((Y+.04)/.13)**2+((Z-1.60)/.14)**2)**2);c*=(1-.62*pk)[...,None];er=np.exp(-(((X-.52)/.16)**2+((Y-.205)/.10)**2+((Z-.60)/.17)**2)**2);c=c*(1-.40*er[...,None])+pal['dark']*[1.25,1,.95]*.40*er[...,None];mo=smooth(Z,1.25,1.6)*smooth(-Y,.12,.34);c=c*(1-.38*mo[...,None])+pal['dark']*[1.5,1.2,1.1]*.38*mo[...,None]
    c*=(1+.10*m2+.09*fi)[...,None];c*=(.26+.74*np.clip(A*1.18,0,1))[...,None];out=dict(c=tag+'-c.png',n=tag+'-n.png',s=tag+'-s.png',size=896 if face else 1024,bumps=640 if face else 768,es=384)
    if STAR==3:     # embers in the deepest cracks of face and shoulder
        w=.10*np.stack([nz(P,6),nz2(P,6),nz(P+5,6)],-1);vn=np.minimum(np.abs(nz(P+w*.3,5.5,2)),9);ln=np.exp(-(vn/.050)**2);ar=(smooth(nz2(P,3.2),.1,.8)*(smooth(q[...,2],1.1,.5) if face else smooth(P[...,2],-.1,.3))*.9);gl=ln*ar;co=np.exp(-(vn/.022)**2)*ar;e=G_(255,92,14)*.85*gl[...,None]**1.4+G_(255,196,90)*.5*co[...,None];save(e,tag+'-e.png');out['e']=tag+'-e.png';h-=.004*gl;c*=(1-.6*gl)[...,None]
    save(c,tag+'-c.png');save(height_normal(h,P,1.15),tag+'-n.png');ro=np.clip(.74+.10*m2-.10*up+.10*dk[...,0]-(.12*pk if face else 0),.42,1);save(np.stack([np.ones(sh),ro,np.zeros(sh)],-1),tag+'-s.png',256);return out
for nm,P,F,N,A,B,W,n in (('body',bP,bF,bN,bA,bB,bW,1536),('face',hP,hF,hN,hA,hB,hW,1280)):
    m,fi,uv=unwrap(P,F,1400);lg=W[:,[i for i,k in enumerate(Bn) if '_leg_' in k]].sum(1);R,_=spread(raster(uv,fi,np.c_[P[m],N[m],A[m],B[m],lg[m]].astype('f4'),n));FG.tex[nm]=hide(R[...,:3],R[...,3:6],R[...,6],R[...,7],R[...,8],n,f'{TAG}-{nm}',nm=='face');FG.put('hide|'+nm,P[m],fi,uv,W[m],None,N[m])
print('hide painted',flush=True)
# toenails
for a,ft in (('hind_leg_L_03',.055),('hind_leg_R_03',.055),('front_leg_L_03',.05),('front_leg_R_03',.05)):
    T=np.array([J[a][0],G0+.050,J[a][2]+ft])
    for dx,dz,r in ((-.072,.055,.050),(0,.085,.060),(.072,.055,.050)):
        o=n_(np.array([dx*1.1,0,dz+.02]));V,f=boss(1.,90,1.);s=np.cross([0,1.,0],o);c=T+[dx,-.018,dz]+o*.030;q=V*[r*.78,.036,.030];q[:,1]-=np.maximum(0,-V[:,1])*.004;P=c+q[:,:1]*s+q[:,1:2]*np.array([0,1.,0])*1.+q[:,2:]*(o+[0,.10,0]);P[:,1]=np.maximum(P[:,1],G0+.003);FG.put('silk|horn',P,orient(P,f),np.c_[V[:,0]*.1+.5,.10+.05*V[:,1]],a,np.ones(3)*(1.,1.05,1.5)[STAR-1])
# ---------------------------------------------------------------- the horn
hc={1:[(0,.42,1.20),(0,.88,1.46),(0,1.50,1.56),(0,2.02,1.12)],2:[(0,.42,1.20),(0,.98,1.62),(0,1.85,1.88),(0,2.72,1.12)],3:[(0,.42,1.20),(0,.98,1.86),(0,2.20,2.30),(0,3.30,1.22)]}[STAR];C=np.array([H(q) for q in bez(hc,46)]);t=np.linspace(0,1,46);R=HS*{1:.225,2:.235,3:.265}[STAR]*(np.clip(1-t,0,1)**.62*(1-.10*t)+.012)*(1+.16*np.exp(-t/.045));P,F,UV,N=tube(C,R,28,lambda v,a:.018*np.sin(v*{1:46,2:60,3:52}[STAR]+.8*np.sin(a*2))*(1-v)**1.5+(.05*np.sin(a*5+2)*np.exp(-v*5) if STAR==1 else .02*np.sin(a*9)*np.exp(-v*4)));FG.put('silk|horn',P,F,UV,'horn',None,N)
n,m=512,1024;V_,U_=np.mgrid[0:m,0:n]/[[[m]],[[n]]];cy=np.stack([np.cos(U_*6.283)*.16,np.sin(U_*6.283)*.16,V_*1.6],-1);fb=nz(cy*[60,60,3],1,3);rg=nz2(cy*[4,4,30],1,3);bl=nz(cy,5,3);fc=nz(cy,120,2);vor=lambda sc,seed:(lambda D:(D[:,1]-D[:,0]).reshape(m,n))(cKDTree(np.random.default_rng(seed).uniform([-.2,-.2,-.05],[.2,.2,1.65],(sc,3))*[1,1,.62]).query(((cy+.018*np.stack([nz(cy,14,2),nz2(cy,14,2),nz(cy+4,14,2)],-1))*[1,1,.62]).reshape(-1,3),2,workers=3)[0]);e=np.zeros((m,n,3))
if STAR==1:
    cr=np.exp(-(vor(260,3)/.0035)**2)*smooth(bl,-.9,.3);pit=smooth(nz2(cy,16,2),1.25,1.6);h=.5*fb+.5*rg-3.2*cr-3*pit;c=np.ones((m,n,3))*G_(214,192,158)*(1+.07*fb+.07*fc+.06*rg)[...,None];b=smooth(.34-V_+.10*bl,0,.36)[...,None];c=c*(1-b*.75)+G_(112,82,62)*b*.75;s=smooth(bl,.2,1.5)[...,None]*.5;c=c*(1-s)+G_(158,122,86)*s;c*=(1-.72*np.clip(cr+pit,0,1))[...,None];ro=.62+.1*bl
elif STAR==2:
    cr=np.exp(-(vor(190,5)/.0022)**2)*smooth(.80-V_+.12*bl,0,.4)*smooth(bl,-.7,.4);h=.35*fb+.8*rg-2*cr;c=np.ones((m,n,3))*G_(44,40,42)*(1+.16*fb+.12*rg+.1*fc)[...,None];b=smooth(.22-V_+.07*bl,0,.22)[...,None];c=c*(1-b*.5)+G_(70,56,48)*b*.5;c=c*(1-cr[...,None])+G_(206,146,66)*cr[...,None];ro=.36+.10*bl+.05*rg
else:
    v=vor(230,8);bw=.0016+.0065*V_**1.6;cr=np.exp(-(v/bw)**2);ha=np.exp(-(v/(bw*3.6))**2);hot=smooth(V_+.10*bl,.62,.99);h=.4*fb+.8*rg-4*cr*(1-hot);c=np.ones((m,n,3))*G_(36,30,32)*(1+.2*fb+.2*rg+.15*fc)[...,None];c=c*(1-hot[...,None])+G_(150,66,18)*hot[...,None];e=G_(255,86,10)*(ha*.62)[...,None]+G_(255,196,84)*cr[...,None]*.85;tip=(G_(255,104,16)*(1-hot[...,None])+G_(255,178,58)*hot[...,None])*(hot*(.62+.16*fb+.14*rg))[...,None];e=np.maximum(e*(.55+.45*smooth(V_,.0,.35))[...,None],tip);ro=.52+.1*bl
save(c*{1:1.,2:1.,3:1.}[STAR],TAG+'-horn-c.png');gx,gy=np.gradient(h,axis=1)*.9,np.gradient(h,axis=0)*.9;z=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),TAG+'-horn-n.png');save(np.stack([np.ones_like(ro),np.clip(ro,.2,1),0*ro],-1),TAG+'-horn-s.png',256);FG.tex['horn']=dict(c=TAG+'-horn-c.png',n=TAG+'-horn-n.png',s=TAG+'-horn-s.png',size=384,bumps=384)
if STAR==3:save(e,TAG+'-horn-e.png');FG.tex['horn'].update(e=TAG+'-horn-e.png',es=256,bumps=256)
# ---------------------------------------------------------------- eyes
n=128;q=np.stack(np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n)),-1);r=np.hypot(q[...,0],q[...,1]);an=np.arctan2(q[...,1],q[...,0]);st=.8+.2*np.sin(an*23+3*np.sin(an*5))
def eye(ir,ed,pu,wh,p0):c=ir*st[...,None]*(1-smooth(r,.30,.52))[...,None]+ed*(smooth(r,.30,.52)*(1-smooth(r,.54,.62)))[...,None]+wh*smooth(r,.54,.62)[...,None];c=c*(smooth(np.hypot(q[...,0]/p0,q[...,1]),.13,.19))[...,None]+pu*(1-smooth(np.hypot(q[...,0]/p0,q[...,1]),.13,.19))[...,None];return c
good={1:eye(G_(214,142,48),G_(70,34,14),G_(6,4,4),G_(86,58,46),1.2),2:eye(G_(176,116,58),G_(52,30,20),G_(6,4,4),G_(120,92,80),1.2),3:eye(G_(255,120,28),G_(190,40,8),G_(40,6,2),G_(60,12,6),.6)}[STAR];blind=eye(G_(226,232,236),G_(176,182,190),G_(244,248,250),G_(176,160,154),1.);sh=np.concatenate([good,blind],1);save(sh,TAG+'-eye-c.png');em=np.concatenate([good*(.85 if STAR==3 else .10),blind*.42],1);save(em,TAG+'-eye-e.png');FG.tex['eye']=dict(c=TAG+'-eye-c.png',e=TAG+'-eye-e.png',rough=.12,metal=0,size=256)
for s in (1,-1):
    V,f=boss(1.,260,1.);uv=np.c_[-V[:,2]*s,-V[:,1]]*.80*.5+.5;uv[V[:,0]*s<0]=(.03,.03);uv[:,0]=uv[:,0]*.5+(.5 if STAR==1 and s>0 else 0);P=H(np.array([s*EYE[0],EYE[1],EYE[2]])+V*[.112,.094,.122]);FG.put('silk|eye',P,orient(P,f),uv,'head')
# ---------------------------------------------------------------- hair
allP=np.vstack([bP,hP]);allF=np.vstack([bF,hF+len(bP)]);allN=np.vstack([bN,hN]);allW=np.vstack([bW,hW]);T=bvh(allP,allF);atlas('hair');FG.tex['hair']=dict(c='hair-c.png',n='hair-n.png',rough=.62,metal=0,mask=1,size=768 if STAR==1 else 384,bumps=256 if STAR==1 else 128)
def coat(mask,every,ln,wd,kind,flow,cols,lift=.4,grav=.6,seg=5,gap=.012,sway=None,vary=.2,seed=1,face_=None):
    p,f_,b=scatter(allP,allF,mask,every,seed=seed);nr=n_(np.einsum('ij,ijk->ik',b,allN[allF[f_]]));w=np.einsum('ij,ijk->ik',b,allW[allF[f_]]);r=np.random.default_rng(seed);k=np.clip(r.beta(1.3,1.6,len(p))+.18*nz(p,6),0,1)[:,None];tn=cols[0]*(1-k)+cols[1]*k
    a=cards(p,nr,flow(p,nr)+.28*r.normal(size=(len(p),3)),ln(p)*np.ones(len(p)),np.full(len(p),wd),tn,T,seed=seed,seg=seg,lift=lift,grav=grav,gap=gap,kind=kind,vary=vary);W=w[a[5]];a=list(a);a[2]=n_(a[2]+np.array(face_)) if face_ is not None else a[2]
    if sway:B,am=sway;s=np.clip(a[3][:,1],0,1)**1.3*am;W=W*(1-s[:,None]);W[:,ix(B) if isinstance(B,str) else 0]+=s if isinstance(B,str) else 0
    FG.put('hide|hair',a[0],a[1],a[3],W,a[4],a[2]);print(len(p),'locks',flush=True)
tl=curve([J['tail_01']+[0,.02,.05],J['tail_01']+[0,-.03,-.045],J['tail_02'],J['tail_03'],J['tail_03']+[.06,-.09,-.02]],22);tt=np.linspace(0,1,22);P,F,UV,N=tube(tl,.040*(1-.62*tt),12,lambda v,a:.05*np.sin(v*90))
W=np.zeros((len(P),len(Bn)));v=UV[:,1];W[:,ix('tail_01')]=1-smooth(v,.25,.50);W[:,ix('tail_02')]=smooth(v,.25,.50)-smooth(v,.60,.85);W[:,ix('tail_03')]=smooth(v,.60,.85);FG.put('hide|body',P,F,np.repeat(FG.p['hide|body'][0][3][np.argmin(np.linalg.norm(FG.p['hide|body'][0][0]-J['tail_01'],axis=1))][None],len(P),0),W,np.ones(3)*.85,N);0 and save(np.clip(.9+.05*rng.normal(size=(64,64,1))-.25*(np.abs((np.arange(64)[:,None,None]%16)-8)<2),0,1)*np.ones(3),'tail-c.png');0 and dict(c='tail-c.png',rough=.8,metal=0,size=64)
k=120;v_=rng.uniform(.80,1.,k);tp=np.array([np.interp(v_,tt,tl[:,i]) for i in range(3)]).T;u=n_(rng.normal(size=(k,3)));tc={1:(G_(92,44,24),G_(186,98,46)),2:(G_(40,30,28),G_(104,82,68)),3:(G_(18,14,16),G_(60,44,42))}[STAR];mx=rng.random((k,1));a=cards(tp+u*.012,u,u*.35+n_(tl[-1]-tl[-4]),np.full(k,.21),np.full(k,.050),tc[0]*(1-mx)+tc[1]*mx,None,seed=4,seg=5,lift=.05,grav=.5,kind=1);FG.put('hide|hair',a[0],a[1],a[3],'tail_03',a[4],a[2])
if STAR==1:
    x,y,z=allP.T;tn=(allP-N0)@na;hd=L_(allP);on=np.r_[np.zeros(len(bP),bool),np.ones(len(hP),bool)];leg=allW[:,[i for i,k in enumerate(Bn) if '_leg_' in k]].sum(1);rag=.10*nz(allP,3.5)
    neck=smooth(tn,.40,.30)
    ears=np.minimum(np.linalg.norm(hd-[.42,.72,-.22],axis=1),np.linalg.norm(hd-[-.42,.72,-.22],axis=1));clear=smooth(ears,.30,.48);neck=smooth(tn,.36,.24)
    top=smooth(y+1.3*rag-(.10-.16*smooth(z,.25,.6)+.10*smooth(-z,.1,.7)),0,.16)*neck*clear
    cols=(np.array([.86,.36,.14]),np.array([1.0,.66,.32]));dk=(np.array([.56,.24,.12]),np.array([.86,.42,.20]));back=lambda p,n:np.c_[(p[:,0]+.235)*1.1,-.50*np.ones(len(p)),-1.0*np.ones(len(p))]
    coat(np.clip(top,0,1),.036,lambda p:.19+.08*smooth(p[:,2],-.4,.4),.070,0,back,dk,.30,.75,5,.012,seed=2)
    coat(np.clip(top,0,1),.040,lambda p:.27+.12*smooth(p[:,2],-.4,.4),.060,1,back,cols,.50,.85,6,.022,seed=3)
    coat(np.clip(top*smooth(z,-.5,.1),0,1),.070,lambda p:.42,.040,1,back,cols,.55,.9,7,.035,seed=9)
    cr=smooth(.16-np.abs(x+.235+.06*(z>.6)*(z-.6)),0,.08)*(allN[:,1]>.2)*neck*clear;coat(np.clip(cr,0,1),.042,lambda p:np.full(len(p),.25),.055,1,lambda p,n:np.c_[(p[:,0]+.235)*3,.15*np.ones(len(p)),-1.0*np.ones(len(p))],cols,.9,.85,6,.03,seed=5)
    low=smooth(-allN[:,1],.0,.5)*smooth(tn,-.02,.10)*smooth(.30-tn,0,.1)*(leg<.2)*(y<.05)*smooth(nz(allP,6),-.6,.5);coat(np.clip(low,0,1),.046,lambda p:np.full(len(p),.22),.050,1,lambda p,n:np.c_[0*p[:,0],-np.ones(len(p)),-.35*np.ones(len(p))],cols,.3,.9,6,.02,seed=6,face_=(0,.9,.3))
    be=on*smooth(-hd[:,1],.42,.56)*smooth(hd[:,2],-.05,.2)*smooth(1.50-hd[:,2],0,.15)*(allN[:,1]<-.05);coat(np.clip(be,0,1),.0135,lambda p:.17+.10*smooth(.9-L_(p)[:,2],-.4,.5),.036,1,lambda p,n:np.c_[0*p[:,0],-np.ones(len(p)),-.25*np.ones(len(p))],(np.array([.85,.60,.38]),np.array([1.,.92,.74])),.2,.9,6,.01,sway=('Beard',.6),seed=7,face_=(0,1.1,.5))
if STAR>1:exec(open('karkarmour.py').read())
FG.out()
