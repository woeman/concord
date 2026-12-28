# The Lion of Al-Lat, who stood three and a half metres tall at her temple gate in Palmyra: python allat.py STAR   (KEEP=1 keeps the carved solids, QUICK=1 leaves out the soft shading)
# One star: cracked limestone with pieces gone. Two: put together again with seams of gold. Three: his mane stands out like the sun, and the temple stands with him.
import bpy,sys,os,time,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from beast import *;from beast import _o
from gear import *
import gazelle
STAR=int(sys.argv[1]);T0=time.time();P=Beast();rng=np.random.default_rng(70+STAR);J0={k:v.copy() for k,v in P.J.items()};now=lambda s:print(s,round(time.time()-T0),flush=True)
N1,N2,N3=Noise(4),Noise(12),Noise(27);GOLD=G_(206,142,58)
# ------------------------------------------------------------------ taller before than behind: his forelegs are pillars, set wide enough for her to lie between
def grow(p):
    p=np.asarray(p,float);x,y,z=p[...,0],p[...,1],p[...,2];f=smooth(z,-.45,.30);low=1-smooth(y,.55,1.0);return np.stack([x*(1.04+.14*f)+np.sign(x)*(.120*f+.02)*smooth(np.abs(x),.04,.14)*low,y*(1+.25*f),z],-1)
H0=np.array([0,1.23,.68]);H1=grow(H0);HS=1.20;hgrow=lambda p:H1+(np.asarray(p,float)-H0)*HS
_f=follow      # weights are found on the body as it was carved, then body and bones grow together
# ------------------------------------------------------------------ carved
rough_=lambda p:.016*np.sin(p[...,0]*31+p[...,1]*17)+.014*np.sin(p[...,1]*43-p[...,2]*29)+.008*np.sin(p[...,2]*71+p[...,0]*53)
BITES=[((.17,1.05,-.44),.125),((-.20,.93,.02),.075),((.255,.60,-.58),.060),((-.20,.52,.42),.050)]
def gone(p):      # what is missing at one star: below zero inside a bite. One long split runs behind the shoulder
    d=np.min([np.linalg.norm(p-np.array(c,f4),axis=-1)-r for c,r in BITES],0);s=path(p,[(.30,.40,.10),(.27,.66,.05),(.25,.86,.13),(.12,1.06,.06)],[.006,.018,.026,.022]);return np.minimum(d+rough_(p),s+rough_(p)*.6)
EARGONE=lambda p:np.linalg.norm((p-np.array((-.215,1.415,.66),f4))/np.array((1,1,1.2),f4),axis=-1)-.115+rough_(p)*.8
bodyS=(lambda p:cut(body(p)-.010,gone(p),.006)) if STAR==1 else (lambda p:body(p)-.010)
headS=(lambda p:cut(head(p),EARGONE(p),.006)) if STAR==1 else head
_c=f'allat-solid{1 if STAR==1 else 2}.pkl'
if os.environ.get('KEEP') and os.path.exists(_c):S_=pickle.load(open(_c,'rb'))
else:
    from concurrent.futures import ProcessPoolExecutor;import multiprocessing as mp
    BOX=dict(body=(bodyS,(-.5,-.02,-1.05),(.5,1.42,1.0),.0088,19000),head=(headS,(-.34,.96,.42),(.34,1.62,1.20),.0055,12000),jaw=(jaw,(-.2,.90,.6),(.2,1.22,1.16),.0055,2600),tail=(tail,(-.08,.25,-1.45),(.08,1.02,-.66),.007,1200))
    def carve(k):return k,mesh(*BOX[k])
    with ProcessPoolExecutor(4,mp_context=mp.get_context('fork')) as ex:S_=dict(ex.map(carve,BOX));pickle.dump(S_,open(_c,'wb'))
