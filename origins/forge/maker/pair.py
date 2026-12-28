# Sheri and Hurri, the storm god's two bulls (Hittites), from their painting: python pair.py STAR   One clay bull, then two under a yoke, then day and night with the storm behind them
import bpy,os,sys,time,json,copy;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from cowhide import *
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);rng=np.random.default_rng(80+STAR)
LK={1:dict(hump=.045,ribs=.35,bone=.55,girth=1.10,leg=1.26,head=(0,1.10,.82),tilt=44.,hk=1.44,lap=1.15,face=1.25),2:dict(hump=.10,ribs=.25,bone=.6,girth=1.20,leg=1.34,head=(0,1.11,.86),tilt=46.,hk=1.44,lap=1.35,face=1.35),3:dict(hump=.17,ribs=.25,bone=.6,girth=1.24,leg=1.40,head=(0,1.07,.90),tilt=50.,hk=1.50,lap=1.35,face=1.6)}[STAR]
C=Cattle(LK);H=C.H;C.lines();GAP={1:0,2:.445,3:.52}[STAR];C.x=-GAP
B=list(C.B);UP=dict(C.UP);J={k:v+np.array([C.x*(k!="root"),0,0]) for k,v in C.J.items()};BOTH=[C]
if STAR>1:
    D_=copy.copy(C);D_.pre='b_';D_.x=GAP;BOTH.append(D_)
    for b in C.B[1:]:B.append('b_'+b);UP['b_'+b]=C.UP[b] if C.UP[b]=='root' else 'b_'+C.UP[b];J['b_'+b]=C.J[b]+[GAP,0,0]
def add(n,up,at):B.append(n);UP[n]=up;J[n]=np.array(at,float)
YZ=.57;yy_=np.linspace(1.0,1.75,300);YK=np.array([0,yy_[np.argmax(C.solid(np.c_[np.zeros(300),yy_,np.full(300,YZ)].astype(f4))>0)]+.030,YZ])
if STAR>1:add('yoke','root',YK)
if STAR==3:
    for i,x in enumerate((-.62,.02,.66)):add(f'cloud_{i+1}','root',(x,1.66+.22*(i==1),-.62))
    add('wheel','root',(.30,1.95,-.26))
    for i,p in enumerate([(-.52,2.02,-.56),(.70,1.92,-.58),(.12,2.16,-.64)]):add(f'bolt_{i+1}','root',p)
FG=Figure(f's{STAR}',B,J);X=[Hide(FG,c) for c in BOTH];SM=[Smith(x,x.C.B,1.4) for x in X];stuffs(FG.tex,seed=8,tarnish={1:1,2:.5,3:.35}[STAR],tag=FG.tag+'-');BRONZE=G_(214,150,70);ROPE=G_(170,128,76)
all_=lambda n,k:np.eye(len(B))[[B.index(n)]*k]
# ---------------------------------------------------------------- the hides
def spiral(y,z,c,r,turns,sg=1,w=.0085):
    dy,dz=y-c[0],z-c[1];R=np.hypot(dy,dz);a=np.arctan2(dy,dz)*sg/6.2832;p=r/turns;f=(R/p-a)%1;return np.exp(-((np.minimum(f,1-f)*p)/w)**4)*(R<r)*(R>.004)
def line(q,P,w=.0085,n=60):      # a painted stroke through points
    c=curve(np.array(P,float),n);d=cKDTree(c).query(q)[0];return np.exp(-(d/w)**4)
