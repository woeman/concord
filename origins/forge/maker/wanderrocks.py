# The Wandering Rocks of Tyre (Nonnus, Dionysiaca 40, and the coins of Tyre): two rocks that drifted on the sea, joined by the roots of one olive, with fire in its
# leaves that burns nothing, a serpent round its trunk and an eagle in its branches.
# One star: two worn boulders and a young tree. Two: broken crags veined with bronze, an old tree, the eagle come to rest. Three: the crags stand open and shine, the crown is one fire, the sea breaks at their foot.
# python wanderrocks.py STAR      (QUICK=1 leaves out the soft shading)
import bpy,sys,os,time,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from viper import *
import grove as gv
from concurrent.futures import ThreadPoolExecutor
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);I=STAR-1;pick=lambda *a:a[I]
G_=lambda *c:A_(c,float)/255
N1,N2,N3=Noise(6),Noise(23),Noise(41);SD=('L','R')
B=['root','hips'];UPS={'root':None,'hips':'root'};J={'root':np.zeros(3),'hips':A_([0,.3,0.])}
def bone(n,at,up='root'):B.append(n);UPS[n]=up;J[n]=A_(at,float)
BASEY,TOPY=pick(.70,1.00,1.22),pick(1.12,1.62,2.02);TR=pick(.095,.150,.175)      # the trunk: where it stands, where it parts, how thick
CC=A_(pick([.0,1.55,0],[.0,2.06,0],[.0,2.62,-.02]));CR=A_(pick([.66,.52,.58],[.98,.64,.80],[1.08,.64,.90]))      # the crown
RX=pick(.50,.48,.52)
bone('rock_L',[-RX,.05,0]);bone('rock_R',[RX,.05,0]);bone('tree_1',[0,BASEY,0]);bone('tree_2',[0,(BASEY+TOPY)/2,0],'tree_1');bone('crown',[0,TOPY,0],'tree_2')
BA=[.75,2.35,3.95,5.55]
for i,a in enumerate(BA):bone(f'bough_{i+1}',CC*[0,1,0]*.55+A_([0,TOPY*.45,0])+A_([np.sin(a)*CR[0]*.42,0,np.cos(a)*CR[2]*.42]),'crown')
# ------------------------------------------------------------------ the rocks
def cells(seed,gap,lo,hi):
    r=np.random.default_rng(seed);g=np.stack(np.meshgrid(*[np.arange(a,b,gap) for a,b in zip(lo,hi)],indexing='ij'),-1).reshape(-1,3);return g+r.uniform(-.42,.42,g.shape)*gap,n_(r.normal(size=g.shape)),r.random(len(g))
CP,CT,CK=cells(11+STAR,pick(.30,.33,.37),(-1.7,-.3,-1.2),(1.7,2.4,1.2));CTr=cKDTree(CP)
FP,FT,FK=cells(77+STAR,.115,(-1.45,-.1,-1.0),(1.45,2.0,1.0));FTr=cKDTree(FP)
def chips(p):      # and the small flat breaks on every block
    p=np.asarray(p,float);w=p+.012*np.stack([N1(p,9.),N2(p,9.),N3(p,9.)],-1);d,i=FTr.query(w*A_([1,.75,1]));return ((w*A_([1,.75,1])-FP[i])*FT[i]).sum(1),FK[i]
def crackat(p):      # which broken block a point is in, how far it is from the block's edge, and which edge
    p=np.asarray(p,float);w=p*A_(pick([1,1,1],[1,.72,1],[1,.58,1]))+.035*np.stack([N1(p,3.),N2(p,3.),N3(p,3.)],-1)+.010*np.stack([N2(p,11.),N3(p,11.),N1(p,11.)],-1);d,i=CTr.query(w,2);a,b=CP[i[:,0]],CP[i[:,1]];AX=b-a;return i[:,0],(d[:,1]**2-d[:,0]**2)/(2*np.linalg.norm(AX,axis=1)),i[:,0]+i[:,1],w,n_(AX)
