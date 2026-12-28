# The Ibex of Almaqah (Sheba), from his painting: python ibex.py STAR. A mountain ibex; alabaster horns and a carved collar; then alabaster all through, lit from inside.
import bpy,os,sys,time,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from caprine import *
from PIL import Image,ImageDraw
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);rng=np.random.default_rng(90+STAR)
LK={1:dict(hump=.02,ribs=.55,bone=1.,girth=.90,leg=1.05,hk=1.04,head=(0,1.50,.77)),2:dict(hump=.045,ribs=.35,bone=.8,girth=.97,leg=1.12,hk=1.07,haunch=.70,tilt=30.,head=(0,1.74,.75),nape=(0,1.33,.55),throat=(0,1.13,.60)),3:dict(hump=.075,ribs=.2,bone=.6,girth=1.05,leg=1.18,hk=1.14,haunch=.72,tilt=32.,head=(0,1.83,.75),nape=(0,1.40,.55),throat=(0,1.18,.61))}[STAR]
C=Caprine({**dict(tilt=15.,lap=.45,face=1.1,nape=(0,1.17,.58),throat=(0,.98,.66)),**LK});H=C.H
for i,p in enumerate([(0,1.09,-.80),(0,1.10,-.86),(0,1.08,-.92),(0,1.04,-.97),(0,.99,-1.00)]):C.J[f'tail_{i+1}']=np.array(p)      # a short tail
C.tip=(0,.93,-1.02);bb=C.o((0,-.135,.27))
C.add('beard_1','jaw',bb);C.add('beard_2','beard_1',bb+[0,-.09,.01]);C.add('beard_3','beard_2',bb+[0,-.17,.01])
if STAR==3:C.add('moon','head',H+[0,.62,-.20])
C.lines();FG=Figure(f'x{STAR}',C.B,C.J);X_=Hide(FG,C);SM=Smith(X_,C.B,1.5);stuffs(FG.tex,seed=5,tarnish={1:1,2:.4,3:.3}[STAR],tag=FG.tag+'-');BRZ=G_(206,140,72);bn=lambda n,k=1:X_.bone(n,k);TG=FG.tag+'-'
ALA=G_(232,208,174);VEIN=G_(196,130,72)
# ---------------------------------------------------------------- pictures: the temple frieze, and the horn
def frieze(n=256):      # four panels side by side: an ibex walking, crescent and disc, an ibex face on, an ibex walking back
    q=4;W=n*4*q//2;Hh=n*q//2;S=Hh;im=Image.new('L',(W,Hh));D=ImageDraw.Draw(im)
    def side(x0,flip):
        P=lambda L:[(x0+(S*(1-x) if flip else S*x),S*y) for x,y in L];w=lambda k:int(S*k)
        D.polygon(P([(.22,.52),(.30,.46),(.55,.47),(.64,.40),(.67,.31),(.74,.27),(.86,.35),(.84,.40),(.74,.41),(.71,.52),(.66,.63),(.34,.64),(.24,.62)]),fill=255)
        for L in ([(.28,.58),(.25,.72),(.29,.86)],[(.35,.60),(.38,.73),(.36,.86)],[(.61,.60),(.58,.73),(.60,.86)],[(.67,.58),(.73,.70),(.69,.84)]):D.line(P(L),fill=255,width=w(.052),joint='curve')
        D.line(P([(.70,.29),(.64,.16),(.52,.10),(.39,.13),(.32,.23),(.33,.31)]),fill=255,width=w(.050),joint='curve');D.line(P([(.23,.53),(.17,.48)]),fill=255,width=w(.04));D.line(P([(.80,.40),(.79,.48)]),fill=255,width=w(.03))
    side(0,False);side(3*S,True);x=S;D.pieslice([x+S*.16,S*.16,x+S*.84,S*.84],0,360,fill=255);D.ellipse([x+S*.20,S*.02,x+S*.80,S*.62],fill=0);D.ellipse([x+S*.37,S*.22,x+S*.63,S*.48],fill=255)
    x=2*S;P=lambda L:[(x+S*a,S*b) for a,b in L]
    if STAR==3:      # a worshipper in a long robe, one hand raised, one on a staff
        D.ellipse([x+S*.40,S*.09,x+S*.58,S*.27],fill=255);D.polygon(P([(.31,.31),(.67,.31),(.63,.52),(.70,.84),(.27,.84),(.36,.52)]),fill=255)
        for L,k_ in (([(.36,.35),(.20,.44),(.15,.24)],.075),([(.63,.35),(.76,.48),(.84,.42)],.075),([(.84,.12),(.84,.88)],.045),([(.36,.84),(.36,.90),(.28,.90)],.06),([(.58,.84),(.58,.90),(.50,.90)],.06)):D.line(P(L),fill=255,width=int(S*k_),joint='curve')
        D.line(P([(.33,.54),(.65,.54)]),fill=0,width=int(S*.022));D.line(P([(.49,.58),(.47,.82)]),fill=0,width=int(S*.016));D.line(P([(.59,.58),(.62,.82)]),fill=0,width=int(S*.016))
    else:D.polygon(P([(.38,.40),(.62,.40),(.60,.62),(.555,.82),(.445,.82),(.40,.62)]),fill=255)
    for m in (1,-1) if STAR==2 else ():D.line([(x+S*(.5+m*a),S*b) for a,b in ((.06,.42),(.10,.24),(.22,.13),(.35,.18),(.40,.32),(.36,.44))],fill=255,width=int(S*.07),joint='curve');D.polygon([(x+S*(.5+m*a),S*b) for a,b in ((.11,.42),(.30,.50),(.13,.53))],fill=255)
    a=np.asarray(im)>128;d=nd.distance_transform_edt(a)/S;h=np.sqrt(np.clip(1-(1-np.clip(d/.045,0,1))**2,0,1));h=h+.35*np.clip(d-.045,0,.1)/.1;u=(np.arange(W)+.5)/S%1;v=(np.arange(Hh)+.5)/S;U,V=np.meshgrid(u,v);b=np.minimum(np.minimum(U,1-U),np.minimum(V,1-V));fr=np.exp(-((b-.045)/.014)**2)*.8+(b<.03)*.8
    for ex,ey,r_ in () if STAR==3 else ((2.44,.50,.018),(2.56,.50,.018)):h-=.5*np.exp(-(np.hypot(np.arange(W)[None]/S-ex,np.arange(Hh)[:,None]/S-ey)/r_)**2)
    h=np.maximum(h,fr);global RELIEF;RELIEF=nd.gaussian_filter(h,5.);h=nd.zoom(nd.gaussian_filter(h,q*.5),(2/q,2/q),order=1);r=np.random.default_rng(3);g=lambda s_:(lambda z:z/z.std())(nd.gaussian_filter(r.normal(size=h.shape),s_,mode='wrap'));n1,n2,n3=g(1.2),g(5),g(18);low=np.clip(nd.gaussian_filter(h,n/22)-h,-.5,1);h=h+.05*n1+.05*n2-.25*np.clip(n2-1.6,0,1)
    if STAR==2:c=np.ones(h.shape+(3,))*G_(246,230,204)*(1+.03*n1+.04*n3)[...,None];c=mixc(c,G_(150,112,74),np.clip(low*1.5+.12*np.clip(n3,0,2),0,.85));ro,me=.52,np.zeros(h.shape)
    else:c=np.ones(h.shape+(3,))*G_(190,140,94)*(1+.05*n1+.07*n3)[...,None];c=mixc(c,G_(64,40,27),np.clip(low*1.7+.10*np.clip(n3,0,2),0,.85));c=mixc(c,G_(240,196,140),np.clip(h-.72,0,.5)*1.1);ro,me=.50,np.full(h.shape,.12)
    save(np.clip(c,0,1),TG+'frieze-c.png');save(bumpmap(h,3.6),TG+'frieze-n.png');save(np.stack([np.ones(h.shape),np.full(h.shape,ro),me],-1),TG+'frieze-s.png');FG.tex['frieze']=dict(c=TG+'frieze-c.png',n=TG+'frieze-n.png',s=TG+'frieze-s.png',size=768 if STAR==3 else 640,bumps=768 if STAR==3 else 640,shine=128,q=88,**(dict(lift=.10) if STAR==3 else {}))
