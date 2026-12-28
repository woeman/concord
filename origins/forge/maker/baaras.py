# The Baaras Root: python baaras.py STAR. One star, a root shaped like a man; two, a man of plaited roots with a mane of leaves and the
# snapped dog rope; three, a burning tree with a face, that drags itself along on root hands while spirits fly from its light.
from grown import *
STAR=int(sys.argv[1]);QUICK=bool(os.environ.get('QUICK'));rng=np.random.default_rng(70+STAR);FG=None
def man(d):   # a two-legged skeleton, one side given
    o=[('root',None,(0,0,0)),*[(n,u,d[n]) for n,u in (('hips','root'),('spine_01','hips'),('spine_02','spine_01'),('spine_03','spine_02'),('neck_01','spine_03'),('head','neck_01'),('jaw','head'))]]
    for S,m in (('L',1),('R',-1)):
        f=lambda k:np.array(d[k])*[m,1,1]
        o+=[(f'arm_{S}_collar','spine_03',f('collar')),(f'arm_{S}_01',f'arm_{S}_collar',f('sh')),(f'arm_{S}_02',f'arm_{S}_01',f('el')),(f'arm_{S}_twist',f'arm_{S}_02',f('el')*.45+f('wr')*.55),(f'arm_{S}_03',f'arm_{S}_02',f('wr'))]
        for n in ('thumb','index','fist'):
            for k in range(3):o.append((f'{n}_{S}_{k+1}',f'arm_{S}_03' if k==0 else f'{n}_{S}_{k}',np.array(d[n][k])*[m,1,1]))
        o+=[(f'leg_{S}_01','hips',f('hp')),(f'leg_{S}_02',f'leg_{S}_01',f('kn')),(f'leg_{S}_03',f'leg_{S}_02',f('an')),(f'toe_{S}',f'leg_{S}_03',f('to'))]
    return o
if STAR==1:
    D=dict(hips=(0,.47,0),spine_01=(0,.53,0),spine_02=(0,.61,.01),spine_03=(0,.69,.015),neck_01=(0,.80,.01),head=(0,.86,.01),jaw=(0,.86,.04),collar=(.04,.77,0),sh=(.150,.765,0),el=(.285,.60,-.01),wr=(.315,.40,.10),
      thumb=[(.275,.365,.135),(.262,.33,.155),(.255,.30,.165)],index=[(.315,.325,.145),(.312,.275,.160),(.308,.235,.160)],fist=[(.345,.325,.105),(.350,.27,.115),(.345,.225,.115)],hp=(.085,.44,0),kn=(.165,.27,.045),an=(.205,.095,-.01),to=(.235,.035,.10))
elif STAR==2:
    D=dict(hips=(0,1.0,0),spine_01=(0,1.10,0),spine_02=(0,1.24,.005),spine_03=(0,1.38,.0),neck_01=(0,1.60,.0),head=(0,1.69,.035),jaw=(0,1.68,.09),collar=(.07,1.52,.02),sh=(.300,1.525,-.01),el=(.455,1.20,-.045),wr=(.520,.885,.085),
      thumb=[(.462,.85,.145),(.445,.795,.178),(.440,.74,.190)],index=[(.520,.775,.135),(.518,.69,.158),(.512,.62,.158)],fist=[(.568,.775,.080),(.578,.685,.092),(.574,.61,.090)],hp=(.135,.95,0),kn=(.205,.54,.055),an=(.235,.13,-.03),to=(.265,.045,.13))
