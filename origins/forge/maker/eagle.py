# The Eagle of Baalshamin, from the lintel at Palmyra: python eagle.py STAR   (KEEP=1 keeps the carved solids)
# One star: worn limestone, one wing broken off. Two: whole, gilded beak, lightning in the claws. Three: the wings are the night sky.
import bpy,sys,os,time,pickle,copy;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from bird import *
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);rng=np.random.default_rng(90+STAR)
S=copy.deepcopy(EAGLE);S['wing']['scale']={1:.98,2:1.22,3:1.50}[STAR];S['wing'].update(arm=.46,root=.74) if STAR==3 else None
bird=Bird(S);J=bird.J;B=bird.B
if STAR==2:bird.add('bolt','hips',(0,.0,.02))
if STAR==3:
    bird.add('sky','root',(0,1.50,-.05))
    for i in range(4):bird.add(f'orb_{i+1}','sky',(0,1.50,-.05))
    for i in range(3):
        a=i*2.0944;c=np.array([1.12*np.cos(a),1.66+.15*(i-1),1.12*np.sin(a)-.05]);bird.add(f'kite_{i+1}','sky',(0,1.50,-.05));bird.add(f'kbody_{i+1}',f'kite_{i+1}',c);d=np.array([-np.sin(a),0,np.cos(a)]);s_=np.array([np.cos(a),0,np.sin(a)])
        for q,m in SIDES:bird.add(f'kwing_{i+1}{q}',f'kbody_{i+1}',c+s_*m*.02)
FG=Figure(f'g{STAR}',B,J);tg=FG.tag+'-';N1,N2,N3=Noise(3),Noise(11),Noise(23)
LIME={1:G_(186,167,138),2:G_(192,163,125),3:G_(194,171,139)}[STAR];DARK={1:G_(104,88,68),2:G_(118,84,54),3:G_(112,88,64)}[STAR];GOLD=G_(206,142,56);NIGHT=G_(12,20,52)
feathersheet(tg+'feather',1024,3+STAR);FG.tex['feather']=dict(c=tg+'feather-c.png',n=tg+'feather-n.png',rough={1:.92,2:.70,3:.66}[STAR],metal=0,size=1024 if STAR>1 else 768,bumps=512,bump={1:.8,2:1.,3:1.}[STAR])
def lime(p):      # the stone's own colour: beds of warmer and greyer lime, and rain stains
    b=N1(p,3.1)+.5*N2(p,8);c=LIME*(1+.10*b)[:,None];w=smooth(N2(p*[1,.45,1],4.5),.1,1.4)[:,None]*{1:.42,2:.16,3:.14}[STAR];c=c*(1-w)+DARK*1.05*w
    if STAR==1:g=smooth(N3(p,5.5)+.5*N1(p,14),.5,1.5)[:,None]*.45;c=c*(1-g)+G_(122,120,108)*g
    if STAR>1:g=smooth(-p[:,1],-.55,-.2)[:,None]*.30;c=c*(1-g)+DARK*g
    return c
def cracks(p):a=np.abs(N1(p,3.3)+.40*N2(p,8.5)+.10*N3(p,28));b=np.abs(N2(p+3.1,4.3)+.35*N3(p,11));return np.minimum(a,b*1.35)
# ------------------------------------------------------------------ carved parts
_c='/tmp/eagle-solids.pkl'
if os.environ.get('KEEP') and os.path.exists(_c):S_=pickle.load(open(_c,'rb'))
else:
    h=bird.L['head'][0];S_=dict(body=mesh(bird.body,(-.50,.10,-.60),(.50,1.62,.56),.010,11000),head=mesh(bird.headsolid,(-.24,h[1]-.24,h[2]-.27),(.24,h[1]+.26,h[2]+.31),.0055,6500),beak=mesh(bird.beak,(-.12,h[1]-.20,h[2]+.07),(.12,h[1]+.14,h[2]+.42),.0038,2600),lower=mesh(bird.lower,(-.10,h[1]-.12,h[2]+.07),(.10,h[1]+.04,h[2]+.38),.0045,700),foot=mesh(bird.foot,(.0,-.01,-.22),(.42,.36,.34),.0052,4200));pickle.dump(S_,open(_c,'wb'))
