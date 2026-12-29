# The rest of the Wandering Rocks, run by wanderrocks.py: the paint on the rocks, the serpent, the eagle, the fire and the sea.
picture(FG,'rock',[(RM['L'][0],RM['L'][1],'rock_L'),(RM['R'][0],RM['R'][1],'rock_R')]+small,rockpaint,1024 if STAR==1 else 1536,pick(576,640,704),1.);FG.tex['rock'].update(shine=192,bumps=pick(448,512,576));now('rocks painted')
ALL=lambda p:np.minimum(plain('L')(p),plain('R')(p));FG.tex['bone']=dict(rough=.42,metal=0)
def hull(p,k):return least_(ALL(p),np.sqrt((p[...,0])**2+(p[...,2])**2)-np.where((p[...,1]>BASEY-.12)&(p[...,1]<TOPY+.1),wide(np.clip((p[...,1]-BASEY)/H_,-.1,1.05))*1.12,-9.))
least_=np.minimum
# ------------------------------------------------------------------ the serpent
r_=pick(.052,.100,.150);HS=pick(.27,.47,.70)
THICK=lambda f:r_*np.interp(f,[0,.03,.10,.22,.42,.70,.86,.94,1.],pick([.05,.16,.38,.66,.96,1.06,.92,.74,.70],[.05,.20,.46,.74,.98,1.06,.92,.74,.70],[.05,.26,.60,.86,1.,1.05,.94,.78,.72]))
if STAR==1:KP=[[1.12,.05,.62],[.98,.14,.52],[.86,.42,.46],[.72,.62,.34],[.52,.72,.26],[.30,.70,.24],[.12,.76,.20],[-.10,.82,.15],[-.17,.87,-.02],[-.04,.92,-.16],[.13,.97,-.09],[.15,1.01,.05],[.10,1.04,.13]];HEAD,LOOK,LEN,NB,ab=[.40,1.17,.34],(2,48,0),2.35,20,(1.0,.55)
if STAR==2:KP=[[-.05,.04,1.55],[-.40,.04,1.32],[-.62,.05,1.02],[-.52,.12,.80],[-.40,.30,.60],[-.46,.52,.52],[-.74,.66,.42],[-.93,.70,.10],[-.78,.86,-.20],[-.50,1.0,-.02],[-.30,1.02,.24],[-.02,1.03,.36],[.24,1.10,.26],[.31,1.22,.0],[.12,1.32,-.24],[-.16,1.42,-.22],[-.29,1.52,.0],[-.18,1.60,.20]];HEAD,LOOK,LEN,NB,ab=[.40,1.76,.50],(10,42,0),5.0,30,(.95,.70)
if STAR==3:KP=[[.02,.05,1.12],[.04,.20,.98],[.10,.46,.80],[.34,.62,.68],[.72,.62,.52],[1.08,.64,.18],[1.06,.72,-.22],[.70,.80,-.62],[.10,.80,-.74],[-.50,.76,-.66],[-.98,.72,-.30],[-1.16,.66,.10],[-.96,.60,.50],[-.52,.66,.70],[-.05,.86,.66],[.30,1.14,.50],[.46,1.38,.26],[.44,1.52,-.02],[.26,1.56,-.28],[-.02,1.52,-.34],[-.28,1.50,-.20],[-.40,1.46,.06]];HEAD,LOOK,LEN,NB,ab=[-.62,2.02,.68],(8,34,0),9.7,40,(.55,.75)
def layon(P,want):      # move the line until the snake touches what it lies on
    for it in range(60):
        q=P.astype(f4);d=hull(q,0);n=slope(lambda z:hull(z,0),P,.02);w=want(np.linspace(0,1,len(P)));P=P+n*np.clip(w-d,-.012 if it<45 else 0,.04)[:,None]*np.r_[np.zeros(6),np.ones(len(P)-6)][:,None];P[:,1]=np.maximum(P[:,1],w*.9)
        if it<54:P=nd.gaussian_filter1d(P,3.,axis=0,mode='nearest')*.5+P*.5
    return P,n_(nd.gaussian_filter1d(slope(lambda z:hull(z,0),P,.02),6,axis=0))
P0,O0=layon(curve(KP,420),lambda u:THICK(np.clip(u*.86,0,1))*.94)
SN=Laid('',P0,O0,HEAD,LOOK,r_,LEN,NB,*ab);SN.J=J;SN.bones(B,UPS,J,[0,-.07*HS,-.05*HS]);print('spare',round(SN.rope()[3][-1]-SN.L,2));S=SN.S;L_=S.L
FG.B=B;FG.J=J
for k,l in FG.p.items():FG.p[k]=[(X,F,N,U,np.pad(W,((0,0),(0,len(B)-W.shape[1]))),C) for X,F,N,U,W,C in l]
def tone(K,a,Id,y,x):
    if STAR==3:      # all its colours are in the picture: purple, a chain of gold either side of the back, gold on the edge of every scale
        q=smooth(a,.10,.62)[...,None];c=(G_(76,24,92)*(1-q)+G_(120,46,132)*q)*(.58+.52*smooth(y,.05,.9)[...,None])*(1+.14*Id[...,:1]);c=c+(smooth(y,.70,.97)*(1-.5*x))[...,None]*A_([.16,.09,.13]);z=np.exp(-((a-.255)/.030)**4)[...,None]*(.55+.55*smooth(y,.15,.7))[...,None];c=c*(1-np.clip(z,0,1))+G_(244,176,72)*z;e=(smooth(x,.62,.92)*(1-smooth(a,.24,.34))*.40)[...,None];c=c*(1-e)+G_(206,130,70)*e;b=G_(212,160,184)*(.62+.42*smooth(y,.1,.9)[...,None])*(1-.30*smooth(x,.6,1.)[...,None]);return np.where((K==2)[...,None],b,c)
    e=smooth(y,.62,.97)*(1-.4*x);c=A_([.74,.73,.72])*(.60+.46*smooth(y,.05,.9)[...,None])*(1+.12*Id[...,:1])+e[...,None]*A_([.20,.20,.20]);b=A_([.93,.92,.90])*(.62+.42*smooth(y,.1,.9)[...,None])*(1-.25*smooth(x,.6,1.)[...,None]);return np.where((K==2)[...,None],b,c)
