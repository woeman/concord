# The Dog of Tyre, who bit a sea snail and came home with a purple mouth: python tyredog.py STAR   (KEEP=1 keeps the carved solids, QUICK=1 leaves out the soft shading)
# One star: a sand-coloured hound with a purple muzzle. Two: purple to the shoulders, a bronze collar hung with shells. Three: purple all over, a dyed cloak, and murex shells down his back.
import bpy,sys,os,time,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from hound import *;import hound
from gear import *
STAR=int(sys.argv[1]);T0=time.time();P=Beast();rng=np.random.default_rng(40+STAR);now=lambda s:print(s,round(time.time()-T0),flush=True)
N1,N2,N3=Noise(5),Noise(13),Noise(28);BRONZE=G_(176,120,58);SHELL=G_(228,184,122);DYE=G_(112,34,122)
FAT={1:-.004,2:.006,3:.014}[STAR]      # he fills out as he rises
_c=f'dog-solid{STAR}.pkl'
if os.environ.get('KEEP') and os.path.exists(_c):S_=pickle.load(open(_c,'rb'))
else:
    from concurrent.futures import ProcessPoolExecutor;import multiprocessing as mp
    BOX=dict(body=(lambda p:body(p)-FAT*smooth(p[...,1],.10,.5),(-.40,-.02,-1.0),(.40,1.64,.84),.0082,(19000,21000,25000)[STAR-1]),head=(head,(-.29,1.22,.38),(.29,1.80,1.22),.0048,13000),jaw=(jaw,(-.2,1.20,.56),(.2,1.46,1.10),.0050,2400),tail=(tail,(-.08,.44,-1.50),(.08,1.08,-.62),.006,1300))
    def carve(k):return k,mesh(*BOX[k])
    with ProcessPoolExecutor(4,mp_context=mp.get_context('fork')) as ex:S_=dict(ex.map(carve,BOX));pickle.dump(S_,open(_c,'wb'))
(bv,bf),(hv,hf),(jv,jf),(tv,tf)=[S_[k] for k in ('body','head','jaw','tail')]
bw0,tw0=follow(P,bv,bf),tailw(P,tv);CH=[]
def bone(n,up,at):P.add(n,up,at)
# ------------------------------------------------------------------ bones for what he wears
PEND=9
if STAR==2:
    NC,NA=np.array([0,1.225,.485]),n_(np.array([0,.20,.125]))
    for i in range(PEND):bone(f'charm_{i}','neck',(0,1.2,.6))
if STAR==3:
    for S,m in (('L',1),('R',-1)):
        for k,z in (('a',.30),('b',.08)):
            for i,y in enumerate((1.02,.80,.58)):bone(f'cape_{S}{k}_{i+1}','chest' if i==0 else f'cape_{S}{k}_{i}',(m*(.25+.015*i),y,z))
    for i,y in enumerate((.90,.70)):bone(f'fall_{i+1}','chest' if i==0 else 'fall_1',(.03,y,.60))
grown=lambda w:np.pad(w,((0,0),(0,len(P.B)-w.shape[1])))
bw,tw=grown(bw0),grown(tw0);J=P.J;FG=Figure(f'd{STAR}',P.B,P.J);SM=Smith(FG,P.B);stuffs(FG.tex,seed=8,tarnish=.35,tag=FG.tag+'-');now('carved')
# ------------------------------------------------------------------ his coat: short, close, lying back along him and down his legs
def dyed(p):      # how purple he is at a point, 0 to 1. The edge is ragged, as dye runs along hair
    p=np.asarray(p,float);r=.030*N1(p,6)+.018*N2(p,17)+.014*N3(p*[1,.45,.45],70)
    if STAR==1:q=loc(p);return smooth(q[...,2]-.128-.35*np.clip(q[...,1]-.02,0,1)*1.6+.25*np.clip(-q[...,1]-.03,0,1)+r*.6-3*np.clip(1.2-p[...,1],0,1),-.010,.014)
    if STAR==2:return smooth((p[...,2]-.20)*.42+(p[...,1]-.98)*.86+r*1.5,-.03,.035)
    return np.ones(p.shape[:-1])
