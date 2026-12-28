# A winged sphinx to carve, seated or standing: a lion's body, a person's face under a tall crown and a cloth with two lappets, and wings of
# separate feathers. The face is read off MakeHuman's public domain head as a distance field, so it is a real face and still joins softly to the rest.
#   HEAD        that field, in metres, about the middle of the eyes        seated(p) standing(p)  solids, z forward, y up
#   crowned(kind)(p)   head, cloth and crown in one      plumage(...)  a wing from two curves: its leading edge, and where the tips of its feathers come
#   SEAT        joints for a seated one (Seat moves them: cherub_moves.py)     standing uses beast.py's joints
import bpy,beast
from beast import *
from person import Person
from body import man
def _head():      # signed distance to a person's head, on a grid; the mouth and the hollows inside are filled
    f=os.path.join(HERE,'/tmp/sphinx-head.npz')
    if os.path.exists(f):d=np.load(f);return d['v'],d['lo'],float(d['s'])
    face={'nose/nose-width1-incr':.15,'mouth/mouth-scale-horiz-incr':.25,'chin/chin-width-incr':.25,'cheek/*-cheek-volume-incr':.35,'head/head-oval':.6,'eyes/*-eye-scale-incr':.75,'nose/nose-scale-vert-decr':.2,'eyes/*-eye-height2-incr':.3,'mouth/mouth-angles-up':.55}
    m=man(.0,.30,(.75,.25,0),face);w=man(.0,.30,(.75,.25,0));V=None
    for n in list(m):
        if '-male-' in n:m[n]*=.45;m[n.replace('-male-','-female-')]=m[n]/.45*.55
    P=Person(m);T=np.array(tris([[c[0] for c in q] for q in P.F['body']]));V=P.V;ey=[V[np.unique([c[0] for q in P.F[f'helper-{s}-eye'] for c in q])] for s in 'lr'];c=(ey[0].mean(0)+ey[1].mean(0))/2;V=V-c;ey=[e-c for e in ey];T=T[(V[T][:,:,1].min(1)>-.24)&(np.abs(V[T][:,:,0]).max(1)<.16)]
    from gear import Surface
    u=np.unique(T);k=np.zeros(len(V),int);k[u]=range(len(u));S=Surface(V[u],k[T],np.zeros((len(u),1))).finer(2,.3);t=bvh(S.V,S.F);s=.0026;K_=cKDTree(S.V);n_v=S.N.copy();lo=np.array([0,-.20,-.17]);n=np.ceil((np.array([.12,.17,.13])-lo)/s).astype(int);g=np.stack(np.meshgrid(*[lo[i]+s*np.arange(n[i]) for i in range(3)],indexing='ij'),-1);o=np.empty(n)
    for i in np.ndindex(*n):
        o[i]=t.find_nearest(tuple(g[i]))[3]
    kk=K_.query(g.reshape(-1,3),6,workers=4)[1];sg=np.einsum('ijk,ijk->ij',g.reshape(-1,1,3)-S.V[kk],n_v[kk]).sum(1).reshape(n);o=np.where(sg>0,o,-o)
    fill=nd.binary_fill_holes(np.pad(o<0,((3,0),(3,0),(3,0)),constant_values=True))[3:,3:,3:]&(np.abs(g[...,0])<.075)&(g[...,1]<.09)&(g[...,1]>-.16);o=np.where(fill&(o>0),-np.minimum(o,.004),o)
    e=ey[0];ec=(e.max(0)+e.min(0))/2*[np.sign(e.mean(0)[0]),1,1];o=np.minimum(o,np.linalg.norm(g-ec,axis=-1)-(e[:,0].max()-e[:,0].min())/2*1.02);np.savez(f,v=o,lo=lo,s=s,eye=ec);return o,lo,s
