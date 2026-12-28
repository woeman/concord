# The Caravan Camel (Palmyra), from its painting: python camel.py STAR. A dusty young camel with one water skin; saddled, with bells and bales; then the silk canopy, its lamps, and the stars on its cloth.
import bpy,os,sys,time,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from camelid import *
from grove import rope,lashing,Rt
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);rng=np.random.default_rng(140+STAR)
LK={1:dict(hump=.31,girth=1.02,leg=1.18,head=(0,1.90,.98),hk=1.50),2:dict(hump=.15,girth=1.06,leg=1.26,head=(0,1.97,.99),hk=1.52),3:dict(hump=.13,girth=1.12,leg=1.32,head=(0,2.02,.99),hk=1.56)}[STAR]
C=Camelid(LK);H=C.H;TOP=1.40+.30*LK['hump']+.10+.72*LK['hump']
if STAR==2:C.add('bell_1','chest',(0,1.02,.66))
if STAR==3:
    CY=TOP+1.08;CW,CD=.47,.50;CZ=-.08;C.add('canopy','spine_02',(0,TOP+.02,CZ));LP=[(m*(CW+.115),CY-.02,CZ+z*(CD+.115)) for m in (1,-1) for z in (1,-1)]
    for i,p in enumerate(LP):C.add(f'lamp_{i+1}','canopy',p)
FG=Figure(f'k{STAR}',C.B,C.J);X_=Hide(FG,C);SM=Smith(X_,C.B,1.5);stuffs(FG.tex,seed=5,tarnish=.5,tag=FG.tag+'-');bn=lambda n,k=1:X_.bone(n,k);T_=FG.tag+'-'
GOLD=G_(255,196,104);BRASS=G_(232,172,92);LEA=G_(150,86,50);CORD=G_(150,100,62);FG.tex['rope']=dict(rough=.75,metal=0)
# ---------------------------------------------------------------- the coat: short on the legs and face, woolly on the hump, the shoulders and under the neck
def paint(p,n,kind):
    y=p[:,1];z=p[:,2];hl=C.i(p.astype(f4)).astype(float);f=lambda P:C.solid(P.astype(f4)).astype(float);skin=kind==0;h=np.zeros(len(p));h[skin]=-np.clip(f(p[skin]),-.006,.006);on=(hl[:,2]>-.09)&(hl[:,1]>-.16)|(kind==2)
    sf=smooth(hl[:,2],-.12,.05)*(hl[:,1]>-.20)*(z>.7);nn=np.abs(n)**3+1e-6;nn=nn/nn.sum(1,keepdims=True);X=p[:,0]+.012*N3(p,6.);nk=smooth(z,.50,.80)*(1-sf);al=-(.80+.15*nk)*y-(.60-.45*nk)*z;cr=.60*y*(1-.8*nk)-(.80+.1*nk)*z
    def fl_(F,a,k):g=lambda u,v,w:F(np.c_[u*a,np.full(len(p),w)+u*.7,v*k],1.);b=nn[:,0]*g(cr,al,0)+nn[:,1]*g(X,z,7.3)+nn[:,2]*g(X,y,3.1);return (1-sf)*b/np.sqrt((nn**2).sum(1))+sf*F(hl*[a,a,k*1.2],1.)
    wool=np.clip(smooth(y,1.02,1.22)*smooth(-z,-.62,-.40)*smooth(z,-.52,-.34)*({1:1.,2:.75,3:.6}[STAR])+nk*.8*smooth(np.maximum(-.10-hl[:,2],-.15-hl[:,1]),.0,.20)*(1-on)+smooth(hl[:,1],.05,.10)*smooth(-hl[:,2],-.09,-.03)*sf*.8,0,1);curl=N1(p*[1,.62,1],52)+.7*N2(p*[1,.7,1],88);curl=np.sign(curl)*np.abs(curl)**.8
    fine=fl_(N1,180,40);clump=fl_(N2,60,24);st=.80*fine+.30*clump+.35*fl_(N3,110,36);st=st*(1-.55*wool)+wool*(.42*curl+.55*clump+.25*fine);big=N1(p,2.3)+.5*N2(p,6.1);leg=smooth(-y,-.95,-.70)
    h+=.0009*st*np.where(skin,1,.3)*(1-.4*leg)+wool*(.0016*curl+.0012*clump)*skin
    A,B,D_,E_={1:(G_(200,152,98),G_(148,106,68),G_(240,198,138),G_(112,78,52)),2:(G_(172,122,74),G_(116,78,48),G_(224,172,108),G_(78,50,32)),3:(G_(166,112,66),G_(108,70,42),G_(220,162,98),G_(72,46,30))}[STAR]
    c=np.ones((len(p),3))*A;c=mixc(c,B,smooth(big,-.5,1.5)*.45);c=mixc(c,D_,smooth(n[:,1],.25,.95)*(1-leg)*.35+smooth(st,.4,1.8)*.28);c=mixc(c,D_,smooth(-n[:,1],.2,.8)*(1-leg)*(y>.9)*.30);c=mixc(c,c*.52,np.clip(-st*.55,0,1)*(.42-.24*wool))
    mane=np.exp(-(np.abs(p[:,0])/.060)**2)*smooth(n[:,1]+.8*-n[:,2],.3,.9)*smooth(z,.10,.40)*(1-sf);c=mixc(c,E_,mane*.62);c=mixc(c,E_,wool*smooth(y,TOP-.16,TOP-.02)*(abs(z+.05)<.3)*.35)
    for q,r_ in (((.166,.545,.415),.060),((.166,.545,-.655),.055),((.185,.93,-.325),.060),((0,.90,.36),.085)):k=np.exp(-(np.linalg.norm((p-q)*[1,.8,1],axis=1)/r_)**2)*(skin);c=mixc(c,G_(120,88,68),np.clip(k*1.1,0,.8));h+=.0018*k*N2(p,46)      # the bare callused skin of its joints
    c=mixc(c,c*.80,leg*smooth(np.sin(np.arange(1))*0+big,.2,1.4)*.6)
    if STAR==1:dust=smooth(.40+.10*N1(p,5)-y,-.10,.16);c=mixc(c,G_(222,196,156),np.clip(dust*.50+smooth(N2(p,7)+.5*N1(p,21),.9,1.7)*.30,0,.6))
    ax=np.abs(hl[:,0]);spot=lambda a,s_:np.exp(-(((ax-a[0])/s_[0])**2+((hl[:,1]-a[1])/s_[1])**2+((hl[:,2]-a[2])/s_[2])**2));fc=on*1.
    c=mixc(c,D_*1.04,fc*np.clip(1.0*smooth(hl[:,2],.24,.34)*(hl[:,1]>-.10)*.55+.5*spot((.055,-.05,.12),(.04,.05,.07)),0,.7));c=mixc(c,G_(84,56,42),np.clip(fc*(.95*spot((.087,.016,.155),(.026,.020,.032))+.85*spot((.040,.013,.390),(.020,.009,.024))+.8*np.exp(-((hl[:,1]+.088)/.0055)**2)*smooth(hl[:,2],.27,.32)*(kind==0)+.7*np.exp(-(ax/.004)**2)*(hl[:,2]>.385)*(hl[:,1]<0)),0,.92))
    c=mixc(c,G_(128,92,70),fc*.35*spot((.085,-.022,.165),(.03,.016,.03))+fc*.30*spot((.055,-.02,.25),(.02,.03,.06)))
    pad=kind==1
    if pad.any():
        fr=np.where(z>0,z-.405,z+.495);nail=np.exp(-(((np.abs(p[:,0]-.166)/C.k['leg']-.036)/.020)**2+((fr/C.k['leg']-.118)/.020)**2+((y-.040)/.022)**2));ch=A*(.92+.10*N3(p,24))[:,None];ch=mixc(ch,G_(96,70,54),smooth(.030-y,-.008,.012)*.8);ch=mixc(ch,G_(74,56,46),np.clip(nail*1.5-.2,0,1)*.9);c=np.where(pad[:,None],ch,c);h=np.where(pad,.0010*N3(p,60),h)
    return np.clip(c,0,1),h
