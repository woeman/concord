# The Warrior of Shihan, a carved basalt figure from Moab (Louvre AO 5055): python shihan.py STAR      (KEEP=1 keeps the carved body, KEEP=2 its painting too)
import bpy,sys,os,time,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from person import *;from clay import *;from gear import *
from PIL import Image,ImageDraw
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);KEEP=int(os.environ.get('KEEP') or 0);v3=lambda *a:np.array(a,float)
FACE={'nose/nose-scale-vert-incr':.2,'nose/nose-scale-depth-incr':.15,'eyebrows/eyebrows-trans-forward':.25,'eyebrows/eyebrows-angle-down':.05,'eyes/*-eye-height2-decr':.35,'cheek/*-cheek-bones-incr':.55,'cheek/*-cheek-volume-decr':.2,'chin/chin-width-incr':.6,'chin/chin-prominent-incr':.5,'chin/chin-height-incr':.2,'head/head-square':.35,'mouth/mouth-scale-horiz-incr':.2,'mouth/mouth-angles-down':.12}
big={1:.62,2:.70,3:.92}[STAR]
BODY={'neck/neck-scale-horiz-incr':.6*big+.2,'neck/neck-scale-depth-incr':.55*big,'torso/torso-vshape-incr':.8*big,'torso/torso-muscle-dorsi-incr':1.*big,'torso/torso-muscle-pectoral-incr':1.*big,'torso/torso-scale-depth-incr':.5*big-.05,'arms/*-upperarm-shoulder-muscle-incr':1.*big,'arms/*-upperarm-muscle-incr':1.1*big,'torso/torso-scale-horiz-incr':.6*big-.05,'arms/*-lowerarm-muscle-incr':1.1*big,'legs/*-lowerleg-muscle-incr':.75*big,'legs/*-upperleg-muscle-incr':.45*big,'stomach/stomach-tone-incr':1.}
fat={1:.15,2:.25,3:.60}[STAR]
P=Person(man(.25,{1:.22,2:.24,3:.32}[STAR],(.7,.3,0),FACE,BODY),head=1.20,hand={1:1.26,2:1.28,3:1.36}[STAR],foot=1.20,thick={k:v*fat for k,v in {'arm_*_01':.014,'arm_*_02':.018,'arm_*_twist':.018,'arm_*_collar':.010,'leg_*_01':.014,'leg_*_02':.018,'spine_03':.010,'spine_02':.008,'spine_01':.006,'neck_01':.016}.items()});J=P.J
ROCK={1:G_(38,37,38),2:G_(35,34,34),3:G_(31,30,31)}[STAR];GOLD=G_(236,176,70);WARM={1:G_(104,90,77),2:G_(140,96,60),3:G_(118,92,60)}[STAR]
MF=np.array(tris([[c[0] for c in q] for q in P.F['body']]));S=P.S;V0=P.V;R=P.head;HC=J['head']+[0,P.g,0];un=lambda p:(p-J['head'])/R+HC      # back to MakeHuman's own numbers on the head
EYE=P.hd([.0290,.834,.1275])
# ------------------------------------------------------------------ one block of stone: the man and the round helmet on his head
def window(q):      # the opening for the face: straight at the brow, narrowing to the cheek pieces
    x=np.abs(q[:,0]);w=.0640-.0065*np.exp(-((q[:,1]-.800)/.030)**2)-.006*smooth(-q[:,1],-.745,-.70);top=q[:,1]-(.8860-.35*np.maximum(x-.040,0));return np.maximum(np.maximum(x-w,top),.045-q[:,2])
def helm(q):      # in head numbers
    x=np.abs(q[:,0]);e=np.c_[x,q[:,1:]];dome=ell(e,(0,.872,.042),(.0915,.104,.1165));dome=join(dome,cap(e,v3(.066,.850,.058),v3(.061,.735,.082),.030,.018),.020);dome=join(dome,cap(e,v3(.035,.83,-.02),v3(.034,.715,-.012),.055,.045),.030);w=window(q);rim=.0075*np.exp(-(w/.0075)**2)+.0075*np.exp(-((q[:,1]-.728)/.0065)**2)*(q[:,2]<.06)+.0045*np.exp(-((q[:,1]-.918-.10*(q[:,2]-.05))/.004)**2)*(w>.008);return cut(dome-rim,w,.004)