_V,_L,_S=_head();EYE=np.load('/tmp/sphinx-head.npz')['eye']
def HEAD(p):q=np.asarray(p,float).copy();q[...,0]=np.abs(q[...,0]);i=(q-_L)/_S;m=np.array(_V.shape)-1;j=np.clip(i,0,m);d=nd.map_coordinates(_V,j.reshape(-1,3).T,order=1).reshape(q.shape[:-1]);return (d+np.linalg.norm((i-j)*_S,axis=-1)).astype(f4)
def flatband(p,pts,w,t,side):      # a strip through points: w to each side, t thick; side: which way its width runs
    C=curve(pts,60);T=n_(np.gradient(C,axis=0));k=cKDTree(C);d,i=k.query(p.reshape(-1,3),workers=4);v=p.reshape(-1,3)-C[i];s=np.array(side,float);s=n_(s-T[i]*(T[i]@s)[:,None]);n=np.cross(s,T[i]);a=np.abs((v*s).sum(1))-np.interp(i,[0,59],w if np.ndim(w) else [w,w]);b=np.abs((v*n).sum(1))-t;e=(v*T[i]).sum(1);e=np.where((i==0)|(i==59),np.abs(e),0)-.0;q=np.stack([a,b,e],1);r=.004
    return (np.linalg.norm(np.maximum(q+[r,r,0],0),axis=1)+np.minimum(np.maximum(q[:,0],q[:,1])+r,0)-r).reshape(p.shape[:-1]).astype(f4)
def flap(p,under,y0,y1,xc,w,t,fade=.10,folds=2.,deep=.0040):      # the two ends of his headcloth, laid over what is under them (a distance field), so they follow his neck and rest on his breast: t thick, thinning to round edges, in shallow pleats
    """y0, y1: where it comes out from the rest of the cloth and where it ends; xc, w: how far out its middle is, and half its width, at both"""
    x=np.abs(p[...,0]);y=p[...,1];k=np.clip((y0-y)/(y0-y1),0,1.1);c=np.interp(k,[0,1],xc);h=np.interp(k,[0,.55,1],[w[0],(w[0]+w[1])*.47,w[1]]);u=(x-c)/h;e=np.clip((y1+.045-y-.010*(1-u*u))/.045,0,2);r=(np.abs(u)**4+e**4)**(1/4);far=np.maximum((r-1)*.04,y-y0-.02);o=np.maximum(far,.01)+.02;near_=(far<.012)&(p[...,2]>-.02)
    if near_.any():
        q=p[near_];b=under(q[None])[0];rr=np.clip(r[near_],0,1);th=t*np.sqrt(np.clip(1-rr**4,0,1))*smooth(y0-y[near_],-.01,fade)+deep*np.cos(u[near_]*np.pi*folds)*(1-rr**2)*smooth(y0-y[near_],.02,fade+.05);o[near_]=np.maximum(np.maximum(b-th,far[near_]),-b-.016)
    return o.astype(f4)
def eyes_(q,d):      # his eyes cut as a sculptor cuts them: long almonds, a rim above and below, a clean brow
    a=fold(np.asarray(q,float));d=cut(d,ell(a,(.0305,.001,.022),(.0205,.0078,.0150)),.0016);d=np.minimum(d,ell(a,(.0305,-.0010,.0010),(.0190,.0105,.0128)));d=join(d,path(a,[(.0105,-.0020,.0172),(.0190,.0040,.0180),(.0300,.0062,.0178),(.0415,.0040,.0128),(.0530,-.0022,.0040)],[.0016,.0036,.0043,.0036,.0016]),.0016);d=join(d,path(a,[(.0115,-.0015,.0175),(.0200,-.0066,.0160),(.0310,-.0082,.0150),(.0425,-.0058,.0106),(.0515,-.0010,.0050)],[.0012,.0017,.0019,.0017,.0012]),.0012)
    return join(d,path(a,[(.0115,.0215,.0245),(.0270,.0275,.0250),(.0400,.0250,.0180),(.0520,.0155,.0070)],[.0020,.0028,.0026,.0016]),.004)
crownback=lambda y:-.066-.20*np.clip(y-.04,0,1)      # the crown leans back as it rises
walltop=lambda q:q[...,1]-.120+.30*(q[...,2]-crownback(q[...,1]))      # the top of the flaring wall, higher behind: nought along its edge
def pleats(q):      # the folds of the cloth, falling from under the band and spreading to the shoulders: -1 in the hollow, 1 on the ridge
    q=np.asarray(q,float);t=np.arctan2(q[...,0],-(q[...,2]+.045));return np.cos(t*13.)*smooth(.030-q[...,1],0,.03)*smooth(np.abs(t)*-1.+1.95,0,.25)
