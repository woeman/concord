# A four-legged body and its own skeleton: joints, a smooth solid to carve, and which bone each point follows.
import os,sys,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[HERE,os.path.join(HERE,'../flesh')]
from sculpt import *;from kit import *;from kit import n_
f4=np.float32
G_=lambda r,g,b:np.array([r,g,b])/255.
JOINTS=[('root',None,(0,0,0)),('hips','root',(0,.90,-.56)),('spine_01','hips',(0,.93,-.28)),('spine_02','spine_01',(0,.94,.02)),('chest','spine_02',(0,.93,.30)),
 ('neck','chest',(0,1.02,.50)),('head','neck',(0,1.23,.68)),('jaw','head',(0,1.155,.735)),
 *[(f'tail_{i+1}','hips' if i==0 else f'tail_{i}',p) for i,p in enumerate([(0,.93,-.80),(0,.82,-.98),(0,.62,-1.08),(0,.42,-1.18),(0,.34,-1.36)])]]
for S,m in (('L',1),('R',-1)):
    JOINTS+=[(f'fore_{S}_0','chest',(m*.10,1.00,.36)),(f'fore_{S}_1',f'fore_{S}_0',(m*.17,.74,.50)),(f'fore_{S}_2',f'fore_{S}_1',(m*.175,.51,.335)),(f'fore_{S}_3',f'fore_{S}_2',(m*.175,.17,.385)),(f'fore_{S}_4',f'fore_{S}_3',(m*.175,.055,.46)),
             (f'hind_{S}_1','hips',(m*.125,.82,-.56)),(f'hind_{S}_2',f'hind_{S}_1',(m*.175,.55,-.41)),(f'hind_{S}_3',f'hind_{S}_2',(m*.165,.265,-.735)),(f'hind_{S}_4',f'hind_{S}_3',(m*.165,.055,-.655))]
class Beast:
    def __init__(s):s.B=[j[0] for j in JOINTS];s.UP={j[0]:j[1] for j in JOINTS};s.J={j[0]:np.array(j[2],float) for j in JOINTS}
    def add(s,n,up,at):s.B.append(n);s.UP[n]=up;s.J[n]=np.array(at,float)
def fold(p):q=p.copy();q[...,0]=np.abs(q[...,0]);return q      # both sides alike
def jj(*L):     # a run of joins: (shape, softness)
    d=L[0]
    for a,k in L[1:]:d=join(d,a,k)
    return d
def paw(q,c,s=1.,claws=True):
    x,y,z=c;d=ell(q,(x,y+.028*s,z-.02),(.074*s,.056*s,.092*s))
    for i,o in enumerate((-.051,-.018,.018,.051)):
        zz=z+.062*s-.016*abs(i-1.5)*s;d=join(d,ell(q,(x+o*s,y+.016*s,zz),(.0225*s,.034*s,.042*s)),.012);d=join(d,ell(q,(x+o*1.04*s,y+.008*s,zz+.030*s),(.0185*s,.026*s,.022*s)),.008)
    return d