keep_h=lambda m:lambda c:(lambda q:(q[:,2]>-.105-m)&(q[:,1]>-.150-m))(C.i(c.astype(f4)))
nb,nh={1:(13500,6000),2:(12500,6000),3:(12500,6000)}[STAR]
b=half(C.solid,(0,.0,-1.0),(.52,2.40,1.70),.0080,nb,keep=lambda c:~keep_h(-.008)(c));now('body')
hd=half(C.solid,(0,H[1]-.40,H[2]-.24),(.42,H[1]+.40,H[2]+.72),.0050,nh,keep=keep_h(0));jw=half(C.jaw,(0,H[1]-.40,H[2]-.14),(.24,H[1]+.1,H[2]+.70),.0062,800);now('head')
l_=C.k['leg'];feet=[half(lambda p,f=f:C.foot(p,f),(.02,-.01,.20) if f else (.02,-.01,-.72),(.32,.17,.66) if f else (.32,.17,-.24),.0050,900,mid=False) for f in (True,False)]
wb,wh=C.weights(b[0]),C.weights(hd[0]);jwt=smooth(C.i(jw[0].astype(f4))[:,2:3].astype(float),.03,.10);wj=bn('jaw',len(jw[0]))*jwt+bn('head',len(jw[0]))*(1-jwt)
X_.skin('body',[(*b,wb,0),(*feet[0],bn('fore_L_4',len(feet[0][0])),1),(*feet[1],bn('hind_L_4',len(feet[1][0])),1)],paint,1536,size=832,bumps=704,rough=.86,q=88)
X_.skin('head',[(*hd,wh,0),(*jw,wj,2)],paint,1024,size=640,bumps=640,rough=.82,q=90);now('painted')
TR=X_.tree();two_=lambda a:np.vstack([a,a*[-1,1,1]]);BF=two_(b[0]);BFf=np.vstack([b[1],b[1][:,::-1]+len(b[0])]);BN=two_(b[2]);BW=np.vstack([wb,C.mirror(wb)]);HF=two_(hd[0]);HFf=np.vstack([hd[1],hd[1][:,::-1]+len(hd[0])]);HN=two_(hd[2]);HW=np.vstack([wh,C.mirror(wh)])
AV=np.vstack([BF,HF]);AF=np.vstack([BFf,HFf+len(BF)]);AW=np.vstack([BW,HW]);KT=cKDTree(AV);near_=lambda P:AW[KT.query(np.atleast_2d(P))[1]]
hd_=lambda v:n_(np.asarray(C.o(tuple(v)),float)-np.asarray(C.o((0,0,0)),float))
for m in (1,-1):      # dark patient eyes, half shut under their lashes
    c=C.o((m*.0800,.012,.148));r_=C.k['hk']*.0225;q,qf=boss(r_,500,1.);f_=hd_((m*.80,-.02,.58));z=q@f_/r_;FG.tex['eye']=dict(rough=.08,metal=0);X_.put('silk|eye',c+q,qf,None,'head',np.where((z>.80)[:,None],G_(10,7,6),np.where((z>.45)[:,None],G_(78,46,26),G_(30,20,16))))
    for i in range(9):
        a=(i-4)/4;p=C.o((m*(.092+.010*a*-1),.030-.006*a*a,.158-.022*a));d=hd_((m*(.75-.1*a),-.30,.42-.5*a));P,F,U,N=tube([p,p+d*.018*C.k['hk'],p+(d+[0,-.45,0])*.030*C.k['hk']],[.0036,.0028,.0006],4);X_.put('silk|eye',P,F,U,'head',G_(44,28,20),N)
hm='silk|hair';DK={1:G_(196,152,104),2:G_(176,120,74),3:G_(170,112,66)}[STAR];tl=curve([np.array([0,1.33,-.64])]+[C.J[f'tail_{i}'] for i in range(1,6)]+[np.array(C.tip)],26);Xt,Ft,Ut,Nt=tube(tl,np.interp(np.linspace(0,1,26),[0,.12,.6,1],[.046,.034,.022,.014])*l_,9);X_.put(hm,Xt,Ft,Ut*[2,5],C.tailw(Xt),DK*.9,Nt)
for i in range(18):a=i*2.4;u=(i%6)/6;p=tl[14]*(1-u)+tl[25]*u;nn=np.array([np.cos(a),0,np.sin(a)]);X_.lock(p+nn*.010,nn,np.array([0,-1.,-.05]),rng.uniform(.12,.18),rng.uniform(.034,.046),bn('tail_5' if u>.4 else 'tail_4')[0],DK*rng.uniform(.85,1.1),None,i,6,5,lift=.30,fall=.25,tip=DK*.9)
now('hair')
# ---------------------------------------------------------------- tools for everything it carries
Tb=bvh(BF,BFf);SP=[('hips',-.46),('spine_01',-.20),('spine_02',.06),('chest',.32)]
def sw(P):      # goods on its back ride on its spine, and never on a leg
    P=np.atleast_2d(P);k=np.interp(P[:,2],[s_[1] for s_ in SP],range(4));W=np.zeros((len(P),len(C.B)));i=np.minimum(2,k.astype(int));f=k-i
    for a in range(3):W[i==a,C.B.index(SP[a][0])]+=(1-f)[i==a];W[i==a,C.B.index(SP[a+1][0])]+=f[i==a]
    return W