now('carved')
bv,bf=S_['body'];hv,hf=S_['head'];bw=bird.follow(bv,bf);hw=bird.follow(hv,hf,4,['neck_2','head']);hN=normals(hv,hf)
k=smooth(((hv-J['head'])@[0,1,.6])/S['head'],-.10,.0)[:,None];hw=hw*(1-k)+FG.bone('head',len(hv))*k
bN=normals(bv,bf)
def flow(p,n=None):      # which way his feathers lie: down the neck and breast, down the leg, back along the rump
    x,y,z=np.abs(p[:,0]),p[:,1],p[:,2];d=np.stack([p[:,0]*.35,np.full(len(p),-1.),-.10-.55*smooth(-z,-.02,.14)],1);l=smooth(-y,-.62,-.48)[:,None];d=d*(1-l)+np.array([0,-1.,-.12])*l;return d
def hflow(p):q=(p-J['head'])/S['head'];return np.stack([q[:,0]*2.2,.25-1.1*smooth(-q[:,2],-.10,.06),-1+.6*smooth(-q[:,2],-.02,.10)],1)
def seeds(V,F,N,size,fl,gap=.46):p,f,b=sow(V,F,size,gap,5,7);n=n_(np.einsum('ij,ijk->ik',b,N[F[f]]));d=fl(p);d=n_(d-n*(d*n).sum(1,keepdims=True));return p,d,n,np.einsum('ij,ij->i',b,size[F[f]])
hs=np.interp((hv[:,2]-J['head'][2])/S['head'],[-.12,.0,.09,.13],[.080,.060,.040,.028]);SH=seeds(hv,hf,hN,hs,hflow);bs=np.interp(bv[:,1],[.2,.5,.9,1.3],[.052,.066,.074,.092]);SB=seeds(bv,bf,bN,bs,flow)
ec,er,_=bird.eyes()
def stone(p,c,h,ro,k=1.):      # what weather does to a carving
    cr=cracks(p);l=np.exp(-(cr/.036)**2)*smooth(N1(p+5,1.7),-.8,.1)*k;pit=smooth(N3(p,32)-.9,0,.7)*k;c=c*(1-.70*l-.22*pit)[:,None];return c,h-.0075*l-.0016*pit+.0007*N3(p,60)*k,ro
def paint_body(p,n,b,g):
    H,E,I=shingle(p,*SB);q_=.40 if STAR==1 else 1.;c=lime(p)*((1-.36*q_)+.38*q_*H+.10*q_*(I-.5))[:,None]*(1+(.16 if STAR==1 else .10)*np.clip(b,-2,2))[:,None];h=.0085*H*(.55 if STAR==1 else 1);ro=.72+.10*(1-H)
    if STAR==1:c,h,ro=stone(p,c,h,ro+.15)
    return c,h,ro,0*ro