def carved():
    A=rings(V0,MF);ix=lambda *k:[i for i,b in enumerate(P.B) if b.startswith(k)];hand=P.W[:,ix('fist','index','thumb')].sum(1);head=P.W[:,ix('head','jaw')].sum(1);arm=P.W[:,[i for i in ix('arm') if 'collar' not in P.B[i]]].sum(1);V=sharper(V0,MF,14,{1:1.35,2:1.45,3:1.55}[STAR]*(1-.9*np.clip(hand*1.5,0,1))*(1-.4*arm)*(1-.9*head));N=normals(V,MF);drop=np.zeros(len(V),bool)
    for m in (1,-1):drop|=np.linalg.norm((S-[m*.029,.834,.128])*[1,1.25,1],axis=1)<.0150
    drop|=(np.abs(S[:,0])>.066)&(S[:,1]>.735)&(S[:,1]<.872)&(S[:,2]>-.03)&(S[:,2]<.082)|(np.linalg.norm((S-[0,.7475,.135])*[.6,1.6,.8],axis=1)<.011)&(S[:,2]<.142)
    skin=flesh(V,MF,drop,soft=lambda p:.0042+.007*np.exp(-(((p-P.hd([0,.7475,.145]))*[.55,1,.6]/(.012*R))**2).sum(1)))
    def solid(p):
        d=skin(p);m=p[:,1]>J['head'][1]-.10
        if m.any():
            q=un(p[m]);e=np.c_[np.abs(q[:,0]),q[:,1:]];k=join(d[m],ell(e,(.029,.834,.1265),(.0158,.0105,.0160))*R,.0035);d[m]=np.minimum(k,helm(q)*R)
        return d
    b=np.unique(MF);lo,hi=V[b].min(0)-.02,V[b].max(0)+.05;n={1:19000,2:20000,3:21000}[STAR];
    # the head is a shell, open at the nostrils and the corners of the lips, where one saw through into the dark: a solid core a few millimetres under the skin makes it one block of stone
    v,f=carve(solid,lo,hi,.0045,n,whole=True);t=bvh(v,f);g=.0015;c=P.hd([0,.79,.10]);xs=np.arange(-.052,.052,g)*R/1.;ys=np.arange(-.062,.062,g)*R
    D=np.array([[(lambda h:h[0][2] if h[0] is not None else -9.)(t.ray_cast((c[0]+x,c[1]+y,c[2]+.3),(0,0,-1))) for y in ys] for x in xs]);D=nd.gaussian_filter(nd.grey_closing(D,13),.8)-.0035;body=solid;g=g*R      # how far forward the face comes, its openings closed over
    def solid(p):
        d=body(p);x,y,z=(p-c).T;m=(np.abs(x)<.049*R)&(np.abs(y)<.058*R)&(z>-.07*R)&(z<.12*R)
        if m.any():
            k=nd.map_coordinates(D,[(p[m,0]-c[0]-xs[0])/g,(p[m,1]-c[1]-ys[0])/g],order=1,mode='nearest');d[m]=np.minimum(d[m],np.max([(p[m,2]-k)*.7,np.abs(x[m])-.046*R,np.abs(y[m])-.055*R,-.05*R-z[m]],0))
        return d
    v,f=carve(solid,lo,hi,.0045,n,whole=True);w=share(P.W,v,V0);q=un(v);on=(v[:,1]>J['head'][1]-.12)&(helm(q)*R<.004);w[on]=0;w[on,P.B.index('head')]=1;return v,f,facing(solid,v),w
c_=f'/tmp/shihan-body{STAR}.pkl'
if KEEP and os.path.exists(c_):bv,bf,bn,bw=pickle.load(open(c_,'rb'))
else:bv,bf,bn,bw=carved();pickle.dump((bv,bf,bn,bw),open(c_,'wb'))
now(f'carved {len(bf)}')
# ------------------------------------------------------------------ joints for what he holds, what hangs from him and what stands behind him
from move import Mover
M0=Mover(P);HR=M0.hand['R'];P.add('staff','root',HR['at'])
ARM=bw[:,[i for i,b in enumerate(P.B) if b.startswith(('arm','fist','index','thumb')) and 'collar' not in b]].sum(1);TR=bf[(ARM[bf].max(1)<.35)];TORSO=bvh(bv,TR[bv[TR][:,:,1].max(1)>.70])
def girth(y,a,far=.6):
    o=[];a=np.atleast_1d(a);y=np.broadcast_to(y,a.shape)
    for q,h in zip(a,y):d=np.array([np.sin(q),0,np.cos(q)]);t=TORSO.ray_cast(tuple(np.array([0,h,-.005])+d*far),tuple(-d),far);o.append(far-t[3] if t[0] is not None else np.nan)
    o=np.array(o);b=np.isnan(o)
    if b.any() and not b.all():o[b]=np.interp(np.where(b)[0],np.where(~b)[0],o[~b])
    return o