class Crowned:
    """Head, cloth, lappets and crown as one solid. at: where the middle of the eyes stands, k: how many times life size, kind: 'white' the tall bulb, 'double' the bulb inside a flaring wall"""
    def __init__(s,at,k,kind,lap,nod=0.):s.at=np.array(at,float);s.k=k;s.kind=kind;s.lap=lap
    def loc(s,p):return (np.asarray(p,float)-s.at)/s.k
    def out(s,q):return np.asarray(q,float)*s.k+s.at
    def window(s,q):      # below nought where the face shows
        x,y,z=np.abs(q[...,0]),q[...,1],q[...,2];return np.maximum(np.maximum(np.sqrt((x/.0675)**2+(np.minimum(y+.02,0)/.125)**2)*.0675-.0675,y-.040),-.022-z)
    def crown(s,q):
        q=fold(np.asarray(q,float));y=q[...,1];zc=crownback(y)
        def lathe(ys,rs,ez):r=np.interp(y,ys,rs);v=np.hypot(q[...,0],(q[...,2]-zc)/ez);return np.maximum((v-r)*.86,np.maximum(ys[0]-y,y-ys[-1]))
        c_=curve([(.030,.0770,0),(.062,.0815,0),(.096,.0785,0),(.128,.0685,0),(.158,.0545,0),(.182,.0400,0),(.199,.0300,0),(.212,.0262,0),(.223,.0240,0),(.232,.0165,0),(.236,.0005,0)],80)
        if s.kind=='white':return lathe(c_[:,0],c_[:,1],1.20)
        b=c_.copy();b[:,0]=.088+(b[:,0]-.030)*.80;b[:,1]*=.93;d=lathe(b[:,0],b[:,1],1.16);w=lathe(np.array([.030,.06,.10,.175]),np.array([.0780,.0800,.0850,.1000]),1.18);w=cut(w,lathe(np.array([.095,.130,.20]),np.array([.078,.0855,.0985]),1.18),.003);return np.minimum(d,np.maximum(w,walltop(q)*.9))
    def cloth(s,q):      # drawn close over the skull, from the brow band back and down behind the ears
        q=np.asarray(q,float);a=fold(q);h=join(ell(q,(0,.0,-.070),(.0835,.115,.104)),path(a,[(.034,-.03,-.075),(.060,-.09,-.073),(.080,-.150,-.076),(.092,-.206,-.082)],[.052,.046,.040,.034]),.022);h=join(h,path(a,[(.0,-.06,-.110),(.028,-.13,-.112),(.052,-.206,-.120)],[.060,.050,.044]),.03);h=h-.0026*pleats(q);h=np.maximum(h,-.206-q[...,1]);return cut(h,s.window(q),.0018)
    def band(s,q):q=np.asarray(q,float);d=np.minimum(HEAD(q),s.crown(q)+.001)-.0085;return np.maximum(d,np.abs(q[...,1]-.0405-.02*np.clip(-q[...,2],0,.05))-.0090)
    def __call__(s,p):
        q=s.loc(p).astype(f4);d=np.maximum(np.maximum(HEAD(q),-.128-q[...,1]),np.abs(q[...,0])-.0745);d=eyes_(q,d) if s.k else d;d=np.minimum(d,s.cloth(q));d=np.minimum(d,s.crown(q));d=np.minimum(d,s.band(q))*s.k
        if s.lap:d=join(d,s.lap(p),.010)
        return d
