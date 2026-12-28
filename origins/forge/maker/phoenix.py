# The phoenix of Arabia, as Herodotus had it: red and gold, shaped like an eagle, carrying its father in an egg of myrrh: python phoenix.py STAR
# One star: a dull red bird riding the egg. Two: gold and crimson on a nest of twigs and cinnamon. Three: the bird burns.
import bpy,sys,os,time,copy;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from bird import *
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);rng=np.random.default_rng(40+STAR)
from phoenix_shape import spec,STREAMS,stream
S=spec(STAR);bird=Bird(S);J=bird.J;B=bird.B
if STAR==1:bird.add('egg','root',(0,.19,.0))
if STAR==2:bird.add('nest','root',(0,.0,.0))
if STAR>1:
    bird.add('crest_1','head',bird.H((0,.09,-.02)));bird.add('crest_2','crest_1',bird.H((0,.17,-.10)));bird.add('spark_1','root',(0,1.,0));bird.add('spark_2','root',(0,1.,0))
if STAR==3:
    for i in range(len(STREAMS)):
        C=stream(i,5)
        for j in range(4):bird.add(f'fire_{i}_{j+1}','tail_1' if j==0 else f'fire_{i}_{j}',C[j])
FG=Figure(f'f{STAR}',B,J);tg=FG.tag+'-';N1,N2,N3=Noise(5),Noise(17),Noise(29)
RED={1:G_(178,74,36),2:G_(136,30,28),3:G_(128,28,20)}[STAR];DEEP={1:G_(116,44,28),2:G_(74,16,20),3:G_(62,14,14)}[STAR];RUST=G_(206,112,46);GOLD=G_(206,132,36);AMBER=G_(240,120,26);FLAME=G_(255,196,70)
feathersheet(tg+'feather',1024,13+STAR);FG.tex['feather']=dict(c=tg+'feather-c.png',n=tg+'feather-n.png',rough=.62,metal=0,size=768 if STAR==2 else 640,bumps=512,bump=1.)
# --------------------------------------------------------------- how he is coloured
def where(p):      # 1 on the head, neck and breast
    return smooth(p[:,1]+.35*p[:,2]+.05*N1(p,4),{1:1.0,2:.78,3:.94}[STAR],{1:1.24,2:1.00,3:1.28}[STAR])[:,None]
def coatcol(p):
    b=(1+.10*N1(p,5)+.06*N2(p,14))[:,None];u=where(p)
    if STAR==1:lower=RED*.86;c=lower*(1-u)+G_(192,72,38)*u;w=smooth(-p[:,2],-.05,.16)[:,None]*.35*(1-u);c=c*(1-w)+RUST*.8*w
    elif STAR==2:c=RED*(1-u)+GOLD*u
    else:c=RED*(1-.38*u)+AMBER*.38*u
    return c*b
def ember(p,H,k):      # fire between the feathers
    a=np.abs(N1(p,4.2)+.45*N2(p,10));l=np.exp(-(a/.10)**2)*smooth(.62-H,0,.4)*k;return l[:,None]
def body(p,H,I,b):
    c=coatcol(p)*(.60+.44*H+.10*(I-.5))[:,None]*(1+.10*np.clip(b,-2,2))[:,None]
    if STAR==2:l=ember(p,H,smooth(-np.abs(p[:,1]-.98),-.34,-.10));c=c*(1-l)+AMBER*l
    if STAR==3:e=smooth(H,.72,.98)[:,None]*(.10+.45*where(p));c=c*(.55+.55*H[:,None]);c=c*(1-e)+G_(250,140,40)*e;l=ember(p,H,1.25);c=c*(1-l)+AMBER*l
    return c,.0085*H,.62+.1*(1-H),0*H