TOPK=1.085;HEM=.535;NK=8;KA=np.arange(NK)/NK*2*np.pi;kr=girth(TOPK-.05,KA)+.03
for i,a in enumerate(KA):d=np.array([np.sin(a),0,np.cos(a)]);P.add(f'kilt_{i}_1','hips',v3(0,TOPK-.06,-.005)+d*kr[i]);P.add(f'kilt_{i}_2',f'kilt_{i}_1',v3(0,(TOPK+HEM)/2-.02,-.005)+d*(kr[i]+.05))
P.add('apron_1','hips',v3(0,TOPK-.06,.20));P.add('apron_2','apron_1',v3(0,TOPK-.30,.24))
if STAR==1:P.add('slab_a','root',v3(-.30,.0,-.22));P.add('slab_b','root',v3(.30,.0,-.22))
if STAR==2:P.add('hawk','root',v3(.50,0,.02));P.add('hawk_head','hawk',v3(.50,.385,.03))
if STAR==3:P.add('wing_R','root',v3(-.20,.03,-.34));P.add('wing_L','root',v3(.20,.03,-.34))
bw=np.c_[bw,np.zeros((len(bw),len(P.B)-bw.shape[1]))]
FG=Figure(f's{STAR}',P.B,P.J);SM=Smith(FG,P.B,1.4);W1=lambda n:FG.bone(n,1)[0];pick=lambda n,k:np.repeat(W1(n)[None],k,0)
# ------------------------------------------------------------------ basalt: grey, full of small holes, worn pale where hands and wind have touched it; at three stars gold has run into every crack
NZ=[Noise(190+i) for i in range(5)]
def shapeof(V,F,N,n,k):return eased(np.clip(((V-eased(V,F,n))*N).sum(1)/k,-1.6,1.6),F,2)
def basalt(p,n,form,crack,calm=0.,flow=1.):      # form: how far a place stands out; crack: (distance, width, strength); calm: where the stone was rubbed smooth
    a,b,c,e,g=NZ[0](p,2.2,3),NZ[1](p,7.,3),NZ[2](p,24.,2),NZ[3](p,80.,2),NZ[4](p,170.);pore=smooth(NZ[4](p+7,130.),1.5,2.1)*(1-.7*calm);chis=np.sin((p[:,1]*.8+p[:,0]*.5*np.sign(b)+p[:,2]*.4)*520+3*b)*smooth(a+.4*b,.1,1.)*(1-calm)
    h=.0003*b*(1-.6*calm)+.00022*c*(1-.5*calm)+.00012*e+.00006*g-.0004*pore+.00034*chis;v=(1+.035*a+.03*b+.03*c+.03*e+.03*g)*(1-.18*pore);v=v*(1+.85*np.clip(form,0,1.4)-.50*np.clip(-form,0,1.4));C=ROCK*v[:,None];warm=smooth(a-.3*b,.2,1.5)[:,None];C=C*(1+warm*np.array([.06,.01,-.05])-(1-warm)*np.array([.03,.0,-.03]))
    d,w,s=crack;gl=None
    if STAR<3:k=np.exp(-(d/(w*.7))**2)*s;h=h-.0030*k*flow;C=C*(1-.62*k)[:,None]
    else:
        wd=w*(.55+.9*smooth(NZ[2](p+3,9.),-1,1.3));k=np.exp(-(d/wd)**4)*s;ed=np.exp(-(d/(wd*2.4))**2)*s;fl=smooth(NZ[3](p,120.)+.8*np.exp(-(d/(wd*7))**2)*s,2.15,2.6)*s;k=np.clip(np.maximum(k,.8*fl),0,1);h=h-.0022*ed+.0030*k;C=C*(1-.45*ed)[:,None];C=C*(1-k[:,None])+GOLD*(.80+.22*c+.12*e)[:,None]*k[:,None];q=k*(.34+.16*b+.10*e);gl=np.clip(np.stack([q,q*.60,q*.16],-1),0,1)
    return np.clip(C,0,1),h,gl
SHD=shapeof(bv,bf,bn,25,.0060);CR=Craze(bv,{1:.17,2:.19,3:.105}[STAR],1,1.25);SEEN=lambda p,at,q,V:np.concatenate([share(q[:,None],s,V)[:,0] for s in np.array_split(p,8)])
def skin(p,n):
    q=un(p);onhead=p[:,1]>J['head'][1]-.10;hd=helm(q)*R;hel=onhead&(hd<.0035);face=np.exp(-(((q-[0,.80,.15])/[.055,.065,.06])**2).sum(1)*1.1)*onhead;form=SEEN(p,None,SHD,bv);d,k=CR(p);a,b=NZ[0](p+5,1.7,3),NZ[1](p+2,3.4,2);s=({1:0,2:0,3:.0}[STAR]+{1:1,2:1,3:1.}[STAR]*smooth(a+.35*b,*{1:(.35,1.1),2:(.7,1.4),3:(-1.1,-.2)}[STAR]))*(1-.92*face)*(1-.7*hel)
    C,h,g=basalt(p,n,form*(1-.93*np.clip(face*1.6,0,1)),(d,{1:.0028,2:.0026,3:.0023}[STAR],s),np.clip(.35+face+.5*hel,0,1))
    m=np.exp(-((np.abs(q[:,0])-.029)/.019)**4)*(np.abs(q[:,1]-.834)<.02)*(q[:,2]>.09)*(~hel)      # the eyes: a carved almond, a lid above and below, and a ring for the iris
    x=(np.abs(q[:,0])-.0290)/.0170;y=(q[:,1]-.8335-.0010*x)/.0066;al=np.abs(y)-np.sqrt(np.clip(1-np.abs(x)**2.2,0,1))**1.15;inn=smooth(-al,-.06,.12)*m;lid=np.exp(-((al-.24)/.17)**2)*m;ir=np.hypot(np.abs(q[:,0])-.0285,(q[:,1]-.8345));ring=np.exp(-((ir-.0052)/.0008)**2)*inn;pu=smooth(.0024,.0016,.0019) if False else np.exp(-(ir/.0020)**4)*inn
    h=h+.0004*inn+.0026*lid;C=C*(1-.62*np.exp(-(al/.11)**2)*m)[:,None]*(1+.30*inn-.0*ring-.0*pu+.10*lid)[:,None]
    C=C*(1+1.0*face*(~hel)+.55*np.exp(-(np.where(onhead,window(q)-.006,1.)/.006)**2)*hel)[:,None]      # the courts are lit from above and behind, so the face and the helmet's edge carry a little light of their own
    lip=np.exp(-((q[:,1]-.7478)/.0016)**2)*(np.abs(q[:,0])<.027)*(q[:,2]>.12)*onhead;h-=.0012*lip;C=C*(1-.42*lip)[:,None]
    C=C*np.where(hel,.80,1.)[:,None]*(1-.55*np.exp(-(np.where(hel,hd+.0,1)/1e9)**2)*0)[:,None];w=np.where(onhead,np.abs(window(q)),1.);C=C*(1-.45*np.exp(-(w/.0028)**2)*(hd<.012)*(~hel))[:,None]
    return C,h,g