# ------------------------------------------------------------------ seated
SEATJ=[('root',None,(0,0,0)),('hips','root',(0,.26,-.24)),('spine','hips',(0,.46,-.12)),('chest','spine',(0,.70,.04)),('neck','chest',(0,.95,.10)),('head','neck',(0,1.06,.12))]
for S,m in (('L',1),('R',-1)):SEATJ+=[(f'fore_{S}_1','chest',(m*.145,.70,.15)),(f'fore_{S}_2',f'fore_{S}_1',(m*.152,.45,.125)),(f'fore_{S}_3',f'fore_{S}_2',(m*.145,.12,.245))]
RING=[(0,.13,-.46),(.10,.060,-.575),(.25,.045,-.55),(.375,.045,-.40),(.40,.045,-.20),(.375,.045,-.02)]      # his tail, laid round his left side on the floor
SEATJ+=[(f'tail_{i+1}','hips' if i==0 else f'tail_{i}',p) for i,p in enumerate(RING[:5])]
SEATSEG=dict(hips=[(0,.20,-.34),(0,.36,-.18)],spine=[(0,.40,-.14),(0,.58,-.04)],chest=[(0,.66,.02),(0,.86,.10)],neck=[(0,.96,.10),(0,1.03,.12)])
def seated(p):
    q=fold(p);y=q[...,1]
    d=path(q,[(0,.24,-.27),(0,.42,-.15),(0,.60,-.02),(0,.74,.07)],[.225,.205,.195,.205]);d=join(d,ell(q,(0,.70,.12),(.200,.235,.165)),.08);d=join(d,path(q,[(0,.80,.08),(0,.95,.10),(0,1.08,.11)],[.185,.128,.108]),.08)
    d=join(d,ell(q,(.085,.64,.215),(.095,.150,.080)),.05)      # the two halves of the breast
    d=join(d,path(q,[(.120,.78,.05),(.155,.62,.12),(.152,.46,.125)],[.105,.110,.078]),.045)      # shoulder and upper arm
    d=join(d,path(q,[(.152,.46,.130),(.148,.30,.175),(.145,.13,.238)],[.080,.070,.052]),.03);d=join(d,ell(q,(.152,.445,.080),(.036,.050,.040)),.03)
    for a,b,ra,rb in (((.200,.72,.12),(.198,.52,.13),.042,.026),((.178,.44,.165),(.165,.22,.225),.026,.015),((.115,.42,.150),(.125,.22,.215),.022,.012)):d=join(d,cap(q,a,b,ra,rb),.014)
    d=join(d,ell(q,(.146,.115,.255),(.056,.050,.055)),.02);d=join(d,paw(q,(.146,.034,.320),1.22),.028)
    d=join(d,ell(q,(.165,.27,-.20),(.118,.235,.225)),.045);d=join(d,ell(q,(.205,.36,-.075),(.080,.120,.105)),.05)      # haunch, and the knee drawn up in front of it
    d=join(d,path(q,[(.215,.30,-.02),(.225,.16,-.12),(.215,.075,-.26)],[.070,.062,.052]),.03);d=join(d,path(q,[(.215,.060,-.28),(.222,.050,-.08),(.225,.045,.03)],[.052,.050,.050]),.02);d=join(d,paw(q,(.225,.032,.055),1.14),.022)
    d=cut(d,path(q,[(.330,.47,-.26),(.335,.30,-.03),(.330,.13,-.02)],[.008,.012,.006]),.03);d=cut(d,path(q,[(.24,.60,-.10),(.24,.46,.0),(.23,.38,.04)],[.014,.018,.012]),.045)      # the fold of the flank, and the thigh parted from it
    for i in range(3):d=cut(d,path(q,[(.205,.66-.055*i,-.065-.03*i),(.215,.56-.055*i,.0-.03*i),(.200,.49-.05*i,.035-.03*i)],[.003,.006,.003]),.016)
    d=cut(d,path(q,[(0,.46,.30),(0,.78,.31)],[.010,.008]),.035)
    for x,z,s in ((.146,.320,1.22),(.225,.055,1.14)):
        for o in (-.0345,0,.0345):d=cut(d,path(q,[(x+o*s*1.03,.026*s,z+.128*s),(x+o*s*1.02,.070*s,z+.082*s),(x+o*s*.9,.084*s,z+.030*s)],[.0045,.0055,.002]),.012)
    return np.maximum(d,-.002-y)
