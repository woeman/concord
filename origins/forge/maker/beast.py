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
def body(p):      # flesh laid on, most of it on the legs, and the toes parted again
    y=p[...,1];d=np.maximum(_body(p)-.008*smooth(y,.02,.12)-.020*smooth(.80-y,0,.2)*smooth(y,.06,.18),-.002-y);q=fold(p)
    for x,z,s in ((.175,.455,1.34),(.165,-.625,1.18)):
        for i,o in enumerate((-.0345,0,.0345)):d=cut(d,path(q,[(x+o*s*1.03,.030*s,z+.128*s),(x+o*s*1.02,.074*s,z+.082*s),(x+o*s*.9,.088*s,z+.030*s)],[.0045,.0055,.002]),.014)
    return d
def _body(p):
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
HK=1.48      # how large the head is
MZ=1.0      # how long the muzzle is
def _h(p):q=fold(p);c=np.array([0,1.23,.68],f4);q=(q-c)/f4(HK);z=q[...,2];q[...,2]=np.where(z>.12,.12+(z-.12)/f4(MZ),z);return q
def _o(a):a=np.array(a,float);a[2]=.12+(a[2]-.12)*MZ if a[2]>.12 else a[2];return np.array([0,1.23,.68])+HK*a      # and back again
def head(p):   # built round the head's joint, from the front and side paintings; the mouth is all but shut and the jaw is a piece of its own
    q=_h(p);e=lambda c,r:ell(q,c,r);c_=lambda a,b,ra,rb:cap(q,a,b,ra,rb)
    d=e((0,.045,.030),(.112,.100,.135));d=join(d,e((.062,-.030,.080),(.050,.074,.080)),.035)      # skull and jowls
    d=join(d,path(q,[(.020,.086,.128),(.023,.050,.182),(.022,.004,.252)],[.042,.036,.028]),.026)      # the bridge of the nose: broad, long and flat on top, one straight slope from brow to nose
    d=join(d,path(q,[(.044,-.004,.140),(.046,-.028,.200),(.040,-.042,.246)],[.054,.049,.042]),.022)      # a deep square muzzle
    d=join(d,e((.037,-.048,.258),(.039,.037,.036)),.010);d=join(d,e((.050,-.064,.226),(.030,.032,.046)),.012)      # the pads the whiskers grow from, hanging over the lip
    d=join(d,path(q,[(0,.003,.290),(.033,.001,.276)],[.018,.0145]),.008);d=join(d,path(q,[(0,-.006,.293),(0,-.030,.290)],[.017,.007]),.006)      # the nose: a wide wedge, narrow below
    d=cut(d,path(q,[(.018,-.011,.302),(.038,-.004,.286)],[.0075,.0060]),.004)      # nostrils
    d=cut(d,c_((0,-.024,.298),(0,-.074,.290),.0030,.0050),.007)      # the split of the lip
    d=join(d,path(q,[(.020,.088,.168),(.046,.093,.156),(.080,.088,.112)],[.021,.018,.013]),.012)      # brows, low at the nose and rising outwards
    d=join(d,e((.028,.112,.134),(.024,.028,.022)),.020);d=cut(d,path(q,[(0,.150,.120),(0,.100,.178),(0,.060,.214)],[.007,.007,.003]),.014)      # the forehead in two halves
    d=cut(d,e((.060,.056,.160),(.025,.0150,.022)),.009)      # the hollow the eye lies in
    d=join(d,path(q,[(.032,.050,.180),(.044,.066,.177),(.062,.071,.166),(.090,.066,.126)],[.0050,.0075,.0085,.0060]),.005)      # upper lid, slanting up to the outer corner
    d=join(d,path(q,[(.034,.048,.180),(.052,.041,.176),(.070,.045,.160),(.090,.060,.128)],[.0050,.0070,.0070,.0050]),.006)      # lower lid
    d=join(d,path(q,[(.056,.020,.166),(.082,.014,.134),(.098,.0,.086)],[.018,.022,.022]),.022)      # cheekbone
    d=cut(d,path(q,[(.034,.034,.196),(.054,.004,.196),(.074,-.030,.170)],[.0035,.0045,.004]),.018)      # the line from eye to lip
    for i in range(3):d=cut(d,path(q,[(.030+.004*i,-.034-.011*i,.290-.004*i),(.052,-.034-.010*i,.272),(.070,-.030-.009*i,.236)],[.0014,.0020,.0014]),.005)      # the rows of the whiskers
    ear=np.array([.120,.100,.004]);d=join(d,e(ear,(.038,.042,.026)),.014);d=cut(d,e(ear+[.003,.003,.022],(.025,.029,.024)),.007)      # round ears, open to the front
    return cut(d,path(q,[(0,-.092,.05),(0,-.084,.232)],[.034,.026]),.007)*HK      # roof of the mouth
def jaw(p):
    q=_h(p);d=path(q,[(.074,-.074,.055),(.058,-.094,.140),(.032,-.100,.220)],[.036,.033,.032]);d=join(d,ell(q,(0,-.106,.234),(.050,.036,.032)),.012);d=join(d,ell(q,(0,-.112,.13),(.056,.026,.10)),.02)
    d=join(d,path(q,[(0,-.122,.228),(0,-.146,.220)],[.044,.030]),.014)      # the beard on his chin
    for x in (.0,.014,.027):d=cut(d,path(q,[(x,-.112,.262-x*.35),(x*1.05,-.140,.246-x*.35),(x*.8,-.166,.222)],[.0010,.0028,.002]),.005)
    return cut(d,path(q,[(0,-.074,.06),(0,-.072,.226)],[.030,.017]),.008)*HK
def eyes(P):return [_o([m*.060,.055,.1475]) for m in (1,-1)],HK*.0215
def teeth():   # (root, tip, radius, bone): fangs above and below, small teeth between
    o=[]
    for m in (1,-1):
        o+=[((m*.031,-.066,.254),(m*.034,-.104,.262),.0095,'head'),((m*.024,-.104,.228),(m*.025,-.070,.238),.0080,'jaw')]
        o+=[((m*x,-.070,.262),(m*x,-.080,.262),.004,'head') for x in (.007,.018)]+[((m*(.044+.003*i),-.066,.222-.026*i),(m*(.044+.003*i),-.090,.220-.026*i),.0080,'head') for i in range(2)]+[((m*x,-.102,.240),(m*x,-.088,.243),.0045,'jaw') for x in (.007,.016)]
    return [(_o(a),_o(b),r*HK,n) for a,b,r,n in o]
def tongue():return [_o([0,-.092,.06]),_o([0,-.086,.14]),_o([0,-.092,.212])]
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
