# Three stars: one enormous laughing face, a crown of small ones that laugh with it, and a purple shroud wound up under them with a fire inside. Run by grinmask.py.
K_=2.45;PXW=lambda px,py,z:V3((px-617)*.002,(1400-py)*.002,z)      # places read off the painting, in metres
CROWN=[(622,190,.50,0,-26,0,1.10),(440,232,.34,-22,-20,6,1.0),(805,240,.34,22,-20,-6,1.0),(530,92,.02,-42,-52,16,1.05),(742,96,.02,42,-52,-16,1.05),(352,170,.06,-62,-30,10,.95),(905,215,.06,62,-30,-10,.95),(300,470,.30,-24,0,3,1.14),(925,470,.30,24,0,-3,1.10),(322,715,.28,-20,12,4,1.06),(905,722,.28,20,12,-4,1.06),
 (238,320,-.02,-74,-12,0,1.0),(1000,340,-.02,74,-12,0,1.0),(206,540,-.02,-80,2,0,1.05),(1030,545,-.02,80,2,0,1.05),(240,735,.0,-68,14,0,1.0),(996,735,.0,68,14,0,1.0)]
CROWN+=[(617+400*np.sin(np.radians(w)),y,.60*np.cos(np.radians(w))-.04,w,p,0,1.30) for y,p,ws in ((255,-20,(180,226,134)),(480,0,(157,203,248,112)),(705,12,(180,226,134,266,94))) for w in ws]+[(617,85,-.30,180,-50,0,1.1),(400,150,-.34,230,-40,0,1.),(834,150,-.34,130,-40,0,1.)]
J=[('root',None,(0,0,0)),('hips','root',(0,.55,0)),('spine','hips',(0,.95,-.05)),('head','spine',(0,1.25,-.10)),('jaw','head',fig([0,.7480,.045]))]
def turn(yw,pt,rl):
    a,b,c=np.radians([yw,pt,rl]);Y=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]]);X_=np.array([[1,0,0],[0,np.cos(b),-np.sin(b)],[0,np.sin(b),np.cos(b)]]);Z=np.array([[np.cos(c),-np.sin(c),0],[np.sin(c),np.cos(c),0],[0,0,1]]);return Y@X_@Z
PLACE=[]
for i,(px,py,z,yw,pt,rl,k) in enumerate(CROWN):R=turn(yw,pt,rl);c=PXW(px,py,z);PLACE.append((R,c,k*K_));J.append((f'mask_{i}','head',c-R@V3(0,0,.10)))
# the shroud: thick lengths of cloth wound round and over each other, some of their ends curling up off the floor
BANDS=dict(
 A=([(.52,1.22,.16),(.47,1.0,.40),(.22,.76,.56),(-.16,.50,.62),(-.54,.32,.52),(-.86,.30,.38),(-1.05,.50,.30),(-1.04,.76,.27),(-.90,.93,.27),(-.92,1.06,.26)],[.17,.20,.21,.20,.18,.15,.115,.075,.045,.006]),
 B=([(-.55,1.22,.14),(-.55,.98,.34),(-.36,.74,.46),(.02,.54,.48),(.44,.34,.50),(.80,.25,.42),(1.02,.42,.32),(1.07,.68,.28),(.95,.88,.26),(1.0,1.04,.24)],[.17,.19,.19,.18,.18,.15,.115,.075,.045,.006]),
 C=([(-.60,.13,.55),(-.30,.17,.80),(.05,.20,.84),(.42,.13,.74),(.78,.10,.56),(1.08,.18,.46),(1.20,.40,.40)],[.12,.14,.15,.13,.12,.075,.006]),
 D=([(.20,.12,.60),(-.36,.12,.74),(-.84,.10,.66),(-1.13,.15,.55),(-1.31,.34,.48)],[.12,.13,.115,.075,.006]),
 E=([(-.50,1.22,-.20),(-.46,1.0,-.42),(-.20,.76,-.56),(.18,.50,-.60),(.58,.31,-.50),(.88,.28,-.42),(1.06,.48,-.40),(1.05,.72,-.42),(.94,.90,-.44)],[.17,.20,.21,.20,.18,.15,.10,.06,.006]),
 F=([(.50,1.22,-.20),(.52,.98,-.36),(.30,.72,-.46),(-.08,.52,-.52),(-.48,.32,-.54),(-.84,.24,-.48),(-1.06,.40,-.44),(-1.10,.64,-.44),(-1.0,.84,-.45)],[.17,.19,.19,.18,.18,.15,.10,.06,.006]),
 G=([(.65,.12,-.40),(.20,.16,-.74),(-.25,.17,-.76),(-.66,.11,-.62),(-.92,.17,-.66),(-1.02,.36,-.70)],[.12,.14,.14,.12,.075,.006]),
 H=([(-.66,1.24,.0),(-.64,1.0,.02),(-.60,.7,.05),(-.66,.36,.08),(-.74,.12,.12)],[.15,.17,.17,.18,.17]),I=([(.66,1.24,.0),(.64,1.0,.02),(.60,.7,.05),(.66,.36,.08),(.74,.12,.12)],[.15,.17,.17,.18,.17]),
 K=([(-.40,1.26,.22),(-.42,1.02,.36),(-.36,.84,.42),(-.20,.66,.44)],[.09,.095,.10,.10]),L=([(-.62,1.24,.24),(-.66,1.0,.32),(-.62,.74,.36),(-.50,.50,.40)],[.09,.10,.11,.12]))