def hornpicture(n=256):      # one knob of the horn, tiled up its length: v runs from ring to ring
    r=np.random.default_rng(8);g=lambda s_:(lambda z:z/z.std())(nd.gaussian_filter(r.normal(size=(n,n)),s_,mode='wrap'));U,V=np.meshgrid((np.arange(n)+.5)/n,(np.arange(n)+.5)/n);a,b,c_=g((1.2,9)),g((5,2)),g(20);k=np.sin(np.pi*V)**.7;h=k*2+a*.18+b*.12
    if STAR==1:c=np.ones((n,n,3))*G_(168,138,104)*(.66+.42*k+.07*a+.06*c_)[...,None];c=mixc(c,G_(70,52,40),np.clip((1-k)*.8+.25*np.clip(b,0,2)-.1,0,.85));ro=.68
    else:vn=np.exp(-(np.abs(b*.7+c_)/.13)**2);c=np.ones((n,n,3))*ALA*(.86+.16*k+.02*a)[...,None];c=mixc(c,VEIN,np.clip((1-k)*.42+vn*.30,0,1));ro=.34
    save(np.clip(c,0,1),TG+'horn-c.png');save(bumpmap(nd.gaussian_filter(h,.7),1.5),TG+'horn-n.png');FG.tex['ibexhorn']=dict(c=TG+'horn-c.png',n=TG+'horn-n.png',rough=ro,metal=0,size=n,bumps=n,**(dict(lift=.12) if STAR==2 else dict(lift=.20) if STAR==3 else {}))
