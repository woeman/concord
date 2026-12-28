# Hannahanna's Bee: python bee.py STAR. One star, a brown bee the size of a dog, wings dusty and folded; two, on tall legs under plates of
# wax, wings up, honey at the sting; three, a queen who no longer lands: crowned in comb, wings like leaded glass, her swarm wound round her.
from grown import *
from kit import tube as loft
STAR=int(sys.argv[1]);QUICK=bool(os.environ.get('QUICK'));rng=np.random.default_rng(320+STAR);tag=f'e{STAR}'
V3=lambda *a:np.array(a,float);k_={1:1.,2:1.24,3:1.08}[STAR];up_=np.radians({1:4,2:12,3:78}[STAR])
RB=np.stack([V3(1,0,0),V3(0,np.cos(up_),-np.sin(up_)),V3(0,np.sin(up_),np.cos(up_))],1)     # the body's own way: side, back, head
TH={1:V3(0,.47,.06),2:V3(0,1.02,.08),3:V3(0,1.84,-.02)}[STAR];HD={1:V3(0,.50,.44),2:V3(0,1.17,.60),3:V3(0,2.24,.15)}[STAR];lo=lambda x,y,z:TH+RB@(V3(x,y,z)*k_);hk={1:1.10,2:1.34,3:1.14}[STAR]
AB={1:[(0,.48,-.13),(0,.50,-.33),(0,.42,-.56),(0,.29,-.72),(0,.20,-.80)],2:[(0,1.02,-.15),(0,1.03,-.44),(0,.86,-.80),(0,.58,-1.08),(0,.30,-1.26)],3:[(0,1.58,-.08),(0,1.34,-.20),(0,.98,-.16),(0,.56,.0),(0,.06,.20)]}[STAR];AR={1:.238,2:.345,3:.300}[STAR];AC=curve(AB,161);aat=lambda t:AC[np.clip((np.asarray(t)*160).round().astype(int),0,160)]
LEG={1:dict(f=[(.34,.40,.40),(.38,.10,.46),(.41,.018,.58)],m=[(.45,.43,.06),(.51,.10,.04),(.61,.018,.07)],b=[(.40,.46,-.30),(.49,.10,-.50),(.55,.018,-.63)]),
     2:dict(f=[(.42,.92,.60),(.45,.20,.66),(.49,.022,.84)],m=[(.60,.96,.10),(.70,.20,.05),(.85,.022,.09)],b=[(.54,.97,-.40),(.66,.20,-.66),(.75,.022,-.84)]),
     3:dict(f=[(.42,1.80,.38),(.35,1.33,.50),(.28,1.12,.38)],m=[(.52,1.56,.26),(.50,1.03,.27),(.44,.79,.14)],b=[(.52,1.33,.04),(.62,.77,-.10),(.57,.48,-.23)])}[STAR]
HIP=dict(f=(.11,-.17,.15),m=(.13,-.19,.01),b=(.11,-.17,-.14));AN=[(.045,.115,.10),(.115,.215,.20),(.165,.20,.36),(.215,.10,.50)] if STAR<3 else [(.045,.10,.10),(.15,.18,.22),(.25,.12,.34),(.33,-.02,.40)]
WR={1:[((.095,.215,.05),(.36,-.10,-1.),(-1,.10,-.28),.86),((.11,.17,-.02),(.62,-.30,-1.),(-1,-.05,-.5),.60)],2:[((.10,.215,.02),(.74,.92,-.62),(.10,-.55,-.75),1.22),((.12,.17,-.06),(.86,.16,-.72),(.05,-.8,-.45),.92)],3:[((.10,.235,.06),(.95,.48,-.20),(.05,-1,-.10),1.58),((.12,.19,-.06),(.95,-.16,-.18),(-.1,-1,-.05),1.24)]}[STAR]
P=Bones([('root',None,(0,0,0)),('hips','root',TH),('head','hips',HD*.72+TH*.28)]);HB=P.J['head']
for S,m in (('L',1),('R',-1)):
    P.add(f'jaw_{S}','head',HD+V3(.045*m,-.115,.09)*hk)
    for i in range(3):P.add(f'ant_{S}_{i+1}','head' if i==0 else f'ant_{S}_{i}',HD+V3(AN[i][0]*m,*AN[i][1:])*hk)
for i in range(4):P.add(f'abd_{i+1}','hips' if i==0 else f'abd_{i}',aat(i*.24))
if STAR==2:P.add('drop','abd_4',aat(1.))
WG={}
for S,m in (('L',1),('R',-1)):
    for q,(r,d,c,L) in zip('fb',WR):
        d=n_(V3(d[0]*m,*d[1:]));c=V3(c[0]*m,*c[1:]);c=n_(c-d*(c@d));o=lo(r[0]*m,*r[1:]);WG[S+q]=(o,d,c,L);P.add(f'wing_{S}{q}_1','hips',o);P.add(f'wing_{S}{q}_2',f'wing_{S}{q}_1',o+d*L*.5+c*L*.12)
    for q in 'fmb':
        h=lo(HIP[q][0]*m,*HIP[q][1:])
        for i,p in enumerate((h,*[V3(a[0]*m,*a[1:]) for a in LEG[q]][:2])):P.add(f'leg_{S}{q}_{i+1}','hips' if i==0 else f'leg_{S}{q}_{i}',p)
if STAR==3:
    for i in range(5):P.add(f'orbit_{i}','root',(0,1.5,0))