def body(p):
    q=fold(p);x,y,z=q[...,0],q[...,1],q[...,2]
    d=jj(ell(q,(0,.79,.24),(.245,.300,.42)),(ell(q,(0,.80,-.18),(.188,.192,.42)),.12),(ell(q,(0,.83,-.55),(.185,.205,.29)),.12))
    d=join(d,path(q,[(0,.985,-.62),(0,1.0,-.2),(0,1.02,.2),(0,1.05,.40)],[.075,.075,.085,.12]),.09)      # the long back
    d=join(d,path(q,[(0,.86,.44),(0,1.02,.56),(0,1.18,.68)],[.235,.195,.150]),.10)      # neck
    d=join(d,ell(q,(.085,.72,.56),(.115,.15,.11)),.05)      # the two halves of the breast
    # hind leg
    d=join(d,path(q,[(.105,.86,-.60),(.135,.74,-.55),(.170,.585,-.44)],[.165,.165,.105]),.045);d=join(d,ell(q,(.150,.72,-.64),(.075,.17,.105)),.05)
    d=join(d,path(q,[(.175,.57,-.42),(.170,.44,-.57),(.166,.29,-.715)],[.098,.080,.050]),.035);d=join(d,path(q,[(.170,.52,-.60),(.165,.285,-.745)],[.044,.026]),.030)
    d=join(d,path(q,[(.165,.275,-.725),(.165,.10,-.665)],[.052,.052]),.02);d=join(d,ell(q,(.165,.282,-.752),(.040,.046,.042)),.02)
    d=join(d,paw(q,(.165,.032,-.625),1.18),.03)
    # foreleg
    d=join(d,path(q,[(.125,.99,.34),(.170,.86,.43),(.175,.73,.49)],[.085,.125,.105]),.045);d=join(d,ell(q,(.165,.82,.29),(.075,.16,.10)),.045)
    d=join(d,path(q,[(.175,.72,.48),(.180,.52,.345)],[.108,.084]),.035);d=join(d,ell(q,(.178,.505,.300),(.034,.05,.036)),.03)
    d=join(d,path(q,[(.178,.52,.355),(.176,.38,.380),(.175,.17,.390)],[.088,.078,.056]),.025);d=join(d,ell(q,(.176,.165,.405),(.060,.050,.052)),.02);d=join(d,path(q,[(.175,.16,.395),(.175,.07,.42)],[.056,.060]),.02)
    d=join(d,paw(q,(.175,.034,.455),1.34),.03)
    # what an animal shows under its skin: the hollow of the flank, the line behind the shoulder, ribs, the split of the thigh
    d=cut(d,path(q,[(.225,.60,-.30),(.235,.76,-.31),(.17,.93,-.38)],[.030,.030,.02]),.05);d=cut(d,path(q,[(.255,.62,.20),(.262,.80,.17),(.21,.98,.19)],[.016,.018,.012]),.035);
    for a,b,ra,rb,k in (((.205,.90,.30),(.215,.70,.44),.060,.040,.014),((.150,1.0,.42),(.205,.80,.52),.064,.046,.014),((.212,.60,.42),(.205,.50,.375),.044,.034,.010),((.215,.47,.400),(.200,.30,.400),.026,.016,.014),((.150,.47,.340),(.165,.27,.375),.028,.016,.014),((.195,.90,-.62),(.215,.66,-.56),.074,.052,.015),((.195,.82,-.46),(.205,.60,-.42),.066,.042,.014),((.205,.50,-.50),(.190,.34,-.66),.028,.014,.014),((.11,.98,-.62),(.17,.88,-.44),.05,.04,.03)):d=join(d,cap(q,a,b,ra,rb),k)      # one long muscle at a time
    for i in range(5):zz=.09-.062*i;d=cut(d,path(q,[(.225-.006*i,.90,zz+.03),(.236-.007*i,.76,zz),(.19-.004*i,.62,zz+.02)],[.004,.007,.004]),.018)
    d=cut(d,path(q,[(0,.55,.62),(0,.80,.70)],[.012,.012]),.04)
    return d