(b0,bf),(h0,hf),(j0,jf),(t0,tf)=[S_[k] for k in ('body','head','jaw','tail')]
if STAR==1:k=t0[:,1]>.50+.03*np.sin(t0[:,0]*90);tf=tf[k[tf].all(1)]      # the end of the tail is lost too
bw=follow(P,b0,bf);tw=tailw(P,t0);bv,hv,jv,tv=grow(b0),hgrow(h0),hgrow(j0),grow(t0)
for n in P.J:P.J[n]=hgrow(P.J[n]) if n in ('head','jaw') else grow(P.J[n])
J=P.J;AT={1:(0,0,.60),2:(0,0,.60),3:(0,0,.60)}[STAR];FG=Figure(f'a{STAR}',P.B,P.J)
gazelle.build(FG,P,AT,STAR)
if STAR==3:[P.add(f'col_{S}','root',(m*.70,0,.06)) for S,m in (('L',1),('R',-1))]
for k,l in FG.p.items():FG.p[k]=[(X,F,N,U,np.pad(W,((0,0),(0,len(P.B)-W.shape[1]))),C) for X,F,N,U,W,C in l]
bw,tw=[np.pad(w,((0,0),(0,len(P.B)-w.shape[1]))) for w in (bw,tw)]
SM=Smith(FG,P.B);stuffs(FG.tex,seed=8,tarnish=.2,tag=FG.tag+'-');FG.tex['stone'].update(rough={1:.95,2:.78,3:.70}[STAR]);now('carved')
# ------------------------------------------------------------------ limestone: cream and honey, stained where the rain ran, dark where it broke
LIME={1:np.array([.850,.725,.560]),2:np.array([.860,.715,.515]),3:np.array([.890,.735,.510])}[STAR];HONEY=np.array([.76,.57,.35]);SOOT=np.array([.27,.23,.19])
def lime(p,k=1.):
    p=np.asarray(p,float);a=N1(p,2.4)+.4*N2(p,7);c=LIME*(1+.11*N2(p,5)[...,None]+.055*N3(p,22)[...,None]);w=(.42*smooth(a,-.2,1.3))[...,None];c=c*(1-w)+HONEY*w;s=smooth(N1(p*[1.6,.45,1.6],4.3),.55,1.5)[...,None]*{1:.40,2:.22,3:.16}[STAR];c=c*(1-s)+SOOT*s
    pit=smooth(N3(p,64),1.45,2.0)[...,None];return np.clip(c*(1-.22*pit)*k,0,1)
_r=np.random.default_rng(3);SEED=_r.uniform([-.6,-.1,-1.5],[.6,1.75,1.3],(int(1.2*1.85*2.8/{1:.23,2:.21,3:.20}[STAR]**3),3));ST_=cKDTree(SEED)
def seam(p):      # how far to the nearest break between two pieces, in metres. The breaks wander, and some are closed
    q=p+.030*np.stack([N1(p,6),N2(p,6),N3(p,6)],-1)+.009*np.stack([N2(p,19),N3(p,19),N1(p,19)],-1);d,i=ST_.query(q,k=2,workers=4);a,b=SEED[i[:,0]],SEED[i[:,1]];return np.abs(((q-(a+b)/2)*n_(b-a)).sum(1)),smooth(N1(p+5.,2.1)+.45*N3(p,4),-.25,.45)
