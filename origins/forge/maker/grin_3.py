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
BT={n:cKDTree(b[0]) for n,b in BD.items()};SH=Noise(77)
def band(n,p):
    C,R,a,b,t,fl=BD[n];_,i=BT[n].query(p,workers=-1);q=p-C[i];T=np.cross(a[i],b[i]);s=(q*T).sum(1);x=(q*a[i]).sum(1);y=(q*b[i]).sum(1);r=R[i];w=1.30;y=y-.35*(1-fl[i])*(x*x/(r*w+.01)-.4*r);k=np.hypot(x/w,y/fl[i]);an=np.arctan2(y/fl[i],x/w);ph=t[i]*5.+ord(n)
    xx=x/(r*w+.004)*(1+.12*np.sin(t[i]*7+ph));fd=np.abs(np.sin(xx*3.6+.9*np.sin(t[i]*4+ph)+.35*SH(p,.8)))**.7+.45*np.abs(np.sin(xx*7.3+1.7*ph+.4*SH(p,1.1)));d=(k-r)*fl[i]**.5+(.40*r+.004)*np.minimum(1,r/.06)*(.70-fd)*.62;end=np.maximum(np.abs(s)-.01,0)*((i==0)|(i==len(C)-1));return np.hypot(np.maximum(d,0),end)+np.minimum(d,0)
def shroud(p):
    d=None
    for n in BD:e=band(n,p);d=e if d is None else join(d,e,.016)
    d=join(d,ell(p,[0,.34,0],[.60,.42,.50]),.03);return np.maximum(d,.012-p[:,1])
def wound():v,f=carve(shroud,(-1.42,-.01,-.98),(1.42,1.42,1.08),.0125*(1.3 if QUICK else 1),{0:24000,1:16000}[bool(QUICK)]);v=relaxed(shroud,v,f,2,.005);return v,f,facing(shroud,v,.005)
sv,sf,sn=kept('wound',wound);now(f'shroud {len(sf)}')
D_=np.array([band(n,sv) for n in BD]);own=D_.argmin(0);names=list(BD);SW=np.zeros((len(sv),len(P.B)));hb=smf(sv[:,1],.55,1.15);base=np.zeros_like(SW);base[:,BI['root']]=(1-hb)*.55;base[:,BI['hips']]=(1-hb)*.45;base[:,BI['spine']]=hb*(1-smf(sv[:,1],1.0,1.25)*.7);base[:,BI['head']]=hb*smf(sv[:,1],1.0,1.25)*.7
SW+=base
for k,n in enumerate(names):
    if n not in ENDS:continue
    m=own==k;C,R,a,b,t,fl=BD[n];e=ENDS[n];_,i=BT[n].query(sv[m]);u=t[i];f=smf(u,e-.06,e+.10);c1=smf(u,e+(1-e)*.22,e+(1-e)*.42);c2=smf(u,e+(1-e)*.52,e+(1-e)*.74);q=np.zeros((m.sum(),len(P.B)));q[:,BI[f'end_{n}_0']]=(1-c1);q[:,BI[f'end_{n}_1']]=c1*(1-c2);q[:,BI[f'end_{n}_2']]=c1*c2;q/=q.sum(1,keepdims=True);SW[m]=base[m]*(1-f[:,None])+q*f[:,None]
A_=rings(sv,sf);b_=eased(sv,sf,3,A=A_);sev=eased(np.clip(((b_-eased(b_,sf,26,A=A_))*sn).sum(1)/.012,-1.6,1.6),sf,2,A=A_);STr=cKDTree(sv)
def dyed(p,n):      # sea-snail purple, worn pale along the folds, lit from the fire where it faces it
    g1,g2,g3=NZ[0](p,14.,3),NZ[1](p,60.,2),NZ[2](p,3.,2);form=sev[STr.query(p,k=3,workers=-1)[1]].mean(1);c=G_(86,44,94)*(1+.07*g1+.04*g2+.10*g3)[:,None];q=smf(form,.25,1.4)[:,None]*.55;c=c*(1-q)+G_(146,92,142)*q;c=c*(1-.76*smf(-form,.0,1.2))[:,None]**np.array([1.,1.1,.95])
    wv=np.sin(p[:,1]*700+p[:,0]*300)*np.sin(p[:,0]*600-p[:,2]*640);c=c*(1+.03*wv)[:,None];fr=np.exp(-np.linalg.norm((p-V3(-.02,.92,.30))/[.42,.34,.42],axis=1)**2*1.6);inn=smf(((V3(0,.95,.1)-p)*n).sum(1)/(np.linalg.norm(p-V3(0,.95,.1),axis=1)+1e-6),-.15,.75);e=np.outer(fr*inn*.55,[1.,.40,.09]);c=c*(1-.5*smf(.10-p[:,1],0,.10))[:,None];return np.clip(c,0,1),.0005*g1+.0004*g2,np.clip(e,0,1)