def seatedtail(p):C=curve(RING,46);t=np.linspace(0,1,46);return join(path(p,[tuple(v) for v in C],list(np.interp(t,[0,.2,1],[.058,.040,.034]))),ell(p,(.372,.050,.015),(.046,.046,.080)),.03)
# ------------------------------------------------------------------ standing: the lion of beast.py, slimmer, with a person's upright neck
MUSCLE=[([(.10,1.00),(.13,.82),(.21,.63)],.020,.024),([(.36,.97),(.29,.83),(.35,.70)],.010,.017),([(-.27,.93),(-.33,.77),(-.27,.60)],.022,.027),([(-.60,.90),(-.49,.76),(-.49,.60)],.011,.017),([(.41,.60),(.365,.42),(.385,.22)],.007,.012),([(-.45,.52),(-.60,.33),(-.70,.24)],.009,.013),([(.32,.66),(.29,.55),(.31,.46)],.008,.013)]+[([(.045-.068*i,.90),(.005-.070*i,.78),(.055-.066*i,.665)],.0075,.012) for i in range(4)]      # where the muscles part, seen from the side (z, y), how deep and how wide
_mk=[(cKDTree(curve([(0,b,a) for a,b in c],60)[:,1:]),dp,w) for c,dp,w in MUSCLE]
def carved(p,line=0.):      # how deep the cuts between his muscles go here; with line, one along the bottom of each cut, that wide
    p=np.asarray(p,float);q=p[...,1:].reshape(-1,2);h=np.zeros(len(q))
    for t_,dp,w in _mk:
        d,i=t_.query(q,workers=4,distance_upper_bound=.09);f=np.where(np.isfinite(d),np.exp(-(np.minimum(d,1)/(line or w))**2)*np.interp(np.minimum(i,59),[0,12,48,59],[0,1,1,0]),0);h=np.maximum(h,f*(1 if line else dp))
    h=h.reshape(p.shape[:-1])*smooth(np.abs(p[...,0]),.10,.16)
    for x,z,s_ in ((.1925,.455,1.20),(.1815,-.625,1.12)):      # between his toes
        for o in (-.0385,0,.0385):h=np.maximum(h,np.exp(-((np.abs(p[...,0])-x-o*s_)/(line or .0085))**2)*smooth(p[...,2],z+.055*s_,z+.10*s_)*(p[...,2]<z+.24)*smooth(.105-p[...,1],0,.02)*(1 if line else .017))
    return h.astype(f4)
def standing(p):
    p=np.asarray(p)*np.array([1/1.10,1,1]);q=fold(p);y=p[...,1];d=jj(ell(q,(0,.80,.24),(.205,.270,.36)),(ell(q,(0,.82,-.18),(.150,.155,.42)),.12),(ell(q,(0,.84,-.55),(.165,.185,.26)),.12));d=join(d,path(q,[(0,.965,-.60),(0,.965,-.2),(0,.985,.15)],[.070,.070,.080]),.09)
    d=join(d,path(q,[(0,.88,.34),(0,1.02,.38),(0,1.19,.375)],[.205,.140,.096]),.10);d=join(d,ell(q,(.085,.80,.50),(.115,.185,.100)),.05);d=join(d,ell(q,(0,.735,.30),(.190,.235,.270)),.07);d=join(d,ell(q,(.150,.86,.36),(.085,.175,.150)),.06);d=join(d,ell(q,(.125,.76,-.57),(.105,.175,.185)),.06)
    d=join(d,path(q,[(.105,.86,-.60),(.135,.74,-.55),(.170,.585,-.44)],[.150,.140,.088]),.045);d=join(d,path(q,[(.175,.57,-.42),(.170,.44,-.57),(.166,.29,-.715)],[.082,.066,.042]),.035);d=join(d,path(q,[(.170,.52,-.60),(.165,.285,-.745)],[.038,.022]),.030)
    d=join(d,path(q,[(.165,.275,-.725),(.165,.10,-.665)],[.045,.045]),.02);d=join(d,ell(q,(.165,.282,-.752),(.036,.042,.038)),.02);d=join(d,paw(q,(.165,.032,-.625),1.12),.028)
    d=join(d,path(q,[(.115,.97,.30),(.160,.86,.40),(.172,.73,.46)],[.085,.112,.092]),.045);d=join(d,path(q,[(.172,.72,.455),(.176,.52,.350)],[.094,.070]),.035);d=join(d,ell(q,(.176,.505,.310),(.030,.045,.032)),.03)
    d=join(d,path(q,[(.176,.52,.355),(.175,.38,.375),(.175,.17,.390)],[.074,.064,.047]),.025);d=join(d,ell(q,(.175,.165,.402),(.052,.045,.047)),.02);d=join(d,path(q,[(.175,.16,.395),(.175,.07,.42)],[.048,.052]),.02);d=join(d,paw(q,(.175,.034,.455),1.20),.028)
    d=cut(d,path(q,[(.200,.62,-.30),(.205,.76,-.31),(.15,.91,-.36)],[.024,.024,.016]),.05);d=cut(d,path(q,[(.225,.62,.19),(.232,.80,.16),(.18,.96,.18)],[.013,.015,.010]),.035)
    for a,b,ra,rb,k in (((.195,.88,.30),(.205,.70,.42),.050,.034,.014),((.205,.60,.41),(.200,.50,.37),.036,.026,.010),((.208,.47,.395),(.196,.30,.395),.021,.013,.014),((.190,.90,-.60),(.205,.66,-.54),.060,.042,.015),((.200,.50,-.50),(.186,.34,-.66),.022,.012,.014)):d=join(d,cap(q,a,b,ra,rb),k)
    for i in range(5):zz=.07-.062*i;d=cut(d,path(q,[(.190-.005*i,.88,zz+.03),(.198-.006*i,.77,zz),(.16-.004*i,.66,zz+.02)],[.003,.006,.003]),.018)
    for x,z,s in ((.175,.455,1.20),(.165,-.625,1.12)):
        for o in (-.0345,0,.0345):d=cut(d,path(q,[(x+o*s*1.03,.030*s,z+.128*s),(x+o*s*1.02,.074*s,z+.082*s),(x+o*s*.9,.088*s,z+.030*s)],[.0045,.0055,.002]),.012)
    d=d-.014+carved(np.asarray(p)*np.array([1.10,1,1]));return np.maximum(d,-.002-y)
