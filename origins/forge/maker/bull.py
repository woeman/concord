# The Bull of Heaven (Sumer), from his painting: python bull.py STAR
import bpy,os,sys,time,json,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from cowhide import *
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);rng=np.random.default_rng(60+STAR)
LK={1:dict(hump=.035,ribs=1.25,bone=1.2,girth=.97,leg=1.10,head=(0,1.10,.80),tilt=52.),2:dict(hump=.075,ribs=.45,bone=.8,girth=1.06,leg=1.20,head=(0,1.10,.82),tilt=52.,hk=1.46),3:dict(hump=.20,ribs=.25,bone=.6,girth=1.13,leg=1.28,head=(0,1.03,.86),tilt=58.,hk=1.52)}[STAR]
C=Cattle(LK);H=C.H
for i,p in enumerate([(0,-.10,.23),(0,-.26,.27),(0,-.40,.27)] if STAR>1 else []):C.add(f'beard_{i+1}','jaw' if i==0 else f'beard_{i}',H+np.array(p)+(0,-.10,.0))
if STAR==3:
    C.add('moon','head',H+[0,.66,.02])
    for S,m in (('L',1),('R',-1)):C.add(f'crack_F{S}','root',(m*.196,0,.40));C.add(f'crack_H{S}','root',(m*.186,0,-.56))
C.lines();FG=Figure(f'b{STAR}',C.B,C.J);X_=Hide(FG,C);SM=Smith(X_,C.B,1.5);stuffs(FG.tex,seed=5,tarnish={1:1,2:.4,3:.2}[STAR],tag=FG.tag+'-');GOLD=G_(236,174,80)
if STAR>1:pictures(FG,gold=(238,176,80),blue=(30,58,150) if STAR==2 else (34,58,160),kinds=('hornband','rose','curl','plate') if STAR==2 else ('hornband','curl'))
# ---------------------------------------------------------------- the hide
def star_places():
    r=np.random.default_rng(9);T=dict(Aldebaran=(68.98,16.5),theta=(67.2,15.9),gamma=(64.95,15.6),delta=(65.7,17.5),eps=(67.15,19.2),lam=(60.2,12.5),Elnath=(81.6,28.6),zeta=(84.4,21.1),Pleiades=(56.9,24.1),omi=(51.2,9.0));P={k:np.array([.92+(d-17)*.021,.12+(a-68)*.031]) for k,(a,d) in T.items()};return P
