# The Throne Sphinx of Phoenicia: python cherub.py STAR   (KEEP=1 keeps the carved solids, QUICK=1 leaves out the soft shading)
# One star: seated, pale limestone, wings close. Two: standing, ivory with gold leaf and blue glass. Three: a pair, cedar and ivory, joined by the king's empty seat with a lamp on it.
import bpy,sys,os,time,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from sphinx import *
from gear import *
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);SIT=STAR!=2
N1,N2,N3=Noise(6),Noise(14),Noise(29);A_=np.array
if SIT:HEADAT=(0,1.235,.165);HS=2.35;LAP=[([(.158,1.17,.055),(.168,1.06,.105),(.158,.95,.195),(.138,.83,.290)],[.040,.052],.020)];KIND='white'
else:HEADAT=(0,1.355,.515);HS=2.06;LAP=[([(.142,1.29,.430),(.152,1.20,.485),(.146,1.09,.565),(.128,.985,.630)],[.034,.047],.019)];KIND='double'
_c0=Crowned(HEADAT,HS,KIND,None);_b=seated if SIT else standing;_u=lambda p:join(_b(p),_c0.cloth(_c0.loc(p))*HS,.07)
LAP=(lambda p:flap(p,_u,1.19,.825,(.190,.130),(.046,.064),.024,.17,3.,.0034)) if SIT else (lambda p:flap(p,_u,1.31,.98,(.166,.114),(.040,.057),.029,.15,3.,.0032))
CR=Crowned(HEADAT,HS,KIND,LAP);loc=CR.loc
class Rig:      # the seated one's bones; at three stars there are two of them, the second's names begin with b_, and what stands between them
    def __init__(s):s.B=[];s.UP={};s.J={}
    def add(s,n,up,at):s.B.append(n);s.UP[n]=up;s.J[n]=A_(at,float)
P1=Rig();[P1.add(*[n,u,p]) for n,u,p in SEATJ] if SIT else None
if not SIT:
    P1=Beast();P1.J['neck']=A_((0,1.10,.40));P1.J['head']=A_((0,1.25,.43));P1.J['jaw']=A_((0,1.25,.47));TJ=TAILUP
    for i in range(5):P1.J[f'tail_{i+1}']=curve(TAILUP,6)[i]
ROOT=(.095,.86,-.02) if SIT else (.095,.94,.12);SPEC={1:SICKLE,2:SICKLE,3:TALL_}[STAR];WS={1:.86,2:1.02,3:1.04}[STAR]
for S,m in (('L',1),('R',-1)):
    E=curve(SPEC['E'],101);yaw=np.radians({1:52,2:58,3:50}[STAR])
    for i,k in enumerate((0,38,68)):P1.add(f'wing_{S}_{i+1}','chest' if i==0 else f'wing_{S}_{i}',A_(ROOT)*[m,1,1]+WS*A_([-E[k,0]*np.sin(yaw)*m,E[k,1],E[k,0]*np.cos(yaw)]))
_c=f'cb-solid{STAR}.pkl'
if os.environ.get('KEEP') and os.path.exists(_c):S_=pickle.load(open(_c,'rb'))
else:
    from concurrent.futures import ProcessPoolExecutor;import multiprocessing as mp
    h=A_(HEADAT);BOX=dict(body=(seated,(-.42,-.02,-.62),(.42,1.12,.52),.0075,{1:17000,3:14000}.get(STAR,0)) if SIT else (standing,(-.42,-.02,-1.02),(.42,1.27,.72),.0078,20000),tail=(seatedtail,(-.08,-.02,-.66),(.48,.24,.14),.0065,1900) if SIT else (standtail,(-.09,.16,-1.34),(.09,1.0,-.66),.006,1900),head=(CR,(-.31,h[1]-.66,h[2]-.62),(.31,h[1]+.86,h[2]+.17),.0038,{1:21000,2:23000,3:17500}[STAR]))
    def carve(k):return k,mesh(*BOX[k])
    with ProcessPoolExecutor(3,mp_context=mp.get_context('fork')) as ex:S_=dict(ex.map(carve,BOX));pickle.dump(S_,open(_c,'wb'))
(bv,bf),(tv,tf),(hv,hf)=[S_[k] for k in ('body','tail','head')]
if SIT:
    seg=dict(SEATSEG);J=P1.J
    for S,m in (('L',1),('R',-1)):seg[f'fore_{S}_1']=(J[f'fore_{S}_1'],J[f'fore_{S}_2']);seg[f'fore_{S}_2']=(J[f'fore_{S}_2'],J[f'fore_{S}_3']);seg[f'fore_{S}_3']=(J[f'fore_{S}_3'],J[f'fore_{S}_3']+[0,-.08,.10])
    bw=nearest(P1,bv,bf,seg,dict(hips=.30,spine=.19,chest=.19,neck=.12,fore_1=.095,fore_2=.070,fore_3=.060));tw=chainw(P1,tv,[f'tail_{i+1}' for i in range(5)],RING)