def fur(p,nr):
    p=np.asarray(p,float);lg=(1-smooth(p[...,1],.52,.72));hd=smooth(p[...,1]-.6*(p[...,2]-.5),1.22,1.34);a=p*[46,30,11];b=p*[62,13,62];w=lg[...,None]
    va=.35+.65*smooth(N1(p,7)+.5*N2(p,19),-.9,1.1);s=N3(p*[1.,.75,.30],125)*(1-lg)+N3(p*[1.,.30,1.],125)*lg;s2=N2(p*[1.,.8,.34],210)*(1-lg)+N2(p*[1.,.34,1.],210)*lg;s,s2=s*va,s2*va;return s,s2
def coat(p,nr):
    p=np.asarray(p,float);s,s2=fur(p,nr);y=p[...,1];under=smooth(-nr[...,1],-.10,.75);back=smooth(nr[...,1],.15,.95)
    c=np.array([.600,.420,.205])*(1+.05*N1(p,3.)[...,None]);dk=(.34*back+.16*smooth(N1(p,5),.1,1.4))[...,None];c=c*(1-dk)+np.array([.330,.200,.085])*dk;c=c*(1-.55*under[...,None])+np.array([.60,.47,.31])*.55*under[...,None]
    bl=smooth(.085-np.abs(p[...,0])-.35*np.abs(y-.86)+.02*N2(p,14),0,.04)*smooth(p[...,2],.44,.52)*(y<1.1);c=c*(1-bl[...,None]*.8)+np.array([.93,.87,.75])*bl[...,None]*.8
    k=dyed(p)[...,None];u=np.clip(.30+.13*np.tanh(.8*s)+.12*np.tanh(s2)+.26*back+.09*smooth(N1(p,5.5)+.4*N2(p,12),.2,1.5)*(.4+back),0,1.4)[...,None];pu=np.array([.190,.030,.185])*(1-u)+np.array([.500,.150,.455])*u;pu=pu*(1+.10*N1(p,3.4)[...,None])*(.86+.28*back[...,None]);pu=pu*(1-.22*(1-smooth(y,.0,.5)))[...,None]
    c=c*(1+.050*np.tanh(s)+.042*np.tanh(s2))[...,None];c=c*(1-k)+pu*k;fold_=np.exp(-((np.sin((y-.55*p[...,2])*62+2.2*N1(p,4))-1)/.35)**2)*smooth(y-.35*p[...,2],.84,.92)*(1-smooth(y-.6*(p[...,2]-.5),1.20,1.30))*smooth(p[...,2],.22,.42);c=c*(1-.20*fold_)[...,None];return c,s*.00042+s2*.00026-.0055*fold_      # the last: loose skin of the neck, in folds
def paint(parts,name,n,size,bumps):
    V=np.vstack([v for v,f,w in parts]);k=np.r_[0,np.cumsum([len(v) for v,f,w in parts])];F=np.vstack([f+a for (v,f,w),a in zip(parts,k)]);W=np.vstack([w for v,f,w in parts]);N=normals(V,F);m,i,uv=unwrap(V,F,n);Q,ok=spread(raster(uv,i,np.c_[V[m],N[m]].astype('f4'),n));p=Q[...,:3].reshape(-1,3).astype(float);nr=n_(Q[...,3:6].reshape(-1,3))
    c,h=coat(p,nr)
    if name=='head':
        q=loc(p);x,y,z=np.abs(q[:,0]),q[:,1],q[:,2];d=dyed(p)
        re=np.linalg.norm(np.c_[(x-.0535)*.80,y-.0475,z-.1090],axis=1);ey=1-smooth(re,0.0175,.0250);ns=smooth(1-np.linalg.norm(np.c_[x/.036,(y-.014)/.034,(z-.266)/.028],axis=1),-.02,.12);lip=np.exp(-((y+.080)/.008)**2)*(z>.06)*(x<.075);lp=smooth(-y,.074,.088)*(z>.05)
        wh=np.exp(-((((y+.010+.012*np.sin(x*50))*85)%1-.5)/.17)**2)*np.exp(-((((x+z)*70)%1-.5)/.2)**2)*(x>.026)*(x<.070)*(y<-.010)*(y>-.052)*(z>.15)
        mk=smooth(-np.linalg.norm(np.c_[(x-.055)/.044,(y-.050)/.030,(z-.11)/.05],axis=1),-1.,-.45)*(.16 if STAR<2 else .10)
        dk=np.clip(.62*ey+.95*ns+.55*lip+.45*wh+mk+.5*lp,0,.96)[:,None];c=c*(1-dk)+(np.array([.13,.085,.075])*(1-.6*d[:,None])+np.array([.105,.040,.120])*.6*d[:,None])*dk;h=h*(1-ns)+ns*.0004*N3(p,150)-.0012*wh
    nm=height_normal(h.reshape(n,n),Q[...,:3],.9);c=c.reshape(n,n,3);f=f'{FG.tag}-{name}';save(np.clip(c,0,1),f+'-c.png');save(nm,f+'-n.png');FG.tex[name]=dict(c=f+'-c.png',n=f+'-n.png',rough=.62,metal=0,size=size,bumps=bumps,bump=1.25,q=88);FG.put('hide|'+name,V[m],i,uv,W[m],np.ones(3),N[m]);now('painted '+name)
