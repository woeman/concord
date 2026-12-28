# Tepegoz, second pass: his own body kept, with a great living eye, strand beard, real fleece, pores, and gear that grows with his stars
import bpy,sys;sys.path[:0]=['.','../bull']
from sculpt import *;from kit import *;import wear;from dump import G
from PIL import Image as I
DY=.051;G_=lambda *c:np.array(c,float)/255;rng=np.random.default_rng(7);nz=Noise(5);nz2=Noise(9);K='../bull/'
g=G(K+'tep.glb');sk=g.j['skins'][0];Bn=[g.N[i]['name'] for i in sk['joints']];ix=Bn.index;J={b:g.world(i)[:3,3].copy() for b,i in zip(Bn,sk['joints'])};ib=g.acc(sk['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1);M=np.array([g.world(b)@ib[i] for i,b in enumerate(sk['joints'])])
p=g.j['meshes'][0]['primitives'][0];a=p['attributes'];w=g.acc(a['WEIGHTS_0']);w=w/w.sum(1,keepdims=True);jn=g.acc(a['JOINTS_0']).astype(int);T=np.einsum('ij,ijkl->ikl',w,M[jn]);P=np.einsum('ikl,il->ik',T,np.c_[g.acc(a['POSITION']),np.ones(len(w))])[:,:3].astype(float);N=n_(np.einsum('ikl,il->ik',T[:,:3,:3],g.acc(a['NORMAL']).astype(float)));UV=g.acc(a['TEXCOORD_0']).astype(float);F=g.acc(p['indices']).reshape(-1,3).astype(int);W=np.zeros((len(P),len(Bn)));np.add.at(W,(np.arange(len(P))[:,None],jn),w);print(UV.min(0),UV.max(0),P.min(0),P.max(0))
tex=np.asarray(I.open(K+'Image_0.png')).astype('f4')/255;n=tex.shape[0];smp=lambda A,u:A[np.clip((u[:,1]*A.shape[0]).astype(int),0,A.shape[0]-1),np.clip((u[:,0]*A.shape[1]).astype(int),0,A.shape[1]-1)]
def kinds(c,p):    # what each place is, from its paint
    r,g_,b=c[...,0],c[...,1],c[...,2];l=c.mean(-1);wool=smooth(l,.50,.60);dark=smooth(b-r,-.02,.03)*(l<.42)*(p[...,1]>1.05);red=(r-g_>.06)*(r>.12);skin=smooth(g_-b-(r-g_),.002,.014)*(r<g_*1.23)*(g_-b>.045)*(l>.18)*(l<.62)*(1-wool);return wool,dark.astype(float),red.astype(float),skin.astype(float)
# ---------------------------------------------------------------- a larger head, and in it a much larger eye
ii=smp(tex,UV);q_=(P[:,2]>.24)&(np.abs(P[:,0])<.03)&(P[:,1]>1.62)&(P[:,1]<1.76)&(ii[:,0]-ii[:,1]>.10);print('eye found',P[q_].mean(0),P[q_].min(0),P[q_].max(0));E0=np.array([.0084,1.7325-DY]);hw=np.clip(W[:,ix('head')]*1.2-.1,0,1)*smooth(P[:,1],1.40,1.54);hc=np.array([0,1.46,.10])
def warp(P):
    d=P[:,:2]-E0;r=np.linalg.norm(d*[1,1.12],axis=1);k=1+.95*np.exp(-(r/.060)**2);fr=smooth(P[:,2],.20,.27)*(P[:,1]>1.55);q=P.copy();q[:,:2]=E0+d*(1+(k-1)*fr)[:,None];return q
Pw=warp(P);sc=.12;Pw=Pw+(Pw-hc)*(sc*hw)[:,None];P0=P.copy();P=Pw;N=normals(P,F)
# corners that share a place share a normal
key=np.unique(np.round(P0,5),axis=0,return_inverse=True)[1].ravel();S_=np.zeros((key.max()+1,3));np.add.at(S_,key,N);N=n_(S_[key])
T_=bvh(P,F);FG=Figure('t1',Bn,J);wool,dark,red,skin=kinds(smp(tex,UV),P)
# ---------------------------------------------------------------- repaint: pores, veins, weather, a coat that is not plastic
nb=cKDTree(P).query(P,14)[1];vs=skin.copy()
for _ in range(2):vs=np.median(vs[nb],1)
vs=vs[nb].mean(1);R,ok=spread(raster(UV,F,np.c_[P,N,vs].astype('f4'),n));p3,n3=R[...,:3],R[...,3:6];wo,da,re,sk_=kinds(nd.gaussian_filter(tex,(4,4,0)),p3);sk_=smooth(R[...,6],.35,.65)*(1-smooth(tex.mean(-1),.52,.60))*(1-np.clip(re*2,0,1)*0);nm=np.asarray(I.open(K+'Image_2.png').resize((n,n),I.LANCZOS)).astype('f4')/255;mr=np.asarray(I.open(K+'Image_1.png').resize((n,n),I.LANCZOS)).astype('f4')/255
m1,m2,m3=nz(p3,7,3),nz2(p3,26,3),nz(p3,120,2);D=cKDTree(np.random.default_rng(1).permutation(P[F].reshape(-1,3))[:1]);cell=.0085;q=P[F].mean(1);s=[]
Fa=np.linalg.norm(np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]),axis=1);f=rng.choice(len(F),90000,p=Fa/Fa.sum());u=rng.random((90000,2));u=np.where(u.sum(1,keepdims=True)>1,1-u,u);sd=np.einsum('ij,ijk->ik',np.c_[1-u.sum(1),u],P[F[f]]);D=cKDTree(sd).query(p3.reshape(-1,3),2,workers=3)[0];pr=smooth(((D[:,1]-D[:,0])/.004).reshape(n,n),.02,.55)
vein=np.exp(-(nz(p3+.02*np.stack([nz2(p3,20)]*3,-1),9,2)/.05)**2)*smooth(nz2(p3,4),.0,.8)
c=tex.copy();lum=c.mean(-1,keepdims=True);sc_=np.clip(sk_*(1-re*.7),0,1)[...,None]
k_=smooth(m1,-1.4,1.6)[...,None];tone=G_(158,138,90)*(1-k_)+G_(138,130,86)*k_;warm=np.clip(smooth(p3[...,1],1.61,1.55)*np.exp(-((p3[...,0])/.07)**2)*(p3[...,2]>.27)+.16*smooth(m2,.3,1.4),0,1)[...,None];tone=tone*(1-warm*.45)+G_(172,98,70)*warm*.45
sm=nd.gaussian_filter(lum[...,0],6)[...,None];sk2=c*G_(322,310,262)*(1-.10*smooth(m1,-1.2,1.4)[...,None]*[1.,.6,.8]);sk2=sk2*(1-warm*.30)+lum*G_(420,236,176)*warm*.30;sk2*=(1+.05*m2+.05*m3)[...,None]*(.90+.10*pr)[...,None];sk2=sk2*(1-.12*vein[...,None])+G_(92,108,100)*.12*vein[...,None];c=c*(1-sc_)+sk2*sc_
c=c*(1-wo[...,None])+c*G_(214,188,150)*wo[...,None];c=np.where(re[...,None]*sk_[...,None]>.4,c*[1.1,.85,.8],c);rest=np.clip(1-sk_-wo-da,0,1)[...,None];c=c*(1+rest*(.05*m2+.05*m3)[...,None]);c=c*(1-rest*.0);c*=1+rest*.18
save(c,'tep-c.png');h=sk_*(.0011*pr+.0007*m2+.0005*m3+.0012*vein)+rest[...,0]*(.0004*m3+.0002*m2);e=height_normal(h,p3,1.25);nx=nm*2-1;ex=e*2-1;o=np.stack([nx[...,0]*1.1+ex[...,0],nx[...,1]*1.1+ex[...,1],nx[...,2]],-1);save(n_(o)*.5+.5,'tep-n.png')
ro=mr[...,1]*(1-sk_)+sk_*np.clip(.62+.10*m2-.12*pr*0+.08*m1,.45,.85);ro=np.maximum(ro,np.where(mr[...,2]>.35,.38,.60));save(np.stack([np.ones((n,n)),ro,mr[...,2]*(1-sk_)],-1),'tep-s.png');FG.tex['body']=dict(c='tep-c.png',n='tep-n.png',s='tep-s.png',size=1536,bumps=1024);FG.put('hide|body',P,F,UV,W,None,N);print('repainted',flush=True)
# ---------------------------------------------------------------- the eye
z=lambda x,y:(lambda h:h[0][2] if h[0] is not None else np.nan)(T_.ray_cast((float(x),float(y),1.),(0,0,-1)));fw=lambda x,y:(lambda q:q+(q-hc[:2])*sc)(warp(np.array([[x,y,.33]]))[0][:2])
C=fw(*(E0+[0,-.001]));A=fw(E0[0]+.0335,E0[1]-.004)[0]-C[0];B=fw(E0[0],E0[1]+.0180)[1]-C[1];z0=z(*C);zl,zr=z(C[0]-A*.92,C[1]-.1*B),z(C[0]+A*.92,C[1]-.1*B);print('eye',C,A,B,z0,zl,zr)
u=np.linspace(-1.02,1.02,29);X,Y=np.meshgrid(u,u);Z=z0+.007*(A/.05)-(z0+.007*(A/.05)-(zl+zr)/2-.002)*(X**2*.92+.45*(Y*B/A)**2)+(zr-zl)/2*X;V=np.stack([C[0]+X*A,C[1]+Y*B,Z],-1).reshape(-1,3);Fe=np.array([t for i in range(28) for j in range(28) for k in [i*29+j] for t in ((k,k+1,k+29),(k+1,k+30,k+29))]);ne=normals(V,Fe);ne=ne*np.sign(ne[:,2].mean());ne=n_(ne+np.c_[X.ravel()*.5,Y.ravel()*.35,0*X.ravel()])
m=512;yy,xx=np.mgrid[0:m,0:m];x=(xx+.5)/m*2.04-1.02;y=1.02-(yy+.5)/m*2.04;asp=A/B;lid=np.where(y>0,y-(1-np.abs(x)**2.2)*.98,-y-(1-np.abs(x)**2.4)*.96);ix_,iy=(x-.02)*asp,(y-.10);r=np.hypot(ix_,iy);an=np.arctan2(iy,ix_);IR=.80
g1=np.random.default_rng(3);rad=nd.gaussian_filter1d(g1.normal(size=720),1.6,mode='wrap');rad/=rad.std();ang=((an/(2*np.pi)%1)*720).astype(int)%720;fib=rad[ang]*smooth(r,.24,.40);ring=np.exp(-((r-.42-.03*fib)/.07)**2)
iris=G_(214,112,22)*(1-smooth(r,.30,.72))[...,None]+G_(150,52,14)*smooth(r,.30,.72)[...,None];iris=iris*(1+.26*fib)[...,None]+G_(255,196,84)*ring[...,None]*.42;iris*=(1-.80*smooth(r,IR*.84,IR))[...,None];iris*=smooth(r,.255,.31)[...,None]
scl=G_(224,202,176)*(1-.45*smooth(np.abs(x),.45,1.)[...,None]*[.25,.8,.9]);vv=np.zeros((m,m))
from PIL import ImageDraw
im=I.new('L',(m*2,m*2),0);d=ImageDraw.Draw(im)
for k in range(46):
    s=g1.choice((-1,1));px,py=s*1.0,g1.uniform(-.5,.5);t=-s;aa=g1.normal()*.5;L=[(px,py)]
    for _ in range(int(g1.integers(14,34))):aa+=g1.normal()*.28;px+=t*.022*np.cos(aa);py+=.035*np.sin(aa);L.append((px,py))
    d.line([((a_+1.02)/2.04*m*2,(1.02-b_)/2.04*m*2) for a_,b_ in L],fill=int(g1.uniform(90,230)),width=int(g1.integers(2,5)))