def fires(seed,roots):      # jagged lines that climb the hide
    r=np.random.default_rng(seed);P=[];W=[]
    def run(pts,w0,w1,fork=2):
        c=curve(pts,int(np.linalg.norm(np.diff(np.array(pts),axis=0),axis=1).sum()/.003));c=c+nd.gaussian_filter1d(r.normal(size=c.shape),4,axis=0)*.030+nd.gaussian_filter1d(r.normal(size=c.shape),14,axis=0)*.10
        for _ in range(4):e=C.solid(c.astype(f4));c=c-slope(C.solid,c,.006)*np.clip(e,-.05,.05)[:,None]*.9
        P.append(c);W.append(np.linspace(w0,w1,len(c)))
        if fork:
            for k in r.choice(np.arange(10,max(11,len(c)-14)),min(5,max(1,len(c)//30))):d=n_(c[min(k+8,len(c)-1)]-c[k])+r.normal(size=3)*.8;run([c[k],c[k]+d*.05,c[k]+d*r.uniform(.07,.17)],np.interp(k,[0,len(c)],[w0,w1])*.7,.001,fork-1)
    for a,w in roots:run(a,w,.0016)
    return cKDTree(np.vstack(P)),np.concatenate(W)
if STAR==3:
    LEGS=[([(.20,.09,.45),(.205,.22,.42),(.21,.38,.43),(.235,.54,.44),(.27,.72,.42)],.0070),([(.19,.09,-.50),(.19,.24,-.58),(.205,.42,-.64),(.23,.60,-.52),(.24,.76,-.48)],.0068)]
    ST=[fires(31,LEGS+[([(.29,.72,.40),(.30,.88,.24),(.27,1.04,.06),(.18,1.14,-.16)],.0075),([(.22,1.10,.40),(.27,.96,.42),(.25,.80,.52)],.006),([(.26,.76,-.44),(.25,.92,-.56),(.18,1.05,-.70)],.006),([(.29,.90,.05),(.27,.76,-.10),(.22,.66,-.16)],.005)]),fires(37,LEGS+[([(.28,.74,.40),(.28,.90,.30)],.005)])]
def stars(p,n,seed):
    r=np.random.default_rng(seed);q=r.uniform((0,0,-1.1),(.55,1.7,1.5),(n,3));q=q[np.abs(C.solid(q.astype(f4)))<.012];b=r.random(len(q))**2.2;k,i=cKDTree(q).query(p,distance_upper_bound=.03);i=np.minimum(i,len(q)-1);return np.where(np.isfinite(k),k,9),b[i],r.random(len(q))[i]
GL={}      # what shines by itself: the fire in the hide
def paint(which):
    def f(p,n,kind):
        x,y,z=p.T;hl=C.i(p.astype(f4)).astype(float);skin=kind==0;hd=smooth(hl[:,2],-.02,.05)*(hl[:,1]>-.17);h=np.zeros(len(p));h[skin]=-np.clip(C.solid(p[skin].astype(f4)),-.007,.007)
        fur=N1(p*[150,38,60],1.)*.5+N2(p*[80,24,40],1.)*.5;h+=(.00015 if STAR==1 else .0005)*fur*np.where(skin,1,.3)+.0007*N3(p,46)*(STAR>1)+.0010*N2(p,21)*skin*(STAR>1);wr=np.abs(N3(p*14,1.))+.3*N1(p,40);h-=(.0006 if STAR==1 else .0013)*np.exp(-(wr/.16)**2)*skin
        nose=np.exp(-((hl[:,2]-.425)/.050)**2)*(hl[:,1]>-.16)*(hl[:,2]>.31)*skin+(kind==2)*smooth(hl[:,2],.29,.36);nose=np.clip(nose,0,1);eye=np.clip(np.exp(-(np.linalg.norm((np.abs(hl)-[.095,.010,.150])/[.034,.026,.034],axis=1))**2)*(hl[:,1]>-.1)*skin,0,1);leg=smooth(-y,-.62,-.34);low=smooth(-y,-.36,-.10);dark=smooth(N1(p,2.3)+.5*N2(p,6.1),-.8,1.2);ear=(np.abs(hl[:,0])>.15)*(hl[:,2]<.09)*(hl[:,2]>-.14)*(hl[:,1]<.03)*(hl[:,1]>-.16)
        if STAR==1:      # burnished red clay, painted in white
            c=np.ones((len(p),3))*G_(188,72,40);c=mixc(c,G_(132,44,26),dark*.75);c=mixc(c,G_(222,104,60),smooth(N3(p,3.3)+.4*N1(p,9),.2,1.6)*.5);c=mixc(c,G_(120,42,26),nose*.35+eye*.5);q=np.c_[y,z];S=lambda P,w=.0085:line(q,P,w);m=np.zeros(len(p));side=smooth(np.abs(n[:,0]),.12,.30)*~((hl[:,2]>-.06)&(hl[:,1]>-.17))
            for t in (spiral(y,z,(.915,.235),.108,3.2),spiral(y,z,(.905,-.575),.140,3.4,-1),spiral(y,z,(.700,.40),.072,2.4,1,.0075),S([(1.17,.12),(1.02,.085),(.86,.075),(.66,.11)]),S([(1.17,.085),(1.02,.045),(.86,.035),(.64,.07)],.0065),S([(1.16,-.10),(1.05,-.07),(.93,-.05),(.80,-.06),(.70,-.09)],.0075),S([(1.15,-.36),(1.02,-.35),(.86,-.375),(.72,-.36)]),S([(1.15,-.40),(1.02,-.39),(.86,-.415),(.74,-.395)],.0065),
                S([(1.09,-.68),(1.10,-.55),(1.05,-.44)],.0075),S([(1.18,.30),(1.10,.38),(1.04,.36)],.008),S([(1.22,.50),(1.02,.50),(.84,.60),(.70,.66)]),S([(1.20,.55),(1.02,.55),(.86,.645)],.0065),S([(1.14,.62),(1.0,.62),(.90,.69)],.008),S([(.62,-.72),(.60,-.60),(.62,-.46)],.008),S([(.585,-.74),(.565,-.62),(.585,-.48)],.0065),S([(.55,.30),(.545,.38),(.56,.47)],.008),S([(.52,.29),(.515,.38),(.53,.46)],.0065),S([(.47,.42),(.34,.40),(.22,.40)],.007),S([(.50,-.56),(.36,-.64),(.22,-.61)],.007),S([(.25,.28),(.245,.36),(.25,.46)],.007),S([(.25,-.70),(.245,-.60),(.25,-.50)],.007)):m=np.maximum(m,t)
            r=np.hypot((y-.905)/1.5,z+.215);m=np.maximum(m,np.exp(-((r-.055)/.0075)**4));m=np.maximum(m,np.exp(-((r-.028)/.006)**4));m*=side
            u,v=np.abs(hl[:,0]),hl[:,2];fc=(hl[:,1]>-.03)*(hl[:,2]>.0);a=np.arctan2(hl[:,0],v-.190);ry=np.hypot(hl[:,0],v-.190);st=np.exp(-((np.abs(np.sin(a*4))*ry)/.0052)**4)*(ry<.050);bars=sum(np.exp(-((v-k)/.0055)**4)*(u<w) for k,w in ((.255,.034),(.280,.040),(.305,.036)));rim=np.exp(-((np.hypot((u-.092)/1.1,v-.155)-.052)/.0065)**4)*(u<.125);m=np.maximum(m,np.maximum(np.maximum(st,bars),rim*.9)*fc)
            m*=smooth(N2(p,34)+.5*N1(p,80)+1.9,.15,.75);m=np.clip(m,0,1);c=mixc(c,G_(240,226,204),m*.93);h+=.0010*m;crk=np.abs(N1(p,9)+.4*N3(p,23));c=c*(1-.30*np.exp(-(crk/.035)**2))[:,None];h-=.0012*np.exp(-(crk/.03)**2);c=mixc(c,G_(96,56,40),low*.35)
        elif STAR==2 and which==0:
            c=np.ones((len(p),3))*G_(238,226,206);c=mixc(c,G_(196,172,140),dark*.55);c=mixc(c,G_(150,112,78),smooth(N2(p,4.6)+.55*N1(p,13)+.3*N3(p,31),.7,1.8)*.55);c=mixc(c,G_(176,138,102),leg*.35+low*.35);c=mixc(c,G_(176,128,108),nose*.75);c=mixc(c,G_(92,66,52),eye*.6);c=mixc(c,G_(214,160,140),ear*smooth(n[:,2],-.1,.5)*.6);c=mixc(c,G_(148,120,94),smooth(.86-y+.05*N1(p,8),0,.25)*(np.abs(x)<.07)*(z>.4)*.35)
        elif STAR==2:
            c=np.ones((len(p),3))*G_(58,52,54);c=mixc(c,G_(32,28,32),dark*.7);c=mixc(c,G_(98,80,70),smooth(N2(p,4.6)+.55*N1(p,13),.6,1.9)*.55);c=mixc(c,G_(86,66,54),leg*.30+low*.35);c=mixc(c,G_(118,96,86),nose*.65);c=mixc(c,G_(20,16,18),eye*.6);c=mixc(c,G_(118,84,76),ear*smooth(n[:,2],-.1,.5)*.6)
        else:
            t_,w_=ST[which];d,i=t_.query(p,distance_upper_bound=.09);i=np.minimum(i,len(w_)-1);d=np.where(np.isfinite(d),d,1.);w=w_[i]
            if which==0:      # day: bronze gold with the sun coming through
                c=np.ones((len(p),3))*G_(170,102,34);c=mixc(c,G_(74,38,16),dark*.85);c=mixc(c,G_(232,160,64),smooth(N3(p,3.6)+.5*N1(p,10),.2,1.6)*.6);c=mixc(c,G_(70,38,20),smooth(N2(p,9)+.4*N3(p,24),.5,1.7)*.5);c=mixc(c,G_(120,72,40),nose*.5);c=mixc(c,G_(40,20,12),eye*.6);A_,B_,C_=G_(236,104,20),G_(255,190,70),G_(255,246,206)
            else:      # night: the open sky
                nb=lambda s_,a,b,o=0:smooth(N1(p+o,s_)+.55*N2(p+o,s_*2.3)+.3*N3(p+o,s_*5.1),a,b);c=np.ones((len(p),3))*G_(12,14,34);c=mixc(c,G_(26,58,150),nb(1.9,.0,1.8)*.72);c=mixc(c,G_(54,110,210),nb(2.7,1.,2.2,7.7)*.5);c=mixc(c,G_(5,6,16),nb(3.6,.5,1.7,1.4)*.7);dim=1-.75*np.clip(nose+eye,0,1);c=mixc(c,G_(58,66,92),nose*.5)
                for num,sz,sd,br in ((150000,.0024,4,.8),(46000,.0042,5,1.),(12000,.0075,6,1.)):dd,b,t=stars(p,num,sd);g=np.exp(-(dd/(sz*(.55+.7*b)))**2)*br*dim*skin;col=np.where((t<.5)[:,None],G_(255,196,110),G_(206,224,255));c=c*(1-g[:,None])+col*g[:,None];c+=col*(.10*np.exp(-(dd/(sz*3.4))**2)*dim*skin)[:,None]*(sz>.003)
                A_,B_,C_=G_(24,70,220),G_(96,170,255),G_(226,242,255)
            fd=(1-hd*.8)*(1-ear);GL[which]=(A_*np.exp(-(d/(w*4.5))**2)[:,None]*.55+B_*np.exp(-(d/(w*1.5))**2)[:,None])*fd[:,None];c=mixc(c,A_,np.exp(-(d/(w*3.8))**2)*.62*fd);c=mixc(c,B_,np.exp(-(d/(w*1.3))**2)*fd);c=mixc(c,C_,np.exp(-(d/(w*.6))**2)*fd);h-=.004*np.exp(-(d/(w*1.3))**2)
        hv=kind==1
        if hv.any():
            t=np.clip(y/.10,0,1);b=.5+.5*np.sin(y*520+2*N1(p,20));base={(1,0):(146,104,76),(2,0):(170,134,98),(2,1):(104,84,68),(3,0):(206,140,62),(3,1):(150,140,140)}[(STAR,which)];ch=G_(*base)*np.ones((len(p),3));ch=mixc(ch,ch*.55,smooth(t,.45,1.)*.7)*(1-.14*b)[:,None]*(1+.10*N3(p,24))[:,None]*(1+.07*N2(p*[90,8,90],1.))[:,None];c=np.where(hv[:,None],ch,c);h=np.where(hv,.0009*b,h)
        return np.clip(c,0,1),h
    return f
def hides(parts,n,size,rough,lift):      # one unwrapped side serves both animals: they share their relief and each has its own colours. The head is given more room than the body
    V=np.vstack([q[0] for q in parts]);o=np.r_[0,np.cumsum([len(q[0]) for q in parts])];F=np.vstack([q[1]+k for q,k in zip(parts,o)]);N=np.vstack([q[2] for q in parts]);W=np.vstack([q[3] for q in parts]);K=np.concatenate([np.full(len(q[0]),q[4],float) for q in parts]);Z=np.vstack([q[0]*q[5]+[3*i,0,0] for i,q in enumerate(parts)])
    m,i,uv=unwrap(Z,F,n);now('unwrapped');Q,ok=spread(raster(uv,i,np.c_[V[m],N[m],K[m]],n));p=Q[...,:3].reshape(-1,3);nr=n_(Q[...,3:6].reshape(-1,3));k=np.round(Q[...,6].reshape(-1))
    for a,x in enumerate(X):
        c,h=paint(a)(p,nr,k);h=h.reshape(n,n);c=c.reshape(n,n,3);cv=nd.gaussian_filter(h,n/220)-h;c=c*(1-np.clip(cv*70,-.12,.45))[...,None];f=f'{FG.tag}-hide{a}';save(np.clip(c,0,1),f+'-c.png')
        if a==0:save(height_normal(h,Q[...,:3],1.),FG.tag+'-hide-n.png')
        if STAR==3 and a==0:save(np.clip(GL[0].reshape(n,n,3)+c*.16,0,1),f+'-e.png')
        FG.tex[f'hide{a}']=dict(c=f+'-c.png',n=FG.tag+'-hide-n.png',metal=0,size=size,bumps=size,rough=rough,q=88,**({} if not lift else {'e':f+'-e.png'} if a==0 else {'lift':lift[a]}));s_=lambda P:(1+.10*N1(P+a,1.7)+.06*N2(P+a,4.))[:,None]*np.ones(3);R=V[m]*[-1,1,1];x.put(f'hide|hide{a}',V[m],i,uv,W[m],s_(V[m]),N[m]);x.put(f'hide|hide{a}',R,i[:,::-1],uv,C.mirror(W[m]),s_(R),N[m]*[-1,1,1]);x.all=[(V,F),(V*[-1,1,1],F[:,::-1])];now(f'painted {a}')
keep_h=lambda m:lambda c:(lambda q:(q[:,2]>-.075-m)&(q[:,1]>-.17-m)&(np.abs(q[:,0])<.34))(C.i(c.astype(f4)))
nb,nh,nj,nf={1:(14500,6200,650,720),2:(9400,4700,420,430),3:(9000,4700,420,430)}[STAR]
b=half(C.solid,(0,.0,-1.0),(.56,1.75,1.40),.0078,nb,keep=lambda c:~keep_h(-.008)(c));hd=half(C.solid,(0,.35,.50),(.50,1.50,1.50),.0052,nh,keep=keep_h(0));jw=half(C.jaw,(0,.35,.60),(.24,1.3,1.46),.007,nj);now('carved')
hoof=lambda fr:half(lambda p:C.hoof(p,fr),(.05,-.012,.22) if fr else (.05,-.012,-.75),(.36,.17,.56) if fr else (.36,.17,-.40),.0046,nf,mid=False)
hf,hb=hoof(True),hoof(False);wb,wh=C.weights(b[0]),C.weights(hd[0]);jt=smooth(C.i(jw[0].astype(f4))[:,2:3].astype(float),.03,.10);x0=X[0];wj=x0.bone('jaw',len(jw[0]))*jt+x0.bone('head',len(jw[0]))*(1-jt)
hides([(*b,wb,0,1.),(*hd,wh,0,1.5),(*jw,wj,2,1.2),(*hf,x0.bone('fore_L_4',len(hf[0])),1,1.),(*hb,x0.bone('hind_L_4',len(hb[0])),1,1.)],1536,{1:1024,2:896,3:928}[STAR],{1:.46,2:.66,3:.55}[STAR],[.42,1.] if STAR==3 else None)
TR=x0.tree();HF=np.vstack([hd[0],hd[0]*[-1,1,1]]);HFf=np.vstack([hd[1],hd[1][:,::-1]+len(hd[0])]);HN=np.vstack([hd[2],hd[2]*[-1,1,1]]);HW=np.vstack([wh,C.mirror(wh)]);BF=np.vstack([b[0],b[0]*[-1,1,1]]);BFf=np.vstack([b[1],b[1][:,::-1]+len(b[0])]);BN=np.vstack([b[2],b[2]*[-1,1,1]]);BW=np.vstack([wb,C.mirror(wb)])
AV=np.vstack([BF,HF]);AF=np.vstack([BFf,HFf+len(BF)]);AW=np.vstack([BW,HW]);KT=cKDTree(AV);MV=np.vstack([HF,jw[0],jw[0]*[-1,1,1]]);MF=np.vstack([HFf,jw[1]+len(HF),jw[1][:,::-1]+len(HF)+len(jw[0])]);q=C.i(HF.astype(f4)).astype(float)
def wat(P):return AW[KT.query(P)[1]]
def onto(P,out):      # points laid on the skin, held off it by out
    P=np.asarray(P,float)
    for _ in range(6):e=C.solid(P.astype(f4));P=P-slope(C.solid,P,.006)*np.clip(e-out,-.04,.04)[:,None]*.9
    return P
# ---------------------------------------------------------------- eyes, hair, tail
for a,x in enumerate(X):
    gl={1:None,2:None,3:[[1.,.55,.10],[.25,.60,1.]][a]}[STAR];FG.tex[f'eye{a}']=dict(rough=.12,metal=0,**({'glow':gl} if gl else {}))
    for m in (1,-1):r_=C.k['hk']*.0225;e,ef=boss(r_,220,1.);zz=(e/r_)@n_(np.array([m*.72,.05,.70]));x.put(f'silk|eye{a if STAR==3 else 0}',C.o((m*.086,.012,.151))+e,ef,None,'head',np.where((zz>.88)[:,None],G_(10,7,6),np.where((zz>.52)[:,None],G_(150,84,36),G_(196,170,140) if STAR==1 else G_(60,36,26))) if STAR<3 else np.ones(3)*[G_(255,190,80),G_(150,200,255)][a])
    DK=[{1:G_(150,58,34),2:G_(255,246,228),3:G_(160,84,24)}[STAR],{2:G_(52,44,46),3:G_(26,46,130)}.get(STAR)][a];TP=[{1:G_(204,96,54),2:G_(255,255,250),3:G_(255,190,84)}[STAR],{2:G_(108,88,78),3:G_(96,150,240)}.get(STAR)][a]
    if STAR==2:
        poll=smooth(q[:,1],.030,.055)*smooth(.105-np.abs(q[:,0]),0,.03)*smooth(.115-q[:,2],0,.04);k=x.coat(HF,HFf,HN,HW,poll,.030,lambda p:C.R@np.array([np.sign(p[0]+.001)*.45,.25,.8]),(.075,.115),(.036,.050),DK,TR,5+a,tip=TP,lift=.40,fall=.6,rows=5,sides=5,curl=.35)
        ridge=smooth(BN[:,1],.35,.7)*smooth(.10-np.abs(BF[:,0]),0,.05)*smooth(BF[:,2],.20,.42)*(BF[:,1]>.95);x.coat(BF,BFf,BN,BW,ridge,.040,lambda p:np.array([np.sign(p[0])*.5,.1,-1.]),(.07,.11),(.030,.044),DK,TR,8+a,tip=TP,lift=.30,fall=.35,rows=5,sides=5,curl=.3)
    tl=curve([np.array([0,1.10,-.74])]+[C.J[f'tail_{i}'] for i in range(1,6)]+[np.array(C.tip)],22);Xt,Ft,Ut,Nt=tube(tl,np.interp(np.linspace(0,1,22),[0,.12,.5,1],[.050,.040,.027,.020])*C.k['leg'],8);x.put('silk|hair',Xt,Ft,Ut*[2,5],C.tailw(Xt),DK*1.0,Nt)
    for i in range(14 if STAR<3 else 11):g_=i*2.4;u=(i%7)/7;p=tl[16]*(1-u)+tl[21]*u;nn=np.array([np.cos(g_),0,np.sin(g_)]);x.lock(p+nn*.012,nn,np.array([0,-1.,-.06]),rng.uniform(.14,.22),rng.uniform(.042,.056),x.bone('tail_5',1)[0],DK*rng.uniform(.9,1.15),None,i,6,5,lift=.42*(1-u*.5),fall=.25,tip=TP)
now('hair')
# ---------------------------------------------------------------- horns
o=lambda *P:[tuple(H+np.array(v)) for v in P];r0=C.o((.105,.046,.008))-H
HP={1:o(r0*[.7,1,1],r0+[.075,-.004,.012],r0+[.165,.028,.030],r0+[.225,.095,.035],r0+[.245,.185,.020]),2:o(r0*[.7,1,1],r0+[.080,-.010,.015],r0+[.175,.020,.035],r0+[.225,.110,.040],r0+[.215,.225,.020],r0+[.175,.325,.0]),3:o(r0*[.7,1,1],r0+[.10,-.016,.02],r0+[.215,.020,.050],r0+[.275,.145,.060],r0+[.262,.310,.030],r0+[.190,.470,.0])}[STAR];HR={1:[.070,.066,.056,.036,.004],2:[.078,.074,.064,.050,.032,.004],3:[.090,.086,.076,.060,.038,.003]}[STAR]
for a,x in enumerate(X):
    if STAR<3:
        def tone(v,P):c=np.ones((len(v),3))*(G_(222,196,160) if a==0 else G_(206,176,138));c=mixc(c,G_(118,76,50),smooth(v,.62,.86)*.9);c=mixc(c,G_(150,110,80),(1-smooth(v,.05,.25))*.6);return mixc(c,G_(132,96,68),smooth(N1(P,18)+.5*N2(P,44),.5,1.4)*.5)
        x.horn(HP,HR,'silk|horn',tone,14,22,(2,1.))
    else:x.horn(HP,HR,'metal|metal',lambda v,P:(G_(255,196,98) if a==0 else G_(214,218,232))*(1-.45*(1-smooth(v,0,.25)))[:,None]*(1+.08*N1(P,9))[:,None],16,24,(2,3))
# ---------------------------------------------------------------- one star: the rope halter
def ring(cc,ax,out,V=MV,F=MF,n=56):return ringed(C,np.asarray(cc,float),ax,out,V,F,n)[0]
def rope(a,P,r,W='head',tn=ROPE,closed=None):SM[a].bead(np.array(P),r,'silk|leather',tn,X[a].bone(W,len(P)) if isinstance(W,str) else W,7,closed,twist=70)
def halter(a,r,tn=ROPE):
    nz=C.R@np.array([0,0,1.]);R=ring(C.o((0,-.045,.285)),nz,r*.6);rope(a,R,r,tn=tn,closed=True)
    for m in (1,-1):
        P=onto([C.o(v) for v in [(m*.074,-.060,.285),(m*.098,-.058,.22),(m*.112,-.055,.15),(m*.112,-.050,.09)]],r*.6);rope(a,curve(P,16),r,tn=tn)
        P=onto([C.o(v) for v in [(m*.112,-.050,.09),(m*.100,-.10,.06),(m*.070,-.15,.06)]],r*.6);rope(a,curve(P,12),r,tn=tn);x=X[a];e,ef=boss(r*2.1,60,.8);x.put('silk|leather',C.o((m*.112,-.052,.095))+e,ef,None,'head',tn)
        e,ef=boss(r*2.0,60,.8);x.put('silk|leather',onto([C.o((m*.080,-.055,.285))],r*.7)[0]+e,ef,None,'head',tn)
    P=onto([C.o(v) for v in [(.115,.040,.055),(.07,.075,.065),(0,.085,.070),(-.07,.075,.065),(-.115,.040,.055)]],r*.6);rope(a,curve(P,26),r,tn=tn)
    for m in (1,-1):      # turned twice about each horn
        c=curve(np.array(HP)*[m,1,1],60)
        for k in (12,17):d=n_(c[k+1]-c[k]);u=n_(np.cross(d,[0,0,1.]));v=np.cross(d,u);t=np.linspace(0,2*np.pi,22);rr=np.interp(k/59,np.linspace(0,1,len(HR)),HR)+r*.5;rope(a,c[k]+rr*(np.cos(t)[:,None]*u+np.sin(t)[:,None]*v),r,tn=tn,closed=True)
def neckrope(a,r,cc=(0,.99,.60),ax=(0,-.10,1.),tn=ROPE):
    R=ring(cc,ax,r*.6,AV,AF,72);R=onto(R,r*.6);R=nd.gaussian_filter1d(R[:-1],1.2,axis=0,mode='wrap');R=np.vstack([R,R[:1]]);w=wat(R);w=nd.gaussian_filter1d(w[:-1],2.5,axis=0,mode='wrap');w=np.vstack([w,w[:1]]);rope(a,R,r,w,tn,True);return R,w
if STAR==1:
    halter(0,.0125);R,w=neckrope(0,.0135,(0,1.0,.63),(0,.42,1.));k=np.argmin(R[:,1]);
    for i in range(5):P=R[k]+np.array([[0,.01,0],[.01*(i-2),-.05,.02],[.014*(i-2),-.10-.012*(i%3),.012]]);SM[0].bead(curve(P,8),.006,'silk|leather',ROPE*rng.uniform(.8,1.1),np.repeat(w[k][None],8,0),5)
# ---------------------------------------------------------------- the yoke
if STAR>1:
    def yk(mat,P,F,U,c,N=None):FG.put(mat,P,F,U,'yoke',c,N)
    class Y_:      # so Smith can write to the yoke
        put=staticmethod(lambda mat,P,F,U=None,W=None,C=None,N=None:FG.put(mat,P,F,U,'yoke',C,N));bone=staticmethod(lambda n,k:FG.bone('yoke',k))
    SY=Smith(Y_,B,1.4);L=GAP+.36;WD=G_(168,112,66) if STAR==2 else G_(150,92,44)
    t=np.linspace(-L,L,49);hang=.050*np.cos(np.clip(np.abs(np.abs(t)-GAP)/.24,0,1)*np.pi/2)**2;C_=np.c_[t,YK[1]+.020+hang-.02,np.full(49,YK[2])];rad=.066-.010*np.exp(-((np.abs(t)-GAP)/.16)**2)+.0035*N1(C_,7);P,F,U,N=tube(C_,rad,14,lambda v,a:.05*np.cos(5*a+3*np.sin(v*9)),1.);tn=WD*(1+.13*N2(P*[4,30,30],1.))[:,None];yk('silk|wood' if STAR==2 else 'metal|engraved',P,F,U*[1.,9],tn if STAR==2 else BRONZE*.92*np.ones((len(P),1)),N)
    for s_ in (-1,1):
        SY.lathe([(-.010,.0),(-.010,.070),(.004,.080),(.050,.080),(.064,.068),(.064,.0)],(s_*(L-.05),YK[1]+.02,YK[2]),(s_,0,0),'metal|metal','yoke',BRONZE,16)
    if STAR==2:
        for cx in (0,-GAP-.20,-GAP+.20,GAP-.20,GAP+.20):      # rope bound round the bar
            for i in range(5 if cx==0 else 3):SY.lathe([(-.012,.064),(-.008,.077),(0,.082),(.008,.077),(.012,.064)],(cx+(i-(2 if cx==0 else 1))*.022,YK[1]+.02,YK[2]),(1,.06*(-1)**i,0),'silk|leather','yoke',ROPE*rng.uniform(.8,1.05),14)
        P,F,U,N=tube(curve([(0,YK[1]+.10,YK[2]+.01),(0,YK[1]-.18,YK[2]+.02),(.01,YK[1]-.52,YK[2]+.05)],14),np.interp(np.linspace(0,1,14),[0,.5,1],[.050,.046,.034]),10,lambda v,a:.06*np.cos(4*a));yk('silk|wood',P,F,U*[1,4],WD*(1+.13*N2(P*[30,4,30],1.))[:,None],N)
        for i in range(9):SY.lathe([(-.011,.042),(-.007,.056),(.007,.056),(.011,.042)],(0,YK[1]-.10-.026*i,YK[2]+.018),(.08*(-1)**i,1,0),'silk|leather','yoke',ROPE*rng.uniform(.75,1.05),12)
    else:
        SY.lathe([(-.055,0),(-.055,.150),(-.030,.168),(.030,.168),(.048,.150),(.048,.118),(.036,.112),(.036,.060),(.060,.050),(.074,.026),(.078,0)],(0,YK[1]+.03,YK[2]+.06),(0,0,1),'metal|metal','yoke',BRONZE*1.08,32)
        for i in range(12):g_=i*np.pi/6;d=np.array([np.cos(g_),np.sin(g_),0]);e=np.array([-d[1],d[0],0]);c0=np.array([0,YK[1]+.03,YK[2]+.098]);T_=np.array([c0+d*.055-e*.015,c0+d*.055+e*.015,c0+d*.110,c0+d*.070+[0,0,.016]]);yk('metal|metal',T_[[0,2,3,2,1,3]],np.array([[0,1,2],[3,4,5]]),None,G_(255,206,110))
        P,F,U,N=tube(curve([(0,YK[1]+.34,YK[2]-.02),(0,YK[1]-.10,YK[2]+.01),(0,YK[1]-.58,YK[2]+.06)],16),np.interp(np.linspace(0,1,16),[0,.1,.5,1],[.030,.052,.050,.036]),10,lambda v,a:.05*np.cos(4*a));yk('metal|engraved',P,F,U*[1,5],BRONZE*.85*np.ones((len(P),1)),N)
    for a in range(2):
        if STAR==2:
            halter(a,.0105,ROPE*.95);neckrope(a,.016,(0,.99,.56),(0,.12,1.));x=X[a];rr=.050;c1=onto([C.o((0,-.040,.465))],.0)[0]+np.array([0,-rr*.86,.006]);SM[a].bead(np.array([c1+rr*np.array([np.sin(s_),np.cos(s_),0]) for s_ in np.linspace(0,2*np.pi,34)]),.0085,'metal|metal',G_(255,196,92),x.bone('head',34),8,True)
now('yoke')
# ---------------------------------------------------------------- three stars: brow plates, collars, fire, the wheel, the storm
if STAR==3:
    S_=Surface(HF,HFf,HW).part((q[:,2]>-.10)&(q[:,1]>-.05));qq=C.i(S_.V.astype(f4)).astype(float);u=np.abs(qq[:,0]);fld=np.minimum(np.minimum(.100+.155*np.exp(-(u/.030)**2)-.35*np.maximum(u-.05,0)-qq[:,2],qq[:,1]-.018),np.minimum(.118-u,qq[:,2]+.058))
    for a,x in enumerate(X):
        Q=S_.cut(fld);BR=[G_(240,170,76),G_(206,150,84)][a];P=Q.V+Q.N*.013;U=C.i(Q.V.astype(f4)).astype(float);x.put('metal|engraved',P,Q.F,np.c_[U[:,0]*3.4+.5,U[:,2]*3.4],Q.W,BR*np.ones((len(P),1)),Q.N)
        for L in Q.loops:
            if len(L)>12:SM[a].bead(P[L],.0085,'metal|metal',BR*1.1,Q.W[L],6,twist=9)
        c0=C.o((0,.078,.075));ax=C.R@n_(np.array([0,1.,.42]));e1=np.array([1.,0,0]);e2=np.cross(ax,e1);SM[a].lathe([(.0,.0),(.0,.074),(.012,.080),(.022,.074),(.022,.060),(.012,.056),(.012,0)],c0,ax,'metal|metal','head',BR*1.05,28)
        if a==0:      # the sun
            SM[a].lathe([(.010,.036),(.026,.030),(.036,.016),(.039,0)],c0,ax,'metal|metal','head',G_(255,214,120),20)
            for i in range(12):g_=i*np.pi/6;d=np.cos(g_)*e1+np.sin(g_)*e2;e=np.cross(ax,d);r1=.112 if i%2==0 else .092;T_=np.array([c0+ax*.018+d*.036-e*.011,c0+ax*.018+d*.036+e*.011,c0+ax*.012+d*r1,c0+ax*.034+d*.050]);x.put('metal|metal',T_[[0,2,3,2,1,3,]],np.array([[0,2,1],[3,5,4]]) if i<0 else np.array([[0,1,2],[3,4,5]]),None,'head',G_(255,206,104))
        else:         # the moon
            FG.tex['moon']=dict(rough=.5,metal=0,glow=[.55,.72,1.]);t=np.linspace(np.radians(-118),np.radians(118),22);P=[];
            for s_ in t:
                d=np.cos(s_+2.6)*e1+np.sin(s_+2.6)*e2;w=.017*np.cos(s_/np.radians(118)*np.pi/2)+.0008
                for rr,zz in ((.043,0),(.043-w,.012),(.043-2*w,0)):P.append(c0+ax*(.018+zz)+d*rr)
            P=np.array(P);F=np.array([z for i in range(21) for j in range(2) for z in ((i*3+j,i*3+3+j,i*3+j+1),(i*3+j+1,i*3+3+j,i*3+4+j))]);N=np.tile(ax,(len(P),1));fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);F=np.where((fn@ax<0)[:,None],F[:,::-1],F);x.put('silk|moon',P,F,None,'head',G_(220,232,255),N)
        for m in (1,-1):      # cuffs on the horns
            c=curve(np.array(HP)*[m,1,1],101)
            for k,h_ in ((20,.030),(31,.012)):d=n_(c[k+1]-c[k]);rr=np.interp(k/100,np.linspace(0,1,len(HR)),HR);SM[a].lathe([(-h_,rr-.004),(-h_,rr+.010),(-h_*.6,rr+.015),(h_*.6,rr+.013),(h_,rr+.008),(h_,rr-.008)],c[k],d,'metal|engraved','head',BR,18,(3,6))
        # a studded collar where the yoke rests
        def wof(R):w=wat(R);w=nd.gaussian_filter1d(w[:-1],2.5,axis=0,mode='wrap');return np.vstack([w,w[:1]])
        (R0,R1,R2),D,ax_,wr=strap(x,C,(0,.97,.52),(0,.20,1.),.052,.014,AV,AF,'metal|engraved',BR*.95,wof,14,.012)
        for q_ in (R0,R2):SM[a].bead(q_+D*.003,.0100,'metal|metal',BR*1.1,wr,6,True,twist=7)
        for i in range(0,len(R1)-1,5):e,ef=boss(.015,34,.8);x.put('metal|metal',R1[i]+D[i]*.012+e,ef,None,wr[i][None],BR*1.15)
        # tongues of fire: gold on the one, blue on the other. Their picture runs from root to tip, its left half fire and its right half blue
        r=np.random.default_rng(50+a)
        def tongue(p,nn,d,L,w,W,wave=.17):
            k=10;t=np.linspace(0,1,k);d=n_(d);lat=n_(np.cross(d,nn));ph=r.uniform(0,6.28);C0=p-nn*.012+d*(t*L)[:,None]+np.array([0,1.,0])*(t**1.7*L*.55)[:,None]+lat*((np.sin(t*6.2+ph)-np.sin(ph)*(1-t))*wave*L*t**.8)[:,None];R=w*.5*np.where(t<.3,.55+.45*np.sin(t/.3*np.pi/2),(1-(t-.3)/.7)**.9)+.0008;P,F,U,N=tube(C0,R,3,None,.42,u0=lat);x.put('silk|flame',P,F,np.c_[U[:,0]*.40+.05+.5*a,U[:,1]*.96+.02],W,np.ones(3),N)
        crest=smooth(BN[:,1],.20,.6)*smooth(.15-np.abs(BF[:,0]),0,.05)*smooth(BF[:,2],-.10,.10)*(BF[:,1]>.98);pt,fi,bc=scatter(BF,BFf,crest,.043,3+a)
        for i in range(len(pt)):nn=n_(bc[i]@BN[BFf[fi[i]]]);tongue(pt[i],nn,nn*.55+np.array([np.sign(pt[i][0])*.15,.35,-.95]),r.uniform(.14,.33)*(1.15 if a==0 else 1),r.uniform(.050,.082),bc[i]@BW[BFf[fi[i]]])
        rump=smooth(BN[:,1],.25,.7)*smooth(.13-np.abs(BF[:,0]),0,.05)*smooth(-BF[:,2],.10,.22)*smooth(BF[:,2],-.86,-.74);pt,fi,bc=scatter(BF,BFf,rump,.058,7+a)
        for i in range(len(pt)):nn=n_(bc[i]@BN[BFf[fi[i]]]);tongue(pt[i],nn,nn*.40+np.array([0,.30,-1.]),r.uniform(.10,.21),r.uniform(.042,.062),bc[i]@BW[BFf[fi[i]]])
        for leg,z0,y0 in (('fore',.33,.34),('hind',-.70,.36)):
            for S,m in (('L',1),('R',-1)):
                for i in range(4):tongue(np.array([m*(.196+.02*(i%2)),y0+.085*(i-1),z0-.02]),np.array([0,0,-1.]),np.array([m*.12,.45,-1.]),r.uniform(.10,.17),.040,f'{leg}_{S}_{3 if y0+.085*(i-1)<.38 else 2}')
    im=np.zeros((128,128,3));v=np.linspace(0,1,128)[:,None]
    def ramp(st):return np.stack([np.interp(v[:,0],[s_[0] for s_ in st],[s_[1][k] for s_ in st]) for k in range(3)],-1)[:,None]/255
    im[:,:64]=ramp([(0,(255,240,180)),(.25,(255,196,70)),(.6,(248,120,22)),(1,(150,34,6))]);im[:,64:]=ramp([(0,(226,244,255)),(.25,(120,186,255)),(.6,(38,96,236)),(1,(18,26,120))]);save(im,'s3-flame-c.png');FG.tex['flame']=dict(c='s3-flame-c.png',rough=.9,metal=0,unlit=1,size=128);now('fire')
    # the storm: one torn mass of smoke in an arch over their backs, open in the middle, so that from behind the bulls still show. It is carved from heaped balls, broken up by
    # noise at four sizes, and its light is painted into its own picture: black in the folds, grey where it swells, lit from inside near the lightning. Unlit, so no court rims it
    r=np.random.default_rng(12);BL=[]
    for g_ in np.linspace(.03,.97,17):
        th=np.pi*g_;out=np.array([-np.cos(th),np.sin(th),0]);c=np.array([-np.cos(th)*.96,1.38+np.sin(th)*.80,-.52-.10*np.sin(th)])+r.normal(size=3)*[.03,.04,.06];rr=(.085+.120*np.sin(th)**1.3)*r.uniform(.85,1.2);BL.append((c,rr))
        for _ in range(4):d=n_(r.normal(size=3)*[1,1,1.1]+out*.8);BL.append((c+d*rr*r.uniform(.6,1.05),rr*r.uniform(.40,.78)))
    cs=np.array([c for c,_ in BL],f4);rs=np.array([q_ for _,q_ in BL],f4);cx=np.array([J[f'cloud_{i}'][0] for i in (1,2,3)]);NC=Noise(61);LT=[(J['bolt_1'],G_(255,176,84),.24),(J['bolt_2'],G_(255,182,90),.26),(J['bolt_3'],G_(255,176,84),.22),(np.array([-.90,1.36,-.50]),G_(236,112,34),.34),(np.array([.90,1.36,-.50]),G_(60,110,240),.30),(np.array([.1,1.95,-.60]),G_(210,96,34),.30)]
    def swell(p):sh=p.reshape(-1,3);bil=lambda N,f_:np.abs(N(sh,f_)).reshape(p.shape[:-1]);return bil(N1,3.1),bil(N2,6.5),bil(NC,13.)
    def smoke(p):
        w=p+f4(.050)*np.stack([N1(p.reshape(-1,3)+q_,2.6).reshape(p.shape[:-1]) for q_ in (0,5,9)],-1).astype(f4);sh=w.reshape(-1,3).astype(f4);a=np.concatenate([(lambda q:-.022*np.log(np.exp(-np.clip((np.linalg.norm(q[:,None]-cs[None],axis=2)-rs)/.022,-60,60)).sum(1)+1e-26))(sh[i:i+60000]) for i in range(0,len(sh),60000)]).reshape(p.shape[:-1]);b1,b2,b3=swell(p);torn=np.clip(N3(p.reshape(-1,3)*[1,.6,1],5.).reshape(p.shape[:-1])-.55,0,2);return (a-.060*b1-.034*b2-.016*b3+.055+.055*torn).astype(f4)
    v,ef=sparse(smoke,(-1.45,1.05,-1.10),(1.45,2.62,-.05),.0155);v,ef=thin(v,ef,13500);nc=768;fn=np.cross(v[ef[:,1]]-v[ef[:,0]],v[ef[:,2]]-v[ef[:,0]]);ef=ef if (fn*slope(smoke,v[ef[:,0]],.012)).sum()>0 else ef[:,::-1];m_,i_,uv=unwrap(v,ef,nc);NV=n_(slope(smoke,v,.012));Q,_=spread(raster(uv,i_,np.c_[v[m_],NV[m_]],nc));p=Q[...,:3].reshape(-1,3);nn=n_(Q[...,3:6].reshape(-1,3));b1,b2,b3=swell(p);b4=np.abs(N1(p,27.));b5=np.abs(N2(p,52.))
    crease=smooth(b1,.02,.55)*.30+smooth(b2,.0,.60)*.32+smooth(b3,.0,.65)*.24+smooth(b4,0,.7)*.14;lit=smooth(nn[:,1]*.85+nn[:,2]*.25+.22*(crease-.5)*2,-.75,1.05);val=(.16+.84*lit)*(.12+.88*crease**1.25)*(.90+.16*b5);k=mixc(np.ones((len(p),3))*G_(13,13,20),G_(128,130,148),np.clip(val,0,1)**1.55);k=mixc(k,G_(52,40,40),smooth(-nn[:,1],.1,.9)*.35)
    for p_,cl,q_ in LT:d=np.exp(-(np.linalg.norm(p-p_,axis=1)/q_)**2);k=k+cl*(d*(.10+1.25*(1-crease)**2.2+.22*lit*crease))[:,None]      # the light comes out through the folds
    save(np.clip(k,0,1).reshape(nc,nc,3),'s3-cloud-c.png');W=np.zeros((len(m_),len(B)));w=np.exp(-((v[m_][:,:1]-cx)/.36)**2);w/=w.sum(1,keepdims=True);W[:,[B.index(f'cloud_{i+1}') for i in range(3)]]=w;FG.put('silk|cloud',v[m_],i_,uv,W,np.ones(3),NV[m_]);FG.tex['cloud']=dict(c='s3-cloud-c.png',rough=1.,metal=0,size=640,q=78,unlit=1);now('storm')
    # the broken wheel of his chariot
    class Wh_:
        put=staticmethod(lambda mat,P,F,U=None,W=None,C=None,N=None:FG.put(mat,P,F,U,'wheel',C,N));bone=staticmethod(lambda n,k:FG.bone('wheel',k))
    SW=Smith(Wh_,B,1.);wc=J['wheel'];ax=n_(np.array([.22,.10,1.]));e1=n_(np.cross([0,1.,0],ax));e2=np.cross(ax,e1);at=lambda g_,rr,z=0.:wc+rr*(np.cos(g_)*e1+np.sin(g_)*e2)+ax*z
    for rr,w,th,tn,mt in ((.365,.052,.030,BRONZE,'metal|engraved'),(.300,.024,.022,BRONZE*.8,'metal|metal')):
        g_=np.linspace(np.radians(-20),np.radians(268),60);P=[];Uq=[]
        for i,t in enumerate(g_):
            jag=.018*np.sin(i*2.1)*(i<3 or i>56)
            for k,(a_,z_) in enumerate(((-w,-th),(w,-th),(w,th),(-w,th),(-w,-th))):P.append(at(t,rr+a_*.5+jag,z_));Uq.append((k/4,i*.12))
        P=np.array(P);F=np.array([z for i in range(59) for j in range(4) for z in ((i*5+j,i*5+5+j,i*5+j+1),(i*5+j+1,i*5+5+j,i*5+6+j))]+[(0,1,2),(0,2,3),(295,297,296),(295,298,297)]);X2=P[F].reshape(-1,3);n2=n_(np.cross(X2[1::3]-X2[::3],X2[2::3]-X2[::3]));mid=X2.reshape(-1,3,3).mean(1);cen=wc+rr*n_((mid-wc)-ax*((mid-wc)@ax)[:,None]);
        if ((mid-cen)*n2).sum()<0:X2=X2.reshape(-1,3,3)[:,::-1].reshape(-1,3);n2=-n2;F=F[:,::-1]
        FG.put(mt,X2,np.arange(len(X2)).reshape(-1,3),np.array(Uq)[F].reshape(-1,2)*[1,1.],'wheel',tn,np.repeat(n2,3,0))
    SW.lathe([(-.07,0),(-.07,.05),(-.03,.078),(.03,.078),(.07,.05),(.085,.02),(.085,0)],wc,ax,'metal|metal','wheel',BRONZE,18)
    for i in range(8):
        g_=np.radians(5+i*45*.80);Lr=.30 if i not in (2,6) else .17;P,F,U,N=tube(np.array([at(g_,.05+(Lr-.05)*t) for t in np.linspace(0,1,8)]),.017+.006*np.cos(np.linspace(0,1,8)*6.28)+(np.linspace(0,1,8)>.95)*(-.010 if Lr<.2 else 0),8);FG.put('metal|metal',P,F,U*[1,2],'wheel',BRONZE*.9,N)
    # lightning
    FG.tex['bolt']=dict(rough=.6,metal=0,glow=[1.,.72,.30],two=1)
    for i,(d0,L) in enumerate((((-.35,1.,.25),.72),((.45,1.,.2),.80),((-.05,1.,.30),.56))):
        def bolt(p,d,L,w,dep):
            k=max(4,int(L/.055));pts=[p]
            for s_ in range(k):p=p+n_(d+r.normal(size=3)*[.75,.45,.25])*L/k;pts.append(p)
            pts=np.array(pts)
            for e in (np.array([1.,0,0]),np.array([0,0,1.])):
                T=n_(np.gradient(pts,axis=0));s_=n_(e-T*(T@e)[:,None])*(w*(1-np.linspace(0,1,len(pts))**1.5*.92))[:,None];P=np.vstack([pts-s_,pts+s_]);m=len(pts);FG.put('silk|bolt',P,np.array([z for j in range(m-1) for z in ((j,j+1,m+j),(j+1,m+j+1,m+j))]),None,f'bolt_{i+1}',G_(255,236,190))
            if dep:
                for j in r.choice(np.arange(1,k),min(3,k-1),False):bolt(pts[j],n_(d+r.normal(size=3)*[1.2,.4,.4]),L*r.uniform(.3,.5),w*.55,dep-1)
        bolt(J[f'bolt_{i+1}']-n_(np.array(d0))*.10,n_(np.array(d0)),L,.0185,2)
now('dressed')
if not os.environ.get('QUICK'):settle(FG,skip=('moon','flame','bolt','cloud'))
FG.out();json.dump(dict(up=UP,order=B,tip=C.tip,star=STAR,gap=GAP,muzzle=list(map(float,C.o((0,-.12,.43)))),yoke=list(map(float,YK))),open(FG.tag+'-bones.json','w'));now('done')