FG=Figure(tag,P.B,P.J)
# ------------------------------------------------------------------ pictures
DARK,OCH,PALE={1:(G_(46,29,18),G_(176,108,46),G_(206,150,82)),2:(G_(42,25,14),G_(190,120,42),G_(224,170,88)),3:(G_(52,30,12),G_(198,126,36),G_(232,178,84))}[STAR]
def sheets():
    n=512;f=rnoise(n,22,3,3);g=rnoise(n,7,7,4);y,x=np.mgrid[0:n,0:n]/n;ring=np.abs(((y*6)%1)-.5)*2;h=.0016*f*.4+.0022*smooth(ring,.0,.35)+.0010*g;t=np.clip(.40+.18*f+.22*g,0,1)[...,None];rim=(1-smooth(ring,.05,.30))[...,None]      # the hard dark skin of legs, feelers and jaws
    c=DARK*.75*(1-t)+(DARK*.35+OCH*.52)*t;c=c*(1-.45*rim)+OCH*.30*rim*(STAR>1);save(np.clip(c,0,1),tag+'-shell-c.png');save(tile_normal(h,.16*k_,.30*k_),tag+'-shell-n.png');FG.tex['shell']=dict(c=tag+'-shell-c.png',n=tag+'-shell-n.png',rough=.50,metal=0,size=512 if STAR==1 else 384,bumps=512 if STAR==1 else 256,bump=1.)
    atlas(tag+'-fur',seed=5,n=1024,kinds=('fur','loose','fur','fur'));FG.tex['fur']=dict(c=tag+'-fur-c.png',n=tag+'-fur-n.png',rough=.86,metal=0,size=640 if STAR==1 else 512,bumps=256,mask=True,cut=.40)
    FG.tex['eye']=dict(c=tag+'-eye-c.png',n=tag+'-eye-n.png',rough=.16,metal=0,size=256);n=256;y,x=np.mgrid[0:n,0:n]/n;a,b=x*26,y*26/.866;b2=np.floor(b);a2=a+.5*(b2%2);cx,cy=(a2%1)-.5,(b%1)-.5;cell=np.clip(1-2.1*np.hypot(cx,cy),0,1);top=smooth(y,.75,.10)[...,None];ec=G_(20,11,8)*(1-top)+G_(96,50,22)*top;save(np.clip(ec*(.82+.35*cell[...,None]),0,1),tag+'-eye-c.png');save(tile_normal(.0009*cell,.16,.22),tag+'-eye-n.png')
    if STAR>1:      # wax: pale layers, laid down one over the next, honey-coloured where they are thin
        n=512;y,x=np.mgrid[0:n,0:n]/n;g=rnoise(n,3,3,8);f=rnoise(n,14,4,9);st=(y*5+.40*g)%1;h=.0026*(1-st)+.0007*f;t=np.clip(.62+.09*f+.16*g-.25*(st>.86),0,1)[...,None];A,B=(G_(150,92,38),G_(208,170,112)) if STAR==2 else (G_(112,64,16),G_(208,142,48));c=A*(1-t)+B*t;e=(np.clip(.35-.30*t[...,0]+.16*(st>.80),0,1)[...,None]*V3(1,.46,.10))*(.40 if STAR==2 else .70)
        save(np.clip(c,0,1),tag+'-wax-c.png');save(tile_normal(h,.16,.20),tag+'-wax-n.png');save(np.clip(e,0,1),tag+'-wax-e.png',256);FG.tex['wax']=dict(c=tag+'-wax-c.png',n=tag+'-wax-n.png',e=tag+'-wax-e.png',rough=.46,metal=0,size=448 if STAR==2 else 384,bumps=384)
        FG.tex['honey']=dict(rough=.12,metal=0,glow=[.52,.20,.015])
sheets()
def tone(n,a=DARK,b=OCH,bias=.5,seed=0):t=np.clip(np.random.default_rng(seed).beta(1.6*bias+.4,2.0*(1-bias)+.4,n),0,1)[:,None];return a*(1-t)+b*t
def hair(V,F,W,mask,gap,ln,wd,tn,flow,seed,seg=3,lift=.5,grav=.15,kind=3,soft=.75):
    N=normals(V,F);p,f_,b=scatter(V,F,mask,gap,seed=seed);nr=n_(np.einsum('ij,ijk->ik',b,N[F[f_]]));w=np.einsum('ij,ijk->ik',b,W[F[f_]]);q=len(p);a=cards(p,nr,flow(p,nr),(ln(p) if callable(ln) else ln)*np.ones(q),np.full(q,wd),(tn(p) if callable(tn) else tone(q,*tn,seed=seed))*(1.62 if STAR==1 else 1.40),None,seed=seed,seg=seg,lift=lift,grav=grav,kind=kind,vary=.20,soft=soft);FG.put('hide|fur',a[0],a[1],a[3],w[a[5]],a[4],a[2]);return q
# ------------------------------------------------------------------ chest and head, carved in one
LR=lambda p,c=TH,R=RB:(p-c.astype(f4))@R.astype(f4)
def headsd(p):
    q=(p-HD.astype(f4))/f4(hk);x=np.abs(q[...,0]);m=np.stack([x,q[...,1],q[...,2]],-1);d=ell(m,(0,.0,-.01),(.148,.160,.118));d=join(d,ell(m,(0,-.085,.070),(.082,.088,.066)),.05);d=join(d,ell(m,(.080,-.105,.035),(.058,.062,.066)),.03);d=join(d,ell(m,(0,.085,.055),(.070,.062,.060)),.05);d=join(d,cap(m,(.0,-.150,.108),(.042,-.146,.090),.022,.020),.02)
    d=cut(d,cap(m,(.0,-.045,.150),(.0,-.115,.148),.006,.006),.012);d=cut(d,cap(m,(.018,-.128,.142),(.062,-.108,.112),.005,.005),.010);d=join(d,cap(m,(.040,.105,.085),(.050,.125,.110),.026,.020),.02);return d*f4(hk)
def body(p):
    q=LR(p)/f4(k_);d=ell(q,(0,.01,0),(.235,.235,.270));d=join(d,ell(q,(0,-.12,.02),(.17,.13,.23)),.08);x=np.abs(q[...,0]);m=np.stack([x,q[...,1],q[...,2]],-1)
    for a in HIP.values():d=join(d,ell(m,(a[0],a[1]+.015,a[2]),(.068,.075,.066)),.05)
    d=d*f4(k_);d=join(d,cap(p,TH,HD-V3(0,.02,.03)*hk,.13*k_,.082*hk),.06*k_);return join(d,headsd(p),.028*hk)
lo_=np.minimum(TH-.34*k_,HD-.24*hk);hi_=np.maximum(TH+.34*k_,HD+.24*hk);V,F=mesh(body,lo_,hi_,.011 if not QUICK else .015,8600)
ha=smooth((V-HB)@n_(HD-TH),-.05*k_,.07*k_);WBd=P.one('hips',len(V))*(1-ha[:,None])+P.one('head',len(V))*ha[:,None]
def skin(p,nr):
    a=Noise(5)(p,16.,3);b=Noise(6)(p,60.,2);q=(p-HD)/hk;hd=smooth((p-HB)@n_(HD-TH),-.02,.08);face=hd*smooth(q[:,2],.07,.115)*smooth(-q[:,1],-.03,.06);t=np.clip(.35+.22*a+.12*b+.40*face,0,1)[:,None];c=DARK*(1-t)+(DARK*.25+OCH*.75)*t;ln=np.exp(-((np.abs(np.abs(q[:,0])-.040-.12*np.maximum(0,-q[:,1]-.05)))/.006)**2)*face;c=c*(1-.6*ln[:,None]);h=.0016*a+.0011*b-.003*ln+.0016*np.sin(q[:,1]*240)*face*.4
    return np.clip(c,0,1),h,None,None