vv=np.asarray(im.resize((m,m),I.LANCZOS))/255.;scl=scl*(1-.65*vv[...,None])+G_(168,44,30)*.65*vv[...,None];k=smooth(r,IR-.03,IR+.04)[...,None];c=iris*(1-k)+scl*k;sh=(.40+.60*smooth(-lid,.02,.42))*(1-.30*smooth(y,.25,.95));em=iris*(1-k)*.62*sh[...,None];wet=np.exp(-((lid+.05)/.05)**2);c=c*sh[...,None];c=c*(1-.6*wet[...,None])+G_(150,70,56)*.6*wet[...,None];al=smooth(-lid,-.012,.012)
save(np.dstack([c,al]),'tep-eye-c.png');save(em*al[...,None],'tep-eye-e.png');FG.tex['eye']=dict(c='tep-eye-c.png',e='tep-eye-e.png',rough=.10,metal=0,mask=1,cut=.5,size=384,es=256);FG.put('silk|eye',V,Fe,np.c_[(X.ravel()/1.02+1)/2,(1-Y.ravel()/1.02)/2],'head',None,ne)
# ---------------------------------------------------------------- hair and fleece
atlas('hair');q=np.asarray(I.open('hair-c.png')).astype('f4')/255;q=np.concatenate([.50+.55*q[...,:3],q[...,3:]],-1);save(q,'tep-hair-c.png');FG.tex['hair']=dict(c='tep-hair-c.png',n='hair-n.png',rough=.68,metal=0,mask=1,size=768,bumps=256)
def coat(mask,every,ln,wd,kind,flow,cols,lift,grav,seg,gap,seed,face_=None,far=.25,tree=T_,vary=.2):
    p,f_,b=scatter(P,F,mask,every,seed=seed);nr=n_(np.einsum('ij,ijk->ik',b,N[F[f_]]));w=np.einsum('ij,ijk->ik',b,W[F[f_]]);r=np.random.default_rng(seed);k=np.clip(r.beta(1.2,1.6,len(p))+.15*nz(p,12),0,1)[:,None];a=list(cards(p,nr,flow(p,nr)+far*r.normal(size=(len(p),3)),ln(p)*np.ones(len(p)),np.full(len(p),wd),cols[0]*(1-k)+cols[1]*k,tree,seed=seed,seg=seg,lift=lift,grav=grav,gap=gap,kind=kind if np.isscalar(kind) else r.choice(kind,len(p)),vary=vary))
    if face_:a[2]=n_(a[2]+face_)
    FG.put('hide|hair',a[0],a[1],a[3],w[a[5]],a[4],a[2]);print(len(p),'locks',flush=True)