ENDS={'A':.52,'B':.52,'C':.60,'D':.45,'E':.52,'F':.52,'G':.56};BD={}
for n,(q,r) in BANDS.items():
    m=110;t=np.linspace(0,1,m);C=curve(q,m);R=np.interp(t,np.linspace(0,1,len(r)),r);T=n_(np.gradient(C,axis=0));o=n_(C*[1,0,1]+[1e-6,0,0]);b=n_(o-T*(o*T).sum(1)[:,None]);a=np.cross(b,T);BD[n]=(C,R,a,b,t,np.interp(t,[0,.45,.8,1],[.80,.72,.40,.30] if n in ENDS else [.8,.8,.8,.8]))
    if n in ENDS:
        e=ENDS[n]
        for j in range(3):J.append((f'end_{n}_{j}','root' if j==0 else f'end_{n}_{j-1}',C[int((e+(1-e)*j*.30)*(m-1))]))
for i in range(3):J.append((f'flame_{i}','spine',V3([-.18,.0,.16][i],.74,.22)))
P=Bones(J);FG=Figure(f'm{STAR}',P.B,P.J);BI={b:i for i,b in enumerate(P.B)};print('bones',len(P.B))
# each length is one real sheet: laid along its line, pleated lengthwise in long soft folds, its edges turned under; where it lets go of the body it thins out to a wavy hem
def length(n,m=54,w=21):
    C,R,a,b,t,fl=BD[n];e=ENDS.get(n,2.);i=np.linspace(0,len(C)-1,m).astype(int);C=nd.gaussian_filter1d(C,2.5,axis=0,mode='nearest')[i];T=n_(np.gradient(C,axis=0));o=nd.gaussian_filter1d(b,5,axis=0,mode='nearest')[i];o=n_(o-T*(o*T).sum(1)[:,None]);a=np.cross(o,T);t=t[i];ph=ord(n)*1.7;fr=smf(t,e-.04,min(e+.30,1.)) if n in ENDS else 0*t      # how far it has let go
    wd=np.maximum(R[i]*1.42,np.where(fr>0,.150-.045*smf(t,.80,1.),0)*fr);u=np.linspace(-1,1,w);U,V=np.meshgrid(u,t);F_=fr[:,None];Rr=np.maximum(R[i],.05)[:,None]
    arch=np.sqrt(np.clip(1-np.abs(U)**2.4,0,1))*.92-.42;sway=U*6.2+.8*np.sin(V*5+ph)+.5*np.sin(V*11+2*ph);pl=.60*np.sin(sway)+.28*np.sin(U*11.5+ph+1.3*np.sin(V*7+ph))+.12*np.sin(U*19+V*6);flat=1-np.abs(U)**6
    y=Rr*(arch*(1-.93*F_)+.25*pl*flat*(1-.5*F_))+F_*(.030*np.sin(U*4.4+V*13+ph)+.018*np.sin(U*7.5-V*19));x=U*wd[:,None]*(1-.10*(1-F_)*np.abs(U)**3)
    drift=F_*smf(V,.86,1.)*(.035*np.sin(U*5.2+ph)+.02*np.sin(U*9.1));X=C[:,None]+a[:,None]*x[...,None]+o[:,None]*y[...,None]+T[:,None]*drift[...,None];X[...,1]=np.maximum(X[...,1],.012+.010*(1+U)*.5);X=X.reshape(-1,3)
    F=np.array([k for q in range(m-1) for r in range(w-1) for k in ((q*w+r,q*w+r+1,(q+1)*w+r),((q+1)*w+r,q*w+r+1,(q+1)*w+r+1))]);N=normals(X,F);up=np.repeat(o,w,0)
    if (N*up).sum()<0:F=F[:,::-1];N=-N
    L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];return X,F,N,np.c_[(U*wd[:,None]).ravel()*1.6,np.repeat(L,w)*1.6],V.ravel(),(pl*flat).ravel(),fr.repeat(w),np.abs(U).ravel()