def section(z,off,cy=1.20,n=72):      # its outline at z from the ridge down one side, let hang straight once it has passed the widest place
    L=[];mx=0
    for a in np.linspace(0,2.5,n):
        d=np.array([np.sin(a),np.cos(a),0]);h=Tb.ray_cast(tuple(np.array([0,cy,z])+d*1.2),tuple(-d),1.2);r=(np.array(h[0])-[0,cy,z])@d if h[0] is not None else .2;p=np.array([0,cy,z])+d*(r+off);mx=max(mx,p[0]) if a>.5 else mx;L.append([max(p[0],mx) if a>.5 else p[0],p[1],z])
    return np.array(L)
def drape(mat,z0,z1,low,off,tone=1.,nz=13,ns=15,uv=None,edge=None,er=.009,wave=.006,seed=0,sag=0.):      # a cloth over its back: low(z) is where it ends. uv: how one side lies on the picture, from the ridge down
    g=np.random.default_rng(seed);Z=np.linspace(z0,z1,nz);S=[section(z,off) for z in Z];S=[nd.gaussian_filter1d(s_,1.6,axis=0,mode='nearest') for s_ in S];A=np.array(S);A=nd.gaussian_filter1d(A,1.0,axis=0,mode='nearest');R=[]
    for i,z in enumerate(Z):
        s_=A[i];s_[0,0]=0;lo=low(z) if callable(low) else low;k=np.argmax(s_[:,1]<lo) if (s_[:,1]<lo).any() else len(s_)-1;s_=s_[:max(k,3)+1];k_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(s_,axis=0),axis=1))];t=np.linspace(0,k_[-1],ns);q=np.stack([np.interp(t,k_,s_[:,j]) for j in range(3)],1);v=np.linspace(0,1,ns);q[:,0]+=wave*v**2*np.sin(z*46+seed);R.append(q)
    R=np.array(R);out={}
    for m in (1,-1):
        P=(R*[m,1,1]).reshape(-1,3);F=np.array([q for i in range(nz-1) for j in range(ns-1) for q in ((i*ns+j,i*ns+j+1,(i+1)*ns+j),(i*ns+j+1,(i+1)*ns+j+1,(i+1)*ns+j))]);N=normals(P,F)
        if (N*(P-[0,1.2,0])*[1,1,0]).sum()<0:F=F[:,::-1];N=-N
        N[(np.arange(len(P))%ns)==0,0]=0;N=n_(N);zz=(P[:,2]-z0)/(z1-z0);U=np.c_[zz if m>0 else 1-zz,np.tile(np.linspace(0,1,ns),nz)];U=U if uv is None else uv(U);X_.put(mat,P,F,U,sw(P),np.asarray(tone)*np.ones((len(P),3)),N);E=np.vstack([P[:ns],P[ns-1::ns][1:-1],P[-ns:][::-1]]);out[m]=(P.reshape(nz,ns,3),E)
        if edge is not None:SM.bead(E,er,edge[0],edge[1],sw(E),6,closed=False,twist=30)
    return out
def loop(cc,axis,out,r,mat,tone,W=None,n=72,keep=None,twist=0,hw=0,puff=.008):      # a cord (hw=0) or a flat strap laid round neck, head or body
    F=AF if keep is None else AF[keep(AV)[AF].all(1)]
    if hw:R,D,ax,_=X_strap(cc,axis,hw,out,F,mat,tone,W,puff);return R[1],D
    R,D,ax=ringed(C,np.asarray(cc,float),axis,out,AV,F,n);SM.bead(R,r,mat,tone,near_(R) if W is None else np.repeat(W,len(R),0),7,closed=True,twist=twist);return R,D
def X_strap(cc,axis,hw,out,F,mat,tone,W,puff):return strap(X_,C,np.asarray(cc,float),axis,hw,out,AV,F,mat,tone,(lambda P:near_(P)) if W is None else (lambda P:np.repeat(W,len(P),0)),14,puff=puff,n=64)
def bell(p,s_,W,tone=BRASS,up=(0,1,0)):
    SM.lathe([(0,.010*s_),(-.008*s_,.020*s_),(-.020*s_,.030*s_),(-.055*s_,.036*s_),(-.078*s_,.046*s_),(-.090*s_,.056*s_),(-.094*s_,.057*s_),(-.090*s_,.048*s_),(-.05*s_,.030*s_),(-.02*s_,.012*s_)],p,up,'metal|metal',W,tone,16,uv=(2,3));q,f=boss(.013*s_,24,1.);X_.put('metal|metal',np.asarray(p)-np.asarray(up)*.098*s_+q,f,q[:,:2]*9,W,tone*.6);SM.lathe([(.022*s_,.004*s_),(.018*s_,.009*s_),(.004*s_,.009*s_),(-.002*s_,.004*s_)],p,up,'metal|metal',W,tone,8)
def tuft(p,L,W,tone=GOLD,s_=1.,d=(0,-1.,0),n=8):      # a silk tassel: a bead, a bound head and a full skirt
    p=np.asarray(p,float);d=n_(np.array(d,float));W=np.atleast_2d(W);sd=int(abs(p@[911,373,127])*1e3)%9999;g=np.random.default_rng(sd);SM.lathe([(0,.003*s_),(.006*s_,.012*s_),(.016*s_,.015*s_),(.026*s_,.012*s_),(.031*s_,.006*s_)],p,d,'metal|metal',W,tone,9);prof=[(.030,.006),(.036,.014),(.050,.016),(.058,.011),(.066,.016),(.10,.021),(L/s_,.027),(L/s_-.004,.010)]
    P=[];U=[];k=14
    for i,(a,r) in enumerate(prof):
        for j in range(k+1):b_=j/k*6.283;e1=n_(np.cross(d,[.31,.17,1.]));e2=np.cross(d,e1);fl=1+(.16*np.cos(b_*7+sd) if i>3 else 0);P.append(p+d*(a*s_+(g.normal()*.006*s_ if i==6 else 0))+(e1*np.cos(b_)+e2*np.sin(b_))*r*s_*fl);U.append((j/k*3,i/7))
    P=np.array(P);F=np.array([q for i in range(len(prof)-1) for j in range(k) for q in ((i*(k+1)+j,i*(k+1)+j+1,(i+1)*(k+1)+j),(i*(k+1)+j+1,(i+1)*(k+1)+j+1,(i+1)*(k+1)+j))]);N=normals(P,F);cen=p+d*((P-p)@d)[:,None]
    if ((P-cen)*N).sum()<0:F=F[:,::-1];N=-N
    i_=np.repeat(np.arange(len(prof)),k+1);j_=np.tile(np.arange(k+1),len(prof));X_.put('silk|rope',P,F,np.array(U),W,np.asarray(tone)*(np.array([1,1,1,.45,.9,.95,.9,.4])[i_]*(.80+.24*np.cos(j_/k*6.283*7+sd)))[:,None],N)