def paint(parts,name,n,size,bumps):
    V=np.vstack([v for v,f,w,o in parts]);O=np.vstack([o for v,f,w,o in parts]);k=np.r_[0,np.cumsum([len(v) for v,f,w,o in parts])];F=np.vstack([f+a for (v,f,w,o),a in zip(parts,k)]);W=np.vstack([w for v,f,w,o in parts]);N=normals(V,F);m,i,uv=unwrap(V,F,n);Q,ok=spread(raster(uv,i,np.c_[V[m],N[m],O[m]].astype('f4'),n));p=Q[...,:3].reshape(-1,3).astype(float);nr=n_(Q[...,3:6].reshape(-1,3));o=Q[...,6:9].reshape(-1,3).astype(float)
    c=lime(p);h=.0016*N3(p,55)+.0012*N2(p,110)-.0030*smooth(N3(p,64),1.4,2.0);e=np.zeros(len(p));d,op=seam(p);hd=np.linalg.norm((p-H1-[0,-.03,.26])/[.27,.31,.38],axis=1) if name=='head' else np.full(len(p),2.);op=op*(.10+.90*smooth(hd,.80,1.25))
    c=c*(.70+.30*smooth(p[:,1],.0,.34))[:,None]*(.90+.14*np.clip(nr[:,1:2],-.6,1))
    if STAR==1:
        w=.0032+.0044*smooth(N2(p,3.),-.4,1.2);g=(1-smooth(d,w*.6,w*1.6))*op;c=c*(1-.80*g)[:,None];h=h*(1.7 if name=='body' else 1.0)-.014*g;c=c*(1-.22*(1-smooth(d,w,w*5))*op)[:,None]
        b=(EARGONE if name=='head' else gone)(o.astype(f4));raw=(1-smooth(np.abs(b),.010,.024))[:,None];c=c*(1-raw)+np.array([.225,.185,.150])*(1+.28*N3(p,34)+.18*N2(p,80))[:,None]*raw;h=h+.0060*raw[:,0]*(N2(p,40)+.6*N3(p,75))
    else:
        w=.0028+.0036*smooth(N2(p,3.),-.4,1.2);g=(1-smooth(d,w*.7,w*1.35))*op;sh=(1-smooth(d,w*1.2,w*3.6))*op*(1-g);c=c*(1-.42*sh)[:,None];h=h*.55-.007*sh+.0035*g;c=c*(1-g[:,None])+(np.array([.86,.56,.18]) if STAR==2 else np.array([.98,.66,.24]))*g[:,None];e=g+.10*(1-smooth(d,w,w*7))*op
    if name=='head':
        q=(o-H0)/HK;x,y,z=np.abs(q[:,0]),q[:,1],q[:,2];re=np.hypot((x-.060-.15*(y-.055))/1.75,y-.055-.22*(x-.060));ey=np.exp(-((re-.0135)/.0050)**2)*(z>.10);ns=smooth(1-np.linalg.norm(np.c_[x/.040,(y+.004)/.024,(z-.292)/.030],axis=1),-.05,.10);lip=np.exp(-((y+.082)/.007)**2)*(z>.12)*(x<.085);wh=np.exp(-((((y+.034+.012*np.sin(x*60))*95)%1-.5)/.20)**2)*np.exp(-((((x+z)*85)%1-.5)/.22)**2)*(x>.022)*(x<.075)*(y<-.030)*(y>-.068)*(z>.2)
        dk=np.clip(.62*ey+.40*ns+.62*lip+.50*wh,0,.9)[:,None];c=c*(1-dk)+np.array([.25,.17,.11])*dk
    nm=height_normal(h.reshape(n,n),Q[...,:3],{1:1.,2:.8,3:.8}[STAR]);cv=nd.gaussian_filter(h.reshape(n,n),6)-h.reshape(n,n);c=c.reshape(n,n,3)*(1-np.clip(cv*{1:34,2:46,3:46}[STAR],-.12,.34))[...,None];f=f'{FG.tag}-{name}';save(c,f+'-c.png');save(nm,f+'-n.png');t=dict(c=f+'-c.png',n=f+'-n.png',rough={1:.94,2:.70,3:.62}[STAR],metal=0,size=size,bumps=bumps,q=88)
    if STAR==3:e=nd.gaussian_filter(e.reshape(n,n),1.);save(np.stack([e*1.,e*(.38+.30*e),e*(.05+.16*e)],-1),f+'-e.png');t['e']=f+'-e.png'
    FG.tex[name]=t;FG.put('hide|'+name,V[m],i,uv,W[m],np.ones(3),N[m]);now('painted '+name)