down=lambda p,n:np.c_[n[:,0]*.5,-np.ones(len(p)),n[:,2]*.5];wl=(np.array([.86,.72,.54]),np.array([1.,.96,.86]))
wk=wool*(np.abs(P[:,0])<.70)*(P[:,1]>.55);coat(np.clip(wk,0,1),.0165,lambda p:.048,.027,(2,2,3),down,wl,.75,.75,3,.004,2,far=.5);coat(np.clip(wk,0,1),.024,lambda p:.072,.024,(2,1),down,wl,.60,.9,4,.010,3,far=.45)
cb=smp(nd.gaussian_filter(tex,(2,2,0)),UV);print('beard',cb[(P[:,1]>1.35)&(P[:,1]<1.45)&(P[:,2]>.2)&(np.abs(P[:,0])<.1)][:400:40].round(2).tolist());bk=(cb.mean(1)<.30)&(cb[:,2]-cb[:,0]>-.045)&(cb[:,0]-cb[:,1]<.03);bd=bk*(P[:,1]>1.22)*(P[:,2]>.02);bc=(G_(42,38,36),G_(126,116,106));coat(np.clip(bd,0,1),.0135,lambda p:.10+.07*smooth(p[:,1],1.66,1.46),.024,(0,1),lambda p,n:np.c_[-.25*p[:,0]+n[:,0]*.3,-np.ones(len(p)),n[:,2]*.45],bc,.28,.7,5,.005,4,(0,.35,.35),.12)
br=np.exp(-(((P0[:,1]-(1.765-DY-.10*np.abs(P0[:,0]-.008)**1.0*1.0))/.009)**2))*(np.abs(P0[:,0]-.008)<.085)*(P0[:,2]>.24)*(N[:,2]>.1);coat(np.clip(br*1.5,0,1),.0085,lambda p:.040,.018,(0,3),lambda p,n:np.c_[np.sign(p[:,0]-.008)*(.4+6*np.abs(p[:,0])),.35*np.ones(len(p)),.5*np.ones(len(p))],bc,.35,.25,3,.004,5,(0,.4,.4),.18)
hs=smooth(nz(P,9),-.2,.8)*skin*((np.abs(P[:,0])>.42)*(P[:,1]<1.12)*(P[:,1]>.86))*smooth(np.abs(N[:,0])-N[:,2]*.2,.1,.7);coat(np.clip(hs*.8,0,1),.021,lambda p:.040,.020,3,down,(G_(52,48,44),G_(98,90,78)),.20,.5,2,.003,6,far=.2)
# ---------------------------------------------------------------- bone, horn, bronze
save(np.clip(.90+.06*rng.normal(size=(128,128,1))+.05*np.sin(np.arange(128)[:,None,None]*.8),0,1)*np.ones(3),'tep-bone-c.png');FG.tex['bone']=dict(c='tep-bone-c.png',rough=.52,metal=0,size=128);FG.tex['bronze']=dict(c='tep-bone-c.png',rough=.40,metal=.85,size=128);bo=G_(250,230,186);bz=G_(164,112,60)
def tubeput(C,R,mat,W_,tone,sides=10,ridge=None):P_,F_,U_,N_=tube(C,R,sides,ridge);FG.put(mat,P_,F_,U_*[1,4],W_,tone(U_) if callable(tone) else tone,N_)
for w_ in (1,-1):    # tusks from the lower lip
    b0=np.array([w_*.040+.004,1.556,0]);b0[2]=z(b0[0],b0[1])-.012;tubeput(bez([b0,b0+[w_*.012,.022,.026],b0+[w_*.010,.066,.018]],10),np.linspace(1,.08,10)**.7*.0125,'silk|bone','head',lambda u:bo*(.55+.5*smooth(u[:,1:],0,.4)))