else:
    beast.SEG.update(neck=[(0,1.10,.40),(0,1.20,.42)],head=[(0,1.27,.43),(0,1.5,.45)]);bw=follow(P1,bv,bf);tw=chainw(P1,tv,[f'tail_{i+1}' for i in range(5)],TAILUP)
bone=lambda b,n:(lambda W:(W.__setitem__((slice(None),P1.B.index(b)),1),W)[1])(np.zeros((n,len(P1.B))))
def headw(v):      # the lappets lie on his breast: they go with the head at the top and with the chest below
    q=loc(v);k=smooth(-q[:,1],.075,.20)[:,None];return bone('head',len(v))*(1-k)+bone('chest',len(v))*k
hw=headw(hv);now('carved')
P=Rig();GAP=.66
if STAR==3:
    for pre in ('','b_'):
        for n in P1.B:
            if n=='root':
                if not pre:P.add('root',None,(0,0,0))
                continue
            P.add(pre+n,'root' if P1.UP[n]=='root' else pre+P1.UP[n],P1.J[n]+[GAP if pre else -GAP,0,0])
    P.add('seat','root',(0,.50,-.05));P.add('lamp','root',(0,.60,.06));P.add('flame','root',(.0,.70,.17))
else:P=P1
FG=Figure(f'c{STAR}',P.B,P.J);SM=Smith(FG,P.B);stuffs(FG.tex,seed=9,tarnish=.35,tag=FG.tag+'-')
IVORY,GOLD,CEDAR,LIME,LAPIS=(G_(206,168,114) if STAR==2 else G_(214,192,154)),G_(226,172,78),G_(142,82,43),G_(196,180,150),G_(34,72,118)
def both(mat,V,F,U,W,C,N):      # what is carved once and stands twice, facing the same way, the second a mirror of the first
    W=np.asarray(W)
    if W.ndim==1:W=np.repeat(W[None],len(V),0)
    if STAR!=3:FG.put(mat,V,F,U,W,C,N);return
    for pre in ('','b_'):
        Z=np.zeros((len(V),len(P.B)));mir=pre=='b_'
        for i in np.where(W.any(0))[0]:
            n=P1.B[i]
            if mir:n=n.replace('_L_','_#_').replace('_R_','_L_').replace('_#_','_R_')
            Z[:,P.B.index(n if n=='root' else pre+n)]+=W[:,i]
        if mir:FG.put(mat,V*[-1,1,1]+[GAP,0,0],F[:,::-1],U,Z,C,None if N is None else N*[-1,1,1])
        else:FG.put(mat,V-[GAP,0,0],F,U,Z,C,N)
# ------------------------------------------------------------------ what he is made of
def limestone(p):
    a=N1(p,2.4)+.4*N2(p,6);c=LIME*(1+.055*a[:,None])+A_([.02,.008,-.012])*N2(p,3.)[:,None];sp=.7*smooth(N3(p,80)+.5*N3(p,150),1.0,2.6)+.35*smooth(N2(p,20)+.3*N3(p,60),1.0,2.8);bed=np.sin((p[:,1]+.05*p[:,2]+.02*N1(p,3))*70+2.*N2(p,2.));return c*(1+.014*bed-.20*sp)[:,None],.0004*N3(p,60)-.0016*sp+.0003*N3(p,130)
def ivory(p):
    a=N1(p*[1,.35,1],3.)+.4*N2(p*[1,.4,1],8.);c=IVORY*(1+.05*a[:,None])*(1+A_([.0,-.02,-.05])*smooth(a,.2,1.4)[:,None]);cr=np.abs(N1(p*[1,.45,1]+3.,4.2)+(.12 if STAR==2 else .35)*N2(p,11)+(.05*N3(p,40) if STAR==2 else 0));w=smooth(N2(p+1.,2.2),*((-.9,.1) if STAR==2 else (.0,.9)));k=(1-smooth(cr,.006,.024))*w*(1.9 if STAR==2 else 1.);gr=np.sin((np.hypot(p[:,0],p[:,2])*160+7*N1(p*[1,.3,1],3.)));return c*(1+.012*gr-.34*k)[:,None],.0001*gr-.0008*k+.0002*N3(p,80)
def cedar(p):
    q=np.c_[p[:,0]+.03*N1(p,2.),p[:,1],p[:,2]+.03*N2(p,2.)];r=np.hypot(q[:,0]*1.1+.10,q[:,2]*.8-.22+.18*q[:,1]);g=r*250+3.0*N1(p*[1,.3,1],2.6)+.8*N2(p*[1,.3,1],7);u=(g/6.283)%1;ring=smooth(u,.35,.92)*(1-smooth(u,.93,1.));fib=N3(p*[1.,.10,1.],120);c=CEDAR*(1.06-.13*ring+.05*fib+.10*N2(p,2.4))[:,None]*(1+A_([.03,.0,-.05])*N1(p,3.)[:,None]);return c,.0003*fib-.0003*ring
