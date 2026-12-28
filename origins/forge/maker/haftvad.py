# The Worm of Haftvad (Persia): in a bitten apple; as big as a horse, wound in its own silk; as big as an elephant, with a fort on its back.
# python haftvad.py STAR      (QUICK=1 leaves out the soft shading; KEEP=1 keeps the carved pieces)
import bpy,sys,os,time,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from serpent import *
from gear import *
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True)
N1,N2,N3=Noise(7),Noise(17),Noise(31);A_=np.array;tau=2*np.pi
# ------------------------------------------------------------------ the line it lies along, and how fat it is
#        body  chest  head
SHAPE={1:(.158,.158,.66),2:(.335,.285,1.16),3:(.400,.350,1.42)}
TH,NK,HS=SHAPE[STAR]
def line(v=None):      # tail first: forward along its left side, round behind, and up over the front
    g=lambda k,i=0:float(v[k][i]) if v is not None and k in v else 0.
    if STAR==1:P=A_([[0,.26,-.02],[0,.42,.05],[0,.60,.09],[0,.80,.03],[0,.98,-.06],[0,1.14,-.05],[0,1.24,.06],[0,1.25,.17]])-A_([0,.045,0]);return curve(P,500),.16
    P=A_([[.40,.36,.72],[.46,.39,.34],[.47,.40,-.06],[.36,.41,-.46],[.02,.42,-.74],[-.33,.44,-.62],[-.40,.50,-.30],[-.27,.68,-.02],[-.10,.94,.13],[0,1.21,.15],[0,1.45,.17],[0,1.61,.27],[0,1.66,.41]])
    if STAR==2:P=P*[.80,.80,.82];P[8:]+=A_([[0,.02,-.02],[0,.05,-.05],[0,.08,-.05],[0,.10,-.03],[0,.10,0]]);P[:,1]+=.02
    P[:3,0]+=g('tail')*.10*np.sin(g('tail',1)+A_([0,-.8,-1.6]))*A_([1.,.7,.3])
    C=curve(P,900);k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];h=int(np.argmin(np.linalg.norm(C-P[6],axis=1)));f=k/k[h]      # the hips are where it leaves the ground
    a=smooth(f,.10,.35)*(1-smooth(f,.80,1.05));C[:,1]+=g('wave')*np.clip(np.sin(g('wave',1)-f*7.5),-.25,1)*a+g('up')*smooth(f,.45,.95)*(1-smooth(f,1.,1.3))*1.
    return C,k[h]
C,hip=line();NB,CB={1:(7,1),2:(8,8),3:(8,8)}[STAR];SP=Serpent(C,hip,NB,CB);L=SP.L
B=['root'];UPS={'root':None};J={'root':np.zeros(3)};SP.bones(B,UPS,J)
def bone(n,up,at):B.append(n);UPS[n]=up;J[n]=np.array(at,float)
HJ=J['head'];hw=lambda p:HJ+HS*np.asarray(p,float)
bone('jaw','head',hw([0,-.10,.06]))
for m,k in ((1,'L'),(-1,'R')):bone(f'fang_{k}','head',hw([m*.105,-.125,.335]))
nk=lambda f:SP.hip+(L-SP.hip)*f
ARMS=[] if STAR==1 else [('a',nk(.60),2.02,{2:.205,3:.235}[STAR],.112),('b',nk(.42),2.10,{2:.160,3:.185}[STAR],.092)]      # name, where along it, how far round from the back, length of each half, thickness
def r_(s):
    s=np.asarray(s,float);f=s/SP.hip;n=np.clip((s-SP.hip)/(L-SP.hip),0,1.2)
    if STAR==1:return NK*np.interp((s)/L,[0,.3,.6,.8,.92,1.],[.92,1.,1.06,1.02,.96,.86])
    e=np.clip(s/(TH*1.0),0,1);r=TH*np.sqrt(np.clip(1-(1-e)**2,0,1))*np.interp(f,[0,.3,.6,.85,1.],[.84,.95,1.03,1.05,1.0])
    return np.where(s<SP.hip,r,NK*np.interp(n,[0,.18,.36,.55,.72,.86,.95,1.],[TH/NK,1.12,1.06,1.08,.97,.90,.88,.84]))
armP={}
for nm,q,a,l,r in ARMS:
    for m,k in ((1,'L'),(-1,'R')):
        p,o,t=SP.spot(q,a*m,float(r_(q))*.74);d=n_(o*A_([1.,.4,1.])+A_([m*.30,-.10,.45]));e=p+d*l*1.05;w=e+n_(A_([m*.02,-1.,.24]))*l*1.05;up='neck_'+str(int(np.clip((q-SP.hip)/(L-SP.hip)*NB,1,NB-1)));bone(f'arm_{nm}{k}1',up,p);bone(f'arm_{nm}{k}2',f'arm_{nm}{k}1',e);armP[nm+k]=(p,e,w,q,l,r)
if STAR==3:
    for k,o in (('T',[0,.30,-.12]),('B',[0,.05,-.36]),('L',[.30,.0,-.06]),('R',[-.30,.0,-.06]),('F',[0,-.32,.06])):bone('mane_'+k,'head',hw(o))
    DK=A_([0,1.035,-.745]);TILT=np.radians(7);RT=A_([[1,0,0],[0,np.cos(TILT),-np.sin(TILT)],[0,np.sin(TILT),np.cos(TILT)]]).T;dk=lambda p:DK+np.asarray(p,float)@RT.T;bone('fort','hips',DK)      # the deck's own measure: x across, y up, z forward
    WHEEL=[(m,z,r) for m in (1,-1) for z,r in ((.345,.275),(-.155,.245),(-.500,.185))]
    for i,(m,z,r) in enumerate(WHEEL):bone(f'wheel_{i+1}','fort',dk([m*.50,.045+r,z]))
    FLAGS=[dk(p) for p in ([-.10,1.25,.24],[.17,1.06,-.28],[-.25,.89,-.42])]
    for i,p in enumerate(FLAGS):bone(f'flag_{i+1}','fort',p)