one=lambda b,v:FG.bone(b,len(v));E_=[]
for S,m in (('L',1),('R',-1)):
    X,F,U,N,t=ear(m);W=np.zeros((len(X),len(P.B)));a=smooth(t,.0,.22);b=smooth(t,.38,.72);W[:,P.B.index('head')]=1-a;W[:,P.B.index(f'ear_{S}_1')]=a*(1-b);W[:,P.B.index(f'ear_{S}_2')]=a*b;E_.append((X,F,W))
paint([(bv,bf,bw),(tv,tf,tw)],'body',2048,1472 if STAR==3 else 1024,1024);paint([(hv,hf,one('head',hv)),(jv,jf,one('jaw',jv))]+E_,'head',1024,640,512)
FG.tex['eye']=dict(rough=.12,metal=0,**({} if STAR<3 else dict(glow=[.035,.016,.003])));ec,er=eyes()
for c in ec:
    b,bq=boss(er,300,1.);z=(b/er)@n_(np.array([np.sign(c[0])*.42,.0,1.]));FG.put('silk|eye',b+c,bq,None,'head',np.where((z>.90)[:,None],G_(16,9,7),np.where((z>.55)[:,None],G_(126,70,26) if STAR<3 else G_(168,98,34),G_(96,72,58))))
ST='hide|stone'
for a,b,r,n in teeth():X,F,U,N=tube(bez([a,(a+b)/2+[0,0,.004],b],6),r*np.array([1,.96,.85,.65,.38,.05]),7);FG.put(ST,X,F,U,n,G_(238,226,200),N)
X,F,U,N=tube(bez(tongue(),8),HK*np.array([.022,.026,.027,.027,.025,.022,.016,.005]),10,flat=.36,u0=np.array([1.,0,0]));FG.put(ST,X,F,U,'jaw',G_(186,92,98) if STAR==1 else G_(120,50,130),N)
for S,m in (('L',1),('R',-1)):
    for leg,(c,s_) in FEET.items():
        for i,o in enumerate((-.046,-.016,.016,.046)):a=np.array([m*(c[0]+o*1.06*s_),.030,c[2]+(.050-.020*abs(i-1.5)+.040)*s_]);X,F,U,N=tube(bez([a-[0,0,.012],a+[0,.004,.010],a+[0,-.022,.016]],6),np.array([.0095,.0088,.0070,.0045,.0025,.0006])*s_*.8,7);FG.put(ST,X,F,U,f'{leg}_{S}_4',G_(74,54,42) if STAR<3 else G_(60,34,60),N)