def closer(V):k=smooth(V[:,1],J['neck_01'][1]+.02,J['neck_01'][1]+.09)[:,None]*.85;return V+(V-J['head'])*k
s_=f'/tmp/shihan-skin{STAR}.pkl'
if KEEP>1 and os.path.exists(s_):(m_,bi_,buv),FG.tex['skin']=pickle.load(open(s_,'rb'))
else:m_,bi_,buv=coat(FG,'skin',bv,bf,bw,bn,skin,2048,{1:896,2:1024,3:896}[STAR],{1:768,2:896,3:768}[STAR],boost=closer,rough=.45,cav=60,es=384,q=84);pickle.dump(((m_,bi_,buv),FG.tex['skin']),open(s_,'wb'))
seen=~((bv[:,1]<TOPK-.08)&(bv[:,1]>.62)&(ARM<.05))[m_][bi_].all(1);FG.put('silk|skin',bv[m_],bi_[seen],buv,bw[m_],np.ones(3),bn[m_]);now('painted')
# ------------------------------------------------------------------ small pictures that repeat: plain carved stone, a carved border, and hair
stuffs(FG.tex,seed=18,tarnish={1:1.,2:.75,3:.6}[STAR],tag=FG.tag+'-')
def grain(r,g):po=smooth(g(1.2),1.7,2.4);b,c,e=g(18),g(5),g(.8);return (.93+.05*b+.05*c+.04*e-.30*po)[...,None]*np.array([.98,.985,1.]),1.3*b+.8*c+.25*e-2.0*po
tile(FG.tag+'-grain',FG.tex,grain,512,320,.66,.30,two=1);FG.tex['grain']=FG.tex.pop(FG.tag+'-grain')
def scroll():      # a running scroll between two raised lines, as on the hem of his kilt
    w,h=512,160;im=Image.new('L',(w*2,h*2),0);D=ImageDraw.Draw(im);c=h
    for y in (16,34,h*2-34,h*2-16):D.line([(0,y),(w*2,y)],fill=255,width=10 if y in (16,h*2-16) else 6)
    for i in range(-1,5):
        x0=(i+.5)*256;t=np.linspace(0,3.4*np.pi,70);r=78*(1-t/t[-1]*.86);D.line([(x0+a*np.cos(q),c+a*np.sin(q)) for a,q in zip(r,t+np.pi*.5)],fill=255,width=17,joint='curve');D.line([(x0+u,c+78-156*(3*q*q-2*q**3)) for u,q in zip(np.linspace(0,256,30),np.linspace(0,1,30))][:30],fill=255,width=15,joint='curve') if False else D.line([(x0,c+78),(x0+90,c+74),(x0+165,c+40),(x0+205,c-10),(x0+256,c+78)],fill=255,width=13,joint='curve')
    f=nd.gaussian_filter(np.asarray(im.resize((w,h),1))/255.,1.3,mode=('nearest','wrap'));r=np.random.default_rng(3);g=lambda s:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(h,w)),s,mode='wrap'));H=6*f+.5*g(6)+.3*g(1.5);c_=np.clip(.52+.50*f+.05*g(6)+.04*g(1.2),0,1.1);save(np.clip(c_[...,None]*np.array([1,.97,.93]),0,1),FG.tag+'-border-c.png');gx,gy=np.gradient(H,axis=1)*.4,np.gradient(H,axis=0)*.4;z=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),FG.tag+'-border-n.png');FG.tex['border']=dict(c=FG.tag+'-border-c.png',n=FG.tag+'-border-n.png',rough=.5,metal={1:0,2:.25,3:.2}[STAR],size=384,two=1)
scroll()
def strands(r,g):y,x=np.mgrid[:256,:256];q=np.sin(x*2*np.pi/256*9+1.2*g(20))*.5+.5;return (.62+.38*q+.05*g(2))[...,None]*np.ones(3),5*q+.5*g(2)
tile(FG.tag+'-hair',FG.tex,strands,256,128,.6,.35);FG.tex['hair']=FG.tex.pop(FG.tag+'-hair')
def grid(X,mat,UV,W,tone,out=None):      # a sheet of corners, turned to face away from the middle of him
    a,b=X.shape[:2];Q=X.reshape(-1,3);F=np.array([q for i in range(a-1) for j in range(b-1) for q in ((i*b+j,i*b+b+j,i*b+j+1),(i*b+j+1,i*b+b+j,i*b+b+1+j))]);N=normals(Q,F);o=Q*[1,0,1] if out is None else np.broadcast_to(out,Q.shape)
    if (N*o).sum()<0:F=F[:,::-1];N=-N
    FG.put(mat,Q,F,UV.reshape(-1,2),W,tone,N);return N.reshape(X.shape)