class P_:pass
P=P_();P.B=B;P.UP=UPS;P.J=J
FG=Figure(f'hv{STAR}',B,J);SM=Smith(FG,B,1.4);stuffs(FG.tex,seed=5,tarnish=.35,tag=FG.tag+'-');one=lambda b,n:FG.bone(b,n)
# ------------------------------------------------------------------ its skin: fat rings, creased between, wet, and full of small dark holes
CREAM,FOLD,ROSE,UMB=A_([.86,.70,.475]),A_([.40,.225,.105]),A_([.70,.44,.30]),A_([.16,.085,.045]);RINGS=8
def grub(file,n=1024,seed=3):
    r=np.random.default_rng(seed);U,V=np.meshgrid((np.arange(n)+.5)/n,(np.arange(n)+.5)/n);g=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(n,n)),s_,mode='wrap'));a1,a2,a4,a9,a30=g(1),g(2.4),g(5),g(13),g(44);w1,w2=g((2.2,20)),g((4.5,44));lo=g((26,60))
    x=V*RINGS+.055*lo;f=x%1;dome=1-np.abs(2*f-1)**3.2;H=.62*dome
    for c,k,d in ((.36,.05,.34),(.66,.05,.42)):o=c+.07*w2+.03*a30;m_=smooth(g((12,90)),-.7,.5);H-=d*.55*np.exp(-((f-o)/k)**2)*m_      # lesser folds inside each ring; they fade in and out round it
    H+=.026*w1+.022*w2+.026*a4+.012*a2+.006*a1;lon=np.abs(g((16,3.2)));H-=.085*np.exp(-(lon/.13)**2)*smooth(1-dome,.02,.5)      # short creases that run the other way, out of the folds
    hole=np.zeros((n,n),'f4');rim=hole.copy()
    pts=[(u,(j+.5+.12*r.normal())/RINGS,r.uniform(.0085,.0125)) for j in range(RINGS) for u in (.235+.012*r.normal(),.765+.012*r.normal())]+[(r.random(),r.random(),r.uniform(.0022,.0062)) for _ in range(48)];pts=[p for p in pts if not .012<p[1]%1<.050]      # none at the very tip of its tail
    for u,v,s in pts:
        dx=(U-u+.5)%1-.5;dy=(V-v+.5)%1-.5;d=np.hypot(dx,dy*1.25)/s;hole=np.maximum(hole,smooth(-d,-1.05,-.72));rim=np.maximum(rim,np.exp(-((d-1.42)/.40)**2)*min(1,s/.007))
    H=H-.42*hole+.22*rim;H=nd.gaussian_filter(H,.7,mode='wrap');hh=H*13.;gx=(np.roll(hh,-1,1)-np.roll(hh,1,1))*.5;gy=(np.roll(hh,-1,0)-np.roll(hh,1,0))*.5;z=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),file+'-n.png')
    occ=np.clip((nd.gaussian_filter(H,7,mode='wrap')-H)*2.6+(nd.gaussian_filter(H,26,mode='wrap')-H)*.75,0,1);t=(smooth(occ,.06,.75)*.92)[...,None];c=CREAM*(1-t)+FOLD*t;k=(smooth(a9+.3*a4,.35,1.8)*.40)[...,None];c=c*(1-k)+ROSE*k;k=(smooth(a30+.4*a9,.4,1.7)*.30)[...,None];c=c*(1-k)+A_([.52,.44,.33])*k
    k=(.42*rim)[...,None];c=c*(1-k)+FOLD*1.15*k;k=hole[...,None];c=c*(1-k)+A_([.055,.028,.018])*k;c=c*(1+.035*a2+.05*w1+.04*a4)[...,None]*(1+.10*smooth(dome,.6,1.)*(1-occ))[...,None];save(c,file+'-c.png')
    ro=np.clip(.30+.34*occ+.05*a4+.12*smooth(a9,0,1.5)+.4*hole,.18,.95);save(np.stack([np.ones_like(ro),ro,np.zeros_like(ro)],-1),file+'-s.png');return dict(c=file+'-c.png',n=file+'-n.png',s=file+'-s.png',rough=1,metal=0,size={1:640,2:896,3:896}[STAR],bumps={1:640,2:896,3:896}[STAR],shine=256,q=88)
FG.tex['skin']=grub(FG.tag+'-skin');now('skin')
bulge=lambda v,much=.13:1+much*((1-np.abs(2*((v*RINGS)%1)-1)**2.6)-.62)
def body(sides,step,s0,s1):      # the rings are shaped as well as painted, and keep step with the picture
    q=np.arange(s0,s1,step*TH);e=TH*np.geomspace(.004,.25,12) if STAR>1 else [];q=np.unique(np.r_[e,q[q>(e[-1] if len(e) else -1)],s1]);R=r_(q);v=.30/RINGS+np.r_[0,np.cumsum(np.diff(q)/(tau*np.maximum((R[1:]+R[:-1])/2,TH*.62)))];body.v=lambda z:np.interp(z,q,v)
    P_=SP.at(q);T=n_(np.stack([np.interp(q,SP.t,SP.T[:,i]) for i in range(3)],-1));D=np.stack([np.interp(q,SP.t,SP.D[:,i]) for i in range(3)],-1);D=n_(D-T*(D*T).sum(1,keepdims=True));S=np.cross(T,D);a=np.linspace(-np.pi,np.pi,sides+1);O=np.cos(a)[None,:,None]*D[:,None]+np.sin(a)[None,:,None]*S[:,None]
    V=P_[:,None]+R[:,None,None]*O;k=bulge(v)[:,None]*np.ones(sides+1);k=1+(k-1)*smooth(q/TH,.15,.8)[:,None] if STAR>1 else k;k+=.045*N1(V,1./TH*.55)+.018*N2(V,1./TH*1.6);k[:,-1]=k[:,0];V=P_[:,None]+(R[:,None]*k)[...,None]*O
    if STAR>1:V[...,1]=np.where(V[...,1]<.012,.012+.10*(V[...,1]-.012),V[...,1])      # what lies on the ground is pressed flat by its own weight
    V=V.reshape(-1,3);m=sides+1;U=np.stack(np.broadcast_arrays((a/tau+.5)[None],v[:,None]),-1).reshape(-1,2);i=np.arange((len(q)-1)*m).reshape(-1,m)[:,:-1].ravel();F=np.vstack([np.c_[i,i+m,i+1],np.c_[i+1,i+m,i+m+1]]);N=normals(V,F)
    if (N*(V-np.repeat(P_,m,0))).sum()<0:F=F[:,::-1];N=-N
    for j in range(len(q)):N[j*m]=N[j*m+sides]=n_(N[j*m]+N[j*m+sides])
    return V,F,U,np.repeat(q,m),np.tile(a,len(q)),N,np.repeat(v,m)
V,F,U,q,a,N,vv=body({1:44,2:60,3:58}[STAR],{1:.085,2:.075,3:.075}[STAR],.0,L+.02)
dirt=lambda p:smooth(-p[:,1]+.05*N2(p,4.),-.26,-.02)*(STAR>1)
def shade(p,v):f=np.abs(2*((v*RINGS)%1)-1);k=(1-.34*f**5)*(.94+.07*N1(p,2.)+.05*N2(p,6.));w=dirt(p)[:,None]*.42;return np.clip(np.stack([k,k*(.99+.03*N2(p,1.7)),k*(.97+.05*N3(p,1.3))],-1)*(1-w)+A_([.52,.42,.34])*w,0,1)
FG.put('hide|skin',V,F,U,SP.weigh(q,B),shade(V,vv),N);now(f'body {len(F)}');BV,BF,BQ=V,F,q
# ------------------------------------------------------------------ the head: a grub's soft dome with an old lion's face on it
def fold(p):q=p.copy();q[...,0]=np.abs(q[...,0]);return q
MZ={1:.0,2:.02,3:.05}[STAR]      # the muzzle grows with it
def skull(p):
    q=fold(p);e=lambda c,r:ell(q,c,r);d=e((0,.03,.0),(.262,.262,.27))
    d=join(d,e((.10,.105,.13),(.135,.115,.13)),.05);d=join(d,e((.150,-.065,.155),(.105,.110,.115)),.05)      # brow and cheek
    d=join(d,e((.055,-.055,.315+MZ),(.100,.082,.095)),.040);d=join(d,path(q,[(0,.075,.20),(0,.030,.335+MZ)],[.085,.068]),.035);d=join(d,e((0,.008,.392+MZ),(.066,.044,.040)),.018)      # muzzle, the bridge of the nose, and the nose
    d=cut(d,e((.030,-.004,.430+MZ),(.017,.013,.026)),.008);d=cut(d,path(q,[(0,-.035,.43+MZ),(0,-.135,.41+MZ)],[.007,.010]),.012)      # nostrils, and the cleft of the lip
    d=cut(d,e((.142,.040,.268),(.058,.042,.050)),.012);d=join(d,path(q,[(.075,.092,.300),(.140,.106,.280),(.205,.070,.205)],[.020,.030,.022]),.016);d=join(d,path(q,[(.088,.010,.300),(.142,-.006,.285),(.195,.018,.220)],[.013,.018,.013]),.012)      # the eye sits deep, under a heavy lid and over a bag of skin
    for z,y,r in ((.115,.170,.016),(.05,.235,.018),(.19,.140,.010)):d=cut(d,path(q,[(0,y+.028,z+.01),(.10,y+.010,z),(.19,y-.075,z-.03)],[r,r,r*.6]),.022)      # folds across the brow
    d=cut(d,path(q,[(.105,-.035,.330+MZ),(.160,-.075,.262),(.185,-.150,.20)],[.010,.013,.012]),.022)      # from the nose down past the mouth
    d=cut(d,np.maximum(q[...,1]+.120,-(q[...,2]-.12)).astype(f4),.014);return cut(d,e((0,-.125,.30+MZ*.6),(.092,.050,.115)),.012)