TAILUP=[(0,.90,-.74),(0,.86,-.90),(0,.66,-.98),(0,.44,-.96),(0,.27,-1.02),(0,.24,-1.17),(0,.35,-1.25)]      # down behind him and up again at the tuft
def standtail(p):C=curve(TAILUP,46);t=np.linspace(0,1,46);return join(path(p,[tuple(v) for v in C],list(np.interp(t,[0,.2,1],[.050,.034,.028]))),ell(p,(0,.385,-1.262),(.036,.078,.040)),.02)
# ------------------------------------------------------------------ weights: near bones pull hardest, then eased over the skin
def nearest(P,V,F,seg,rad,rounds=12,power=5,side=30):
    names=list(seg);D=np.zeros((len(V),len(names)))
    for i,n in enumerate(names):
        a,b=[np.array(q,float) for q in seg[n]];t=np.clip((V-a)@(b-a)/((b-a)@(b-a)+1e-12),0,1);D[:,i]=np.maximum(np.linalg.norm(V-a-t[:,None]*(b-a),axis=1),.02)/rad.get(n.replace('_L_','_').replace('_R_','_'),.1);s=1 if '_L_' in n else -1 if '_R_' in n else 0
        if s:D[:,i]+=np.clip(-V[:,0]*s,0,1)*side
        if 'fore_' in n:D[:,i]+=np.clip(.05-V[:,2]-(V[:,1]>.55)*.06,0,1)*18
    w=1/D**power;w/=w.sum(1,keepdims=True);import scipy.sparse as sp;E=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);A=sp.coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),shape=(len(V),)*2).tocsr();A=((A+A.T)>0).astype(float);d=np.asarray(A.sum(1)).ravel()[:,None]+1e-9
    for _ in range(rounds):w=.4*w+.6*(A@w)/d
    W=np.zeros((len(V),len(P.B)))
    for i,n in enumerate(names):W[:,P.B.index(n)]=w[:,i]
    return W
def chainw(P,V,names,C):      # along a chain of joints: names, and the line they lie on (one more point than joints)
    K=curve(C,121);k=np.linspace(0,len(names),121);u=k[cKDTree(K).query(V)[1]]-.5;W=np.zeros((len(V),len(P.B)));lo=np.floor(u).astype(int);f=smooth(u-lo,0,1)
    for o,w in ((lo,1-f),(lo+1,f)):W[np.arange(len(V)),[P.B.index(names[min(max(i,0),len(names)-1)]) for i in o]]+=w
    return W
