# Run by pataikos.py once he is carved: belt, kilt of split boards, cap, oar, and the paint on them all.
from move import Mover
M0=Mover(P);HR,HL=M0.hand['R'],M0.hand['L'];P.add('staff','arm_R_03',HR['at']);IX=P.B.index
ARM_=[i for i,b in enumerate(P.B) if b.startswith(('arm','fist','index','thumb')) and 'collar' not in b];pad=lambda W:np.c_[W,np.zeros((len(W),len(P.B)-W.shape[1]))];bw=pad(bw);ARM=bw[:,ARM_].sum(1)
TR=bf[(ARM[bf].max(1)<.3)&(bw[bf][:,:,IX('head')].min(1)<.99)];TORSO=bvh(bv,TR);HY=J['hips'][1];WAIST=HY+.075;HEM=HY-.300
def girth(y,a,far=.7):
    o=[];a=np.atleast_1d(a);y=np.broadcast_to(y,a.shape)
    for q,h in zip(a,y):d=np.array([np.sin(q),0,np.cos(q)]);t=TORSO.ray_cast(tuple(np.array([0,h,DECK[2]])+d*far),tuple(-d),far);o.append(far-t[3] if t[0] is not None else np.nan)
    o=np.array(o);b=np.isnan(o);o[b]=np.nanmean(o);return o
NB=13;KA=np.arange(NB)/NB*2*np.pi;KW=2*np.pi/NB
for i,a in enumerate(KA):P.add(f'kilt_{i}','hips',np.array([np.sin(a),0,np.cos(a)])*(girth(WAIST-.03,a)[0]+.015)+[0,WAIST-.04,DECK[2]])
if STAR==3:exec(open(os.path.join(HERE,'pataikos_prow_joints.py')).read())
bw=pad(bw);FG=Figure(f'p{STAR}',P.B,P.J);SM=Smith(FG,P.B,1.4);W1=lambda n:FG.bone(n,1)[0]
PC=[]      # everything of wood shares one painting: (corners, faces, normals, weights, what it is)
def piece(V,F,W,kind,N=None):
    if isinstance(W,str):W=np.repeat(W1(W)[None],len(V),0)
    PC.append((V,F,normals(V,F) if N is None else N,W,np.full(len(V),kind) if np.isscalar(kind) else kind))
piece(bv,bf,bw,np.where(hair,1,0),bn)
# ------------------------------------------------------------------ the kilt: boards split along the grain, each hung from the belt by itself
def boards():
    r=np.random.default_rng(11);A=np.linspace(0,2*np.pi,97);top=nd.gaussian_filter1d(girth(WAIST-.03,A[:-1]),2,mode='wrap');low=nd.gaussian_filter1d(np.maximum(girth(HY-.10,A[:-1]),top),3,mode='wrap')
    for i,a in enumerate(KA):
        nu,nv=11,15;front=np.exp(-((a+np.pi)%(2*np.pi)-np.pi)**2/.3);L=(WAIST-HEM)*(1+.10*front+.05*r.normal());us=np.linspace(-1,1,nu);bite=np.interp(us,np.linspace(-1,1,7),r.uniform(0,.12,7))+.05*r.random(nu);half=KW*.5*(1.10 if i%2 else 1.02);X=[];lift=.013*(i%2)
        for s_ in (1,0):
            for v in np.linspace(0,1,nv):
                for j,u in enumerate(us):
                    th=a+u*half;v_=v*(1-bite[j]*smooth(v,.6,1.));R0=np.interp(th%(2*np.pi),A[:-1],top,period=2*np.pi);R1=np.interp(th%(2*np.pi),A[:-1],low,period=2*np.pi)
                    fold=.011*np.cos(u*np.pi*1.0)*(.4+.6*v)+.006*np.cos(u*np.pi*3)*v;rr=R0+(R1-R0)*smooth(v_,0,.55)+.012+.016*v_+lift+fold-(.020 if not s_ else 0)-.010*abs(u)**6;X.append([np.sin(th)*rr,WAIST-.015-L*v_,np.cos(th)*rr+DECK[2]])
        X=np.array(X);m=nu*nv;F=[]
        for b in range(nv-1):
            for c in range(nu-1):q=b*nu+c;F+=[(q,q+nu,q+1),(q+1,q+nu,q+nu+1),(m+q,m+q+1,m+q+nu),(m+q+1,m+q+nu+1,m+q+nu)]
        rim=[c for c in range(nu)]+[b*nu+nu-1 for b in range(1,nv)]+[(nv-1)*nu+c for c in range(nu-2,-1,-1)]+[b*nu for b in range(nv-2,0,-1)]
        for k in range(len(rim)):p_,q_=rim[k],rim[(k+1)%len(rim)];F+=[(p_,q_,m+p_),(q_,m+q_,m+p_)]
        F=np.array(F);F=orient(X,F);piece(X,F,f'kilt_{i}',2)