hornpicture()
if STAR>1:frieze()
# ---------------------------------------------------------------- the hide
def paint(p,n,kind):
    y=p[:,1];z=p[:,2];hl=C.i(p.astype(f4)).astype(float);f=lambda P:C.solid(P.astype(f4)).astype(float);skin=kind==0;h=np.zeros(len(p));h[skin]=-.4*np.clip(f(p[skin]),-.007,.007);on=np.where(kind==2,1.,smooth(hl[:,2],-.13,.02)*smooth(hl[:,1],-.26,-.13))      # never a hard line where head meets neck
    sf=smooth(hl[:,2],-.20,.08)*smooth(hl[:,1],-.32,-.12);nn=np.abs(n)**3+1e-6;nn=nn/nn.sum(1,keepdims=True);wob=.010*N3(p,6.);X=p[:,0]+wob;al=p@np.array([0,-.62,-.78]);cr=p@np.array([0,.78,-.62])+wob
    def fl_(F,a,k):      # each face of him is combed its own way: his sides down and back, his chest straight down, his back and face from front to back
        g=lambda u,v,w:F(np.c_[u*a,np.full(len(p),w)+u*.7,v*k],1.);b=nn[:,0]*g(cr,al,0)+nn[:,1]*g(X,z,7.3)+nn[:,2]*g(X,y,3.1);return (1-sf)*b/np.sqrt((nn**2).sum(1))+sf*F(hl*[a,a,k*1.2],1.)
    fine=fl_(N1,150,22);clump=fl_(N2,44,13);st=.62*fine+.50*clump+.25*fl_(N3,90,18)      # single hairs, and the clumps they lie in: down and back over his flanks, back along his face
    shag=smooth(z,-.05,.30)*smooth(y,.70,.95)*(1-sf)+.35-.30*sf      # longest on his neck and chest
    leg=smooth(-y,-.60,-.36);belly=smooth(-n[:,1],.25,.75)*(y>.50)*(np.abs(z)<.62)*(1-leg);nose=np.clip(np.exp(-((hl[:,2]-.415)/.030)**2)*(hl[:,1]>-.14)*on,0,1);eye=np.clip(np.exp(-(np.linalg.norm((np.abs(hl)-[.088,.010,.152])/[.030,.024,.034],axis=1))**2)*(hl[:,1]>-.1)*skin,0,1);big=N1(p,2.5)+.5*N2(p,6.3);inner=smooth(np.abs(hl[:,0]),.165,.205)*(hl[:,1]>-.12)*(hl[:,2]>-.40)*(kind!=1)
    if STAR<3:
        h+=(.0013*st+.0019*shag*(np.abs(clump)**.7*np.sign(clump)))*np.where(skin,1,.3)*(1-.6*leg);A,B,D_,E_=(G_(186,138,92),G_(122,84,56),G_(222,182,132),G_(92,64,46)) if STAR==1 else (G_(176,106,60),G_(112,62,38),G_(224,152,92),G_(74,44,32))
        c=np.ones((len(p),3))*A;c=mixc(c,B,smooth(big,-.6,1.5)*.34);c=mixc(c,D_,smooth(n[:,1],.30,.95)*(1-leg)*.35+smooth(clump,.2,1.5)*.30);c=mixc(c,c*.52,np.clip(-st*.62,0,1)*.62);c=mixc(c,D_*1.04,np.clip(st*.6-.2,0,1)*.60)
        c=mixc(c,G_(244,226,198),belly*.9*(1 if STAR==1 else smooth(z,-.42,-.30)*smooth(-z,-.36,-.22)*smooth(-np.abs(p[:,0]),-.22,-.15)));c=mixc(c,G_(238,214,180),smooth(-hl[:,1],.085,.16)*on*smooth(hl[:,2],.10,.26)*.16);c=mixc(c,E_,np.exp(-(np.abs(p[:,0])/.035)**2)*smooth(n[:,1],.4,.9)*(y>1.)*(z<.35)*.7);c=mixc(c,E_,leg*smooth(np.where(z>0,n[:,2],n[:,2]),-.1,.7)*.75);c=mixc(c,E_,smooth(z,.40,.70)*smooth(-y,-1.15,-.75)*smooth(y,.45,.70)*smooth(n[:,2],-.1,.7)*.22)
        c=mixc(c,G_(234,206,170),leg*smooth(-n[:,2],.2,.8)*(.45 if STAR==1 else .10));c=mixc(c,G_(232,196,166),inner*smooth(n[:,2],.0,.5)*.35);c=mixc(c,G_(52,36,30),nose*.85+eye*.80)
        if STAR==1:dust=smooth(.22+.06*N1(p,7)-y,-.03,.08);c=mixc(c,G_(214,184,144),dust*.55+smooth(N2(p,8)+.5*N1(p,22),1.0,1.7)*.30)
    else:      # alabaster: cloudy bands, amber where the stone is deep, light where it is thin
        q=p@np.array([[1.,.2,0],[.1,.55,.4],[0,-.35,1.]]);band=N1(q*[3,9,3.4],1.)+.55*N2(q*[7,21,8],1.)+.25*N3(q*[16,44,18],1.);vn=np.exp(-(np.abs(N2(q,3.1)+.55*N1(q,7.3)+.25*N3(q,17))/.085)**2);h+=.0006*st*np.where(skin,1,.3)+.0004*N3(p,40)-.0012*vn*skin
        c=np.ones((len(p),3))*ALA;c=mixc(c,G_(250,236,212),smooth(band,.1,1.5)*.75);c=mixc(c,VEIN,smooth(-band,.1,1.5)*.46);c=mixc(c,G_(206,132,70),vn*.50*smooth(big,-1.,1.));h+=.0011*shag*clump*skin;c=mixc(c,VEIN,np.clip(-st*.5,0,1)*.42);c=mixc(c,G_(222,158,96),belly*.45+smooth(-n[:,1],-.1,.6)*(1-leg)*.45);c=mixc(c,G_(255,196,120),leg*smooth(.34-y,-.1,.3)*.45);c=mixc(c,G_(214,156,94),smooth(-y,-.17,-.12))
        ax=np.abs(hl[:,0]);hy=hl[:,1];hz=hl[:,2];spot=lambda a,s_:np.exp(-(((ax-a[0])/s_[0])**2+((hy-a[1])/s_[1])**2+((hz-a[2])/s_[2])**2));fc=on*(ax<.15);BR=G_(136,76,40)      # his face: sockets, the hollows beside his nose, nostrils and mouth
        c=mixc(c,G_(250,232,204),fc*smooth(.034-ax,-.012,.012)*smooth(n[:,1],.1,.6)*smooth(hz,.10,.16)*.7);c=mixc(c,BR,np.clip(fc*(.98*spot((.084,.004,.160),(.046,.040,.054))+.85*spot((.060,-.036,.245),(.026,.030,.100))+.60*spot((.074,-.095,.10),(.04,.06,.07))),0,.9))
        c=mixc(c,G_(96,52,30),np.clip(fc*(.95*spot((.040,-.027,.412),(.022,.011,.022))+.85*np.exp(-((hy+.094+.02*(ax>.052)*(ax-.052))/.0065)**2)*smooth(hz,.27,.31)+.8*np.exp(-(ax/.005)**2)*(hz>.40)*(hy>-.09)*(hy<-.03)),0,.92));c=mixc(c,BR,.62*(kind==0)*(1-on)*np.exp(-((hl[:,1]+.24)/.10)**2)*smooth(hz,-.10,.06));c=mixc(c,G_(206,140,96),fc*smooth(hz,.375,.41)*(hy>-.09)*(hy<-.01)*.40)
    hv=kind==1
    if hv.any():
        b=.5+.5*np.sin(y*520+2*N1(p,20));ch=np.ones((len(p),3))*{1:G_(110,84,64),2:G_(84,60,46),3:G_(222,162,96)}[STAR];ch=ch*(1-.16*b+.10*N3(p,24))[:,None];ch=mixc(ch,ch*.55,smooth(y,.05,.11)*.7);c=np.where(hv[:,None],ch,c);h=np.where(hv,.0009*b,h)
    return np.clip(c,0,1),h
