# The Scorpion Bird-man from the gate at Tell Halaf, 900s to 800s BC, shattered in Berlin in 1943 and pieced together again: python scorp.py STAR
# One star: rough basalt, worn and chipped. Two: every feather cut sharp, eyes of white stone. Three: the same body in the pieces it broke into, held a finger's width apart by light.
import bpy,sys,os,time;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from bird import *;import clay;from clay import Craze,settle,carve;from graven import Graven;from scorp_shape import *
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True)
S=spec(STAR);bird=Bird(S);J=bird.J;B=bird.B;TAILS=stings(STAR)
for k,(P,r,b,e) in enumerate(TAILS):
    for i,p in enumerate(P):bird.add(f'sting_{k}_{i}','hips' if i==0 else f'sting_{k}_{i-1}',p)
FG=Figure(f's{STAR}',B,J);tg=FG.tag+'-';N1,N2,N3,N4=[Noise(k) for k in (6,19,31,47)]
ROCK={1:G_(86,92,102),2:G_(66,72,82),3:G_(70,77,88)}[STAR];EDGE=G_(136,143,152) if STAR==3 else G_(118,125,136);CALM=0. if STAR==3 else 1.;GOLD=G_(255,176,52);HOT=G_(255,232,160)
def basalt(p,k=1.,rough=1.):      # dark lava stone: grain, small holes where gas was, worn pale where hands and weather reached it. Colour and height
    a,b,c,g=N1(p,2.4/k,3),N2(p,9/k,3),N3(p,34/k,2),N4(p,120/k);pit=smooth(N3(p+7,52/k,2)+.4*b,1.25,1.9);chip=smooth(N2(p+3,6.5/k,2)+.35*b,.85,1.05)*rough;pit=pit*(1-CALM);v=1+.09*a+(.09-.04*CALM)*b+(.07-.045*CALM)*c+(.05-.035*CALM)*g-.42*pit;c_=ROCK*v[:,None];c_=c_*(1-(.30-.24*CALM)*chip[:,None])+EDGE*.80*(1+.10*g)[:,None]*(.30-.12*CALM)*chip[:,None];return c_,.0014*b*rough+.0009*c+.0004*g-.0030*pit-.0040*chip
fire=lambda k:(GOLD*(1-k[:,None])+HOT*k[:,None])      # what shows between the pieces
# ------------------------------------------------------------------ the body
def broken(P,gap,seed,lo,w,step):      # the pieces he fell into: how near a break a place is, and which piece
    return Craze(P,gap,seed,.16)
bv0,bf0=mesh(bird.body,(-.42,.10,-.62),(.42,1.52,.44),.016,9000)
CZ=Craze(bv0,.112,3,.16) if STAR==3 else None;KEEP_=np.random.default_rng(4).uniform(-.012,.016,4000)
def body(p):
    d=bird.body(p)
    if STAR==1:q=np.asarray(p).reshape(-1,3).astype(float);d=d+(.0065*N2(q,4.5,2)+.008*np.maximum(N1(q+3,3.2,2)-.7,0)).reshape(d.shape)      # hacked, never smoothed
    if STAR==3:
        sh=d.shape;q=np.asarray(p).reshape(-1,3).astype(float);n=np.abs(d.ravel())<.09;o=np.zeros(len(q));k,i=CZ(q[n]);o[n]=.048*np.exp(-(k/.0092)**2)-KEEP_[i];d=d+o.reshape(sh).astype(d.dtype)
    return d
def lattice(s,q,rows):      # carved feathers in neat rows. rows: (where it starts, how far its tips reach, how broad each is), the first lies on top. Height 0..1, how near an edge, a number for each
    H=np.zeros(len(s));E=np.zeros(len(s));I=np.zeros(len(s))
    for r in range(len(rows)-1,-1,-1):
        a,z,w=rows[r];k=np.floor(q/w+.5*(r%2));x=(q/w+.5*(r%2)-k)*2-1;end=z-.62*w*np.abs(x)**2.2;on=(s>=a)&(s<end);t=np.clip((s-a)/(z-a),0,1);ed=np.minimum((1-np.abs(x))*w*.5,(end-s)*.8);h=(.30+.62*t)*np.sqrt(np.clip(ed/.012,.0,1))*(1-.22*np.exp(-(x/.09)**2));H=np.where(on,h,H);E=np.where(on,np.clip(ed/.016,0,1),E);I=np.where(on,np.modf(np.abs(np.sin(k*12.9898+r*78.233)*43758.5))[0],I)
    return H,E,I