bake(FG,'skin',V,F,WBd,skin,n=512,rough=.55);FG.tex['skin'].update({1:dict(size=512,bumps=448),2:dict(size=448,bumps=384),3:dict(size=384,bumps=384)}[STAR])
e_=[];
for m in (1,-1):    # eyes
    a=np.linspace(0,np.pi,17);b=np.linspace(0,2*np.pi,25);A,B=np.meshgrid(a,b,indexing='ij');q=np.stack([np.sin(A)*np.cos(B)*.050,np.cos(A)*.092,np.sin(A)*np.sin(B)*.072],-1).reshape(-1,3);rr=np.array([[np.cos(.42),0,np.sin(.42)],[0,1,0],[-np.sin(.42),0,np.cos(.42)]]);tl=np.array([[np.cos(.20),np.sin(.20),0],[-np.sin(.20),np.cos(.20),0],[0,0,1]]);q=q@rr.T@tl.T;q=(q+[.112,.012,.048])*[m,1,1];f=np.array([z for i in range(16) for j in range(24) for z in ((i*25+j,i*25+j+1,i*25+25+j),(i*25+j+1,i*25+26+j,i*25+25+j))]);q=HD+q*hk;N=normals(q,f)
    if (N*(q-q.mean(0))).sum()<0:f=f[:,::-1];N=-N
    N=n_((q-q.mean(0))/np.array([.05,.09,.07])**2);FG.put('silk|eye',q,f,np.c_[B.ravel()/6.283,A.ravel()/np.pi],P.one('head'),None,N)
now('body')
# ------------------------------------------------------------------ feelers, jaws, legs
def limb(C,R,W,sides=9,n=None,ton=1.,uvk=3.2,key='hide|shell',flat=1.,u0=None):
    C=np.asarray(C,float);Pp,f,U,N=loft(C,R,sides=sides,flat=flat,u0=u0);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];U=np.c_[U[:,0],np.interp(U[:,1],np.linspace(0,1,len(C)),l)*uvk/k_];FG.put(key,Pp,f,U,W(Pp) if callable(W) else W,np.ones(3)*ton,N);return Pp,f
for S,m in (('L',1),('R',-1)):
    pts=[HD+V3(a[0]*m,*a[1:])*hk for a in AN];C=curve(pts,40);t=np.linspace(0,1,40);kn=[f'ant_{S}_{i}' for i in (1,2,3)];R=hk*np.where(t<.28,.0135,.0125+.0040*np.abs(np.sin(np.pi*(t-.28)/.72*11))**.6)*(1-.35*smooth(t,.6,1.));R[-1]*=.4;limb(C,R,lambda v:P.follow(v,kn,ends={kn[2]:pts[3]}),sides=7,ton=1.1)
    limb(bez([HD+V3(.052*m,-.125,.088)*hk,HD+V3(.078*m,-.175,.128)*hk,HD+V3(.036*m,-.212,.150)*hk,HD+V3(.008*m,-.205,.150)*hk],9),hk*np.array([.024,.026,.025,.022,.019,.016,.013,.009,.002]),P.one(f'jaw_{S}'),sides=7,ton=.95)
    limb(bez([HD+V3(.020*m,-.150,.080)*hk,HD+V3(.030*m,-.215,.105)*hk,HD+V3(.016*m,-.265,.112)*hk],7),hk*np.array([.013,.012,.010,.009,.007,.006,.002]),P.one('head'),sides=5,ton=.8)
LG={}
for S,m in (('L',1),('R',-1)):
    for q in 'fmb':
        a=P.J[f'leg_{S}{q}_1'];b,c=P.J[f'leg_{S}{q}_2'],P.J[f'leg_{S}{q}_3'];d=V3(LEG[q][2][0]*m,*LEG[q][2][1:]);z=k_*{1:1.,2:1.12,3:.92}[STAR]*(1.1 if q=='b' else 1.);n1,n2,n3=[P.one(f'leg_{S}{q}_{i}') for i in (1,2,3)];LG[S+q]=(a,b,c,d,z)
        t=np.linspace(0,1,11);limb(a+(b-a)*t[:,None]+V3(0,.03,0)*np.sin(np.pi*t)[:,None]*k_,z*(.036+.024*np.sin(np.pi*np.clip(t*.95+.05,0,1))**.8),n1,ton=1.);bl,bf=loft([b-(b-a)*0+n_(a-b)*.030*z,b,b+n_(c-b)*.030*z],np.array([.026,.044,.026])*z,sides=8)[:2];FG.put('hide|shell',bl,bf,np.c_[bl[:,0]*3,bl[:,1]*3],n2,np.ones(3)*.8)
        t=np.linspace(0,1,13);limb(b+(c-b)*t[:,None],z*(.026+.024*np.sin(np.pi*np.clip(t,0,1)**(1.4 if q=='b' else .7))**.9*(1.35 if q=='b' else 1.)-.006*smooth(t,.85,1.)),n2,ton=1.05)
        C=curve([c,c*.6+d*.4+V3(0,-.012 if STAR<3 else .01,0),d],22);t=np.linspace(0,1,22);limb(C,z*(.0150+.0085*np.abs(np.sin(np.pi*t*4))**.7)*(1-.25*t),n3,sides=7,ton=1.1);f_=n_(d-c*.3-C[-5]*.7)
        for s in (-1,1):sd=np.cross(f_,[0,1,0])*s;limb(bez([d,d+f_*.030*z+sd*.020*z+V3(0,.012,0)*z,d+f_*.055*z+sd*.026*z-V3(0,.012 if STAR<3 else .03,0)*z],6),z*np.array([.011,.010,.008,.006,.004,.001]),n3,sides=5,ton=.6)
        for A_,B_,w,rr,nn in ((a,b,n1,.052,46),(b,c,n2,.044,44)):      # bristles
            r=np.random.default_rng(ord(q)*3+m+int(nn));nn=nn if not QUICK else nn//2;t=r.uniform(.08,.96,nn);ax=n_(B_-A_);u=n_(np.cross(ax,[.1,1,.2]));v=np.cross(ax,u);an=r.uniform(0,6.28,nn);nr=u*np.cos(an)[:,None]+v*np.sin(an)[:,None];p=A_+(B_-A_)*t[:,None]+nr*rr*z*.8;aa=cards(p,nr,np.tile(ax,(nn,1)),np.full(nn,.062*z),np.full(nn,.030*z),tone(nn,DARK,OCH,.5,seed=int(an[0]*100))*1.5,None,seed=4,seg=2,lift=.45,grav=.1,kind=3);FG.put('hide|fur',aa[0],aa[1],aa[3],w,aa[4],aa[2])
