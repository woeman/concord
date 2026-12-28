# Humbaba, guard of the Cedar Forest, from his card paintings: python3 cedar.py STAR
import bpy,sys;sys.path[:0]=['.','../bull']
from giant import *;from kit import *;from kit import tris as tri_;import wear;from wear import *;from cedarhead import head;from sculpt import *
STAR=int(sys.argv[1]);G_=lambda *c:np.array(c,float)/255;rng=np.random.default_rng(STAR+20);nz=Noise(5);nz2=Noise(9)
L=dict(metal=G_(190,150,78),cloth=G_(62,42,84),trim=G_(40,28,60))
M=man(.7,1.,(.6,.4,0),{},{'torso/torso-scale-horiz-incr':.6,'torso/torso-scale-depth-incr':.6,'arms/*-upperarm-muscle-incr':.8,'arms/*-lowerarm-muscle-incr':1.,'hands/*-hand-scale-incr':.6})
D=giant(M,f'../bull/humbaba-{STAR}.glb',1.78,1.74,(1.95,1.95),1.95,(1.72,1.78),1.70,neck_to=(0,.44,.0),curl=.42);P0,S0,W0,T0,J,Bn=[D[k] for k in 'PSWTJB'];FG=Figure(f'h{STAR}',Bn,J)
Q=D['F']['body'];F_all=np.array(tri_([[c[0] for c in q] for q in Q]));Ft=np.array(tri_([[c[1] for c in q] for q in Q]));Nall=normals(P0,F_all);cen=S0[F_all].mean(1);keep=cen[:,1]<.72;F_all,Ft=F_all[keep],Ft[keep];used=np.unique(F_all)
gy=P0[used][:,1].min();print('ground',gy,'span',np.ptp(P0[used],0).round(2))
# ---------------------------------------------------------------- the head
HC=np.array([0,.70,.085]);HS=.345;gape={1:.20,2:.36,3:.95}[STAR];sd_=head(gape);v,f=mesh(sd_,(-1.2,-1.45,-.85),(1.2,1.15,1.4),.0125,24000);hn=slope(sd_,v);m,fi,huv=unwrap(v,f);hv,hn=v[m],hn[m];hP=HC+hv*HS;print('head',len(fi))
jaw=smooth(-.36-.13*gape-hv[:,1]+.10*np.abs(hv[:,0]),-.10,.10)*smooth(hv[:,2],.0,.45)*smooth(.62-np.abs(hv[:,0]),0,.25);jaw=np.where((np.abs(hv[:,0])<.36)&(hv[:,2]>.55),smooth(-.32-.16*gape-hv[:,1],-.02,.02),jaw)
hW=np.zeros((len(hP),len(Bn)));hW[:,Bn.index('cedarJaw')]=jaw*.9;hW[:,Bn.index('head')]=1-jaw*.9;J['cedarJaw']=J['cedarJaw'].copy()
trees=[bvh(P0,F_all),bvh(hP,fi)];hao=ambient(hP,hn,fi,trees,40,.20);ao=np.ones(len(P0));ao[used]=ambient(P0[used],Nall[used],F_all,trees,36,.26)
from collections import defaultdict
def bending(P,N,F):
    nb=defaultdict(set)
    for a,b,c in F:nb[a]|={b,c};nb[b]|={a,c};nb[c]|={a,b}
    o=np.zeros(len(P))
    for i,q in nb.items():q=list(q);o[i]=-((P[q].mean(0)-P[i])@N[i])/np.linalg.norm(P[q]-P[i],axis=1).mean()
    return o