def tail(p):return path(p,[tuple(v) for v in curve([(0,.90,-.74),(0,.93,-.80),(0,.82,-.98),(0,.62,-1.08),(0,.42,-1.18),(0,.34,-1.36)],22)],list(np.linspace(.052,.026,22)))
HK=1.30      # how large the head is
MZ=.84      # how long the muzzle is
def _h(p):q=fold(p);c=np.array([0,1.23,.68],f4);q=(q-c)/f4(HK);z=q[...,2];q[...,2]=np.where(z>.12,.12+(z-.12)/f4(MZ),z);return q
def _o(a):a=np.array(a,float);a[2]=.12+(a[2]-.12)*MZ if a[2]>.12 else a[2];return np.array([0,1.23,.68])+HK*a      # and back again
def head(p):   # built round the head's joint; the mouth stands open and the jaw is a piece of its own
    q=_h(p);e=lambda c,r:ell(q,c,r);c_=lambda a,b,ra,rb:cap(q,a,b,ra,rb)
    d=e((0,.034,.040),(.112,.104,.145));d=join(d,e((.066,-.012,.075),(.060,.078,.085)),.030)      # skull and cheekbones
    d=join(d,path(q,[(0,.070,.115),(0,.052,.180),(0,.022,.285)],[.050,.043,.036]),.028)      # the long broad bridge of the nose
    d=join(d,path(q,[(.034,.010,.150),(.040,-.020,.220),(.034,-.028,.285)],[.050,.048,.043]),.022);d=join(d,e((.029,-.040,.300),(.036,.036,.036)),.010)      # deep muzzle, the pads of the lip
    d=join(d,e((0,.018,.318),(.036,.020,.020)),.009);d=join(d,e((.026,.012,.320),(.016,.014,.016)),.006);d=cut(d,e((.0185,.008,.338),(.0075,.0065,.014)),.005)      # nose and nostrils
    d=cut(d,c_((0,.0,.340),(0,-.070,.330),.003,.0035),.007)
    d=join(d,path(q,[(.020,.082,.150),(.052,.094,.138),(.090,.078,.098)],[.018,.023,.017]),.012);d=join(d,c_((.016,.075,.168),(.022,.120,.085),.014,.022),.016)      # heavy brows drawn together
    d=cut(d,e((.054,.056,.160),(.024,.0165,.022)),.010)      # the hollow the eye lies in
    d=join(d,path(q,[(.034,.036,.180),(.056,.030,.172),(.082,.042,.142)],[.008,.009,.008]),.008)      # lower lid
    d=join(d,path(q,[(.062,.010,.168),(.092,-.002,.120)],[.020,.026]),.016)
    d=cut(d,path(q,[(.034,.030,.196),(.062,-.006,.205),(.072,-.038,.185)],[.004,.005,.004]),.014)      # the line from eye to lip
    for i in range(4):d=cut(d,path(q,[(0,.082-.010*i,.168+.026*i),(.026,.070-.010*i,.176+.026*i),(.046,.040-.008*i,.190+.024*i)],[.0045,.0045,.0025]),.010)      # the snarl, folded across his nose
    d=cut(d,path(q,[(0,.16,.09),(0,.105,.150),(0,.085,.170)],[.006,.007,.004]),.016)
    for i in range(3):d=cut(d,c_((.066-.004*i,-.018-.012*i,.268-.016*i),(.060,-.026-.012*i,.290),.0022,.0022),.005)      # whisker lines
    d=join(d,e((.108,.116,.008),(.036,.043,.022)),.018);d=cut(d,e((.112,.118,.030),(.024,.030,.020)),.008)      # ears
    return cut(d,path(q,[(0,-.080,.08),(0,-.070,.29)],[.036,.030]),.008)*HK      # roof of the mouth
def jaw(p):
    q=_h(p);d=path(q,[(.074,-.066,.045),(.062,-.118,.135),(.028,-.150,.232)],[.034,.030,.028]);d=join(d,ell(q,(0,-.156,.240),(.042,.034,.036)),.012);d=join(d,ell(q,(0,-.140,.13),(.058,.024,.10)),.02)
    return cut(d,ell(q,(0,-.104,.16),(.038,.022,.090)),.010)*HK
def eyes(P):return [_o([m*.052,.052,.146]) for m in (1,-1)],HK*.0215
def teeth():   # (root, tip, radius, bone): fangs above and below, small teeth between
    o=[]
    for m in (1,-1):
        o+=[((m*.034,-.050,.300),(m*.036,-.112,.306),.0115,'head'),((m*.027,-.140,.262),(m*.029,-.092,.276),.0100,'jaw')]
        o+=[((m*x,-.056,.312-.02*i*0),(m*x,-.074,.314),.0055,'head') for i,x in enumerate((.007,.019))]+[((m*.052,-.050,.262-.026*i),(m*.052,-.074,.262-.026*i),.0085,'head') for i in range(3)]+[((m*x,-.136,.268),(m*x,-.120,.272),.005,'jaw') for x in (.007,.017)]+[((m*.050,-.124,.215-.026*i),(m*.050,-.102,.217-.026*i),.008,'jaw') for i in range(3)]
    return [(_o(a),_o(b),r*HK,n) for a,b,r,n in o]