# ------------------------------------------------------------------ the plait: three thick strands from under the helmet, over his left shoulder and down to the belt
top=P.hd([.060,.735,.020]);pts=np.array([top,top+[.045,-.045,-.005],[.150,1.500,.060],[.128,1.440,.150],[.112,1.34,.20],[.108,1.22,.20],[.112,1.13,.215],[.118,1.04,.245]]);C=curve(pts,200)
for i in range(18,200):
    q=TORSO.find_nearest(tuple(C[i]));dq=(C[i]-np.array(q[0]))@np.array(q[1]);C[i]+=np.array(q[1])*max(0,.036-dq)
C=nd.gaussian_filter1d(C,7,axis=0,mode='nearest');k=tidy(C);n=112;C=np.stack([np.interp(np.linspace(0,k[-1],n),k,C[:,j]) for j in range(3)],1);T=n_(np.gradient(C,axis=0));out=np.array([np.array(TORSO.find_nearest(tuple(c))[1]) for c in C]);out=n_(nd.gaussian_filter1d(out,8,axis=0,mode='nearest'));out=n_(out-T*(out*T).sum(1,keepdims=True));side=np.cross(T,out);s=np.linspace(0,1,n);sz={1:.92,2:1.,3:1.12}[STAR]*(1-.30*s)*smooth(s,-.10,.12)
PW=share(bw,C,bv,8);AI=[i for i,b in enumerate(P.B) if b.startswith(('arm','fist','index','thumb'))];PW[:,AI]*=.25;PW/=PW.sum(1,keepdims=True);PW=nd.gaussian_filter1d(PW,10,axis=0,mode='nearest');hk=smooth(-C[:,1],-J['head'][1]+.02,-J['head'][1]+.14)[:,None];PW=PW*hk+W1('head')*(1-hk)
HAIR=ROCK*.80;along=lambda W,q:np.vstack([np.repeat(W,q+1,0),W[:1],W[-1:]])      # weights for a tube of q sides
for j in range(3):
    ph=2*np.pi*(s*k[-1]/.150+j/3);c=C+side*(np.sin(ph)*.0235*sz)[:,None]+out*(np.sin(2*ph)*.0120*sz)[:,None];SM.tube(c,.0195*sz*(1+.10*np.cos(2*ph)),'silk|hair',along(PW,5),HAIR,5,uv=(1,16),shade=None)
e=C[-1];SM.bead(e+np.c_[np.cos(np.linspace(0,2*np.pi,13))]*side[-1]*.026*sz[-1]*1.2+np.c_[np.sin(np.linspace(0,2*np.pi,13))]*out[-1]*.024*sz[-1]*1.2,.0085,'silk|grain',WARM,np.repeat(PW[-1:],13,0),7,True);tl=np.array([e+T[-1]*q for q in (0,.02,.05,.085,.115)]);SM.tube(tl,np.array([.016,.022,.024,.016,.003]),'silk|hair',along(np.repeat(PW[-1:],5,0),8),HAIR,8,uv=(2,2));now('plait')
# ------------------------------------------------------------------ the belt, the kilt and its pointed front
A=np.linspace(0,2*np.pi,65);BR=nd.gaussian_filter1d(np.maximum(girth(TOPK-.02,A[:-1]),girth(TOPK+.05,A[:-1])),2,mode='wrap');BR=np.r_[BR,BR[:1]];ring=lambda y,o:np.c_[np.sin(A)*(BR+o),np.full(65,y),np.cos(A)*(BR+o)-.005];WH=np.zeros(len(P.B));WH[P.B.index('hips')]=.55;WH[P.B.index('spine_01')]=.45;wb=lambda n:np.repeat(WH[None],n,0)
B0,B1=TOPK-.050,TOPK+.066;ys=np.linspace(B0,B1,5);X=np.array([ring(y,.030+.005*np.sin(np.pi*i/4)) for i,y in enumerate(ys)]);grid(X,'silk|border',np.stack(np.meshgrid(A/(2*np.pi)*8,np.linspace(.02,.98,5)),-1),wb(X.shape[0]*65),WARM)
for y,rr in ((B0,.0095),(B1,.0095)):SM.bead(ring(y,.030),rr,'silk|grain',WARM*.92,wb(65),7,True,step=.03)
fr=v3(0,(B0+B1)/2,BR[0]+.026-.005);SM.lathe([(0,.062),(.012,.062),(.017,.056),(.013,.049),(.011,.046),(.018,.042),(.018,.036),(.010,.031),(.010,.024),(.020,.019),(.025,.010),(.026,0)],fr,[0,0,1],'silk|grain',WH,WARM*1.08,28)
for i in range(12):a=i/12*2*np.pi;v,f=boss(.0052,24,.7);FG.put('silk|grain',v+fr+[np.cos(a)*.039,np.sin(a)*.039,.018],f,v[:,:2]*9,WH,WARM*1.2,normals(v,f))
def droop(y,r,tone,sag,seed,lift):      # a rope of cloth under the belt
    a=np.linspace(0,2*np.pi,61);Rg=nd.gaussian_filter1d(girth(y,a[:-1]),2,mode='wrap');Rg=np.r_[Rg,Rg[:1]]+r+lift;SM.bead(np.c_[np.sin(a)*Rg,y-sag*np.cos(a)*.5+.006*np.sin(a*3+seed),np.cos(a)*Rg-.005],r,'silk|grain',tone,wb(61),8,True,twist=30,step=.026)