def head(q,p,H,I,b,bk):
    x,y,z=np.abs(q[:,0]),q[:,1],q[:,2];c=coatcol(p)*(.66+.36*H+.08*(I-.5))[:,None];e=np.linalg.norm(np.c_[x-.063,y-.027,z-.097],axis=1);dark=np.exp(-(np.maximum(e-.025,0)/.011)**2);lore=np.exp(-((x-.045)/.03)**2-((y-.022)/.02)**2-((z-.12)/.04)**2)
    if STAR==1:g=(smooth(z,.03,.10)*smooth(.07-y,-.01,.03))[:,None]*.75;c=c*(1-g)+G_(176,128,88)*g
    if STAR==2:g=smooth(-z,-.02,.09)[:,None]*smooth(y,-.02,.06)[:,None]*.7;c=c*(1-g)+G_(176,44,24)*g
    if STAR==3:g=smooth(y+.6*-z,.02,.12)[:,None]*(.15+.6*H[:,None]);c=c*(.55+.55*H[:,None]);c=c*(1-g)+G_(244,128,34)*g
    c=c*(1-.6*np.maximum(dark,.7*lore))[:,None]*(1+.12*np.clip(b,-1.5,2))[:,None];cere=smooth(-z,-.150,-.138)*bk;up=smooth(z,.16,.24)
    k=(G_(96,88,82)*(1-up[:,None])+G_(48,44,46)*up[:,None])*(1+.06*N1(p*[1,3,1],40))[:,None];k=k*(1-cere[:,None])+{1:G_(200,164,96),2:G_(212,168,86),3:G_(120,70,50)}[STAR]*cere[:,None];k*=(1-.5*np.exp(-((y+.0165)/.006)**2)*(z<.235))[:,None]
    return np.where(bk[:,None],k,c),np.where(bk,.001*cere,.0046*H),np.where(bk,.30,.66),0*z
def foot(p,front,fr,b):bead=N1(p,75);c={1:G_(150,118,86),2:G_(168,128,72),3:G_(150,92,52)}[STAR]*(1-.42*smooth(fr,.72,1.)*front+.06*bead+.08*N2(p,18)+.10*np.clip(b,-2,2))[:,None];return c,.003*np.sqrt(np.clip(1-fr**2,0,1))*front+.001*bead*(1-front),.55-.12*front,0*fr
bv,bf,bw,bN=dress(FG,bird,body,head,foot,claw=G_(44,36,34),iris={1:G_(150,92,44),2:G_(224,96,24),3:G_(255,140,34)}[STAR],glow=STAR>1);now('dressed')
if STAR>1:FG.tex['body']['lift']=FG.tex['head']['lift']={2:.06,3:.30}[STAR]
brows(FG,bird,'hide|feather',{1:G_(120,44,34),2:GOLD*.8,3:G_(200,80,24)}[STAR])
PL=dict(shoulder=lambda p,u:coatcol(p)*(1-smooth(u,.2,.7))+({1:RUST*.95,2:GOLD*.9,3:RED*.95}[STAR])*smooth(u,.2,.7),shade=.84,gap=.80 if STAR==1 else .70)
# --------------------------------------------------------------- fire: one picture with great feathers, coverts, tongues of flame and plain ember
def firesheet(file,n=1024):
    a=np.asarray(__import__('PIL.Image',fromlist=['x']).open(tg+'feather-c.png').convert('RGB'),float)/255;w=n//4;v,u=np.mgrid[0:n,0:w];v=(v+.5)/n;u=(u+.5)/w*2-1;au=np.abs(u);P=np.stack([u*.5,v*3,0*u],-1);nz=N1(P,3.,4);nz2=N2(P*[1,.35,1],7.,3);o=np.zeros((n,n,3))
    def grad(k):k=np.clip(k,0,1)[...,None];s=[G_(70,12,14),G_(150,30,18),G_(232,84,14),G_(255,150,30),G_(255,216,110)];x=k*4;i=np.clip(x.astype(int),0,3);f=x-i;s=np.array(s);return s[i[...,0]]*(1-f)+s[i[...,0]+1]*f
    # great: red along the quill, burning from the edges and the tip inward
    k=.18+.50*smooth(v+.26*nz2+.10*nz,.18,1.0)+.34*smooth(au+.30*nz2,.45,1.1)*smooth(v,.0,.35)-.14*np.exp(-(u/.10)**2)*(1-v);o[:,:w]=grad(k)*(.35+.85*a[:,:w])
    k=.10+.80*smooth(v+.18*nz2+.10*au,.62,1.02)+.10*nz;o[:,w:2*w]=grad(k)*(.35+.85*a[:,w:2*w])
    k=.50+.34*(1-au)*(1-.3*v)+.16*np.sin(v*9+nz*2)-.35*smooth(v,.55,1.)+.14*nz2;o[:,2*w:3*w]=grad(k)
    k=.42+.30*nz+.25*nz2;o[:,3*w:]=grad(k);save(np.clip(o,0,1),file)
