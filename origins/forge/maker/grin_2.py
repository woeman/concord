# Two stars: a torn shroud with somebody's arms in it, and the mask where a head should be. Run by grinmask.py.
from person import Person
from body import man
B_=Person(man(.72,.05,(.5,.2,.3),{},{'hands/*-hand-fingers-length-incr':1.,'hands/*-hand-fingers-diameter-decr':.45,'hands/*-hand-fingers-distance-incr':.6,'arms/measure-lowerarm-length-incr':1.,'arms/measure-upperarm-length-incr':.6}),hand=3.3,height=1.62,thick={'arm_*_02':.006,'arm_*_twist':.004});P=Bones([(b,B_.UP[b],B_.J[b]) for b in B_.B if not b.startswith(('leg','toe'))]);J=P.J;now(f'neck {J["neck_01"].round(2)} shoulder {J["arm_L_01"].round(2)} elbow {J["arm_L_02"].round(2)} wrist {J["arm_L_03"].round(2)}')
OLD=dict(J);J['head']=fig([0,.745,.02]);J['jaw']=fig([0,.742,.045]);J['neck_01']=V3(0,OLD['neck_01'][1],-.06)
VB=B_.V;MF=np.array([(c[0][0],c[i][0],c[i+1][0]) for c in B_.F['body'] for i in range(1,len(c)-1)]);WB=B_.W[:,[B_.B.index(b) for b in P.B]]
# the hands and forearms: an old man's, all bone, every finger drawn out into a claw of smoke
TIPS=[(s,f,B_.jn(f'{q}-finger-{f}-4'),B_.jn(f'{q}-finger-{f}-3')) for q,s in (('l','L'),('r','R')) for f in range(1,6)]
TIP=[]
for s,f,a,b in TIPS:d=n_(a-b);k=[1.0,1.5,1.7,1.5,1.1][f-1]*.075;TIP.append((s,f,a,a+d*k*.6+[0,-.01,.012],a+d*k+[0,-.030,.02]))
def handed():
    V=VB.copy();hw=WB[:,[i for i,b in enumerate(P.B) if b.startswith(('fist','index','thumb')) or b.endswith('_03') and b.startswith('arm')]].sum(1);V=np.where(hw[:,None]>.02,sharper(V,MF,5,.75*np.minimum(hw,1)),V);sk=flesh(V,MF,(np.abs(V[:,0])<OLD['arm_L_01'][0]+.06),n=420000,soft=.006)
    def solid(p):
        d=sk(p);far=sk.t.query(p,workers=-1)[0];d=np.where(far>.052,np.maximum(d,far-.052),d);d=np.maximum(d,OLD['arm_L_01'][0]+.10-np.abs(p[:,0]))
        for s in 'LR':e_,w_=OLD[f'arm_{s}_02'],OLD[f'arm_{s}_03'];k_=(OLD[f'fist_{s}_1']+OLD[f'index_{s}_1'])/2;d=join(d,path(p,[e_,e_*.4+w_*.6,w_,w_*.6+k_*.4],[.046,.040,.036,.040]),.022)
        for s,f,a,b,c in TIP:d=join(d,path(p,[a-(b-a)*.35,a,b,c],[.0150,.0150,.0090,.0012]),.010)
        return d
    b=VB[(np.abs(VB[:,0])>OLD['arm_L_01'][0]+.08)&(hw+WB[:,[i for i,b in enumerate(P.B) if b.startswith('arm')]].sum(1)>.5)];o=[]
    for m in (1,-1):q=b[b[:,0]*m>0];v,f=carve(solid,q.min(0)-.16,q.max(0)+.16,.0048*(1.4 if QUICK else 1),9000);o.append((v,f,facing(solid,v,.0025)))
    n=len(o[0][0]);return np.vstack([o[0][0],o[1][0]]),np.vstack([o[0][1],o[1][1]+n]),np.vstack([o[0][2],o[1][2]])