CLO={1:ROCK*1.25,2:G_(44,40,39),3:ROCK*1.35}[STAR];droop(TOPK-.068,.022,CLO*1.1,.022,1,.012)
def kweights(X):
    a=np.arctan2(X[:,0],X[:,2]+.005)%(2*np.pi);f=a/(2*np.pi)*NK;i=np.floor(f).astype(int);t=f-i;t=t*t*(3-2*t);y=X[:,1];mid=(TOPK+HEM)/2-.02;lo=smooth(-y,-(mid+.09),-(mid-.09));hip=smooth(y,TOPK-.16,TOPK-.05);W=np.zeros((len(X),len(P.B)))
    for c,w in ((i%NK,1-t),((i+1)%NK,t)):
        for k,q in ((1,1-lo),(2,lo)):W[np.arange(len(X)),[P.B.index(f'kilt_{z}_{k}') for z in c]]+=w*q*(1-hip)
    W[:,P.B.index('hips')]+=hip;return W
nU,nV=150,22;TH=np.linspace(0,2*np.pi,nU);vs=np.linspace(0,1,nV);leg=bv[np.unique(TR)];ln=TOPK-.05-(HEM+.050*(.5-.5*np.cos(2*TH))+.020*np.cos(TH));D_=np.c_[np.sin(TH),np.cos(TH)]
base=np.array([((lambda q:((q[:,[0,2]]+[0,.005])@D_.T).max(0))(leg[np.abs(leg[:,1]-(TOPK-.05-.52*v))<.035])) for v in vs]);base=np.maximum.accumulate(nd.gaussian_filter1d(base,3,axis=1,mode='wrap'),axis=0);cone=base[1]+.32*vs[:,None]*np.max((base-base[1])[5:]/vs[5:,None],axis=0);base=np.maximum(base,cone)*.62+cone*.38
def pleat(th,v):      # broad soft folds that sweep up and in towards the front, each lapping the next, as a carver cuts them
    s=np.minimum(th,2*np.pi-th);q=(s*3.1-1.05*v**.8*np.exp(-s/1.6)*2.5)%1;return (np.clip(q/.78,0,1)**.8*(1-smooth(q,.80,1.)))
KX=[];KC=[];fo=[]
for v,b in zip(vs,base):f=pleat(TH,v);rr=b+.018+.008*v**1.2+.026*f*smooth(v,-.05,.30)*(1-.25*v);KX.append(np.c_[np.sin(TH)*rr,TOPK-.05-ln*v,np.cos(TH)*rr-.005]);fo.append(f)
KX=np.array(KX);fo=np.array(fo);tone=(CLO*(.52+.62*fo[...,None])*(1.05-.18*vs[:,None,None])).reshape(-1,3);KN=grid(KX,'silk|grain',np.stack(np.meshgrid(TH*1.1,vs*2.6),-1),kweights(KX.reshape(-1,3)),tone)
bd=[];n0=nV-5
for q in (0,1,2,3):      # the carved border rides on the cloth a finger above it
    i=n0+q*4/3;i0=min(int(i),nV-2);t=i-i0;bd.append(KX[i0]*(1-t)+KX[i0+1]*t+(KN[i0]*(1-t)+KN[i0+1]*t)*[1,.2,1]*(.0075 if 0<q<3 else .003))