# ---------------------------------------------------------------- the bridle, and the rein that runs back from it
hw_=bn('head')
if STAR>1:
    hk=C.k['hk'];ho=lambda *v:np.asarray(C.o(v),float);hkp=lambda V:(lambda q:(q[:,2]>-.10)&(q[:,1]>-.17)&((np.abs(q[:,0])<.11)|(q[:,1]<.03)))(C.i(V.astype(f4)))
    lt=LEA*1.05 if STAR==2 else G_(168,84,48);nb_,D1=loop(ho(0,-.02,.225),hd_((0,.10,1.)),.004,0,'silk|leather',lt,hw_,keep=hkp,hw=.011*hk,puff=.007);ck,D2=loop(ho(0,-.035,.035),hd_((0,-.28,1.)),.004,0,'silk|leather',lt,hw_,keep=lambda V:hkp(V)&(C.i(V.astype(f4))[:,1]>-.072),hw=.011*hk,puff=.007)
    side=lambda R,D,m,y_:R[np.argmin(np.linalg.norm(C.i(R.astype(f4))-[m*.10,y_,C.i(R.astype(f4))[:,2].mean()],axis=1))]
    for m in (1,-1):
        a,e=side(nb_,D1,m,-.045),side(ck,D2,m,-.045);k=8;Q=[]
        for t in np.linspace(0,1,k):q=a*(1-t)+e*t;h=TR.find_nearest(tuple(q));Q.append(np.array(h[0])+np.array(h[1])*.008)
        SM.bead(np.array(Q),.0085*hk,'silk|leather',lt,np.repeat(hw_,k,0),7)
        for q in (a,e):v,f=boss(.016*hk,40,.6);X_.put('metal|metal',q+v+n_(q-ho(0,-.03,C.i(q[None].astype(f4))[0,2]))*.012,f,v[:,:2]*12,'head',BRASS)
        if STAR==3:
            tuft(a+[m*.014,-.012,0],.105,hw_,s_=1.1)
            for t in (.30,.56,.80,1.02):q=a*(1-t)+e*t;h=TR.find_nearest(tuple(q));q=np.array(h[0])+np.array(h[1])*.016;tuft(q-[0,.012,0],.085,hw_,s_=.95)
        # the rein: from the noseband, a long sag before the breast, and up to the saddle
        j_=ho(m*.045,-.115,.215);s0=np.array([m*.13,TOP-.02 if STAR==2 else TOP-.05,.20]);md=[np.array([m*.13,H[1]-.42,H[2]+.24]),np.array([m*.235,1.22,.86]),np.array([m*.275,1.20,.56]),np.array([m*.262,1.42,.34])];L=curve([j_]+md+[s0],50);t=np.linspace(0,1,50)
        for q in L[14:]:
            h=TR.find_nearest(tuple(q));g_=(q-np.array(h[0]))@np.array(h[1])
            if g_<.016:q+=np.array(h[1])*(.016-g_)
        wr=lambda P:(lambda k:np.clip(1-k*3.2,0,1)[:,None]*bn('head')+(np.clip(k*3.2,0,1)*np.clip((1-k)*3,0,1))[:,None]*bn('chest')+(np.clip(k*3.2,0,1)*(1-np.clip((1-k)*3,0,1)))[:,None]*bn('spine_02'))(t[cKDTree(L).query(P)[1]]);rope(X_.put,L,.0085,wr,G_(168,110,70),mat='silk|rope',sides=6)
FG.tex['leather']['rough']=.55
# ---------------------------------------------------------------- one star: a single water skin, tied on with cord
if STAR==1:
    m=-1;skn=lambda p:(lambda q:join(join(join(ell(q,(0,-.03,0),(.105,.165,.200)),path(q,[(.0,.08,.08),(.0,.19,.150),(.0,.27,.175)],[.095,.056,.034]),.05),path(q,[(0,.05,-.12),(0,.12,-.22),(0,.17,-.26)],[.070,.036,.020]),.04),path(q,[(0,-.12,.12),(0,-.13,.20)],[.054,.024]),.03))((p-np.array([m*.345,1.30,-.03],f4))@Rt.from_euler('ZX',[m*-9,6],degrees=True).as_matrix().astype(f4))
    v,f,n=half(skn,(-.62,.95,-.42),(-.12,1.75,.36),.0095,4800,mid=False);cr=N1(v,9)+.6*N2(v,22);tn=G_(168,98,62)*(1+.10*cr)[:,None];tn=mixc(tn,G_(92,52,36),np.clip(smooth(v[:,1],1.44,1.52)*.8+smooth(1.24-v[:,1],-.05,.1)*.45,0,1));sk_=lambda P:sw(np.atleast_2d(P));v=v+n*(.0022*cr)[:,None];X_.put('silk|leather',v,f,v[:,[2,1]]*5,sk_(v),tn,normals(v,f)*np.sign((normals(v,f)*n).sum()))
    nz_=np.array([m*.345,1.30,-.03])+Rt.from_euler('ZX',[m*-9,6],degrees=True).as_matrix()@np.array([0,.280,.178]);SM.lathe([(-.014,.035),(.0,.041),(.018,.041),(.032,.032),(.026,.016)],nz_,(0,.85,.45),'metal|wood',sk_(nz_[None]),G_(150,98,60),12);lashing(X_.put,nz_-[0,.052,.026],(0,.85,.45),.040,.0075,3,sk_(nz_[None]),tone=CORD)
    for z,a in ((.13,.0),(-.20,.0)):      # over the hump and round under the belly
        R,D=loop((0,1.26,z),(0,0.0,1.),.008,.0085,'silk|rope',CORD,W=None,twist=60)
    for z in (.10,-.17):p=np.array([m*.40,1.36,z*.9]);q=np.array(TR.find_nearest((m*.24,1.52,z*1.15))[0])+[m*.012,.01,0];rope(X_.put,[q,(p+q)/2+[m*.02,-.01,0],p+[m*.012,0,0],p+[m*.004,-.10,0],p+[-m*.03,-.20,0]],.0075,sk_,CORD,sides=7)
    e=[np.array([m*(.335+.092*np.cos(a)*0+.090*np.sqrt(max(0,1-(np.cos(a)*.9)**2))),1.27+.150*np.sin(a),-.03+.200*np.cos(a)]) for a in np.linspace(.3,-3.45,26)];Q=[]
    kv=cKDTree(v)
    for q in e:i=kv.query(q)[1];Q.append(v[i]+n[i]*.004)
    rope(X_.put,nd.gaussian_filter1d(np.array(Q),1.2,axis=0,mode='nearest'),.0060,sk_,CORD*.9,sides=6)