def stone(p,n,a,bd,size,tag,isface=False,q=None):      # living rock: moss, lichen and old bronze-green skin
    m1,m2,m3=nz(p,5,3),nz2(p,17,3),nz(p,60,2);
    if isface:m1,m2=m1*.55,m2*.6
    chip=np.round(nz2(p,13,2)*1.6)/1.6;chip=.7*chip+.3*nz2(p,13,2);crack=np.exp(-(nz(p+.05*np.stack([nz2(p,9)]*3,-1),7,2)/.035)**2)*smooth(m1,-.4,.6);fine=nz(p,150,2)
    h=.0045*chip+.0022*m2+.0011*m3+.0009*fine+.0010*np.abs(nz2(p,95,2))-.0050*crack
    c=np.ones(p.shape)*G_(122,122,76);c=c*(1-smooth(m1,-.6,1.2)[...,None])+G_(84,96,60)*smooth(m1,-.6,1.2)[...,None];oc=np.clip(smooth(bd*3+.45*m2+.22*chip+.16*m3+.10*fine,.05,.62),0,1)[...,None];c=c*(1-oc*.72)+G_(172,142,86)*oc*.72
    warm=smooth(-n[...,1],.05,.85)*smooth(m2+.4,-.6,1.)*(.62 if isface else .35);c=c*(1-warm[...,None])+G_(158,88,50)*warm[...,None]
    mo=smooth(n[...,1]*.9+.40*m1+.30*m2+.26*m3+.14*fine,.50+.16*isface,.86+.16*isface);c=c*(1-mo[...,None])+(G_(128,142,50)*(.72+.22*m3+.12*fine)[...,None])*mo[...,None];h+=mo*.0025*(1+.8*nz(p,240))
    li=smooth(nz2(p,42,2),1.0,1.5)*(1-mo);c=c*(1-li[...,None]*.55)+G_(178,176,138)*li[...,None]*.55
    c*=(1+.13*m3+.13*fine+.15*chip+.07*nz2(p,300))[...,None];c*=(1-.62*crack)[...,None];c*=(1-np.clip(-bd*(6 if isface else 3),0,.72 if isface else .55))[...,None]
    if isface:
        lx,ly,lz=np.abs(q[...,0]),q[...,1],q[...,2];red=np.exp(-((lx/.36)**2+((ly+.33+.16*gape)/(.10+.18*gape))**2)**2)*(lz>.5);c=c*(1-.55*red[...,None])+G_(104,46,34)*.55*red[...,None];ins=red*smooth(1.0-lz,.02,.25);c*=1-.8*ins[...,None];so=np.exp(-(((lx-.29)/.17)**2+((ly-.12)/.09)**2)**2)*(lz>.6);c*=1-.55*so[...,None]
    base=G_(116,116,78);c=base+(c-base)*[.62,.60,.62];c=c*(1-.10*smooth(n[...,1],-.2,.9)[...,None])     # the court's light is strong: keep the tones close together
    c*=(.30+.70*np.clip(a*1.15,0,1))[...,None];save(c*1.0,tag+'-c.png');save(height_normal(h,p),tag+'-n.png');r=np.clip(.80-.10*oc[...,0]+.12*mo-.05*m2,.45,1);save(np.stack([np.ones_like(r),r,0*r],-1),tag+'-s.png',256);return dict(c=tag+'-c.png',n=tag+'-n.png',s=tag+'-s.png',size=1024 if isface else 768,bumps=640)