bd=np.array(bd);grid(bd,'silk|border',np.stack(np.meshgrid(TH/(2*np.pi)*13,[.98,.66,.34,.02]),-1),kweights(bd.reshape(-1,3)),WARM*.92);SM.bead(KX[-1],.0095,'silk|grain',CLO*.9,kweights(KX[-1]),6,True,step=.02)
# the front: a long flat piece ending in a point, a plaited edge down both sides
aw=lambda y:np.where(y>1,0,0);AL=.62;n,m=20,9;u=np.linspace(-1,1,m);tt=np.linspace(0,1,n);AX=[];AC=[]
kz=lambda y:np.interp(-y,-KX[:,nU-1,1],np.array([KX[i][np.r_[-8:0,0:8],2].max() for i in range(nV)]))
def aplace(x,t,lift):half=.064+.026*t;y=TOPK-.055-AL*np.minimum(t,1-.17*np.abs(x)**1.15*(t>.0)+0*t);yy=TOPK-.055-t*AL+np.abs(x)*.105*smooth(t,.80,1.);return np.stack([x*half,yy,kz(yy)+.024+.010*(1-x*x)+lift+0*x],-1)
def aweight(X):k=smooth(-X[:,1],-J['apron_2'][1]-.08,-J['apron_2'][1]+.08)[:,None];h=smooth(X[:,1],TOPK-.12,TOPK-.05)[:,None];return (W1('apron_1')*(1-k)+W1('apron_2')*k)*(1-h)+W1('hips')*h
G=np.array([[aplace(x,t,.004*np.cos(x*9.4)) for x in u] for t in tt]);grid(G,'silk|grain',np.stack(np.meshgrid(u*.4,tt*2.6),-1),aweight(G.reshape(-1,3)),np.tile((CLO*1.08*(.80+.24*np.cos(u*9.4))[:,None]),(n,1)),out=[0,0,1])
for a,b in ((-1,-.60),(.60,1)):E=np.array([[aplace(x,t,.012) for x in np.linspace(a,b,3)] for t in tt]);grid(E,'silk|border',np.stack(np.meshgrid([.02,.5,.98],tt*7),-1)[...,::-1],aweight(E.reshape(-1,3)),WARM,out=[0,0,1])
ed=np.array([aplace(-1,t,0) for t in tt]+[aplace(x,1,0) for x in np.linspace(-.8,.8,9)]+[aplace(1,t,0) for t in tt[::-1]]);SM.bead(ed,.0088,'silk|grain',WARM*.85,aweight(ed),7,False,step=.018);now('kilt')
# ------------------------------------------------------------------ his spear: chipped stone, then bronze, then a thing like a twisted tree
at,g_,f_=HR['at'],HR['g'],HR['f'];s_g=np.cross(g_,f_);on_=lambda t:at+np.asarray(t,float)[...,None]*g_;ax,ay=s_g,f_
def blade(rows,mat,tone,seed=0,rough=0.,uv=5.,flat_=True,edge=1.12):      # rows: (along, half width, half depth, fuller 0..1); six sides, a ridge down the middle
    r=np.random.default_rng(seed);X=[];K=[]
    for t,w,d,q in rows:
        for x,z,c in ((-1,0,edge),(-.45,q,.96),(0,1,1.06),(.45,q,.96),(1,0,edge),(.45,-q,.96),(0,-1,1.06),(-.45,-q,.96)):j=r.normal(size=3)*rough*(w>.004);X.append(on_(t)+ax*x*w+ay*z*d+ax*j[0]+ay*j[1]*.6+g_*j[2]);K.append(tone*c*(1+r.normal()*rough*6))
    X=np.array(X);K=np.array(K);n=len(rows);F=np.array([q for i in range(n-1) for j in range(8) for q in ((i*8+j,i*8+(j+1)%8,i*8+8+j),(i*8+(j+1)%8,i*8+8+(j+1)%8,i*8+8+j))]);T3=X[F];fn=np.cross(T3[:,1]-T3[:,0],T3[:,2]-T3[:,0]);ok=np.linalg.norm(fn,axis=1)>1e-9;F=F[ok];T3=T3[ok];fn=n_(fn[ok]);mid=np.array([on_((p-at)@g_) for p in T3.mean(1)])
    if ((T3.mean(1)-mid)*fn).sum()<0:F=F[:,::-1];T3=T3[:,::-1];fn=-fn
    q=T3.reshape(-1,3)-at;FG.put(mat,T3.reshape(-1,3),np.arange(len(F)*3).reshape(-1,3),np.c_[q@ax,q@g_]*uv,'staff',K[F.ravel()],np.repeat(fn,3,0));return X.reshape(n,8,3)
lo=-1.255
if STAR==1:
    r=np.random.default_rng(4);t=np.linspace(lo,.60,34);w=nd.gaussian_filter1d(r.normal(size=34),1.6);SM.tube(on_(t)+ax*(.007*w)[:,None]+ay*(.006*np.roll(w,9))[:,None],.0200*(1+.10*nd.gaussian_filter1d(r.normal(size=34),1.)/.6),'silk|grain','staff',ROCK*.95,8,uv=(1,10))
    blade([(.50,.020,.018,.6),(.53,.034,.026,.6),(.56,.030,.024,.6),(.585,.052,.026,.55),(.62,.062,.028,.55),(.66,.060,.028,.5),(.70,.052,.025,.5),(.75,.040,.020,.5),(.80,.022,.013,.5),(.835,.002,.002,.5)],'silk|grain',ROCK*1.15,3,.0035)
    for q in (.47,.495,.52):SM.bead(on_(q)+np.c_[np.cos(A[::5])]*ax*.027+np.c_[np.sin(A[::5])]*ay*.027,.0085,'silk|grain',ROCK*.7,pick('staff',13),6,True)
BRZ=G_(196,122,72)
if STAR==2:
    SM.tube(on_(np.linspace(lo+.02,.42,24)),np.full(24,.0185),'metal|metal','staff',BRZ*.62,12,uv=(1,6))
    for q in (-1.06,-.40,-.14,.13,.40,.52):SM.lathe([(-.022,.0185),(-.017,.027),(-.006,.031),(.006,.031),(.017,.027),(.022,.0185)],on_(q),g_,'metal|metal','staff',BRZ,12)
    for i in range(3):t=np.linspace(.14,.40,40);a=(t-.14)*46+i*2.094;SM.tube(on_(t)+np.cos(a)[:,None]*ax*.0205+np.sin(a)[:,None]*ay*.0205,np.full(40,.0068),'metal|metal','staff',BRZ*1.05,5)
    SM.lathe([(.42,.022),(.45,.030),(.47,.024),(.50,.024),(.54,.036),(.555,.040),(.57,.030),(.60,.026)],at,g_,'metal|engraved','staff',BRZ,16,uv=(3,4))
    for sg in (1,-1):SM.tube(np.array([on_(.555)+ax*sg*.020,on_(.565)+ax*sg*.048,on_(.590)+ax*sg*.066,on_(.625)+ax*sg*.062]),np.array([.014,.013,.010,.003]),'metal|metal','staff',BRZ*1.1,7)
    blade([(.575,.022,.022,.7),(.60,.040,.024,.55),(.635,.066,.024,.40),(.67,.070,.023,.36),(.72,.062,.021,.34),(.78,.048,.018,.34),(.84,.030,.014,.34),(.89,.013,.008,.4),(.915,.001,.001,.5)],'metal|metal',BRZ*1.12,1,0.,4.,edge=1.25);SM.tube(on_(np.linspace(.57,.86,10)),np.linspace(.0135,.004,10)[:,None][:,0],'metal|metal','staff',BRZ*1.2,6,flat=2.) if False else None
    SM.lathe([(lo+.10,.0185),(lo+.09,.032),(lo+.07,.034),(lo+.055,.022),(lo+.03,.026),(lo,.004)],at,g_,'metal|metal','staff',BRZ,12)