def plates(p):      # scales over his breast: height, and how near an edge
    y=p[:,1]*13.5;x=np.arctan2(p[:,0],p[:,2]-.12)*3.7;row=np.floor(y);best=None
    for k in (0,1):
        r_=row+k;xx=(x+.5*(r_%2))%1-.5;yy=y-r_+.15;d=np.hypot(xx,np.minimum(yy,0) if False else yy-.45)*1.+0;i=(d<.62)&(yy<1.1);v=np.where(i,.62-d,-1);best=v if best is None else np.where(v>-.5,np.where(best>-.5,best,v),best)
    return np.clip(best,0,.62)/.62,np.exp(-(np.clip(best,0,1)/.055)**2)
def paint(parts,name,n,size,bumps):
    V=np.vstack([v for v,f,w in parts]);k=np.r_[0,np.cumsum([len(v) for v,f,w in parts])];F=np.vstack([f+a for (v,f,w),a in zip(parts,k)]);W=np.vstack([w for v,f,w in parts]);N=normals(V,F);m,i,uv=unwrap(V,F,n);Q,ok=spread(raster(uv,i,np.c_[V[m],N[m]].astype('f4'),n));p=Q[...,:3].reshape(-1,3).astype(float);nr=n_(Q[...,3:6].reshape(-1,3));q=loc(p);X,Y,Z=np.abs(q[:,0]),q[:,1],q[:,2];hd=name=='head';me=np.zeros(len(p));e=None
    under=smooth(-nr[:,1],-.1,.8)[:,None]
    if STAR==1:c,h=limestone(p);ro=np.full(len(p),.86);c=c*(1-.16*under)
    elif STAR==2:
        c,h=ivory(p);ro=np.full(len(p),.46);c=c*(1-.24*under)*(1-(A_([.10,.20,.34])*smooth(N1(p*[1,.7,1]+9.,2.6)+.5*N2(p,7),.1,1.3)[:,None]));leaf=smooth(N1(p+5.,3.4)+.5*N2(p,9)+.25*N3(p,30),.45,.65)*0
        if not hd:      # gold leaf on his paws and in patches; his breast in scales edged with gold, under a broad collar
            paws=np.maximum(np.exp(-((p[:,1]-.150)/.017)**6)*(np.abs(p[:,0])>.08)*((p[:,2]>.2)|(p[:,2]>-.80)),smooth(carved(p,.0052),.35,.6)*(1-smooth(p[:,1],1.0,1.06)))*1.15      # an anklet, and gold run into the cuts between his muscles
            paws=np.clip(paws,0,1.15);br=smooth(p[:,2]+.30*(p[:,1]-.80)-.300,.0,.02)*smooth(p[:,1],.60,.64)*smooth(1.12-p[:,1],0,.03);s_,ed=plates(p);h=h+br*(.0120*np.sqrt(np.clip(s_,0,1)));g=np.maximum(np.maximum(leaf*(1-br),paws*.85),br*np.clip(ed*1.3,0,1));c=c*(1-.18*br*(1-s_))[:,None]
        else:
            face=smooth(-CR.window(q),-.001,.002);cl=(1-face)*(Y<.030);st=smooth(-pleats(q),.55,.95);rim=np.exp(-((CR.window(q)-.0035)/.0024)**2)*(Y<.036);bd=np.exp(-((Y-.0405)/.0085)**8);cn=(Y>.050);g=np.maximum(np.maximum(rim,bd),cn*np.exp(-((walltop(q)+.004)/.006)**4));low=smooth(-q[:,1],.205,.212)*0;g=np.maximum(g,cl*.0+cl*st*.35)
        gd=np.clip(g,0,1)[:,None];c=c*(1-gd)+GOLD*(1+.08*N2(p,14)[:,None])*gd;me=gd[:,0]*.9;ro=ro*(1-gd[:,0])+.34*gd[:,0];h=h+.0006*gd[:,0]
    else:
        ci,hi=ivory(p);cc,hc=cedar(p);iv=np.ones(len(p)) if hd else smooth(p[:,2]+.42*(p[:,1]-.80)-.150+.018*N1(p,7)+.35*np.maximum(0,np.abs(p[:,0])-.115)*-1.6,-.004,.004)*smooth(p[:,1],.50,.515);k_=iv[:,None];c=ci*k_+cc*(1-k_);h=hi*iv+hc*(1-iv);ro=.50*iv+.46*(1-iv);c=c*(1-.22*under);ln=np.exp(-((iv-.5)/.3)**2);c=c*(1-.55*ln[:,None]);h=h-.0012*ln
    if hd:
        ball=(np.linalg.norm((q*[1,1,1]*0+np.c_[X,Y,Z]-A_([.030,0,.0015]))/A_([.0165,.0135,.0135]),axis=1)<1.10)*(np.abs(Y)<.0118)*(Z>.0);lip=np.exp(-((Y+.0665+.0)/.0065)**2)*smooth(.026-X,0,.004)*(Z>.0);br_=np.exp(-((Y-np.interp(X,[.0115,.027,.040,.052],[.0215,.0280,.0255,.0160]))/.0028)**2)*(X>.010)*(X<.053)*(Z>-.0);lid=np.exp(-((Y-np.interp(X,[.0115,.019,.030,.0415,.0515],[-.0015,.0073,.0099,.0072,-.001]))/.0020)**2)*(X>.0115)*(X<.052)*(Z>-.0)
        if STAR==1:c=c*(1-.10*br_-.14*lid)[:,None]
        else:
            ln=np.exp(-((Y-np.interp(X,[.0105,.019,.030,.0415,.053],[-.0032,-.0002,.0012,-.0004,-.0034]))/.0013)**2)*(X>.0105)*(X<.053)*(Z>-.0);dk=np.clip(.22*br_+.62*ln,0,.7)[:,None]      # blank, carved eyes: one thin line where the heavy lid meets them
            if STAR==2:wh=(face*(Y<.034))[:,None];c=c*(1-.34*wh)+GOLD*1.12*.34*wh;c=c*(1+.10*wh);me=np.maximum(me,wh[:,0]*.22)
            ink=A_([.30,.18,.07]);dk=dk*(1. if STAR==2 else .6);c=c*(1-dk)+ink*dk
            c=c*(1-.10*lip)[:,None]
        cl=(CR.window(q)>.001)*(Y<.030);pl=pleats(q)*cl      # the cloth is plain: only its folds show, dark in the hollows
        h=h+.0022*pl;c=c*(1+.06*pl-.26*smooth(-pl,.3,1.))[:,None]
        if STAR!=2:bd=np.exp(-((Y-.0405)/.0095)**8)[:,None];c=c*(1-bd)+c*({1:A_([.74,.68,.60]),3:A_([.62,.36,.20])}[STAR])*bd
    nm=height_normal(h.reshape(n,n),Q[...,:3],1.);cv=nd.gaussian_filter(h.reshape(n,n),6)-h.reshape(n,n);c=c.reshape(n,n,3)*(1-np.clip(cv*70,-.12,.42))[...,None];f=f'{FG.tag}-{name}';save(np.clip(c,0,1),f+'-c.png');save(nm,f+'-n.png');save(np.stack([np.ones(n*n),ro,me],-1).reshape(n,n,3),f+'-s.png');FG.tex[name]=dict(c=f+'-c.png',n=f+'-n.png',s=f+'-s.png',rough=1,metal=0,size=size,bumps=bumps,shine=512,q=88)
    both('silk|'+name,V[m],i,uv,W[m],np.ones(3),N[m]);now('painted '+name)