def shaft(at,d,ln,node,seed):    # an arrow that stopped where it hit
    d=n_(np.array(d,float));r_=np.random.default_rng(seed);h=T_.ray_cast(tuple(np.array(at)+d*.6),tuple(-d),1.);q=np.array(h[0]);i=np.argmin(np.linalg.norm(P-q,axis=1));Wq=W[i:i+1];k='silk|bone'+node;C=np.linspace(q-d*.03,q+d*ln,6);C[1:]+=np.cumsum(r_.normal(size=(5,3))*.0010,0);Pt,Ft_,U_,N_=tube(C,np.full(6,.0062),7);FG.put(k,Pt,Ft_,U_*.1,Wq.repeat(len(Pt),0),G_(150,112,70),N_);s_=n_(np.cross(d,[.3,1,.2]));t_=np.cross(d,s_)
    for a_ in (0,2.09,4.19):
        v=np.cos(a_)*s_+np.sin(a_)*t_;e0=C[-1];Q=np.array([e0-d*.105,e0-d*.085+v*.026,e0-d*.012+v*.030,e0-d*.004]);Q=np.vstack([Q,Q]);n1=n_(np.cross(Q[1]-Q[0],Q[2]-Q[0]));FG.put(k,Q,[(0,1,2),(0,2,3),(4,6,5),(4,7,6)],np.full((8,2),.5),Wq.repeat(8,0),G_(206,190,160) if seed%2 else G_(120,54,40),np.vstack([np.tile(n1,(4,1)),np.tile(-n1,(4,1))]))
    tubeput(np.array([C[-1]-d*.012,C[-1]+d*.006]),np.full(2,.0085),k,np.repeat(Wq,1,0).repeat(20,0)[:20] if 0 else 'spine_03',G_(90,60,40),6) if 0 else None