# ------------------------------------------------------------------ wings
SICKLE=dict(E=[(0,0),(-.20,.17),(-.37,.43),(-.43,.74),(-.345,.965)],O=[(-.285,.985),(-.395,1.045),(-.53,1.040),(-.665,.975),(-.765,.86),(-.82,.71),(-.825,.55),(-.785,.395),(-.70,.255),(-.575,.13),(-.42,.02),(-.27,-.07)],a=(38,205),r=(.66,.05))
TALL_=dict(E=[(0,0),(-.17,.20),(-.24,.50),(-.17,.88),(-.19,1.24)],O=[(-.185,1.66),(-.285,1.645),(-.385,1.575),(-.470,1.46),(-.535,1.31),(-.580,1.14),(-.605,.96),(-.605,.78),(-.580,.60),(-.530,.43),(-.455,.27),(-.355,.12),(-.235,.0)],a=(92,215),r=(.74,.05))
HALF={'long':([0,.05,.15,.35,.62,.80,.90,.96,1.],[.40,.58,.78,.95,1.,.99,.90,.70,.30]),'scale':([0,.3,.6,.86,1.],[.7,1.,1.,.84,.34])}
def plumage(put,P,q,spec,at,size,yaw,rows,mat='hide|feather',bones=('wing_{}_1','wing_{}_2','wing_{}_3'),lean=.10,w=1.,cols=5,base=None,seed=0):
    """One wing. at: its root; size: metres for 1 of the plan; yaw: how far its back edge is turned out, in degrees; lean: how far it leans out as it rises.
    rows: (reach, how many, width, thickness, cell of the feather picture, tone(i, share, t)): each a row of feathers from the leading edge out to that share of the way to the tips"""
    m=1 if q=='L' else -1;a=np.radians(yaw);back=np.array([np.sin(a)*m,0,-np.cos(a)]);nor=np.array([np.cos(a)*m,0,np.sin(a)]);at=np.array(at,float)*[m,1,1]
    up=lambda u,h=0:at+size*(-np.asarray(u)[...,0:1]*back+np.asarray(u)[...,1:2]*np.array([0,1.,0])+np.asarray(u)[...,1:2]*lean*np.array([m*1.,0,0]))+nor*h
    E=curve(spec['E'],101);O=curve(spec['O'],101);r=np.random.default_rng(seed);BN=[b.format(q) for b in bones];ix=[P.B.index(b) for b in BN]
    def wt(s):s=np.clip(np.asarray(s,float),0,1)*2.6;W=np.zeros((len(s),len(P.B)));lo=np.clip(np.floor(s-.3).astype(int),0,1);f=smooth(s-.3-lo,0,1);j=np.arange(len(s));W[j,np.array(ix)[lo]]+=1-f;W[j,np.array(ix)[lo+1]]+=f;return W
    for k,(reach,n,wd,th,cell,tone) in enumerate(rows):
        for sg in (1,-1):      # the same rows on both faces of the wing; the longest row is one feather with two faces
            if k==0 and sg<0:continue
            for i in range(n):
                c=(i+.5*(k%2))/(n-1+.5*(k%2));tr=spec['r'][0]+(spec['r'][1]-spec['r'][0])*c;R0=E[int(round(tr*100))];T0=n_(E[min(100,int(tr*100)+2)]-E[max(0,int(tr*100)-2)]);Ek=E[int(round(100*(1-c)**.9))];tip=Ek+(O[int(round(c*100))]-Ek)*(1. if k==0 else reach);R0=R0 if k==0 else E[int(round(100*np.clip((1-c)**.9-[0,.30,.17,.10][min(k,3)],.02,1)))];an=np.radians(spec['a'][0]+(spec['a'][1]-spec['a'][0])*c**.85+r.normal()*1.2);U=np.array([np.cos(an),np.sin(an)]);d=np.linalg.norm(tip-R0)
                Cn=bez([R0-T0*.03,R0+T0*d*.30*(1-c*.5),tip-U*d*.42,tip],9 if k<2 else 6);kind='long' if k<2 else 'scale';t=np.linspace(0,1,len(Cn));hf=np.interp(t,*HALF[kind])*wd*w*size*.5;Tn=n_(np.gradient(Cn,axis=0));L2=np.stack([-Tn[:,1],Tn[:,0]],1);xs=np.linspace(-1,1,cols);lay=sg*(.0055+.0085*k*size+.0016*(i%2))+(.0012*i if k==0 else 0)*0
                pt=lambda x,h:up(Cn+L2*(x*hf/size)[:,None],lay+h);A=[];B_=[];UV=[];tt=[]
                for x in xs:zz=sg*th*(1-.75*x*x)*(1-.45*t)-sg*.004*(k==0)*0+(x*m*0);A.append(pt(np.full(len(t),x),zz[:,None]+sg*(.35*th*(abs(x)<.01))*(1-t[:,None])+(-.010*size*x*(k==0))));B_.append(pt(np.full(len(t),x),-zz[:,None]*(.9 if k==0 else .2)+(-.010*size*x*(k==0))));UV.append(np.c_[(cell+.5+.485*x*hf/hf.max())/4,.006+.988*t]);tt.append(t)
                A,B_,UV=[np.array(z).transpose(1,0,2).reshape(-1,3 if j<2 else 2) for j,z in enumerate((A,B_,UV))];tt=np.array(tt).T.ravel();nr=len(t);F=np.array([f for a_ in range(nr-1) for b_ in range(cols-1) for f in ((a_*cols+b_,(a_+1)*cols+b_,a_*cols+b_+1),(a_*cols+b_+1,(a_+1)*cols+b_,(a_+1)*cols+b_+1))]);W=wt(tr*.9+.35*tt*(1-tr)*0+.12*tt);Cc=np.clip(tone(i,c,tt),0,1)
                for X_,want in ((A,sg),(B_,-sg))[:2 if k==0 else 1]:
                    N=normals(X_,F);f=F
                    if (N@nor).sum()*want<0:f=F[:,::-1];N=-N
                    put(mat,X_,f,UV,W,Cc,N)
    # the arm of the wing, thick at the shoulder and lost among the feathers at the tip
    t=np.linspace(0,1,26);C=up(E[(t*96).astype(int)]);rad=size*np.interp(t,[0,.12,.35,.7,1],[.090,.078,.052,.034,.012]);return C,rad,wt(t*.9),nor