paint([(bv,bf,bw),(tv,tf,tw)],'body',2048,1024,768);paint([(hv,hf,hw)],'head',1536,768,512 if STAR==2 else 768)
# ------------------------------------------------------------------ the wings
def cell(base,ro,me=0.,edge=None,ribs=0):
    def f(x,v):
        c=np.broadcast_to(base,x.shape+(3,))*(1+.05*np.sin(v*31+x*3))[...,None];h=np.zeros_like(x);r=np.full_like(x,ro);m=np.full_like(x,me)
        if edge is not None:k=np.maximum(smooth(np.abs(x),.80,.84),smooth(v,.945,.955));k=np.maximum(k,ribs*np.exp(-(x/.07)**2));c=c*(1-k[...,None])+edge*k[...,None];h=h+3.*k;r=r*(1-k)+.32*k;m=m*(1-k)+.9*k
        return c,h,r,m
    return f
W0=A_([1.,1,1])
FG.tex['feather']=feathersheet(FG.tag+'-feather',[cell(W0*.98,.62 if STAR>1 else .86),cell(W0*.96,.40,0,GOLD,1) if STAR==2 else cell(W0*.94,.6 if STAR>1 else .86),cell(LAPIS,.20,0,GOLD,.6) if STAR==2 else cell(W0*.90,.6 if STAR>1 else .86),cell(GOLD,.34,.9) if STAR==2 else cell(W0*.92,.6 if STAR>1 else .86)],1024,{1:.55,2:.8,3:.8}[STAR])
rg=np.random.default_rng(5)
def tone(b,deep=.30,fade=None):
    def f(i,c,t):
        k=1+.05*np.sin(i*2.4+b.sum()*9);o=b*k*(1-deep+deep*smooth(t,.0,.45))[:,None]
        if fade is not None:u=smooth(c+.35*(1-t),.62,1.15)[:,None]*.85;o=o*(1-u)+fade*u
        return o
    return f