def under(p):
    q=fold(p);e=lambda c,r:ell(q,c,r);d=join(e((0,-.155,.10),(.165,.095,.16)),e((0,-.160,.265+MZ*.7),(.100,.052,.105)),.05);d=join(d,path(q,[(0,-.135,.352+MZ*.7),(.070,-.130,.315+MZ*.7),(.120,-.130,.22)],[.022,.024,.024]),.015);return cut(d,e((0,-.110,.265+MZ*.6),(.075,.040,.095)),.012)
_c=f'/tmp/haftvad-head{STAR}.pkl'
if os.environ.get('KEEP') and os.path.exists(_c):hv,hf,jv,jf=pickle.load(open(_c,'rb'))
else:hv,hf=mesh(skull,(-.32,-.30,-.32),(.32,.34,.54),.0070,{1:6500,2:8000,3:8000}[STAR]);jv,jf=mesh(under,(-.22,-.30,-.10),(.22,-.04,.46),.0065,{1:2200,2:2600,3:2600}[STAR]);pickle.dump((hv,hf,jv,jf),open(_c,'wb'))
now('head carved')
def picture(name,parts,colour,n=1024,size=640,scale=1.,place=lambda p:p,relief=1.1):      # parts: corners, faces, bone; colour gives a tint, a height and how rough, for points and the way they face
    Vs=np.vstack([v for v,f,b in parts]);o=np.r_[0,np.cumsum([len(v) for v,f,b in parts])];Fs=np.vstack([f+k for (v,f,b),k in zip(parts,o)]);W=np.vstack([one(b,len(v)) for v,f,b in parts]);Nn=np.vstack([normals(v,f) for v,f,b in parts]);wh=np.repeat(np.arange(len(parts)),[len(v) for v,f,b in parts])*1.;m,i,uv=unwrap(Vs,Fs,n);Q,ok=spread(raster(uv,i,np.c_[Vs[m],Nn[m],wh[m]],n));p=Q[...,:3].reshape(-1,3);nr=n_(Q[...,3:6].reshape(-1,3));c,h,ro=colour(p,nr,Q[...,6].ravel()>.5);h=h.reshape(n,n);cv=np.clip((nd.gaussian_filter(h,6)-h)*70,-.12,.55)[...,None];c=c.reshape(n,n,3)*(1-cv)
    f=FG.tag+'-'+name;save(c,f+'-c.png');save(height_normal(h*scale,Q[...,:3]*scale,relief),f+'-n.png');save(np.stack([np.ones(n*n),np.clip(ro,.12,.95),np.zeros(n*n)],-1).reshape(n,n,3),f+'-s.png');FG.tex[name]=dict(c=f+'-c.png',n=f+'-n.png',s=f+'-s.png',rough=1,metal=0,size=size,bumps=size,shine=256,q=90);FG.put('hide|'+name,place(Vs[m]),i,uv,W[m],np.ones(3),Nn[m])
def face(p,nr,jw):
    x,y,z=np.abs(p[:,0]),p[:,1],p[:,2];w=.012*N2(p,7.);d=np.sqrt(x*x+(y-.02)**2);u=(np.arctan2(y+.02,z+.12)*3.1+.5*N1(p,3.)+.22*N2(p,8))%1;cr=np.exp(-((u-.5)/.085)**2)*smooth(N1(p+3,4.),-.9,.3)*smooth(-z,-.25,-.10)*(1-smooth(x,.10,.19))+.8*np.exp(-((((z+.35*y)*7.5+.25*N1(p,3.)+.12*N2(p,9))%1-.5)/.09)**2)*smooth(-z,-.02,.10)*smooth(x,.08,.18);g=(np.arctan2(x-.142,y-.045)*2.2+.5*N2(p,9))%1;ey=np.hypot(x-.142,(y-.045)*1.2);cr2=np.exp(-((g-.5)/.12)**2)*smooth(ey,.055,.075)*(1-smooth(ey,.10,.15))*(z>.1)
    h=-.0060*cr-.0045*cr2+.0022*N3(p,22)+.0012*N3(p,55)+.0010*N2(p,90);r=np.random.default_rng(6);s=scatter(hv,hf,np.ones(len(hv)),.085,4)[0];s=s[(s[:,2]<.30)|(np.abs(s[:,0])>.07)];T=cKDTree(s);dd,i=T.query(p);k=r.uniform(.0030,.0095,len(s))[i];ho=smooth(-dd/k,-1.05,-.7);ri=np.exp(-((dd/k-1.45)/.42)**2);h=h-.006*ho+.0028*ri*(k/.008)
    c=CREAM*np.ones((len(p),3));t=lambda k,col:c*(1-k[:,None])+A_(col)*k[:,None];c=t(np.clip(cr*.62+cr2*.45,0,1),FOLD);c=t(smooth(N1(p,5.)+.3*N2(p,12),.3,1.7)*.42,ROSE);nose=np.exp(-(((x)/.075)**2+((y-.004)/.050)**2+((z-.40-MZ)/.055)**2)**1.6);c=t(nose*.80,[.30,.135,.085]);c=t(np.exp(-(ey/.066)**4)*.68*(z>.12),[.30,.16,.085])
    mouth=smooth(-np.abs(y+.115+w),-.075,-.012)*smooth(z,.10,.22)*np.where(jw,1,.85);c=t(mouth*.72,[.27,.105,.055]);c_=A_([0,-.118,.28])-p;inn=((nr*c_).sum(1)>.0)&(np.linalg.norm(c_*[1,1.5,.85],axis=1)<.115);inn=inn*1.;c=t(inn*.94,[.115,.030,.024]);wet=smooth(N2(p*[1,.25,1],14.),.5,1.2)*smooth(-y,.10,.17)*smooth(z,.12,.25);c=t(wet*.65,[.155,.062,.030])      # the juice it has been drinking
    c=t(ri*.36,FOLD);c=t(ho,[.05,.026,.018]);c=c*(1+.05*N2(p,18)+.05*N3(p,45)+.05*N1(p,6))[:,None];return c,h,.34+.25*cr+.1*N2(p,9)*.5-.16*wet-.16*nose-.10*inn+.3*ho