def feathersheet(file,cells,n=1024,depth=1.):
    """four feathers side by side, root at the top. cells: a function (x -1..1, v 0..1) for each giving colour, height, roughness, metal; the barbs and quill are added here"""
    w=n//4;v,x=np.mgrid[0:n,0:w];v=v/n;x=(x+.5)/w*2-1;Cc=[];H=[];R=[]
    for i,f in enumerate(cells):
        g=np.random.default_rng(i);b=np.sin((v*n/7.5-np.abs(x)*w/9.)*2*np.pi/1.)*.5+.5;q=np.exp(-(x/.055)**2)*(1-v)**.3;c,h,ro,me=f(x,v);barb=b**1.5*(1-q);Cc.append(np.clip(c*(1-.20*barb-.10*np.abs(x)**6)[...,None]+.05*q[...,None],0,1));H.append(h-.45*barb+1.7*q-1.2*np.exp(-((np.abs(x)-.085)/.03)**2));R.append(np.stack([np.ones_like(ro),ro,me],-1))
    h=np.concatenate(H,1)*depth;save(np.concatenate(Cc,1),file+'-c.png');gx=np.gradient(nd.gaussian_filter(h,.8),axis=1)*1.5;gy=np.gradient(nd.gaussian_filter(h,.8),axis=0)*1.5;save(n_(np.stack([-gx,gy,np.ones_like(h)],-1))*.5+.5,file+'-n.png');save(np.concatenate(R,1),file+'-s.png');return dict(c=file+'-c.png',n=file+'-n.png',s=file+'-s.png',rough=1,metal=0,size=n//2,bumps=n//2,shine=256,q=90)