def ranks(a,b,L,w,n=30):o=[];s_=a;return [(a+L*i,a+L*(i+1)+w*.45,w) for i in range(int((b-a)/L)+1)]
LEG_=np.array(S['leg']['hip']),np.array(S['leg']['foot']);BR=ranks(-.12,.72,.066,.074);LR=ranks(0,.55,.060,.052)
def scales(p):      # down his breast and back, and round each thigh
    p=np.asarray(p,float).reshape(-1,3);y=p[:,1];x=np.abs(p[:,0]);lz=np.interp(y,[.2,.48,.70],[-.015,.050,-.070]);leg=y<.635+.10*x;h1=lattice(1.33-y-.25*np.maximum(p[:,2]*-1,0)*0,np.arctan2(p[:,0],p[:,2]+.10)*.20,BR);h2=lattice(.66-y,np.arctan2(x-.112,p[:,2]-lz)*.085,LR);return tuple(np.where(leg,b,a) for a,b in zip(h1,h2))
bv,bf=mesh(body,(-.42,.10,-.62),(.42,1.52,.44),.0085,{1:9000,2:9500,3:19000}[STAR]);bw=bird.follow(bv,bf)
if STAR==3:      # every piece is stiff: it rides one place's weights whole
    k,i=CZ(bv);A=np.zeros((i.max()+1,bw.shape[1]));np.add.at(A,i,bw);bw=(A/np.maximum(A.sum(1,keepdims=True),1e-9))[i]
bN=normals(bv,bf)
if STAR==2:bv=bv+bN*(.0105*(scales(bv)[0]-.4)*smooth(bv[:,1],.24,.30)*smooth(-bv[:,1],-1.34,-1.24))[:,None];bN=normals(bv,bf)
now('body')
def seeds(V,F,N,size):p,f,b=sow(V,F,size,.44,5,7);n=n_(np.einsum('ij,ijk->ik',b,N[F[f]]));d=flow_body(p);d=n_(d-n*(d*n).sum(1,keepdims=True));return p,d,n,np.einsum('ij,ij->i',b,size[F[f]])
SB=seeds(bv,bf,bN,np.interp(bv[:,1],[.25,.5,.9,1.3],(.070,.088,.105,.085)))
def bodylook(p,n):
    c,h=basalt(p,1.,1. if STAR==1 else .35);H,I=(lambda r:(r[0],r[2]))(shingle(p,*SB) if STAR!=2 else scales(p));e=None
    legs=smooth(-p[:,1],-.50,-.30);k={1:.0,2:1.,3:.45}[STAR]*(1-.0*legs);worn=smooth(N1(p+9,3.,2),-.2,.8) if STAR==1 else 1.;k=k*worn;c=c*(1-k*.55*(1-H)+.16*k*(I-.5))[:,None];c=c+(EDGE-c)*(k*.42*smooth(H,.72,.98))[:,None];h=h+.0075*H*k
    if STAR==2:E_=scales(p)[1];c=c+(EDGE-c)*(.42*np.exp(-((E_-.55)/.30)**2)*smooth(p[:,1],.24,.30))[:,None]
    if STAR==3:
        q,i=CZ(p);g=np.exp(-(q/.0092)**2);hot=np.exp(-(q/.0050)**2);rim=np.exp(-((q-.014)/.007)**2);c=c*(1+.10*(np.modf(i*.618)[0]-.5))[:,None]+rim[:,None]*G_(150,84,22)*.35;e=fire(hot)*g[:,None]+G_(190,92,16)*(.09*rim)[:,None];c=c*(1-g[:,None])+fire(hot)*g[:,None]*.9;h=h*(1-g)-.004*g
    return c,h,e