picture('head',[(hv,hf,'head'),(jv,jf,'jaw')],face,1024,{1:512,2:640,3:640}[STAR],HS,hw);now('head painted')
# ------------------------------------------------------------------ eyes, horns, biting hooks, claws
FG.tex['eye']=dict(rough=.06,metal=0);FG.tex['shell']=dict(rough=.22,metal=0);DARK=A_([.115,.062,.040])
for m in (1,-1):
    c=hw([m*.138,.045,.262]);r=.044*HS;z=n_(A_([m*.50,.02,.86]));b,bq=boss(r,260,1.);n=n_(b);w=n@z;t=np.sqrt(np.clip(1-w*w,0,1));col=np.where((w<.35)[:,None],G_(40,22,12),np.where((t>.80)[:,None],G_(70,38,18),G_(150,84,30)*(1.2-.8*np.clip(t/.8,0,1))[:,None]));col=np.where(((t<.46)&(w>0))[:,None],G_(8,5,4),col);FG.put('silk|eye',b+c,bq,None,'head',col,n)
def horn(pts,r,mat,tone,W='head',rings=0,sides=12,tip=.06,n=26,deep=.09,flat=1.):      # a horn along a curve, thick at the root, ridged round
    X=curve([hw(p) for p in pts],n);R=HS*r*((1-np.linspace(0,1,n))**.78*(1-tip)+tip);ph=np.linspace(0,1,n);X_,F_,U_,N_=tube(X,R,sides,(lambda u,a:deep*(abs(np.sin(np.pi*rings*u**.85))**.6-.5)*(1-u**4)) if rings else None,flat);t=U_[:,1];g=.62+.38*(np.abs(np.sin(np.pi*rings*t**.85))**.5 if rings else 1);FG.put(mat,X_,F_,U_*[3,8],W,(tone(t) if callable(tone) else A_(tone)*np.ones((len(t),1)))*(g*(.62+.38*smooth(t,0,.12)))[:,None],N_)
brown=lambda t:A_([.42,.26,.13])*(1-t)[:,None]+DARK*1.1*t[:,None]
for m in (1,-1):
    big={1:.80,2:1.,3:1.25}[STAR]
    horn([[m*.050,-.105,.385+MZ],[m*.088,-.160,.420+MZ],[m*.082,-.225,.415+MZ],[m*.036,-.262,.395+MZ]],.030*big,'silk|shell',lambda t:DARK*(1.5-.8*t)[:,None],'fang_'+('L' if m>0 else 'R'),0,9,.05,12)      # hooks either side of the mouth, that close inward
    if STAR==1:horn([[m*.085,.215,.12],[m*.105,.300,.10],[m*.135,.350,.0],[m*.160,.345,-.12],[m*.165,.320,-.20]],.026,'silk|shell',brown,'head',7,8,.10,16)
    if STAR==2:horn([[m*.120,.195,.10],[m*.165,.300,.07],[m*.215,.385,-.03],[m*.240,.425,-.17],[m*.235,.475,-.28]],.052,'silk|shell',brown,'head',9,11,.05,22);horn([[m*.215,.105,.10],[m*.285,.135,.12],[m*.325,.110,.19],[m*.315,.055,.225]],.030,'silk|shell',brown,'head',5,9,.05,14)
if STAR==3:
    FG.tex['gold']={**FG.tex['metal'],'rough':1};GOLD=lambda t:G_(214,146,54)*(1.-.12*np.sin(t*9))[:,None]
    for m in (1,-1):
        horn([[m*.120,.185,.12],[m*.175,.330,.135],[m*.225,.500,.070],[m*.255,.660,-.040],[m*.250,.800,-.095],[m*.205,.930,-.050]],.088,'metal|gold',GOLD,'head',15,14,.04,54,.11)
        horn([[m*.215,.115,.06],[m*.300,.165,.05],[m*.385,.130,.09],[m*.410,.060,.165],[m*.360,.020,.220]],.056,'metal|gold',GOLD,'head',9,12,.05,34,.10)
now('horns')
# ------------------------------------------------------------------ legs: soft stumps in rings, with three dark claws each
def stump(path_,r0,r1,W,rings,claw,face_,sides=14,n=30,toes=3,part=.36):
    X=curve(path_,n);R=np.linspace(r0,r1,n);k=np.linalg.norm(np.diff(X,axis=0),axis=1).sum();v0=.37;dv=rings/RINGS;X_,F_,U_,N_=tube(X,R,sides,lambda u,a:.17*((1-abs(2*((u*rings)%1)-1)**2.4)-.6));t=U_[:,1];W=W(t) if callable(W) else W;f=np.abs(2*((t*rings)%1)-1);c=(1-.40*f**4)[:,None]*(1-.42*smooth(t,.62,1.)[:,None]*A_([.7,.95,1.1]));FG.put('hide|skin',X_,F_,np.c_[U_[:,0]*.5+.1,v0+t*dv],W,c*(1-.4*dirt(X_)[:,None]),N_)
    e=X[-1];d=n_(X[-1]-X[-3]);s=n_(np.cross(d,face_));wt=np.asarray(W)[-1] if not isinstance(W,str) else W
    for j in range(toes):
        o=(j-(toes-1)/2)/max(1,(toes-1)/2);b=e+s*o*r1*.62-d*r1*.2;fw=n_(face_+s*o*.45);P4=[b,b+d*claw*.45+fw*claw*.35,b+d*claw*.80+fw*claw*.75,b+d*claw*1.05+fw*claw*.72];Xc,Fc,Uc,Nc=tube(bez(P4,9),r1*part*A_([1.05,1.12,1.08,1.,.86,.70,.50,.28,.05]),8);FG.put('silk|shell',Xc,Fc,Uc,wt,A_([.30,.180,.095])*(1.-.62*Uc[:,1:2]),Nc)
def armW(nm,q):
    def f(t):W=np.zeros((len(t),len(B)));b=SP.weigh([q],B)[0];i,j=B.index(f'arm_{nm}1'),B.index(f'arm_{nm}2');r=1-smooth(t,.0,.20);k=smooth(t,.38,.62);W+=r[:,None]*b;W[:,i]+=(1-r)*(1-k);W[:,j]+=(1-r)*k;return W
    return f
for nm,(p,e,w,q_,l,r) in armP.items():
    m=1 if nm[1]=='L' else -1;stump([p-(e-p)*.45,p+(e-p)*.35,e+A_([m*.02,.015,.02]),(e+w)/2+A_([m*.015,0,.02]),w],r*1.38*TH/.335,r*.82*TH/.335,armW(nm,q_),7,r*1.05*TH/.335,n_(A_([-m*.15,-.2,1.])),18,40)