keep_h=lambda m:lambda c:(lambda q:(q[:,2]>-.075-m)&(q[:,1]>-.17-m)&(np.abs(q[:,0])<.36))(C.i(c.astype(f4)))
nb,nh={1:(11500,5600),2:(11500,5600),3:(13500,6000)}[STAR];lo,hi=(0,.0,-1.0),(.50,1.85 if STAR==1 else 2.15,1.45)
b=half(C.solid,lo,hi,.0076,nb,keep=lambda c:~keep_h(-.008)(c));now('body')
hd=half(C.solid,(0,H[1]-.42,H[2]-.22),(.52,H[1]+.36,H[2]+.72),.0050,nh,keep=keep_h(0));jw=half(C.jaw,(0,H[1]-.50,H[2]-.10),(.22,H[1]+.1,H[2]+.62),.0066,650);now('head')
hoof=lambda fr:half(lambda p:C.hoof(p,fr),(.05,-.012,.22) if fr else (.05,-.012,-.75),(.36,.15,.56) if fr else (.36,.15,-.40),.0046,700,mid=False)
hf,hb=hoof(True),hoof(False);wb,wh=C.weights(b[0]),C.weights(hd[0]);jwt=smooth(C.i(jw[0].astype(f4))[:,2:3].astype(float),.03,.10);wj=bn('jaw',len(jw[0]))*jwt+bn('head',len(jw[0]))*(1-jwt);lit=dict(lift=.13) if STAR==3 else {}
X_.skin('body',[(*b,wb,0),(*hf,bn('fore_L_4',len(hf[0])),1),(*hb,bn('hind_L_4',len(hb[0])),1)],paint,1536,size={1:832,2:832,3:896}[STAR],bumps={1:704,2:704,3:704}[STAR],rough={1:.86,2:.72,3:.34}[STAR],q=88,**lit)
X_.skin('head',[(*hd,wh,0),(*jw,wj,2)],paint,1024,size=640,bumps=640,rough={1:.84,2:.70,3:.32}[STAR],q=90,**lit);now('painted')
TR=X_.tree();two_=lambda a:np.vstack([a,a*[-1,1,1]]);BF=two_(b[0]);BFf=np.vstack([b[1],b[1][:,::-1]+len(b[0])]);BN=two_(b[2]);BW=np.vstack([wb,C.mirror(wb)]);HF=two_(hd[0]);HFf=np.vstack([hd[1],hd[1][:,::-1]+len(hd[0])]);HN=two_(hd[2]);HW=np.vstack([wh,C.mirror(wh)])
hd_=lambda v:n_(np.asarray(C.o(tuple(v)),float)-np.asarray(C.o((0,0,0)),float))
for m in (1,-1):      # a goat's eyes, the pupil a bar; at three stars they are lamps
    c=C.o((m*.082,.012,.152) if STAR<3 else (m*.0785,.013,.1585));r_=C.k['hk']*.0250;q,qf=boss(r_,700,1.);f_=hd_((m*.74,-.02,.66) if STAR<3 else (m*.42,-.02,.90));u_=n_(np.cross(hd_((0,1,0)),f_));v_=np.cross(f_,u_);z,a,e_=q@f_/r_,q@u_/r_,q@v_/r_;pu=(np.abs(a)<.56)&(np.abs(e_)<.25)&(z>0);FG.tex['eye']=dict(rough=.10,metal=0,**(dict(glow=[1.,.86,.62]) if STAR==3 else {}))
    X_.put('silk|eye',c+q,qf,None,'head',np.where(pu[:,None],G_(14,9,8),np.where((z>.50)[:,None],G_(232,164,70),G_(70,42,26))) if STAR<3 else np.ones(3))