boards()
# the belt, cut from the same block, with a square buckle standing out from it
A=np.linspace(0,2*np.pi,73);BG=nd.gaussian_filter1d(girth(WAIST,A[:-1]),2,mode='wrap');BG=np.r_[BG,BG[:1]];pr=np.array([[.004,-.036],[.026,-.034],[.032,-.026],[.027,-.020],[.027,.020],[.032,.026],[.026,.034],[.004,.036]])
X=np.array([[np.sin(a)*(g+q[0]),WAIST+q[1]+.004*np.sin(a*3),np.cos(a)*(g+q[0])+DECK[2]] for a,g in zip(A,BG) for q in pr]);k=len(pr);F=np.array([q for i in range(72) for j in range(k-1) for q in ((i*k+j,i*k+k+j,i*k+j+1),(i*k+j+1,i*k+k+j,i*k+k+1+j))]);N=normals(X,F)
if (N*((X-DECK)*[1,0,1])).sum()<0:F=F[:,::-1];N=-N
W=np.zeros((len(X),len(P.B)));W[:,IX('hips')]=.6;W[:,IX('spine_01')]=.4;piece(X,F,W,3,N)
bz=BG[0]+.030+DECK[2];c0=np.array([0,WAIST,bz]);v,f=mesh(lambda p:cut(join(rbox(p.reshape(-1,3),c0,[.056,.050,.013],.010),rbox(p.reshape(-1,3),c0+[0,0,.010],[.022,.018,.012],.006),.002),np.maximum(rbox(p.reshape(-1,3),c0+[0,0,.012],[.040,.034,.008],.006),-rbox(p.reshape(-1,3),c0+[0,0,.012],[.022,.018,.03],.006)),.002).reshape(p.shape[:-1]),c0-[.07,.065,.03],c0+[.07,.065,.04],.0035,2200);piece(v,f,W[:1].repeat(len(v),0),5)
# ------------------------------------------------------------------ an oar for a club
if STAR==2:
    at,g_,f_=HR['at'],HR['g'],HR['f'];s_g=np.cross(g_,f_);LO,B0,B1=-.34,.62,1.10
    def oar(p):
        s=p.shape[:-1];p=p.reshape(-1,3)-at;t=p@g_;x=p@s_g;z=p@f_-.010*np.sin(t*5);d=np.maximum(np.hypot(x,z)-(.0275+.004*np.sin(t*9)+.016*np.exp(-((t-LO)/.035)**2)-.004*smooth(t,.2,.6)),np.maximum(LO-t,t-B0-.2))
        w=.128*np.sqrt(np.clip(1-np.abs((t-(B0+B1)/2-.02)/((B1-B0)/2+.05))**2.6,0,1))*(1-.22*smooth(-t,-B0-.16,-B0+.04));b=np.maximum(np.abs(x)-w,np.abs(z)-(.024-.09*np.abs(x)));b=np.maximum(b,-(np.hypot(x-.075,(t-B1)*.9)-.050));b=np.maximum(b,-(np.hypot((x+.045)*3.2,t-B1-.03)-.105));b=join(b*.8,np.maximum(np.maximum(np.abs(x)-.016,np.abs(z)-.034+.05*(t-B0)),t-B1+.12),.012);b=np.maximum(np.maximum(b,B0-.02-t),t-B1-.03)
        return join(d,b,.014).reshape(s)
    c=at+g_*(LO+B1)/2;e=np.abs(g_)*(B1-LO)/2+.17;v,f=carve(lambda p:oar(p),c-e,c+e,.005,5200);piece(v,f,'staff',4,facing(oar,v))