if STAR>1:firesheet(tg+'fire-c.png');FG.tex['fire']=dict(c=tg+'fire-c.png',n=tg+'feather-n.png',rough=.7,metal=0,size=1024 if STAR==3 else 512,bumps=512,bump=.7,lift={2:.75,3:.80}[STAR],q=90)
BL={};bl=lambda name:(lambda kind:BL.setdefault(name,Blades()))
def tongue(C,w,W,cell=2,tone=(1,1,1),flat=.3,sides=6):P,F,U,N=lick(C,w,flat,sides);FG.put('silk|fire',P,F,np.c_[(cell+.04+.92*np.abs(U[:,0]*2-1))/4,.01+.98*U[:,1]],W(np.repeat(np.linspace(0,1,len(C)),1)[np.clip((U[:,1]*(len(C)-1)).round().astype(int),0,len(C)-1)]) if callable(W) else W,np.array(tone)*1.,N)
def plume(root_,tip_,lo=.62,gold=0.):
    def f(kind,c,i):
        j=np.random.default_rng(int(900+i*7+abs(c)*31)).uniform(.88,1.10)
        def g(t,x):k=smooth(t,.30,.95)[:,None];o=root_*(1-k)+tip_*k;return o*((lo+(1.02-lo)*smooth(t,0,.45))*(1-.10*np.abs(x)**2)*j)[:,None]
        return g
    return f
flat=lambda kind,c,i:(lambda t,x:np.ones((len(t),3))*np.random.default_rng(i+int(abs(c)*40)).uniform(.86,1.))
if STAR==1:wc=plume(RUST*.92,RED*.80);cov=lambda k,c,i:plume(RUST,RUST*.80+GOLD*.12)(k,c,i)
if STAR==2:wc=plume(G_(150,52,30),G_(150,26,34));cov=lambda k,c,i:plume(GOLD*.80,GOLD)(k,c,i)
pick=lambda great,cover:(lambda kind,c,i:great(kind,c,i) if kind=='great' else cover(kind,c,i))
for m in (1,-1):
    if STAR<3:wing(bird,m,pick(wc,cov),bl('f'),th=.013,seed=5+m,covers=(.46,.27) if STAR==1 else (.50,.30));armcoat(FG,bird,m,(lambda p,t:RUST*(.84+.2*t)[:,None]) if STAR==1 else (lambda p,t:GOLD*(.80+.24*t)[:,None]),.085,under=(RUST if STAR==1 else GOLD)*.7)
    else:wing(bird,m,flat,bl('w'),th=.012,seed=5+m,covers=(.50,.30));armcoat(FG,bird,m,lambda p,t:RED*(.8+.3*t)[:,None]*(1-smooth(t,.6,1.)[:,None])+AMBER*smooth(t,.6,1.)[:,None],.080,under=RED*.7)