now('legs')
# ------------------------------------------------------------------ the tail
def tail():
    n=1024 if not QUICK else 512;ns,nr=(44,120) if STAR==1 else (60,150)
    def hexa(x,y):     # distance to the nearest comb wall, 0 at the wall and 1 in the middle, and which cell
        y=y/.866;r=np.array([1.,1.]);best=None
        a=np.stack([x,y*.866],-1);s=V3(1,1.7320508);h=s/2;A=(a%s)-h;B=((a-h)%s)-h;w=(A**2).sum(-1)<(B**2).sum(-1);g=np.where(w[...,None],A,B);c=a-g;g=np.abs(g);d=np.maximum(g[...,0],g[...,0]*.5+g[...,1]*.8660254);return 1-d/.5,np.floor(c[...,0]*2+.5)*31+np.floor(c[...,1]*2+.5)*17
    def pat(u,v):      # height in metres, colour, glow, how rough
        nz=np.sin(u*6.283*3+v*9)*.5+np.sin(u*6.283*5-v*23)*.3
        if STAR==1:
            y=v*7;q=y%1;hh=.016*smooth(q,0,.9)-.016*smooth(q,.93,1.);band=smooth(q,.30,.52)*(1-smooth(q,.95,1.))*smooth(v,.04,.10);fz=NF(u*38,v*300)*.5+NF(u*110,v*160)*.3;t=np.clip(1-band+.25*fz+.10*nz,0,1)[...,None];c=DARK*.75*(1-t)+(OCH*.80)*t;return hh+.0022*fz,c*(1-.45*smooth(q,.93,1.)[...,None]),None,.6+0*u
        if STAR==2:
            M=11;Y=v*10.;o=[None]*4;r0=np.floor(Y);done_=np.zeros(u.shape,bool);H=np.zeros_like(u);E=np.zeros_like(u);PP=np.zeros_like(u);DX=np.zeros_like(u);ID_=np.zeros_like(u)
            for back in (2,1,0):
                r=r0-back;x=u*M+.5*(r%2);dx=np.abs(x%1-.5)*2;L=1.02+.95*(1-dx**1.35)+.07*np.sin(x*17+r*5);d=L-(Y-r);k=(d>0)&~done_;H=np.where(k,(Y-r)/L,H);E=np.where(k,d,E);PP=np.where(k,(Y-r)/L,PP);DX=np.where(k,dx,DX);ID_=np.where(k,np.floor(x)*7.13+r*3.7,ID_);done_|=k
            fz=NF(u*26,v*60);edge=np.exp(-(E/.12)**2);sd=smooth(DX,.80,1.);gl=smooth(PP,.25,.80)*(1-edge)*(1-sd)*(1-.55*DX**2)*(.72+.5*np.sin(ID_*12.9)**2)*(1+.25*fz);gl=np.clip(.26+.62*gl,0,1)*(1-.7*edge)*smooth(v,.02,.12);t=gl[...,None]
            c=(G_(58,26,8)*(1-t)+G_(196,104,20)*t)*(1-.55*edge[...,None])*(1-.35*sd[...,None])+G_(150,92,34)*(np.exp(-((E-.11)/.045)**2)*.5)[...,None];e=(t**1.5)*(V3(.95,.36,.03)+V3(.05,.34,.10)*t**2)*.92;return .026*H+.004*fz*0-.010*edge-.006*sd,c,e,.22+.35*edge
        rs=np.random.default_rng(6);m=150;px=np.r_[rs.uniform(0,1,m)];py=rs.uniform(-.02,1.02,m)
        for _ in range(6):Dx=(px[:,None]-px[None]+.5)%1-.5;Dy=(py[:,None]-py[None])*1.15;q2=Dx**2+Dy**2+np.eye(m);px=(px+(Dx/q2**1.5).sum(1)*1.2e-6*m)%1;py=np.clip(py+(Dy/q2**1.5).sum(1)*1.2e-6*m,-.03,1.03)
        pt=np.concatenate([np.c_[px+o,py*1.15] for o in (-1,0,1)]);D,ix=cKDTree(pt).query(np.stack([u,v*1.15],-1).reshape(-1,2),k=2);d=((D[:,1]-D[:,0])*.5).reshape(u.shape)*22;r=rs.random(m)[ix[:,0]%m].reshape(u.shape);w=smooth(d,.10,.20);fz=NF(u*30,v*60);gl=w*(.36+.62*r**1.2)*(1+.25*fz)*(.62+.45*smooth(d,.1,.7));t=np.clip(gl,0,1)[...,None]
        c=G_(150,96,30)*(1-w)[...,None]*(.8+.3*fz[...,None]*.5)+w[...,None]*(G_(70,28,6)*(1-t)+G_(216,120,22)*t);e=t**1.6*w[...,None]*(V3(.92,.34,.03)+V3(0,.30,.08)*t**2)*.85;return -.014*w*(1-.35*np.clip(d,0,1))+.008*(1-w),c,e,.45-.27*w
    NN=Noise(11);NF=lambda a,b:NN(np.stack([np.cos(a*0+a)*0+a,b,a*0],-1).astype('f4')*.1,10.,2)*.6
    prof=lambda t:AR*np.interp(t,[0,.04,.10,.20,.34,.50,.66,.80,.91,.97,1.],{1:[.34,.52,.80,.98,1.,.95,.80,.58,.34,.16,.03],2:[.34,.50,.76,.96,1.,.94,.76,.52,.27,.11,.02],3:[.36,.50,.72,.92,1.,.93,.74,.50,.27,.12,.015]}[STAR])
    t=np.linspace(0,1,nr);C=curve(AB,nr);T=n_(np.gradient(C,axis=0));X=V3(1,0,0);Y=n_(np.cross(T,X));a=np.linspace(0,1,ns+1);Uu,Vv=np.meshgrid(a,t);h,_,_,_=pat(Uu%1,Vv);R=nd.gaussian_filter1d(prof(t),2)[:,None]+h*np.minimum(1,prof(t)/AR*1.6)[:,None];q=2*np.pi*a
    Vt=C[:,None]+(R*np.cos(q))[...,None]*X*1.06+(R*np.sin(q))[...,None]*Y[:,None]*.94;Vt=Vt.reshape(-1,3);i=(np.arange(nr-1)[:,None]*(ns+1)+np.arange(ns)).ravel();f=np.stack([i,i+1,i+ns+1,i+1,i+ns+2,i+ns+1],1).reshape(-1,3);N=normals(Vt,f)
    if (N*(Vt-np.repeat(C,ns+1,0))).sum()<0:f=f[:,::-1];N=-N
    e=np.arange(nr)*(ns+1);N[e]=N[e+ns]=n_(N[e]+N[e+ns]);tt=np.repeat(t,ns+1);W=np.zeros((len(Vt),len(P.B)));s=np.clip(tt/.24-.35,-.5,3);
    for j in range(4):W[:,P.B.index(f'abd_{j+1}')]=np.clip(1-np.abs(np.clip(s,0,3)-j),0,1)
    hp=(1-smooth(tt,0,.06))[:,None];W=W*(1-hp)+P.one('hips')*hp
    u,v=np.meshgrid((np.arange(n)+.5)/n,(np.arange(n)+.5)/n);h,c,e_,ro=pat(u,v);save(np.clip(c,0,1),tag+'-tail-c.png');sv=np.linalg.norm(np.diff(C,axis=0),axis=1).sum();save(tile_normal(h,2*np.pi*AR*.8,sv),tag+'-tail-n.png');save(np.stack([np.ones_like(ro),ro,0*ro],-1),tag+'-tail-s.png');x=dict(c=tag+'-tail-c.png',n=tag+'-tail-n.png',s=tag+'-tail-s.png',shine=256,rough=1.,metal=0,size=768 if STAR>1 else 640,bumps=512)
    if e_ is not None:save(np.clip(e_,0,1),tag+'-tail-e.png');x['e']=tag+'-tail-e.png'
    FG.tex['tail']=x;FG.put('hide|tail' if STAR==1 else 'silk|tail',Vt,f,np.c_[Uu.ravel(),Vv.ravel()],W,None,N);return Vt,f,W,tt,Uu.ravel(),C,T,Y,prof