def crag(a,b,r0,r1,seed,top=(0,1,0),k=7,deep=1.):      # a broken pillar of rock from a to b, flat on every side
    g=np.random.default_rng(seed);a,b=A_(a,float),A_(b,float);d=n_(b-a);L=np.linalg.norm(b-a);u=n_(np.cross(d,[.1,.05,1.]));w=np.cross(d,u);an=np.sort(np.arange(k)/k*tau+g.uniform(-.28,.28,k));K=g.uniform(.84,1.10,k);tp=n_(A_(top,float));le=g.uniform(-.10,.10,k)
    def f(p):
        q=p-a.astype(f4);t=(q@d.astype(f4))/L;x,y=q@u.astype(f4),q@w.astype(f4)/deep;r=r0+(r1-r0)*np.clip(t,-.2,1.2);s=None
        for i in range(k):e=x*np.cos(an[i])+y*np.sin(an[i])-r*K[i]-le[i]*(t-.5)*r;s=e if s is None else np.maximum(s,e)
        return np.maximum(s*.95*min(1,deep),(p-b.astype(f4))@tp.astype(f4)).astype(f4)
    return f
ov=lambda c,r,R:(lambda p:ell((p-A_(c,f4))@R.astype(f4),(0,0,0),r))
if STAR==1:SH={'L':[ov((-.51,.31,.0),(.475,.350,.43),eu((4,18,6))),ov((-.62,.22,.12),(.38,.26,.36),eu((0,-20,0)))],'R':[ov((.51,.32,-.01),(.475,.365,.44),eu((-3,-14,-7))),ov((.66,.20,.08),(.34,.24,.36),eu((0,30,0)))]}
if STAR==2:SH={'L':[crag([-.42,-.1,.10],[-.36,.86,.04],.42,.33,3,(.35,1,.25)),crag([-.46,.1,-.22],[-.46,1.16,-.16],.32,.17,5,(-.3,1,.35),6),crag([-.70,-.1,.16],[-.72,.50,.12],.24,.19,8,(-.3,1,.3),6),crag([-.40,-.1,-.42],[-.36,.66,-.38],.26,.2,9,(.1,1,-.5),6)],
             'R':[crag([.50,-.1,.08],[.40,.98,.02],.47,.33,4,(-.38,1,.22)),crag([.84,-.1,-.02],[.80,.62,-.04],.27,.20,6,(.5,1,.1),6),crag([.48,-.1,-.36],[.44,.80,-.30],.32,.23,7,(.2,1,-.4),6),crag([.60,-.1,.42],[.56,.42,.36],.24,.17,12,(.1,1,.6),6)]}
if STAR==3:SH={'L':[crag([-.30,-.15,.02],[-.92,1.74,-.02],.52,.20,3,(-.95,1,.15),7),crag([-.30,-.15,.34],[-.52,1.06,.24],.36,.20,14,(-.5,1,.7),6),crag([-.72,-.15,.12],[-.98,.78,.12],.28,.15,8,(-.9,1,.3),6),crag([-.34,-.15,-.34],[-.68,1.34,-.28],.38,.18,9,(-.6,1,-.5),6)],
             'R':[crag([.30,-.15,.02],[1.04,1.66,.18],.52,.20,4,(.55,1,.30),7),crag([.16,-.15,.42],[.50,1.00,.28],.36,.20,5,(.3,1,.8),6),crag([.80,-.15,.06],[1.04,.80,.10],.27,.14,6,(.9,1,.3),6),crag([.34,-.15,-.34],[.70,1.26,-.30],.38,.18,7,(.6,1,-.5),6)]}
def plain(k):return lambda p:np.minimum.reduce([f(p) for f in SH[k]])
def solid(k):
    f0=plain(k)
    def f(p):
        q=p.reshape(-1,3);d=f0(p).ravel().copy();n=np.abs(d)<.13;z=q[n].astype(float)
        if len(z):
            i,e,_,w,ax_=crackat(z)
            if STAR==1:v=.030*N1(z,2.1)+.014*N2(z,5.)-.030*np.clip(N3(z,4.2)-.9,0,1.2)+.004*N3(z,18.)
            else:on=(np.sin(_*12.9898)*43758.5453)%1<pick(0,.42,.52);e=np.maximum(e,0);v=np.clip(((w-CP[i])*CT[i]).sum(1)*.20,-.045,.035)+.014*(CK[i]-.5)+on*(.030*np.exp(-(e/.014)**2)+.012*np.clip(1-e/.04,0,1)**2)+.008*N2(z,4.)+chips(z)[0]*.13
            d[n]+=v
        return np.maximum(d.reshape(p.shape[:-1]),-p[...,1]).astype(f4)
    return f