if STAR==1:rows=[(1.,18,.112,.0052,0,tone(LIME*.98)),(.62,16,.098,.0042,1,tone(LIME*1.02)),(.33,14,.090,.0040,2,tone(LIME*1.0))]
elif STAR==2:rows=[(1.,13,.128,.0090,1,tone(IVORY)),(.68,12,.112,.0065,2,tone(W0,.12)),(.43,11,.104,.0060,1,tone(IVORY)),(.23,10,.095,.0055,3,tone(W0,.2))]
else:rows=[(1.,16,.140,.0085,0,tone(IVORY,.30,CEDAR*1.15)),(.64,14,.122,.0065,1,tone(IVORY*1.02,.30,CEDAR*1.15)),(.40,13,.108,.0060,2,tone(IVORY*.98,.28,CEDAR*1.15)),(.20,12,.100,.0055,3,tone(IVORY*1.0,.26,CEDAR*1.05))]
for S in 'LR':
    C,rad,w_,nor=plumage(both,P1,S,SPEC,ROOT,WS,{1:52,2:58,3:50}[STAR],rows,'silk|feather',lean={1:.06,2:.10,3:.16}[STAR],cols=5 if STAR<3 else 3,seed=ord(S))
    inn=A_([-np.sign(nor[0])*.10,-.09,-.02]);C=np.vstack([C[0]+inn,C]);rad=np.r_[rad[0]*1.05,rad];w_=np.vstack([bone('chest',1),w_]);X,F,U,N=tube(C,rad,10,None,.62,u0=nor*0+A_([0,0,1.]));wv=np.vstack([np.repeat(w_,11,0),w_[[0]],w_[[-1]]]);tn={1:LIME,2:GOLD,3:IVORY}[STAR];cc=np.broadcast_to(tn,(len(X),3))*(.86+.16*(np.sin(U[:,1:2]*2*np.pi*13+U[:,0:1]*0)>-.4));both('metal|metal' if STAR==2 else 'silk|feather',X,F,U*[.22,.8]+[.78,.1] if STAR!=2 else U*[2,6],wv,cc,N)
BS=Surface(bv,bf,bw);HSf=Surface(hv,hf,hw);bt=cKDTree(bv)
onskin=lambda p:bw[bt.query(np.atleast_2d(p))[1]]
# ------------------------------------------------------------------ two stars: the broad collar, beads and a pendant; a gilt tail tuft and curls at his temples
if STAR==2:
    def ringat(y0,tilt,out,n=64):      # a line round his neck and breast, lying on the skin
        t_=BS.tree();o=[]
        for a in np.linspace(0,2*np.pi,n,endpoint=False):
            d=A_([np.sin(a),0,np.cos(a)]);c=A_([0,y0-tilt*(.5+.5*np.cos(a)),.40]);h=t_.ray_cast(tuple(c+d*.7),tuple(-d),.7);p=A_(h[0]) if h[0] is not None else c+d*.14;o.append(p+d*out)
        o=A_(o);o=nd.gaussian_filter1d(o,1.6,axis=0,mode='wrap');return np.vstack([o,o[:1]])
    RG=[ringat(y0,tl,.010) for y0,tl in ((1.085,.050),(1.045,.098),(.990,.165))]      # a flat collar, laid close: three gold wires with bars of ivory and gold between
    for i,L in enumerate(RG):X,F,U,N=tube(L,np.full(len(L),(.013,.010,.013)[i]),8,None,1.,cap=False);both('metal|metal',X,F,U*[1,30],np.repeat(onskin(L),9,0),GOLD,N)
    for i,n in ((0,46),(1,54)):
        at=lambda L,u:(lambda k:np.stack([np.interp(u*k[-1],k,L[:,j]) for j in range(3)],1))(tidy(L));u=(np.arange(n)+.5)/n;A,B_=at(RG[i],u),at(RG[i+1],u);out=n_((A+B_)/2-A_([0,1.05,.38]))
        for j in range(n):p=[A[j]*.88+B_[j]*.12,(A[j]+B_[j])/2+out[j]*.003,A[j]*.12+B_[j]*.88];X,F,U,N=tube(A_(p),np.array([.0095,.0115,.0095])*(1+.25*i),6,None,.6,u0=n_(np.cross(out[j],B_[j]-A[j])));g_=j%3==0;both('metal|metal' if g_ else 'silk|bar',X,F,U,onskin(p[1])[0],GOLD if g_ else IVORY*.86,N)
    FG.tex['bar']=dict(rough=.5,metal=0);L=RG[2]
    c=L[0]+[0,-.085,.018];SM.lathe([(-.010,.0),(-.010,.050),(.004,.052),(.010,.044),(.010,.030),(.017,.026),(.020,.0)],c,[0,.18,1.],'metal|metal',onskin(c),GOLD,22);b,q=boss(.024,60,1.);both('metal|metal',b*[1,1,.7]+c+[0,.003,.018],q,None,onskin(c)[0],GOLD*1.05,None)
    for m in (1,-1):      # his hair: gilt locks drawn back from the temple, between the band and the cloth
        for j in range(5):
            f_=j/4;L=CR.out(bez([[m*(.0745+.004*f_),.030,-.002-.014*j],[m*(.0875+.002*f_),-.020,-.004-.015*j],[m*(.0890+.004*f_),-.070+.012*f_,-.010-.015*j],[m*.0860,-.098+.018*f_,-.020-.014*j]],10));X,F,U,N=tube(L,np.interp(np.linspace(0,1,10),[0,.3,.8,1],[.014,.019,.017,.006]),8);both('metal|metal',X,F,U*[1,3],bone('head',1)[0],GOLD*(.86+.14*(j%2)),N)
    E=CR.out([[0,-.128,.0150],[0,-.160,.024]]) if False else None