# ---------------------------------------------------------------- hair: neck and withers, the skirt of his belly, his beard and tail. In alabaster it is carved
DK={1:G_(196,146,98),2:G_(184,108,62),3:G_(228,192,146)}[STAR];TP={1:G_(236,196,146),2:G_(232,156,94),3:G_(248,228,196)}[STAR];hm='silk|hair' if STAR<3 else 'silk|carved'
if STAR==3:FG.tex['carved']=dict(rough=.34,metal=0,glow=[.10,.066,.030])
CC,CX,CW=np.array([0,1.10,.53]),n_(np.array([0,.80,.60])),{1:0,2:.080,3:.135}[STAR];off=lambda P:1. if STAR==1 else ((P-CC)@CX<-CW-.012)|((P-CC)@CX>CW+.115)      # no hair where the collar lies, nor so near above that it would hang over it
BL=C.i(BF.astype(f4)).astype(float);ear=1.*~((np.abs(BL[:,0])>.10)&(BL[:,1]>-.10)&(BL[:,2]>-.40));nk=ear*smooth(BF[:,2],.12,.34)*smooth(BF[:,1],.80,.94)*off(BF)*np.maximum(smooth(BN[:,2],.45,.8)*smooth(.20-np.abs(BF[:,0]),0,.06),0);crest=ear*smooth(BN[:,1],.45,.8)*(BF[:,1]>1.0)*smooth(.10-np.abs(BF[:,0]),0,.04)*(BF[:,2]>-.70)
kw=dict(mat=hm,rows=5,sides=4,curl=.10)
n1=0 if STAR>1 else X_.coat(BF,BFf,BN,BW,nk,{1:.046,2:.042,3:.046}[STAR],lambda p:np.array([np.sign(p[0])*.10,-1.,-.45]),(.11,.18),(.036,.050),DK,TR,3,tip=TP,lift=.09,fall=.40,**kw);n2=X_.coat(BF,BFf,BN,BW,crest*(1-nk)*off(BF),.054,lambda p:np.array([np.sign(p[0])*.5,-.1,-1.]),(.09,.14),(.032,.044),DK*.9,TR,4,tip=TP if STAR==1 else DK,lift=.13,fall=.32,**kw)
sk=smooth(-BN[:,1],.10,.6)*(BF[:,1]<.76)*(BF[:,1]>.50)*(BF[:,2]>-.36)*(BF[:,2]<.60);n3=0 if STAR>1 else X_.coat(BF,BFf,BN,BW,sk,.052,lambda p:np.array([np.sign(p[0])*.2,-1.,-.5]),(.06,.10),(.030,.042),DK if STAR==3 else G_(196,160,120),TR,5,tip=TP if STAR==3 else G_(244,224,194),lift=.25,fall=.6,**kw)
q=C.i(HF.astype(f4)).astype(float);nape=smooth(-q[:,2]-.022,0,.015)*(np.abs(q[:,0])<.128)*np.where(np.abs(q[:,0])>.06,q[:,1]<.03,1);n4=X_.coat(HF,HFf,HN,HW,nape,.048,lambda p:np.array([np.sign(p[0])*.25,-1.,-.5]),(.09,.13),(.032,.044),DK,TR,6,tip=TP if STAR==1 else DK,lift=.22,fall=.45,**kw)
now(f'locks {n1} {n2} {n3} {n4}')
for i in range(20 if STAR==1 else 0):
    u=(i%5)/4*2-1;row=i//5;p=C.o((u*.034,-.124+.004*abs(u),.325-.045*row));X_.lock(p,n_(np.array([u*.6,-.5,.6-.5*row])),np.array([u*.10,-1.,.10-.06*row]),({1:.15,2:.20,3:.27}[STAR]-.030*row)*rng.uniform(.88,1.12),.046,bn('beard_1')[0]*.45+bn('beard_2')[0]*.55 if row<2 else bn('beard_1')[0],DK*rng.uniform(.8,1.)*(.8 if STAR<3 else 1),None,i,7,6,lift=.1,fall=.55,curl=.12,tip=TP,mat=hm)