SEG=dict(hips=[(0,.88,-.72),(0,.92,-.36)],spine_01=[(0,.86,-.30),(0,.86,-.04)],spine_02=[(0,.84,.0),(0,.84,.20)],chest=[(0,.80,.28),(0,.90,.48)],neck=[(0,1.02,.52),(0,1.13,.62)],head=[(0,1.23,.70),(0,1.22,.95)])
def segments(P):
    J=P.J;s=dict(SEG)
    for S,m in (('L',1),('R',-1)):
        a=[J[f'fore_{S}_{i}'] for i in range(5)];s.update({f'fore_{S}_0':(a[0],a[1]),f'fore_{S}_1':(a[1],a[2]),f'fore_{S}_2':(a[2],a[3]),f'fore_{S}_3':(a[3],a[4]),f'fore_{S}_4':(a[4],a[4]+[0,-.015,.06])})
        a=[J[f'hind_{S}_{i}'] for i in range(1,5)];s.update({f'hind_{S}_1':(a[0],a[1]),f'hind_{S}_2':(a[1],a[2]),f'hind_{S}_3':(a[2],a[3]),f'hind_{S}_4':(a[3],a[3]+[0,-.015,.06])})
    return s
RAD=dict(hips=.17,spine_01=.17,spine_02=.20,chest=.20,neck=.17,head=.12,fore_0=.09,fore_1=.09,fore_2=.06,fore_3=.047,fore_4=.045,hind_1=.14,hind_2=.07,hind_3=.043,hind_4=.045)
def follow(P,V,F=None,rounds=14,keep=None,power=5):   # weights: near bones pull hardest, then eased over the surface
    s=segments(P);names=[n for n in s if keep is None or n in keep];D=np.zeros((len(V),len(names)))
    for i,n in enumerate(names):
        a,b=[np.array(q,float) for q in s[n]];t=np.clip((V-a)@(b-a)/((b-a)@(b-a)+1e-12),0,1);d=np.linalg.norm(V-a-t[:,None]*(b-a),axis=1);k=n.replace('_L_','_').replace('_R_','_');r=RAD.get(k,.1);D[:,i]=np.maximum(d,.02)/r
        side=1 if '_L_' in n else -1 if '_R_' in n else 0
        if side:D[:,i]+=np.clip(-V[:,0]*side,0,1)*30
        if '_4' in n:D[:,i]+=np.clip(V[:,1]-.085,0,1)*30
        if 'hind' in n:D[:,i]+=np.clip(V[:,2]+.28,0,1)*12
        if 'fore' in n:D[:,i]+=np.clip(.12-V[:,2],0,1)*12
    w=1/D**power;w/=w.sum(1,keepdims=True)
    if F is not None:
        import scipy.sparse as sp;E=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);A=sp.coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),shape=(len(V),)*2).tocsr();A=((A+A.T)>0).astype(float);d=np.asarray(A.sum(1)).ravel()[:,None]+1e-9
        for _ in range(rounds):w=.4*w+.6*(A@w)/d
    W=np.zeros((len(V),len(P.B)))
    for i,n in enumerate(names):W[:,P.B.index(n)]=w[:,i]
    return W
def tailw(P,V):
    T=[P.J[f'tail_{i}'] for i in range(1,6)]+[np.array((0,.36,-1.56))];C=curve(T,101);k=np.linspace(0,5,101);u=k[cKDTree(C).query(V)[1]]-.5;W=np.zeros((len(V),len(P.B)));lo=np.floor(u).astype(int);f=smooth(u-lo,0,1)
    for o,w in ((lo,1-f),(lo+1,f)):
        n=[P.B.index('hips') if i<0 else P.B.index(f'tail_{min(5,i+1)}') for i in o];W[np.arange(len(V)),n]+=w
    return W