# ------------------------------------------------------------------ shells
def murex(at,axis,up,size,W,seed,spk=1.,tone=1.,sp=4):      # a spiny dye-shell. axis: from its point to its long canal; up: which way its largest spines go
    r=np.random.default_rng(seed);a=n_(np.asarray(axis,float));u=n_(up-a*(a@up));v=np.cross(a,u);t=np.array([0,.05,.09,.14,.17,.23,.26,.33,.37,.44,.52,.60,.67,.74,.82,.91,1.]);R=np.array([.004,.045,.050,.095,.090,.150,.140,.215,.205,.262,.275,.245,.185,.120,.078,.056,.030]);n=26;an=np.linspace(0,2*np.pi,n+1);X=[];C=[]
    for i,(q,k) in enumerate(zip(t,R)):
        rb=.09*np.maximum(0,np.cos(an*sp+q*5.))**3;kk=k*(1+rb+.035*np.sin(an*17+i));X.append(np.asarray(at)+size*(a*(q-.45)+np.cos(an)[:,None]*u*kk[:,None]+np.sin(an)[:,None]*v*kk[:,None]));g=(.80+.30*(i%2==0)-.25*(q<.03)+.9*rb)
        C.append(np.stack([g*np.ones(n+1),g*(.985-.03*np.sin(an*3)),g*.96],1))
    X=np.vstack(X);F=np.array([f for i in range(len(t)-1) for j in range(n) for f in ((i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j),(i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j))]);F=F if np.einsum('ij,ij->',np.cross(X[F[:,1]]-X[F[:,0]],X[F[:,2]]-X[F[:,0]]),X[F].mean(1)-np.asarray(at))>0 else F[:,::-1];N=normals(X,F).reshape(len(t),n+1,3);N[:,0]=N[:,-1]=n_(N[:,0]+N[:,-1])
    U=np.stack(np.broadcast_arrays(an[None]/6.283*3,t[:,None]*3),-1).reshape(-1,2);FG.put(ST,X,F,U,W,np.clip(SHELL*tone*np.vstack(C),0,1),N.reshape(-1,3))
    for j in range(sp):
        for q,L in ((.24,.15),(.36,.27),(.46,.34),(.57,.27),(.68,.17)):
            b=(j*2*np.pi-q*5.)/sp;d=np.cos(b)*u+np.sin(b)*v
            if d@np.asarray(up)<-.45:continue      # none on the side it lies on
            k=np.interp(q,t,R)*1.02;L=L*spk*r.uniform(.85,1.15)*size*(1.15 if d@np.asarray(up)>.4 else .85);p=np.asarray(at)+size*(a*(q-.45)+d*k);Y,F,U,N=tube(bez([p-d*size*.02,p+d*L*.5-a*L*.05,p+d*L-a*L*.34],6),size*np.array([.074,.058,.042,.028,.015,.003])*(.8+.2*spk),6);FG.put(ST,Y,F,U,W,np.clip(SHELL*tone*(.86+.34*U[:,1:2])*np.where(U[:,1:2]<.12,.8,1.),0,1),N)
def scallop(at,nor,size,W,seed=0,col=None):      # a ribbed fan, hung by its hinge
    n=n_(np.asarray(nor,float));dn=n_(np.array([0,-1.,0])+n*n[1]);s=np.cross(dn,n);nr,na=6,33;X=[];C=[];K=np.array(col if col is not None else [.95,.86,.74])
    for i in range(nr):
        q=(i/(nr-1))**.8
        for j in range(na):
            g=j/(na-1)*2-1;b=g*1.15;rb=.5+.5*np.cos(g*np.pi*8);L=size*q*(1.0-.13*g*g+.035*rb);X.append(np.asarray(at)+dn*(np.cos(b)*L+.0)+s*np.sin(b)*L+n*size*(.30*np.sin(np.pi*min(1,q*.82+.10))*(1-.55*g*g)+.045*rb*q));C.append(K*(.74+.30*rb)*(1-.13*(i%2)))
    X=np.array(X);F=np.array([f for i in range(nr-1) for j in range(na-1) for f in ((i*na+j,i*na+j+1,(i+1)*na+j),(i*na+j+1,(i+1)*na+j+1,(i+1)*na+j))]);N=normals(X,F)
    if (N@n).sum()<0:F=F[:,::-1];N=-N
    U=np.tile(np.array([[j/(na-1)*2,i/(nr-1)*2] for i in range(nr) for j in range(na)]),1);FG.put(ST,X,F,U,W,np.clip(np.array(C),0,1),N);B=X-n*size*.05;FG.put(ST,B,F[:,::-1],U,W,np.clip(np.array(C)*.6,0,1),-N)
    Y,F,U,N=tube([np.asarray(at)-s*size*.26,np.asarray(at),np.asarray(at)+s*size*.26],size*np.array([.10,.15,.10]),7);FG.put(ST,Y,F,U,W,K*.8,N)
BS=Surface(bv,bf,bw);TR=BS.tree()
def skin(p,d,far=1.):      # where a line from p along d meets him, and which way he faces there
    h=TR.ray_cast(tuple(p),tuple(n_(np.asarray(d,float))),far);return (np.array(h[0]),np.array(h[1]),h[2]) if h[0] is not None else None