for i,(at,d,l) in enumerate((((-.40,1.44,-.05),(-.75,.75,-.45),.26),((-.50,1.34,-.02),(-1,.45,-.25),.22),((-.30,1.50,-.14),(-.35,.85,-.75),.27))):shaft(at,d,l,'',i)
for i,(at,d,l) in enumerate((((-.26,1.38,.12),(-.45,.35,.9),.20),((-.12,1.40,-.22),(-.1,.5,-1),.24),((.12,1.30,-.24),(.3,.4,-1),.22))):shaft(at,d,l,'|at2',i+3)
def ram(q):
    x=np.abs(q[...,:1]);q=np.concatenate([x,q[...,1:]],-1);d=ell(q,(0,.15,-.38),(.37,.36,.44));d=join(d,cap(q,(0,.08,-.10),(0,-.20,.82),.30,.15),.14);d=join(d,ell(q,(.27,-.04,.02),(.15,.14,.30)),.10);d=join(d,ell(q,(.30,.24,-.05),(.13,.10,.20)),.08);d=join(d,ell(q,(.24,.34,-.36),(.17,.17,.17)),.08);d=cut(d,ell(q,(.37,.10,.03),(.17,.125,.15)),.03);d=cut(d,ell(q,(.045,-.09,.86),(.055,.10,.22)),.03);d=cut(d,cap(q,(.0,.16,.30),(.0,-.02,.80),.012,.012),.03);d=cut(d,ell(q,(.24,-.24,.35),(.10,.10,.34)),.06)
    for i in range(6):d=join(d,ell(q,(.150-.008*i,-.255-.018*i,.08+.088*i),(.040,.075,.036)),.015)
    return d