one=lambda b,v:FG.bone(b,len(v))
paint([(bv,bf,bw,b0),(tv,tf,tw,t0)],'body',2048,1024 if STAR<3 else 896,768 if STAR<3 else 640);paint([(hv,hf,one('head',hv),h0),(jv,jf,one('jaw',jv),j0)],'head',1024,640 if STAR<3 else 576,512)
ST='hide|stone';FG.tex['eye']=dict(rough=.25,metal=0,**({1:{},2:dict(glow=[.09,.05,.01]),3:dict(glow=[.20,.10,.02])}[STAR]));ec,er=eyes(P)
for c in ec:
    b,bq=boss(er*HS,300,1.);z=(b/(er*HS))@n_(np.array([np.sign(c[0])*.34,-.02,1.]))
    FG.put('silk|eye',b+hgrow(c),bq,None,'head',LIME*np.where(z>.955,.45,np.where(z>.80,.80,1.))[:,None] if STAR==1 else np.where((z>.965)[:,None],G_(28,14,8),np.where((z>.74)[:,None],G_(226,156,52),G_(150,118,84))))
for a,b,r,n in teeth():a,b=hgrow(a),hgrow(b);X,F,U,N=tube(bez([a,(a+b)/2+[0,0,.004],a+(b-a)*.72],6),HS*r*.8*np.array([1,.96,.85,.65,.38,.05]),7);FG.put(ST,X,F,U,n,LIME*1.25,N)
X,F,U,N=tube(bez([hgrow(q) for q in tongue()],8),HS*HK*np.array([.030,.032,.033,.033,.031,.027,.02,.006]),10,flat=.36,u0=np.array([1.,0,0]));FG.put(ST,X,F,U,'jaw',LIME*[.80,.60,.50],N)
for S,m in (('L',1),('R',-1)):
    for leg,c,s_ in (('fore',(.175,.034,.455),1.34),('hind',(.165,.032,-.625),1.18)):
        for i,o in enumerate((-.051,-.018,.018,.051)):
            z=c[2]+(.062-.016*abs(i-1.5)+.050)*s_;a=grow(np.array([m*(c[0]+o*1.05*s_),.038,z]));X,F,U,N=tube(bez([a,a+[0,.008,.030],a+[0,-.032,.046]],6),np.array([.0125,.0120,.0100,.007,.004,.0006])*s_,7);FG.put('metal|metal' if STAR>1 else ST,X,F,U,f'{leg}_{S}_4',GOLD if STAR>1 else LIME*.55,N)
# ------------------------------------------------------------------ the mane
def tress(n=384):      # grooves a chisel drew down every lock; the same again with fire in some of them, for three stars
    y,x=np.mgrid[0:n,0:n]/n;w=2*np.pi;r=np.random.default_rng(9);h=np.zeros((n,n))
    for i in range(16):f=int(r.integers(2,12));h+=np.sin(w*(f*x+.16*np.sin(w*(y*r.integers(1,3)+r.random()))*(1+f*.12))+r.random()*w)/f**.35
    h=np.tanh(h*.6);s=nd.gaussian_filter(r.normal(size=(n,n)),1.3,mode='wrap');s/=s.std();b=nd.gaussian_filter(r.normal(size=(n,n)),(9,3),mode='wrap');b/=b.std();ch=smooth(b,1.1,1.7)*{1:1.1,2:.6,3:.4}[STAR];g=h-.55*ch+.10*s;lo=smooth(-g,.10,1.1);v=np.abs((x+.10*np.sin(w*y*2+1.)+.05*np.sin(w*y*5)+.5)%1-.5);v=(1-smooth(v,.020,.055))*smooth(np.sin(w*y+.6)+.5*np.sin(w*y*3),-.5,.4)
    lo_=lo*{1:.72,2:.62,3:1.}[STAR];base=np.stack([1.08-.50*lo_-.10*ch+.03*s,1.06-.54*lo_-.10*ch+.03*s,1.03-.58*lo_-.08*ch+.03*s],-1);gx=(np.roll(g,-1,1)-np.roll(g,1,1))*2.6;gy=(np.roll(g,-1,0)-np.roll(g,1,0))*2.6;f=FG.tag+'-mane';save(np.clip(base,0,1),f+'-c.png');save(n_(np.stack([-gx,gy,np.ones_like(g)],-1))*.5+.5,f+'-n.png');FG.tex['mane']=dict(c=f+'-c.png',n=f+'-n.png',rough={1:.95,2:.80,3:.70}[STAR],metal=0,size=384,bumps=384)
    if STAR==3:v=nd.gaussian_filter(v,1.4,mode='wrap');save(np.stack([v,v*(.36+.30*v),v*(.05+.14*v)],-1),f+'-e.png');FG.tex['fire']=dict(FG.tex['mane'],e=f+'-e.png')