Vt,Ft,Wt,tt,ut,Ct,Tt,Yt,prof=tail();now('tail')
# ------------------------------------------------------------------ wings: four on one sheet, each side with its own light
def wings():
    n=1024;H=512;out=np.zeros((n,n,4));em=np.zeros((n,n,3));hg=np.zeros((n,n));r=np.random.default_rng(12);y,x=np.mgrid[0:H,0:n];x=(x+.5)/n;y=(y+.5)/H;LINES=[]
    for k in (0,1):
        lead=.085+.05*np.sin(np.pi*np.clip(x*.9,0,1))*0+.10*(1-smooth(x,0,.30))+.16*smooth(x,.72,1.)**2.2;w=(.80 if k==0 else .78)*np.sin(np.pi*np.clip(.055+x*.945,0,1)**(.92 if k==0 else .74))**(.62 if k==0 else .55)*smooth(x,-.06,.42 if k==0 else .26);tr=lead+w*(.97-lead)/.86
        tr=tr-(.05*np.exp(-((x-.30)/.035)**2) if k==0 else .06*np.exp(-((x-.42)/.04)**2))
        if STAR==2:
            for cx,wd,dp in ((.80,.018,.14),(.62,.012,.09),(.88,.014,.10)) if k==0 else ((.60,.022,.14),(.80,.016,.12)):tr=tr-dp*np.exp(-((x-cx)/wd)**2)
        if STAR==1:
            for cx,wd,dp in ((.70,.020,.13),(.86,.022,.16),(.52,.010,.07)) if k==0 else ((.66,.03,.15),):tr=tr-dp*np.exp(-((x-cx)/wd)**2)
        q=(y-lead)/(tr-lead+1e-4);A=(q>0)&(q<1)&(x>.004)&(x<.992);nn=np.random.default_rng(3+k);dv=np.full(x.shape,9.)
        mains=[.0,.20,.42,.66] if k==0 else [.0,.30,.62];
        for j,c in enumerate(mains):cc=.5+(c-.5)*smooth(x,-.12,.50)+.05*np.sin(x*7+j*2)*(j>0)*x;d=np.abs(q-cc)*(tr-lead);dv=np.minimum(dv,d/(1.35-.75*x)*1.);LINES.append((k,c,j))
        m=64 if STAR<3 else 74;px=nn.uniform(0,1,m)**.8;py=nn.uniform(-.05,1.05,m);S_=V3(2.6,1.15) if STAR<3 else V3(2.3,1.35);pt=np.c_[px*S_[0],py*S_[1]];g=np.stack([(x+.012*np.sin(y*21))*S_[0],q*S_[1]],-1).reshape(-1,2);D,ix=cKDTree(pt).query(g,k=2);cell=((D[:,1]-D[:,0])*.5).reshape(x.shape)*.36;ix=ix[:,0].reshape(x.shape);thick=.0050 if STAR==3 else .0052;vein=np.maximum(np.exp(-(cell/thick)**2),np.exp(-(dv/(thick*1.45))**2));rim=np.minimum(np.minimum(q,1-q)*(tr-lead),(.992-x)*2);vein=np.maximum(vein,np.exp(-(rim/(thick*1.7))**2));vein=np.maximum(vein,1-smooth(x,.0,.05))
        rc=nn.random(m)[ix];cl=smooth(rnoise(n,4,4,40+k)[:H]*.5+rc*1.5-.75,-.6,.9);fb=rnoise(n,60,60,50+k)[:H]*.5;away=smooth(x,.10,.9)
        if STAR==1:g_=np.clip(.45+.22*cl+.10*fb-.10*away,0,1)[...,None];c=G_(70,54,38)*(1-g_)+G_(164,136,100)*g_;c=c*(1-.18*smooth(q,.3,1.)[...,None])+G_(150,92,34)*((1-away)*.35)[...,None]*.6;V_=G_(52,34,20);e=c*.10
        elif STAR==2:g_=np.clip(.28+.45*cl+.35*(1-away)+.08*fb,0,1)[...,None];c=G_(120,74,34)*(1-g_)+G_(214,142,58)*g_;V_=G_(120,64,14);e=(np.clip(g_-.30,0,1)**1.3)*V3(.80,.38,.06)*.62
        else:
            z=smooth(cell,.006,.055);g_=np.clip((.42+.62*rc**1.2)*(.62+.45*smooth(cell,.004,.07))+.07*fb,0,1)[...,None];c=G_(92,34,8)*(1-g_)+G_(232,142,34)*g_;cool=(rc<.20)[...,None]*away[...,None]*.6;c=c*(1-cool)+G_(150,104,74)*cool;V_=G_(84,50,18);e=(g_**1.5)*(1-.8*cool)*V3(1.,.45,.05)*.95
        vv=vein[...,None];c=c*(1-vv)+V_*vv;e=e*(1-vv)+(V3(.5,.22,.03)*.35*vv if STAR==2 else 0);o=slice(k*H,(k+1)*H);out[o,:,:3]=c;out[o,:,3]=A;em[o]=e;hg[o]=vein*.004
    A=out[...,3]>.5;i=nd.distance_transform_edt(~A,return_distances=False,return_indices=True);out[...,:3]=out[i[0],i[1],:3];em=em[i[0],i[1]];hg=hg[i[0],i[1]];save(np.clip(out,0,1),tag+'-wing-c.png');save(np.clip(em,0,1),tag+'-wing-e.png',{1:256,2:384,3:448}[STAR]);save(tile_normal(hg,1.,1.),tag+'-wing-n.png');FG.tex['wing']=dict(c=tag+'-wing-c.png',e=tag+'-wing-e.png',n=tag+'-wing-n.png',rough=.34 if STAR>1 else .6,metal=0,size={1:640,2:768,3:896}[STAR],bumps={1:256,2:384,3:384}[STAR],mask=True,two=False,cut=.5)
    nx,ny=14,6
    for key,(o,d,c,L) in WG.items():
        k=0 if key[1]=='f' else 1;nn=n_(np.cross(d,c));nn=nn if nn@RB[:,1]>0 or STAR==3 else -nn;nn=nn if STAR<3 or nn[2]>0 else -nn;X,Y=np.meshgrid(np.linspace(0,1,nx+1),np.linspace(0,1,ny+1));ch=L*(.50 if k==0 else .52);bow=(.10 if STAR>1 else .05)*L*np.sin(np.pi*X*.8)*(1-X*.6)-.05*L*Y**2+.012*L*np.sin(Y*9+X*3);Pp=(o+(X[...,None]-.01)*L*d+(Y[...,None]-.13)*ch*c+bow[...,None]*nn).reshape(-1,3);i=(np.arange(ny)[:,None]*(nx+1)+np.arange(nx)).ravel();f=np.stack([i,i+1,i+nx+1,i+1,i+nx+2,i+nx+1],1).reshape(-1,3);N=normals(Pp,f);U=np.c_[X.ravel(),(Y.ravel()*.996+.002+k)/2]
        s=smooth(X.ravel(),.25,.85)[:,None];W=P.one(f'wing_{key}_1')*(1-s)+P.one(f'wing_{key}_2')*s;FG.put('silk|wing',np.vstack([Pp,Pp]),np.vstack([f,f[:,::-1]+len(Pp)]),np.vstack([U,U]),np.vstack([W,W]),None,np.vstack([N,-N]))
        at=lambda x_,y_:o+(x_-.01)*L*d+(y_-.13)*ch*c+((.10 if STAR>1 else .05)*L*np.sin(np.pi*x_*.8)*(1-x_*.6)-.05*L*y_**2+.012*L*np.sin(y_*9+x_*3))*nn
        for c0,rr in ((0,.016),(.20 if k==0 else .30,.010),(.42 if k==0 else .62,.008)):     # the ribs that hold it out stand proud
            xs=np.linspace(.0,.93 if c0==0 else .74,16);ld=.085+.10*(1-smooth(xs,0,.30))+.16*smooth(xs,.72,1.)**2.2;w=(.80 if k==0 else .78)*np.sin(np.pi*np.clip(.055+xs*.945,0,1)**(.92 if k==0 else .74))**(.62 if k==0 else .55)*smooth(xs,-.06,.42 if k==0 else .26);tr=ld+w*(.97-ld)/.86;j=[0,.20,.42] if k==0 else [0,.30,.62];cc=.5+(c0-.5)*smooth(xs,-.12,.50)+.05*np.sin(xs*7+j.index(c0)*2)*(c0>0)*xs;yy=ld+cc*(tr-ld);C=np.array([at(a,b) for a,b in zip(xs,yy)]);R=L*rr*(1-.80*xs)*(1.15 if STAR==3 else .9);w1=smooth(xs,.25,.85);limb(C,R,lambda v:(lambda s:P.one(f'wing_{key}_1')*(1-s)+P.one(f'wing_{key}_2')*s)(smooth((v-o)@d/L,.25,.85)[:,None]),sides=6,ton=1.25 if STAR>1 else 1.)