def baseW(p):hb=smf(p[:,1],.55,1.15);W=np.zeros((len(p),len(P.B)));up=smf(p[:,1],1.0,1.25)*.7;W[:,BI['root']]=(1-hb)*.55;W[:,BI['hips']]=(1-hb)*.45;W[:,BI['spine']]=hb*(1-up);W[:,BI['head']]=hb*up;return W
def dye(r,g_):n=512;yy,xx=np.mgrid[:n,:n];th=np.sin(xx*np.pi/2)*.5+np.sin(yy*np.pi/2)*.5;a=nd.gaussian_filter(r.normal(size=(n,n)),(40,2.),mode='wrap');a/=a.std();return G_(110,66,112)*(1+.03*th+.012*a+.04*g_(40))[...,None],1.*th+.25*a      # sea-snail purple gone to plum: a weave, and long soft creases
tile('m-shroud',FG.tex,dye,512,640,.88,.14);FG.tex['shroud']={**FG.tex.pop('m-shroud'),'bumps':512}
for n in BD:
    X,F,N,uv_,t_,pl,fr,ed=length(n);W=baseW(X)
    if n in ENDS:e=ENDS[n];f=smf(t_,e-.06,e+.10)[:,None];c1=smf(t_,e+(1-e)*.22,e+(1-e)*.42);c2=smf(t_,e+(1-e)*.52,e+(1-e)*.74);q=np.zeros_like(W);q[:,BI[f'end_{n}_0']]=1-c1;q[:,BI[f'end_{n}_1']]=c1*(1-c2);q[:,BI[f'end_{n}_2']]=c1*c2;W=W*(1-f)+q*f
    tone=(.66+.34*np.clip(pl,-1.,1.)+.10*fr)*(1-.45*(1-fr)*smf(ed,.72,1.))*(1-.35*smf(.12-X[:,1],0,.12));warm=np.exp(-np.linalg.norm((X-V3(-.02,.98,.34))/[.30,.24,.34],axis=1)**2*1.4);col=np.clip(tone[:,None]**np.array([1.,1.10,.98])*(1+warm[:,None]*[.9,.35,.0]),0,1)
    NF=n_(N+np.c_[0*X[:,0],.10+0*X[:,0],.75*np.clip(X[:,2]/.10,-1,1)]);FG.put('hide|shroud',X,F,uv_,W,col,NF)      # its sides lean to the front or the back, or the court rims every fold with gold
    k=fr>.12;kf=k[F].all(1)
    if kf.any():FG.put('hide|shroud',X-N*.008,F[kf][:,::-1],uv_,W,col*.62,n_(-N+[0,0,.5]))      # the back of what has let go
th,ph=np.mgrid[0:11,0:21];th=th/10*np.pi;ph=ph/20*2*np.pi;kv=np.c_[(np.sin(th)*np.sin(ph)*.56).ravel(),(.42+np.cos(th)*.44).ravel(),(np.sin(th)*np.cos(ph)*.46).ravel()];kv[:,1]=np.maximum(kv[:,1],.01);kf=np.array([k for a in range(10) for b in range(20) for k in ((a*21+b,(a+1)*21+b,a*21+b+1),(a*21+b+1,(a+1)*21+b,(a+1)*21+b+1))]);FG.put('hide|shroud',kv,kf,kv[:,[0,1]],baseW(kv),V3(.22,.20,.24),n_(kv-[0,.42,0]))      # dark between them
now('shroud laid')
# the great face
def painted():_clay.unwrap=laid_front(fv,ff);m,i,uv=coat(FG,'face',fv,ff,np.zeros((len(fv),1)),fn,clayed(g,fv,ff,fn,CRK,HAIR,SPL),PX,1152,768,rough=.74,cav=0,q=86,es=512);_clay.unwrap=_unwrap;return m,i,uv,FG.tex['face']
m,i,uv,FG.tex['face']=kept('paint',painted) if KEEP>1 else painted();FG.tex['face']['glow']=[1.7,1.6,1.4];jw=g.jaw(fv);W=np.zeros((len(fv),len(P.B)));W[:,BI['jaw']]=jw;W[:,BI['head']]=1-jw;FG.put('hide|face',fig(fv[m]),i,uv,W[m],V3(.74,.64,.56),fn[m]);now('face painted')
# the small ones: one mask carved once, set round it
g1_=Grin(1,small=True)
def mini():
    import fast_simplification as fs
    v,f=carve(g1_.sdf,(-.090,.660,.0),(.090,.892,.195),.0020,10**8,keep='big');v=relaxed(g1_.sdf,v,f);v,f=fs.simplify(v.astype(f4),f.astype(np.int32),target_count=1250,agg=6);v=v.astype(float);f=f.astype(int);return v,f,facing(g1_.sdf,v,.002)
