# The front half of a horse that ends in a fish: joints, the smooth solids to carve, one long line from poll to fluke, and how the skin follows.
import os,sys,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[HERE,os.path.join(HERE,'../flesh')]
from sculpt import *;from kit import *;from kit import n_
f4=np.float32
G_=lambda r,g,b:np.array([r,g,b])/255.
def jj(d,*L):
    for a,k in L:d=join(d,a,k)
    return d
def fold(p):q=p.copy();q[...,0]=np.abs(q[...,0]);return q
# ---- the line he is built along: down the neck, back through the barrel, round and forward again under him, to one side
SPINE=[(0,1.52,.50),(0,1.26,.42),(0,1.03,.25),(0,.93,.02),(0,.90,-.22),(0,.84,-.47),(.01,.66,-.74),(.05,.42,-.90),(.14,.23,-.88),(.27,.15,-.70),(.38,.17,-.50)]
GIRTH=[.125,.170,.255,.295,.285,.262,.222,.172,.122,.084,.058]      # half its height at each
WIDE=[.74,.76,.80,.86,.88,.90,.94,1.,1.05,1.15,1.25]      # half its width, as a part of that
LINE=curve(SPINE,241);_k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.array(SPINE),axis=0),axis=1))];_k/=_k[-1];_u=np.linspace(0,1,241)
from scipy.interpolate import PchipInterpolator as Pc
GI=Pc(_k,GIRTH)(_u);WI=Pc(_k,WIDE)(_u);TA=n_(np.gradient(LINE,axis=0));LA=n_(np.array([1.,0,0])-TA*TA[:,:1]);DN=np.cross(TA,LA)      # along, to his left, toward his belly
ARC=np.r_[0,np.cumsum(np.linalg.norm(np.diff(LINE,axis=0),axis=1))]
at=lambda z:int(np.argmin(np.abs(LINE[:,2]-z)+10*(np.arange(241)<100)))      # the place on the barrel at this depth
AROUND=30      # scales in one turn of him
ROWS=np.r_[0,np.cumsum(np.diff(ARC)/(2*np.pi*np.sqrt((GI**2+(GI*WI)**2)/2)/AROUND*.66)[1:])] if False else np.r_[0,np.cumsum(np.diff(ARC)/(2*np.pi*(np.sqrt((GI**2+(GI*WI)**2)/2)[1:])/AROUND*.66))]
def along(p):      # for any place on him: (scales round from his left side, rows from the poll), and which step of the line
    p=np.asarray(p,float);i=cKDTree(LINE).query(p)[1];d=p-LINE[i];x=(d*LA[i]).sum(1)/WI[i];y=(d*DN[i]).sum(1);t=(d*TA[i]).sum(1);r=ROWS[i]+t*np.gradient(ROWS,ARC)[i];return np.arctan2(y,x)/(2*np.pi)*AROUND,r,i
def scale(a,b):      # laid like tiles, tips toward the tail. returns height 0..1, distance in from the edge, how near above a tip lies (its shade), across, and a number for each
    best=np.zeros(a.shape,bool);H=np.zeros(a.shape);E=np.zeros(a.shape);S=np.zeros(a.shape);X=np.zeros(a.shape);I=np.zeros(a.shape)
    for k in (-1,0):
        r=np.floor(b)+k;o=.5*(np.mod(r,2));c=np.floor(a-o)+.5+o;x=(a-c)*2;t=(b-r)/2;tip=.5+.5*np.sqrt(np.clip(1-np.abs(x)**2.2,0,1));e=tip-t;on=(e>0)&~best
        H=np.where(on,.30+.70*t-.22*x*x,H);E=np.where(on,e,E);X=np.where(on,x,X);I=np.where(on,np.modf(np.abs(np.sin(np.mod(c,AROUND)*12.99+r*78.23)*43758.5))[0],I)
        S=np.where(~on&~best,np.exp(e/.10),S);S=np.where(on,S,S);best|=on
    return H,E,S,X,I