tress();allv=np.vstack([bv,hv]);all0=np.vstack([b0,h0]);allf=np.vstack([bf,hf+len(bv)]);tree=bvh(allv,allf);AN=normals(allv,allf);AW=np.vstack([bw,one('head',hv)]);TONE={1:np.array([.900,.745,.540]),2:np.array([.910,.720,.480]),3:np.array([.720,.500,.190])}[STAR]
def lock(p,nor,flow,L,w,W,seed,rows=11,sides=8,thick=.62,lift=.3,fall=.4,turn=0.,wave=.05,mat='hide|mane',tone=1.,free=False):
    """one carved lock. turn: how far its end winds round itself (degrees); wave: how it snakes; free: it stands off him like a flame and is not pressed to his side"""
    r=np.random.default_rng(seed);nn=nor.copy();d=n_(flow+nor*lift);q=p-nor*.015;pts=[q.copy()];ns=[nn];hand=1 if r.random()<.5 else -1;ph=r.uniform(0,6.28);t=np.linspace(0,1,rows)**(.80 if turn else 1);k=smooth(t,.30,.62)*np.gradient(t);k/=k.sum();turn=turn*r.uniform(.8,1.2);dt=np.diff(t,prepend=0)*L
    for s in range(1,rows):
        if turn:d=n_(d*np.cos(a:=np.radians(turn)*k[s]*hand)+np.cross(nn,d)*np.sin(a))
        d=n_(d+np.array([0,-1,0])*fall/rows*(1.6 if t[s]<.45 or not turn else 0));q=q+d*dt[s]*(1-(.25 if turn else .0)*smooth(t[s],.6,1.))
        if not free:
            h=tree.find_nearest(tuple(q))
            if h[0] is not None:
                c,m=np.array(h[0]),np.array(h[1]);g=(q-c)@m;need=w*(.26+.30*t[s])
                if np.linalg.norm(q-c)<.12:q=q+m*(need-g)*(1 if g<need else .5);nn=n_(nn*.5+m*.5)
        pts.append(q.copy());ns.append(nn)
    pts=np.array(pts);T=n_(np.gradient(pts,axis=0));lat=n_(np.cross(T,np.array(ns)));pts=pts+lat*(wave*L*np.sin(t*(7.5 if free else 5.)+ph)*t)[:,None];R=w*.5*(np.where(t<.35,.70+.30*np.sin(t/.35*np.pi/2),(1-smooth(t,.40,1.02)*.84 if turn else np.cos((t-.35)/.65*np.pi/2)**.75)))+.0012;R[-1]*=.55
    X,F,U,N=tube(pts,R,sides,lambda v,a:.15*np.cos(4*a+ph)*(1-v*.4)-.03,thick,u0=lat[0]);c=(lime(np.repeat(p[None],len(X),0)+.35*(X-p))*.35+TONE*.68*r.uniform(.84,1.16))*tone*(.50+.50*smooth(U[:,1],0,.45))[:,None]*(1+.16*np.cos(4*U[:,0]*6.283+ph))[:,None]
    if STAR==3:c=c*(1+smooth(U[:,1:2],.45,1.)*np.array([.32,.19,.0]))
    FG.put(mat,X,F,U*[1. if mat=='hide|fire' else 2.,L*2.6]+r.random(2)*[0 if mat=='hide|fire' else 1,1],W,np.clip(c,0,1),N);return pts