wings();now('wings')
# ------------------------------------------------------------------ plates of wax
def plate(c,nr,down,L,w,W,ton=1.,curl=.35,lift=.12,seed=0,th=.010,point=1.):
    r=np.random.default_rng(seed);nr=n_(nr);down=n_(down-nr*(down@nr));sd=np.cross(nr,down);m,n=7,5;t=np.linspace(0,1,m);x=np.linspace(-1,1,n);pr=np.interp(t,[0,.25,.5,.72,.9,1.],[.62,.92,1.,.80,.42,.05*point+.35*(1-point)])*(1+.16*r.normal(size=m));ph=r.uniform(0,6,4)
    G=np.array([[c+down*L*(a+.06*np.sin(b*5+ph[0])*a)+sd*w*.5*b*q+nr*(lift*L*a**1.4-curl*w*.5*b*b*q+.05*w*np.sin(a*6+ph[1])*np.sin(b*3+ph[2])) for b in x] for a,q in zip(t,pr)]);Gb=G-nr*th*np.linspace(1.,.6,m)[:,None,None];Vv=np.vstack([G.reshape(-1,3),Gb.reshape(-1,3)]);i=(np.arange(m-1)[:,None]*n+np.arange(n-1)).ravel();f=np.stack([i,i+1,i+n,i+1,i+n+1,i+n],1).reshape(-1,3);o=m*n
    nf=normals(G.reshape(-1,3),f);flip=(nf@nr).sum()<0;f=f[:,::-1] if flip else f;nf=-nf if flip else nf;ed=[*range(0,n)]+[*range(2*n-1,o,n)]+[*range(o-2,o-n-1,-1)]+[*range(o-2*n,-1,-n)];Fr=[];Vr=[];Nr=[];k=2*o
    for a,b in zip(ed,ed[1:]+ed[:1]):
        p=[Vv[a],Vv[b],Vv[a+o],Vv[b+o]];nn=n_(np.cross(p[1]-p[0],p[2]-p[0]));out=(p[0]+p[1])/2-G.mean((0,1));s=nn@out>0;Vr+=p;Nr+=[nn if s else -nn]*4;Fr+=[(k,k+1,k+2),(k+1,k+3,k+2)] if s else [(k,k+2,k+1),(k+1,k+2,k+3)];k+=4
    A,B=np.meshgrid(x,t);U=np.c_[A.ravel()*.22*w/.12+r.random(),B.ravel()*.5*L/.12+r.random()];Vv=np.vstack([Vv,Vr]);sh=(.62+.42*smooth(B.ravel(),0,.5))[:,None];cc=np.vstack([np.ones((o,3))*sh,np.ones((o,3))*.40,np.ones((len(Vr),3))*.95])*ton*r.uniform(.86,1.10);FG.put('silk|wax',Vv,np.vstack([f,f[:,::-1]+o,np.array(Fr)]),np.vstack([U,U,np.repeat(U[ed],4,0)]),W,cc,np.vstack([nf,-nf,np.array(Nr)]))