m,i,uv=clay.coat(FG,'body',bv,bf,bw,bN,bodylook,n=1536,size=704 if STAR<3 else 832,bumps=640 if STAR==3 else 512,rough=.84 if STAR==3 else .56,cav=16,es=640);FG.put('silk|body',bv[m],i,uv,bw[m],None,bN[m]);now('body painted')
# ------------------------------------------------------------------ the head of a man, and of a king by the beard
GR=Graven() if STAR==3 else Graven(soft=.0022,lid=1.);at=J['head'];C0=np.array(HEADC);inv=lambda p:(np.asarray(p)-at)/HEADK+C0
hv,hf=carve(GR,(-.14,.52,-.17),(.14,.97,.22),.0028,{1:10500,2:11000,3:12000}[STAR]);HZ=Craze(hv,.105,8,.16) if STAR==3 else None;hN=normals(hv,hf);EC=[c for c,r in GR.eyes]
def headlook(p,n):
    c,h=basalt(p*1.6,1.,.55 if STAR==1 else .12);H,k=GR.look(p);deep={1:.70,2:1.,3:1.}[STAR];c=c*(1-k*deep*.58*(1-H))[:,None];c=c+(EDGE-c)*(k*.30*smooth(H,.6,1.)*deep)[:,None];c=c+(EDGE-c)*((.44-.24*CALM)*(1-k))[:,None];h=h*.5+.0030*H*k*deep;e=np.zeros_like(p)
    x=np.abs(p[:,0])-(EC[0][0]+.0015);y=p[:,1]-EC[0][1]+.0005;r=np.hypot(x/.0190,y/.0098);eye=smooth(-r,-1.,-.90)*(p[:,2]>.10);rim=np.exp(-((r-1.10)/.12)**2)*(p[:,2]>.10);c=c*(1-(.55-.37*CALM)*rim[:,None])
    brow=np.exp(-((y-.0225+.10*np.maximum(np.abs(x)-.008,0)-.0)/.0042)**4)*smooth(.034-np.abs(x-.001),0,.008)*(p[:,2]>.10);c=c*(1-(.34-.16*CALM)*(brow*(.6+.4*np.sin(x*900+y*300)))[:,None]);h=h+.0016*brow
    if STAR!=2:c=c+(EDGE*(.75 if STAR==3 else .92)-c)*eye[:,None]*(.8 if STAR==3 else .62)
    else:W=G_(255,250,236);c=c*(1-eye[:,None])+W*eye[:,None];e=e+W*(eye*.95)[:,None]
    if STAR==3:iris=np.hypot(x,y-.0008)/.0066;ring=smooth(-iris,-1.05,-.9)*eye;c=c*(1-.72*ring*(.55+.45*smooth(iris,.55,.8)))[:,None];h=h-.0008*ring;e=e+(HOT*.6+GOLD*.4)*(ring*(STAR==3))[:,None]      # a cut iris
    if STAR==3:q,i=HZ(p);on=smooth(-(p[:,2]-.05-.35*np.maximum(p[:,1]-.90,0)),-.02,.02)*.85+.15*(k>0);g=np.exp(-(q/.0034)**2)*np.maximum(on,.0);e=e+fire(np.exp(-(q/.0018)**2))*g[:,None];c=c*(1-g[:,None])+GOLD*g[:,None];h=h-.003*g
    return c,h,e if STAR>1 else None
m,i,uv=clay.coat(FG,'head',hv,hf,None,hN,headlook,n=1536,size=768 if STAR==3 else 704,bumps=640 if STAR==3 else 512,rough=.80 if STAR==3 else .52,cav=26 if STAR==3 else 15,es=256 if STAR==2 else 512);V=(hv-C0)*HEADK+at
w=np.zeros((len(V),len(B)));k=smooth(V[:,1]-at[1],-.16,-.02)*.9+.1;bd_=smooth(V[:,2],at[2]+.12,at[2]+.2);k=np.maximum(k,bd_);w[:,B.index('head')]=k;w[:,B.index('neck_1')]=1-k;FG.put('silk|head',V[m],i,uv,w[m],None,hN[m]);now('head')
# ------------------------------------------------------------------ his feet
fv,ff=mesh(bird.foot,(.0,-.01,-.26),(.48,.34,.38),.0056,4200);f0=np.array(S['leg']['foot'])
def pf(p,n,b,g):
    r=np.hypot(p[:,0]-f0[0],p[:,2]-f0[2]);sh=p[:,1]>.105;s=np.where(sh,p[:,1]/.027,r/.024);fr=np.abs(s%1-.5)*2;front=np.where(sh,smooth(n[:,2],-.2,.3),smooth(n[:,1],.0,.45));c,h=basalt(p,1.,.4);gr=smooth(fr,.70,1.)*front*(.55 if STAR==1 else 1.);c=c*(1-.5*gr)[:,None];c=c+(EDGE-c)*(.30*np.clip(b,0,1.5))[:,None]
    if STAR==3:c=c+G_(255,150,40)*(.55*gr*smooth(p[:,1],.02,.16))[:,None]
    return c,h+.0030*np.sqrt(np.clip(1-fr**2,0,1))*front,.8+0*fr,0*fr