now('harness')
# ---------------------------------------------------------------- two stars: woven saddle, breast strap of bells, bales of silk
yt=lambda z,k=.125,zc=-.09,w=.30:TOP+.045+k*np.clip(np.abs(z-zc)/w,0,1.2)**2.3
def seat(mat,z0,z1,arc,rx,ry,off=0.,tone=1.,uv=None,edge=None,er=.010,nz=17,ns=21):      # what lies over the saddle's own frame: it rises to the pommel and to the cantle
    P=[];U=[]
    for i in range(nz):
        for j in range(ns):z=z0+(z1-z0)*i/(nz-1);s_=(j/(ns-1)*2-1);a=s_*arc;P.append((np.sin(a)*(rx+off),yt(z)+off-ry*(1-np.cos(a)),z));U.append((i/(nz-1),abs(s_)))
    P=np.array(P);F=np.array([q for i in range(nz-1) for j in range(ns-1) for q in ((i*ns+j,i*ns+j+1,(i+1)*ns+j),(i*ns+j+1,(i+1)*ns+j+1,(i+1)*ns+j))]);N=normals(P,F)
    if N[:,1].sum()<0:F=F[:,::-1];N=-N
    U=np.array(U);X_.put(mat,P,F,U if uv is None else uv(U),sw(P),np.asarray(tone)*np.ones((len(P),3)),N);G=P.reshape(nz,ns,3)
    if edge:
        for E in (G[0],G[-1],G[:,0],G[:,-1]):SM.bead(E,er,edge[0],edge[1],sw(E),6,twist=30)
    return G
def frame(z,h_,spread,tone,knob=True):      # an arch of wood before and behind, and what rises from it
    y0=yt(z);W=sw(np.array([[0,1.,z]]))
    for m in (1,-1):SM.tube(curve([(m*spread,y0-.27,z*.96),(m*spread*.80,y0-.10,z),(m*.055,y0+.02,z),(0,y0+.055,z)],12),np.interp(np.linspace(0,1,12),[0,.5,1],[.022,.030,.034]),'metal|wood',W,tone,10,flat=.8)
    return np.array([0,y0+.05,z]),W
def bale(c,size,W,seed,R=np.eye(3),ropes=((0,-.32),(0,.30),(1,.0)),tone=G_(246,190,112),p=5.5,n=30):      # a pack sewn into cloth, tight where the cords bite
    g=np.random.default_rng(seed);s_=np.asarray(size)*.5;P=[]
    u=np.linspace(-1,1,n//2+1);fc=[]
    for ax in range(3):
        for sg in (1,-1):
            o=[i for i in range(3) if i!=ax];k=len(P)
            for a in u:
                for b_ in u:q=np.zeros(3);q[ax]=sg;q[o[0]]=np.tan(a*.785);q[o[1]]=np.tan(b_*.785);P.append(q)
            m_=len(u);fc+=[z for i in range(m_-1) for j in range(m_-1) for z in ((k+i*m_+j,k+i*m_+j+1,k+(i+1)*m_+j),(k+i*m_+j+1,k+(i+1)*m_+j+1,k+(i+1)*m_+j))]
    P=np.array(P);Fc=np.array(fc);rad=lambda d:1/(np.abs(d)**p).sum(-1,keepdims=True)**(1/p);d=P*rad(P);bite=np.ones(len(P))
    AXs=(2,1,0);puff=np.zeros(len(P))
    for ax,t in ropes:puff-=np.exp(-((d[:,AXs[ax]]-t)/.10)**2)
    sd=g.uniform(0,9);fold=N1(d*[1.,1,1]+sd,2.6)*.5+N2(d+sd,6.)*.35+.25*N1(d*[2,9,2]+sd,1.4);Q=d*(1+.055*puff+.030*fold)[:,None]*s_
    T=Q[Fc];cr=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);bad=(cr*T.mean(1)).sum(1)<0;Fc[bad]=Fc[bad][:,::-1];X=np.asarray(c)+Q@R.T;_,ui,inv=np.unique(np.round(Q,5),axis=0,return_index=True,return_inverse=True);inv=inv.ravel();N=normals(X[ui],inv[Fc])[inv]
    X_.put('silk|linen',X,Fc,np.c_[Q[:,2]*3+Q[:,0]*3,Q[:,1]*3+Q[:,0]*1.5],W(X) if callable(W) else W,tone*(1+.10*fold+.20*np.minimum(puff,0))[:,None]*(.86+.14*np.clip(d[:,1:2]+.6,0,1)),N)
    for ax,t in ropes:
        i=AXs[ax];o=[k for k in range(3) if k!=i];L=[]
        for a in np.linspace(0,2*np.pi,49)[:-1]:q=np.zeros(3);q[o[0]]=np.cos(a);q[o[1]]=np.sin(a);lo,hi=0,2.;q2=q.copy();f_=((1-abs(t)**p)/(np.abs(q[o])**p).sum())**(1/p);q2=q*f_;q2[i]=t;L.append(np.asarray(c)+R@(q2*s_*.985))
        rope(X_.put,L+[L[0]],.0075,W,CORD*.95,sides=6,closed=True)
if STAR>1:
    r_=np.random.default_rng(6);g=lambda s_:(lambda z:z/z.std())(nd.gaussian_filter(r_.normal(size=(256,256)),s_,mode='wrap'));w_=np.sin(np.arange(256)*np.pi/2)[None]*np.sin(np.arange(256)*np.pi/2)[:,None];ln=g((1,14))*.5+g((14,1))*.5;h=.35*ln+.5*g(9)+.2*w_;save(np.clip(np.ones((256,256,3))*(.92+.03*ln+.03*g(12))[...,None],0,1),T_+'linen-c.png');save(bumpmap(h,1.2),T_+'linen-n.png');FG.tex['linen']=dict(c=T_+'linen-c.png',n=T_+'linen-n.png',rough=.72,metal=0,size=256,bumps=256)