# ------------------------------------------------------------------ three stars: the king's seat between them
if STAR==3:
    W=lambda b,n:FG.bone(b,n);n=768;yy,xx=np.mgrid[0:n,0:n]/n;px=np.stack([xx*.6,yy*1.2,xx*0+.05],-1).reshape(-1,3)
    def board(p):g=(p[:,0]*80+1.6*N1(p*[1,.22,1],3.)+.5*N2(p*[1,.2,1],8.));u=g%1;ring=smooth(u,.3,.92)*(1-smooth(u,.93,1.));fib=N3(p*[1,.07,1],110);p=p;return G_(144,78,40)*(1.08-.22*ring+.06*fib)[:,None],-.8*ring+.4*fib
    c,h=board(px);h=h.reshape(n,n);save(np.clip(c.reshape(n,n,3),0,1),FG.tag+'-board-c.png');gx=np.gradient(h,axis=1)*.35;gy=np.gradient(h,axis=0)*.35;save(n_(np.stack([-gx,gy,np.ones_like(h)],-1))*.5+.5,FG.tag+'-board-n.png');FG.tex['board']=dict(c=FG.tag+'-board-c.png',n=FG.tag+'-board-n.png',rough=.60,metal=0,size=512,bumps=512)
    c,h=ivory(px*[1.6,1.2,1]+[.3,.2,.4]);h=h.reshape(n,n);save(np.clip(c.reshape(n,n,3),0,1),FG.tag+'-bone-c.png');gx=np.gradient(h,axis=1)*900;gy=np.gradient(h,axis=0)*900;save(n_(np.stack([-gx,gy,np.ones_like(h)],-1))*.5+.5,FG.tag+'-bone-n.png');FG.tex['bone']=dict(c=FG.tag+'-bone-c.png',n=FG.tag+'-bone-n.png',rough=.48,metal=0,size=512,bumps=256)
    def block(c,s,mat,tn=W0,uv=1.6,bev=.012):
        c,s=A_(c,float),A_(s,float);X=[];F=[];N=[];U=[]
        for ax in range(3):
            for sg in (1,-1):
                a,b=[i for i in range(3) if i!=ax];o=len(X)
                g=[-1,-1+2*bev/s[a],1-2*bev/s[a],1];h_=[-1,-1+2*bev/s[b],1-2*bev/s[b],1]
                for i,u in enumerate(g):
                    for j,v in enumerate(h_):
                        p=np.zeros(3);p[a]=u*s[a]/2;p[b]=v*s[b]/2;e=(i in (0,3))+(j in (0,3));p[ax]=sg*(s[ax]/2-(bev*.35 if e==1 else bev*.62 if e==2 else 0));nn=np.zeros(3);nn[ax]=sg;nn[a]+=(.8*np.sign(u) if i in (0,3) else 0);nn[b]+=(.8*np.sign(v) if j in (0,3) else 0);X.append(p+c);N.append(n_(nn));U.append([p[a]*uv+.5,p[b]*uv+.5] if ax!=0 else [p[b]*uv+.5,p[a]*uv+.5])
                for i in range(3):
                    for j in range(3):k=o+i*4+j;F+=[(k,k+4,k+1),(k+1,k+4,k+5)] if (sg>0)==(ax!=1) else [(k,k+1,k+4),(k+1,k+5,k+4)]
        X,F,N,U=map(A_,(X,F,N,U));fn=normals(X,F);bad=(np.cross(X[F[:,1]]-X[F[:,0]],X[F[:,2]]-X[F[:,0]])*N[F].mean(1)).sum(1)<0;F[bad]=F[bad][:,::-1];FG.put(mat,X,F,U,'seat',tn,N)
    WD,IV='silk|board','silk|bone';w=.62;zf,zb=.26,-.34;sy=.52
    block((0,sy,(zf+zb)/2+.02),(w+.05,.060,zf-zb+.08),IV);block((0,sy+.036,(zf+zb)/2),(w-.06,.030,zf-zb-.02),WD,W0*1.05)      # the seat
    block((0,.27,zf-.045),(w-.10,.44,.035),WD);block((0,.075,zf-.03),(w-.06,.055,.050),WD,W0*.85);block((0,.27,zb+.03),(w-.08,.44,.03),WD,W0*.8);[block((m*(w/2-.07),.27,-.03),(.03,.44,.50),WD,W0*.85) for m in (1,-1)]
    for x in (-.115,.115):block((x,.29,zf-.026),(.012,.36,.012),IV,W0*.9)
    # the back: an arched cedar panel in an ivory frame carved with a twisted rope
    y0,ya,hw_=sy+.02,1.00,.235;arch=[(-hw_,y0)]+[(-hw_,y) for y in np.linspace(y0,ya,8)[1:]]+[(hw_*-np.cos(a),ya+.215*np.sin(a)) for a in np.linspace(0,np.pi,25)[1:-1]]+[(hw_,y) for y in np.linspace(ya,y0,8)]+[(x,y0) for x in np.linspace(hw_,-hw_,8)[1:]];arch=A_(arch);lean=lambda y:zb+.035-.10*(y-y0)
    R=np.c_[arch[:,0],arch[:,1],lean(arch[:,1])];nR=len(R);cen=A_([0,.86,lean(.86)]);X=[];U=[]
    for q in (1.,.86,.5,0.):
        for r in R:p=cen+(r-cen)*q;X.append(p+[0,0,.014*(q<.9)+.006]);U.append([p[0]*1.6+.5,p[1]*1.2])
    X=A_(X);F=A_([f for i in range(3) for j in range(nR-1) for k in [i*nR+j] for f in ((k,k+nR,k+1),(k+1,k+nR,k+nR+1))]);NN=normals(X,F);F=F if NN[:,2].mean()>0 else F[:,::-1];FG.put(WD,X,F,A_(U),'seat',W0,None);XB=X-[0,0,.05];FG.put(WD,XB,F[:,::-1],A_(U),'seat',W0*.8,None)
    for r_,o,k_ in ((.034,0,1),(.013,-.047,0)):
        L=cen+(R[:-7]-cen)*(1+o/.30);L[:,2]+=.012 if k_ else .024;k=tidy(L);t=np.linspace(0,k[-1],90);L=np.stack([np.interp(t,k,L[:,j]) for j in range(3)],1);X,F,U,N=tube(L,np.full(90,r_),10,(lambda v,a:.13*np.sin(3*a+v*150)) if k_ else None);FG.put(IV,X,F,U*[.4,3],'seat',W0*(1 if k_ else .92),N)
    # arms, ending in a scroll, on legs that are a lion's
    for m in (1,-1):
        x=m*(w/2+.005);X,F,U,N=tube(bez([(x,.80,zb+.02),(x,.79,-.10),(x,.77,.10),(x,.755,.22)],14),np.full(14,.036),12,None,1.25,u0=A_([1.,0,0]));FG.put(IV,X,F,U*[.4,1],'seat',W0,N)
        L=[(x,.755-.050+(.052*(1-a/14))*np.cos(a),.225+(.055*(1-a/14))*np.sin(a)) for a in np.linspace(0,11,46)];X,F,U,N=tube(L,np.interp(np.linspace(0,1,46),[0,1],[.026,.016]),10,None,1.7,u0=A_([1.,0,0]));FG.put(IV,X,F,U*[.4,1],'seat',W0*.97,N)
        b,q=boss(.022,60,1.);[FG.put(IV,b*[.7,1,1]+[x+sx*.036,.706,.226],q,b[:,:2]*3,'seat',W0) for sx in (1,-1)]
        block((x,.64,-.02),(.040,.26,.40),WD,W0*.95);X,F,U,N=tube(bez([(x,.72,.215),(x,.62,.250),(x,.56,.20)],8),np.full(8,.030),10);FG.put(IV,X,F,U*[.4,.5],'seat',W0,N)
        for z,f in ((zf+.0,1),(zb+.02,.9)):X,F,U,N=tube(bez([(x,sy+.02,z-.02),(x,.36,z+.055),(x,.22,z-.04),(x,.05,z+.02)],14),np.interp(np.linspace(0,1,14),[0,.25,.7,1],[.058,.054,.032,.036])*f,12);FG.put(IV,X,F,U*[.4,1.2],'seat',W0,N);vp,fp=S_.setdefault('paw',mesh(lambda p:paw(p,(0,.032,0),1.),(-.1,-.01,-.13),(.1,.11,.13),.006,1100));FG.put(IV,vp*f+[x,0,z+.045],fp,vp[:,[0,2]]*2+.5,'seat',W0)
        SM.lathe([(.0,.030),(.03,.034),(.05,.028),(.055,.044),(.085,.052),(.12,.048),(.145,.030),(.155,.0)],(m*(hw_+.05),.98,lean(.98)),[0,1,0],IV,'seat',W0,16);X,F,U,N=tube([(m*(hw_+.05),y,lean(y)) for y in np.linspace(sy,.99,12)],np.full(12,.026),10,lambda v,a:.10*np.sin(6*a));FG.put(IV,X,F,U*[.4,1.5],'seat',W0*.96,N)
    # the lamp: a pinched clay saucer, oil in it, one flame
    CL=G_(150,96,58);c0=A_([0,sy+.055,.05]);prof=[(.0,.0),(.0,.048),(.010,.052),(.020,.072),(.042,.104),(.056,.112),(.060,.106),(.046,.092),(.026,.066),(.018,.0)];A=np.linspace(0,2*np.pi,29);X=[];
    for y,r in prof:
        for a in A:pin=np.exp(-((a-np.pi)/.42)**2);k=r*(1-.0*pin);X.append(c0+[-np.sin(a+np.pi)*k*(1-.55*np.exp(-((((a+np.pi)%(2*np.pi))-np.pi)/.55)**2) if False else 1),y,np.cos(a)*k*(1+.42*np.exp(-(min(a,2*np.pi-a)/.38)**2)*(r>.08))])
    X=A_(X);F=A_([f for i in range(len(prof)-1) for j in range(28) for k in [i*29+j] for f in ((k,k+1,k+29),(k+1,k+30,k+29))]);NN=normals(X,F);o=((X-c0-[0,.03,0])*NN).sum(1)[:29*6].mean();F=F if o>0 else F[:,::-1];FG.put('hide|clay',X,F,None,'lamp',CL,None);FG.tex['clay']=dict(rough=.75,metal=0)
    X,F,U,N=tube(bez([c0+[0,.045,-.10],c0+[0,.085,-.16],c0+[0,.02,-.17],c0+[0,.012,-.09]],12),np.full(12,.011),8);FG.put('hide|clay',X,F,U,'lamp',CL*.95,N);b,q=boss(.070,60,.12);FG.put('hide|clay',b*[1,.12,1]+c0+[0,.036,0],q,None,'lamp',G_(70,40,16))
    FG.tex['flame']=dict(unlit=1,rough=1,metal=0,glow=[1.,.62,.18]);fc=c0+[0,.056,.142]
    for s_,tn in ((1.,A_([1.,.55,.12])),(.62,A_([1.,.90,.55]))):
        X,F,U,N=tube([fc+[0,y*s_*1.15,.004*np.sin(y*40)] for y in (0,.012,.030,.052,.078,.102,.120)],A_([.004,.013,.0195,.0185,.0120,.0050,.0004])*s_*1.25,9);FG.put('silk|flame',X+([0,.004,.009] if s_<1 else 0)*A_(1.),F,U,'flame',tn,N)