def paint_head(p,n,b,g):
    q=(p-J['head'])/S['head'];x,y,z=np.abs(q[:,0]),q[:,1],q[:,2];H,E,I=shingle(p,*SH);q_=.45 if STAR==1 else 1.;c=lime(p)*((1-.32*q_)+.34*q_*H+.10*q_*(I-.5))[:,None];h=.0046*H*(.7 if STAR==1 else 1);ro=.70+.1*(1-H);me=0*ro;bk=g>0
    e=np.linalg.norm(p*[1,1,1]*np.array([1,1,1.])-np.where(p[:,:1]>0,1,-1)*0-np.where(p[:,:1]>0,ec[0],ec[1]),axis=1);dark=np.exp(-(np.maximum(e-er*1.02,0)/(er*.42))**2);lore=np.exp(-((x-.045)/.03)**2-((y-.022)/.020)**2-((z-.12)/.04)**2)
    c=c*(1-(.30 if STAR==1 else .62)*np.maximum(dark,.7*lore))[:,None];c=c*(1+.12*np.clip(b,-1.5,2))[:,None]
    beak=c*0+{1:G_(146,126,98),2:GOLD*.98,3:G_(120,98,70)}[STAR];cere=smooth(-z,-.150,-.138)*bk;up=smooth(z,.17,.27);beak=beak*(1-.35*up*(STAR!=2))[:,None]*(1+.06*N1(p*[1,3,1],40)+.05*np.clip(b,-2,2))[:,None]
    if STAR==3:beak=beak*(1-up[:,None]*.55)+G_(54,44,38)*up[:,None]*.55
    beak=beak*(1-cere[:,None])+(G_(212,158,72) if STAR>1 else G_(158,138,108))*cere[:,None];gape=np.exp(-((y+.0165)/.006)**2)*(z<.235);beak=beak*(1-.55*gape)[:,None]
    c=np.where(bk[:,None],beak,c);h=np.where(bk,.0006*N1(p*[1,4,1],60)+.001*cere,h);ro=np.where(bk,{1:.85,2:.26,3:.38}[STAR],ro);me=np.where(bk&(STAR==2),.85,0.)
    if STAR==1:c,h,ro=stone(p,c,h,ro+.12,.8)
    if STAR==3:g_=smooth(-z,-.06,.04)*smooth(y,.03,.10)*.35;c=c*(1-g_[:,None])+G_(214,150,70)*(.6+.5*H)[:,None]*g_[:,None]
    return c,h,ro,me
def paint_foot(p,n,b,g):
    f=np.array(S['leg']['foot']);r=np.hypot(p[:,0]-f[0],p[:,2]-f[2]);sh=p[:,1]>.095;s=np.where(sh,p[:,1]/.021,r/.0185);fr=np.abs(s%1-.5)*2;front=np.where(sh,smooth(n[:,2],-.2,.3),smooth(n[:,1],.0,.45));bead=N1(p,75)
    c=({1:G_(140,122,96),2:G_(176,130,72),3:G_(158,122,80)}[STAR])*(1-.42*smooth(fr,.72,1.)*front+.06*bead+.08*N2(p,18)+.10*np.clip(b,-2,2))[:,None];h=.0030*np.sqrt(np.clip(1-fr**2,0,1))*front+.0010*bead*(1-front);ro=.55-.12*front
    if STAR==1:c,h,ro=stone(p,c,h,ro+.3,.7)
    return c,h,ro,0*ro
jw=bird.B.index('jaw');bird_parts=[(hv,hf,hw,0),(*S_['beak'],FG.bone('head',len(S_['beak'][0])),1),(*S_['lower'],FG.bone('jaw',len(S_['lower'][0])),2)]
skin(FG,[(bv,bf,bw,0)],'body',1024,1024,512,paint_body);skin(FG,bird_parts,'head',1024,640,448,paint_head)
fv,ff=S_['foot'];fwt=bird.footw(fv);V_,F_,U_=skin(FG,[(fv,ff,fwt,0)],'leg',1024,448,384,paint_foot);W_=FG.p['silk|leg'][0][4];mv,mf,_=mirror(V_,F_);FG.put('silk|leg',mv,mf,U_,swapw(bird,W_));now('painted')
save(np.clip(.85+.06*N1(np.stack(np.meshgrid(np.arange(64)/64,np.arange(64)/64,[0.]),-1)[:,:,0],9),0,1)[...,None]*np.ones(3),tg+'claw-c.png');FG.tex['claw']=dict(c=tg+'claw-c.png',rough={1:.9,2:.28,3:.30}[STAR],metal=0,size=64);claws(FG,bird,'hide|claw',{1:G_(128,112,90),2:G_(66,48,32),3:G_(48,38,32)}[STAR])
if STAR==1:save(np.ones((8,8,3)),tg+'eye-c.png');eyepaint(FG,G_(136,120,96),G_(110,96,78),.10)
else:eyepaint(FG,{2:G_(236,146,30),3:G_(196,140,66)}[STAR],glow=STAR==2)
eyeballs(FG,bird);brows(FG,bird,'hide|feather',LIME*.92)
# ------------------------------------------------------------------ his feathers
tone_=lambda p,t,lo=1.12:lime(p)*(lo*.72+(1.04-lo*.72)*smooth(t,.05,.80))[:,None]
def gilt(c,p,t):      # at three stars the light of the wings catches the feather ends of the nape and shoulders
    if STAR==3:k=smooth(-p[:,2],-.12,.10)*smooth(p[:,1],1.0,1.25)*smooth(t,.35,1.);return c*(1-.55*k[:,None])+G_(226,150,62)*.55*k[:,None]
    return c