if STAR>1:
    tr_=bvh(V,F);big=STAR==2
    def onbody(o,d,far=1.):h=tr_.ray_cast(tuple(o+d*far),tuple(-d),far*1.5);return np.array(h[0]),np.array(h[1])
    rows=[(.20,5,1.0),(.06,7,1.05),(-.09,7,1.05),(-.22,5,.9)] if big else [(.14,4,.75),(.02,6,.75),(-.12,6,.75)]
    for i,(z,n,s) in enumerate(rows):    # over the back, each row lying on the one behind
        for j in range(n):
            a=((j+.5)/n-.5)*(3.7 if big else 4.6)+.10*rng.normal();
            if STAR==3 and abs(a)<.5:continue
            d=RB@V3(np.sin(a),np.cos(a),z*1.1);h,nr=onbody(lo(0,0,z*.8),n_(d));plate(h+nr*(.030 if big else .016)*k_,nr,RB@V3(np.sin(a)*.5,-.25,-1.),(.23 if big else .15)*s*k_*rng.uniform(.9,1.2),(.19 if big else .13)*s*k_*rng.uniform(.9,1.15),P.one('hips'),seed=i*20+j,lift=.16,th=.013*k_)
    for key,(a,b,c,d,z) in LG.items():     # and down the legs like greaves
        m=1 if key[0]=='L' else -1
        for A,B,wb,n,R in ((a,b,f'leg_{key}_1',2,.052),(b,c,f'leg_{key}_2',3,.046)):
            ax=n_(B-A);out=V3(m*.8,.35,.45 if key[1]!='b' else -.2);out=n_(out-ax*(out@ax));sd=np.cross(ax,out)
            for i in range(n):
                for g in (-.95,0,.95) if big else (-.6,.6):
                    nr=out*np.cos(g)+sd*np.sin(g);t=.04+.80*(i+(.3 if g else 0))/n;tp=1-.35*t*(wb[-1]=='2');plate(A+(B-A)*t+nr*R*z*(.98+.04*(n-i)),nr,ax,np.linalg.norm(B-A)/n*1.30*(1. if g else 1.2)*rng.uniform(.88,1.12),(.155 if big else .085)*z*tp,P.one(wb),seed=int(abs(A[2])*999)+i*9+int(g*3)+m,lift=.16,curl=.65,th=.010*k_)
    if big:
        for i in range(3):     # and the first rings of the tail
            for j in range(5-i):
                t=.05+.115*i;a=((j+.5)/(5-i)-.5)*2.5;q=int(t*(len(Ct)-1));nr=n_(-Yt[q]*np.cos(a)*np.sign(Yt[q]@V3(0,-1,-.5)+1e-9)+V3(1,0,0)*np.sin(a));nr=nr if nr[1]>-.2 else nr*[1,-1,-1];w=P.one(f'abd_{1+(t>.2)}');plate(Ct[q]+nr*(prof(t)*1.0+.030),nr,Tt[q],.22*rng.uniform(.9,1.15),.20*rng.uniform(.9,1.1),w,seed=300+i*9+j,lift=.12,th=.013)
        tip=Ct[-1];C=np.array([tip+V3(0,.05,.02),tip+V3(0,0,-.005),tip-V3(0,.05,.012),tip-V3(0,.11,.014),tip-V3(0,.15,.014),tip-V3(0,.180,.014),tip-V3(0,.205,.014),tip-V3(0,.222,.014)]);limb(C,np.array([.030,.024,.010,.006,.010,.024,.022,.002]),P.one('drop'),sides=10,key='silk|honey',ton=G_(214,120,24))
        for m,x,l in ((1,.030,.07),(-1,.012,.045)):q=HD+V3(x*m,-.205,.150)*hk;limb([q+V3(0,.02,0),q,q-V3(0,l*.5,0),q-V3(0,l*.85,0),q-V3(0,l,0)],np.array([.010,.009,.004,.009,.001]),P.one(f"jaw_{'L' if m>0 else 'R'}"),sides=7,key='silk|honey',ton=G_(214,120,24))
    else:
        for i in range(15):      # thorns of comb down both sides of the tail and its back
            for a in (0,np.pi,None):
                t=.12+.80*i/15;q=int(t*(len(Ct)-1));y=Yt[q] if Yt[q][2]<0 else -Yt[q];nr=y if a is None else V3(np.cos(a),0,0);j=min(3,int(t/.24));plate(Ct[q]+nr*prof(t)*.97,n_(nr*.55+Tt[q]*.2+(y*.6 if a is not None else V3(.0,0,0))),n_(Tt[q]+nr*.42),.10*(1-.4*t),.062*(1-.4*t),P.one(f'abd_{j+1}'),seed=500+i,lift=.05,th=.010)
    now('plates')
# ------------------------------------------------------------------ the queen's crown of comb, and her swarm
if STAR==3:
    def crown():
        n=768;nu,nv=66,46;c0=HD+V3(0,.115,-.035)*hk;H_=.98;y,x=np.mgrid[0:n,0:n];u=(x+.5)/n;v=1-(y+.5)/n;ang=np.abs(((u-.25+.5)%1)-.5)*2       # u=.25 is the front
        r=np.random.default_rng(8);top=lambda u:(.40+.56*np.exp(-((np.abs(((u-.25+.5)%1)-.5)*2)/.23)**2)+.10*np.exp(-((np.abs(((u-.25+.5)%1)-.5)*2-.42)/.07)**2)+.14*np.exp(-((np.abs(((u-.25+.5)%1)-.5)*2-.80)/.10)**2)+.055*(np.abs(((u*13)%1)-.5)*2-.5)+.03*np.sin(u*6.283*9))
        M=14;a=np.stack([u*M,v*M*.66],-1);s=V3(1,1.7320508);h=s/2;A=(a%s)-h;B=((a-h)%s)-h;w=(A**2).sum(-1)<(B**2).sum(-1);g=np.where(w[...,None],A,B);cc=a-g;g=np.abs(g);d=1-np.maximum(g[...,0],g[...,0]*.5+g[...,1]*.8660254)/.5;ci=np.floor(cc[...,0]*2+.5)*31.7+np.floor(cc[...,1]*2+.5)*17.3;rc=np.abs(np.sin(ci*12.9898)*43758.5)%1;fz=rnoise(n,30,30,3)*.5;inn=smooth(d,.16,.34);full=rc>.20
        t=np.clip(.35+.55*smooth(d,.2,.9)+.2*fz,0,1)[...,None];hon=(G_(120,56,10)*(1-t)+G_(238,156,42)*t);emp=G_(54,26,8)*(1-.3*t);c=np.where(full[...,None],hon,emp)*inn[...,None]+(1-inn)[...,None]*(G_(196,132,50)*(.85+.25*fz[...,None]));e=(inn*full)[...,None]*t**1.3*V3(1.,.46,.06)*1.0+(1-inn)[...,None]*V3(.16,.075,.01);tp=top(u);al=(v<tp)&~((rc<.10)&(inn>.4)&(v>.30))
        i=nd.distance_transform_edt(~al,return_distances=False,return_indices=True);save(np.concatenate([np.clip(c,0,1)[i[0],i[1]],al[...,None]*1.],-1),tag+'-comb-c.png');save(np.clip(e,0,1)[i[0],i[1]],tag+'-comb-e.png',384);save(tile_normal(-.016*inn+.002*fz,.95,H_),tag+'-comb-n.png');FG.tex['comb']=dict(c=tag+'-comb-c.png',e=tag+'-comb-e.png',n=tag+'-comb-n.png',rough=.42,metal=0,size=640,bumps=384,mask=True,two=False,cut=.5)
        U,V_=np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1));R=np.interp(V_,[0,.12,.38,.62,1.],[.125,.150,.225,.190,.040])*hk;an=2*np.pi*U;tl=-.10*V_**1.5
        def shell(R):return c0+np.stack([np.cos(an)*R,V_*H_,np.sin(an)*R*.82+tl],-1).reshape(-1,3)
        i=(np.arange(nv)[:,None]*(nu+1)+np.arange(nu)).ravel();f=np.stack([i,i+nu+1,i+1,i+1,i+nu+1,i+nu+2],1).reshape(-1,3);iu=np.clip((U*n).astype(int),0,n-1);iv=np.clip(((1-V_)*n).astype(int),0,n-1);dep=(-.016*inn+.004)[iv,iu]
        keep=(V_<=top(U)+.05).ravel()[f].any(1);f=f[keep];O=shell(R+dep);N=normals(O,f);flip=(N*(O-shell(R*0))).sum()<0;f=f[:,::-1] if flip else f;N=-N if flip else N;e_=np.arange(nv+1)*(nu+1);N[e_]=N[e_+nu]=n_(N[e_]+N[e_+nu]);uv=np.c_[U.ravel(),1-V_.ravel()];FG.put('silk|comb',O,f,uv,P.one('head'),None,N);I_=shell(R-.024);FG.put('silk|comb',I_,f[:,::-1],uv,P.one('head'),np.ones(3)*.55,-N)
        for j in range(16):a=j/16*6.283;nr=V3(np.cos(a),.0,np.sin(a));plate(c0+nr*.125*hk*[1,1,.85]+V3(0,.045,0),nr,V3(np.cos(a)*.6,-.9,np.sin(a)*.6),.10,.075,P.one('head'),seed=700+j,lift=.2,th=.010)
        for j,(a,hh,l) in enumerate(((.25,.86,.20),(.31,.60,.15),(.19,.62,.15),(.42,.40,.17),(.08,.42,.17),(.60,.42,.15),(.90,.42,.15))):      # drawn-out points along its edge
            rr=np.interp(hh,[0,.12,.38,.62,1.],[.125,.150,.225,.190,.040])*hk;p=c0+V3(np.cos(a*6.283)*rr,hh*H_*.93,np.sin(a*6.283)*rr*.82-.10*hh**1.5);limb([p-V3(0,.06,0),p,p+V3(np.cos(a*6.283)*.02,l*.5,np.sin(a*6.283)*.02),p+V3(np.cos(a*6.283)*.035,l,np.sin(a*6.283)*.03)],np.array([.016,.020,.011,.001]),P.one('head'),sides=6,key='silk|wax',ton=.9)
    crown()
    FG.tex['mini']=dict(rough=.4,metal=0,glow=[.34,.18,.03]);BR=0
    def small(o,fw,bone,s,seed):
        fw=n_(fw);sd=n_(np.cross([0,1,0],fw));u=np.cross(fw,sd);M=np.stack([sd,u,fw],1);q=lambda a:o+M@(V3(*a)*s)
        for C,R,c in (([(0,0,.05),(0,0,-.05),(0,-.02,-.22),(0,-.07,-.42),(0,-.10,-.52)],[.05,.12,.155,.10,.01],G_(206,128,30)),([(0,.02,.20),(0,.03,.12),(0,.03,.0),(0,.0,-.09)],[.02,.125,.135,.04],G_(150,98,40)),([(0,0,.34),(0,0,.28),(0,.0,.18)],[.02,.085,.04],G_(84,50,20))):
            a,f,U,N=loft(np.array([q(p) for p in C]),np.array(R)*s,sides=6,cap=False);cc=np.tile(c,(len(a),1))
            if len(C)==5:cc[7:14]*=.35;cc[21:28]*=.45
            FG.put('silk|mini',a,f,None,P.one(bone),cc,N)
        for m in (1,-1):
            for a,b,c_ in (((.05,.13,.10),(.62,.42,-.16),(.50,.34,-.34)),((.05,.12,.02),(.44,.26,-.36),(.30,.20,-.44))):
                w=np.array([q((x*m,y,z)) for x,y,z in (a,((a[0]+b[0])/2,b[1]*.75+.06,b[2]*.4+.10),b,c_)]);f=np.array([(0,1,2),(0,2,3)]);N=normals(w,f);FG.put('silk|mini',np.vstack([w,w]),np.vstack([f,f[:,::-1]+4]),None,P.one(bone),G_(224,172,96),np.vstack([N,-N]))
    nb=38
    for i in range(nb):
        r=np.random.default_rng(i+40);t=i/(nb-1);a=t*2*np.pi*2.35+1.2;y=.22+2.65*t+.05*r.normal();R=(.62+.36*np.sin(np.pi*np.clip(t*1.02,0,1))**.7)*(1+.05*r.normal());o=V3(np.sin(a)*R,y,np.cos(a)*R*.92);f=V3(np.cos(a),.22+.15*r.normal(),-np.sin(a))+.18*r.normal(size=3);small(o,f,f'orbit_{i*5//nb}',.175*r.uniform(.8,1.2),i)
    now('crown and swarm')