hv,hf,hn=kept('hands',handed);now(f'hands {len(hf)}')
hW=share(WB,hv,VB)
# the shroud: one great torn sheet let fall over a hump, his shoulders and his arms
HEM=.42
def fallen():
    r=np.random.default_rng(8);n=44;a=np.linspace(0,2*np.pi,n,endpoint=False);rx,rz=1.30,1.22;R=1+.055*r.normal(size=n);R[::2]+=.13;R[1::2]-=.10;c=np.c_[np.sin(a)*rx*R,np.cos(a)*rz*R];at,T,k=DR.sheet(c,.030)
    for _ in range(26):      # holes and slits worn in it near the hem
        b=r.uniform(0,2*np.pi);q=r.uniform(.70,.98);h=V3(np.sin(b)*rx*q,np.cos(b)*rz*q);d=n_(h);u=(at-h)@d;v=(at-h)@V3(-d[1],d[0]);hole=np.hypot(u/r.uniform(.05,.13),v/r.uniform(.016,.034))<1;T=T[~hole[T].any(1)]
    arm=VB[MF].mean(1);body=[]
    def ball(c,rad,n=24):y,x=np.mgrid[0:n,0:2*n];t=np.pi*y/(n-1);p=2*np.pi*x/(2*n);v=np.c_[(np.sin(t)*np.sin(p)).ravel(),np.cos(t).ravel(),(np.sin(t)*np.cos(p)).ravel()]*rad+c;i=np.arange((n-1)*2*n);j=np.where(i%(2*n)==2*n-1,i-2*n+1,i+1);return v,np.vstack([np.c_[i,i+2*n,j],np.c_[j,i+2*n,j+2*n]])
    def limb(a,b,ra,rb):C=np.linspace(a,b,14);v,f,_,_=tube(C,np.linspace(ra,rb,14),14);return v,f
    top=FC[1]+.06;parts=[ball(V3(0,top-.32,-.24),V3(.43,.46,.27)),ball(V3(0,1.10,-.10),V3(.40,.34,.26)),ball(V3(0,.72,-.10),V3(.38,.50,.24))]
    for s in 'LR':parts+=[limb(V3(0,1.30,-.10)*[1,1,1],OLD[f'arm_{s}_01'],.17,.13),limb(OLD[f'arm_{s}_01'],OLD[f'arm_{s}_02'],.13,.085),limb(OLD[f'arm_{s}_02'],OLD[f'arm_{s}_02']*.45+OLD[f'arm_{s}_03']*.55,.085,.060)]
    V=[];F=[];o=0
    for v,f in parts:V.append(v);F.append(f+o);o+=len(v)
    X=np.c_[at[:,0],np.full(len(at),top+.10)-.20*np.maximum(0,np.abs(at[:,0])-.3)-.10*np.maximum(at[:,1],0),at[:,1]-.12]
    return at,T,k,DR.drape([dict(at=at,F=T,X=X)],[],(np.vstack(V),np.vstack(F)),frames=int(os.environ.get('FALL') or 75),sew=0,bend=.12,stiff=14.,own=not QUICK,air=1.2,gap=.006,thick=.006)[0]
at,T,ne,X=kept('shroud',fallen);now(f'shroud {len(T)} {X.min(0).round(2)} {X.max(0).round(2)}')
u_=np.unique(T);k_=np.zeros(len(X),int);k_[u_]=range(len(u_));X,at,T=X[u_],at[u_],k_[T];X=eased(X,T,1,.35);N=eased(normals(X,T),T,1);N=n_(N)
if (N*(X-[0,.9,-.1]))[:,1].sum()<0:T=T[:,::-1];N=-N
# bones for what hangs: a ring of breadths, two joints each, and a bag of cloth under each forearm
NR=8;RA=np.arange(NR)/NR*2*np.pi;low=X[(X[:,1]<.75)&(np.abs(X[:,0])<.7)];HANG=[]
def out_at(a,y):m=np.abs(X[:,1]-y)<.07;v=X[m]-[0,0,-.1];k=np.abs(v[:,0])<.62;v=v[k];an=np.arctan2(v[:,0],v[:,2]);w=np.exp(-((an-a+np.pi)%(2*np.pi)-np.pi)**2/.06)+1e-9;return float((np.hypot(v[:,0],v[:,2])*w).sum()/w.sum())
Y0,Y1,Y2=.98,.66,.34
for i,a in enumerate(RA):
    d=V3(np.sin(a),0,np.cos(a));q=[d*out_at(a,y)+[0,y,-.1] for y in (Y0,Y1,Y2+.1)];P.add(f'rag_{i}_0','spine_01',q[0]);P.add(f'rag_{i}_1',f'rag_{i}_0',q[1]);HANG.append((i,float(a),(q[2]-[0,.1,0]).tolist()))
for s in 'LR':
    e=(J[f'arm_{s}_01']+J[f'arm_{s}_02']*2)/3;P.add(f'sleeve_{s}_0',f'arm_{s}_01',e+[0,-.03,0]);P.add(f'sleeve_{s}_1',f'sleeve_{s}_0',e+[0,-.30,0]);w=J[f'arm_{s}_03'];P.add(f'wisp_{s}_0',f'arm_{s}_03',w+n_(w-J[f'arm_{s}_02'])*.02);P.add(f'wisp_{s}_1',f'wisp_{s}_0',w+[0,.12,0])