V_,F_,U_=skin(FG,[(fv,ff,bird.footw(fv),0)],'leg',1024,448,384,pf);W_=FG.p['silk|leg'][0][4];mv,mf,_=mirror(V_,F_);FG.put('silk|leg',mv,mf,U_,swapw(bird,W_))
save(np.full((8,8,3),.9),tg+'claw-c.png');FG.tex['claw']=dict(c=tg+'claw-c.png',rough=.45,metal=0,size=8);claws(FG,bird,'hide|claw',ROCK*.62,1.05);now('feet')
# ------------------------------------------------------------------ feathers of stone
def stonesheet():
    n=1024;feathersheet(tg+'feather',n,31);from PIL import Image;a=np.asarray(Image.open(tg+'feather-c.png').convert('RGB'),float)/255;y,x=np.mgrid[0:n,0:n]/n;P=np.stack([x*4,y*2.2,0*x],-1);g=N2(P,3.,3);f=N4(P,26.,2);pit=smooth(N3(P,17.,2),1.35,1.9);v=.88+.09*g+.07*f-.38*pit;c=(a*.62+.34)*v[...,None];w=n//4;u=np.abs((x*n%w)/w*2-1);edge=smooth(u,.62,.98)*.5*(y>.25)+smooth(y,.86,1.)*.4;c=c*(1+.30*edge)[...,None];save(np.clip(c,0,1),tg+'feather-c.png');return u,y,P
u_,y_,P_=stonesheet();FG.tex['feather']=dict(c=tg+'feather-c.png',n=tg+'feather-n.png',rough=.82,metal=0,size=512,bumps=448,bump=1.)
if STAR==3:      # the same, with light let in along the breaks
    from PIL import Image;a=np.asarray(Image.open(tg+'feather-c.png').convert('RGB'),float)/255;n=1024;cell=np.floor(np.mgrid[0:n,0:n][1]/(n/4)).astype(int);wob=N1(P_,2.2,3);line=np.zeros((n,n))
    for k,ys in enumerate(((.17,.40,.60),(.34,.78),(.3,.7),(.5,))):      # breaks straight across each feather
        for q in ys:line=np.maximum(line,np.exp(-((y_-q-.035*wob-.05*(u_-.4))/.0125)**2)*(cell==k)*(1. if k<2 else .7))
    seam=np.exp(-((1-u_)/.14)**2)*smooth(-y_,-.62,-.30)*(cell<2);g=np.clip(np.maximum(line,seam),0,1);hot=smooth(g,.6,1.);e=(GOLD*(1-hot[...,None])+HOT*hot[...,None])*g[...,None];save(np.clip(a*(1-g[...,None])+e,0,1),tg+'ember-c.png');save(np.clip(e,0,1),tg+'ember-e.png');FG.tex['ember']=dict(c=tg+'ember-c.png',n=tg+'feather-n.png',e=tg+'ember-e.png',rough=.82,metal=0,size=640,bumps=512,bump=1.,es=512)
FM='hide|feather' if STAR<3 else 'silk|ember'
def slate(a,b):
    def f(kind,c,i):
        j=np.random.default_rng(int(700+i*7+abs(c)*31)).uniform(.84,1.14)
        def g(t,x):k=smooth(t,.2,.95)[:,None];return (a*(1-k)+b*k)*((.70+.34*smooth(t,0,.4))*j)[:,None]
        return g
    return f