# ---- head: made level with the poll at 0 and the nose along +z, then turned down
HK=1.17;TILT=np.radians(40);POLL=np.array([0,1.545,.545]);_c,_s=np.cos(TILT),np.sin(TILT);RH=np.array([[1,0,0],[0,_c,-_s],[0,_s,_c]])      # level to turned
RH=np.array([[1,0,0],[0,_c,-_s],[0,_s,_c]])
_h=lambda p:fold(((p-POLL.astype(f4))@RH.astype(f4))/f4(HK))
_o=lambda a:POLL+HK*(RH@np.array(a,float))
def head(p):
    q=_h(p);e=lambda c,r:ell(q,c,r);P=lambda a,r:path(q,a,r)
    d=e((0,.010,.055),(.082,.080,.115));d=jj(d,(P([(0,.045,.10),(0,.036,.20),(0,.010,.34),(0,-.012,.425)],[.050,.050,.040,.036]),.035))      # skull and the long flat bridge
    d=jj(d,(P([(.030,-.030,.16),(.034,-.040,.28),(.030,-.044,.40)],[.054,.044,.040]),.030),(e((.048,-.070,.085),(.040,.088,.100)),.022))      # side of the face, and the great round cheek
    d=jj(d,(e((0,-.036,.440),(.050,.048,.048)),.022),(e((.036,-.018,.435),(.026,.034,.042)),.012),(e((0,-.066,.455),(.040,.026,.034)),.012))      # muzzle, nostril wings, upper lip
    d=cut(d,e((.047,-.018,.462),(.013,.020,.017)),.007);d=jj(d,(P([(.032,.012,.445),(.052,.002,.452),(.056,-.026,.446)],[.006,.007,.006]),.006))      # nostrils, wide with a rolled rim
    d=jj(d,(P([(.050,.052,.120),(.070,.048,.150),(.074,.030,.185)],[.016,.019,.014]),.012));d=cut(d,e((.082,.020,.158),(.020,.021,.030)),.010)      # brow bone, and the hollow of the eye
    d=jj(d,(P([(.062,.000,.140),(.069,-.004,.165),(.066,.004,.192)],[.009,.010,.007]),.007),(P([(.074,-.014,.110),(.066,-.020,.19),(.044,-.024,.29)],[.014,.013,.008]),.012))      # lower lid; the crest of bone under the eye
    d=cut(d,P([(.052,.006,.23),(.046,-.004,.33)],[.012,.010]),.022);d=cut(d,P([(.078,-.030,.200),(.066,-.090,.172)],[.008,.008]),.016);d=cut(d,e((.060,.062,.075),(.016,.012,.022)),.016)      # hollows of a lean face
    for a,b in (((.050,-.040,.21),(.046,-.052,.38)),((.040,-.004,.24),(.045,-.014,.40)),((.060,-.055,.16),(.048,-.070,.29))):d=jj(d,(cap(q,a,b,.0065,.0045),.006))      # veins and cords
    d=jj(d,(e((.046,.066,.012),(.026,.024,.024)),.014))      # where the ears stand
    return cut(d,P([(0,-.105,.22),(0,-.096,.32),(0,-.092,.46)],[.026,.020,.016]),.008)*HK
def jaw(p):
    q=_h(p);d=path(q,[(.046,-.108,.115),(.036,-.118,.21),(.020,-.112,.33),(.014,-.104,.405)],[.036,.027,.022,.024]);d=join(d,ell(q,(0,-.102,.420),(.034,.024,.032)),.012);return jj(d,(ell(q,(0,-.128,.392),(.024,.020,.028)),.014))*HK
def ear(p):      # one ear, his left; mirrored for the other
    q=((p-POLL.astype(f4))@RH.astype(f4))/f4(HK);a=np.array([.046,.078,.004]);t=n_(np.array([.20,.93,-.42]));d=path(q,[tuple(a+t*s) for s in (0,.045,.085,.120,.150)],[.021,.031,.029,.018,.004]);f=n_(np.array([.45,-.1,.9]));return cut(d,path(q,[tuple(a+t*s+f*.021) for s in (.025,.06,.10,.138)],[.012,.022,.018,.003]),.006)*HK