if STAR>1:
    qs=np.linspace(TH*.42,SP.hip*.80,7)
    for i,q_ in enumerate(qs):      # under it, wherever it lies on the ground
        R=float(r_(q_));T=n_(SP.at(q_+.01)-SP.at(q_-.01));fwd=-T if T[2]<0 else T
        for m in (1,-1):
            s_=n_(np.cross(T,UP))*m;c=SP.at(q_);big=1.35 if i==0 else 1.;r=TH*.235*big;foot=A_([c[0],0,c[2]])+s_*R*.86+(-T)*(R*.55 if i==0 else 0);p=c+s_*R*.62-UP*R*.22+(-T)*(R*.30 if i==0 else 0);mid=(p+foot)/2+s_*R*.18;foot[1]=TH*.13;stump([p,mid,foot],r*1.15,r*.72,SP.weigh([q_],B),4,r*.80,n_(s_*.55-T*.8),12,18)
now('legs')
# ------------------------------------------------------------------ silk: broad skeins drawn as pictures of many threads, cut out
def threads(file,w=256,h=512,m=24,seed=2):
    r=np.random.default_rng(seed);S=3;im=Image.new('LA',(w*S,h*S),(150,0));D=ImageDraw.Draw(im);y=np.linspace(0,1,90)
    for i in range(m):
        x0=.5+.42*np.clip(r.normal()*.55,-1,1);x=x0+.045*np.sin(tau*(y*r.integers(1,3)+r.random()))+.018*np.sin(tau*(y*r.integers(3,6)+r.random()));c=int(r.uniform(205,255));wd=max(2,int(r.uniform(1.8,4.4)*S));D.line([(a*w*S,b*h*S) for a,b in zip(x,y)],fill=(c,255),width=wd)
    a=np.asarray(im.resize((w,h),Image.LANCZOS)).astype('f4')/255;c,al=a[...,0],a[...,1];ok=al>.5;i=nd.distance_transform_edt(~ok,return_distances=False,return_indices=True);c=c[i[0],i[1]];save(np.dstack([c,c*.965,c*.89,np.clip(al*1.35,0,1)]),file+'-c.png');return dict(c=file+'-c.png',rough=.30,metal=0,mask=1,size=512,cut=.34,glow=[.10,.085,.06])
if STAR>1:FG.tex['thread']=threads(FG.tag+'-thread');SILK=A_([1.,.95,.83])
def skein(X,O,w,W,rep=1.,tone=1.):      # a ribbon along X, facing O
    X=np.asarray(X,float);T=n_(np.gradient(X,axis=0));s=n_(np.cross(T,O));k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))];n=len(X);w=np.broadcast_to(w,n);P=np.stack([X-s*w[:,None]/2,X+O*w[:,None]*.10,X+s*w[:,None]/2],1).reshape(-1,3);U=np.stack([np.tile([0,.5,1],n),np.repeat(k/.62*rep,3)],1);i=np.arange(n-1)[:,None]*3+A_([0,1]);i=i.ravel();F=np.vstack([np.c_[i,i+1,i+3],np.c_[i+1,i+4,i+3]]);Nn=np.repeat(n_(n_(O)+[0,.5,0]),3,0);W=np.repeat(W,3,0) if len(W)==n else W;FG.put('silk|thread',P,F,U,W,SILK*tone,Nn)
def wound(q0,q1,a0,turns,w,lift,seed,n=90,tone=1.):      # wound round the body, standing off it here and there
    r=np.random.default_rng(seed);u=np.linspace(0,1,n);qq=q0+(q1-q0)*u;aa=a0+tau*turns*u;off=lift*np.clip(np.sin(u*r.uniform(9,14)+r.random()*6),0,1)**1.5;R=r_(qq)*bulge(body.v(qq))*1.03+.010+off;X=[];O=[]
    for z,b,k in zip(qq,aa,R):p,o,_=SP.spot(z,b,k);X.append(p);O.append(o)
    X=A_(X);X[:,1]=np.maximum(X[:,1],.03);skein(X,A_(O),w*(.55+.45*np.sin(np.pi*np.clip(u*1.0,.06,.94))),SP.weigh(qq,B),1.,tone)
if STAR==2:
    for i,(f0,f1,a0,t,w,l) in enumerate(((-.62,.30,.6,2.4,.22,.05),(-.50,.42,2.6,2.1,.19,.08),(-.80,-.05,4.2,1.8,.20,.04),(-.05,.66,1.2,1.9,.17,.10),(.02,.74,3.6,1.7,.14,.15),(-.35,.20,5.2,1.3,.18,.13))):wound(SP.hip+(f0*SP.hip if f0<0 else f0*(L-SP.hip)),SP.hip+(f1*SP.hip if f1<0 else f1*(L-SP.hip)),a0,t,w,l,10+i,110)
    for i,(f,a0) in enumerate(((.62,.35),(.48,-.5),(.30,.3),(.12,-.3),(-.12,.2))):      # loops that have slipped, and hang off its back
        q0=nk(f) if f>0 else SP.hip*(1+f);p,o,t=SP.spot(q0,a0,float(r_(q0))*1.02);p2,o2,t2=SP.spot(q0-TH*1.1,a0*.4,float(r_(q0))*1.02);X=bez([p,p+o*.20+UP*.02,(p+p2)/2+(o+o2)*.24-UP*.10,p2+o2*.12-UP*.06,p2],26);u=np.linspace(0,1,26);skein(X,n_(np.cross(np.gradient(X,axis=0),n_(np.cross(t,o)))),.13,SP.weigh(q0-TH*1.1*u,B),1.)