if STAR==2:
    red,cream,dark=(184,124,70),(116,36,26),(36,26,34)      # cream and indigo on madder
    def rug(name,bands,w,hh,seed):
        a=weave(T_+name,w,hh,bands,G_(*cream),G_(*red),G_(*dark),seed=seed,border=[(.0,.02,'line'),(.02,.075,'diamonds'),(.075,.085,'line')],size=512,tex=FG.tex,name=name)
    rug('rug',[(0,.30,'solid'),(.30,.36,'line'),(.36,.56,'diamonds'),(.56,.62,'line'),(.62,.80,'stars'),(.80,.86,'line'),(.86,.97,'steps')],768,768,3);rug('pad',[(0,.10,'line'),(.10,.42,'diamonds'),(.42,.50,'line'),(.50,.74,'rings'),(.74,.80,'line'),(.80,.96,'keys')],256,256,8)
    drape('silk|rug',-.46,.27,lambda z:1.10+.02*np.sin(z*9),.014,edge=('silk|rope',G_(196,140,90)),er=.011,seed=1);drape('silk|pad',-.36,.21,1.225,.034,edge=('silk|rope',G_(120,60,44)),er=.010,seed=2)
    seat('silk|leather',-.35,.17,1.42,.215,.30,off=0.,tone=G_(150,84,50),edge=('silk|leather',G_(128,68,42)),er=.014);seat('silk|pad',-.29,.11,1.12,.215,.30,off=.018,edge=('silk|rope',G_(214,160,96)),er=.010)
    p0,W0=frame(.19,.0,.20,G_(170,110,66));SM.lathe([(0,.034),(.02,.036),(.05,.024),(.10,.021),(.125,.030),(.135,.030),(.15,.022),(.17,.036),(.19,.052),(.205,.050),(.215,.030),(.218,.0)],p0-[0,.02,0],(0,1,.10),'metal|metal',W0,BRASS,18)
    p1,W1=frame(-.37,.0,.19,G_(170,110,66));SM.tube(curve([p1-[0,.03,0],p1+[0,.07,-.012],p1+[0,.145,-.05],p1+[0,.19,-.105]],14),np.interp(np.linspace(0,1,14),[0,.5,.9,1],[.040,.030,.022,.012]),'metal|horn',W1,G_(226,190,140),12)
    R,D=loop((0,1.18,.02),(0,0,1.),.040,0,'silk|leather',LEA*.9,hw=.024,puff=.008)      # the girth
    for m in (1,-1):
        bale((m*.385,1.36,-.52),(.27,.40,.46),sw,11+m,R=Rt.from_euler('Z',m*7,degrees=True).as_matrix(),ropes=((0,-.45),(0,.0),(0,.45),(1,.05)))
    bale((0,TOP+.02,-.55),(.42,.20,.26),sw,5,ropes=((2,-.40),(2,.40),(1,.0)));rope(X_.put,[(.27,1.52,-.52),(.14,1.60,-.55),(0,TOP+.135,-.55),(-.14,1.60,-.55),(-.27,1.52,-.52)],.009,sw,CORD)
    # the breast strap, and a bell at every hand's breadth
    kp=lambda V:(V[:,1]>.86)&(V[:,2]>-.05)&(V[:,2]<.95);R,D=loop((0,1.31,.43),(0,.66,.75),.010,0,'silk|leather',LEA,hw=.020,puff=.008,keep=kp);n=len(R);bw=nd.gaussian_filter1d(near_(R),3,axis=0,mode='nearest')
    for t in (.625,.685,.815,.875,.565,.935):i=int(t*(n-1));bell(R[i]+D[i]*.022-[0,.012,0],1.15,bw[i][None],BRASS)
    i=int(.75*(n-1));q=R[i]+D[i]*.02;C.J['bell_1']=q;FG.J['bell_1']=q;bell(q-[0,.03,0],1.75,bn('bell_1'),BRASS)
    now('saddle')