rv,rf=mesh(ram,(-.75,-.6,-1.),(.75,.75,1.15),.028,4200);rn=slope(ram,rv,.01);ra_=ambient(rv,rn,rf,[bvh(rv,rf)],36,.7);print('ram',len(rf))
def horns(place,sz,mat,W_,turns=1.35,R0=.46,r0=.17,wide=.60,tone=G_(150,118,84)):
    for s in (1,-1):
        t=np.linspace(0,1,54);th=.55+turns*2*np.pi*t;Rr=R0*(1-.58*t);cx=.30+wide*t**1.3;q=np.c_[s*cx,.20+np.cos(th)*Rr*1.0,-.40-np.sin(th)*Rr];q[:,1]+=.05*(1-t);q[0]=[s*.16,.30,-.36];q=nd.gaussian_filter1d(q,1.,axis=0,mode='nearest');tubeput(place(q),r0*sz*(1-t)**.62+.004,mat,W_,lambda u:tone*(.62+.40*np.sin(u[:,1:]*150)**2)*(1.10-.25*u[:,1:]),12,lambda v,a_:.075*np.sin(v*150)*(1-v*.6))
def axes(f,u):f=n_(np.array(f,float));x_=n_(np.cross(u,f));return np.array([x_,np.cross(f,x_),f])
# two stars: a ram's skull for a pauldron, on the fleece
A_=axes((.62,-.18,.76),(0,1.,0));top=T_.ray_cast((.36,2.,.04),(0,-1,0))[0];c0=np.array([.375,top[1]+.045,.055]);pl=lambda q:c0+np.asarray(q)*.165@A_;wq=np.zeros((1,len(Bn)));wq[0,ix('arm_L_collar')]=.55;wq[0,ix('spine_03')]=.2;wq[0,ix('arm_L_01')]=.25
class Any:  # one set of weights for any number of corners
    pass