U=np.c_[huv[:,0],huv[:,1]];R=raster(U,fi,np.c_[hP,hn,hao,bending(hP,hn,fi),hv].astype('f4'),1400);R,_=spread(R);FG.tex['face']=stone(R[...,:3],R[...,3:6],R[...,6],R[...,7],1400,f'h{STAR}-face',True,R[...,8:11]);FG.put('hide|face',hP,fi,U,hW,None,hn)
lo,hi=T0[Ft.ravel()].min(0)-.004,T0[Ft.ravel()].max(0)+.004;uv=(T0-lo)/(hi-lo);uv=np.c_[uv[:,0],1-uv[:,1]];vv=F_all.ravel();cor=np.arange(len(vv)).reshape(-1,3);bd=bending(P0,Nall,F_all);R=raster(uv[Ft.ravel()],cor,np.c_[P0[vv],Nall[vv],ao[vv],bd[vv]].astype('f4'),1536);R,_=spread(R);FG.tex['body']=stone(R[...,:3],R[...,3:6],R[...,6],R[...,7],1536,f'h{STAR}-body')
uq,inv=np.unique(np.c_[vv,Ft.ravel()],axis=0,return_inverse=True);FG.put('hide|body',P0[uq[:,0]],inv.ravel().reshape(-1,3),uv[uq[:,1]],W0[uq[:,0]],None,Nall[uq[:,0]]);print('stone painted',flush=True)
# ember eyes
n=128;g=np.stack(np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n)),-1);r=np.hypot(g[...,0],g[...,1]);e=G_(255,170,52)*(1-smooth(r,.12,.62))[...,None]+G_(196,48,10)*(smooth(r,.12,.62)*(1-smooth(r,.66,.98)))[...,None]+G_(34,8,4)*smooth(r,.66,.98)[...,None];e*=(.06+.94*smooth(np.hypot(g[...,0]*1.5,g[...,1]),.20,.32))[...,None];save(e,'ember-c.png');FG.tex['ember']=dict(c='ember-c.png',rough=.18,metal=0,size=128,lit=1)
for w in (1,-1):v_,f_=boss(1.,300,1.);v_=v_[:,[0,2,1]];z=v_[:,2];uve=v_[:,:2]*[1,-1]*.62*[.9,1.]+.5;uve[z<0]=(.98,.98);V_=v_*[.112,.060,.095]+[w*.288,.122,.885];FG.put('silk|ember',HC+V_*HS,orient(V_,f_[:,::-1]),uve,'head')
# teeth and tusks
bo=G_(255,236,186)
def tooth(a,b,c,r,W,tone=bo):P,F,Uv,N=tube(HC+bez([a,b,c],9)*HS,np.linspace(1,.10,9)**.8*r*HS,10);t=Uv[:,1:];FG.put('silk|leather',P,F,Uv,W,tone*(.55+.55*smooth(t,0,.5)),N)
ly=-.36-.32*gape
for w in (1,-1):
    k=1+.25*(STAR-1);tooth((w*.23,ly-.06,1.0),(w*.27,ly+.06,1.10),(w*.235,ly+.17*k+.04,1.06),.058,'cedarJaw');tooth((w*.09,ly-.05,1.04),(w*.095,ly+.02,1.09),(w*.09,ly+.075*k,1.06),.036,'cedarJaw')
    for x_,q_ in ((.05,.07),(.135,.10),(.22,.08)):tooth((w*x_,-.265,1.04-x_*.25),(w*x_,-.31,1.06-x_*.25),(w*x_*.98,-.29-q_*(.5+.8*gape),1.03-x_*.25),.034,'head')
save(np.ones((64,64,3))*.92+np.random.default_rng(1).normal(size=(64,64,1))*.03,'bone-c.png');FG.tex['bone']=dict(c='bone-c.png',rough=.45,metal=0,size=64)
print('face done',flush=True)
# ---------------------------------------------------------------- branches of the cedar
n=512;V_,U_=np.mgrid[0:n,0:n]/n;w1=nd.gaussian_filter(rng.normal(size=(n,n)),(60,5),mode='wrap');w1/=w1.std();bk=np.abs(np.sin((U_*9+.28*w1)*np.pi))**.6;fi_=nd.gaussian_filter(rng.normal(size=(n,n)),(9,1.2),mode='wrap');fi_/=fi_.std();gl=nd.gaussian_filter(rng.normal(size=(n,n)),24,mode='wrap');gl/=gl.std();bc=(.38+.52*bk+.10*fi_)[...,None]*G_(186,158,124)*1.25;gm=smooth(gl,.4,1.6)[...,None]*.55;bc=bc*(1-gm)+G_(128,138,66)*gm;save(bc,'bark-c.png');h=5*bk+.7*fi_;gx,gy=np.gradient(h,axis=1)*.45,np.gradient(h,axis=0)*.45;z=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),'bark-n.png');FG.tex['bark']=dict(c='bark-c.png',n='bark-n.png',rough=.85,metal=0,size=384)
twigs=[]
def branch(p,d,ln,r,depth,up=.25,curl_=0.,W='head',broken=False):
    k=max(5,int(9-2*depth));P=[np.array(p,float)];d=n_(np.array(d,float));dirs=[d];side=n_(np.cross(d,[0,1,0.1]))
    for i in range(k):d=n_(d+rng.normal(size=3)*.20+np.array([0,up,0])*.22+np.cross(side,d)*curl_*.3);P.append(P[-1]+d*ln/k);dirs.append(d)
    m_=k*2+1 if depth<2 else k+1;C=curve(P,m_);t=np.linspace(0,1,m_);Rr=r*(1-t*(.35 if broken else .80))*(1+.10*rng.normal(size=m_));Rr[0]=r*1.25;P_,F_,Uv,N_=tube(C,Rr,max(5,9-2*depth));
    if broken:P_[-(max(5,9-2*depth)+2):]+=rng.normal(size=(max(5,9-2*depth)+2,3))*r*.45;N_=normals(P_,F_)
    FG.put('silk|bark',P_,F_,Uv*[max(1,round(r*60)),ln*5],W,np.ones(3)*(.80+.20*rng.random()),N_);twigs.append((C,Rr,depth))
    if depth<2 and not broken:
        for j in range({0:4,1:2}[depth]):i=int((.35+.6*j/4)*(m_-1));s_=n_(rng.normal(size=3)*[1,.6,.8]+dirs[min(k,int(i/(m_-1)*k))]*.9+[0,.35,0]);branch(C[i],s_,ln*rng.uniform(.38,.55),Rr[i]*.62,depth+1,up*.8,rng.normal()*.8,W)