if STAR==3:
    # tongues of fire standing off the ends of his wings
    for m in (1,-1):
        q='L' if m>0 else 'R';R=bird.wframe(m);at=J['wing_L_1']*[m,1,1.];r=np.random.default_rng(8)
        for j,Q in enumerate(bird.lay['Q']):
            W=fanw(bird,q,Q['c'],B);a=np.radians(Q['ang']+r.uniform(-7,7));d=R@np.array([np.cos(a),np.sin(a),0]);sd=np.cross(R[:,2],d)*m;c=at+R@np.array([*Q['root'],0.]);L=Q['L']
            for z in ((.60,1),(.84,-1)) if Q['kind']!='T' else ((.7,1),):tongue(sway(c+d*L*z[0]+R[:,2]*.012*z[1],d,sd*z[1],L*r.uniform(.42,.62),.045*r.uniform(.7,1.3),.8,9),.030*r.uniform(.8,1.2),W(np.array([1.])),flat=.34)
        for i in range(7):      # and along the leading edge
            t=(i+.6)/7;p2=np.array([[0,0],bird.lay['E'],bird.lay['W'],bird.lay['T']]);x=t*3;k=min(2,int(x));pt=p2[k]*(1-x+k)+p2[k+1]*(x-k);c=at+R@np.array([*pt,0.]);d=n_(R@np.array([.55,.8,r.uniform(-.3,.3)]));w=np.zeros((1,len(B)));w[0,B.index(f'wing_{q}_{k+1}')]=1;tongue(sway(c,d,R[:,0]*m*(-1)**i,r.uniform(.12,.22),.025,.8,8),.022,w)
plumage(FG,bird,(bv,bf,bw,bN),lambda p:coatcol(p)*1.0,**PL)
tcol=plume(DEEP*1.25,RED*.9) if STAR==1 else plume(RED,G_(170,40,26)) if STAR==2 else flat
tail(bird,tcol,bl('f' if STAR<3 else 'w'),th=.012);now('feathered')
for n_a,b in BL.items():b.put(FG,'silk|fire' if n_a=='w' else 'hide|feather')
if STAR>1:
    # the crest: embers at two stars, a mane of flame at three
    r=np.random.default_rng(4);k1,k2=B.index('crest_1'),B.index('crest_2');K=15 if STAR==2 else 17
    def cw(t):W=np.zeros((len(t),len(B)));h=.85*smooth(t,.35,.9);W[:,k1]=1-h;W[:,k2]=h;return W
    for i in range(K):
        a=r.uniform(-1,1);b_=(i+.5)/K;root=bird.H((a*.055*(1-.2*b_),.080-.12*b_**1.6,.035-.15*b_));d=n_(np.array([a*.35,.52-.45*b_,-.85-.15*b_]));L=(r.uniform(.15,.27) if STAR==2 else r.uniform(.24,.42))*(1-.25*b_)
        tongue(sway(root,d,(1,0,0),L,.028*r.choice([-1,1]),.9,9,up=(0,.35,0)),(.018 if STAR==2 else .026)*r.uniform(.8,1.2),cw)
    # sparks that go round him
    for i in range(18 if STAR==2 else 30):
        a=r.uniform(0,6.28);R_=r.uniform(.45,1.05);c=np.array([R_*np.cos(a),r.uniform(.35,2.0),R_*np.sin(a)-.05]);s_=r.uniform(.008,.017);P=np.array([[1,0,0],[-1,0,0],[0,2.2,0],[0,-1.4,0],[0,0,1],[0,0,-1.]])*s_+c;F=np.array([(0,2,4),(4,2,1),(1,2,5),(5,2,0),(4,3,0),(1,3,4),(5,3,1),(0,3,5)]);FG.put('silk|fire',P,orient(P-c,F),np.full((6,2),(.66,.3)),f'spark_{i%2+1}',(1,1,1))
if STAR==2:      # three long feathers trailing from the tail, already alight
    for i in (-1,0,1):
        d=n_(np.array([i*.30,-.40,-.87]));W=np.zeros((1,len(B)));W[0,B.index('tail_2')]=1
        def tw(t,i=i):W=np.zeros((len(t),len(B)));h=smooth(t,.1,.5);W[:,B.index('tail_1')]=1-h;W[:,B.index('tail_2')]=h;return W
        tongue(sway(J['tail_1']+d*.12+[0,.02,0],d,(1,0,0),.98,.05*(i or .6),1.,14,up=(i*.25,.28,0)),.042,tw,flat=.30)