def putw(mat,V,F_,U_,tone,N_):FG.put(mat,V,F_,U_,wq.repeat(len(V),0),tone,N_)
putw('silk|bone|at2',pl(rv),rf,rv[:,:2]*.5+.5,bo*(.22+.86*ra_[:,None])*np.clip(1+.10*nz(rv,3)[:,None],.75,1.2),rn@A_)
_t=tubeput
def tubeput(C,R,mat,W_,tone,sides=10,ridge=None):
    P_,F_,U_,N_=tube(C,R,sides,ridge);FG.put(mat,P_,F_,U_*[1,4],W_ if isinstance(W_,str) else W_.repeat(len(P_),0),tone(U_) if callable(tone) else tone,N_)
horns(pl,.165,'silk|bone|at2',wq)
wear.begin(FG=FG,J=J,P0=P,used=np.arange(len(P)),W0=W,Bn=Bn,L=dict(metal=bz))
def cuff(s,t,hw,th,mat,tone,off):
    A1,B1=J[f'arm_{s}_02'],J[f'arm_{s}_03'];d=n_(B1-A1);c=A1+(B1-A1)*t;u_=n_(np.cross(d,[0,0,1.]));v_=np.cross(d,u_);an=np.linspace(0,2*np.pi,48,endpoint=False);O=[]
    for a_ in an:k=np.cos(a_)*u_+np.sin(a_)*v_;h=T_.ray_cast(tuple(c),tuple(k),.3);O.append(h[3] if h[0] is not None else .1)
    O=nd.gaussian_filter1d(np.array(O),1.5,mode='wrap')+off;wear.hoop.up=d;wear.hoop(c+(np.cos(an)*O)[:,None]*u_+(np.sin(an)*O)[:,None]*v_,hw,th,mat,f'arm_{s}_02',tone,uvs=3.);wear.hoop.up=None;return c,d,u_,v_,O.mean()
for s in 'LR':
    cuff(s,.60,.085,.010,'silk|bone|at2',G_(92,62,42),.004)
    for t in (.36,.84):cuff(s,t,.013,.013,'metal|bronze|at2',bz,.008)
# three stars: a crown of a ram's horns in bronze, bronze on the arms, a string of skulls
hd=J['head'];yb=1.800;c=np.array([.0,yb,.19]);an=np.linspace(0,2*np.pi,64,endpoint=False);tl=.10;O=[]
for a_ in an:k=n_(np.array([np.sin(a_),tl*np.cos(a_),np.cos(a_)]));h=T_.ray_cast(tuple(c),tuple(k),.4);O.append(h[3] if h[0] is not None else .15)
O=nd.gaussian_filter1d(np.array(O),2,mode='wrap');rg=lambda o:c+np.c_[np.sin(an)*(O+o),tl*np.cos(an)*O,np.cos(an)*(O+o)];wear.hoop(rg(.003),.022,.011,'metal|bronze|at3','head',bz,uvs=8.);[wear.hoop(rg(.010)+[0,k,0],.0045,.007,'metal|bronze|at3','head',G_(206,158,84),uvs=8.) for k in (.021,-.021)]
for j in range(0,64,4):V,f=boss(.0095,24,.7);q=rg(.014)[j];dd=n_(q-c);x_=n_(np.cross([0,1.,0],dd));V=q+V@np.array([x_,np.cross(dd,x_),dd]);FG.put('metal|bronze|at3',V,orient(V,f),np.zeros((len(V),2))+.5,'head',G_(210,164,92))
for s_ in (1,-1):
    Q=curve([(.120,yb+.004,.185),(.185,yb+.075,.150),(.250,yb+.055,.045),(.285,yb-.060,-.015),(.300,yb-.165,.040),(.305,yb-.185,.135),(.330,yb-.120,.200),(.375,yb-.055,.215)],70)*[s_,1,1];t=np.linspace(0,1,70);tubeput(Q,.052*(1-t)**.60+.003,'silk|bone|at3','head',lambda u:G_(150,118,84)*(.60+.42*np.sin(u[:,1:]*125)**2)*(1.12-.35*u[:,1:]),14,lambda v,a_:.085*np.sin(v*125*2)*(1-v*.6))
    tubeput(Q[:5],np.full(5,.060),'metal|bronze|at3','head',bz,14)