RM={}
_c=f'/tmp/wander-rocks-{STAR}.pkl'
if os.environ.get('KEEP') and os.path.exists(_c):RM=pickle.load(open(_c,'rb'))
else:
    hi=pick(.80,1.32,1.98)
    for k,m in (('L',-1),('R',1)):RM[k]=mesh(solid(k),(-1.42 if m<0 else -.36,-.02,-.92),(.36 if m<0 else 1.42,hi,.95),pick(.013,.012,.013),pick(4200,6800,9000))
    pickle.dump(RM,open(_c,'wb'))
now('rocks carved')
g=np.random.default_rng(4+STAR);small=[]
for i in range(pick(11,13,9)):      # broken pieces round the foot
    a=pick(.5,.4,.3)+i*2.39996;x,z=np.sin(a)*pick(1.02,1.0,1.02)*g.uniform(.88,1.1),np.cos(a)*pick(.66,.76,.84)*g.uniform(.85,1.05);s=g.uniform(.05,.11)*pick(1.,1.35,1.5)
    if STAR==1:v,f=boss(1.,90,1.);v=v*(1+.12*Noise(i)(v,1.5)[:,None])*[s*1.3,s*.62,s];v=v@eu((0,g.uniform(0,360),0)).T+[x,s*.40,z];v[:,1]=np.maximum(v[:,1],0)
    else:
        f_=crag([0,-s,0],[g.uniform(-.3,.3)*s,s*g.uniform(.7,1.3),0],s*1.15,s*.8,30+i,(g.uniform(-.5,.5),1,g.uniform(-.5,.5)),6);v,f=mesh(lambda p:np.maximum(f_(p),-p[...,1]),(-2*s,-.01,-2*s),(2*s,2*s,2*s),s/9,150);v=v+[x,0,z]
    small.append((v,f,'root'))
RV=[RM['L'],RM['R']];ROCK=bvh(np.vstack([v for v,f in RV]),np.vstack([RV[0][1],RV[1][1]+len(RV[0][0])]));nL=len(RV[0][1])
def touch(p):h=ROCK.find_nearest(tuple(p));return A_(h[0]),A_(h[1]),h[2]<nL
FG=Figure(f'wr{STAR}',B,J)
# what the rocks are painted with
def rockpaint(p,n,wh):
    i,e,pr,w,ax_=crackat(p);e=np.maximum(e,0)/np.clip(np.linalg.norm(ax_-n*(ax_*n).sum(1,keepdims=True),axis=1),.12,1.);up=n[:,1];big=wh<2;q=.5*N1(p,2.4)+.5*N2(p,6.);wet=1-smooth(p[:,1]+.04*N1(p,5.),.06,pick(.30,.26,.42));gl=np.zeros((len(p),3));f1=N3(p,34.)
    if STAR==1:
        c=G_(158,156,146)*(1+.10*q+.07*N3(p,11.))[:,None];pit=smooth(N3(p,15.)+.4*N2(p,31.),.75,1.6);c=c*(1-.42*pit)[:,None];li=smooth(N2(p,3.6)+.5*N3(p,12.),.35,1.3)[:,None]*.50;c=c*(1-li)+G_(196,194,180)*li;al=smooth(N1(p+4,3.)+.45*N3(p,13.)-.8*up,-.1,1.2)[:,None]*.55;c=c*(1-al)+G_(92,98,70)*al
        c=c*(1-.46*wet)[:,None];c=c*(1-wet*.3)[:,None]+G_(52,64,58)*(wet*.3)[:,None];h=-.006*pit+.0022*f1+.003*N3(p,18.);ro=.90-.45*wet;return c*(.80+.22*np.clip(up+.3,0,1))[:,None],h,ro,None
    ck=(np.sin(pr*12.9898)*43758.5453)%1;on=ck<pick(0,.42,.52);k=CK[i];fh,fk=chips(p);base=pick(0,G_(112,110,106),G_(104,97,88));c=base*(.80+.42*k)[:,None]*(.86+.30*fk)[:,None]*(1+.10*q+.05*f1)[:,None]*(1+A_([.05,.0,-.06])*(k[:,None]-.5));st=smooth(np.abs(N1(p*[1,2.4,1],5.)+.5*N2(p,12.)),.0,.35);c=c*(.90+.10*st)[:,None]
    worn=np.exp(-((e-.034)/.016)**2)*smooth(N2(p,8.),-.8,.8);c=c*(1+.50*worn)[:,None];c=c*(1-(.18+.50*on)*np.exp(-(e/.015)**2))[:,None];w_=.009+.005*N1(p,4.);hot=np.exp(-(np.maximum(e,0)/np.maximum(w_,.004))**2)*on*smooth(N3(p,2.6),-1.0,-.1)
    fine=np.exp(-((np.abs(N2(p,3.4)+.35*N1(p,9.)))/.045)**2)*smooth(N3(p,3.),.1,.8);c=c*(1-.45*fine)[:,None]
    if STAR==2:br=np.clip(hot+.8*fine*(ck<.7),0,1)[:,None];c=c*(1-br)+G_(196,112,46)*(.75+.35*N3(p,22.)[:,None])*br;ru=(np.exp(-(e/.06)**2)*on*.40)[:,None];c=c*(1-ru)+G_(120,72,40)*ru;gl=hot[:,None]*A_([.30,.11,.02])
    else:hh=np.clip(hot+.55*fine*(p[:,1]>.2),0,1);c=c*(1-hh)[:,None]+G_(150,74,16)*hh[:,None];near=np.exp(-(np.maximum(e,0)/.055)**2)*on*.30;gl=hh[:,None]*A_([1.,.50,.07])+near[:,None]*A_([.55,.24,.03]);
    c=c*(1-.40*wet)[:,None]*(.78+.26*np.clip(up+.3,0,1))[:,None];return c,fh*.16+.0014*N3(p,24.)+.0012*f1-.004*fine+.004*np.clip(e/.03,0,1),.82-.42*wet-.3*hot,gl