if STAR<3:
    P=Bones(man(D));s_=.52 if STAR==1 else 1.
    if STAR==1:
        HORN=[(.030,.84,.0),(.115,.98,-.02),(.170,1.12,.0),(.215,1.235,.03)];HR=[(-.030,.84,.0),(-.125,.96,.02),(-.215,1.07,.02),(-.300,1.13,.06)]
        for S,H in (('L',HORN),('R',HR)):
            for i,p in enumerate(H[:3]):P.add(f'horn_{S}_{i+1}','head' if i==0 else f'horn_{S}_{i}',p)
        LEAF=[];
        for S,H in (('L',HORN),('R',HR)):
            C_=curve(H,21)
            for k,(u,d,L) in enumerate(((20,(.10,.055,.05),.16),(17,(-.09,.09,.04),.15),(13,(.13,.05,.05),.17),(20,(-.05,.075,-.10),.13)) if S=='L' else ((20,(-.10,.05,.03),.17),(16,(-.05,.085,.09),.16),(12,(.10,.07,.06),.14),(20,(.05,.10,-.06),.15))):
                a=C_[u];b=a+np.array(d);c=b+np.array([d[0]*.35,-.035,d[2]*.35]);n=f'leaf_{S}_{k+1}';P.add(n,f'horn_{S}_{3 if u>14 else 2}',a);P.add(n+'b',n,c);LEAF.append((n,a,b,c,L))
    else:
        for i,(x,y,z) in enumerate([(.0,1.78,-.10),(.17,1.72,-.04),(-.17,1.72,-.04)]):
            for k in range(3):P.add(f'mane_{i}_{k+1}','head' if k==0 else f'mane_{i}_{k}',(x*(1+.35*k),y-.17*k,z-.07*k))
        for k in range(3):P.add(f'rope_{k+1}','hips' if k==0 else f'rope_{k}',(-.10-.012*k,.94-.14*k,.17+.012*k))
        P.add('beard_1','jaw',(0,1.62,.155));P.add('beard_2','beard_1',(0,1.52,.165))
else:
    J=[('root',None,(0,0,0)),('hips','root',(0,.30,0)),('trunk_1','hips',(0,.70,0)),('trunk_2','trunk_1',(0,1.15,0)),('head','trunk_2',(0,1.52,.05)),('jaw','head',(0,1.44,.26)),('beard_1','jaw',(0,1.26,.40)),('beard_2','beard_1',(0,1.05,.47)),('crown','trunk_2',(0,1.86,-.02))]
    BR={}   # the great branches: name -> points, thickness
    for n,pts,r in (('a',[(0,1.86,-.02),(.10,2.25,-.02),(.02,2.65,.02),(.10,3.02,.0)],.15),('b',[(.08,1.86,-.02),(.42,2.12,.05),(.78,2.36,.10),(1.10,2.48,.12)],.125),('c',[(-.08,1.86,-.02),(-.42,2.16,.06),(-.76,2.44,.08),(-1.08,2.50,.14)],.13),
      ('d',[(.06,1.90,-.06),(.32,2.36,-.16),(.54,2.76,-.22),(.60,3.0,-.22)],.11),('e',[(-.06,1.90,-.06),(-.32,2.40,-.10),(-.50,2.82,-.14),(-.52,3.02,-.10)],.11),('f',[(.0,1.86,-.12),(.05,2.16,-.46),(-.06,2.42,-.78),(-.05,2.56,-1.0)],.11)):
        BR[n]=(pts,r);J+=[(f'branch_{n}_1','crown',pts[1]),(f'branch_{n}_2',f'branch_{n}_1',pts[2])]
    for S,m in (('L',1),('R',-1)):
        q=lambda x,y,z:(m*x,y,z);J+=[(f'arm_{S}_01','hips',q(.36,.60,.26)),(f'arm_{S}_02',f'arm_{S}_01',q(.72,.66,.55)),(f'arm_{S}_03',f'arm_{S}_02',q(.70,.32,.98))]
        for k,(a,b,c) in enumerate((((.52,.24,1.07),(.42,.17,1.20),(.37,.03,1.30)),((.61,.27,1.15),(.56,.22,1.33),(.545,.03,1.45)),((.71,.28,1.17),(.72,.23,1.37),(.735,.03,1.50)),((.81,.26,1.13),(.87,.20,1.30),(.91,.03,1.41)),((.88,.22,1.02),(1.0,.15,1.12),(1.07,.03,1.18)))):J+=[(f'claw_{S}_{k}_1',f'arm_{S}_03',q(*a)),(f'claw_{S}_{k}_2',f'claw_{S}_{k}_1',q(*b))];globals().setdefault('TIP',{})[S,k]=np.array(q(*c))
    RT=[]
    for k,(a,L) in enumerate(((62,1.05),(95,1.22),(128,1.12),(160,1.0),(200,1.0),(232,1.12),(265,1.22),(298,1.05))):a=np.radians(a);d=np.array([np.sin(a),0,np.cos(a)]);RT.append((d,L));J+=[(f'root_{k}_1','hips',d*.46+[0,.20,0]),(f'root_{k}_2',f'root_{k}_1',d*(.46+(L-.46)*.45)+[0,.09,0])]
    SP=[(35,1.02,1.45),(128,.98,1.80),(218,1.05,1.30),(318,1.00,1.72)]
    for k,(a,r,y) in enumerate(SP):J+=[(f'orbit_{k}','root',(0,y,0)),(f'spirit_{k}',f'orbit_{k}',(np.sin(np.radians(a))*r,y,np.cos(np.radians(a))*r))]
    P=Bones(J);s_=1.35