now('silk')
# ------------------------------------------------------------------ one star: the apple the girl bit into
if STAR==1:
    AC=A_([0,.310,0]);t1,t2=np.radians(-30),np.radians(16);RA=A_([[np.cos(t2),-np.sin(t2),0],[np.sin(t2),np.cos(t2),0],[0,0,1]])@A_([[1,0,0],[0,np.cos(t1),-np.sin(t1)],[0,np.sin(t1),np.cos(t1)]]);loc=lambda p:(p-AC)@RA      # it lies tipped back, with its stalk behind
    def fruit(p):q=((p-AC.astype(f4))@RA.astype(f4)).astype(f4);x,y,z=q[...,0],q[...,1],q[...,2];rho=np.hypot(x,z)*(1-.17*y/.35);a=np.arctan2(z,x);rho=rho*(1+.030*np.cos(5*a)*smooth(-y,.05,.33));lo=smooth(-y,.0,.20);return ((np.hypot(np.where(rho<.175,(rho-.175)*(1-lo),rho-.175),y*.80)-.268)*.92).astype(f4)
    BITE=[((.02,.66,.27),.200),((-.17,.60,.24),.130),((.19,.60,.23),.135),((.12,.53,.37),.120),((-.08,.50,.38),.125),((.03,.72,.08),.170),((.20,.68,.10),.110),((-.15,.70,.08),.110)]
    def apple(p):
        d=fruit(p)
        for c,r in BITE:d=cut(d,(np.linalg.norm(p-A_([c[0],c[1]-.045,c[2]],f4),axis=-1)-r).astype(f4),.006)
        return np.maximum(d,(.006-p[...,1]).astype(f4))
    if os.environ.get('KEEP') and os.path.exists('/tmp/haftvad-apple.pkl'):av,af=pickle.load(open('/tmp/haftvad-apple.pkl','rb'))
    else:av,af=mesh(apple,(-.52,-.02,-.52),(.52,.80,.52),.0085,9000);pickle.dump((av,af),open('/tmp/haftvad-apple.pkl','wb'))
    def peel(p,nr,_):
        d=fruit(p.astype(f4));q=loc(p);an=np.arctan2(q[:,2],q[:,0]);fl=smooth(-d,.004,.009);top=np.exp(-((np.hypot(q[:,0],q[:,2]))/.12)**2)*(q[:,1]>0);st=N2(np.stack([np.cos(an)*3,np.sin(an)*3,q[:,1]*.35],1),3.2);c=A_([.62,.040,.028])*np.ones((len(p),3));k=(smooth(st,.2,1.5)*.55*smooth(q[:,1],-.25,.25))[:,None];c=c*(1-k)+A_([.74,.22,.07])*k;k=(np.clip(top*1.1,0,1))[:,None]*.85;c=c*(1-k)+A_([.55,.43,.14])*k;dots=smooth(N3(p,70),1.7,2.1)[:,None]*.45;c=c*(1-dots)+A_([.86,.55,.30])*dots;c=c*(.88+.16*N1(p,3.))[:,None]
        near=np.exp(-((-d-.006)/.016)**2);core=smooth(np.linalg.norm(p-A_([0,.50,.08]),axis=1),.12,.26);g=N3(p*[1,1,1],20);f=A_([.90,.77,.47])*(1+.05*g+.05*N2(p,40))[:,None];k=(1-core)[:,None]*.70;f=f*(1-k)+A_([.50,.29,.11])*k;k=(smooth(N2(p,8.),.3,1.5)*.40)[:,None];f=f*(1-k)+A_([.66,.42,.17])*k;f=f*(1-.30*near[:,None])+A_([.60,.16,.08])*.30*near[:,None];c=c*(1-fl[:,None])+f*fl[:,None]
        h=fl*(.0034*N3(p,26)+.0022*N2(p,60)+.0014*N3(p,110))+(1-fl)*.0004*N2(p,50);return c,h,.17+.30*fl+.05*N1(p,5.)
    picture('apple',[(av,af,'hips')],peel,1024,640);now('apple')
    s0=AC+RA@A_([0,.215,0]);SM.tube(bez([s0-RA@A_([0,.05,0]),s0+RA@A_([.0,.06,0]),s0+RA@A_([.02,.13,.01]),s0+RA@A_([.07,.19,.02])],12),np.r_[np.linspace(.017,.012,10),.019,.012],'silk|shell','hips',A_([.27,.165,.075]),9)
    r=np.random.default_rng(5)
    for i in range(16):      # crumbs of it on the ground, and two pips
        b=r.uniform(-1.3,1.3);k=r.uniform(.42,.60);s=r.uniform(.012,.030);v,fq=boss(s,14,.7);v=v*(1+.35*r.normal(size=(len(v),1)));pip=i<3;FG.put('silk|shell',v*([.6,.6,1.3] if pip else 1)+[np.sin(b)*k,s*.95,np.cos(b)*k],orient(v,fq),None,'root',A_([.14,.06,.03]) if pip else A_([.86,.72,.43])*r.uniform(.8,1.05))
def drop(p,W,l,w,c=A_([.20,.075,.030])):X,F_,U_,N_=tube(A_([p+[0,-l*t,0] for t in (0,.3,.6,.80,.93,1.)]),w*A_([.30,.22,.30,.95,.90,.05]),6);FG.put('silk|eye',X,F_,U_,W,c,N_)
for x,z,l in ((.02,.37,.09),(-.05,.35,.055),(.065,.33,.07),(-.015,.33,.12)):drop(hw([x,-.195,z+MZ*.6]),'jaw',l*HS,.010*HS)
# ------------------------------------------------------------------ three stars: the mane, every lock carved
if STAR==3:
    allv=np.vstack([BV,hw(hv),hw(jv)]);allf=np.vstack([BF,hf+len(BV),jf+len(BV)+len(hv)]);tree=bvh(allv,allf);AN=normals(allv,allf);AW=np.vstack([SP.weigh(BQ,B),one('head',len(hv)),one('jaw',len(jv))]);AW[:,B.index('head')]+=AW[:,B.index('jaw')]*.7;AW[:,B.index('jaw')]*=.3
    MB=['mane_'+k for k in 'TBLRF'];MP=A_([J[b] for b in MB])
    def lock(root,nor,flow,Ln,w,W,seed,rows=8,sides=6,thick=.60,lift=.4,fall=.3,curl=.15,tone=A_([.185,.092,.046])):
        r=np.random.default_rng(seed);d=n_(flow+nor*lift);p=root-nor*.02;pts=[p.copy()];nn=nor.copy();st=Ln/(rows-1);ph=r.uniform(0,6.28);ns=[nn]
        for s in range(rows-1):
            d=n_(d+A_([0,-1,0])*fall/rows*1.7-nn*.07*(s>rows*.35)+nn*.15*(s>rows*.70));p=p+d*st;h=tree.find_nearest(tuple(p))
            if h[0] is not None:
                q=A_(h[0]);m=A_(h[1]);g=(p-q)@m;need=w*.28
                if g<need and np.linalg.norm(p-q)<.14:p=p+m*(need-g);nn=n_(nn*.5+m*.5)
            pts.append(p.copy());ns.append(nn)
        pts=A_(pts);t=np.linspace(0,1,rows);T=n_(np.gradient(pts,axis=0));lat=n_(np.cross(T,A_(ns)));pts=pts+lat*(curl*Ln*np.sin(t*5.2+ph)*t)[:,None];R=w*.5*np.where(t<.4,.66+.34*np.sin(t/.4*np.pi/2),np.cos((t-.4)/.6*np.pi/2)**.8)+.0014
        X,F,U,N=tube(pts,R,sides,lambda v,a:.19*np.cos(4*a+ph)*(1-v*.4)-.04,thick,u0=lat[0]);tt=U[:,1];tip=smooth(tt,.35,1.)[:,None];c=tone*r.uniform(.72,1.25)*(1-tip)+A_([.40,.185,.070])*r.uniform(.7,1.15)*tip;c=c*(.42+.58*smooth(tt,0,.45))[:,None]*(1+.22*np.cos(4*U[:,0]*tau+ph))[:,None]
        d_=np.linalg.norm(MP-pts[-1],axis=1);k=np.exp(-(d_/.20)**2)+1e-6;k/=k.sum();Wt=np.zeros(len(B));Wt[[B.index(b) for b in MB]]=k;g=(smooth(tt,.25,1.)*.85)[:,None];FG.put('hide|hair',X,F,U*[w*12,Ln*5]+r.random(2),W*(1-g)+Wt*g,c*1.5,N)
    hp=(allv-HJ)/HS;isb=np.arange(len(allv))<len(BV);wb=np.where(isb,smooth(np.r_[BQ,np.zeros(len(allv)-len(BV))],nk(.70),nk(.76)),0)
    ring_=(~isb)*(smooth(-hp[:,2],-.12,-.05))*((hp[:,1]>-.14))+(~isb)*((np.abs(hp[:,0])>.195)&(hp[:,1]<.0)&(hp[:,2]<.17))*1.+(~isb)*((hp[:,1]>.20)&(hp[:,2]<.17))*1.+(~isb)*((hp[:,1]<-.20)&(hp[:,2]<.20))*1.;mask=np.clip(wb+ring_,0,1)
    r=np.random.default_rng(7);cnt=0
    for gap,Lr,wr,lift,sd in ((.092,(.42,.60),(.080,.122),.50,1),(.080,(.28,.42),(.060,.092),.90,2)):
        pt,f_,b_=scatter(allv,allf,mask,gap,sd)
        for k in range(len(pt)):
            p=pt[k];n=n_(b_[k]@AN[allf[f_[k]]]);w_=b_[k]@AW[allf[f_[k]]];o=n_((p-HJ-HS*A_([0,.0,.10]))*[1,1,.35]);low=smooth(-(p[1]-HJ[1])/HS,-.05,.25);fl=o*.65+A_([0,-.12-.55*low,-.85+.80*low]);fl=n_(fl-n*(fl@n)*.8);lock(p,n,fl+r.normal(size=3)*.13,r.uniform(*Lr)*(1+.18*low),r.uniform(*wr),w_,int(r.integers(1e9)),lift=lift,fall=.18+.35*low);cnt+=1
    now(f'mane {cnt}')