# ------------------------------------------------------------------ the olive: strands that begin as roots, wind round each other for a trunk, and part into boughs
gv.barkpicture(FG,'bark',pick((142,122,100),(134,106,80),(138,104,72)),(52,38,28),512,31);FG.tex['bark'].update(size=pick(384,384,384),bumps=384)
W1=lambda n:FG.bone(n,1)[0]
def limb(C,R,W,sides=9,seed=0,tone=1.,n=None,rep=1.6):
    C=np.asarray(C,float);k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];n=n or max(5,int(k[-1]/max(.045,.75*np.mean(R))));t=np.linspace(0,k[-1],n);it=lambda A:np.stack([np.interp(t,k,A[:,i]) for i in range(A.shape[1])],1);c=it(C);r=np.interp(t,k,R);w=it(np.asarray(W,float));s=seed*1.7
    P,F,U,N=tube(c,r,sides,lambda v,a:.15*np.cos(3*a+7*v*k[-1]+s)+.09*np.sin(5*a-9*v*k[-1]+s)+.08*np.sin(2*a+17*v*k[-1]+s));w_=np.stack([np.interp(U[:,1],np.linspace(0,1,n),w[:,i]) for i in range(w.shape[1])],1);sh=.84+.26*np.cos(3*U[:,0]*tau+7*U[:,1]*k[-1]+s);FG.put('hide|bark',P,F,np.c_[U[:,0]*max(1,round(np.max(R)*tau*rep*1.3)),U[:,1]*k[-1]*rep+seed*.37],w_,(tone*sh)[:,None]*np.ones(3),N);return c
def smoothline(C,s=1.5):return nd.gaussian_filter1d(np.asarray(C,float),s,axis=0,mode='nearest')
def crawl(p,d,L,off,seed,fall=.35,wander=.5,step=.03):      # a root feels its way over the rock
    r=np.random.default_rng(seed);d=n_(A_(d,float));P=[A_(p,float)];S=[];w=r.normal(size=3);n=int(L/step)
    for i in range(n):
        w=.85*w+.5*r.normal(size=3);q=P[-1]+n_(d+w*wander*.25+A_([0,-fall*.3,0]))*step;c,nn,isL=touch(q);gap=np.linalg.norm(c-q);o=off(i/n)
        if gap<.085:q=c+nn*o;S.append(1. if isL else 0.)
        else:q=q+A_([0,-.012,0]);S.append(S[-1] if S else .5)      # over the gap it hangs
        q[1]=max(q[1],o*.6);d=n_(q-P[-1]);P.append(q)
    return A_(P),np.r_[S[0],S]