BI={b:i for i,b in enumerate(P.B)};FG=Figure(f'm{STAR}',P.B,P.J);full=lambda W:np.c_[W,np.zeros((len(W),len(P.B)-W.shape[1]))]
def hung(V):
    W=full(share(WB,V,VB,8));an=np.arctan2(V[:,0],V[:,2]+.1);leg=1-W.sum(1);W[:,BI['hips']]+=np.maximum(leg,0);hd_=W[:,BI['head']]+W[:,BI['jaw']]+W[:,BI['neck_01']];W[:,[BI['head'],BI['jaw'],BI['neck_01']]]=0;W[:,BI['spine_03']]+=hd_
    up=smf(V[:,1],1.36,1.55)*smf(.50-np.abs(V[:,0]),0,.1);W*=(1-up)[:,None];W[:,BI['spine_03']]+=up*.55;W[:,BI['neck_01']]+=up*.45
    armw=smf(np.abs(V[:,0]),.34,.52);body=[BI[b] for b in ('hips','spine_01','spine_02','spine_03')];ai=[i for b,i in BI.items() if b.startswith(('arm','fist','index','thumb'))]
    lo=W[:,ai].sum(1);W[:,ai]*=armw[:,None];W[:,BI['spine_03']]+=lo*(1-armw)
    f=(an/(2*np.pi)*NR)%NR;i0=np.floor(f).astype(int)%NR;t=smooth(f-np.floor(f),0,1);k=smf(Y0+.12-V[:,1],0,.22)*(1-smf(np.abs(V[:,0]),.44,.60));r=smf(Y1+.12-V[:,1],0,.24);R=np.zeros_like(W);n=np.arange(len(V))
    for i,q in ((i0,1-t),((i0+1)%NR,t)):
        for j in range(NR):s=i==j;R[n[s],BI[f'rag_{j}_0']]+=(q*(1-r))[s];R[n[s],BI[f'rag_{j}_1']]+=(q*r)[s]
    W=W*(1-k[:,None])+R*k[:,None]
    for s,m in (('L',1),('R',-1)):
        a,b=J[f'arm_{s}_01'],J[f'arm_{s}_02'];ay=np.interp(np.abs(V[:,0]),[abs(a[0]),abs(b[0]),abs(J[f'arm_{s}_03'][0])],[a[1],b[1],J[f'arm_{s}_03'][1]]);dp=ay-V[:,1];g=smf(dp,.10,.26)*smf(V[:,0]*m,.44,.60);h=smf(dp,.24,.50);W*=(1-g)[:,None];W[:,BI[f'sleeve_{s}_0']]+=g*(1-h);W[:,BI[f'sleeve_{s}_1']]+=g*h
    return W/W.sum(1,keepdims=True)
# paint and put
def painted():_clay.unwrap=laid_front(fv,ff);m,i,uv=coat(FG,'face',fv,ff,np.zeros((len(fv),1)),fn,clayed(g,fv,ff,fn,CRK,HAIR,SPL),PX,1152,896,rough=.60,cav=0,q=86,es=512);_clay.unwrap=_unwrap;return m,i,uv,FG.tex['face']
m,i,uv,FG.tex['face']=kept('paint',painted) if KEEP>1 else painted();FG.tex['face']['glow']=[.9,1.,.8];jw=g.jaw(fv);W=np.zeros((len(fv),len(P.B)));W[:,BI['jaw']]=jw;W[:,BI['head']]=1-jw;FG.put('hide|face',fig(fv[m]),i,uv,W[m],V3(.74,.64,.56),fn[m]);now('face painted')
A_=rings(hv,hf);hev=eased(np.clip(((hv-eased(hv,hf,14,A=A_))*hn).sum(1)/.0045,-1.6,1.6),hf,2,A=A_);HT=cKDTree(hv)
def hand_look(p,n):
    g1,g2,g3=NZ[0](p,16.,3),NZ[1](p,70.,2),NZ[2](p,5.,2);form=hev[HT.query(p,k=3,workers=-1)[1]].mean(1);c=G_(146,138,122)*(1+.05*g1+.03*g2+.06*g3)[:,None];q=smf(g3+.5*g1,.3,1.4)[:,None]*.35;c=c*(1-q)+G_(150,128,132)*q;c=c*(1+.22*np.clip(form,0,1.3)-.74*np.clip(-form,0,1.25))[:,None]**np.array([1.,1.02,1.05])
    w=np.min([np.linalg.norm(p-J[f'arm_{s}_02'],axis=1) for s in 'LR'],0);k=smf(.24-w,0,.16)[:,None]*.6;c=c*(1-k)+G_(92,88,80)*k;t=np.min([np.linalg.norm(p-c_,axis=1) for *_,c_ in TIP],0);k=smf(.09-t,0,.08)[:,None]*.45;c=c*(1-k)+G_(216,214,204)*k;return np.clip(c,0,1),.0006*g1+.0004*g2,None