for i in range(11 if STAR>1 else 0):      # and later only a tuft, close under his chin and the colour of his coat
    u=[-.8,-.27,.27,.8,-.6,0,.6,-.5,0,.5,0][i];row=(0,0,0,0,1,1,1,2,2,2,3)[i];p=C.o((u*.026,-.128+.004*abs(u),.318-.030*row));X_.lock(p,n_(np.array([u*.6,-.6,.5-.4*row])),np.array([u*.05,-1.,-.12]),(.088-.012*row-.012*abs(u))*rng.uniform(.92,1.08)*C.k['hk'],.034,bn('beard_1')[0],DK*rng.uniform(.82,.95),None,i,6,5,lift=.05,fall=.45,curl=.06,tip=DK*.95,mat=hm)
for i in range(24):a=i*2.4;u=i/24;j=min(4,int(u*5));d=np.array([np.cos(a),np.sin(a)*.8,0]);p=C.J[f'tail_{j+1}'];X_.lock(p+d*.016,n_(d+[0,.2,-.2]),np.array([0,-.35,-1.])+d*.4,rng.uniform(.13,.19),.052,bn(f'tail_{j+1}')[0],DK*rng.uniform(.75,1.1),None,60+i,6,5,lift=.25,fall=.5,tip=TP,mat=hm)
# ---------------------------------------------------------------- horns, a knob to every year
h0=C.o((.046,.080,.004));rel=lambda *P:[tuple(h0+np.array(v)) for v in P]
def horns(pts,rad,rings,sides=16,chips=()):
    out=[]
    for m in (1,-1):
        k=rings*4+1;c=curve(np.array(pts,float)*[m,1,1],k);t=np.linspace(0,1,k);R=np.interp(t,np.linspace(0,1,len(rad)),rad);ph=(t*rings)%1;kn=np.sin(np.pi*ph)**.8*np.where(t<.86,1,.15);chip=np.zeros(k)
        for s_,at,dp in chips:
            if s_==m:chip+=dp*np.exp(-((t*rings-at)/.42)**2)
        T=n_(np.gradient(c,axis=0));o0=n_(np.cross([1.,0,0],T[0]))*1.;P=[];Q=[]
        X,F,U,N=tube(c,R*(1+.05*kn),sides,None,1.,u0=np.array([m*1.,0,0]))      # u0 out to the side, so a quarter turn round is the front of the horn
        ang=U[:-2,0]*6.2832;i=np.repeat(np.arange(k),sides+1);cen=c[i];r=X[:-2]-cen;up=np.maximum(-np.sin(ang),0);X[:-2]=cen+r*(1+.24*up**1.5*kn[i]-chip[i]*np.clip(np.cos(ang-4.4)*1.3-.2,0,1))[:,None];N=normals(X,F)
        for a in range(k):N[a*(sides+1)]=N[a*(sides+1)+sides]=n_(N[a*(sides+1)]+N[a*(sides+1)+sides])
        X_.put('silk|ibexhorn',X,F,U*[1,rings],'head',np.ones(3)*(1-.35*(1-smooth(U[:,1],0,.05))-.25*smooth(chip[np.r_[i,0,k-1]],.1,.5))[:,None],N);out.append((c,R))
    return out