EYE,ER=[_o((m*.0605,.020,.160)) for m in (1,-1)],HK*.0245
# ---- forelegs, thick and corded
LEG=[(.105,1.03,.20),(.150,.735,.300),(.150,.440,.352),(.150,.165,.322),(.150,.052,.385)]      # top of the shoulder blade, elbow, knee, fetlock, hoof
def body(p):
    q=fold(p);e=lambda c,r:ell(q,c,r);P=lambda a,r:path(q,a,r);d=None
    for i in range(0,168,6):      # the line, swept
        j=min(i+6,240);w=np.array([1/WI[i],1,1],f4);s=cap(q*w,LINE[i]*[1/WI[i],1,1],LINE[j]*[1/WI[i],1,1],GI[i],GI[j])*f4(WI[i]);d=s if d is None else join(d,s,.02)
    d=jj(d,(P([(0,1.10,.10),(0,1.22,.22),(0,1.42,.36),(0,1.60,.46)],[.085,.075,.066,.062]),.06))      # withers and the arched crest of the neck
    d=jj(d,(e((.082,.90,.40),(.112,.150,.125)),.045),(e((0,.80,.34),(.120,.120,.120)),.06))      # the two halves of the breast
    d=jj(d,(P([(.110,1.10,.10),(.165,.96,.22),(.175,.84,.33)],[.088,.105,.108]),.040),(e((.165,.82,.17),(.082,.125,.105)),.040))      # shoulder blade, point of the shoulder, triceps
    a=[np.array(v) for v in LEG]
    d=jj(d,(P([(.160,.80,.300),(.158,.68,.318),(.152,.50,.345)],[.112,.102,.066]),.040),(e((.168,.665,.350),(.060,.100,.058)),.022),(e((.150,.72,.235),(.042,.060,.036)),.022))      # forearm, its great front muscle, the elbow
    d=jj(d,(e((.150,.445,.360),(.064,.066,.060)),.020),(e((.150,.452,.315),(.044,.048,.034)),.016))      # knee
    d=jj(d,(P([(.150,.42,.348),(.150,.20,.330)],[.050,.047]),.016),(P([(.150,.40,.308),(.150,.19,.288)],[.024,.027]),.012))      # cannon bone, and the tendon behind it
    d=jj(d,(e((.150,.170,.318),(.058,.056,.060)),.018),(P([(.150,.16,.325),(.150,.095,.372)],[.053,.056]),.018))      # fetlock and pastern
    # what shows under wet skin: one long muscle at a time, and the grooves between them
    for s,b,ra,rb,k in (((.115,1.44,.44),(.105,1.12,.36),.030,.050,.022),((.095,1.40,.33),(.150,1.10,.18),.034,.055,.020),((.055,1.36,.53),(.050,1.05,.44),.022,.030,.018),((.215,.90,.28),(.205,.74,.31),.050,.040,.014),((.205,.98,.12),(.215,.80,.17),.052,.046,.016),((.190,.69,.29),(.178,.52,.335),.030,.018,.012),((.130,.69,.375),(.138,.51,.385),.026,.016,.012),((.116,.67,.27),(.126,.50,.315),.026,.016,.012),((.182,.43,.33),(.184,.21,.315),.009,.009,.008)):d=join(d,cap(q,s,b,ra,rb),k)
    d=cut(d,P([(.110,1.30,.445),(.090,1.05,.42),(.030,.98,.47)],[.010,.014,.010]),.024);d=cut(d,P([(0,.74,.47),(0,1.02,.50)],[.012,.012]),.040);d=cut(d,P([(.215,1.12,.20),(.245,.92,.24),(.235,.80,.23)],[.006,.009,.007]),.022);d=cut(d,P([(.262,1.02,-.02),(.272,.84,.06),(.22,.68,.12)],[.012,.016,.010]),.036)
    for i in range(3):z=-.06-.075*i;d=cut(d,P([(.255,1.0,z+.04),(.272,.88,z),(.235,.74,z+.03)],[.004,.006,.004]),.022)
    # hoof: a cut cone that widens to the ground
    h=np.clip((.108-q[...,1])/.108,0,1);r=np.hypot((q[...,0]-.150)/1.,(q[...,2]-(.388+.012*h))/1.10);w=.062+.022*h;hf=np.maximum((r-w)*.95,np.maximum(q[...,1]-.112+.10*(q[...,2]-.40)*-1*.5,-q[...,1]));d=join(d,hf,.004);d=jj(d,(P([(.095,.112,.375),(.150,.120,.450),(.205,.112,.375)],[.014,.016,.014]),.010))
    return d