at=lambda x,y,z:HC+np.array([x,y,z])*HS
if STAR==1:
    for x,y,z,d,l in ((-.62,.72,.10,(-.8,.8,.0),.20),(-.18,.95,.15,(-.15,1,.1),.23),(.28,.95,.05,(.2,1,-.1),.25),(.66,.72,.05,(.95,.7,-.1),.21),(.45,.80,-.35,(.4,1,-.5),.20),(-.42,.82,-.35,(-.4,1,-.5),.18)):branch(at(x,y*.93,z),d,l,.034,0,broken=True)
else:
    k=1. if STAR==2 else 1.22
    for w in (1,-1):
        branch(at(w*.62,.62,.0),(w*1.,.30,.10),.52*k,.040,0,.12 if STAR==3 else .25,.6);branch(at(w*.48,.78,-.25),(w*.85,.60,-.2),.44*k,.036,0,.16 if STAR==3 else .28,-.6);branch(at(w*.20,.92,-.05),(w*.5,1,-.1),.22*k,.028,1,.2,.5)
        if STAR==3:branch(at(w*.70,.35,-.35),(w*1.,.12,-.35),.52,.038,0,.25,.4);branch(at(w*.35,.70,-.55),(w*.45,.8,-.7),.42,.034,0,.2,.2)
print('branches',len(twigs),flush=True)
# ---------------------------------------------------------------- moss and cedar needles, on cards
def greens(file,n=1024):
    r=np.random.default_rng(2);S=2;w=n//4;out=np.zeros((n,n),'f4');al=out.copy()
    for k,kind in enumerate(('moss','spray','beard','tuft')):
        im=Image.new('LA',(w*S,n*S),(110,0));d=ImageDraw.Draw(im);A=lambda c:(int(np.clip(c,20,250)),255);X=lambda x:(x+.5)*w*S;Y=lambda y:(.004+.985*y)*n*S
        if kind=='spray':     # a cedar bough: stem, side stems, bunches of needles
            st=[(.03*np.sin(5*t),t*.97) for t in np.linspace(0,1,40)]
            for i in range(3,39):
                for sg in (1,-1):
                    x0,y0=st[i];l=(.40-.25*i/40)*r.uniform(.6,1.1)*min(1,i/7);an=r.uniform(.55,.95);pts=[(x0+sg*l*u*np.sin(an+.5),y0+l*u*np.cos(an)*.42*(1+.35*u)) for u in np.linspace(0,1,7)];d.line([(X(a),Y(b)) for a,b in pts],fill=A(70),width=3)
                    for a,b in pts[1:]:
                        for _ in range(9):t=r.uniform(-1.5,1.5);e=r.uniform(.03,.065);d.line([(X(a),Y(b)),(X(a+sg*e*np.cos(t)),Y(b+e*.25*np.sin(t)+.006))],fill=A(95+110*r.random()),width=3)
            d.line([(X(a),Y(b)) for a,b in st],fill=A(60),width=7)
        else:
            for i in range({'moss':240,'beard':150,'tuft':260}[kind]):
                x=r.uniform(-.38,.38);l=r.uniform(.3,1.)*(1 if kind!='tuft' else .9);t=np.linspace(0,1,26);a=r.uniform(-.10,.10);q=x*(1-.55*t*(kind=='beard'))+a*np.sin(r.uniform(3,9)*t+r.uniform(0,6))*t+r.normal()*.05*t;c=60+150*(i/240)+r.normal()*22;d.line([(X(np.clip(u,-.49,.49)),Y(v*l)) for u,v in zip(q,t)],fill=A(c),width=int(r.uniform(2,5)))
                if kind!='tuft':
                    for j in range(3,26,2):e=r.uniform(.015,.04)*r.choice((-1,1));u,v=np.clip(q[j],-.46,.46),t[j]*l;d.line([(X(u),Y(v)),(X(u+e),Y(v+.008))],fill=A(c+20),width=2)
        a=np.asarray(im.resize((w,n),Image.LANCZOS)).astype('f4')/255;out[:,k*w:(k+1)*w]=a[...,0];al[:,k*w:(k+1)*w]=a[...,1]
    i=nd.distance_transform_edt(~(al>.5),return_distances=False,return_indices=True);c=np.where(al>.35,out,nd.gaussian_filter(out[i[0],i[1]],2));save(np.concatenate([np.stack([c]*3,-1),np.clip(al*1.25,0,1)[...,None]],-1),file+'-c.png');g=np.gradient(nd.gaussian_filter(c,1),axis=1)*3;z=1/np.sqrt(1+g*g);save(np.stack([-g*z*.5+.5,np.full_like(g,.5),z*.5+.5],-1),file+'-n.png')