if STAR==1:HR=horns(rel((-.005,-.05,.04),(.035,.10,.0),(.085,.24,-.10),(.130,.31,-.27),(.160,.28,-.45),(.170,.17,-.57)),[.062,.060,.054,.044,.030,.006],15,14,chips=((1,4.4,.7),(-1,8.5,.8),(1,10.5,.65),(-1,2.4,.55)))
elif STAR==2:HR=horns(rel((-.005,-.05,.05),(.045,.14,.02),(.130,.33,-.10),(.225,.44,-.30),(.310,.40,-.52),(.350,.23,-.68),(.350,.05,-.72)),[.076,.075,.070,.060,.047,.030,.006],18,16)
else:HR=horns(rel((-.005,-.06,.05),(.050,.14,.04),(.160,.36,-.02),(.340,.50,-.12),(.540,.46,-.22),(.665,.27,-.28),(.670,.03,-.28),(.570,-.15,-.22),(.430,-.19,-.12)),[.092,.092,.088,.080,.069,.056,.042,.026,.006],26,18)
if STAR==2:
    for c,R in HR:
        for u,hw in ((.030,.034),(.24,.034),(.44,.030)):
            k=u*(len(c)-1);i=int(k);d=n_(c[i+1]-c[i]);g=R[i]*1.27;SM.lathe([(-hw*1.15,g*.90),(-hw*1.1,g*1.10),(-hw*.80,g*1.13),(-hw*.68,g*1.03),(-hw*.2,g*1.07),(hw*.2,g*1.07),(hw*.68,g*1.03),(hw*.80,g*1.13),(hw*1.1,g*1.10),(hw*1.15,g*.90)],c[i],d,'metal|engraved','head',BRZ,20,uv=(3,9))
            for j in range(10):a=j*.6283;e1=n_(np.cross(d,[0,0,1.]));e2=np.cross(d,e1);dr=np.cos(a)*e1+np.sin(a)*e2;v,f=boss(.0125,14,.8);X_.put('metal|metal',v+c[i]+dr*g*1.08,f,v[:,:2]*20,'head',BRZ*1.2)
now('horns')
# ---------------------------------------------------------------- carved slabs, laid round him on a strap
AV=np.vstack([BF,HF]);AF=np.vstack([BFf,HFf+len(BF)]);AW=np.vstack([BW,HW]);
def slabs(cc,axis,hw,count,th,keepv,first=0,gap=.05,spans=None,relief=0,grid=(7,9)):
    Fv=AF[keepv(AV)[AF].all(1)];ax=n_(np.array(axis,float));m=count*6;kt=cKDTree(AV);g_=grid[1];A=[ringed(C,np.asarray(cc)+ax*v*hw,axis,.010,AV,Fv,m) for v in (-1,0,1)];R=[a[0] for a in A];D=A[1][1];q=np.linspace(-1,1,grid[0]);u=np.linspace(-1,1,grid[1])      # spans: (from, to, panel) in turns, when the stones differ in width
    for s_ in range(count):
        c0,hw_,pn=((s_+.5)*6,3*(1-gap),(s_+first)%4) if not spans else ((spans[s_][0]+spans[s_][1])/2*m,(spans[s_][1]-spans[s_][0])/2*m-.055*m/count*2*gap/.05*.5,spans[s_][2]);P=[];N0=[];Ed=[];U=[]
        for v in q:
            for w in u:
                i=c0+w*hw_;i0=int(np.floor(i))%m;fr=i-np.floor(i);vv=v;L=lambda Z:Z[i0]*(1-fr)+Z[(i0+1)%m]*fr;r=L(R[1])*(1-abs(vv))+L(R[0] if vv<0 else R[2])*abs(vv) if abs(vv)<=1 else L(R[1])+(L(R[0] if vv<0 else R[2])-L(R[1]))*abs(vv);d=n_(L(D));e=min(1-abs(v),(1-abs(w)));k=np.sqrt(np.clip(1-(1-min(1,e/.22))**2,0,1));tu,tv=(w*.5+.5+pn)/4,(.5+v*.5) if ax[1]<0 else (.5-v*.5);P.append(r+d*(th*k-.006*(1-k)+(relief*nd.map_coordinates(RELIEF,[[(tv)*RELIEF.shape[0]],[tu*RELIEF.shape[1]]],order=1,mode='nearest')[0]*k if relief else 0)));N0.append(d);U.append((tu,tv));Ed.append(.42+.58*smooth(k,.55,.98) if relief else 1.)
        P=np.array(P);F=np.array([z for i in range(grid[0]-1) for j in range(grid[1]-1) for z in ((i*g_+j,i*g_+j+1,i*g_+g_+j),(i*g_+j+1,i*g_+g_+1+j,i*g_+g_+j))]);N=normals(P,F)
        if (N*np.array(N0)).sum()<0:F=F[:,::-1];N=-N
        w=AW[kt.query(P.mean(0))[1]][None];X_.put('metal|frieze',P,F,np.array(U),np.repeat(w,len(P),0),np.array(Ed)[:,None]*(1.,.94,1.03)[s_%3]*np.ones(3),N)
    P=np.vstack([r+D*.004 for r in R]);k=len(D);F=np.array([z for i in range(2) for j in range(k-1) for z in ((i*k+j,i*k+j+1,i*k+k+j),(i*k+j+1,i*k+k+j+1,i*k+k+j))]);N=normals(P,F)
    if (N*np.tile(D,(3,1))).sum()<0:F=F[:,::-1];N=-N
    X_.put('metal|metal',P,F,P[:,:2]*8,AW[kt.query(P)[1]],G_(168,112,66) if STAR==2 else BRZ*.6,N);return R,D,ax