now('dressed')
def settle(n=14,far=.22):      # soft shadow where things meet; the wings move, so they leave none on the rest
    def tree(al):return bvh(np.vstack([q[0] for q in al]),np.vstack([q[1]+o for q,o in zip(al,np.r_[0,np.cumsum([len(q[0]) for q in al])[:-1]])]))
    al=[(k,q) for k,l in FG.p.items() for q in l if k!='silk|flame'];wing=lambda k,q:'feather' in k or (STAR==2 and np.asarray(q[4])[:,[i for i,b in enumerate(P.B) if 'wing' in b]].sum()>.5*len(q[0]))
    every=tree([q for k,q in al]);still=tree([q for k,q in al if not wing(k,q)])
    for k,l in FG.p.items():
        if k=='silk|flame':continue
        for i,q in enumerate(l):X,F,N,U,W,C=q;a=ambient(X,N,F,[every if wing(k,q) else still],n,far);l[i]=(X,F,N,U,W,np.asarray(C)*(.34+.66*np.clip(a*1.25,0,1))[:,None]**A_([1.,1.06,1.10]))
if not os.environ.get('QUICK'):settle()
if STAR==2:FG.tex['metal'].update(size=256,bumps=256);FG.tex['feather']['bumps']=384;FG.tex['body']['shine']=384      # inside the game's limit for pictures
else:FG.tex['body']['shine']=FG.tex['head']['shine']=256
FG.out();json.dump(dict(up=P.UP,order=P.B,gap=GAP),open(FG.tag+'-bones.json','w'));now('done')