if STAR==3:      # the tail is a fire that streams behind him
    def sw(i):
        nm=['tail_1']+[f'fire_{i}_{j+1}' for j in range(4)];ix=[B.index(n) for n in nm]
        def f(t):
            W=np.zeros((len(t),len(B)));x=np.clip(np.asarray(t)*4+.5,0,4);lo=np.clip(np.floor(x).astype(int),0,3);fr=x-lo
            for k in range(len(t)):W[k,ix[lo[k]]]+=1-fr[k];W[k,ix[lo[k]+1]]+=fr[k]
            return W
        return f
    r=np.random.default_rng(6)
    for i,(a,L,w,_) in enumerate(STREAMS):
        C=stream(i,26);W=sw(i);tongue(C,w,W,flat=.42,sides=8);T=n_(np.gradient(C,axis=0))
        for j in range(5):      # each stream throws smaller ones off its sides
            t0=.14+.15*j+r.uniform(-.03,.03);k=int(t0*25);sd=n_(np.cross(T[k],[0,0,1.])*r.choice([-1,1])+np.array([0,.2,r.uniform(-.5,.5)]));l=L*r.uniform(.24,.40);tt=np.clip(t0+np.linspace(0,1,9)*l/L,0,1);tongue(sway(C[k],n_(T[k]+sd*.42),sd,l,.05,.8,9),w*r.uniform(.40,.62),W(tt).repeat(1,0)[np.zeros(1,int)] if False else (lambda t,tt=tt,W=W:W(np.interp(t,np.linspace(0,1,9),tt))),flat=.4,sides=5)
    # a few of his own red feathers show in it
    Bk=Blades()
    for i in range(5):
        x=(i-2)/2;d=n_(np.array([x*.45,-.62,-.62]));Bk.add(J['tail_1']+d*.45,d,n_(np.array([0,.6,-.6])),.42,.13,'great',lambda t,x=x:np.repeat(FG.bone('tail_2',1),len(t),0),plume(RED,DEEP)('great',x,i),0,curl=.12,th=.012,seed=i)
    Bk.put(FG,'hide|feather')