def hpaint():m,i,uv=coat(FG,'hand',hv,hf,np.zeros((len(hv),1)),hn,hand_look,PX,640,512,rough=.92,cav=20,q=84);return m,i,uv,FG.tex['hand']
m,i,uv,FG.tex['hand']=kept('hpaint',hpaint) if KEEP>1 else hpaint();hW=full(hW);FG.put('hide|hand',hv[m],i,uv,hW[m],np.ones(3),hn[m])
def ragged(r,g_):n=512;yy,xx=np.mgrid[:n,:n];th=np.sin(xx*np.pi/2)*.5+np.sin(yy*np.pi/2)*.5;c=G_(168,162,144)*(1+.03*th+.06*g_(26)+.03*g_(4))[...,None];s=smooth(g_(34)+.4*g_(8),.4,1.8)[...,None]*.5;c=c*(1-s)+G_(112,100,82)*s;return c,1.0*th+.8*g_(2)
tile('m-rag',FG.tex,ragged,512,640,.94,.20);FG.tex['rag']={**FG.tex.pop('m-rag'),'bumps':512}
SW=hung(X);ev=eased(np.clip(((X-eased(X,T,10))*N).sum(1)/.010,-1.5,1.5),T,1);tone=(.92+.12*np.clip(ev,0,1)-.62*np.clip(-ev,0,1.25))[:,None]**np.array([.95,1.03,1.10]);dirt=smf(Y1-X[:,1],0,.4)[:,None]*.42;tone=tone*(1-dirt*V3(.9,1.,1.05));NF=n_(N+np.c_[0*X[:,0],0*X[:,0],.6*np.clip((X[:,2]+.1)/.06,-1,1)])
FG.put('hide|rag',X,T,at*1.5,SW,tone,NF);FG.put('hide|rag',X-N*.007,T[:,::-1],at*1.5,SW,tone*.40,-NF)
# smoke: thin curls that leave the wrists and the finger ends
SMK=np.random.default_rng(5)
def curl(p,d,L,R,w,b0,b1,ph):
    n=18;t=np.linspace(0,1,n);d=n_(d);sd=n_(np.cross(d,[.2,1,.3]));up=n_(np.cross(sd,d));C=p+d*(t*L)[:,None]+sd*(w*np.sin(t*5.5+ph)*t)[:,None]+up*(w*1.2*np.cos(t*4.3+ph)*t+.25*L*t*t)[:,None]+V3(0,1,0)*(.30*L*t**2)[:,None];V,F,U,Nn=tube(C,R*np.interp(t,[0,.2,.55,1],[.55,1,.6,.03]),7,flat=.45);W=np.zeros((len(V),len(P.B)));k=smf(U[:,1],.15,.6);W[:,BI[b0]]+=1-k;W[:,BI[b1]]+=k;FG.put('hide|hand',V,F,np.full((len(V),2),.0)+uvs,W,V3(1.,1.,1.)*(.80+.20*U[:,1:2]),Nn)
uvs=uv[np.argmin(np.linalg.norm(hv[m]-TIP[2][4],axis=1))]
for s,f,a,b,c in TIP:
    if f in (2,3,4):curl(b,n_(c-b)*.5+V3(0,.55,.15)+.25*SMK.normal(size=3),.26+.08*SMK.random(),.017,.05,f'fist_{s}_3',f'fist_{s}_3',f*1.7)
for s,m_ in (('L',1),('R',-1)):
    w=J[f'arm_{s}_03']
    for k in range(3):curl(w+V3(0,.03,.01)*(k-1)+V3(m_*.03*k,0,0),V3(m_*.5,.75,.3*(k-1)),.32,.022,.07,f'arm_{s}_03',f'wisp_{s}_1',k*2.1)
MORE=dict(hang=HANG);now('dressed')