greens('moss');FG.tex['moss']=dict(c='moss-c.png',n='moss-n.png',rough=.85,metal=0,mask=1,size=768,bumps=256)
gr,gd=G_(84,100,44),G_(136,136,74);tone=lambda k:(lambda m:gr*(1-m)+gd*m)(np.clip(rng.beta(1.4,2.2,k),0,1)[:,None])*1.5
def moss(P,F,N,W,mask,every,ln,wid,kind,lift=.35,grav=.8,seg=4,flow=None,gap=.010):
    p,f_,b=scatter(P,F,mask,every,seed=int(rng.integers(1e6)));nr=n_(np.einsum('ij,ijk->ik',b,N[F[f_]]));w=np.einsum('ij,ijk->ik',b,W[F[f_]]);fl=np.c_[nr[:,0]*.6,-.7*np.ones(len(p)),nr[:,2]*.6]+.4*rng.normal(size=(len(p),3)) if flow is None else flow(p,nr);a=cards(p,nr,fl,np.full(len(p),ln),np.full(len(p),wid),tone(len(p)),bvh(P,F),seed=int(rng.integers(1e6)),seg=seg,lift=lift,grav=grav,gap=gap,kind=kind);FG.put('hide|moss',a[0],a[1],a[3],w[a[5]],a[4],a[2]);print(len(p),'moss',flush=True)
lx,ly_,lz=np.abs(hv[:,0]),hv[:,1],hv[:,2];crown=smooth(ly_-.45*smooth(lz,.0,.6)-.18*(lz>.3),.35,.62)*smooth(.62-lz,-.05,.1)*(jaw<.1);side=smooth(-lz+.18,0,.2)*smooth(ly_,-.45,-.1)*(jaw<.05)
moss(hP,fi,hn,hW,np.clip(crown,0,1),.030,.085,.060,3,.5,.6,3);moss(hP,fi,hn,hW,np.clip(np.maximum(crown*.8,side),0,1),.040,.20,.070,0,.45,.9,5);moss(hP,fi,hn,hW,np.clip(np.maximum(crown*.5,side*.8),0,1),.062,.24,.085,1,.7,.8,5)
arm=W0[:,[i for i,k in enumerate(Bn) if k.startswith('arm')]].sum(1);pl=np.minimum(np.linalg.norm(P0-J['arm_L_01'],axis=1),np.linalg.norm(P0-J['arm_R_01'],axis=1));sh=smooth(pl,.20,.24)*smooth(P0[:,1],.24,.38)*smooth(Nall[:,1],-.2,.5)*(np.abs(P0[:,0])>.16)
moss(P0,F_all,Nall,W0,np.clip(sh,0,1),.036,.13,.055,0,.35,.9,4);fo=arm*smooth(Nall[:,1]*.4+np.abs(Nall[:,0])*.8+.4*nz(P0,6),.45,.9)*(P0[:,1]<.22);moss(P0,F_all,Nall,W0,np.clip(fo,0,1),.040,.10,.050,0,.25,.9,4)
bl=smooth(nz(P0,5),.3,1.1)*(P0[:,1]<-.45)*smooth(np.abs(Nall[:,2])+.3,.2,.8)*(P0[:,1]>-.78);moss(P0,F_all,Nall,W0,np.clip(bl,0,1),.045,.09,.050,0,.25,.9,4)
# needles on the boughs
if STAR>1:
    p,nr,fl,ln=[],[],[],[]
    for C,Rr,dp in twigs:
        for i in range(2 if dp else 5,len(C),{0:3,1:2,2:2}[dp]):
            for _ in range(1 if STAR==2 else 2):u=n_(rng.normal(size=3)*[1,.5,1]);p.append(C[i]);nr.append(n_(u+[0,.8,0]));fl.append(n_(u*.9+(C[i]-C[i-1])/np.linalg.norm(C[i]-C[i-1])*.8+[0,-.15,0]));ln.append(rng.uniform(.09,.17))
    k=len(p);a=cards(np.array(p),np.array(nr),np.array(fl),np.array(ln),np.full(k,.075),tone(k)*.92,None,seed=4,seg=3,lift=.1,grav=.35,kind=1);FG.put('hide|moss',a[0],a[1],a[3],'head',a[4],a[2]);print(k,'sprays')