# ---------------------------------------------------------------- three stars: the canopy, its lamps, and the night sky for a saddle cloth
if STAR==3:
    from PIL import Image,ImageDraw,ImageFilter
    def starcloth(n=512):      # what a caravan steers by: Orion, the Great Bear, and the Pole
        q=2;N_=n*q;r=np.random.default_rng(21);im=Image.new('L',(N_,N_));D=ImageDraw.Draw(im);dt=Image.new('L',(N_,N_));E=ImageDraw.Draw(dt);gd=Image.new('L',(N_,N_));G=ImageDraw.Draw(gd);S=lambda p:(p[0]*N_,p[1]*N_)
        ori=[(.30,.44),(.46,.41),(.415,.555),(.375,.575),(.335,.595),(.33,.75),(.49,.71),(.385,.335)];lo=[(0,1),(0,4),(1,2),(2,3),(3,4),(4,5),(2,6),(5,6),(0,7),(1,7)];bear=[(.86,.36),(.79,.375),(.735,.42),(.675,.455),(.655,.54),(.745,.575),(.775,.50)];lb=[(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,3)]
        for Pt,Ln in ((ori,lo),(bear,lb)):
            for a,b_ in Ln:D.line([S(Pt[a]),S(Pt[b_])],fill=235,width=5)
            for i,p in enumerate(Pt):s_=(5.4 if i in (0,6) and Pt is ori else 4.2)*q;x,y=S(p);E.ellipse([x-s_,y-s_,x+s_,y+s_],fill=255);[E.line([x-dx*s_*2.6,y-dy*s_*2.6,x+dx*s_*2.6,y+dy*s_*2.6],fill=230,width=q) for dx,dy in ((1,0),(0,1))]
        for _ in range(90):x,y=r.uniform(.12,.88),r.uniform(.30,.86);s_=r.uniform(.6,1.9)*q;E.ellipse([x*N_-s_,y*N_-s_,x*N_+s_,y*N_+s_],fill=int(r.uniform(90,230)))
        for k,w in ((.045,6),(.075,2)):G.rectangle([k*N_,.03*N_,(1-k)*N_,(1-k)*N_],outline=255,width=w*q)
        for x in (.075,.925):
            for y in (.925,):
                for R_ in (.10,.12):G.arc([(x-R_)*N_,(y-R_)*N_,(x+R_)*N_,(y+R_)*N_],0,360,fill=235,width=q+1)
        f=lambda i:np.asarray(i.resize((n,n),Image.LANCZOS),float)/255;L_,Dt,Gd=f(im),f(dt),f(gd);g=lambda s_:(lambda z:z/z.std())(nd.gaussian_filter(r.normal(size=(n,n)),s_,mode='wrap'));wv=g((1,9))*.5+g((9,1))*.5;V=np.linspace(0,1,n)[:,None];c=np.ones((n,n,3))*G_(66,58,104);c=mixc(c,G_(88,76,126),np.clip(.35+.3*g(40),0,.8));c=mixc(c,G_(36,32,68),np.clip(.35*g(26)+V*.4,0,.8));c=c*(1+.06*wv)[...,None];c=mixc(c,G_(236,186,104),np.clip(Gd,0,1)*.95);c=mixc(c,G_(255,220,150),np.clip(L_,0,1));c=mixc(c,G_(255,246,220),Dt);save(np.clip(c,0,1),T_+'star-c.png');save(bumpmap(nd.gaussian_filter(.25*wv+1.2*Gd+.8*L_,.7),1.3),T_+'star-n.png')
        gl=np.clip(Dt+.55*L_+.55*nd.gaussian_filter(Dt,5)*3,0,1)[...,None]*G_(255,206,128);save(gl,T_+'star-e.png');FG.tex['starcloth']=dict(c=T_+'star-c.png',n=T_+'star-n.png',e=T_+'star-e.png',rough=.62,metal=0,two=1,size=512,bumps=512)
    starcloth()
    r_=np.random.default_rng(9);g=lambda s_:(lambda z:z/z.std())(nd.gaussian_filter(r_.normal(size=(256,256)),s_,mode='wrap'));wv=g((30,1.2));save(np.clip(np.ones((256,256,3))*(.93+.035*wv+.03*g(16))[...,None],0,1),T_+'silk-c.png');save(bumpmap(.5*wv+g(12)*.5,.7),T_+'silk-n.png');FG.tex['curtain']=dict(c=T_+'silk-c.png',n=T_+'silk-n.png',rough=.52,metal=0,two=1,size=256,bumps=256,lift=.10)
    FG.tex['velvet']=dict(c=T_+'silk-c.png',n=T_+'silk-n.png',rough=.85,metal=0,two=1,size=256,bumps=256);CR=G_(255,208,140);VEL=G_(104,20,26);gt=('metal|metal',GOLD)
    drape('silk|velvet',-.44,.25,1.08,.012,tone=VEL,seed=3,edge=('silk|rope',VEL*.8));sc=drape('silk|starcloth',-.37,.20,lambda z:.90,.034,edge=gt,er=.008,seed=1,ns=19,uv=lambda U:np.c_[U[:,0],U[:,1]])
    fr=drape('silk|starcloth',.235,.45,lambda z:1.20+1.1*max(0,z-.30),.022,nz=8,edge=gt,er=.007,seed=2,uv=lambda U:np.c_[.10+.8*U[:,0],.05+.9*U[:,1]]);bk=drape('silk|starcloth',-.64,-.41,lambda z:1.15-.9*max(0,-z-.50),.020,nz=9,edge=gt,er=.007,seed=4,uv=lambda U:np.c_[.10+.8*U[:,0],.05+.9*U[:,1]])
    for m in (1,-1):
        P,_=sc[m];nz=len(P)
        for i in range(6):      # a dagged hem, and a heavy tassel at every point
            u0,u1=i/6,(i+1)/6;q=lambda u:(lambda k:P[int(k)][-1]*(1-k%1)+P[min(nz-1,int(k)+1)][-1]*(k%1))(u*(nz-1.001));a,e,md=q(u0),q(u1),q((u0+u1)/2)-[0,.055,0];X=np.array([a,e,md,(a+md)/2,(e+md)/2,(a+e)/2]);F=np.array([(0,5,3),(5,1,4),(3,5,4),(3,4,2)]);X_.put('silk|starcloth',X,F,np.array([(.045,.4),(.047,.4),(.046,.42)]*2),sw(X),GOLD*1.2,np.repeat([[m*1.,0,0]],6,0));SM.bead(np.array([a,md,e]),.0065,*gt,sw(np.array([a,md,e])),6);tuft(md-[0,.002,0],.135,sw(md[None]),s_=1.45)
        for D_ in (fr,bk):
            P,_=D_[m];nz=len(P)
            for u in (.0,.5,1.):q=P[int(round(u*(nz-1)))][-1];tuft(q-[0,.004,0],.095,sw(q[None]),s_=1.05)
    # collar of gold and the breast cord
    kp=lambda V:(V[:,2]>.55)&(V[:,1]>1.0);R,D=loop((0,1.50,.965),(0,.93,.30),.008,0,'metal|engraved',GOLD,hw=.026,puff=.010,keep=kp);n=len(R)
    for i in range(0,n-1,4):v,f=boss(.0125,14,.9);X_.put('metal|metal',v+R[i]+D[i]*.012-[0,.034,0],f,v[:,:2]*20,near_(R[i][None]),GOLD)
    kp=lambda V:(V[:,1]>.86)&(V[:,2]>-.05)&(V[:,2]<.95);R,D=loop((0,1.31,.43),(0,.66,.75),.010,0,'metal|engraved',GOLD*.95,hw=.020,puff=.008,keep=kp);n=len(R)
    for t in (.62,.685,.75,.815,.88):i=int(t*(n-1));tuft(R[i]+D[i]*.018-[0,.014,0],.11,near_(R[i][None]),s_=1.25)
    # the seat
    seat('silk|leather',-.35,.17,1.36,.215,.28,tone=G_(142,78,46),edge=('silk|leather',G_(118,62,40)),er=.014);seat('silk|velvet',-.31,.13,1.05,.205,.27,off=.030,tone=VEL*1.12,edge=('silk|rope',GOLD),er=.010)
    for z in (.19,-.37):
        p0,W0=frame(z,0,.20,G_(160,100,60));SM.lathe([(0,.030),(.03,.032),(.05,.020),(.075,.018),(.09,.028),(.105,.026),(.125,.012),(.13,.0)],p0-[0,.015,0],(0,1,.12 if z>0 else -.12),'metal|metal',W0,GOLD,14)
    now('cloths')
    cw_=bn('canopy');lowy=TOP-.10
    def both(P):P=np.atleast_2d(P);k=smooth(P[:,1],lowy+.05,CY-.30)[:,None];return k*cw_+(1-k)*bn('spine_02')
    # the roof: four concave slopes to a finial, and a valance below
    k=13;P=[];U=[];K=[]
    for i in range(k):
        for j in range(4*k+1):a=j/(4*k)*4;sd=int(a)%4;t=(a-int(a))*2-1;c0=[(1,t),(-t,1),(-1,-t),(t,-1)][sd];u=i/(k-1);rr=(1-u)**1.0;bow=1-.050*(1-t*t)*(1-u);y=CY+.36*u**1.65+.020*(1-u)*(abs(t)**3)*1.6-.018*np.sin(u*np.pi)*(1-t*t);P.append((c0[0]*CW*rr*bow,y,CZ+c0[1]*CD*rr*bow));U.append((a*1.2,u));K.append(.86+.14*(1-abs(t)**4)+.05*np.sin(t*17)*(1-u))
    P=np.array(P);w_=4*k+1;F=np.array([q for i in range(k-1) for j in range(4*k) for q in ((i*w_+j,i*w_+j+1,(i+1)*w_+j),(i*w_+j+1,(i+1)*w_+j+1,(i+1)*w_+j))]);N=normals(P,F)
    if N[:,1].sum()<0:F=F[:,::-1];N=-N
    X_.put('silk|curtain',P,F,np.array(U),cw_,CR*np.array(K)[:,None],N);rim=P[:w_]
    V=np.vstack([rim+[0,0,0],rim*[1.01,1,1]-[0,.055,0]+[0,0,-.0],rim*[1.0,1,1]-[0,.115,0]]);F=np.array([q for i in range(2) for j in range(w_-1) for q in ((i*w_+j,i*w_+j+1,(i+1)*w_+j),(i*w_+j+1,(i+1)*w_+j+1,(i+1)*w_+j))]);N=normals(V,F);o_=V-[0,0,CZ]
    if (N*o_*[1,0,1]).sum()<0:F=F[:,::-1];N=-N
    X_.put('silk|curtain',V,F,np.c_[np.tile(np.linspace(0,4.8,w_),3),np.repeat([0,.1,.2],w_)],cw_,CR*np.repeat([.95,1.,.84],w_)[:,None],N);SM.bead(rim+[0,.004,0],.011,*gt,np.repeat(cw_,w_,0),7,closed=True,twist=30);SM.bead(V[-w_:],.010,*gt,np.repeat(cw_,w_,0),7,closed=True,twist=30)
    for j in range(0,4*k,2):
        if j%k:tuft(V[2*w_+j]-[0,.004,0],.075,cw_,s_=.92)
    ap=np.array([0,CY+.36,CZ]);SM.lathe([(-.075,.085),(-.06,.080),(-.02,.045),(.02,.032),(.035,.044),(.055,.046),(.07,.028),(.085,.022),(.10,.032),(.118,.032),(.135,.018),(.15,.012),(.19,.008),(.235,.0)],ap,(0,1,0),'metal|metal',cw_,GOLD,18)
    for m in (1,-1):
        for z in (1,-1):
            SM.tube(curve([(m*(CW-.05),CY+.028,CZ+z*(CD-.05)),(m*(CW+.03),CY+.010,CZ+z*(CD+.03)),(m*(CW+.085),CY+.018,CZ+z*(CD+.085)),(m*(CW+.125),CY+.075,CZ+z*(CD+.125))],12),np.interp(np.linspace(0,1,12),[0,.7,1],[.020,.015,.003]),'metal|metal',cw_,GOLD,9)
            # a post, and the curtain gathered to it
            px,pz=m*(CW-.135),CZ+z*(CD-.135);top,ty,by=CY-.02,TOP+.40,lowy-.02;Q=[];Uq=[];Kq=[];nk_=40;Y=np.r_[np.linspace(top,ty+.05,9),np.linspace(ty+.03,ty-.03,4),np.linspace(ty-.06,by,8)]
            for i,y in enumerate(Y):
                t=(y-ty)/(top-ty) if y>ty else (ty-y)/(ty-by);rr=.036+(.125*t**.85 if y>ty else .072*t**.8);sx=-m*(.085*t**1.3 if y>ty else 0);sz=-z*(.075*t**1.3 if y>ty else 0);lx=px+m*.05*(0 if y>ty else t);
                for j in range(nk_+1):a=j/nk_*6.283;fd=1+(.20*np.sin(a*9+m+z*2)+.07*np.sin(a*5+y*7))*(.35+.65*min(1,t*2.));Q.append((lx+sx+np.cos(a)*rr*fd*(1.15 if y>ty else 1),y+(.018*np.sin(a*3+m) if i==len(Y)-1 else 0),pz+sz+np.sin(a)*rr*fd*(1.15 if y>ty else 1)));Uq.append((j/nk_*2,y*1.4));Kq.append((.80+.26*np.sin(a*9+m+z*2))*(1 if y>ty-.02 else .97)*(.80+.2*min(1,t*3+.1)))
            Q=np.array(Q);w1=nk_+1;F=np.array([q for i in range(len(Y)-1) for j in range(nk_) for q in ((i*w1+j,i*w1+j+1,(i+1)*w1+j),(i*w1+j+1,(i+1)*w1+j+1,(i+1)*w1+j))]);N=normals(Q,F);ce=np.repeat(Q.reshape(len(Y),w1,3).mean(1),w1,0)
            if (N*(Q-ce)).sum()<0:F=F[:,::-1];N=-N
            hem=smooth(by+.055-Q[:,1],0,.012);X_.put('silk|curtain',Q,F,np.array(Uq),both(Q),mixc(CR*np.array(Kq)[:,None],GOLD*.92,hem*.85),N);SM.lathe([(-.018,.040),(-.012,.050),(0,.053),(.012,.050),(.018,.040)],(px,ty,pz),(0,1,0),'silk|rope',both(np.array([[px,ty,pz]])),GOLD,14);tuft(np.array([px+m*.050,ty-.02,pz+z*.02]),.13,both(np.array([[px,ty,pz]])),s_=1.3)
    # four lamps on chains, their flames alight
    FG.tex['flame']=dict(glow=[1.,.62,.22],rough=.5,metal=0)
    for i,p in enumerate(LP):
        p=np.array(p);W=bn(f'lamp_{i+1}');c=p-[0,.30,0];SM.lathe([(-.065,.0),(-.058,.010),(-.045,.012),(-.036,.030),(-.010,.050),(.010,.054),(.018,.058),(.022,.054),(.016,.046),(-.004,.036),(-.012,.0)],c,(0,1,0),'metal|metal',W,BRASS*.9,16);SM.lathe([(0,.004),(.01,.013),(.022,.013),(.03,.004)],p-[0,.045,0],(0,1,0),'metal|metal',W,GOLD,9)
        for a in (0,2.094,4.189):e=c+[np.cos(a)*.052,.02,np.sin(a)*.052];SM.bead(np.array([p-[0,.04,0],e]),.0034,'metal|metal',GOLD,np.repeat(W,2,0),5,twist=60)
        SM.lathe([(0,.0),(.008,.014),(.026,.017),(.048,.010),(.072,.0)],c+[0,.002,0],(0,1,0),'silk|flame',W,G_(255,214,130),9);tuft(c-[0,.062,0],.055,W,s_=.6)
    for S,m in (('L',1),('R',-1)):
        for leg,z in (('fore',.366),('hind',-.546)):R_=.052*l_;SM.lathe([(-.018,R_*.96),(-.014,R_*1.14),(0,R_*1.20),(.014,R_*1.14),(.018,R_*.96)],(m*.166,.190,z),(0,1,0),'metal|engraved',f'{leg}_{S}_4',GOLD,18,uv=(3,3))
    now('canopy')
if not os.environ.get('QUICK'):settle(FG,skip=('flame','starcloth'))
FG.out();json.dump(dict(up=C.UP,order=C.B,tip=C.tip,star=STAR,muzzle=list(map(float,C.o((0,-.10,.40)))),top=TOP,rise=.28),open(FG.tag+'-bones.json','w'));now('done')