# ------------------------------------------------------------------ fur
bk=lambda p:(p-TH)@RB/k_
def fmask(v):
    q=bk(v);hq=(v-HD)/hk;hd=smooth((v-HB)@n_(HD-TH),-.02,.06);th=(1-hd)*smooth(q[:,1],-.20,-.08)*(1. if STAR==1 else .9);eye=np.minimum(np.linalg.norm((np.abs(hq[:,[0]])*[[1,0,0]]+hq*[0,1,1]-[.112,.012,.05])/[.062,.108,.088],axis=1),9);face=smooth(hq[:,2],.055,.085)*(np.abs(hq[:,0])<.075)*(hq[:,1]<.07);return np.clip(th+hd*(eye>1.)*(1-face)*.95,0,1)
fl=lambda p,nr:np.where(((p-HB)@n_(HD-TH)>.02)[:,None],n_((p-HD)*[1,1,.2]+V3(0,.02,-.05)),-RB[:,2]*.75+nr*.35)
g=(.028 if STAR!=3 else .031)*k_*(1.3 if QUICK else 1);ln=lambda p:np.where((p-HB)@n_(HD-TH)>.02,.062*hk,(.125+.045*smooth(bk(p)[:,1],.10,.24))*k_)
def ft(p):q=bk(p);z=q[:,2];mid=np.exp(-((z+.0)/.10)**2)*smooth(q[:,1],-.05,.12)*(.62 if STAR==1 else .35);r=np.random.default_rng(2);t=np.clip((.80 if STAR==1 else .85)+.24*r.normal(size=len(p))-mid,0,1)[:,None];return DARK*1.1*(1-t)+(OCH if STAR==1 else PALE*.55+OCH*.5)*t
n=hair(V,F,WBd,fmask(V),g,ln,.046*k_,ft,fl,3,lift=.62,grav=.12);n2=hair(V,F,WBd,fmask(V)*(smooth(bk(V)[:,1],.02,.16)*.6+.0),g*1.5,lambda p:.15*k_*np.ones(len(p)),.034*k_,ft,lambda p,nr:-RB[:,2]*.35+nr*.9,4,lift=.8,grav=.05,kind=1)
if STAR==1:hair(Vt,Ft,Wt,(smooth(((tt*7)%1),.0,.02)*(1-smooth((tt*7)%1,.30,.42)))*(tt<.86),.036,.062,.036,(DARK*1.5,OCH,.62),lambda p,nr:np.tile(n_(Ct[-1]-Ct[0]),(len(p),1)),5,seg=2,lift=.28,grav=.1)
else:hair(Vt,Ft,Wt,(tt<.10)*1.,.040,.075,.036,(DARK*1.5,OCH,.6),lambda p,nr:np.tile(n_(Ct[20]-Ct[0]),(len(p),1)),5,seg=2,lift=.35,grav=.1)
now('fur');json.dump({k:sum(len(q[1]) for q in v) for k,v in FG.p.items()},sys.stdout);print()
if not QUICK:settle(FG,skip=('eye','honey','mini'),cards=('fur','wing'),far=.16*k_)
done(FG,P)