front=lambda V:smooth(V[:,2],-.25,.0)
size=np.interp(bv[:,1],[.24,.33,.55,.80,1.0,1.18,1.36],[.050,.075,.105,.125,.125,.105,.075])*(bv[:,1]>.255)*(bv[:,1]<1.40);near=np.linalg.norm(bv-(J['tail_1']+[0,-.05,-.05]),axis=1);size[near<.07]=0;size*=bv[:,1]<.45      # the rest of him is carved and painted: laid feathers there leave holes when seen from behind
c=coat(bv,bf,bw,bN,size,flow(bv),lambda p,t:gilt(tone_(p,t),p,t),gap=.42,ratio=.62,puff=.035,tilt=.060,seed=2)
if STAR>1:FG.put('hide|feather',**c)
BL={}
def bl(name):return lambda kind:BL.setdefault(name+kind,Blades())
def stonecol(lo=.52,warm=0.):
    lo=max(lo,.66) if STAR==1 else lo+.06
    def f(kind,c,i):
        r=np.random.default_rng(int(1000+i*7+abs(c)*31));j=r.uniform(.88,1.10);b=LIME*(1-.10*warm)+DARK*.10*warm
        def g(t,x):
            v=(lo+(1.0-lo)*smooth(t,.0,.45))*(1-.12*np.abs(x)**2*(kind=='great'));tip=smooth(t,.80,1.)*(.10 if STAR>1 else -.10)
            o=b*(v*j*(1+tip))[:,None]
            if kind=='great':k=smooth(t,.45,1.)[:,None]*{1:.08,2:.30,3:.22}[STAR];o=o*(1-k)+DARK*1.15*k
            return o
        return g
    return f
tail(bird,stonecol(.5),bl('f'),th={1:.018,2:.012,3:.012}[STAR])
def arm(m,cutx=None):
    f,lo,hi=armsolid(bird);g=f if cutx is None else (lambda p:cut(np.maximum(f(p),((p-J['wing_L_1'].astype(f4))@bird.wframe(1)[:,0].astype(f4)-cutx-.012*N2(p,16).astype(f4)-.02*N1(p,7).astype(f4))),ell(p,(9,9,9),(1,1,1)),.01));v,F=mesh(g,lo,hi,.0085,2600);W=armw(bird,v)
    if m<0:v,F,_=mirror(v,F);W=swapw(bird,W)
    return v,F,W