mv,mf,mn=kept('mini',mini);now(f'mini {len(mf)}')
def minted():
    import fast_simplification as fs
    _clay.unwrap=laid_front(mv,mf);h0,h1=HAIR,None;v,f=carve(g1_.sdf,(-.090,.660,.0),(.090,.892,.195),.0026,16000,keep='big');lk=clayed(g1_,v,f,facing(g1_.sdf,v,.001),[],[np.array([[-.03,.86],[-.027,.845],[-.033,.832]]),np.array([[.045,.778],[.040,.765]])],[]);T=cKDTree(v);fine=facing(g1_.sdf,v,.001)
    m,i,uv=coat(FG,'mini',mv,mf,np.zeros((len(mv),1)),mn,lk,768,512,512,rough=.80,cav=0,q=86);_clay.unwrap=_unwrap;return m,i,uv,FG.tex['mini']
m,i,uv,FG.tex['mini']=kept('mpaint',minted) if KEEP>1 else minted();rr=np.random.default_rng(4)
for q,(R,c,k) in enumerate(PLACE):
    s=(mv[m]-V3(0,.772,.075))*[1+.06*rr.normal(),1+.05*rr.normal(),1.05]*k;tn=(.98+.10*rr.normal())*V3(1,1+.02*rr.normal(),1+.03*rr.normal());FG.put('hide|mini',s@R.T+c,i,uv,f'mask_{q}',np.clip(tn,.75,1)*V3(.68,.58,.50),n_(mn[m]+[0,0,.40*1.])@R.T)
th,ph=np.mgrid[0:13,0:25];th=th/12*np.pi;ph=ph/24*2*np.pi;cv_=np.c_[(np.sin(th)*np.sin(ph)*.60).ravel(),(1.92+np.cos(th)*.66).ravel(),(-.12+np.sin(th)*np.cos(ph)*.46).ravel()];ci=np.array([k for a in range(12) for b in range(24) for k in ((a*25+b,(a+1)*25+b,a*25+b+1),(a*25+b+1,(a+1)*25+b,(a+1)*25+b+1))]);FG.put('hide|mini',cv_,ci,np.full((len(cv_),2),uv[np.argmax(mv[m][:,1])]),'head',V3(.20,.13,.11),n_(cv_-[0,1.92,-.12]))      # and dark between them
# fire
n=256;v_,u_=np.mgrid[:n,:n]/n;r=np.random.default_rng(9);nz=nd.gaussian_filter(r.normal(size=(n,n)),(16,5),mode='wrap');nz/=nz.std();h=np.clip(1.05-v_*1.02+.16*nz,0,1);fire=np.stack([np.clip(.25+h*1.6,0,1),np.clip(h*1.3-.10,0,1)**1.1,np.clip(h*1.6-1.05,0,1)],-1);save(fire,'m3-fire-c.png');save(fire,'m3-fire-e.png');FG.tex['fire']=dict(c='m3-fire-c.png',e='m3-fire-e.png',rough=1.,metal=0,size=256,es=256,glow=[1.5,1.35,1.1],q=84)
def flame(p,L,R,b,ph,lean=(0,0,0)):
    n=14;t=np.linspace(0,1,n);C=np.array(p,float)+V3(0,1,0)*(t*L)[:,None]+np.array(lean)*(t*t)[:,None]+np.c_[np.sin(t*5+ph)*t*.16*L,0*t,np.cos(t*4.2+ph)*t*.10*L];V,F,U,Nn=tube(C,R*np.interp(t,[0,.18,.45,.75,1],[.75,1.,.72,.36,.02]),9,flat=.55);FG.put('hide|fire',V,F,np.c_[U[:,0],.03+.94*U[:,1]],b,np.ones(3),Nn)
for k in range(13):x=-.34+.58*(k/12);flame((x,.70+.05*rr.random(),.30+.10*np.sin(k*2.4)),.42+.20*rr.random(),.105,f'flame_{k%3}',k*1.9)
for k in range(5):flame(fig([-.026+.013*k,.700-.0+.004*abs(k-2),.112]),.17+.05*(k%2),.050,'jaw',k*2.3)
V,F=cv_*0,ci;V=np.c_[cv_[:,0]*.75,.96+(cv_[:,1]-1.92)*.62,.20+(cv_[:,2]+.12)*.50];FG.put('hide|fire',V,F,np.c_[np.arctan2(V[:,0],V[:,2])/6.28+.5,np.clip(.10+(V[:,1]-.6)*.7,0,.7)],'spine',np.ones(3),n_(V-[0,.96,.1]))
now('dressed')