TA=star_places();JOIN=[('Elnath','eps'),('eps','delta'),('delta','gamma'),('gamma','theta'),('theta','Aldebaran'),('Aldebaran','zeta'),('gamma','lam'),('lam','omi')]
def split_tree():      # the fire that climbs from each hoof: jagged lines laid on the skin
    r=np.random.default_rng(21);P=[];W=[]
    def run(pts,w0,w1,fork=True):
        c=curve(pts,int(np.linalg.norm(np.diff(np.array(pts),axis=0),axis=1).sum()/.003));j=nd.gaussian_filter1d(r.normal(size=c.shape),4,axis=0)*.032+nd.gaussian_filter1d(r.normal(size=c.shape),14,axis=0)*.09;c=c+j
        for _ in range(4):e=C.solid(c.astype(f4));c=c-slope(C.solid,c,.006)*np.clip(e,-.05,.05)[:,None]*.9
        P.append(np.repeat(c,1,0));W.append(np.linspace(w0,w1,len(c)))
        if fork:
            for k in r.choice(np.arange(12,len(c)-16),min(6,len(c)//28),False):d=n_(c[k+8]-c[k])+r.normal(size=3)*.8;run([c[k],c[k]+d*.05,c[k]+d*r.uniform(.07,.16)],np.interp(k,[0,len(c)],[w0,w1])*.7,.001,False)
    run([(.20,.09,.45),(.205,.20,.42),(.21,.36,.43),(.235,.52,.44),(.27,.68,.42),(.27,.84,.30),(.27,.98,.14)],.0078,.0022);run([(.165,.10,.45),(.18,.20,.42),(.17,.33,.42)],.006,.001);run([(.23,.10,.42),(.24,.22,.38),(.245,.34,.36)],.006,.001)
    run([(.19,.09,-.50),(.19,.22,-.56),(.205,.40,-.64),(.225,.52,-.56),(.24,.68,-.48),(.24,.84,-.52)],.0075,.002);run([(.22,.10,-.54),(.23,.24,-.60),(.225,.38,-.68)],.006,.001);return cKDTree(np.vstack(P)),np.concatenate(W)
if STAR==3:ST=split_tree()
def stars(p,n,gap,seed):      # bright points scattered through space and read off on the skin
    r=np.random.default_rng(seed);q=r.uniform((0,0,-1.1),(.5,1.7,1.4),(n,3));d=np.abs(C.solid(q.astype(f4)))<.012;q=q[d];b=r.random(len(q))**2.2;k,i=cKDTree(q).query(p,distance_upper_bound=.03);i=np.minimum(i,len(q)-1);return np.where(np.isfinite(k),k,9),b[i],r.random(len(q))[i]
def paint(p,n,kind):
    y=p[:,1];z=p[:,2];hl=C.i(p.astype(f4)).astype(float);f=lambda P:C.solid(P.astype(f4)).astype(float);skin=kind==0;h=np.zeros(len(p));h[skin]=-np.clip(f(p[skin]),-.007,.007)
    fur=N1(p*[150,38,60],1.)*.5+N2(p*[80,24,40],1.)*.5;h+=.00055*fur*np.where(skin,1,.3)+.0008*N3(p,46)+.0010*N2(p,21)*skin
    wr=np.abs(N3(p*[14,14,14],1.))+.3*N1(p,40);h-=.0014*np.exp(-(wr/.16)**2)*skin      # the net of fine creases in a thick hide
    top=smooth(n[:,1],.25,.9);bony=np.clip(N2(p,3.1)*.5+.5,0,1);nose=np.exp(-((hl[:,2]-.42)/.055)**2)*(hl[:,1]>-.16)*(hl[:,2]>.30)*skin+(kind==2)*smooth(hl[:,2],.28,.36);eye=np.exp(-(np.linalg.norm((np.abs(hl)-[.095,.010,.150])/[.034,.026,.034],axis=1))**2)*(hl[:,1]>-.1)*skin;leg=smooth(-y,-.62,-.34);dark=smooth(N1(p,2.3)+.5*N2(p,6.1),-.8,1.2)
    if STAR==1:
        c=np.ones((len(p),3))*G_(118,82,56);c=mixc(c,G_(74,50,37),dark*.9);c=mixc(c,G_(84,58,42),smooth(hl[:,1],.0,.05)*smooth(hl[:,2],.40,.05)*(hl[:,2]>-.05)*skin*.55);c=mixc(c,G_(170,128,88),smooth(N3(p,3.3)+.4*N1(p,9),.2,1.6)*.55);ridge=smooth(y,1.02,1.16)*(1-leg)*.75;c=mixc(c,G_(62,42,31),ridge*(hl[:,2]<.02));c=mixc(c,G_(176,134,94),top*.18);c=mixc(c,G_(88,60,44),leg*.45)
        mud=smooth(.27+.05*N1(p,7)+.03*N2(p,19)-y,-.02,.05);spl=smooth(N2(p,26)+.35*N1(p,60),1.15,1.5)*smooth(-y,-.95,-.4);mk=np.clip(mud+spl*.8,0,1);c=mixc(c,G_(74,53,37)*1.0,mk*.92);h+=mk*(.0042+.0030*N1(p,42)+.0022*N3(p,90));c=mixc(c,G_(128,98,70),mk*smooth(N3(p,15),.3,1.3)*.45);c=mixc(c,G_(58,40,33),np.clip(nose,0,1)*.75);c=mixc(c,G_(44,29,23),np.clip(eye,0,1)*.75);c=np.clip(c*1.42,0,1)
    elif STAR==2:
        c=np.ones((len(p),3))*G_(36,44,84);c=mixc(c,G_(22,25,50),dark*.75);c=mixc(c,G_(58,72,128),smooth(N3(p,4.3)+.4*N1(p,11),.2,1.6)*.5);wear=smooth(N2(p*[22,60,40],1.)*.6+.7*N1(p,24)+.25*N2(p,5),.75,1.6);c=mixc(c,G_(122,92,66),wear*.42);c=mixc(c,G_(72,62,72),leg*.35);c=mixc(c,G_(118,92,72),smooth(.20-y+.03*N1(p,9),-.03,.05)*.5);c=mixc(c,G_(30,30,48),np.clip(nose,0,1)*.8);c=mixc(c,G_(16,16,28),np.clip(eye,0,1)*.7)
    else:
        neb=lambda s_,a,b,o=0:smooth(N1(p+o,s_)+.55*N2(p+o,s_*2.3)+.3*N3(p+o,s_*5.1),a,b);c=np.ones((len(p),3))*G_(11,11,29);c=mixc(c,G_(28,48,138),neb(1.9,.1,1.8)*.66);c=mixc(c,G_(78,40,132),neb(1.7,.2,1.7,3.3)*.55);c=mixc(c,G_(70,120,214),neb(2.7,1.,2.2,7.7)*.5);c=mixc(c,G_(150,84,64),neb(3.1,1.3,2.4,5.1)*.2);c=mixc(c,G_(5,5,14),neb(3.6,.5,1.7,1.4)*.75);c=c*(1-.45*np.clip(nose+eye,0,1))[:,None]
        if skin.any():
            dim=1-.75*np.clip(nose+eye,0,1)
            for num,sz,sd,br in ((150000,.0024,4,.8),(42000,.0040,5,1.),(9000,.0070,6,1.)):d,b,t=stars(p,num,0,sd);g=np.exp(-(d/(sz*(.55+.7*b)))**2)*br*dim;col=np.where((t<.45)[:,None],G_(255,206,128),np.where((t<.8)[:,None],G_(214,226,255),G_(255,160,96)));c=c*(1-g[:,None])+col*g[:,None];c+=col*(.10*np.exp(-(d/(sz*3.4))**2)*dim)[:,None]*(sz>.003)
            side=smooth(np.abs(n[:,0]),.25,.5)*(kind==0)*(hl[:,2]<.05)
            for a,b in JOIN:A,B_=TA[a],TA[b];q=np.c_[y,z];t=np.clip((q-A)@(B_-A)/((B_-A)@(B_-A)),0,1);d=np.linalg.norm(q-A-t[:,None]*(B_-A),axis=1);g=(np.exp(-(d/.0030)**2)*.75+np.exp(-(d/.012)**2)*.20)*side*(.65+.35*np.sin(t*60)**2);c=mixc(c,G_(255,190,104),np.clip(g,0,1))
            seven=[(0,0),(.022,.012),(-.018,.020),(.010,-.026),(-.024,-.012),(.030,-.014),(-.006,.040)]
            for k,A in TA.items():
                for o,sz in ([(o,.0075) for o in seven] if k=='Pleiades' else [((0,0),{'Aldebaran':.021,'Elnath':.017,'zeta':.013}.get(k,.0095))]):
                    dy,dz=y-A[0]-o[0],z-A[1]-o[1];r=np.hypot(dy,dz);g=np.exp(-(r/(sz*.55))**2);fl=(np.exp(-(np.abs(dy)/(sz*.10+.0008)))*np.exp(-np.abs(dz)/(sz*1.6))+np.exp(-(np.abs(dz)/(sz*.10+.0008)))*np.exp(-np.abs(dy)/(sz*2.3)))*(sz>.009);col=G_(255,176,92) if k=='Aldebaran' else G_(176,214,255);c=mixc(c,col,np.clip(np.exp(-(r/(sz*2.4))**2)*.50*side,0,1));c=mixc(c,G_(255,248,232),np.clip((g*1.2+fl)*side,0,1))
        d,i=ST[0].query(p,distance_upper_bound=.09);i=np.minimum(i,len(ST[1])-1);d=np.where(np.isfinite(d),d,1.);w=ST[1][i];fade=1.;c=mixc(c,G_(214,96,24),np.exp(-(d/(w*3.6))**2)*.62*fade);c=mixc(c,G_(255,176,64),np.exp(-(d/(w*1.25))**2)*fade);c=mixc(c,G_(255,240,196),np.exp(-(d/(w*.55))**2)*fade);h-=.004*np.exp(-(d/(w*1.3))**2)
    if (kind==1).any():      # the hooves
        hv=kind==1;t=np.clip(y/.10,0,1);b=.5+.5*np.sin(y*520+2*N1(p,20));ch={1:G_(92,68,48),2:G_(150,118,84),3:G_(118,84,54)}[STAR]*np.ones((len(p),3));ch=mixc(ch,ch*.55,smooth(t,.45,1.)*.8)*(1-.14*b)[:,None]*(1+.10*N3(p,24))[:,None];gr=N2(p*[90,8,90],1.);ch*=(1+.07*gr)[:,None]
        if STAR==1:ch=mixc(ch,G_(74,53,37),smooth(N1(p,14)+.4*N2(p,33)+t,-.2,.8)*.85)
        if STAR==3:
            e=np.abs(N1(p,13)+.35*N2(p,31));g=np.exp(-(e/.085)**2);gap=np.exp(-((np.abs(np.where(z>0,p[:,0]-.196,p[:,0]-.186)))/.010)**2)*(y<.10);ch=mixc(ch,G_(226,104,26),np.clip(np.exp(-(e/.26)**2)*.5+gap*.8,0,1));ch=mixc(ch,G_(255,214,132),np.clip(g+gap*.7,0,1))
        c=np.where(hv[:,None],ch,c);h=np.where(hv,.0009*b+.0006*gr,h)
    return np.clip(c,0,1),h
keep_h=lambda m:lambda c:(lambda q:(q[:,2]>-.075-m)&(q[:,1]>-.17-m)&(np.abs(q[:,0])<.34))(C.i(c.astype(f4)))
def notw(c):return ~keep_h(-.008)(c)
if os.environ.get('KEEP') and os.path.exists('skin.pkl'):FG.p,t,X_.all,b,hd,wb,wh=pickle.load(open('skin.pkl','rb'));FG.tex.update(t)      # KEEP=1: the skin as last painted
else:
    nb,nh={1:(14000,6000),2:(14000,6000),3:(15000,6500)}[STAR]
    lo,hi=(0,.0,-1.0),(.50,1.75,1.35);b=half(C.solid,lo,hi,.0075,nb,keep=notw);now('body')
    hd=half(C.solid,(0,.35,.50),(.50,1.45,1.45),.0052,nh,keep=keep_h(0));jw=half(C.jaw,(0,.35,.60),(.24,1.2,1.42),.007,650);now('head')
    hoof=lambda fr:half(lambda p:C.hoof(p,fr),(.05,-.012,.22) if fr else (.05,-.012,-.75),(.36,.15,.56) if fr else (.36,.15,-.40),.0046,720,mid=False)
    hf,hb=hoof(True),hoof(False);wb,wh=C.weights(b[0]),C.weights(hd[0]);jwt=C.i(jw[0].astype(f4))[:,2:3].astype(float);jwt=smooth(jwt,.03,.10);wj=X_.bone('jaw',len(jw[0]))*jwt+X_.bone('head',len(jw[0]))*(1-jwt)
    lit=dict(lift=1.) if STAR==3 else {}
    X_.skin('body',[(*b,wb,0),(*hf,X_.bone('fore_L_4',len(hf[0])),1),(*hb,X_.bone('hind_L_4',len(hb[0])),1)],paint,1536,size={1:896,2:832,3:1024}[STAR],bumps={1:768,2:768,3:768}[STAR],rough={1:.88,2:.62,3:.55}[STAR],q=88,**lit)
    X_.skin('head',[(*hd,wh,0),(*jw,wj,2)],paint,1024,size={1:640,2:592,3:640}[STAR],bumps={1:640,2:592,3:640}[STAR],rough={1:.86,2:.60,3:.55}[STAR],q=90,**lit);now('painted')
    pickle.dump((FG.p,{k:FG.tex[k] for k in ('body','head')},X_.all,b,hd,wb,wh),open('skin.pkl','wb'))
TR=X_.tree()
HF=np.vstack([hd[0],hd[0]*[-1,1,1]]);HFf=np.vstack([hd[1],hd[1][:,::-1]+len(hd[0])]);HN=np.vstack([hd[2],hd[2]*[-1,1,1]]);HW=np.vstack([wh,C.mirror(wh)]);BF=np.vstack([b[0],b[0]*[-1,1,1]]);BFf=np.vstack([b[1],b[1][:,::-1]+len(b[0])]);BN=np.vstack([b[2],b[2]*[-1,1,1]]);BW=np.vstack([wb,C.mirror(wb)])
# eyes
for m in (1,-1):
    c=C.o((m*.086,.012,.151));r_=C.k['hk']*.0225;q,qf=boss(r_,260,1.);zz=(q/r_)@n_(np.array([m*.72,.05,.70]));glow={1:None,2:[.85,.36,.05],3:[1.,.52,.12]}[STAR];FG.tex['eye']=dict(rough=.12,metal=0,**({'glow':glow} if glow else {}));X_.put('silk|eye',c+q,qf,None,'head',np.where((zz>.90)[:,None],G_(12,8,6),np.where((zz>.52)[:,None],G_(196,120,44),G_(70,42,28))) if STAR<3 else np.ones(3)*G_(255,176,70))
# ---------------------------------------------------------------- hair: the ridge from brow to loin, the forelock, the tuft
DK={1:G_(74,50,36),2:G_(34,42,92),3:G_(38,30,92)}[STAR];TP={1:G_(132,94,60),2:G_(62,78,150),3:G_(96,74,176)}[STAR]
ridge=smooth(BN[:,1],.35,.7)*smooth(.13+.10*C.k['hump']*3-np.abs(BF[:,0]),0,.05)*smooth(BF[:,2],{1:-.20,2:-.05,3:-.10}[STAR],{1:.10,2:.2,3:.15}[STAR])*(BF[:,1]>.95);back=lambda p:np.array([np.sign(p[0])*.35,.10,-1.])
n=X_.coat(BF,BFf,BN,BW,ridge,{1:.040,2:.038,3:.040}[STAR],back,{1:(.10,.18),2:(.11,.17),3:(.13,.21)}[STAR],{1:(.030,.046),2:(.032,.048),3:(.034,.052)}[STAR],DK,TR,3,tip=TP,lift={1:.42,2:.26,3:.30}[STAR],fall=.35,rows=6,sides=5,curl=.16)
q=C.i(HF.astype(f4)).astype(float);poll=smooth(q[:,1],.030,.055)*smooth(.115-np.abs(q[:,0]),0,.03)*smooth(.10-q[:,2],0,.04)
if STAR!=2:n+=X_.coat(HF,HFf,HN,HW,poll,.028,lambda p:C.R@np.array([np.sign(p[0]+.001)*.35,.25,1.]),(.08,.15) if STAR==1 else (.07,.11),(.026,.040),DK,TR,5,tip=TP,lift=.75,fall=.5,rows=6,sides=5,curl=.16)
else:n+=X_.coat(HF,HFf,HN,HW,poll*(q[:,2]<-.02),.036,lambda p:C.R@np.array([np.sign(p[0]+.001)*.5,.6,-.6]),(.09,.14),(.036,.05),DK,TR,5,tip=TP,lift=.6,fall=.4,rows=6,sides=5)
tl=curve([C.J['hips']*[0,0,0]+[0,1.10,-.74]]+[C.J[f'tail_{i}'] for i in range(1,6)]+[np.array(C.tip)],26);Xt,Ft,Ut,Nt=tube(tl,np.interp(np.linspace(0,1,26),[0,.12,.5,1],[.050,.040,.026,.020])*C.k['leg'],9);X_.put('silk|hair',Xt,Ft,Ut*[2,5],C.tailw(Xt),{1:G_(118,80,52),2:G_(40,48,88),3:G_(26,24,62)}[STAR],Nt)
for i in range({1:16,2:18,3:26}[STAR]):a=i*2.4;u=(i%7)/7;p=tl[19]*(1-u)+tl[25]*u;d=np.array([0,-1.,-.06]);nn=np.array([np.cos(a),0,np.sin(a)]);X_.lock(p+nn*.012,nn,d,rng.uniform(.15,.24)*(1.15 if STAR==3 else 1),rng.uniform(.042,.058),X_.bone('tail_5',1)[0],DK*rng.uniform(.9,1.2),None,i,6,5,lift=.42*(1-u*.5),fall=.25,tip=TP if STAR<3 else G_(214,120,48))
now(f'hair {n}')
# ---------------------------------------------------------------- horns
o=lambda *P:[tuple(H+np.array(v)) for v in P];r0=C.o((.105,.046,.008))-H
if STAR==1:
    PTS=o(r0*[.7,1,1],r0+[.10,-.010,.015],r0+[.235,.030,.035],r0+[.315,.155,.030],r0+[.305,.320,.0],r0+[.275,.455,-.020],r0+[.285,.560,-.020])
    def tone(v,X):c=np.ones((len(v),3))*G_(170,136,98);c=mixc(c,G_(62,44,34),smooth(v,.56,.70)*(1-smooth(v,.80,.93)));c=mixc(c,G_(92,66,48),(1-smooth(v,.05,.20))*.8);return mixc(c,G_(84,58,42),smooth(N1(X,18)+.5*N2(X,44),.5,1.4)*.6)
    X_.horn(PTS,[.074,.070,.062,.052,.040,.025,.003],'silk|horn',tone,14,26,(2,1.))
    for m in (1,-1):
        for t in (.16,.30):c=curve(np.array(PTS)*[m,1,1],101);k=int(t*100);d=n_(c[k+1]-c[k]);SM.lathe([(-.012,.060),(-.010,.0705),(.010,.0695),(.012,.058)],c[k],d,'silk|leather','head',G_(62,44,34),14)
else:
    PTS=o(r0*[.7,1,1],r0+[.13,-.020,.02],r0+[.29,.030,.045],r0+[.375,.190,.04],r0+[.345,.400,.0],r0+[.265,.580,-.02],r0+[.255,.715,.0]) if STAR==2 else o(r0*[.7,1,1],r0+[.15,-.030,.03],r0+[.34,.030,.07],r0+[.455,.250,.075],r0+[.440,.530,.04],r0+[.330,.820,.01],r0+[.165,1.040,.0])
    X_.horn(PTS,[.092,.090,.082,.069,.052,.031,.003] if STAR==2 else [.122,.120,.110,.094,.070,.041,.003],'metal|hornband',lambda v,X:np.ones(3)*(1-.35*(1-smooth(v,0,.10)))[:,None]*(1+.06*N1(X,9))[:,None],18,32,(1,1),flute=0)
# ---------------------------------------------------------------- one star: mud caked round his feet
if STAR==1:
    from scipy.spatial import ConvexHull
    for S,m in (('L',1),('R',-1)):
        for leg,c in (('fore',(.196,.39)),('hind',(.186,-.59))):
            for i in range(20):
                a=rng.uniform(0,6.28);y=rng.uniform(.03,.21);rr=(.047+.024*(y<.12))*C.k['leg'];sz=rng.uniform(.018,.034);v=n_(rng.normal(size=(18,3)))*sz*[1,.7,1]*rng.uniform(.8,1,(18,1));h_=ConvexHull(v);f=orient(v,h_.simplices);p=np.array([m*c[0]+rr*np.cos(a),y,c[1]+rr*1.05*np.sin(a)]);X_.put('hide|stone',p+v,f,v[:,:2]*8+rng.random(2),f'{leg}_{S}_{4 if y<.14 else 3}',G_(82,58,41)*rng.uniform(.7,1.25),n_(v))
# ---------------------------------------------------------------- two and three: the lapis beard, curl by curl
if STAR>1:
    big={2:1.,3:1.06}[STAR];jpts=[C.o(v) for v in [(.125,-.040,.050),(.122,-.085,.12),(.110,-.125,.19),(.090,-.140,.26),(.058,-.135,.325),(0,-.132,.365)]];jpts=jpts+[p*[-1,1,1] for p in jpts[-2::-1]];arc=curve(jpts,201);deep={2:.37,3:.40}[STAR]
    def hang(u,v):      # the face of the beard: u from ear to ear, v downward
        a=arc[int(np.clip(u,0,1)*200)];w=1-abs(2*u-1);L=.17+(deep-.17)*smooth(w,.0,.95)**1.2;t=v*L/deep;return np.array([a[0]*(1.36-.56*smooth(t,.15,1.05)),a[1]-.018-v*L,a[2]+w*(.050*np.sin(np.pi*min(1,t*1.1))-.03*t)-(1-w)*.02*v]),w,L
    def wt(p,w,d):
        jm=smooth(w,.25,.6);W=X_.bone('head',1)[0]*(1-jm)+X_.bone('jaw',1)[0]*jm;g=d/.12-.3;low=smooth(g,0,.6)*jm
        if low>0:kk=np.clip(g,0,1.99);i0=int(kk);fr=kk-i0;W=W*(1-low)+low*(X_.bone(f'beard_{i0+1}',1)[0]*(1-fr)+X_.bone(f'beard_{i0+2}',1)[0]*fr)
        return W
    rows=6
    for row in range(-1,rows):
        nc=[17,18,17,16,15,12,9][row+1]
        for j in range(nc):
            u=(j+.5)/nc;v=(row+.35)/(rows-.45);p,w,L=hang(u,max(v,0))
            if row<0:p=p+[0,.050,-.006]
            if row<0 and w>.80:continue
            out=n_(np.array([p[0]*2.2,-.10,.10+.45*w]));r=big*(.037+.010*w)*(1-.30*max(v,0))*rng.uniform(.88,1.14)*(1.35 if row==0 and w>.9 else 1);X_.ball(p+out*rng.uniform(.0,.014)+rng.normal(size=3)*.004,r,out,wt(p,w,max(v,0)*L),'silk|curl',np.ones(3)*rng.uniform(.74,1.12),{True:60,False:44}[w>.5 and row<4])
    # the mass behind the curls, so no light comes through
    g=[(u,v) for v in np.linspace(0,1,8) for u in np.linspace(.03,.97,19)];X=[];Wt=[]
    for sg in (1,-1):
        for u,v in g:p,w,L=hang(u,v*.86);out=n_(np.array([p[0]*2.2,0,.10+.45*w]));q=p-out*(.012 if sg>0 else .012+.075*w*(1-v*.5));X.append(q);Wt.append(wt(p,w,v*L))
    X=np.array(X);k_=len(g);F=np.array([t for i in range(7) for j in range(18) for t in ((i*19+j,i*19+19+j,i*19+j+1),(i*19+j+1,i*19+19+j,i*19+20+j))]);N=normals(X[:k_],F)
    if N[k_//2][2]<0:F=F[:,::-1]
    X_.put('silk|leather',X,np.vstack([F,F[:,::-1]+k_]),np.array(g+g)*3,np.array(Wt),G_(14,24,70))
    now('beard')
def rim(L,r,mat='metal|metal',tn=GOLD,W='head',**k):SM.bead(np.array(L),r,mat,tn,X_.bone(W,len(L)) if isinstance(W,str) else W,6,**k)
if STAR==2:
    # the lapis cap between his horns, edged in gold, with a point down the brow
    S_=Surface(HF,HFf,HW);qq=C.i(HF.astype(f4)).astype(float);f=np.minimum(np.minimum(.074+.060*np.exp(-(qq[:,0]/.020)**2)+.018*np.cos(np.abs(qq[:,0])*55)-qq[:,2],qq[:,1]-.030),np.minimum(.112-np.abs(qq[:,0]),qq[:,2]+.045));Q=S_.cut(f);u=np.unique(Q.F);U=C.i(Q.V.astype(f4)).astype(float);P=Q.V+Q.N*.011;X_.put('metal|plate',P,Q.F,np.c_[U[:,0]*7+.5,U[:,2]*6],Q.W,np.ones(3),Q.N)
    for L in Q.loops:
        if len(L)>12:SM.bead(P[L],.0085,'metal|metal',GOLD,Q.W[L],6,twist=9)
    X_.ball(C.o((0,.072,.085)),.020,C.R@np.array([0,1.,.5]),'head','silk|curl',np.ones(3)*1.2,40)
    # the great collar of rosettes, low in front and high behind, hung with tags
    V=np.vstack([BF,HF]);Fv=np.vstack([BFf,HFf+len(BF)]);keepv=(V[:,2]>.05)&(V[:,1]>.55)&(C.i(V.astype(f4))[:,2]<-.02);Fv=Fv[keepv[Fv].all(1)];kt=cKDTree(np.vstack([BF,HF]));WW=np.vstack([BW,HW])
    def wof(R):w=WW[kt.query(R)[1]];w=nd.gaussian_filter1d(w[:-1],2.5,axis=0,mode='wrap');return np.vstack([w,w[:1]])
    (R0,ring,R2),D,ax,wr=strap(X_,C,(0,.93,.47),(0,.40,.92),.088,.016,V,Fv,'metal|rose',np.ones(3),wof,12,.016)
    for q_ in (R0,R2):SM.bead(q_+D*.003,.0105,'metal|metal',GOLD,wr,7,True,twist=7)
    SM.bead(R0-ax*.022-D*.004,.012,'silk|curl',np.ones(3),wr,6,True)
    k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(ring,axis=0),axis=1))]
    for i in range(22):
        j=np.argmin(np.abs(k-(i+.5)*k[-1]/22));p=R2[j]+ax*.004+D[j]*.012
        if D[j][1]>.35:continue
        dn=n_(np.array([0,-1.,0])+ax*.35+D[j]*.25);dn=n_(dn-D[j]*(dn@D[j])*.8);x=n_(np.cross(dn,D[j]));L=.105 if D[j][1]<-.55 else .080;w_=.021;hx=np.array([[-1,0],[1,0],[1,1],[-1,1]])*[w_,L];o_=[];
        fr=[p+x*a+dn*(b_+.012)+D[j]*.010 for a,b_ in hx];bk=[v-D[j]*.012 for v in fr];X=np.array(fr+bk);F=[(0,1,2),(0,2,3),(4,6,5),(4,7,6)]+[t for a in range(4) for t in ((a,a+4,(a+1)%4),((a+1)%4,a+4,(a+1)%4+4))];F=orient(X,F);X2=X[F].reshape(-1,3);fn=n_(np.cross(X2[1::3]-X2[::3],X2[2::3]-X2[::3]));uvq=np.array([[0,.10],[1,.10],[1,.90],[0,.90]]*2)[F].reshape(-1,2);X_.put('metal|rose',X2,np.arange(len(X2)).reshape(-1,3),uvq*[1,1],wr[j][None],np.ones(3),np.repeat(fn,3,0));SM.lathe([(-.014,.012),(0,.016),(.014,.012)],p+dn*.004+D[j]*.004,x,'metal|metal',wr[j][None],GOLD,8)