if STAR==1:      # the egg of myrrh, lying on its side under his feet
    n=512;yy,xx=np.mgrid[0:n//2,0:n];la=(yy+.5)/(n//2)*np.pi;lo=xx/n*2*np.pi;D=np.stack([np.cos(la),np.sin(la)*np.cos(lo),np.sin(la)*np.sin(lo)],-1);E=np.array([.262,.190,.190]);P=(D*E).reshape(-1,3)
    a=N1(P,6.,4);b=N2(P,16.,3);cr=np.minimum(np.abs(N3(P,3.4)+.35*N1(P,11)),1.4*np.abs(N2(P+2,4.6)+.3*N3(P,13)));l=np.exp(-(cr/.030)**2);sp=smooth(b+.4*a,.7,1.4);c=G_(134,82,48)*(1+.16*a)[:,None]*(1-.42*sp)[:,None];g=smooth(a-.2*b,.4,1.6)[:,None]*.35;c=c*(1-g)+G_(186,120,62)*g;em=smooth(N1(P+7,2.2),.1,1.0);c=c*(1-.8*l[:,None])+G_(230,96,20)*(l*em*.9)[:,None];h=-.007*l+.0012*b-.001*sp;X=(D*E)
    save(np.clip(c,0,1).reshape(n//2,n,3),tg+'egg-c.png');save(height_normal(h.reshape(n//2,n),X,1.2),tg+'egg-n.png');gl=(l*em)[:,None]*G_(255,110,20);save(np.clip(gl,0,1).reshape(n//2,n,3),tg+'egg-e.png');FG.tex['egg']=dict(c=tg+'egg-c.png',n=tg+'egg-n.png',e=tg+'egg-e.png',rough=.48,metal=0,size=512,bumps=512)
    nu,nv=48,28;v,u=np.mgrid[0:nv+1,0:nu+1];la=v/nv*np.pi;lo=u/nu*2*np.pi;D=np.stack([np.cos(la),np.sin(la)*np.cos(lo),np.sin(la)*np.sin(lo)],-1).reshape(-1,3);F=np.array([q for i in range(nv) for j in range(nu) for q in ((i*(nu+1)+j,i*(nu+1)+j+1,(i+1)*(nu+1)+j),(i*(nu+1)+j+1,(i+1)*(nu+1)+j+1,(i+1)*(nu+1)+j))]);P=D*E;FG.put('silk|egg',P+J['egg'],orient(P,F),np.c_[u.ravel()/nu,v.ravel()/nv],'egg',(1,1,1),n_(D/E))
if STAR==2:      # the nest: twigs wound round, and rolled cinnamon laid across it
    n=256;r=np.random.default_rng(3);yy,xx=np.mgrid[0:n,0:n]/n;P=np.stack([xx*.6,yy*2.4,0*xx],-1);g=N1(P*[9,1,1],3.,4);k=N2(P,7.,3);save(np.clip((.78+.15*g+.07*k)[...,None]*np.array([1,.97,.93]),0,1),tg+'bark-c.png');FG.tex['bark']=dict(c=tg+'bark-c.png',rough=.86,metal=0,size=256)
    for i in range(96):
        a=r.uniform(0,6.28);u=r.random();R0=.36+.27*u;h=.030+.165*(1-abs(u-.55)*1.5)*r.uniform(.25,1.);sp=r.uniform(.5,1.05)*r.choice([-1,1]);t=np.linspace(-.5,.5,7);an=a+t*sp;ra=R0+r.uniform(-.06,.06)*np.cos(t*5)+(.10*r.random()*np.abs(t*2)**3);y=np.maximum(h+.045*r.normal()*t*2+.02*np.sin(t*7+i),.012);w=r.uniform(.0085,.0165);C=np.c_[ra*np.cos(an),y,ra*np.sin(an)];P_,F_,U_,N_=tube(C,w*(1-.55*np.abs(t*2)**2)+.0015,5);tone=G_(104,72,46)*r.uniform(.62,1.25)*np.array([1,r.uniform(.94,1.03),r.uniform(.86,1.05)]);FG.put('hide|bark',P_,F_,U_*[1,2],'nest',tone,N_)
    v,q=boss(1.,320,1.);v=v*[.50,.055,.50];FG.put('hide|bark',v+[0,.055,0],orient(v,q),v[:,[0,2]]*2,'nest',G_(66,44,30))
    for i in range(9):      # a cinnamon stick is bark rolled up from both sides
        a=i*.71+.3;L=r.uniform(.34,.54);c=np.array([.30*np.cos(a*2.4)*(.3+.7*(i%3)/2),.105+.017*i*.5,.30*np.sin(a*2.4)*(.3+.7*(i%3)/2)+.03]);d=n_(np.array([np.cos(a*1.7),r.uniform(-.06,.10),np.sin(a*1.7)]));s_=n_(np.cross(d,[0,1.,0]));up=np.cross(s_,d);R_=.030
        th=np.linspace(0,1,13);sc=[]
        for m in (1,-1):an=th*5.6;rr=R_*(.52-.30*th);sc.append(np.stack([m*(R_*.50-np.cos(an)*rr),np.sin(an)*rr+0*th],1))
        pr=np.vstack([sc[1][::-1],sc[0]]);
        for g_,off in ((1,0.),(-1,.004)):
            Q=np.array([[c+d*x*L+s_*p[0]+up*(p[1]*(1 if g_>0 else 1)-off) for p in pr] for x in (-.5,-.17,.17,.5)]);nn=len(pr);F_=np.array([z for x in range(3) for j in range(nn-1) for z in ((x*nn+j,x*nn+j+1,(x+1)*nn+j),(x*nn+j+1,(x+1)*nn+j+1,(x+1)*nn+j))]);F_=F_ if g_>0 else F_[:,::-1];FG.put('hide|bark',Q.reshape(-1,3),F_,np.c_[np.tile(np.linspace(0,1,nn),4),np.repeat([0,.33,.66,1],nn)],'nest',G_(168,88,46)*(1. if g_>0 else .8))
    for i in range(7):a=i/7*6.28+.3;tongue(sway((.42*np.cos(a),.13,.42*np.sin(a)),(0,1.,0),(np.cos(a+1),0,np.sin(a+1)),r.uniform(.10,.20),.02,.9,8),.018,'nest')
now('lit');footing(FG);FG.out();save_bones(FG,bird,star=STAR);now('done')