def cord(R,D,out,r,mat,tone):L=R+D*out;W=AW[cKDTree(AV).query(R)[1]];W=nd.gaussian_filter1d(W[:-1],2.5,axis=0,mode='wrap');SM.bead(L,r,mat,tone,np.vstack([W,W[:1]]),7,closed=True,twist=8)
if STAR>1:
    nkv=lambda V:(V[:,2]>.05)&(V[:,1]>.62)&(lambda q:(q[:,2]<-.02)|(q[:,1]<-.23))(C.i(V.astype(f4)))&(np.abs(V[:,0])<.42)
    if STAR==2:
        R,D,ax=slabs((0,1.10,.53),(0,.80,.60),.078,9,.028,nkv)
        for k in (0,2):cord(R[k],D,.012,.0095,'metal|metal',BRZ*1.05)
    else:      # one great collar: a worshipper at his breast, an ibex on either side of him, then crescents and more ibexes
        E_=[0,.055,.200,.330,.450];sp=[(.695,.805,2)]+[(.75+a,.75+b,p) for a,b,p in zip(E_[1:],E_[2:],(0,1,3))]+[(.75-b,.75-a,p) for a,b,p in zip(E_[1:],E_[2:],(3,1,0))]+[(1.2,1.3,1)]
        R,D,ax=slabs((0,1.12,.535),(0,.80,.60),.128,8,.040,nkv,spans=sp,relief=.020,grid=(35,41))
if STAR==3:
    # the full moon between his horns: a ring of light, heavy below
    k=73;a=np.linspace(0,2*np.pi,k);c=C.J['moon'];rr=.315;L=c+np.c_[np.sin(a)*rr,-np.cos(a)*rr*1.,0*a];Rm=.022+.046*np.clip(.5+.5*np.cos(a),0,1)**1.6;L=L+np.c_[0*a,-.0*a,0*a];P=[];U=[];sd=12
    for i in range(k):
        o_=n_(L[i]-c);
        for j in range(sd+1):b_=j/sd*2*np.pi;P.append(L[i]-o_*(Rm[i]-.017)*.6+o_*np.cos(b_)*Rm[i]+np.array([0,0,1.])*np.sin(b_)*Rm[i]*.62);U.append((i/(k-1)*4,j/sd))
    P=np.array(P);F=np.array([z for i in range(k-1) for j in range(sd) for z in ((i*(sd+1)+j,i*(sd+1)+j+1,(i+1)*(sd+1)+j),(i*(sd+1)+j+1,(i+1)*(sd+1)+j+1,(i+1)*(sd+1)+j))]);N=n_(P-np.repeat(L,sd+1,0))
    if (np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])*N[F[:,0]]).sum()<0:F=F[:,::-1]
    r=np.random.default_rng(2);n=128;g=lambda s_:(lambda z:z/z.std())(nd.gaussian_filter(r.normal(size=(n,n)),s_,mode='wrap'));cr=g(4)+.5*g(9);cm=np.ones((n,n,3))*G_(255,208,118);cm=mixc(cm,G_(240,152,60),np.clip(cr*.4,0,.7));save(np.clip(cm,0,1),TG+'moon-c.png');FG.tex['moonlight']=dict(c=TG+'moon-c.png',unlit=1,size=128);X_.put('silk|moonlight',P,F,np.array(U),'moon',np.ones(3),N)
now('dressed')
# he stands taller than any bull: everything between hoof and elbow is drawn out, and the rest goes up with it
RISE={1:.15,2:.17,3:.19}[STAR]
def taller(P):
    P=np.array(P,float);P[...,1]+=RISE*np.clip((P[...,1]-.15)/.45,0,1);return P
mz=taller(C.o((0,-.12,.43)));C.tip=tuple(taller(C.tip))
for k_ in FG.J:FG.J[k_]=taller(FG.J[k_])
for L_ in FG.p.values():
    for i_,q_ in enumerate(L_):L_[i_]=(taller(q_[0]),*q_[1:])
if not os.environ.get('QUICK'):settle(FG,skip=('moon','crackle'))
FG.out();json.dump(dict(up=C.UP,order=C.B,tip=C.tip,star=STAR,muzzle=list(map(float,mz)),rise=RISE),open(FG.tag+'-bones.json','w'));now('done')