if STAR==3:
    # the crescent his horns hold
    FG.tex['moon']=dict(rough=.6,metal=0,glow=[1.,.93,.76]);c0=C.J['moon'];n=40;a=np.linspace(np.radians(-206),np.radians(26),n);Ro=.262;Ri=.232;cc=np.array([0,.062]);X=[];
    for t in a:
        d=np.array([np.cos(t),np.sin(t)]);po=d*Ro;b_=-(d@cc);h_=b_**2-(cc@cc-Ri**2)
        ri=-b_*1.+np.sqrt(max(h_,0)) if h_>0 else Ro;ri=min(max(ri,0),Ro-.003);md=(Ro+ri)/2;th=min(.030,(Ro-ri)*.42)+.002
        for rr,zz in ((Ro,0),(md,th),(ri,0),(md,-th)):X.append(c0+[d[0]*rr,d[1]*rr,zz])
    X=np.array(X);F=[t for i in range(n-1) for j in range(4) for t in ((i*4+j,i*4+(j+1)%4,i*4+4+j),(i*4+(j+1)%4,i*4+4+(j+1)%4,i*4+4+j))]+[(0,1,2),(0,2,3),(n*4-4,n*4-2,n*4-3),(n*4-4,n*4-1,n*4-2)];F=np.array(F);N=normals(X,F)
    if (N[1::4,2]).sum()<0:F=F[:,::-1];N=-N
    X_.put('silk|moon',X,F,None,'moon',G_(255,244,220)*(1-.10*np.clip(N1(X,14),0,1))[:,None],N)
    # the ground splits under each hoof
    FG.tex['crackle']=dict(rough=.8,metal=0,glow=[1.,.50,.12],two=1)
    for S,m in (('L',1),('R',-1)):
        for leg,c in (('F',(.196,.40)),('H',(.186,-.56))):
            c=np.array([m*c[0],0,c[1]]);X=[];F=[];Cc=[]
            def bolt(p,a,L,w,dep):
                k=max(3,int(L/.035));pts=[p]
                for i in range(k):a+=rng.normal()*.42;p=p+np.array([np.cos(a),0,np.sin(a)])*L/k;pts.append(p)
                for i,q_ in enumerate(pts):
                    t=i/k;d=n_((pts[min(k,i+1)]-pts[max(0,i-1)]));s_=np.array([-d[2],0,d[0]])*w*(1-t)*(1 if i else .8)+0;o_=len(X);X.extend([q_-s_+[0,.004,0],q_+[0,.009,0],q_+s_+[0,.004,0]]);Cc.extend([G_(200,70,16),G_(255,236,180)*(1-t*.3),G_(200,70,16)])
                    if i<k:F.extend([(o_,o_+3,o_+1),(o_+1,o_+3,o_+4),(o_+1,o_+4,o_+2),(o_+2,o_+4,o_+5)])
                if dep:
                    for i in rng.choice(np.arange(1,k),min(2,k-1),False):bolt(pts[i],a+rng.choice([-1,1])*rng.uniform(.6,1.1),L*rng.uniform(.35,.55),w*.6,dep-1)
            for i in range(8):bolt(c+np.array([np.cos(i*.785),0,np.sin(i*.785)])*.05,i*.785+rng.uniform(-.25,.25),rng.uniform(.15,.27),.0105,1)
            X_.put('silk|crackle',np.array(X),np.array(F),None,f'crack_{leg}{S}',np.array(Cc),np.tile([0,1.,0],(len(X),1)))
now('dressed')
if not os.environ.get('QUICK'):settle(FG)
FG.out();json.dump(dict(up=C.UP,order=C.B,tip=C.tip,star=STAR,muzzle=list(map(float,C.o((0,-.12,.43))))),open(FG.tag+'-bones.json','w'));now('done')