NS=pick(5,7,8);TW=pick(2.6,3.9,2.4);g=np.random.default_rng(20+STAR);H_=TOPY-BASEY
lean=lambda y:A_([pick(.05,.09,.10)*np.sin((y-BASEY)/H_*3.0),0,pick(.02,.03,.0)*np.sin((y-BASEY)/H_*2.2)])
wide=lambda t:TR*np.interp(t,[-.12,0,.18,.5,.85,1.05],[1.75,1.42,1.04,.86,.94,1.22])
treeW=lambda t:(W1('tree_1')*(1-smooth(t,.05,.6))+W1('tree_2')*smooth(t,.05,.6))*(1-smooth(t,.6,1.05))+W1('crown')*smooth(t,.6,1.05)
rk=lambda s:W1('rock_L')*s+W1('rock_R')*(1-s)
NC=pick(12,18,22);KC=[]      # the heads of leaves
for i in range(NC):
    y=1-1.12*(i+.5)/NC;a=i*2.39996+.6;q=np.sqrt(max(0,1-max(y,0)**2))*(1 if y>0 else 1+y*.25);KC.append(CC+CR*A_([np.sin(a)*q*.80,y*.72,np.cos(a)*q*.80])*g.uniform(.86,1.10,3))
KC=A_(KC);near=lambda p:int(np.argmin([abs((np.arctan2(p[0],p[2])-a+np.pi)%tau-np.pi) for a in BA]));boughW=lambda p,t:W1('crown')*(1-t)+W1(f'bough_{near(p)+1}')*t
order=sorted(range(NC),key=lambda i:KC[i][1])[:max(NS,int(NC*.7))];used=set();LIMBS=[]
for i in range(NS):
    a0=i/NS*tau+g.uniform(-.2,.2);tt=np.linspace(-.08,1.04,22);th=a0+TW*tt;off_=A_([wide(t)*.56 for t in tt]);y=BASEY+H_*tt;C=np.stack([np.sin(th)*off_,y,np.cos(th)*off_],1)+A_([lean(v) for v in y]);rs=A_([wide(t)*.60*g.uniform(.96,1.04) for t in tt])
    d=A_([np.sin(th[0]),-.25,np.cos(th[0])]);d[0]*=1.5;L=pick(.66,1.05,1.10)*g.uniform(.8,1.2)*(1.2 if abs(d[0])>.9 else .8);r0=rs[0]*.80;root,sd=crawl(C[0]+A_([d[0],0,d[2]])*r0*.4,d,L,lambda t,r0=r0:r0*.42*(1-t)**.8+.006,50+i*3+STAR,fall=.4,wander=.32);m=len(root);rr=r0*np.interp(np.linspace(0,1,m),[0,.12,.45,.8,1],[.95,.72,.44,.24,.08]);u=np.linspace(0,1,m)
    wr=A_([W1('tree_1')*(1-smooth(q,.10,.75))+rk(s)*smooth(q,.10,.75) for q,s in zip(u,sd)])
    e=C[-1];out=n_(A_([e[0],0,e[2]]));left=[k for k in order if k not in used];ks=min(left,key=lambda k:np.linalg.norm((n_((KC[k]-CC)*[1,0,1])-out))+.3*abs(KC[k][1]-CC[1]));used.add(ks);E=KC[ks];D=np.linalg.norm(E-e);b=bez([e,e+n_(C[-1]-C[-3])*D*.30,e*.45+E*.55+[0,-.05*D,0],E],16)[1:];b=b+.03*np.stack([np.sin(np.arange(15)*1.1+i),np.cos(np.arange(15)*.9+i)*.6,np.sin(np.arange(15)*1.3+2*i)],1)*np.linspace(0,1,15)[:,None]*pick(.6,1,1);rb=rs[-1]*np.interp(np.linspace(0,1,15),[0,.3,1],[.80,.52,.14]);wb=A_([boughW(E,smooth(t,.1,.7)) for t in np.linspace(0,1,15)])
    line=smoothline(np.vstack([root[::-1][:-1],C,b]),1.3);limb(line,np.r_[rr[::-1][:-1],rs,rb],np.vstack([wr[::-1][:-1],[treeW(t) for t in tt],wb]),pick(8,9,9),i);LIMBS.append((b,rb,E))
    for j in range(pick(2,2,3)):      # roots that fork off, and one that hangs in the gap
        k=int(m*(.18+.22*j));dd=n_(root[min(k+2,m-1)]-root[max(k-1,0)]);sw=n_(np.cross(dd,[0,1.,0]))*(1 if j%2 else -1);f_,fs=crawl(root[k],n_(dd+sw*g.uniform(.7,1.2)),L*(.62-.12*j),lambda t,q=rr[k]:q*.45*(1-t)+.004,200+i*7+j,fall=.6,wander=.8);h_=len(f_);w0=wr[k];limb(smoothline(f_,1.),rr[k]*np.interp(np.linspace(0,1,h_),[0,.5,1],[.72,.40,.10]),A_([w0*(1-smooth(q,0,.7))+rk(s)*smooth(q,0,.7) for q,s in zip(np.linspace(0,1,h_),fs)]),6,i+j)