# ---- joints
def joints(wing=None):
    J=[('root',None,(0,0,0)),('hips','root',tuple(LINE[at(-.10)])),('chest','hips',(0,.96,.16)),('neck_1','chest',(0,1.12,.33)),('neck_2','neck_1',(0,1.33,.435)),('head','neck_2',tuple(POLL)),('jaw','head',tuple(_o((0,-.055,.115))))]
    for S,m in (('L',1),('R',-1)):
        for i,p in enumerate(LEG):J.append((f'fore_{S}_{i}','chest' if i==0 else f'fore_{S}_{i-1}',(m*p[0],p[1],p[2])))
        for i,p in enumerate(wing or []):J.append((f'wing_{S}_{i+1}','chest' if i==0 else f'wing_{S}_{i}',(m*p[0],p[1],p[2])))
        J.append((f'fin_{S}','tail_8',tuple(LINE[-1])))
    T=[at(-.30)]+[int(v) for v in np.linspace(at(-.30),240,9)[1:-1]];T=[('tail_%d'%(i+1),'hips' if i==0 else 'tail_%d'%i,tuple(LINE[k])) for i,k in enumerate(T)];k=[n for n,_,_ in J].index('fore_L_0');return J[:k]+T+J[k:],[at(-.30)]+[int(v) for v in np.linspace(at(-.30),240,9)[1:-1]]
class Horse:
    def __init__(s,wing=None):L,s.T=joints(wing);s.B=[j[0] for j in L];s.UP={j[0]:j[1] for j in L};s.J={j[0]:np.array(j[2],float) for j in L}
    def add(s,n,up,at_):s.B.append(n);s.UP[n]=up;s.J[n]=np.array(at_,float)
    def linew(s,i):      # what a place on the line follows
        i=np.atleast_1d(np.asarray(i,float));ks=[(40,'neck_2'),(72,'neck_1'),(at(.14),'chest'),(at(-.10),'hips')]+[(int((s.T[k]+(s.T[k+1] if k<7 else 240))/2),f'tail_{k+1}') for k in range(8)];x=np.array([k for k,_ in ks],float);W=np.zeros((len(i),len(s.B)))
        j=np.clip(np.searchsorted(x,i)-1,0,len(x)-2);f=smooth(np.clip((i-x[j])/(x[j+1]-x[j]),0,1),0,1);n=[s.B.index(b) for _,b in ks];n=np.array(n);W[np.arange(len(i)),n[j]]+=1-f;W[np.arange(len(i)),n[j+1]]+=f;return W
    def follow(s,V,F,rounds=10):
        import scipy.sparse as sp
        a,b,i=along(V);W=s.linew(i);A=np.array(LEG)
        for S,m in (('L',1),('R',-1)):      # the leg takes over below the breast; the shoulder slides with it
            q=V*[m,1,1];side=smooth(q[:,0],.03,.09);D=np.stack([np.linalg.norm(q-(A[k]+np.clip((q-A[k])@(A[k+1]-A[k])/((A[k+1]-A[k])@(A[k+1]-A[k])),0,1)[:,None]*(A[k+1]-A[k])),axis=1) for k in range(4)],1)/np.array([.13,.10,.055,.06]);D=np.c_[D,np.linalg.norm(q-[.150,.045,.41],axis=1)/.06];w=1/np.maximum(D,.15)**5;w/=w.sum(1,keepdims=True)
            leg=side*smooth(-q[:,1],-.86,-.66)*smooth(q[:,2],.08,.17);sh=side*smooth(q[:,1],.70,.80)*np.exp(-((q[:,1]-.90)/.16)**2)*np.exp(-((q[:,2]-.24)/.14)**2)*.45*smooth(q[:,0],.08,.17);U=np.zeros_like(W)
            for k in range(5):U[:,s.B.index(f'fore_{S}_{k}')]=w[:,k]
            W=W*(1-leg-sh*(1-leg))[:,None]+U*leg[:,None];W[:,s.B.index(f'fore_{S}_0')]+=sh*(1-leg)*.6;W[:,s.B.index(f'fore_{S}_1')]+=sh*(1-leg)*.4
        E=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);M=sp.coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),shape=(len(V),)*2).tocsr();M=((M+M.T)>0).astype(float);d=np.asarray(M.sum(1)).ravel()[:,None]+1e-9
        for _ in range(rounds):W=.4*W+.6*(M@W)/d
        hd=smooth(V@n_(np.array([0,.55,.83])),1.0,1.01)*0;return W/W.sum(1,keepdims=True)