FG=Figure(f'b{STAR}',P.B,P.J);tag=FG.tag
# ------------------------------------------------------------------ the stuff he is made of
EMB=np.array([1.,.36,.05]);HOT=np.array([1.,.74,.26]);GLOW={1:.40,2:.80,3:1.}[STAR]
def bark():   # one turn of a root across, .35 m down. The side that faces the body is lit by the fire inside
    n=1024;u=(np.arange(n)+.5)/n;X,Y=np.meshgrid(u,u);fib=rnoise(n,15,1.6,1)*.6+rnoise(n,38,3,2)*.4;big=rnoise(n,6,1.3,3);ring=rnoise(n,1.6,9,4)*smooth(rnoise(n,2,2,6),-.6,1.);knot=rnoise(n,4,4,5);h=.0017*fib+.0034*np.abs(big)**.8*np.sign(big)*.6+.0016*np.clip(ring,-1.6,1.2)+.0012*knot
    split=np.exp(-(np.abs(big+.35*fib)/.14)**2)*smooth(knot,-.4,.9);h-=.0040*split
    t=np.clip(.50+.17*fib+.22*big+.09*ring,0,1)[...,None];a,b,c={1:(G_(48,33,24),G_(128,92,62),G_(196,158,116)),2:(G_(54,28,16),G_(148,88,50),G_(222,166,108)),3:(G_(46,23,14),G_(124,68,38),G_(192,130,80))}[STAR];col=np.where(t<.5,a+(b-a)*t*2,b+(c-b)*(t*2-1));col=col*(1-.55*split[...,None])
    un=smooth(-np.sin(2*np.pi*X)+.22*big+.16*fib,-.22 if STAR>1 else .35,.95);e=np.clip(un*1.05+split*(.75 if STAR>1 else .0)*smooth(rnoise(n,3,3,8),-.2,.8),0,1)*GLOW;col=col*(1-.45*un[...,None])+np.array([.80,.30,.07])*(.45*un*min(1,GLOW*1.3))[...,None]
    col=col*{1:.95,2:.74,3:.74}[STAR];e=np.clip(e*{1:1.,2:1.75,3:1.55}[STAR],0,1);save(np.clip(col,0,1),tag+'-bark-c.png');save(tile_normal(h,.16*s_,.35*s_),tag+'-bark-n.png');save(np.stack([e*(.95),e*(.20+.34*e),e*(.02+.13*e)],-1)*e[...,None]**.35,tag+'-bark-e.png');FG.tex['bark']=dict(c=tag+'-bark-c.png',n=tag+'-bark-n.png',e=tag+'-bark-e.png',rough=.86,metal=0,size=1024,bumps=768,bump=1.1,q=86)