pick=lambda great,cover:(lambda kind,c,i:great(kind,c,i) if kind=='great' else cover(kind,c,i))
BL={};bl=lambda name:(lambda kind:BL.setdefault(name,Blades()));R_=ROCK/.93;wc=slate(R_*.78,R_*1.02);cv=slate(R_*.95,R_*1.22)
def snapped(Q):      # one star: his left wing broke off in the ground, somewhere past the elbow
    c=Q['c'];return None if c>1.9 else 1. if c<.7 else .62-.18*((Q['i']*5)%3)/2
from scipy.interpolate import splprep,splev,RegularGridInterpolator as RGI
def within(C,q):      # even and odd crossings
    n=np.zeros(len(q),int);A,B=C,np.roll(C,-1,0)
    for a,b in zip(A,B):
        if a[1]!=b[1]:n+=((a[1]>q[:,1])!=(b[1]>q[:,1]))&(q[:,0]<(b[0]-a[0])*(q[:,1]-a[1])/(b[1]-a[1])+a[0])
    return n%2==1
def shutwing():      # one closed wing, carved whole, for one star and two
    pts=np.array(WING+[WING[0]],float);tk,_=splprep(pts.T,s=0,per=True);C_=np.array(splev(np.linspace(0,1,400),tk)).T;gz,gy=np.linspace(-.85,.35,241),np.linspace(.2,1.5,261);Z_,Y_=np.meshgrid(gz,gy,indexing='ij');q=np.c_[Z_.ravel(),Y_.ravel()];d=cKDTree(C_).query(q)[0];d=np.where(within(C_,q),-d,d).reshape(Z_.shape);D2=RGI((gz,gy),d,bounds_error=False,fill_value=.4);ax=(WB-WA)/np.linalg.norm(WB-WA);per=np.array([-ax[1],ax[0]])
    def sq(p):o=p[:,[2,1]]-WA;return o@ax,o@per
    xs=np.linspace(0,.42,85);B_=np.stack(np.meshgrid(xs,gy[::4],gz[::4],indexing='ij'),-1);ins=np.asarray(bird.body(B_.reshape(-1,3).astype(f4))).reshape(B_.shape[:-1])<0;X_=np.where(ins.any(0),xs[len(xs)-1-ins[::-1].argmax(0)],np.nan);bad=np.isnan(X_);ij=nd.distance_transform_edt(bad,return_distances=False,return_indices=True);X_=nd.gaussian_filter(np.where(bad,X_[tuple(ij)]*.72,X_),2.2);SIDE=RGI((gy[::4],gz[::4]),X_,bounds_error=False,fill_value=.1)
    def mid(p):s_=sq(p)[0];return np.maximum(SIDE(p[:,[1,2]]),np.interp(s_,[0,.3,.6,1.],[.17,.185,.150,.06]))+np.interp(s_,[-.05,.15,.5,1.05],[.034,.052,.058,.010])      # it lies along his side, and bends with it
    def f(p):
        sh=np.asarray(p).shape[:-1];p=np.asarray(p,float).reshape(-1,3);s_,q_=sq(p);r=.085;th=np.interp(s_,[-.05,.15,.5,1.05],[.074,.078,.054,.022]);d=np.hypot(np.maximum(D2(p[:,[2,1]])+r,0),(p[:,0]-mid(p))*r/th)-r
        if STAR==1:d=d+.010*np.maximum(N1(p+3,4.2,2)-.35,0)+.004*N2(p,7,2)
        return (d*np.minimum(1,th/r*1.35)).reshape(sh).astype(f4)
    v,fc=mesh(f,(.0,.32,-.72),(.42,1.36,.22),.0085,{1:5200,2:9000}[STAR]);n=normals(v,fc)
    WR=ranks(-.08,.36,.062,.072)+[(.40,.60,.064),(.50,.72,.060),(.58,.86,.056),(.70,1.10,.052)]
    def quills(p):s_,q_=sq(p);q_=q_*(1+.55*np.maximum(s_-.35,0));return lattice(s_,q_,WR)
    if STAR==2:v=v+n*(.0115*(quills(v)[0]-.4)*smooth(np.abs(n[:,0]),.15,.5))[:,None];n=normals(v,fc)
    def look(p,nr):
        c,h=basalt(p,1.,1. if STAR==1 else .2);s_,q_=sq(p);on=smooth(nr[:,0],.0,.4)
        if STAR==2:H,E,I=quills(p);c=c*(1-.55*(1-H)*on+.20*(I-.5)*on)[:,None];c=c+(EDGE-c)*(.50*np.exp(-((E-.55)/.30)**2)*on)[:,None];barb=np.sin(q_*1150+s_*420);h=h+(.0050*H+.0004*barb)*on
        else:      # worn: only the long grooves of the feathers are left, and the shoulder is chipped
            g=np.abs(np.modf(q_/.062+40+.12*N1(p,3.,2))[0]-.5)*2;g=smooth(g,.78,1.)*smooth(s_,.30,.55);c=c*(1-.45*g)[:,None];h=h-.0032*g;st=np.exp(-((s_-.34-.10*np.cos(q_*14))/.010)**2);c=c*(1-.30*st)[:,None];h=h-.002*st
        return c,h,None
    m,i,uv=clay.coat(FG,'wing',v,fc,None,n,look,n=1536,size=640 if STAR==1 else 704,bumps=512,rough=.56,cav=16)
    for sg,q in ((1,'L'),(-1,'R')):z=np.array([sg,1,1.]);FG.put('silk|wing',v[m]*z,i if sg>0 else i[:,::-1],uv,f'wing_{q}_1',None,n[m]*z)
