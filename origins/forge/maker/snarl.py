# A leopard's face in anger: narrow deep muzzle, a hard slanting brow, wrinkles down the nose, and the jaw dropped by `gape` degrees with long fangs.
# Everything is said in the head's own measures (leopard.py's _h and _o); what belongs to the jaw is said shut, and `drop` opens it.
from leopard import *;from leopard import _h,_o
HINGE=np.array([0,-.040,.055])
class Fierce:
    def __init__(s,gape=14.,g=1.):
        s.a=np.radians(gape);s.g=g;s.mouth=s.put((0,-.060,.292),1);s.folds=[]
        for z,w in ((.226,1.),(.249,1.),(.271,.7)):      # the wrinkles lie on the skin: walk out from the middle of the muzzle until it is met
            th=np.radians([0,24,46,66,82]);n=np.stack([np.sin(th),np.cos(th)],1);r=np.linspace(.01,.10,91);zz=z-.020*(th/th[-1])**1.6;G=np.array([[[_o([m[0]*q,.026+m[1]*q,zk])] for q in r] for m,zk in zip(n,zz)])[:,:,0];D=s.head(G,False);k=[np.argmax(x>-.003) for x in D];s.folds.append((np.array([[m[0]*r[a],.026+m[1]*r[a],zk] for m,a,zk in zip(n,k,zz)]),w))
    def drop(s,q,k=1):      # turn about the hinge: k=1 opens, -1 closes again
        c,n=np.cos(s.a*k),np.sin(s.a*k);v=np.asarray(q,float)-HINGE;y,z=v[...,1],v[...,2];return np.stack([v[...,0],y*c-z*n,y*n+z*c],-1)+HINGE
    def put(s,a,jaw=0):return _o(s.drop(np.array(a,float)) if jaw else np.array(a,float))
    def head(s,p,folds=True):
        q=_h(p);g=s.g;e=lambda c,r:ell(q,c,r);P=lambda a,r:path(q,a,r)
        d=e((0,.050,.012),(.108,.098,.130));d=join(d,e((.066,.006,.062),(.044,.056,.066)),.030);d=join(d,e((.066,-.046,.040),(.042,.060,.056)),.028)      # skull, cheekbone, the muscle that shuts the jaw
        d=join(d,P([(.004,.096,.112),(.010,.074,.176),(.014,.052,.236),(.014,.036,.296)],[.050,.036,.028,.022]),.022)      # the bridge of the nose, straight and high
        d=join(d,P([(.038,.012,.140),(.036,.004,.208),(.030,-.002,.272)],[.047,.042,.034]),.020)
        lift=.010*g;d=join(d,e((.032,-.018+lift,.274),(.034,.035,.043)),.010);d=join(d,P([(.040,-.030+lift,.262),(.050,-.036+lift,.215),(.058,-.044,.160)],[.021,.019,.015]),.012)      # the pads his whiskers grow from, and the lip behind them
        for m_ in (1,):d=join(d,P([(.022,.090,.162),(.044,.092,.156),(.066,.092,.126),(.080,.084,.086)],[.018,.023,.020,.012]),.026)      # the brow, pressed down hard at the inner end
        d=join(d,P([(.013,.074,.196),(.021,.086,.166)],[.013,.014]),.010)
        d=cut(d,P([(0,.170,.100),(0,.124,.158),(0,.088,.192)],[.007,.008,.003]),.014)
        d=cut(d,e((.055,.064,.171),(.030,.0185,.026)),.007)
        d=join(d,P([(.027,.052,.200),(.041,.076,.190),(.060,.083,.177),(.088,.081,.126)],[.0065,.0105,.0100,.0055]),.0045);d=join(d,P([(.029,.049,.198),(.047,.0435,.190),(.066,.050,.170),(.086,.069,.130)],[.0055,.0080,.0080,.0050]),.005)      # the lids: long, slanting down to the nose
        # the snarl: folds that run from the bridge out and down beside the nose, each a ridge with a cut behind it
        for a,w in s.folds if folds else ():
            d=join(d,P(a,[.0075*g*w,.0085*g*w,.0090*g*w,.0080*g*w,.0035*g*w]),.006);d=cut(d,P(a+[0,.003,-.0120],[.0050*g*w,.0056*g*w,.0056*g*w,.0046*g*w,.0014]),.004)
        d=join(d,P([(.044,.030,.196),(.066,.010,.176),(.078,-.020,.140),(.076,-.056,.104)],[.008*g,.0120*g,.0125*g,.009*g]),.012);d=cut(d,P([(.040,.012,.208),(.060,-.008,.186),(.068,-.034,.150)],[.002,.0042*g,.003]),.009)      # the cheek, bunched up behind the mouth
        # his nose: broad above, cut to a point below, with open nostrils
        d=join(d,P([(0,.033,.318),(.021,.030,.305)],[.0150,.0120]),.006);d=join(d,P([(0,.022,.322),(0,-.002,.318)],[.0135,.0055]),.005);d=cut(d,P([(.011,.021,.336),(.022,.022,.322),(.031,.030,.304)],[.0060,.0066,.0040]),.0035);d=cut(d,P([(0,.0,.330),(0,-.052,.318)],[.0026,.0050]),.006)
        ear=np.array([.088,.116,-.012]);d=join(d,path(q,[(.074,.090,-.020),(.090,.124,-.016),(.098,.142,-.014)],[.034,.030,.020]),.024);d=cut(d,path(q,[(.080,.100,.024),(.092,.124,.012),(.099,.140,.006)],[.012,.019,.013]),.008)
        d=cut(d,P([(0,-.082,.02),(0,-.078,.16),(0,-.062+lift*.4,.262)],[.044,.037,.024]),.007)      # the roof of his mouth
        return d*HK
    def jaw(s,p):
        q=s.drop(_h(p),-1).astype(f4) if True else p;P=lambda a,r:path(q,a,r)
        d=P([(.056,-.066,.050),(.052,-.084,.140),(.028,-.086,.232)],[.032,.027,.025]);d=join(d,ell(q,(0,-.090,.250),(.036,.029,.034)),.012);d=join(d,ell(q,(0,-.104,.12),(.046,.022,.11)),.02);d=join(d,P([(0,-.106,.246),(0,-.118,.226)],[.030,.022]),.014)
        d=join(d,P([(.064,-.058,.070),(.052,-.062,.150),(.032,-.062,.222),(.0,-.063,.262)],[.012,.012,.010,.009]),.007)      # the lip, folded over
        return cut(d,P([(0,-.052,.03),(0,-.056,.150),(0,-.052,.232)],[.040,.034,.022]),.006)*HK
    def eyes(s):return [_o([m*.0545,.0630,.1605]) for m in (1,-1)],HK*.0215
    def teeth(s):
        l=.010*s.g;k=.62+.38*s.g;o=[]
        for m in (1,-1):
            o+=[((m*.0265,-.034+l,.282),(m*.0300,-.034+l-.078*k,.290),.0128,0),((m*.0215,-.070,.262),(m*.0245,-.070+.066*k,.282),.0112,1)]
            o+=[((m*x,-.036+l,.300-x*.2),(m*x,-.056+l,.304-x*.2),.0048,0) for x in (.0045,.0135)]+[((m*(.030+.0045*i),-.036+l*.6-.002*i,.238-.028*i),(m*(.030+.0045*i),-.068+l*.6+.002*i,.236-.028*i),.0105,0) for i in range(4)]
            o+=[((m*x,-.066,.268),(m*x,-.048,.274),.0044,1) for x in (.0045,.013)]+[((m*(.026+.006*i),-.066,.214-.028*i),(m*(.026+.006*i),-.042,.214-.028*i),.0095,1) for i in range(4)]
        return [(s.put(a,j),s.put(b,j),r*HK,'jaw' if j else 'head') for a,b,r,j in o]
    def tongue(s):return [s.put(a,1) for a in ([0,-.070,.03],[0,-.058,.10],[0,-.055,.170],[0,-.060,.228],[0,-.066,.250])]
    def marks(s,q,nr):      # where his dark and red places are, for painting: q in the head's measures, nr the way the skin faces
        q=np.asarray(q,float).astype(f4).copy();q[:,0]=np.abs(q[:,0]);o=s.drop(q,-1).astype(f4);X,Y,Z=q.T;v=q-HINGE;low=np.arctan2(-v[:,1],v[:,2])>s.a*.55-.02;up=~low;on=lambda d,w=.003:1-smooth(d,-w,w);P=lambda Q,a,r:path(Q,a,r)
        eye=on(np.minimum(np.minimum(P(q,[(.027,.052,.200),(.041,.074,.190),(.060,.080,.177),(.090,.082,.122)],[.0030,.0038,.0048,.0030]),P(q,[(.026,.050,.204),(.047,.0445,.190),(.066,.051,.170),(.086,.069,.130)],[.0040,.0045,.0045,.0030])),np.linalg.norm((q-np.array([.0545,.063,.1605],f4))*[.85,1,.8],axis=1)-.0225),.0015)*up
        tear=on(P(q,[(.029,.049,.204),(.033,.030,.224),(.041,.004,.226),(.048,-.022,.212)],[.0060,.0048,.0042,.0030]),.002)*up
        nose=on(np.minimum(P(q,[(0,.033,.320),(.021,.030,.307)],[.0160,.0125]),P(q,[(0,.022,.324),(0,-.004,.320)],[.0140,.0058])),.0018)*up*(Y<.046)
        split=on(P(q,[(0,.0,.330),(0,-.052,.318)],[.0045,.0060]),.0015)*up
        roof=on(P(q,[(0,-.082,.02),(0,-.078,.16),(0,-.058,.262)],[.046,.039,.026]),.002)*up*(nr[:,1]<.35);bed=on(P(o,[(0,-.052,.03),(0,-.056,.150),(0,-.052,.232)],[.042,.036,.024]),.002)*low
        lip=np.maximum(smooth(-nr[:,1],.25,.65)*(Y<-.012)*(Z>.10)*(X<.064)*up*(1-roof),on(P(o,[(.064,-.056,.070),(.052,-.060,.150),(.032,-.060,.222),(.0,-.061,.262)],[.0105,.0105,.0085,.0075]),.003)*low*(1-bed))
        fold=np.zeros(len(q))
        for a,w in s.folds:fold=np.maximum(fold,on(P(q,a+[0,.003,-.0105],[.0040*w,.0046*w,.0050*w,.0042*w,.0014]),.0035))
        dots=np.exp(-((((Y+.020+.010*np.sin(X*70))*112)%1-.5)/.16)**2)*np.exp(-((((X+Z)*92)%1-.5)/.21)**2)*(X>.022)*(X<.074)*(Y<.006)*(Y>-.040)*(Z>.205)*up*(1-lip)
        return dict(eye=eye,tear=tear,nose=nose*(1-lip),split=split,mouth=np.maximum(roof,bed),lip=lip,fold=fold*up*s.g,dots=dots,low=low)