def armcoat(m,color,size=.125,cutx=None,mat='hide|feather',night=None):
    v,F,W=arm(m,cutx);N=normals(v,F);R=bird.wframe(m);at=J['wing_L_1']*[m,1,1.];k=S['wing']['scale'];q=(v-at)@R/k;e=np.interp(q[:,0],[0,.27,.5,.8,1.],[-100,-96,-78,-40,-10]);d=np.cos(np.radians(e))[:,None]*R[:,0]+np.sin(np.radians(e))[:,None]*R[:,1];sz=np.interp(q[:,0],[-.05,.5,.8],[1.05,.9,.55])*size*k**.8
    if cutx is not None:face=N@R[:,0];sz=np.where((q[:,0]*k>cutx-.03)&(face>.35),0,sz)
    FG.put('silk|sky' if night else 'hide|feather',v,F,night(v) if night else np.full((len(v),2),(.12,.5)),W,(.8,.8,.8) if night else LIME*.70);c=coat(v,F,W,N,sz,d,color,gap=.44,ratio=.72,tilt=.065,puff=.05,seed=7+(m<0));M_=len(outline('small')[0])*3
    if night:      # only the leading edge and the shoulder are stone; the rest of the arm is sky as well
        r=((c['P'][::M_]-at)@R)/k;pl=bird.lay;ln=np.array([[-.1,0],[0,0],pl['E'],pl['W'],pl['T']]);o=np.argsort(ln[:,0]);day=(r[:,1]>np.interp(r[:,0],ln[o,0],ln[o,1])+.024)|(r[:,0]<.15);pick=np.repeat(day,M_)
        for on,mt in ((pick,mat),(~pick,'silk|sky')):
            ix=np.cumsum(on)-1;f_=c['F'][on[c['F'][:,0]]];C_=c['C'][on]
            if mt!=mat:C_=np.ones_like(C_)*np.repeat(.55+.45*np.linspace(0,1,M_//3),3).reshape(1,-1).repeat(on.sum()//M_,0).reshape(-1,1)
            FG.put(mt,c['P'][on],ix[f_],c['UV'][on] if mt==mat else night(c['P'][on]),c['W'][on],C_,c['N'][on])
    else:FG.put(mat,**c)
    return v,F,N,R
if STAR==1:
    wing(bird,1,stonecol(),bl('f'),th=.018,seed=1,keep=lambda Q:(.60 if (Q['kind'],Q['i'])==('P',3) else .72 if (Q['kind'],Q['i'])==('S',5) else 1));armcoat(1,lambda p,t:tone_(p,t))
    # the other wing: broken at the elbow, with a few feathers left on the stump
    X=S['wing']['E'][0]*S['wing']['scale']*.86
    def left(Q):
        if Q['L']==0:return 1 if Q['root'][0]<X*.92 and Q['kind']=='T' else None
        if Q['kind']=='P':return None
        if Q['kind']=='S':return None if Q['i']<6 else {6:.42,7:.66}[Q['i']]
        return {0:1,1:.80,2:1}.get(Q['i'],1) if Q['kind']=='T' and Q['root'][0]<X*1.05 else None
    wing(bird,-1,stonecol(),bl('f'),th=.018,seed=2,keep=left);v,F,N,R=armcoat(-1,lambda p,t:tone_(p,t),cutx=X)
elif STAR==2:
    for m in (1,-1):wing(bird,m,stonecol(.5,.5),bl('f'),th=.012,seed=3+m);armcoat(m,lambda p,t:tone_(p,t))
else:
    # ------------------------------------------------------------- the night sky: one picture for both wings, the sun on one side and the moon on the other
    FG.tex['under']=dict(FG.tex['feather'],rough=.8,size=64,bumps=64);k=S['wing']['scale'];n=1024;yy,xx=np.mgrid[0:n,0:n]/n
    def sky(seed,centre,moon):
        r=np.random.default_rng(seed);P=np.stack([xx,yy,0*xx+seed*.37],-1);a=N1(P,5.,5,.62);b=N2(P,4.1,5,.6);w=N3(P,11.,3);c=NIGHT*(.70+.40*a)[...,None];nb=smooth(a+.6*b+.35*w,.35,2.1)[...,None];c=c+G_(24,66,140)*nb*.46;nr=smooth(b-.4*a+.3*w,.6,1.9)[...,None];c=c+G_(150,62,72)*nr*.26
        d=np.hypot(xx-centre[0],yy-centre[1]);an=np.arctan2(yy-centre[1],xx-centre[0]);arm=np.exp(-((d-.20-.035*np.sin(an*2+d*14)-.03*w)/.055)**2)[...,None];c=c+(G_(150,96,70) if not moon else G_(60,110,170))*arm*.42*(.6+.5*smooth(a,-1,1)[...,None])
        glow=np.exp(-(d/.13)**1.6)[...,None];c=c+(G_(255,160,50) if not moon else G_(90,150,200))*glow*(.75 if not moon else .30);L=np.zeros((n,n))
        for _ in range(2600):
            x,y=r.integers(2,n-2,2);v=r.random()**4;L[y,x]+=.35+1.5*v
        s=L*1.6+nd.gaussian_filter(L,.8)*3.2;tint=1+.25*np.stack([w,0*w,-w],-1)
        for _ in range(44):
            x,y=r.integers(20,n-20,2);R=r.integers(7,19);col=[G_(255,232,190),G_(200,226,255),G_(255,196,120)][r.integers(3)]
            for dx,dy in ((1,0),(0,1)):
                q=np.arange(-R,R+1);f=(1-np.abs(q)/R)**2;Y=np.clip(y+dy*q,0,n-1);X=np.clip(x+dx*q,0,n-1);c[Y,X]+=f[:,None]*col*1.1
                for o in (-1,1):c[np.clip(Y+o*dx,0,n-1),np.clip(X+o*dy,0,n-1)]+=(f**2)[:,None]*col*.45
        return np.clip(c+s[...,None]*tint*.8,0,1)
    lo,hi=np.array([-.10,-.86])*k,np.array([1.60,.36])*k;img=np.zeros((n,2*n,3));SUN=np.array([.62,-.24])*k;MOON=np.array([.66,-.22])*k;uv_=lambda q:(q-lo)/(hi-lo)*[1,-1]+[0,1]
    img[:,:n]=sky(5,uv_(SUN),False);img[:,n:]=sky(8,uv_(MOON),True);save(img,tg+'sky-c.png');FG.tex['sky']=dict(c=tg+'sky-c.png',e=tg+'sky-c.png',n=None,rough=.42,metal=0,size=1024,q=90);FG.tex['sky'].pop('n')
    def dusk(kind,c,i):      # feather edges stay readable against the stars: darker at the root of each, a cold light on its end
        j=np.random.default_rng(i+int(abs(c)*40)).uniform(.88,1.05)
        def g(t,x):v=(.45+.55*smooth(t,.0,.4))*(1-.35*np.abs(x)**3)*j;return np.ones((len(t),3))*v[:,None]
        return g
    for m in (1,-1):
        R=bird.wframe(m);at=J['wing_L_1']*[m,1,1.];BL.clear() if False else None;nm='sky'+('L' if m>0 else 'R');wing(bird,m,dusk,bl(nm),th=.012,seed=3+m,covers=(.46,.27))
        def uv(P,R=R,at=at,m=m):q=uv_(((P-at)@R)[:,:2]);q=np.clip(q,.004,.996);return np.c_[q[:,0]*.5+(0 if m>0 else .5),q[:,1]]
        for kd in ('great','covert'):
            if nm+kd in BL:BL.pop(nm+kd).put(FG,'silk|sky',uv)
        def edge(p,t,m=m):      # stone feathers along the arm, going over into gold where the sky begins
            c=tone_(p,t);g=smooth(t,.5,1.)[:,None]*.38;return c*(1-g)+G_(226,160,84)*g
        armcoat(m,edge,.060,night=uv)
    now('sky')
    def ball(c,r,bone_,mat,tone,n_=420,sq=(1,1,1)):
        v,q=boss(r,n_,1.);v=v*sq;u=np.c_[np.arctan2(v[:,0],v[:,2])/6.283+.5,.5-np.arcsin(np.clip(v[:,1]/r,-1,1))/np.pi];FG.put(mat,v+c,orient(v,q),u,bone_,tone)
    n=256;yy,xx=np.mgrid[0:n,0:2*n]/n;P=np.stack([np.sin(xx*np.pi)*np.sin(yy*np.pi),np.cos(yy*np.pi),np.cos(xx*np.pi)*np.sin(yy*np.pi)],-1);a=N1(P,2.4,4);b=N3(P,6.,3);sun=np.stack([1.0+0*a,.66+.13*a+.05*b,.18+.10*a],-1);save(np.clip(sun,0,1),tg+'sun-c.png');FG.tex['sun']=dict(c=tg+'sun-c.png',e=tg+'sun-c.png',rough=1,metal=0,size=256)
    band=np.sin(P[...,1]*22+.9*a);w_=np.stack([.70+.10*band+.08*a,.60+.09*band+.07*a,.46+.07*band+.05*a],-1);save(np.clip(w_,0,1),tg+'world-c.png');FG.tex['world']=dict(c=tg+'world-c.png',rough=.8,metal=0,size=256,lift=.22)
    save(np.ones((8,8,3)),tg+'light-c.png');FG.tex['moon']=dict(rough=.6,metal=0,glow=[.06,.08,.10]);FG.tex['gold']=dict(rough=.4,metal=0,glow=[.95,.50,.10])
    for m,at2,kind in ((1,SUN,'sun'),(-1,MOON,'moon')):
        R=bird.wframe(m);q='L' if m>0 else 'R';W=fanw(bird,q,1.9,B)(np.array([.45]))[0];c=J['wing_L_1']*[m,1,1.]+R@np.array([*at2,0.])
        for s_ in (1,-1):      # it stands out of the wing on both faces
            C=c+R[:,2]*s_*.020
            if kind=='sun':
                ball(C,.105*k,W[None],'silk|sun',(1,1,1),500,(1,1,1))
                for i in range(14):
                    a_=i/14*2*np.pi;d=np.cos(a_)*R[:,0]+np.sin(a_)*R[:,1];sd=np.cross(d,R[:,2]);l=(.075 if i%2 else .115)*k;p=np.array([C+d*.108*k+sd*.020*k,C+d*.108*k-sd*.020*k,C+d*(.112*k+l),C+d*.12*k+R[:,2]*s_*.016*k]);f=np.array([[0,3,2],[3,1,2],[0,1,3],[0,2,1]]);FG.put('silk|gold',p,orient(p,f),None,W[None],(1,1,1))
            else:      # a thick crescent
                t=np.linspace(-1,1,23);A=t*2.05+np.pi;pt=C+np.cos(A)[:,None]*R[:,0]*.088*k+np.sin(A)[:,None]*R[:,1]*.088*k;P_,F_,U_,N_=tube(pt,.036*k*np.sqrt(np.clip(1-t**2,0,1))+.001,10,None,1.);FG.put('silk|moon',P_,F_,U_,W[None],G_(150,176,196),N_)
    FG.tex['sun']['size']=256
    for i,(R_,h_,r,tone,th_) in enumerate(((.98,.10,.088,(1.15,.92,.66),.3),(1.10,-.22,.070,(1.0,.62,.44),2.2),(1.04,.34,.058,(.72,.98,1.1),3.9),(1.16,-.02,.048,(.9,.9,.95),5.2))):
        c=J['sky']+[R_*np.cos(th_),h_,R_*np.sin(th_)];ball(c,r,f'orb_{i+1}','silk|world',np.array(tone),260)
        if i==0:
            A=np.linspace(0,2*np.pi,33);ax=n_(np.array([.35,1,.15]));u_=n_(np.cross(ax,[0,0,1.]));v_=np.cross(ax,u_);P_=np.vstack([c+(np.cos(A)[:,None]*u_+np.sin(A)[:,None]*v_)*q for q in (r*1.40,r*2.05)]);F_=np.array([z for j in range(32) for z in ((j,j+1,33+j),(j+1,34+j,33+j))]);
            for s_ in (1,-1):FG.put('silk|world',P_+ax*s_*.002,F_ if s_>0 else F_[:,::-1],np.c_[np.tile(A/6.283,2),np.repeat([.4,.6],33)],'orb_1',(1.1,.86,.58))
    # three small eagles, as on the lintel
    for i in range(3):
        c=J[f'kbody_{i+1}'];a=i*2.0944;d=np.array([-np.sin(a),0,np.cos(a)]);out=np.array([np.cos(a),0,np.sin(a)]);up=np.array([0,1.,0]);t=np.linspace(0,1,12);P_,F_,U_,N_=tube(c+d*(.115-.26*t)[:,None]+up*(.010*np.sin(t*3))[:,None],np.interp(t,[0,.10,.2,.35,.55,.8,1],[.003,.018,.024,.034,.038,.022,.006]),9);FG.put('hide|feather',P_,F_,np.c_[U_[:,0]*.2+.02,U_[:,1]],f'kbody_{i+1}',LIME*.80,N_)
        Bk=BL.setdefault('kgreat',Blades())
        for j in (-1,0,1):Bk.add(c-d*.10,n_(-d+out*j*.32),up,.14,.07,'covert',lambda q_,i=i:np.repeat(FG.bone(f'kbody_{i+1}',1),len(q_),0),stonecol()('covert',0,j+5),1,both=True,cols=3,th=.004)
        for q,m in SIDES:
            wb=lambda q_,i=i,q=q:np.repeat(FG.bone(f'kwing_{i+1}{q}',1),len(q_),0)
            for j in range(7):
                u=j/6;root=c+out*m*(.02+.17*u)+d*(.045*np.sin(u*2.2)+.01)+up*.012;an=np.radians(-95+88*u**1.4);Bk.add(root,out*m*np.cos(an)+d*np.sin(an),up,.115+.090*u,.074,'covert',wb,stonecol()('great',u,j),0,both=True,cols=3,th=.004,flip=m)
            P_,F_,U_,N_=tube(np.array([c+out*m*x+d*(.045*np.sin(x*11)+.012)+up*.012 for x in np.linspace(.0,.20,7)]),np.linspace(.018,.006,7),7);FG.put('hide|feather',P_,F_,np.c_[U_[:,0]*.2+.02,U_[:,1]],f'kwing_{i+1}{q}',LIME*.9,N_)
if STAR==2:      # a bolt of lightning, held crosswise in both feet
    FG.tex['bolt']=dict(rough=.5,metal=0,glow=[1.,.50,.06]);FG.tex['core']=dict(rough=.5,metal=0,glow=[1.,.93,.62]);r=np.random.default_rng(12);c=np.array(S['leg']['foot'])*[0,1,1]+[0,-.030,.045]
    def jag(a,b,w0,w1,n,amp,depth=0):
        a,b=np.array(a,float),np.array(b,float);t=np.linspace(0,1,n);d=n_(b-a);u=n_(np.cross(d,[0,0,1.]));v=np.cross(d,u);z=r.uniform(.5,1,n)*np.where(np.arange(n)%2,1,-1)*amp;z[0]=z[-1]=0;P=a+(b-a)*t[:,None]+u*z[:,None]+v*(r.normal(size=n)*amp*.45)[:,None];q=np.linspace(0,n-1,(n-1)*3+1);C=np.stack([np.interp(q,np.arange(n),P[:,i]) for i in range(3)],1);w=w0+(w1-w0)*np.linspace(0,1,len(C))**.8
        for mat,k_,tone in (('silk|bolt',1.,(1,.46,.08)),('silk|core',.55,(1,.95,.7))):
            for s_ in ((1.,) if mat=='silk|bolt' else (1.18,)):P_,F_,U_,N_=tube(C+([0,.0,w0*.62] if mat=='silk|core' else 0),w*(k_*1.25 if mat=='silk|bolt' else .42),6);FG.put(mat,P_,F_,U_,'bolt',tone,N_)
        if depth:
            for i in range(2,n-1,1):
                if r.random()<.62:e=P[i];l=np.linalg.norm(b-a)*r.uniform(.22,.40);dd=n_(d*r.uniform(.5,1)+u*r.choice([-1,1])*r.uniform(.6,1.)+v*r.normal()*.4);jag(e,e+dd*l,w[min(len(w)-1,i*3)]*.55,.0015,5,amp*.55,depth-1)
    jag(c+[0,0,0],c+[.86,.24,.10],.040,.004,9,.060,2);jag(c+[0,0,0],c+[-.86,-.0,.12],.040,.004,9,.060,2)
for n_a,b in BL.items():b.put(FG,'hide|feather')
now('feathered');footing(FG);FG.out();save_bones(FG,bird,star=STAR);now('done')