if STAR<3:shutwing()
for m in (1,-1) if STAR==3 else ():
    wing(bird,m,pick(wc,cv),bl('f'),th=.020,seed=5+m,covers=(.52,.31),keep=snapped if STAR==1 and m==1 else None);armcoat(FG,bird,m,lambda p,t:R_*(.90+.30*t)[:,None],.105,mat=FM,under=R_*.75)
tail(bird,slate(R_*.80,R_*1.05),bl('f'),th=.020)
for a,b in BL.items():b.put(FG,FM)
part=(bv,bf,bw,bN)
if STAR<3:pass
elif STAR==2:plumage(FG,bird,part,lambda p:np.ones_like(p)*R_*1.12,shoulder=lambda p,u:np.ones_like(p)*R_*1.05,size=.86,shade=.78,skirt=.80,cover=1.05,seed=8,gap=.66)
else:
    plumage(FG,bird,(bv,bf,bw,bN),lambda p:np.ones_like(p)*R_*1.05,mat=FM,shoulder=lambda p,u:np.ones_like(p)*R_*1.05,sizes=lambda V:np.where((V[:,2]<-.16)&(V[:,1]>.55)&(V[:,1]<1.2),.115,0.),shade=.80,skirt=0,cover=1.05,seed=8,gap=.80)
now('feathers')
# ------------------------------------------------------------------ the scorpion's tail, joint by joint, and the bulb with the sting
SV=[];SF=[];SW=[];SQ=[];n0=0
for k,(P,r,b,e) in enumerate(TAILS):
    P=[np.array(p,float) for p in P];ends=P[1:]+[np.array(b,float)];gp=.012 if STAR<3 else .022
    for i in range(len(P)):
        a,z=P[i],ends[i];d=n_(z-a);L=np.linalg.norm(z-a);r0=r[i];r1=r[min(i+1,len(r)-1)];s_=n_(np.cross([0,0,1.],d)+np.array([1e-3,0,0]));s_=n_(np.array([1.,0,0])-d*d[0]);up=np.cross(s_,d)
        def seg(p,a=a,d=d,L=L,r0=r0,r1=r1,s_=s_,up=up):      # a barrel, flat-faced as the mason left it, wider at its far lip
            q=p-a.astype(f4);t=(q@d.astype(f4));x=q@s_.astype(f4);y=q@up.astype(f4);u=np.clip(t/L,0,1);R=np.interp(u,[0,.12,.45,.80,.94,1.],[.74*r0,.90*r0,1.0*r0,1.04*r1*.5+1.04*r0*.5,.98*r1,.80*r1]);an=np.arctan2(y,x);f=1/np.maximum(np.cos((an%(np.pi/3.5))-np.pi/7),.9);rr=np.hypot(x,y*1.06);return np.maximum((rr-R*f*.97)*.9,np.maximum(gp*.5-t,t-L+gp*.5))
        lo,hi=np.minimum(a,z)-r0*1.3,np.maximum(a,z)+r0*1.3;v,f=mesh(seg,lo,hi,.0058,430);SV.append(v);SF.append(f+n0);n0+=len(v);SW.append(FG.bone(f'sting_{k}_{i}',len(v)));t_=np.clip((v-a)@d/L,0,1);SQ.append(np.c_[t_,np.full(len(v),i),np.zeros(len(v))])
    b,e=np.array(b,float),np.array(e,float);d=n_(e-b);R=r[-1]*1.42;back=n_(b-P[-1]);C=[tuple(v) for v in curve([b-back*R*.2,b+back*R*.95+d*R*.45,b+back*R*1.05+d*R*1.5,e+back*R*.2],14)]
    bulb=lambda p:join(join(ell(p,b,(R*.98,R*1.02,R*1.12)),path(p,C,list(np.interp(np.linspace(0,1,14),[0,.35,.7,1],[R*.70,R*.46,R*.22,.004]))),.03),ell(p,b-back*R*.75,(R*.62,R*.62,R*.62)),.02)
    A=np.array(C+[tuple(b)]);v,f=mesh(bulb,A.min(0)-R*1.25,A.max(0)+R*1.25,.0055,1100);SV.append(v);SF.append(f+n0);n0+=len(v);SW.append(FG.bone(f'sting_{k}_{len(P)-1}',len(v)));SQ.append(np.c_[np.full(len(v),.5),np.full(len(v),20),np.linalg.norm(v-e,axis=1)])