tt=np.linspace(-.15,1.08,12);limb(A_([[0,BASEY+H_*t,0]+lean(BASEY+H_*t) for t in tt]),A_([wide(t)*.72 for t in tt]),A_([treeW(t) for t in tt]),10,3,tone=.6)      # what is seen between them is dark
for i in range(pick(5,7,6)):      # roots hanging down between the rocks
    a=i/7*tau+.4;p=A_([np.sin(a)*.05,BASEY-.02,np.cos(a)*(.10+.16*(i%3)/2)*pick(1,1.5,1.6)]);L=g.uniform(.35,.8)*BASEY*.8;y=np.linspace(0,1,12);C=p+np.c_[.03*np.sin(y*7+i)*y,-y*L,.03*np.cos(y*6+i)*y];limb(C,TR*np.interp(y,[0,.4,1],[.30,.16,.03]),np.repeat((W1('tree_1')*.7+rk(.5)*.3)[None],12,0),6,i,.85)
for k in range(NC):      # and a branch to every other head of leaves
    if k in used:continue
    b,rb,E=min(LIMBS,key=lambda q:np.linalg.norm(q[0][7]-KC[k])+.4*np.linalg.norm(q[2]-KC[k]));j=int(np.clip(np.argmin(np.linalg.norm(b-KC[k],axis=1))-4,3,9));e=b[j];D=np.linalg.norm(KC[k]-e);c=bez([e,e+n_(b[j+1]-b[j-1])*D*.35,e*.4+KC[k]*.6-[0,.03,0],KC[k]],10);limb(c,rb[j]*np.linspace(.8,.12/.8*.5,10),A_([boughW(E,smooth(j/14,.1,.7))*(1-t)+boughW(KC[k],.8)*t for t in np.linspace(0,1,10)]),6,k)