if STAR==3:
    r=np.random.default_rng(9);lo=-1.30;TOPS=.50;t=np.linspace(lo+.30,TOPS+.10,90);env=.75+.35*np.sin(t*7+1)+.7*np.exp(-((t-TOPS)/.10)**2)+.8*np.exp(-((t-lo-.32)/.12)**2);env*=np.where(np.abs(t)<.09,.62,1)+.0;env=nd.gaussian_filter1d(env,3);wob=ax*(.016*np.sin(t*5.1)*smooth(np.abs(t),.08,.3))[:,None]+ay*(.012*np.sin(t*4.3+1)*smooth(np.abs(t),.08,.3))[:,None]
    for i,(rr,o,q) in enumerate(((.0240,.0165,0),(.0200,.0200,2.0),(.0170,.0230,4.1))):a=t*8.5+q+.5*np.sin(t*6+i);SM.tube(on_(t)+wob+(np.cos(a)*o*env)[:,None]*ax+(np.sin(a)*o*env)[:,None]*ay,rr*(.85+.25*env),'silk|grain','staff',ROCK*[.86,.98,.76][i],8,uv=(1,9))
    a=t*8.5+1.05;SM.tube(on_(t)+wob+(np.cos(a)*.034*env)[:,None]*ax+(np.sin(a)*.034*env)[:,None]*ay,.0058*(1+.4*np.sin(t*31)),'silk|gold','staff',GOLD,5)
    H_=blade([(.47,.030,.030,.7),(.50,.046,.040,.6),(.535,.060,.044,.55),(.57,.082,.044,.5),(.62,.098,.046,.48),(.68,.102,.045,.46),(.74,.094,.042,.46),(.80,.080,.037,.46),(.86,.060,.030,.46),(.92,.036,.020,.46),(.965,.014,.010,.5),(.985,.001,.001,.5)],'silk|grain',ROCK*1.22,5,.0050,4.)
    B_=blade([(lo+.44,.026,.026,.7),(lo+.38,.044,.034,.55),(lo+.31,.062,.038,.5),(lo+.24,.064,.036,.5),(lo+.17,.052,.030,.5),(lo+.09,.034,.022,.5),(lo+.03,.012,.010,.5),(lo,.001,.001,.5)],'silk|grain',ROCK*1.1,6,.0045,4.)
    def vein(Q,seed,n=4):      # gold run into the cracks of the blade, on both faces
        r=np.random.default_rng(seed);m=len(Q)
        for k in range(n):
            for ff in ((0,1,2,3,4),(4,5,6,7,0)):
                i=r.uniform(1,m-3);x=r.uniform(.2,1.);pth=[]
                for _ in range(7):
                    i0=int(np.clip(i,0,m-2));u=i-i0;x0=int(np.clip(x,0,3));w=x-x0;q=(Q[i0][ff[x0]]*(1-u)+Q[i0+1][ff[x0]]*u)*(1-w)+(Q[i0][ff[x0+1]]*(1-u)+Q[i0+1][ff[x0+1]]*u)*w;pth.append(q);x+=r.uniform(.25,.65);i+=r.uniform(-.8,1.0)
                    if x>=3.9 or i<.5 or i>m-2.5:break
                if len(pth)>2:p=np.array(pth);SM.tube(p,(.0038*np.linspace(1,.45,len(p))),'silk|gold','staff',GOLD,5)
    FG.tex['gold']=dict(c=FG.tag+'-gold-c.png',n=FG.tag+'-gold-n.png',rough=.35,metal=.35,size=64,e=FG.tag+'-gold-e.png',es=64);save(np.ones((64,64,3))*.95,FG.tag+'-gold-c.png');save(np.ones((64,64,3))*[.5,.5,1.],FG.tag+'-gold-n.png');save(np.ones((64,64,3))*[.34,.20,.05],FG.tag+'-gold-e.png');vein(H_,2,5);vein(B_,3,3)
now('spear')
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'shihan_stone.py')).read())
if not os.environ.get('QUICK'):settle(FG,skip=())
FG.out();json.dump(dict(up=P.UP,order=P.B,hands={k:{a:list(map(float,b)) for a,b in v.items()} for k,v in M0.hand.items()}),open(FG.tag+'-bones.json','w'));now('done')