# ------------------------------------------------------------------ three stars: the fort they built on it, the deck it stands on, and the wheels that wind its silk
if STAR==3:
    def bricks(file,n=512,rows=10,cols=5,seed=8):
        r=np.random.default_rng(seed);U,V=np.meshgrid((np.arange(n)+.5)/n,(np.arange(n)+.5)/n);g=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(n,n)),s_,mode='wrap'));a1,a2,a6,a30=g(1),g(3),g(8),g(40);y=V*rows+.05*a30;j=np.floor(y).astype(int)%rows;x=U*cols+.5*(j%2)+.03*a30;i=np.floor(x).astype(int)%cols;fx,fy=x%1,y%1;e=np.minimum(np.minimum(fx,1-fx)*(rows/cols)*1.0,np.minimum(fy,1-fy));h=smooth(e,.03,.16);J_=r.normal(size=(rows,cols,3));t=J_[j,i];H=h*(1+.16*t[...,0])+.05*a2+.03*a1+.06*a6-.30*smooth(a6+.5*a2,1.3,2.)*h
        hh=H*4.5;gx=(np.roll(hh,-1,1)-np.roll(hh,1,1))*.5;gy=(np.roll(hh,-1,0)-np.roll(hh,1,0))*.5;z=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),file+'-n.png');c=A_([.66,.445,.265])*(1+.13*t[...,1:2]+.05*a6[...,None]+.05*a2[...,None])*(1+A_([.03,0,-.03])*t[...,2:3]);c=c*h[...,None]+A_([.36,.235,.140])*(1-h[...,None]);save(c,file+'-c.png');return dict(c=file+'-c.png',n=file+'-n.png',rough=.92,metal=0,size=384,bumps=384)
    FG.tex['brick']=bricks(FG.tag+'-brick');WF=one('fort',1);KB=3.1
    def block(c,s,mat='hide|brick',tone=1.,top=1.,uv=KB,W=WF,turn=0.):      # a box standing on c; its top may be narrower than its foot
        c=A_(c,float);x,y,z=A_(s,float)/[2,1,2];v=A_([[a*x*(top if h else 1),h*y,b*z*(top if h else 1)] for h in (0,1) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]);ct,sn=np.cos(turn),np.sin(turn);Q=A_([[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],[4,5,6,7],[3,2,1,0]]);X=[];N_=[];U_=[];F_=[]
        for f in Q:
            p=v[f];n=n_(np.cross(p[1]-p[0],p[2]-p[0]));n=n if n@(p.mean(0)-[0,y/2,0])>0 else -n;k=np.abs(n).argmax();uvq=np.stack([p[:,2] if k==0 else p[:,0],p[:,1] if k!=1 else p[:,2]],1)+[c[2] if k==0 else c[0],c[1] if k!=1 else c[2]];o=len(X)*4;F_+=[(o,o+1,o+2),(o,o+2,o+3)] if np.cross(p[1]-p[0],p[2]-p[0])@n>0 else [(o,o+2,o+1),(o,o+3,o+2)];X.append(p);N_.append(np.repeat(n[None],4,0));U_.append(uvq)
        X=np.vstack(X);N_=np.vstack(N_);ry_=A_([[ct,0,sn],[0,1,0],[-sn,0,ct]]);FG.put(mat,dk(X@ry_.T+c),A_(F_),np.vstack(U_)*uv,W,np.broadcast_to(A_(tone)*A_([1.,1,1]),(24,3)) if np.ndim(tone)==0 else tone,(N_@ry_.T)@RT.T)
    def crown(c,s,m=.052,h=.062,t=.034):      # battlements round the top of a block
        c=A_(c,float);x,z=s;block(c-[0,.018,0],(x+.030,.030,z+.030),tone=.92)
        for ax,l,w in ((0,x,z),(2,z,x)):
            n=max(2,int(round(l/(m*1.75))));
            for sg in (1,-1):
                for i in range(n):o=np.zeros(3);o[ax]=((i+.5)/n-.5)*(l+.02);o[2-ax]=sg*(w/2-.002);block(c+o,(m,h,t) if ax==0 else (t,h,m),tone=1.05)
    def slit(c,n,w=.026,h=.062):      # a dark window with a stone brow; n: which way the wall faces (x or z, with a sign)
        ax,sg=n;s=A_([w,h,.012]) if ax==2 else A_([.012,h,w]);block(A_(c)+[0,0,0],s,tone=.10);block(A_(c)+[0,h,0],s*[1.5 if ax==2 else 1.5,.16,1.5],tone=1.1)
    def tower(x,z,w,h,y0=.035,d=None,wins=2):
        d=d or w;block((x,y0,z),(w*1.10,h*.16,d*1.10),top=.93);block((x,y0,z),(w,h,d),top=.93);crown((x,y0+h,z),(w*.96,d*.96))
        for j in range(wins):
            y=y0+h*(.42+.30*j)
            for sg in (1,-1):slit((x+sg*w*.475,y,z),(0,sg));slit((x,y,z+sg*d*.475),(2,sg))
    WD=A_([.40,.235,.115])
    # deck: planks across, long beams under them, posts and braces down to its back
    for i in range(13):z=.50-i*.0835;block((0,.0+.004*(i%3),z),(1.02+.03*np.sin(i*2.3),.034,.078),'hide|wood',WD*(.80+.10*(i*7%5)),uv=1.6,W=WF)
    for x in (-.40,0,.40):block((x,-.062,-.0),(.060,.062,1.10),'hide|wood',WD*.80,uv=1.6)
    for x in (-.51,.51):block((x,-.030,-.0),(.040,.085,1.13),'hide|wood',WD*1.05,uv=1.6)
    for z in (.40,.12,-.14,-.36):
        block((0,-.115,z),(.98,.055,.060),'hide|wood',WD*.72,uv=1.6)
        for m in (1,-1):SM.tube(A_([dk([m*.42,-.09,z]),dk([m*.40,-.20,z+.01]),dk([m*.34,-.40,z])]),A_([.030,.032,.028]),'hide|wood','fort',WD*.75,7,uv=(1,1))
    for m in (1,-1):
        for i in range(12):b,bq=boss(.014,16,.6);FG.put('metal|gold',b+dk([m*.532,.014,.50-i*.092]),bq,None,'fort',G_(190,128,52))
    # the fort itself, highest at the front, stepping down behind
    block((0,.03,-.04),(.64,.24,.88),top=.97);crown((0,.27,-.04),(.62,.86))
    block((-.02,.24,.06),(.46,.24,.50),top=.96);crown((-.02,.48,.06),(.44,.48))
    tower(-.10,.24,.29,1.00,wins=2);tower(.17,-.28,.235,.81,wins=2);tower(-.25,-.42,.18,.64,wins=1);tower(.27,.30,.155,.66,wins=1);tower(-.29,.02,.140,.58,wins=1);tower(.28,-.02,.125,.50,wins=0);tower(.06,.02,.130,.74,wins=1)
    for m in (1,-1):
        for z in (.20,.0,-.18,-.36):slit((m*.314,.10,z),(0,m),.030,.075)
    block((0,.03,-.478),(.15,.150,.012),tone=.10);block((0,.18,-.482),(.19,.026,.020),tone=1.1)      # the gate behind
    now('fort')
    # wheels: a heavy rim, spokes, a brass hub, and a drum of wound silk on the same axle
    for i,(m,z,r) in enumerate(WHEEL):
        b=f'wheel_{i+1}';c=J[b];ax=A_([m*1.,0,0]);W_=one(b,1);t=.036;wd=A_([.44,.245,.110])
        prof=[(-t,r*.84),(-t,r),(-t*.4,r*1.02),(t*.4,r*1.02),(t,r),(t,r*.84),(-t,r*.84)];SM.lathe(prof,c+ax*.055,ax,'hide|wood',W_,wd,36,uv=(6,.6));SM.lathe([(t,r*.985),(t+.006,r*.97),(t+.006,r*.885),(t,r*.87)],c+ax*.055,ax,'metal|gold',W_,G_(150,96,44),36)
        SM.lathe([(-.05,.0),(-.05,.050),(.020,.056),(.050,.046),(.070,.050),(.088,.030),(.098,.0)],c+ax*.055,ax,'metal|gold',W_,G_(206,142,56),14)
        for k in range(10):
            a=tau*k/10;d=A_([0,np.sin(a),np.cos(a)]);X_,F_,U_,N_=tube([c+ax*.055+d*.040,c+ax*.055+d*r*.45,c+ax*.055+d*r*.88],[.016,.019,.014],6);FG.put('hide|wood',X_,F_,U_,W_,wd*1.05,N_)
        SM.lathe([(-.085,.02),(-.085,r*.55),(-.070,r*.58),(-.045,r*.66),(-.020,r*.68),(.004,r*.64),(.020,r*.56),(.020,.02)],c-ax*.012,ax,'silk|shell',W_,A_([.86,.75,.56]),26)      # silk wound on the drum
    now('wheels')
    def fall(p0,p1,w,sag,seed,W0='fort',W1=None,n=16):      # silk drawn off a wheel, over the edge of the deck and down
        u=np.linspace(0,1,n);X=bez([p0,(p0*2+p1)/3+A_([0,.02,0])+sag,(p0+p1*2)/3+sag,p1],n);a=one(W0,1)[0];b=a if W1 is None else W1;skein(X,np.repeat(n_(A_([np.sign(p0[0])*1.,.35,0]))[None],n,0),w*(1+.25*np.sin(u*5+seed)),A_([a*(1-k)+b*k for k in smooth(u,.3,1.)]),1.4)
    for i,(m,z,r) in enumerate(WHEEL):
        c=J[f'wheel_{i+1}'];ed=dk([m*.56,.03,z-.10]);fall(c+A_([0,-r*.60,-r*.2]),ed,.15,A_([m*.02,0,0]),i);lo=ed+A_([m*.03,-.30-.10*(i%2),-.05]);q_=SP.hip*{1:.35,-1:.86}[m];fall(ed,lo,.17,A_([m*.03,0,0]),i+3,W1=one('fort',1)[0]);fall(ed+A_([0,0,.05]),lo+A_([m*.02,.12,.12]),.10,A_([m*.04,0,0]),i+5)
    for i,(f0,f1,a0,t,w,l) in enumerate(((-.80,-.15,.5,1.6,.24,.03),(-.30,.30,2.4,1.3,.20,.05),(-.60,.10,4.0,1.4,.22,.03))):wound(SP.hip*(1+f0),SP.hip+(f1*SP.hip if f1<0 else f1*(L-SP.hip)),a0,t,w,l,30+i,80,.95)
    # flags, torn at the end
    FG.tex['flag']=dict(rough=.85,metal=0,two=1)
    for i,p in enumerate(FLAGS):
        h,lw=((.26,.27),(.24,.23),(.20,.20))[i];foot=p-RT@A_([0,.17,0]);tp=p+RT@A_([0,h,0]);SM.tube([foot,(foot+tp)/2,tp],A_([.0085,.008,.006]),'hide|wood','fort',WD*.8,6);bb,bq=boss(.014,20,1.);FG.put('metal|gold',bb+tp,bq,None,'fort',G_(206,142,56));nx,ny=9,4;X=[];U_=[]
        for a in range(nx):
            for b_ in range(ny+1):u=a/(nx-1);v=b_/ny;tear=(.0 if a<nx-1 else .06*((b_*7+i*3)%4-1.5));hh=(.115*(1-.45*u));X.append(tp+A_([.030*np.sin(u*6+i)*u,-.015-(v-.5)*hh-.058-.02*u,-(u*lw+tear)]));U_.append((u,v))
        F_=[f for a in range(nx-1) for b_ in range(ny) for f in ((a*(ny+1)+b_,a*(ny+1)+b_+1,(a+1)*(ny+1)+b_),(a*(ny+1)+b_+1,(a+1)*(ny+1)+b_+1,(a+1)*(ny+1)+b_))];U_=A_(U_);FG.put('silk|flag',A_(X),A_(F_),U_,f'flag_{i+1}',A_([.56,.115,.045])*(.80+.25*np.sin(U_[:,0]*6+i))[:,None])
now('dressed')
def settle(n=16,far=.22):
    al=[(k,q) for k,l in FG.p.items() for q in l];so=[(k,q) for k,q in al if 'thread' not in k];tr=bvh(np.vstack([q[0] for k,q in so]),np.vstack([q[1]+o for (k,q),o in zip(so,np.r_[0,np.cumsum([len(q[0]) for k,q in so])[:-1]])]))
    for k,l in FG.p.items():
        if any(w in k for w in ('eye','flag')):continue
        for i,(X,F,N,U,W,C) in enumerate(l):a=ambient(X,N,F,[tr],n,far);l[i]=(X,F,N,U,W,np.asarray(C)*(.32+.68*np.clip(a*1.25,0,1))[:,None]**A_([.90,1.0,1.10]))
if not os.environ.get('QUICK'):settle();now('settled')
FG.out();json.dump(dict(up=UPS,order=B),open(FG.tag+'-bones.json','w'));pickle.dump(dict(C=C,hip=hip,NB=NB,CB=CB),open(FG.tag+'-line.pkl','wb'));now('done')