V,F,W=np.vstack(SV),np.vstack(SF),np.vstack(SW);Q=np.vstack(SQ);TV=cKDTree(V);N=normals(V,F);TIPS=np.array([t[3] for t in TAILS],float)
def tailook(p,n):
    c,h=basalt(p,1.,.9 if STAR==1 else .35);j=TV.query(p)[1];t=Q[j,0];bul=Q[j,1]>19;lip=np.exp(-((t-.90)/.035)**2)*~bul;gr=np.exp(-((t-.80)/.028)**2)*~bul;c=c*(1-.45*gr)[:,None];c=c+(EDGE-c)*(.40*lip)[:,None];h=h+.004*lip-.004*gr;ed=np.minimum(cKDTree(TIPS).query(p)[0]/.16,1);c=c*(1-.45*(1-ed))[:,None] if STAR<3 else c;e=None
    if STAR==3:
        end=np.maximum(smooth(-t,-.10,-.0),smooth(t,.93,1.))*~bul;q,i=TZ(p);g=np.maximum(np.exp(-(q/.0062)**2)*.9,end);hot=np.exp(-(q/.003)**2)*.8+.2*end;e=fire(np.clip(hot,0,1))*g[:,None];tip=(1-ed)[:,None];e=e+G_(255,150,40)*tip*.8;c=c*(1-g[:,None])+fire(np.clip(hot,0,1))*g[:,None]*.9
    return c,h,e
TZ=Craze(V,.135,12,.16) if STAR==3 else None
m,i,uv=clay.coat(FG,'sting',V,F,W,N,tailook,n=1024,size=512,bumps=384,rough=.80 if STAR==3 else .54,cav=14,es=512);FG.put('silk|sting',V[m],i,uv,W[m],None,N[m])
for t_ in FG.tex.values():t_.setdefault('q',76);t_.setdefault('nq',76)      # stone hides a harder squeeze
if STAR==3:FG.tex['core']=dict(glow=[1.,.62,.16],rough=.9,metal=0)
if STAR==3:      # the light the joints hang on
    for k,(P,r,b,e) in enumerate(TAILS):
        C=curve(list(P)+[b],30);X,F2,U,N_=tube(C,np.full(30,.030),7);w=np.zeros((len(X),len(B)));g=np.array([J[f'sting_{k}_{i}'] for i in range(len(P))]);
        s=cKDTree(C).query(X)[1]/29*len(P);j=np.clip(s.astype(int),0,len(P)-1);w[np.arange(len(X)),[B.index(f'sting_{k}_{a}') for a in j]]=1;FG.put('silk|core',X,F2,None,w)
now('stings');footing(FG)
if STAR==3:settle(FG,12,.12,.42,skip=('silk|core',))
else:settle(FG,14,.16,.34)
FG.out();save_bones(FG,bird,star=STAR,tails=[len(t[0]) for t in TAILS]);now('done')