for s in 'LR':
    for t in (.50,.60,.70):cuff(s,t,.021,.009,'metal|bronze|at3',bz*(.9 if t!=.6 else 1.1),.013)
def skull(p):
    x=np.abs(p[...,0:1]);q=np.concatenate([x,p[...,1:]],-1);d=ell(q,(0,.25,-.12),(.72,.70,.86));d=join(d,ell(q,(0,-.35,.35),(.42,.42,.36)),.2);d=join(d,ell(q,(.42,-.12,.42),(.17,.13,.2)),.12);d=join(d,cap(q,(.10,.16,.74),(.50,.14,.52),.075,.07),.10);d=cut(d,ell(q,(.30,-.03,.70),(.20,.18,.30)),.06);d=cut(d,ell(q,(0,-.27,.76),(.085,.14,.16)),.05);d=cut(d,ell(q,(.52,-.36,.32),(.13,.2,.26)),.1);d=cut(d,cap(q,(0,-.60,.72),(.34,-.58,.5),.022,.02),.03)
    for i in range(4):d=cut(d,cap(q,(.045+.09*i,-.52,.74-.03*i),(.045+.09*i,-.72,.72-.03*i),.012,.012),.02)
    return d
v_,f_=mesh(skull,(-1,-1.1,-1.2),(1,1.15,1.1),.045,1000);sn=slope(skull,v_);sa=ambient(v_,sn,f_,[bvh(v_,f_)],36,.9);R_=[]
for t in np.linspace(-1,1,61):x_=t*.27;y_=1.415-.27*(1-abs(t)**2.);h=T_.ray_cast((float(x_),float(y_),1.),(0,0,-1));R_.append((x_,y_,h[0][2]+.022))
R_=np.array(R_);R_[:,2]=nd.gaussian_filter1d(nd.maximum_filter1d(R_[:,2],5),2);ws=np.zeros((1,len(Bn)));ws[0,ix('spine_03')]=.8;ws[0,ix('spine_02')]=.2;tubeput(R_,np.full(61,.008),'silk|bone|at3',ws,G_(110,80,54),7,lambda v,a_:.2*np.sin(a_+v*160))
rot=lambda a_,b_,c_:np.array([[np.cos(a_),0,np.sin(a_)],[0,1,0],[-np.sin(a_),0,np.cos(a_)]])@np.array([[1,0,0],[0,np.cos(b_),-np.sin(b_)],[0,np.sin(b_),np.cos(b_)]])@np.array([[np.cos(c_),-np.sin(c_),0],[np.sin(c_),np.cos(c_),0],[0,0,1]])
for t,sz in ((0,.070),(-.24,.052),(.24,.052),(-.45,.046),(.45,.046),(-.66,.040),(.66,.040)):q=R_[int((t+1)*30)]+[0,-sz*.75,sz*.45];M_=rot(t*.7+rng.normal()*.1,.12,rng.normal()*.12);FG.put('silk|bone|at3',v_*sz@M_.T+q,f_,v_[:,:2]*.5+.5,ws.repeat(len(v_),0),bo*(.22+.90*sa[:,None])*np.clip(1+.12*nz(v_+t*3,2)[:,None],.7,1.2),sn@M_.T)
FG.out()