now('tree')
# ------------------------------------------------------------------ olive leaves: narrow, in pairs along a shoot, silver on one side
def olivepicture(n=1024,cols=()):
    from PIL import Image,ImageDraw
    r=np.random.default_rng(7);im=Image.new('RGBA',(n,n),tuple(int(v) for v in np.mean(cols,0)*.7)+(0,));D=ImageDraw.Draw(im);h=n//2
    for q in range(4):
        ox,oy=(q%2)*h,(q//2)*h;L=[];sh=lambda c,k:tuple(int(np.clip(v*k,0,255)) for v in c)+(255,)
        def shoot(p,a,l,m,s):
            pts=[p+A_([np.cos(a+b),np.sin(a+b)])*l*t for t,b in zip(np.linspace(0,1,7),np.linspace(0,s,7))];D.line([(ox+x*h,oy+y*h) for x,y in pts],fill=sh((104,92,70),1),width=max(2,int(h*.010)))
            for i in range(m):
                t=(i+.6)/m*6;j=min(5,int(t));c=pts[j]+(pts[j+1]-pts[j])*(t-j);f=np.arctan2(*(pts[j+1]-pts[j])[::-1])
                for sg in (-1,1):L.append((c,f+sg*r.uniform(.45,.95)*(1-.4*i/m),r.uniform(.15,.21)*(1-.30*i/m)))
            L.append((pts[-1],np.arctan2(*(pts[-1]-pts[-2])[::-1]),.16))
        b=A_([.5,.98]);u=-np.pi/2+r.uniform(-.08,.08);shoot(b,u,.80,9,r.uniform(-.25,.25));shoot(b+A_([0,-.12]),u-.62,.52,6,.35);shoot(b+A_([0,-.16]),u+.62,.52,6,-.35);L.sort(key=lambda v:-v[0][1])
        for c,a,l in L:
            d=A_([np.cos(a),np.sin(a)]);s=A_([-d[1],d[0]]);w=l*.115;e=lambda t,k:tuple(float(np.clip(z,.012,.988))*h+o for z,o in zip(c+d*l*t+s*w*k,(ox,oy)));T=A_(cols[r.integers(len(cols))],float);k=r.uniform(.82,1.18);up=[(0,0),(.2,.75),(.45,1.),(.75,.7),(1,0)];D.polygon([e(t,v) for t,v in up]+[e(t,-v) for t,v in up[::-1]],fill=sh(T,k*.90));D.polygon([e(t,v) for t,v in up]+[e(1,0),e(0,0)],fill=sh(T,k*1.12));D.line([e(0,0),e(.95,0)],fill=sh(T,k*1.26),width=max(1,n//420))
    f=FG.tag+'-leaves-c.png';im.save(f);FG.tex['leaves']=dict(c=f,unlit=1,mask=1,cut=.42,size=512,q=88)
olivepicture(1024,pick(((104,122,98),(132,148,122),(82,100,78),(154,168,146)),((90,114,82),(118,138,104),(66,90,60),(142,158,126)),((222,232,176),(246,244,196),(196,214,146),(255,250,214))))
def leafhead(c,r,n,W,seed,size):
    g=np.random.default_rng(seed);P=[];F=[];U=[];N=[];K=[]
    for i in range(n):
        y=1-2*(i+.5)/n;a=i*2.39996+seed;d=A_([np.sqrt(1-y*y)*np.cos(a),y,np.sqrt(1-y*y)*np.sin(a)]);rr=g.uniform(.55,1.);p=c+d*r*rr*[1,1 if y>0 else .60,1];o_=n_((c-CC)/CR+[0,.25,0]);ax=n_(d*.8+o_*.7+g.normal(size=3)*.38+[0,.35,0]);t=n_(np.cross(ax,g.normal(size=3)*.5+n_(np.cross(ax,A_([0,1,.01])))*0+d*0+A_([g.normal(),.2,g.normal()])));s=size*g.uniform(.8,1.25);q=g.integers(4);u0,v0=(q%2)*.5,(q//2)*.5;o=len(P);k0=np.clip(((p-CC)/CR)@A_([-.10,.60,.16])*.42+.40+.75*(rr-.78)+.34*(d@n_(A_([-.35,.9,.45])))+g.normal()*.07,0,1)
        for x_,y_ in ((-1,0),(1,0),(1,1),(-1,1)):
            P.append(p+t*x_*s*.5+ax*(y_-.30)*s);U.append((u0+.25+x_*.245,v0+.495-y_*.49));N.append(n_(d+[0,.5,0]));k=k0+.20*y_;c_=A_([1.,1.,1.])*(pick(.13,.12,.34)+pick(1.10,1.12,.84)*(np.clip(k,0,1.3)**pick(1.7,1.8,1.)))*g.uniform(.94,1.06)
            if STAR==3:w=smooth(P[-1][1]+.10*g.normal(),CC[1]+.10,CC[1]+.70)*.85;c_=c_*A_([.20,.34,.17])*(1-w)+A_([.56,.40,.10])*(.50+.42*k)*w;c_=c_+A_([.62,.34,.05])*(1-smooth(np.linalg.norm((P[-1]-CC)/CR),.35,.85))
            if STAR<3:c_=c_*(A_([.80,1.,.96])*(1-min(1,k))+A_([1.06,1.04,.94])*min(1,k))
            K.append(c_)
        F+=[(o,o+1,o+2),(o,o+2,o+3)]
    FG.put('silk|leaves',A_(P),A_(F),A_(U),W,np.clip(A_(K),0,1),A_(N))
for k,c in enumerate(KC):leafhead(c,CR*pick(.42,.35,.34)*np.random.default_rng(k).uniform(.86,1.18),pick(150,175,140),boughW(c,.75),60+k,pick(.27,.31,.36))
now('leaves')
exec(open(os.path.join(HERE,'wanderrocks_more.py')).read())