# ---------------------------------------------------------------- what he wears
wear.begin(FG=FG,J=J,P0=P0,used=used,W0=W0,Bn=Bn,L=L);leathers();FG.tex['gold'].update(rough=.42)
FG.tex['cloth']=weave(f'h{STAR}-cloth',L['cloth'],L['trim'],G_(204,164,84),STAR,.46,seed=STAR,rows=4,ragged=.6+.4*STAR);FG.tex['cloth'].update(bumps=512);wy=-.075;hem={1:.40,2:.46,3:.52}[STAR]
legm=(W0[:,[i for i,k in enumerate(Bn) if k.startswith('leg')]].sum(1)>.4);noarm=arm+W0[:,Bn.index('hand_L')]+W0[:,Bn.index('hand_R')]<.05;fb=F_all[noarm[F_all].all(1)];waist,ce=skirt(wy,hem,[(P0+Nall*.004,fb)],P0[used][legm[used]],follow=.5)
a_=np.linspace(0,2*np.pi,72,endpoint=False);rp=lambda y,o:np.c_[ce[0]+np.sin(a_)*(waist(a_)+o),np.full(72,y),ce[2]+np.cos(a_)*(waist(a_)+o)];wear.hoop(rp(wy-.012,.030),.042,.013,'silk|leather','spine_01',G_(86,58,38));[wear.hoop(rp(wy-.012+y,.041),.005,.006,'metal|gold','spine_01',L['metal']) for y in (.033,-.033)];wear.disc(np.array([0,wy-.012,ce[2]+waist(np.zeros(1))[0]+.045]),(0,0,1),.070,8)
# the cloak: hangs from both shoulders down his back
nU,nV=80,40;us=np.linspace(-1,1,nU);P=[]
tb=bvh(P0,F_all)
top=[]
for u in us:
    x=u*.44;h_=tb.ray_cast((float(x),1.2,-.06),(0,-1,0));y=(h_[0][1] if h_[0] is not None else .3)+.012;top.append((x,y,-.06))