if STAR==3:exec(open(os.path.join(HERE,'pataikos_prow.py')).read())
# ------------------------------------------------------------------ old wood: the grain runs down him and along his arms, it has split, and what paint is left is flaking
AV,AN,AW,AK=[np.concatenate([q[i] for q in PC]) for i in (0,2,3,4)];o=np.r_[0,np.cumsum([len(q[0]) for q in PC])];AF=np.vstack([q[1]+b for q,b in zip(PC,o)]);AT=cKDTree(AV);AX=np.tile([0,1.,0],(len(AV),1))
for S_ in 'LR':
    for b,(a_,c_e) in {'01':('01','02'),'02':('02','03'),'twist':('02','03')}.items():
        k=AW[:,IX(f'arm_{S_}_{b}')];AX[k>.5]=n_(J[f'arm_{S_}_{c_e}']-J[f'arm_{S_}_{a_}'])
    k=AW[:,[i for i,q in enumerate(P.B) if q.endswith((f'_{S_}_03',f'_{S_}_1',f'_{S_}_2',f'_{S_}_3')) and not q.startswith(('leg','toe'))]].sum(1);AX[k>.5]=n_(J[f'fist_{S_}_1']-J[f'arm_{S_}_03'])
if STAR==2:AX[AK==4]=HR['g']
NZ=[Noise(40+i) for i in range(6)];SHD=eased(np.clip(((bv-eased(bv,bf,22))*bn).sum(1)/.0060,-1.6,1.6),bf,1);SHD=np.r_[SHD,np.zeros(len(AV)-len(bv))]
CUTS=[([(-.062,HY+.50),(-.055,HY+.38),(-.068,HY+.25),(-.060,HY+.13)],.0030),([(.050,HY+.56),(.043,HY+.42),(.052,HY+.30),(.047,HY+.12)],.0038),([(.050,hd([[0,ey+.075,0]])[0][1]),(.046,hd([[0,ey+.03,0]])[0][1]),(.074,hd([[0,ey+.004,0]])[0][1]),(.080,hd([[0,.768,0]])[0][1])],.0026)]
FCE=hd([[0,ey-.02,.14]])[0];FR=np.array([.11,.13,.11])*P.head/1.70;PAINT={1:0.,2:1.,3:1.}[STAR]
def look(p,n):
    d_,i=AT.query(p,k=3,workers=-1);w=1/(d_+1e-4);w/=w.sum(1,keepdims=True);form=(SHD[i]*w).sum(1);k=AK[i[:,0]];ax=AX[i[:,0]];al=(p*ax).sum(1);ac=p-al[:,None]*ax;y=p[:,1]
    st=lambda a,b:ac*a+ax*(al*b)[:,None];wob=NZ[0](p,5.,2);g1=NZ[1](st(1,.055),95.,2);g2=NZ[2](st(1,.09),240.);g3=NZ[3](st(1,.16),26.,2);big=NZ[4](p,6.,3);med=NZ[5](p,19.,3)
    rr=np.hypot(ac[:,0]+.03,ac[:,2]+.05-DECK[2])+.010*wob+.004*g3;ring=((rr/.0135)%1);ring=np.exp(-((ring-.5)/.20)**2)      # the years of the tree, where the blade cut across them
    hr=(k==1)*1.;face=np.exp(-(((p-FCE)/FR)**2).sum(1)*.9);bd=(k==0)*1.
    sp=NZ[1](st(1,.10),17.);gate=smooth(NZ[2](p,4.5),.25,.9);crack=np.exp(-(sp/.060)**2)*gate*(1-.9*face)*(1-hr)*(k!=5);c2=np.zeros(len(p))
    if STAR<4:
        for L,w_ in CUTS:
            a=np.array(L);x=np.interp(y,a[::-1,1],a[::-1,0]);u=(y-a[-1,1])/(a[0,1]-a[-1,1]);jag=.0050*NZ[3](p*[0,1,0],22.,2);t=w_*np.sqrt(np.clip(4*u*(1-u),0,1))+1e-5;c2=np.maximum(c2,np.exp(-((p[:,0]-x-jag)/t)**4)*(u>0)*(u<1)*(n[:,2]>-.1)*bd)
    crack=np.maximum(crack,c2)
    h=.00055*g1*(1-.4*face)+.00022*g2+.0009*med*(1-.7*face)*bd+.0004*ring*bd-.0065*crack+.0012*big*(k==2)-.0014*np.exp(-(g3/.10)**2)*(k==2)
    c=WOOD*(1+.17*g1+.08*g2+.07*g3+.05*big)[:,None]*(1-.10*ring*(k!=1))[:,None]*np.where(k==1,.84,1)[:,None]*np.where(k==4,1.06,1)[:,None]
    pale=smooth(.6*med+.4*big+1.1*form,.4,1.7)[:,None]*.42;c=c*(1-pale)+G_(132,94,60)*pale;red=smooth(NZ[2](p,8.,2),.2,1.4)[:,None]*.22*bd[:,None];c=c*(1-red)+G_(128,62,38)*red
    # paint: chalk ground first, then red and blue laid in tongues down the kilt, and both of them coming away along the grain
    lo=smooth(HEM+.24-y,0,.22);fl=NZ[3](st(1,.30),30.,3);rag=NZ[1](st(1,.35),75.,2)
    if STAR==1:keep=(k==2)*smooth(fl*.8+.25*rag+1.3*lo-.75,0,.10);ks=keep*0;gs=keep*.9
    else:
        want=(k==2)*1.10+(k==3)*1.25+bd*(1.05*np.exp(-(((y-HY-.20)/.10)**2+(p[:,0]/.16)**2))*(n[:,2]>0)+.55*np.exp(-(((p-np.where(p[:,:1]>0,1,-1)*J['arm_L_01']*[1,0,0]-J['arm_L_01']*[0,1,1])/.13)**2).sum(1))+.40*np.exp(-((y-HY-.42)/.06)**2)*(n[:,2]>0))+(k==4)*.12
        s_=fl*.62+.30*rag+want*1.15-1.02;s_=np.where(want>.05,s_,-1);gs=smooth(s_,-.16,-.06);ks=smooth(s_,.05,.12)
    aa=np.arctan2(p[:,0],p[:,2]-DECK[2]);tong=np.abs(((aa/KW*1.0+.5)%1)-.5)*2;hue=smooth(np.where(k==2,(y-HEM)/.30-.28-.75*tong*.9+.35*big,np.where(k==3,np.sin(aa*7)*.5+.4*big,.9*med+.4*big)),-.05,.05)[:,None];pc=(RED*hue+BLUE*(1-hue))*(1+.10*rag+.08*g1)[:,None]
    ch=GESSO*(1+.07*rag+.06*g1)[:,None];gs_=(gs*.80*(1-crack))[:,None];ks_=(ks*.92*(1-crack))[:,None]
    if STAR>1:gs_=gs_*.72
    c=c*(1-gs_)+ch*gs_;c=c*(1-ks_)+pc*ks_;h=h+.0009*gs+.0008*ks
    if (k==5).any():m=k==5;t=smooth(med+big,.2,1.6)[m][:,None];c[m]=G_(158,106,52)*(1+.10*g2[m][:,None])*(1-t)+G_(84,92,66)*t
    c=c*(1+.34*np.clip(form,0,1.3)-.62*np.clip(-form,0,1.0))[:,None]**(np.array([.9,1.05,1.15])*(1-.5*face*(1-hr))[:,None]);c=c*(1-.86*crack)[:,None];lit=face*(1-hr)*(k==0);c=c*({1:1.14}.get(STAR,1.)+.85*lit+.28*face*hr)[:,None]      # the courts are lit from above and behind, so his face is painted lighter than the rest of him
    hq=(k<2)&(y>J['neck_01'][1]-.36)
    if hq.any():      # the gouge ran between every lock and the next, and left fine lines along each
        s=back(p[hq]);b1,i1,m1=BEARD.seam(s);b2,i2,m2=HAIR.seam(s);sel=m1<m2;sm=np.where(sel,b1,b2);on=smooth(-np.minimum(m1,m2),-.0032,-.0010);gr=np.exp(-(sm/.0013)**2)*on;fine=np.sin(sm/.0052*2*np.pi)*on*smooth(sm,.001,.003);c[hq]=c[hq]*(1-.52*gr)[:,None]**np.array([.85,1.05,1.2])*(1+.16*fine+.22*on*smooth(sm,.002,.0075))[:,None];h[hq]=h[hq]-.0042*gr+.0006*fine
    m=(k<2)&(face>.12)
    if m.any():      # teeth paler than lips, eyes worn smooth, dark between
        s=back(p[m]);x=np.abs(s[:,0]);yy=s[:,1]-SM_(x);op=np.sqrt(np.clip(1-(x/MW)**2,0,1))*.0152;te=smooth(op-np.abs(yy),-.0008,.0010)*(s[:,2]>.127)*(x<MW)*smooth(BEARD(s),.0004,.0014);z0=.1520-7.5*x*x;dp=smooth(s[:,2],z0-.004,z0+.0018)*te;wx=np.where(yy>-.0004,.0102,.0092);gap=np.exp(-((np.abs((x/wx)%1-.5)-.5)*wx/.0007)**2)+np.exp(-((yy+.0006)/.0007)**2);tc=G_(226,200,152)*(1+.06*g1[m])[:,None];cm=c[m]*(1-.80*te*(1-dp))[:,None];cm=cm*(1-dp[:,None])+tc*dp[:,None]*(1-.75*np.clip(gap,0,1))[:,None]
        e=np.hypot((x-ex)/.0172,(s[:,1]-ey+.0010)/.0072);b_=smooth(-e,-1.0,-.80);cm=cm*(1-b_[:,None])+G_(196,160,112)*b_[:,None]*(1+.10*g1[m])[:,None];rim=np.exp(-((e-1.07)/.12)**2);cm=cm*(1-.80*rim)[:,None];ir=np.hypot((x-ex)/.0066,(s[:,1]-ey-.0005)/.0066);cm=cm*(1-.52*smooth(-ir,-1.1,-.9)*b_-.42*smooth(-ir,-.60,-.45)*b_)[:,None];c[m]=cm
    return c,h,None