FG.tex['skin']=scales(FG.tag+'-skin',768,768,back=pick(16,20,22),rows=pick(14,16,18),belly=.155,tone=tone,rough=(.26,.55),deep=1.15,keel=.35,scute=1.3);FG.tex['skin'].update(size=pick(384,512,512),bumps=pick(384,384,512),shine=192,metal=0)
BACK,FLANK,BELLY=pick((G_(112,98,52),G_(142,124,70),G_(206,190,136)),(G_(26,104,100),G_(48,140,130),G_(168,204,178)),(G_(84,27,98),G_(114,44,126),G_(186,134,160)))
def hide(V,q,a,N):
    u=np.abs(a)/np.pi;w=smooth(u,.10,.55)[:,None];c=BACK*(1-w)+FLANK*w;be=smooth(u,.60,.78)[:,None];c=c*(1-be)+BELLY*be;n=.6*N1(V,4.)+.5*N2(V,10.)
    if STAR<3:bl=smooth(np.sin(q/r_*1.15)+.35*N1(V,6.),.25,.8)*(1-smooth(u,.30,.5));c=c*(1-pick(.46,.40)*bl)[:,None]
    else:
        sh=smooth(np.sin(q/r_*1.0)+.3*N1(V,5.),.5,.95)*(1-smooth(u,.10,.2));return np.clip(A_([1.,1.,1.])*(1-.30*sh)[:,None]*(1+.08*n)[:,None],0,1)
    return np.clip(c*pick(1.25,1.22,1.24)*(1+.10*n)[:,None],0,1)
thick=lambda s:THICK(np.asarray(s,float)/L_);V,F,U,q,a,N=S.skin(thick,sides=pick(20,26,28),ring=pick(.34,.27,.26),s0=.004,s1=L_+.012);FG.put('silk|skin',V,F,U*[1,1.2],SN.weigh(q,B),hide(V,q,a,N),N);now(f'serpent {len(F)}')
def headcolour(p,n,d):
    d['inside']=A_([.74,.30,.30]);t=d['belly'][:,None];c=(BACK*.45+FLANK*.62)*(1-t)+BELLY*t;c=c*(1-.45*d['stripe'])[:,None];m=d['mouth'][:,None]*.55;c=c*(1-m)+BELLY*1.05*m
    if STAR==3:k=np.exp(-((d['edge']-.0)/.30)**2)[:,None]*(1-t)*.42;c=c*(1-k)+G_(236,160,70)*k
    return c*pick(1.35,1.22,1.18)
VP=Viper(FG,pick((2600,1100),(3800,1500),(5600,2200)),headcolour,squash=(.92,.96,1.0),mat='silk|head',rough=(.24,.30),n=1024,size=pick(384,448,512),cell=pick((.070,.075),(.060,.065),(.055,.060)),seam=pick(.55,.62,.62))
FG.tex['eye']=dict(rough=.08,metal=0,glow=pick([.12,.07,.01],[.35,.22,.03],[.75,.42,.05]));VP.place(J['head'],SN.R0,HS,'head','jaw',eye=pick((.86,.62,.16),(.96,.72,.16),(1.,.74,.20)),big=1.10,fangs=(.90,.86,.74),tongue=(.42,.10,.12),fine=pick(100,140,200));FG.tex['head'].update(bumps=pick(320,384,448),shine=192);now('head')
# ------------------------------------------------------------------ the eagle: built open, set into the way it sits, then hung on a few bones
if STAR>1:exec(open(os.path.join(HERE,'wanderrocks_eagle.py')).read());now('eagle')
exec(open(os.path.join(HERE,'wanderrocks_fire.py')).read());now('fire and water')
for _k,_x in FG.tex.items():_x['q']=min(_x.get('q',90),86 if _k=='fire' else 80)      # lighter pictures; pack with 43000, 58000 and 72000 faces
if not os.environ.get('QUICK'):settle(FG,14,pick(.20,.24,.28),skip=('eye','fire','leaves','sea','spray','weed','head'),floor=.34,cast=lambda k:'fire' not in k and 'sea' not in k and 'spray' not in k and 'leaves' not in k);now('settled')
print(len(B),'bones');FG.out();json.dump(dict(up=UPS,order=B),open(FG.tag+'-bones.json','w'));pickle.dump(dict(base=SN.base,out=SN.out,head=SN.head,look=SN.look,r=SN.r,L=SN.L,n=len(SN.names)-1,a=SN.a,b=SN.b,perch=globals().get('PERCH')),open(FG.tag+'-line.pkl','wb'));now('done')