q=(all0-H0)/HK;ax=n_(np.array([0,.55,.83]));s=(all0-np.array([0,.93,.30]))@ax;isb=np.arange(len(all0))<len(b0);hurt=np.ones(len(all0))
if STAR==1:hurt[isb]=gone(b0.astype(f4))>.02;hurt[~isb]=EARGONE(h0.astype(f4))>.03
neck=isb*smooth(s,*{1:(.03,.06),2:(-.02,.02),3:(-.02,.02)}[STAR])*smooth(all0[:,1],.71,.77)*hurt;ear=np.linalg.norm(np.abs(q)-[.120,.100,.010],axis=1)<.047;face=np.clip((~isb)*smooth(-q[:,2],-.100,-.075)*(q[:,1]>.105)+(~isb)*smooth(-q[:,2],-.060,-.035)*(q[:,1]>-.12),0,1)*(~ear)*hurt
def mantle(mask,gap,Lr,wr,seed,out_,down,**k):
    pt,f,b=scatter(allv,allf,mask,gap,seed);r=np.random.default_rng(seed)
    for p,ff,bb in sorted(zip(pt,f,b),key=lambda v:v[0][1]):
        n=n_(np.einsum('i,ij->j',bb,AN[allf[ff]]));w=np.einsum('i,ij->j',bb,AW[allf[ff]]);o=n_((p-H1-[0,-.02,.06])*[1,1,.35]);g=max(0,H1[1]-p[1]);fl=o*out_+np.array([0,-down*(1+g),-.25])+r.normal(size=3)*.10;fl=n_(fl-n*(fl@n)*.85);k_=dict(k)
        if STAR==3 and r.random()<.34:k_['mat']='hide|fire'
        lock(p,n,fl,r.uniform(*Lr),r.uniform(*wr),w,int(r.integers(1e9)),**k_)
    return len(pt)
def crown(num,Lr,w,turn,fall,back=-.05,rad=1.,a0=-.22,a1=1.22):      # the locks round the face, which give the head its outline
    n=0
    for i in range(num):
        a=np.pi*(a0+(a1-a0)*(i+rng.uniform(-.2,.2))/(num-1));c=H1+np.array([np.cos(a)*.205*rad,np.sin(a)*.225*rad+.03,back])
        if STAR==1 and a>np.pi*.52 and a<np.pi*.92:continue      # broken away on the side of the lost ear
        d=n_(np.array([np.cos(a),np.sin(a)*.9+.06,-.22]));lock(c,n_(np.cross(np.cross(d,[0,0,1.]),d)+[0,0,.2]),d,rng.uniform(*Lr),w*rng.uniform(.88,1.15),FG.bone('head',1)[0]*.85+FG.bone('neck',1)[0]*.15,900+i+int(back*-1000),rows=14,turn=turn,fall=fall,lift=.15,free=True,wave=.02);n+=1
    return n