def spaint():m,i,uv=coat(FG,'shroud',sv,sf,np.zeros((len(sv),1)),sn,dyed,PX,1024,640,rough=.72,cav=12,q=84,es=256);return m,i,uv,FG.tex['shroud']
m,i,uv,FG.tex['shroud']=kept('spaint',spaint) if KEEP>1 else spaint();FG.put('hide|shroud',sv[m],i,uv,SW[m],V3(.70,.62,.72),sn[m]);now('shroud painted')
# the great face
def painted():_clay.unwrap=laid_front(fv,ff);m,i,uv=coat(FG,'face',fv,ff,np.zeros((len(fv),1)),fn,clayed(g,fv,ff,fn,CRK,HAIR,SPL),PX,1152,768,rough=.74,cav=0,q=86,es=512);_clay.unwrap=_unwrap;return m,i,uv,FG.tex['face']
m,i,uv,FG.tex['face']=kept('paint',painted) if KEEP>1 else painted();FG.tex['face']['glow']=[1.7,1.6,1.4];jw=g.jaw(fv);W=np.zeros((len(fv),len(P.B)));W[:,BI['jaw']]=jw;W[:,BI['head']]=1-jw;FG.put('hide|face',fig(fv[m]),i,uv,W[m],V3(.80,.77,.72),fn[m]);now('face painted')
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
    s=(mv[m]-V3(0,.772,.075))*[1+.06*rr.normal(),1+.05*rr.normal(),1.05]*k;tn=(.98+.10*rr.normal())*V3(1,1+.02*rr.normal(),1+.03*rr.normal());FG.put('hide|mini',s@R.T+c,i,uv,f'mask_{q}',np.clip(tn,.75,1)*V3(.74,.70,.65),mn[m]@R.T)
th,ph=np.mgrid[0:13,0:25];th=th/12*np.pi;ph=ph/24*2*np.pi;cv_=np.c_[(np.sin(th)*np.sin(ph)*.60).ravel(),(1.92+np.cos(th)*.66).ravel(),(-.12+np.sin(th)*np.cos(ph)*.46).ravel()];ci=np.array([k for a in range(12) for b in range(24) for k in ((a*25+b,(a+1)*25+b,a*25+b+1),(a*25+b+1,(a+1)*25+b,(a+1)*25+b+1))]);FG.put('hide|mini',cv_,ci,np.full((len(cv_),2),uv[np.argmax(mv[m][:,1])]),'head',V3(.20,.13,.11),n_(cv_-[0,1.92,-.12]))      # and dark between them
# fire
n=256;v_,u_=np.mgrid[:n,:n]/n;r=np.random.default_rng(9);nz=nd.gaussian_filter(r.normal(size=(n,n)),(16,5),mode='wrap');nz/=nz.std();h=np.clip(1.05-v_*1.02+.16*nz,0,1);fire=np.stack([np.clip(.25+h*1.6,0,1),np.clip(h*1.3-.10,0,1)**1.1,np.clip(h*1.6-1.05,0,1)],-1);save(fire,'m3-fire-c.png');save(fire,'m3-fire-e.png');FG.tex['fire']=dict(c='m3-fire-c.png',e='m3-fire-e.png',rough=1.,metal=0,size=256,es=256,glow=[1.5,1.35,1.1],q=84)
def flame(p,L,R,b,ph,lean=(0,0,0)):
    n=14;t=np.linspace(0,1,n);C=np.array(p,float)+V3(0,1,0)*(t*L)[:,None]+np.array(lean)*(t*t)[:,None]+np.c_[np.sin(t*5+ph)*t*.16*L,0*t,np.cos(t*4.2+ph)*t*.10*L];V,F,U,Nn=tube(C,R*np.interp(t,[0,.18,.45,.75,1],[.75,1.,.72,.36,.02]),9,flat=.55);FG.put('hide|fire',V,F,np.c_[U[:,0],.03+.94*U[:,1]],b,np.ones(3),Nn)
for k in range(13):x=-.34+.58*(k/12);flame((x,.70+.05*rr.random(),.30+.10*np.sin(k*2.4)),.42+.20*rr.random(),.105,f'flame_{k%3}',k*1.9)
for k in range(5):flame(fig([-.026+.013*k,.700-.0+.004*abs(k-2),.112]),.17+.05*(k%2),.050,'jaw',k*2.3)
V,F=cv_*0,ci;V=np.c_[cv_[:,0]*.75,.96+(cv_[:,1]-1.92)*.62,.20+(cv_[:,2]+.12)*.50];FG.put('hide|fire',V,F,np.c_[np.arctan2(V[:,0],V[:,2])/6.28+.5,np.clip(.10+(V[:,1]-.6)*.7,0,.7)],'spine',np.ones(3),n_(V-[0,.96,.1]))
now('dressed')