top=np.array(top);top[:,1]=nd.gaussian_filter1d(top[:,1],3)
back=min(P0[used][:,2].min(),hP[:,2].min())
for v in np.linspace(0,1,nV):P.append(np.c_[top[:,0]*(1+.12*v),top[:,1]-np.maximum(v*{1:.62,2:.76,3:.86}[STAR]-.16,0)+.012*np.minimum(v/.16,1),top[:,2]+(-.23*smooth(v,0,.2)-.05*np.sin(us*22)*.35*smooth(v,.1,.5)-.05*v)])
P=np.array(P).reshape(-1,3);F=np.array([q for i in range(nV-1) for j in range(nU-1) for a in [i*nU+j] for q in ((a,a+1,a+nU),(a+1,a+nU+1,a+nU))]);vc=np.repeat(np.linspace(0,1,nV),nU);uc=np.tile(np.linspace(0,1,nU),nV);P=drape(P,F,(vc<.10).astype(float),[(P0,F_all)],frames=36,thick=.010);N=normals(P,F)
sw=smooth(vc,.12,.9);xs=P[:,0];W=np.zeros((len(P),len(Bn)));ar=smooth(np.abs(xs),.26,.44)*(1-sw)*.5;W[:,Bn.index('arm_L_01')]=np.where(xs>0,ar,0);W[:,Bn.index('arm_R_01')]=np.where(xs<0,ar,0);W[:,Bn.index('spine_01')]=sw*.55;W[:,Bn.index('drape')]=sw*.25;W[:,Bn.index('spine_02')]=1-W.sum(1);ca=ambient(P,N,F,[bvh(P,F)],14,.12);FG.put('silk|cloth',P,F,np.c_[uc*.6+.2,vc],W,(.5+.5*ca)[:,None],N);print('cloak',flush=True)
# shoulder plates: enamel fields in old bronze rims
n=512;yy,xx=np.mgrid[0:n,0:n]/n;rim=np.clip(smooth(.10-np.minimum(yy,1-yy),0,.02)+smooth(.045-np.minimum(xx,1-xx),0,.01),0,1);sx=(xx*5)%1-.5;sy=(yy-.5)*1.15;r=np.hypot(sx,sy);an=np.arctan2(sy,sx);st=((r<.30*(.38+.62*np.cos(4*an)**2))|((r>.36)&(r<.385))).astype(float);gd_=np.clip(nd.gaussian_filter(np.maximum(rim,st),.8),0,1);b=nd.gaussian_filter(rng.normal(size=(n,n)),9,mode='wrap');b/=b.std();b2=nd.gaussian_filter(rng.normal(size=(n,n)),1.5,mode='wrap');b2/=b2.std();ga=smooth(b,.5,1.7)*.6;c=(L['cloth']*.95*(1+.10*b+.05*b2)[...,None])*(1-gd_[...,None])+L['metal']*(1+.06*b2)[...,None]*gd_[...,None];c=c*(1-ga[...,None]*.7)+G_(104,122,72)*ga[...,None]*.7;save(c,'plate-c.png');h=2.5*nd.gaussian_filter(gd_,1.5)+.25*b2+.5*b;gx,gy=np.gradient(h,axis=1)*.6,np.gradient(h,axis=0)*.6;z=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),'plate-n.png');save(np.stack([np.ones((n,n)),.55-.15*gd_+.3*ga,.92*gd_*(1-ga)+.12],-1),'plate-s.png');FG.tex['plate']=dict(c='plate-c.png',n='plate-n.png',s='plate-s.png',size=384,bumps=256)
for w,Q_ in ((1,'L'),(-1,'R')):
    A=J[f'arm_{Q_}_01']+np.array([w*.015,-.03,.0]);ii=used[(np.linalg.norm(P0[used]-A,axis=1)<.24)]
    for l_ in range(3 if STAR<3 else 4):
        t0,t1=-.10+l_*.42,-.10+l_*.42+.60;nT,nPh=9,33;P=[];U=[]
        for i in range(nT):
            for j in range(nPh):
                t=t0+(t1-t0)*i/(nT-1);ph=(j/(nPh-1)*2-1)*1.32;d=n_(np.array([w*np.sin(t)*np.cos(ph*.98),np.cos(t)*np.cos(ph*.55),np.sin(ph)*.95]));q=P0[ii]-A;k=(q@d)[(q@d)>.8*np.linalg.norm(q,axis=1)];rr=(k.max() if len(k) else .15);P.append((d,max(rr,.16)));U.append((j/(nPh-1),i/(nT-1)))
        rr=np.array([q[1] for q in P]).reshape(nT,nPh);rr=nd.gaussian_filter(np.maximum(rr,rr.mean()),(3,5),mode='nearest');d=np.array([q[0] for q in P]).reshape(nT,nPh,3);tt=np.linspace(0,1,nT)[:,None];rr=rr+.040-.006*l_+.034*tt**2;P=(A+d*rr[...,None]).reshape(-1,3);U=np.array(U);F=np.array([q for i in range(nT-1) for j in range(nPh-1) for a in [i*nPh+j] for q in ((a,a+1,a+nPh),(a+1,a+nPh+1,a+nPh))]);N=normals(P,F)
        if np.einsum('ij,ij->',N,d.reshape(-1,3))<0:F=F[:,::-1];N=-N
        k=min(1,l_*.30);Wp=np.zeros((len(P),len(Bn)));Wp[:,Bn.index(f'arm_{Q_}_01')]=.35+.6*k;Wp[:,Bn.index('spine_02')]=.65-.6*k;FG.put('silk|plate',P,F,U,Wp,None,N);FG.put('silk|plate',P-N*.007,F[:,::-1],U,Wp,np.ones(3)*.35,-N)
        P=P.reshape(nT,nPh,3);e=P[-1];a,b_,c_,n__=tube(np.vstack([P[0],P[-1][::-1],P[0][:1]])[nPh:2*nPh],np.full(nPh,.0085),8);FG.put('metal|gold',a,b_,c_*[1,12],Wp[:1].repeat(len(a),0),L['metal'],n__)
        if l_==0 and STAR>1:
            for j,sz in ((16,1.),(7,.7),(25,.7)):s=P[0][j]*.4+P[3][j]*.6;dd=n_(np.array([w*.55,1.,(j-16)*.05]));a,b_,c_,n__=tube(bez([s-dd*.02,s+dd*.07*sz,s+dd*.15*sz+[w*.03,0,0]],10),np.linspace(1,.08,10)**.9*.026*sz,10);FG.put('silk|leather',a,b_,c_,Wp[:1].repeat(len(a),0),bo*(.45+.6*c_[:,1:]),n__)