def coals():
    n=512;a=rnoise(n,9,3,11);b=rnoise(n,24,7,12);t=smooth(a+.35*b,-1.2,2.6)[...,None];e=(EMB*.62*(1-t)+HOT*.95*t)*(.40+.60*t)*GLOW;save(e,tag+'-coal-e.png',256);save(np.clip(np.array([.23,.07,.03])*(1-t)+np.array([.62,.22,.05])*t,0,1),tag+'-coal-c.png');FG.tex['coal']=dict(c=tag+'-coal-c.png',e=tag+'-coal-e.png',rough=.9,metal=0,size=256)
def leaves():   # four leaves on one sheet, stalk at the bottom
    from PIL import ImageDraw as ID
    n=1024;S=512;out=np.zeros((n,n,4));em=np.zeros((n,n,3));r=np.random.default_rng(9);nz1=rnoise(S,5,5,21);nz2=rnoise(S,22,22,22);y,x=np.mgrid[0:S,0:S]/S;v=1-y;u=x-.5
    PAL={1:[(84,72,30),(116,86,38),(94,58,30),(122,78,40)],2:[(158,26,10),(204,66,12),(126,16,10),(222,104,20)],3:[(170,24,8),(222,78,10),(134,16,8),(240,128,24)]}[STAR]
    for k in range(4):
        t=np.clip((v-.06)/.90,0,1);w=.40*np.sin(np.pi*t**.82)**.8*(1-.25*t)
        if STAR==3 or k%2:lob=.5+.5*np.cos((t-.55*np.abs(u)/(w+1e-3)*.25)*2*np.pi*(4.2+.5*k));w=w*(.50+.55*lob**.7)
        else:w=w*(1+.05*np.abs(np.modf(t*17)[0])*2-.04)
        w=w+.012*nz1*(t<.95);inside=(np.abs(u)<w)&(v>.06)&(v<.965);stem=(np.abs(u+.01*np.sin(v*9))<.011)&(v<.2);A=(inside|stem)
        mid=np.exp(-(np.abs(u)/.012)**2);vein=np.zeros_like(u);q=np.modf(np.abs((t-np.abs(u)*.75)*9))[0];vein=np.exp(-((q-.5)/.085)**2)*inside;c=np.array(PAL[k])/255.;c2=np.array(PAL[(k+1)%4])/255.;m=smooth(nz1+1.3*(np.abs(u)/(w+.01))-.7,-.4,1.2)[...,None];col=(c*(1-m)+c2*m)*(1+.10*nz2[...,None])*(1-.0*mid[...,None]);col=col*(1+.40*np.maximum(mid,vein*.45)[...,None]);edge=smooth(np.abs(u)/(w+1e-3),.80,1.)[...,None]
        col=col*(1-(.35 if STAR==1 else .0)*edge)*{1:.85,2:.8,3:.8}[STAR];e=np.zeros_like(col)
        if STAR>1:g=np.clip(.16+.9*np.maximum(mid,vein*.75)*smooth(1-t,.0,.9)+.55*edge[...,0]*smooth(nz1,-.2,1.)*(STAR==3)+.35*smooth(nz1,.2,1.6),0,1)*{2:.85,3:1.25}[STAR];e=np.stack([g,g*(.16+.42*g),g*g*.16],-1)
        a,b=(k//2)*S,(k%2)*S;i=nd.distance_transform_edt(~A,return_distances=False,return_indices=True);out[a:a+S,b:b+S,:3]=col[i[0],i[1]];out[a:a+S,b:b+S,3]=A;em[a:a+S,b:b+S]=e[i[0],i[1]]
    save(np.clip(out,0,1),tag+'-leaf-c.png');save(em,tag+'-leaf-e.png');FG.tex['leaf']=dict(c=tag+'-leaf-c.png',rough=.97,metal=0,size=512,mask=True,two=False,cut=.45,**(dict(e=tag+'-leaf-e.png') if STAR>1 else dict(lift=.10)))
bark();coals();leaves();FG.tex['earth']=dict(rough=1.,metal=0);now('stuffs')
N1,N2,N3=Noise(31),Noise(32),Noise(33)
def tone(c,k=1.,var=.13):   # a colour for every root, darker and earthier low down
    n=len(c);y=c[:,0,1] if c.ndim==3 else c[:,1];b=np.clip(1+var*rng.normal(size=(n,1)),.62,1.3)*k;low=smooth(-y,-.30*s_,.0)[:,None];return b*(1-low*np.array([.18,.22,.24]))*np.array([1.,1.,1.])*(1+.06*rng.normal(size=(n,1))*np.array([1,.2,-1.]))
def lay(C,M,R,W,mat='bark',sides=6,flat=.85,ton=None,k=.10,long=.35):
    """puts a set of roots on him; W: weights for each middle point"""
    V,F,U,N=cords(C,M,R,sides,flat,k);n,m=C.shape[:2];s1=sides+1;ton=tone(C) if ton is None else ton;t=np.linspace(0,1,m);dim=(.62+.38*smooth(t,0,.12))[None,:,None];U=U*[1,1/(long*s_)]+np.repeat(rng.random((n,1))*[[0,1.]],m*s1,0);FG.put('hide|'+mat,V,F,U,np.repeat(W.reshape(n*m,-1),s1,0),np.repeat((np.broadcast_to(ton[:,None],(n,m,3))*dim).reshape(-1,3),s1,0),N)
def leaf(p,d,up,L,w,W,k=0,droop=.5,curl=.3,ton=1.,rows=3,fold=.22,W2=None):
    """one leaf from p along d, its face toward up: two strips either side of the rib"""
    d=n_(d);pts=[np.array(p,float)];dd=d.copy();up=n_(up-d*(up@d));ups=[up]
    for i in range(rows):dd=n_(dd+np.array([0,-1,0])*droop/rows-up*curl/rows);pts.append(pts[-1]+dd*L/rows);up=n_(ups[-1]-dd*(ups[-1]@dd));ups.append(up)
    pts=np.array(pts);T=n_(np.gradient(pts,axis=0));V=[];U=[];N=[];a,b=(k%2)*.5,(k//2)*.5
    for i in range(rows+1):
        lat=np.cross(ups[i],T[i]);v=i/rows
        for j in (-1,0,1):V.append(pts[i]+lat*j*w*.5+ups[i]*abs(j)*fold*w*.5);U.append((a+.25+j*.235,b+.5-(.008+v*.484)));N.append(n_(ups[i]-lat*j*fold*1.2))
    F=np.array([q for i in range(rows) for j in (0,1) for q in ((i*3+j,i*3+j+3,i*3+j+1),(i*3+j+1,i*3+j+3,i*3+j+4))]);w_=np.atleast_2d(W);w_=np.repeat(w_,len(V),0) if W2 is None else np.vstack([w_[0]*(1-smooth(i/rows,.0,.8))+W2[0]*smooth(i/rows,.0,.8) for i in range(rows+1) for _ in range(3)]);N=np.array(N);n=len(V);FG.put('hide|leaf',np.vstack([V,V]),np.vstack([F,F[:,::-1]+n]),np.vstack([U,U]),np.vstack([w_,w_]),np.ones(3)*ton,np.vstack([N,-N]))      # both sides, each facing its own way: Agora rims high stars in gold wherever a surface turns from the eye
def core(sdf,lo,hi,W,mat,step,faces,dark=1.):v,f=mesh(sdf,lo,hi,step,faces);FG.put('hide|'+mat,v,f,np.c_[v[:,0]+v[:,2],v[:,1]]*2.2/s_,W(v),np.ones(3)*dark);return v,f
def plait(name,sdf,box,keep,axis,big,fine,seed,coal=True,rad={},ends={},step=.012,faces=2000,L=(.40,.62),R=(.020,.034),fuzz=0,dark=1.,turn=.5,rows=11,k=1.,span=(-.06,1.05),reach=.35,wander=.35):
    """a limb: a glowing heart, thick roots wound over it, finer ones over those, and hairs that stand off it"""
    fw=lambda V:P.follow(V,keep,rad,ends);sh=lambda p:sdf(p)+f4((.012 if coal else .004)*s_);v,f=core(sh,*box,fw,'coal' if coal else 'bark',step*s_,faces,dark if coal else .52)
    for n,l,r,sd,free,sides,rw,snk,tn in ((big,L,R,seed,0.,7,rows,.30,turn),(fine,(L[0]*.6,L[1]*.8),(R[0]*.36,R[1]*.40),seed+50,0.,5,rows-1,2.1,turn*2.2),(fuzz,(L[0]*.35,L[1]*.5),(R[0]*.20,R[0]*.30),seed+90,.6,3,7,1.6,turn*2)):
        if n:C,M,Rr=wind(sdf,axis,n,l,(r[0]*s_,r[1]*s_),rw,sd,tn,snk,wander,free=free,wild=.12*s_,span=span,reach=reach*s_,freq=4.5/s_);lay(C,M,Rr,fw(C.reshape(-1,3)),sides=sides,k=.12 if sides>5 else 0.,flat=.9,ton=tone(C,k*(1.12 if sides<7 else 1.)))
    return v,f
def finger(pts,r,W,claw=True,n=9,seed=0):   # a jointed root that ends in a point
    C=curve(pts,n+3)[None];t=np.linspace(0,1,n+3);R=(r*(1-.42*t)*(1+.13*np.cos(t*np.pi*6)))*np.where(t>.86,np.sqrt(np.clip((1-t)/.14,0,1))*.9+.06,1);M=np.tile(np.array([[[0,1.,.25]]]),(1,n+3,1));T=n_(np.gradient(C[0],axis=0));M=np.array([[n_(np.cross(np.cross(q,[0,.9,.45]),q)) for q in T]]);lay(C,M,R[None],W(C[0]),sides=8,flat=.95,k=.07,ton=np.ones((1,3))*rng.uniform(.95,1.15),long=.30)
hand=lambda S:[f'arm_{S}_03']+[f'{n}_{S}_{k}' for n in ('thumb','index','fist') for k in (1,2,3)]
def fingers(S,m,z=1.):
    J=P.J
    for n,offs in (('thumb',(0,)),('index',(0,)),('fist',(-.030,.004,.036))):
        for o in offs:
            b=[J[f'{n}_{S}_{k}'].copy() for k in (1,2,3)];out=np.array([m*.62,0,-.80])*o*s_*1.9;w=J[f'arm_{S}_03'];curl_=np.array([0,-.018,.030])*s_;pts=[w*.72+b[0]*.28+out*.35]+[q+out*(1+.25*h)+curl_*h for h,q in enumerate(b)];tip=pts[-1]+(pts[-1]-pts[-2])*(2.1 if o!=.036 else 1.5)+np.array([0,-.020,-.020])*s_;ks=[f'arm_{S}_03']+[f'{n}_{S}_{k}' for k in (1,2,3)]
            finger(pts+[tip],(.0265 if n!='thumb' else .030)*s_*z,lambda V:P.follow(V-out*np.clip(np.linalg.norm(V-w,axis=1)/np.linalg.norm(b[0]-w),0,1)[:,None],ks,ends={f'{n}_{S}_3':tip-out}))
def foot(S,m,an,n,R,L,seed):
    r=np.random.default_rng(seed)
    for i in range(n):
        a=np.radians(-128+256*(i+.5)/n+r.uniform(-9,9));fr=1.18 if abs(a)<1.0 else .9;d=np.array([np.sin(a)*m+m*.18,0,np.cos(a)*1.05]);l=L*fr*r.uniform(.85,1.12);s0=an+np.array([0,.10*s_,0]);side=np.array([d[2],0,-d[0]])*r.uniform(-.12,.12)*l
        pts=[s0+d*.01,an+d*l*.34+[0,.035*s_,0]+side*.4,an*[1,0,1]+d*l*.70+[0,R*.62,0]+side,an*[1,0,1]+d*l*1.05+[0,R*.10,0]+side*.4];front=np.clip(d[2],0,1);finger(pts,R*r.uniform(.85,1.15),lambda V:P.follow(V,[f'leg_{S}_03',f'toe_{S}'],ends={f'toe_{S}':P.J[f'toe_{S}']+[0,0,.16*s_]}) if front>.3 else P.one(f'leg_{S}_03',len(V)),n=9)
# ------------------------------------------------------------------ a face: MakeHuman's (public domain), turned to old wood
def visage(place,scale,W,mods,name,lo_y,n=1024,blendz=None,eye=None,pale=1.):
    """place: where the middle of his eyes goes. Returns the eye places. lo_y: how much neck to keep"""
    from person import Person
    from body import man as mk
    from gear import Surface
    Q=Person(mk(age=.9,weight=.0,face=mods));V=Q.S.copy();E=V[np.unique([c[0] for q in Q.F['helper-l-eye'] for c in q])];ec=(E.max(0)+E.min(0))/2;er=(E.max(0)-E.min(0)).max()/2;o=np.array([0,ec[1],ec[2]]);F=np.array(tris_([[c[0] for c in q] for q in Q.F['body']]));V=(V-o)*scale
    keep=(V[F][:,:,1].min(1)>lo_y)&(np.abs(V[F][:,:,0]).max(1)<.115*scale)
    if blendz is not None:keep&=V[F][:,:,2].min(1)>blendz
    F=F[keep];u=np.unique(F);k=np.zeros(len(V),int);k[u]=range(len(u));V=V[u];F=k[F];S_=Surface(V,F,np.zeros((len(V),1))).finer(1,.35);V,F=S_.V,S_.F;N=normals(V,F);X=V/scale
    # wood: long furrows that follow the face, and it is all a little gaunter
    def fur(p,g):
        x=p/scale;w=.007*N1(x*[1,.6,1],15)+.003*N2(x,40);a=np.abs(x[:,0]);br=np.exp(-((x[:,1]-.035)/.030)**2);ck=np.exp(-((x[:,1]+.045)/.04)**2);s=a*(1+.0*br)+w*.6+.30*x[:,1]*np.sign(1)*(.25*br-.35*ck);h=np.sin(s*760+1.0*N3(x*[1,.5,1],12))*.35+.35*np.sin(s*1700+2*N2(x*[1,.4,1],18))+.5*N3(x*[1,.10,1],110);wr=np.exp(-((x[:,1]-.040+.22*a+w)/.0022)**2)+np.exp(-((x[:,1]-.053+.16*a+w)/.0020)**2)+1.8*np.exp(-((a-.007-.10*np.maximum(x[:,1]-.01,0)+.3*w)/.0020)**2)*smooth(x[:,1],.004,.014)*smooth(.046-x[:,1],0,.012);wr=.55*wr*smooth(.046-a,0,.014)*(x[:,2]>-.03)*(.55+.45*np.clip(N1(x,45),-1,1));return h,wr
    h,wr=fur(V,N);V=V+N*((.0016*h-.0030*wr-.0024*np.clip(N3(X,24),0,2))*scale)[:,None]
    import fast_simplification as fs;V,F=fs.simplify(V.astype(f4),F.astype(np.int32),target_count=9000,agg=3);V=V.astype(float);F=F.astype(int);N=normals(V,F)
    def col(p,nr):
        h,wr=fur(p,nr);x=p/scale;f=N1(x,60)*.4+N2(x*[1,.22,1],150)*.6;t=np.clip(.42+.12*h+.12*f-.5*wr-.20*smooth(np.abs(x[:,0]),.045,.08)-.15*smooth(x[:,1],.04,.09),0,1)[:,None];a,b,c=G_(66,40,26),G_(164,118,80),G_(226,184,138);c_=np.where(t<.5,a+(b-a)*t*2,b+(c-b)*(t*2-1))*pale;ex=np.hypot(np.abs(x[:,0])-ec[0],(x[:,1])*1.2);so=np.exp(-(np.maximum(ex-.013,0)/.012)**2)*(x[:,2]>-.03);lip=np.exp(-((x[:,1]+.0705+.004*np.cos(np.abs(x[:,0])*90))/.0035)**2)*smooth(.030-np.abs(x[:,0]),0,.006)*(x[:,2]>.0)
        c_=c_*(1-.62*so[:,None])*(1-.55*lip[:,None]);glo=np.clip(.9*np.exp(-(np.maximum(ex-.010,0)/.0075)**2)*(x[:,2]>-.03)+.8*wr*smooth(N1(x,25),-.3,.8)*(STAR>2)+smooth(np.abs(x[:,0]),.060,.085)*smooth(-h,.0,.9)*.7,0,1)*GLOW;c_=c_+np.array([.5,.17,.03])*glo[:,None]*.6
        return np.clip(c_,0,1),(.0011*h+.0009*f-.0035*wr)*scale,np.stack([glo,glo*(.2+.3*glo),glo*glo*.1],-1),None
    V=V+place;bake(FG,name,V,F,W(V),lambda p,g:col(p-place,g),n,N=N,rough=.82,size=640,bumps=576)
    FG.tex['eye']=dict(rough=.25,metal=0,glow=[1.,.50,.12] if STAR==3 else [1.,.38,.08])
    for m in (1,-1):v,f=boss(er*scale*.97,120,1.);c=np.array([m*ec[0]*scale,0,0])+place;z=v[:,2]/(er*scale);d=np.hypot(v[:,0],v[:,1])/(er*scale);FG.put('silk|eye',v+c,f,None,W(v+c),np.where((d<.5)[:,None],G_(255,196,96),G_(224,84,16)))
    # bark runs up from between his brows and over the top of his head
    t_=bvh(V,F);c0=place+np.array([0,.018,-.075])*scale;r=np.random.default_rng(8);n=27
    for i in range(n):
        u=(i-(n-1)/2)/((n-1)/2);C=[];M=[]
        for t in np.linspace(0,1,9):
            e_=np.radians(24+8*abs(u)+84*t+r.normal()*2);a_=np.radians(u*(16+68*t**.7)+4*np.sin(t*5+i));d=np.array([np.sin(a_)*np.cos(e_),np.sin(e_),np.cos(a_)*np.cos(e_)]);q=t_.ray_cast(tuple(c0+d*.4*scale),tuple(-d),.4*scale)[0];q=np.array(q) if q is not None else c0+d*.11*scale;C.append(q+d*.0022*scale);M.append(d)
        lay(np.array(C)[None],np.array(M)[None],(r.uniform(.0070,.0115)*scale*np.array([.30,.75,1,1.05,1,1.05,1,.9,.6]))[None],W(np.array(C)),sides=6,ton=np.ones((1,3))*r.uniform(.8,1.12))
    return V,F
tris_=lambda q:[(f[0],f[i],f[i+1]) for f in q for i in range(1,len(f)-1)]
STERN={'nose/nose-hump-incr':.7,'nose/nose-scale-vert-incr':.6,'nose/nose-scale-depth-incr':.5,'nose/nose-point-down':.4,'eyebrows/eyebrows-trans-down':.75,'eyebrows/eyebrows-trans-forward':1.,'eyebrows/eyebrows-angle-down':.9,'cheek/*-cheek-bones-incr':1.,'cheek/*-cheek-inner-decr':.9,'cheek/*-cheek-volume-decr':1.,'head/head-age-incr':.9,'head/head-rectangular':.4,'eyes/*-eye-bag-incr':.7,'eyes/*-eye-push1-in':.7,'eyes/*-eye-eyefold-down':.5,'mouth/mouth-laugh-lines-in':1.,'mouth/mouth-angles-down':.7,'chin/chin-prominent-incr':.5}
exec(open(os.path.join(HERE,f'baaras_{STAR}.py')).read())
now('grown');json.dump({k:sum(len(q[1]) for q in v) for k,v in FG.p.items()},sys.stdout);print()
if not QUICK:settle(FG,skip=('coal','eye','ghost'),cards=('leaf',),far=.16*s_)
done(FG,P)