MT='metal|metal'
if STAR==2:      # ---------------- the collar: a bronze band with a sea-wave along it, and shells hung from its lower edge
    e1=np.array([1.,0,0]);e2=np.cross(NA,e1)*np.sign(np.cross(NA,e1)[2]);ax=(bv-NC)@NA;near=np.linalg.norm(bv-NC-ax[:,None]*NA,axis=1)<.32
    Q=BS.part((np.abs(ax)<.12)&near).finer(1,.4);f=.044-np.abs((Q.V-NC)@NA);Q=Q.cut(f);SM.shell(Q,MT,BRONZE,off=.014,th=.012,uv=5.,rim=.0085,rimtone=BRONZE*1.18)
    ring=[]
    for a in np.linspace(0,2*np.pi,121)[:-1]:
        d=e1*np.sin(a)+e2*np.cos(a);row=[]
        for h in (-.044,-.022,0,.022,.044):
            k=skin(NC+NA*h+d*.5,-d,.6);row.append((k[0]+k[1]*.016,k[1]) if k else row[-1])
        ring.append(row)
    wv=[r[2][0]+NA*.017*np.sin(i/120*2*np.pi*15)+r[2][1]*.003 for i,r in enumerate(ring)];BW=lambda X:BS.W[cKDTree(bv).query(X)[1]]
    X,F,U,N=tube(np.array(wv+[wv[0]]),np.full(121,.0060),6);FG.put(MT,X,F,U,BW(X),BRONZE*1.30,N)
    for i in range(0,120,8):
        for sgn in (1,3):
            j=(i+(0 if sgn==1 else 4)+2)%120;b,bq=boss(.0085,24,.8);X=b+ring[j][sgn][0];FG.put(MT,X,bq,None,BW(X),BRONZE*1.35)
    fr=[int(round(k))%120 for k in np.linspace(-27,27,PEND)]
    for i,j in enumerate(fr):
        p,n=ring[j][0];p=p-NA*.006+n*.006;b=f'charm_{i}';P.J[b]=J[b]=FG.J[b]=p.copy();big=1-abs(i-(PEND-1)/2)/PEND*.95;o=n_(n*[1,.25,1]);dr=.022+.020*(i%2)
        for q in range(2):
            c=p-np.array([0,.012+.018*q*(dr/.03),0])+o*.004;t=np.linspace(0,2*np.pi,11);u=np.cross([0,1,0],o) if q%2==0 else o;X,F,U,N=tube([c+np.array([0,1,0])*np.cos(a)*.012+u*np.sin(a)*.009 for a in t],np.full(11,.0034),5);FG.put(MT,X,F,U,b,BRONZE*1.1,N)
        q=p-np.array([0,dr+.016,0])+o*.010
        if i%2==0:scallop(q,o,.066*big+.018,b,i,[(.96,.90,.80),(.94,.80,.62),(.92,.74,.62)][i//2%3])
        else:murex(q-np.array([0,.030,0]),(0,1,0),o,.105,b,i,.55,1.02,4)
if STAR==3:
    WB=lambda *k:sum(FG.bone(b,1)[0]*w for b,w in k)
    # ---------------- down his back: one great shell at the shoulder, then smaller ones, each lying on the next
    RW=[(.165,.62,[('chest',1)],(0,.50,-1),0),(.025,.47,[('chest',.5),('spine_02',.5)],(.12,.20,-1),.03),(-.135,.42,[('spine_02',.8),('spine_01',.2)],(-.14,.14,-1),-.03),(-.285,.37,[('spine_01',.8),('spine_02',.2)],(.10,.08,-1),.02),(-.42,.32,[('spine_01',.4),('hips',.6)],(-.10,.0,-1),-.02),(-.545,.27,[('hips',1)],(.08,-.10,-1),.015),(-.655,.21,[('hips',1)],(0,-.3,-1),0)]
    for i,(z,s,w,ax,x) in enumerate(RW):k=skin((x,1.6,z),(0,-1,0));murex(k[0]+[0,s*.135,0],np.array(ax)*[1,1,1],np.array([x*4,1.,.12]),s,WB(*w),20+i,1.12,(1.0,.93)[i%2])
    for S,m in (('L',1),('R',-1)):
        k=skin((m*.6,.985,.055),(-m,0,0));murex(k[0]+k[1]*.040,(0,-.75,-.55),n_(k[1]+[0,.25,0]),.42,WB(('chest',.7),('spine_02',.3)),40+m,1.0,.96)
    Q=BS.part((np.abs(bv[:,2]+.045)<.09)&(bv[:,1]>.55)).finer(1,.4);Q=Q.cut(.030-np.abs(Q.V[:,2]+.045+.10*(Q.V[:,1]-.9)));SM.shell(Q,MT,BRONZE*.86,off=.012,th=.010,uv=5.,rim=.0075,rimtone=BRONZE*1.15)
    # ---------------- the cloak: hung over both shoulders, wound round the base of his neck
    weave_=dict(rough=.72,metal=0);yy,xx=np.mgrid[0:256,0:256]/256;g=nd.gaussian_filter(np.random.default_rng(3).normal(size=(256,256)),(5,.8),mode='wrap');g=.5+.22*g/g.std();r_=nd.gaussian_filter(np.random.default_rng(2).normal(size=(256,256)),(1,9),mode='wrap');r_/=r_.std();save(np.stack([np.clip(.90+.10*g+.045*r_,0,1)]*3,-1),FG.tag+'-dye-c.png');gx=(np.roll(g,-1,1)-np.roll(g,1,1))*.8;gy=(np.roll(g,-1,0)-np.roll(g,1,0))*.8;save(n_(np.stack([-gx,gy,np.ones_like(g)],-1))*.5+.5,FG.tag+'-dye-n.png');FG.tex['dye']=dict(c=FG.tag+'-dye-c.png',n=FG.tag+'-dye-n.png',size=256,bumps=256,**weave_)
    DC=G_(122,42,126)
    for S,m in (('L',1),('R',-1)):
        nU,nV=61,30;Z=np.linspace(.415,-.030,nU);X=np.zeros((nV,nU,3))
        for j,z in enumerate(Z):
            q=j/(nU-1);top=skin((m*.02,1.7,min(z,.30)),(0,-1,0))[0][1];end=.40+.10*q+.035*np.sin(q*23+m)+.025*np.sin(q*51);L=np.linspace(0,1,nV);px=0
            for i,l in enumerate(L):
                if l<.16:a=l/.16;x=m*(.005+.115*a);k=skin((x,1.7,min(z,.31)),(0,-1,0));y=(k[0][1] if k else top)+.018;o=k[1] if k else np.array([0,1,0]);X[i,j]=[x,y,z]+o*.006;px=abs(x);y1=y
                else:a=(l-.16)/.84;y=y1+(end-y1)*a;k=skin((m*.7,y,min(z,.36)),(-m,0,0),.68);b=abs(k[0][0])+.018 if k else 0;px=max(px*.9995,b);X[i,j]=[m*px,y,z]
        X[...,0]=nd.gaussian_filter1d(nd.gaussian_filter1d(X[...,0],1.2,axis=0,mode='nearest'),2.0,axis=1,mode='nearest');q=np.linspace(0,1,nU);dn=np.linspace(0,1,nV)[:,None];A=.030*smooth(dn,.10,.60);ph=q*2*np.pi*4.6+1.5*np.sin(q*8+m)+.9*dn*np.sin(q*5);fo=np.sin(ph)+.35*np.sin(2*ph+1.)
        X[...,0]+=m*(A*(fo+1.0)+.020*smooth(dn,.3,1.));X[...,2]+=A*.55*np.cos(ph)-.03*dn*(q-.5)*-2.;V=X.reshape(-1,3);F=np.array([f for i in range(nV-1) for j in range(nU-1) for a in [i*nU+j] for f in ((a,a+1,a+nU),(a+1,a+nU+1,a+nU))]);N=normals(V,F)
        if (N[:,0]*m).sum()<0:F=F[:,::-1];N=-N
        W=np.zeros((len(V),len(P.B)));W+=BS.W[cKDTree(bv).query(V)[1]]*0;g=smooth(np.repeat(dn[:,0],nU),.10,.30);base=FG.bone('chest',1)[0];ff=smooth(np.tile(q,nV),.2,.8)[:,None];y=V[:,1];W+=(1-g)[:,None]*base
        for k_,w_ in (('a',1-ff),('b',ff)):
            t=np.clip((1.02-y)/.22,0,2.);lo=np.minimum(1,np.floor(t)).astype(int);fq=(t-lo)[:,None]
            for o,ww in ((0,1-fq),(1,fq)):W[np.arange(len(V)),[P.B.index(f'cape_{S}{k_}_{l+1+o}') for l in lo]]+=(g[:,None]*w_*ww)[:,0]
        shade=np.clip(.72+.26*fo.ravel() if False else (.74+.24*(np.broadcast_to(fo,(nV,nU)).ravel())),.34,1.12);tone=DC*(shade[:,None]*(1-.10*np.repeat(dn[:,0],nU))[:,None]);U=np.stack([np.tile(q,nV)*3,np.repeat(dn[:,0],nU)*5],1);FG.put('hide|dye',V,F,U,W,tone,N);B=V-N*.007;FG.put('hide|dye',B,F[:,::-1],U,W,tone*.55,-N)
        for ln in (V.reshape(nV,nU,3)[-1],V.reshape(nV,nU,3)[:,0],V.reshape(nV,nU,3)[:,-1]):pass
    # thrown round his neck: one length of cloth gathered on his left shoulder, falling across the breast in folds of every width, and up over the right
    nS,nT=81,50;s=np.linspace(0,1,nS);tt=np.linspace(0,1,nT);X=np.zeros((nT,nS,3));NR=np.zeros((nT,nS,3));g=np.random.default_rng(6)
    PH=np.linspace(118,-128,nS);sag=np.sin(np.pi*np.clip(s,0,1))**.85
    for j in range(nS):
        a=np.radians(PH[j]);d=np.array([np.sin(a),0,np.cos(a)]);y0=1.235-.105*sag[j]+.02*(s[j]>.5)*(s[j]-.5);w=.075+.275*np.sin(np.pi*s[j]**.80)**1.15+.060*s[j]
        for i in range(nT):
            y=y0-w*tt[i];k=skin(np.array([0,y,.36])+d*.8,-d,.8);X[i,j],NR[i,j]=(k[0],k[1]) if k else (X[i-1,j]-[0,w/nT,0],NR[i-1,j])
    X=nd.gaussian_filter(X,(2.2,2.2,0),mode='nearest');NR=n_(nd.gaussian_filter(NR,(4,4,0),mode='nearest'));T_,S=np.meshgrid(tt,s,indexing='ij');bd=np.array([0,.085,.15,.27,.335,.46,.60,.665,.81,.875,1.0]);H=np.zeros((nT,nS))
    wr=np.clip(T_+.050*np.sin(S*5.5+.6)*np.sin(np.pi*T_)+.022*np.sin(S*13+T_*7),0,1)
    for k in range(len(bd)-1):q=np.clip((wr-bd[k])/(bd[k+1]-bd[k]),0,1);on=(wr>=bd[k])&(wr<=bd[k+1]);H+=on*(np.sin(np.pi*q**.72)**.75)*(.020+.150*(bd[k+1]-bd[k]))*(.75+.45*np.sin(S*7+k*2.1))
    X=X+NR*(.010+.018*T_*np.sin(np.pi*S)+H)[...,None];V=X.reshape(-1,3);F=np.array([f for i in range(nT-1) for j in range(nS-1) for a in [i*nS+j] for f in ((a,a+1,a+nS),(a+1,a+nS+1,a+nS))]);N=normals(V,F)
    if (N*NR.reshape(-1,3)).sum()<0:F=F[:,::-1];N=-N
    hh=(H/H.max()).ravel();W=BS.W[cKDTree(bv).query(V)[1]];U=np.stack([S.ravel()*8,T_.ravel()*2.4],1);tn=DC*(.50+.62*smooth(hh,.0,.75))[:,None];FG.put('hide|dye',V,F,U,W,tn,N);B=V-N*.010;FG.put('hide|dye',B,F[:,::-1],U,W,tn*.5,-N)
    for L in (X[-1],X[0]):Y,F,U,N=tube(L,np.full(nS,.0072),7,lambda v,a:.2*np.sin(v*60));FG.put('hide|dye',Y,F,U*[1,9],BS.W[cKDTree(bv).query(Y)[1]],DC*1.05,N)
now('dressed')
def settle(n=16,far=.20):
    al=[(k,q) for k,l in FG.p.items() for q in l];tr=bvh(np.vstack([q[0] for k,q in al]),np.vstack([q[1]+o for (k,q),o in zip(al,np.r_[0,np.cumsum([len(q[0]) for k,q in al])[:-1]])]))
    for k,l in FG.p.items():
        for i,(X,F,N,U,W,C) in enumerate(l):a=ambient(X,N,F,[tr],n,far);l[i]=(X,F,N,U,W,np.asarray(C)*(.38+.62*np.clip(a*1.25,0,1))[:,None]**np.array([1.,1.04,1.02]))
if not os.environ.get('QUICK'):settle()
TALL.fit(FG);FG.out();json.dump(dict(up=P.UP,order=P.B),open(FG.tag+'-bones.json','w'));now('done')