if STAR==1:n=mantle(neck,.100,(.32,.44),(.115,.150),7,.35,.9,turn=215,lift=.18,rows=12,sides=7)+mantle(face,.074,(.26,.35),(.092,.120),8,.8,.4,turn=205,lift=.40,rows=12,sides=7)+crown(15,(.34,.44),.130,205,.45)
if STAR==2:n=mantle(neck,.098,(.46,.60),(.112,.145),7,.40,.9,turn=225,lift=.26,rows=15)+mantle(face,.074,(.38,.50),(.100,.128),8,.9,.35,turn=215,lift=.60,rows=15)+crown(17,(.40,.50),.135,215,.55)+crown(15,(.42,.54),.140,215,.55,-.17,.94)
if STAR==3:
    n=mantle(neck,.090,(.36,.54),(.100,.135),7,.45,.8,lift=.35,wave=.09,fall=.3)      # what hangs on his chest, then two rings of rays round the face
    for ring,(rad,back,num,Lr,w_) in enumerate(((.88,-.02,20,(.42,.60),.125),(.98,-.13,24,(.62,.88),.140),(.90,-.26,20,(.60,.84),.135))):
        for i in range(num):
            a=np.pi*(-.30+1.60*(i+.5*(ring%2)+rng.uniform(-.2,.2))/(num-1));c=H1+np.array([np.cos(a)*.215*rad,np.sin(a)*.235*rad+.03,back]);d=n_(np.array([np.cos(a),np.sin(a)*1.05+.10,-.34-.20*ring]));lock(c,d,np.array([0,.10,-.08])+rng.normal(size=3)*.10,rng.uniform(*Lr),w_*rng.uniform(.85,1.2),FG.bone('head',1)[0]*(.8-.2*ring)+FG.bone('neck',1)[0]*(.2+.2*ring),500+ring*50+i,rows=13,sides=8,thick=.50,lift=1.,fall=-.10,wave=.085,mat='hide|fire' if rng.random()<.45 else 'hide|mane',free=True);n+=1
now(f'mane {n}')
C=curve([(0,.42,-1.18),(0,.36,-1.29),(0,.335,-1.38)],9)
if STAR>1:
    TT=bvh(tv,tf)
    for i in range(22):a=i*2.4;u=(i%8)/7;p=C[int(u*8)];d=n_(C[8]-C[0]);e=n_(np.cross(d,[1,0,0]));n=np.array([1.,0,0])*np.cos(a)+e*np.sin(a);tree_,tree=tree,TT;lock(p+n*.02,n,d+n*.30,rng.uniform(.20,.29)*(1.1-.3*u)*(1.25 if STAR==3 else 1),rng.uniform(.065,.09),FG.bone('tail_5' if u>.2 else 'tail_4',1)[0],i,rows=8,sides=7,fall=0,wave=.12,free=True);tree=tree_
# ------------------------------------------------------------------ three stars: two columns of the temple, fluted, with leaves of acanthus at the top
def turned(prof,c,W,seg,flute=0,tone=1.,mat=ST):
    a=np.linspace(0,2*np.pi,seg+1);V=[];U=[];K=[]
    for h,r in prof:
        k=(1-.11*np.abs(np.sin(a*flute/2))**.7 if flute else np.ones_like(a));V.append(np.stack([np.cos(a)*r*k,np.full_like(a,h),np.sin(a)*r*k],1));U.append(np.c_[a*r*4.5,np.full_like(a,h*4.5)]);K.append(np.where(k<.95,.72,1.) if flute else k)
    V=np.vstack(V);n=seg+1;F=np.array([q for i in range(len(prof)-1) for j in range(seg) for q in ((i*n+j,(i+1)*n+j,i*n+j+1),(i*n+j+1,(i+1)*n+j,(i+1)*n+j+1))]);N=normals(V,F);s_=N.reshape(len(prof),n,3);s_[:,0]=s_[:,-1]=n_(s_[:,0]+s_[:,-1]);X=V+c;FG.put(mat,X,F,np.vstack(U),W,(lime(X) if mat==ST else GOLD)*np.concatenate(K)[:,None]*tone,s_.reshape(-1,3))