def closer(V):q=np.concatenate([np.full(len(z[0]),1.) for z in PC]);k=smooth(V[:,1],J['neck_01'][1]-.04,J['neck_01'][1]+.04)*(AW[:,IX('head')]>.5);return V+(V-J['head'])*(k*.62)[:,None]
SZ={1:(1280,1024),2:(1280,1024),3:(896,896)}[STAR]
s_=f'/tmp/pat-skin{STAR}.pkl'
if KEEP>1 and os.path.exists(s_):(m_,bi_,buv),FG.tex['wood_']=pickle.load(open(s_,'rb'))
else:m_,bi_,buv=coat(FG,'wood_',AV,AF,AW,AN,look,2048,*SZ,boost=closer,rough=.80,cav=70,q=80);pickle.dump(((m_,bi_,buv),FG.tex['wood_']),open(s_,'wb'))
FG.tex['wood_']['nq']=72
hid=(AK==0)&(AV[:,1]<WAIST-.05)&(AV[:,1]>HEM+.12)&(np.r_[ARM,np.ones(len(AV)-len(bv))]<.05);seen=~hid[m_][bi_].all(1)
FG.put('hide|wood_',AV[m_],bi_[seen],buv,AW[m_],np.ones(3),AN[m_]);now(f'painted {seen.sum()}')
# ------------------------------------------------------------------ the bronze cap
if STAR>1:
    def bronze(r,g):n=512;ty=smooth(g(30)*.8+g(9)*.5,.1,1.5)[...,None];ru=smooth(g(22)+.4*g(6),.5,1.7)[...,None];pit=smooth(g(2.2),1.5,2.4)[...,None];c=G_(172,120,60)*(1+.05*g(3)+.07*g(14))[...,None];c=c*(1-ty*.85)+G_(84,112,84)*ty*.85;c=c*(1-ru*.7)+G_(116,58,28)*ru*.7;return c*(1-.55*pit),(1.2*g(9)-3*pit[...,0]+.5*g(2))
    tile('p-bronze',FG.tex,bronze,512,384,.42,.10);FG.tex['bronze']={**FG.tex.pop('p-bronze'),'metal':.9,'bumps':256}
    c_h=lambda q:hd(q);ang=np.linspace(0,2*np.pi,57);rows=[];hs=[(-.012,1.0),(-.009,1.034),(-.003,1.042),(.003,1.030),(.005,1.0)]+[(.120*np.sin(t),np.cos(t)**.97) for t in np.linspace(.09,np.pi/2-.02,16)]
    for h_,q in hs:rows.append(np.c_[.0990*q*np.sin(ang),np.full(57,ey+.039+h_)-.010*np.cos(ang)*0+.012*np.cos(ang)*(1-h_/.092)*(h_<.09),.030+.136*q*np.cos(ang)])
    X=hd(np.vstack(rows));m=57;F=np.array([z for i in range(len(hs)-1) for j in range(56) for z in ((i*m+j,i*m+j+1,i*m+m+j),(i*m+j+1,i*m+m+j+1,i*m+m+j))]);N=normals(X,F);cc=hd([[0,ey+.05,0]])[0]
    if ((X-cc)*N).sum()<0:F=F[:,::-1];N=-N
    for i in range(len(hs)):N[i*m]=N[i*m+56]=n_(N[i*m]+N[i*m+56])
    hy_=np.repeat([h for h,_ in hs],m);U=np.c_[np.tile(np.linspace(0,3,57),len(hs)),hy_*11];tn=np.repeat([.55,.95,1.12,.85,.62]+[1.]*16,m)[:,None]*(1+.10*NZ[4](X,14.,2))[:,None];FG.put('metal|bronze',X,F,U,'head',tn,N)
    Xi=X[m:2*m];ins=np.vstack([X[:m],X[:m]*[.9,1,.9]+[0,.03,0]]);FG.put('metal|bronze',ins,np.array([z for j in range(56) for z in ((j,m+j,j+1),(j+1,m+j,m+j+1))]),np.zeros((2*m,2))+.3,'head',np.ones(3)*.18)
    for a in np.linspace(0,2*np.pi,15)[:-1]:p=hd([[.0990*1.05*np.sin(a),ey+.0395+.012*np.cos(a),.030+.136*1.05*np.cos(a)]])[0];v,f=boss(.0085,40,.7);FG.put('metal|bronze',p+v,f,v[:,:2]*9,'head',np.ones(3)*1.12)
if STAR==3:prow_dress()
now('dressed')
if not os.environ.get('QUICK'):
    settle(FG,skip=())
    for i,(X,F,N,U,W,C) in enumerate(FG.p['hide|wood_']):f=np.exp(-(((X-FCE)/FR)**2).sum(1)*.7)[:,None];FG.p['hide|wood_'][i]=(X,F,N,U,W,C+(1-C)*.65*f)      # no shade of the cap over his eyes and his grin
FG.out();json.dump(dict(up=P.UP,order=P.B,hands={k:{a:list(map(float,b)) for a,b in v.items()} for k,v in M0.hand.items()}),open(FG.tag+'-bones.json','w'));now('done')