for s in 'LR':
    lo_,ha=f'arm_{s}_02',f'hand_{s}'
    for t,hw,th in ((.40,.010,.013),(.62,.060,.010),(.86,.010,.013)) if STAR>1 else ((.62,.045,.010),):wear.limb(lo_,ha,t,hw,th,'metal|gold' if hw<.02 else 'silk|leather',lo_,L['metal'] if hw<.02 else G_(92,64,42),off=.010)
# the string of skulls
def skull(p):
    x=np.abs(p[...,0:1]);q=np.concatenate([x,p[...,1:]],-1);d=ell(q,(0,.25,-.12),(.72,.70,.86));d=join(d,ell(q,(0,-.35,.35),(.42,.42,.36)),.2);d=join(d,ell(q,(.42,-.12,.42),(.17,.13,.2)),.12);d=join(d,cap(q,(.10,.16,.74),(.50,.14,.52),.075,.07),.10);d=cut(d,ell(q,(.30,-.03,.70),(.20,.18,.30)),.06);d=cut(d,ell(q,(0,-.27,.76),(.085,.14,.16)),.05);d=cut(d,ell(q,(.52,-.36,.32),(.13,.2,.26)),.1);d=cut(d,cap(q,(0,-.60,.72),(.34,-.58,.5),.022,.02),.03)
    for i in range(4):d=cut(d,cap(q,(.045+.09*i,-.52,.74-.03*i),(.045+.09*i,-.72,.72-.03*i),.012,.012),.02)
    return d
sv,sf=mesh(skull,(-1,-1.1,-1.2),(1,1.15,1.1),.045,1100);sn=slope(skull,sv);sa=ambient(sv,sn,sf,[bvh(sv,sf)],40,.9)
fbv=bvh(np.vstack([P0,hP*0+[9,9,9]]),F_all);R_=[];ks=61
for t in np.linspace(-1,1,ks):
    x=t*.30;y=.43-.225*(1-abs(t)**2.2)-.03;h_=fbv.ray_cast((float(x),float(y),1.0),(0,0,-1));R_.append((x,y,(h_[0][2] if h_[0] is not None else .1)+.016))
R_=np.array(R_);R_[:,2]=nd.gaussian_filter1d(R_[:,2],2);ch=hP[jaw>.5];
P_,F_,Uv,N_=tube(R_,np.full(ks,.009),8,lambda v,a:.18*np.sin(a+v*160));FG.put('silk|leather',P_,F_,Uv*[1,20],'spine_02',G_(150,122,78),N_)
for t,sz in ((0,.092),(-.30,.060),(.30,.060),(-.55,.052),(.55,.052),(-.78,.045),(.78,.045)):
    i=int((t+1)/2*(ks-1));c=R_[i]+[0,-sz*.75,sz*.35];yw=t*.7+rng.normal()*.12;Rm=axis(np.array([0,1.,0]),yw)@axis(np.array([1.,0,0]),.12)@axis(np.array([0,0,1.]),rng.normal()*.12);FG.put('silk|leather',sv*sz@Rm.T+c,sf,sv[:,:2]*.5+.5,'spine_02',G_(250,228,172)*(.22+.90*sa[:,None])*np.clip(1+.12*nz(sv+t*3,2)[:,None],.7,1.2),sn@Rm.T)
    if abs(t)>.2:
        P_,F_,Uv,N_=tube(bez([R_[i-3]+[0,-.004,.01],R_[i-3]+[0,-.03,.02],R_[i-3]+[.004,-.06,.012]],8),np.linspace(1,.1,8)*.009,8);FG.put('silk|leather',P_,F_,Uv,'spine_02',bo*.8,N_)
FG.out()