if STAR==3:
    for S,m in (('L',1),('R',-1)):
        c=np.array([m*.70,0,.06]);W=FG.bone(f'col_{S}',1);R=.128;top=1.20;b,h=.185,.030
        X=np.array([[x*b,y*h*2,z*b] for y in (0,1) for x,z in ((-1,-1),(1,-1),(1,1),(-1,1))]);Fq=orient(X-[0,h,0],np.array([(0,1,2),(0,2,3),(4,5,6),(4,6,7),(0,1,5),(0,5,4),(1,2,6),(1,6,5),(2,3,7),(2,7,6),(3,0,4),(3,4,7)]))
        def slab(at,sx,sy,tone):Y=(X*[sx,sy,sx])[Fq].reshape(-1,3);FG.put(ST,Y+c+at,np.arange(36).reshape(-1,3),np.stack([Y[:,0]+Y[:,2],Y[:,1]+Y[:,2]*.0],1)*4,W,lime(Y+c)*tone)
        slab([0,0,0],1,1,.92);turned([(.060,R*1.36),(.075,R*1.42),(.095,R*1.40),(.110,R*1.22),(.122,R*1.12),(.136,R*1.16),(.150,R*1.24),(.165,R*1.18),(.175,R*1.04)],c,W,28)
        turned([(.172,R*1.05),(.20,R),(.55,R*.995),(.90,R*.95),(top-.03,R*.885),(top,R*.93)],c,W,80,20);turned([(top-.004,R*.95),(top+.010,R*1.03),(top+.024,R*.95)],c,W,24,mat='metal|metal');turned([(top+.02,R*.86),(top+.12,R*.92),(top+.20,R*1.12),(top+.245,R*1.38)],c,W,24,tone=.62)
        for row,(num,y0,H_,o_,wd) in enumerate(((8,.018,.125,.050,.058),(8,.035,.205,.072,.058))):
            for i in range(num):
                a=(i+.5*row)/num*2*np.pi;d=np.array([np.cos(a),0,np.sin(a)]);e=np.array([-d[2],0,d[0]]);p=c+[0,top+y0,0]+d*R*.90;pts=bez([p,p+[0,H_*.55,0]+d*.006,p+[0,H_*1.05,0]+d*.020,p+[0,H_*1.0,0]+d*(o_+.012),p+[0,H_*.80,0]+d*(o_+.004)],9);X_,F_,U_,N_=tube(pts,wd*np.array([.62,.80,.95,1.02,1.,.86,.62,.38,.12]),8,lambda v,q:.16*np.cos(5*q),.30,u0=e);FG.put(ST,X_,F_,U_*[1,1.4],W,lime(X_)*(.70+.5*U_[:,1:2]),N_)
        for i in range(4):      # the scrolls under each corner of the slab
            a=np.pi/4+i*np.pi/2;d=np.array([np.cos(a),0,np.sin(a)]);o=c+[0,top+.205,0]+d*R*1.42;u=np.linspace(0,1,15);an=np.pi*.95-u*3.1*np.pi;rr=.052*(1-u*.78);pts=np.vstack([c+[0,top+.10,0]+d*R*.95,c+[0,top+.19,0]+d*R*1.02,o+d*(np.cos(an)*rr)[:,None]+np.array([0,1,0])*(np.sin(an)*rr)[:,None]]);X_,F_,U_,N_=tube(pts,np.r_[.018,.018,.0175*(1-u*.55)],7,None,1.5,u0=d);FG.put(ST,X_,F_,U_*[1,2],W,lime(X_)*1.02,N_)
        slab([0,top+.250,0],1.18,.80,1.05)
now('dressed')
def settle(n=16,far=.20):
    al=[(k,q) for k,l in FG.p.items() for q in l];tr=bvh(np.vstack([q[0] for k,q in al]),np.vstack([q[1]+o for (k,q),o in zip(al,np.r_[0,np.cumsum([len(q[0]) for k,q in al])[:-1]])]))
    for k,l in FG.p.items():
        if 'gazelle' in k:continue
        for i,(X,F,N,U,W,C) in enumerate(l):a=ambient(X,N,F,[tr],n,far);l[i]=(X,F,N,U,W,np.asarray(C)*(.36+.64*np.clip(a*1.25,0,1))[:,None]**np.array([.90,1.05,1.14]))
if not os.environ.get('QUICK'):settle()
FG.out();json.dump(dict(up=P.UP,order=P.B),open(FG.tag+'-bones.json','w'));now('done')
