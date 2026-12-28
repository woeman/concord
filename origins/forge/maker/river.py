# A river beast's body on the joints of cattle.py, so prowl.py can move it: a barrel on four pillars, a neck as thick as the barrel lying in folds, and a great square muzzle that opens. behemoth.py dresses it.
from cowhide import *
RIVER=dict(girth=1.,leg=1.,head=(0,.92,.56),tilt=20.,hk=1.,seed=5,up=0.)
KN=.42      # below this height the legs lengthen when `up` lifts the body
EYE=(.150,.046,.226)
TOES=((-62,.100),(-20,.128),(20,.128),(60,.102))
class River(Cattle):
    def __init__(s,look={}):
        super().__init__({**RIVER,**look});H=s.H;u=s.k['up'];lift=lambda y:y+u if y>KN else y*(KN+u)/KN;a=lambda n,x,y,z:s.J.__setitem__(n,np.array([x,lift(y),z],float))
        for n,p in dict(hips=(0,.74,-.50),spine_01=(0,.78,-.25),spine_02=(0,.78,.0),chest=(0,.74,.22)).items():a(n,*p)
        c=s.J['chest'];h=s.o((0,-.06,-.02));s.J['neck']=c*.5+h*.5+[0,.01,-.02];s.J['head']=h;s.J['jaw']=s.o((0,-.150,.100))
        for i,p in enumerate([(0,.70,-.76),(0,.56,-.88),(0,.40,-1.00),(0,.27,-1.13),(0,.19,-1.28)]):a(f'tail_{i+1}',*p)
        s.tip=(0,lift(.15),-1.44)
        for S,m in (('L',1),('R',-1)):
            for n,p in dict(fore_0=(.13,.88,.24),fore_1=(.245,.66,.36),fore_2=(.262,.43,.27),fore_3=(.260,.185,.325),fore_4=(.260,.070,.365),hind_1=(.18,.70,-.48),hind_2=(.265,.46,-.38),hind_3=(.250,.210,-.535),hind_4=(.250,.070,-.485)).items():b,i=n.split('_');a(f'{b}_{S}_{i}',p[0]*m,p[1],p[2])
    def low(s,p):      # the body is carved at one height; this is where a point falls on it
        u=s.k['up']
        if not u:return p
        q=p.copy();y=p[...,1];q[...,1]=np.where(y>KN+u,y-u,y*f4(KN/(KN+u)));return q
    def body(s,q):
        q=s.low(q);k=s.k;g=k['girth'];l=k['leg'];P=lambda *a:path(q,*a);E=lambda *a:ell(q,*a);J=join;H=s.H-[0,k['up'],0]
        d=E((0,.655,-.12),(.405*g,.350,.52));d=J(d,E((0,.68,.22),(.355*g,.345,.34)),.10);d=J(d,E((0,.665,-.47),(.335*g,.335,.31)),.10);d=J(d,E((0,.50,-.10),(.345*g,.205,.44)),.10)
        d=J(d,P([(0,.88,-.44),(0,.915,-.10),(0,.93,.22)],[.13,.14,.15]),.14)
        N=H+s.R@np.array([0,-.115,.0]);d=J(d,P([(0,.71,.28),tuple((np.array([0,.72,.28])+N)/2+[0,.015,0]),tuple(N)],[.335*g,.305*g,.225]),.10);d=J(d,E((0,.49,.44),(.215*g,.165,.17)),.10)      # neck, and the chest under it
        d=J(d,E((.215*g,.62,.31),(.150,.25,.185)),.07);d=J(d,P([(.250,.52,.33),(.263,.32,.305),(.260,.12,.335)],[.142*l,.116*l,.100*l]),.05)
        d=J(d,E((.205*g,.575,-.465),(.168,.275,.225)),.07);d=J(d,P([(.258,.46,-.43),(.252,.27,-.515),(.250,.10,-.495)],[.142*l,.106*l,.094*l]),.05)
        d=J(d,P([(0,.76,-.72),(0,.64,-.80)],[.105,.060]),.08)
        for a,b,ra,rb,kk in (((.29*g,.80,.20),(.300,.56,.40),.075,.055,.06),((.27*g,.86,.36),(.245,.60,.50),.075,.055,.06),((.275*g,.80,-.40),(.300,.50,-.33),.080,.050,.06),((.24*g,.74,-.66),(.255,.42,-.58),.060,.040,.05)):d=J(d,cap(q,a,b,ra,rb),kk)      # the great muscles, under fat
        d=cut(d,P([(.445*g,.42,.10),(.445*g,.66,.115),(.40*g,.86,.06)],[.050,.046,.012]),.10);d=cut(d,P([(.440*g,.34,-.24),(.455*g,.56,-.255),(.40*g,.80,-.29)],[.048,.044,.012]),.10)      # behind the arm, before the haunch
        return s.folds(d,q,H)
    def folds(s,d,q,H):      # rolls of skin: a deep crease with a fat lip on each side
        near=np.abs(d)<.12
        if not near.any():return d
        d=d.copy();w=q[near];x,y,z=w[:,0],w[:,1],w[:,2];a=np.zeros(len(w))
        def crease(t,k,depth,wide):return depth*(np.exp(-(t/wide)**2)-.42*np.exp(-((t-wide*2.3)/(wide*1.5))**2)-.42*np.exp(-((t+wide*2.3)/(wide*1.5))**2))*k
        sm=lambda v,p,r:np.clip((v-p)/(r-p),0,1)**2*(3-2*np.clip((v-p)/(r-p),0,1))
        ax=np.array([0,.30,1.]);ax/=np.linalg.norm(ax);t=w@ax.astype(f4)+.10*np.maximum(0,.75-y)-.05*np.sin(y*7)*x      # down the neck, sloping back over the shoulder
        for i,(c,dp) in enumerate(((.565,.013),(.635,.019),(.705,.021),(.770,.017))):a+=crease(t-c-.012*np.sin(y*9+i*2),sm(-np.abs(y-.66-.03*i),-.44,-.26)*(.55+.45*sm(-y,-.95,-.75)),dp,.0125)
        for c,dp,wd in ((.42,.010,.012),(.235,.009,.009),(.200,.008,.008),(.165,.007,.008)):
            for zz in (.31,-.50):a+=crease(y-c-.035*(z-zz)-.010*np.sin(z*22+c*40),sm(-np.abs(z-zz),-.20,-.12)*sm(x,.11,.17),dp,wd)      # at the elbow and the ankle
        for i in range(3):a+=crease(z*.45-y*.30+.51+.045*i+.02*np.sin(y*8),sm(y,.32,.44)*sm(-y,-.66,-.52)*sm(-z,.12,.22)*sm(z,-.42,-.30),.007,.010)      # loose skin in the flank
        d[near]+=a.astype(f4);return d
    def lines(s):return s
    def skull(s,p):
        q=s.i(p);q[...,0]=np.abs(q[...,0]);E=lambda *a:ell(q,*a);P=lambda *a:path(q,*a);J=join
        d=E((0,-.015,.055),(.165,.120,.170));d=J(d,P([(0,.018,.15),(0,-.030,.30),(0,-.060,.44)],[.112,.098,.115]),.05)      # skull and bridge
        d=J(d,E((.092,-.150,.115),(.112,.165,.170)),.06);d=J(d,P([(.120,-.070,.18),(.110,-.095,.32),(.120,-.110,.44)],[.070,.066,.070]),.05);d=J(d,P([(.098,-.205,.06),(.122,-.228,.16),(.134,-.226,.255)],[.088,.080,.050]),.05)      # cheeks, which run on over the root of the jaw
        d=J(d,E((.080,-.108,.490),(.134,.132,.134)),.06);d=J(d,E((0,-.104,.515),(.160,.122,.126)),.04);d=J(d,P([(.158,-.160,.350),(.168,-.178,.450),(.120,-.186,.565),(0,-.176,.602)],[.040,.052,.050,.050]),.045)      # the muzzle, square and heavy, with its hanging lip
        d=J(d,E((.090,-.010,.548),(.052,.044,.056)),.030);d=cut(d,P([(.078,.004,.600),(.100,.018,.578),(.116,.012,.556)],[.012,.017,.010]),.010)      # nostrils stand up on it
        d=J(d,E((.120,.046,.200),(.058,.056,.076)),.035);d=J(d,P([(.066,.070,.250),(.118,.097,.222),(.160,.078,.180)],[.020,.026,.018]),.022)      # the eyes stand up too, under fat brows
        d=cut(d,E((.162,.046,.232),(.030,.028,.034)),.010);e=np.array(EYE)
        for up_,r_ in ((1,.0105),(-1,.0095)):d=J(d,P([(.137,.046+.006*up_,.268),(.166,.046+.030*up_,.244),(.181,.046+.010*up_,.206)],[r_*.8,r_,r_*.8]),.007)      # lids
        for i in range(2):d=cut(d,P([(.120,.012-.016*i,.284+.006*i),(.156,.000-.017*i,.256+.004*i),(.182,.012-.019*i,.212)],[.0028,.0045,.0028]),.010)      # bags under the eye
        d=cut(d,P([(.150,-.120,.300),(.186,-.165,.330),(.205,-.215,.300)],[.010,.016,.010]),.030)      # where the lip folds into the cheek
        c=np.array([.128,.098,.020],f4);n=n_(np.array([.55,.05,.83])).astype(f4);u=n_(np.array([.50,.84,-.10]));u=n_(u-n*(u@n)).astype(f4);v=np.cross(n,u).astype(f4);r=q-c;e=np.stack([r@u,r@v,r@n],-1)
        d=J(d,path(e,[(-.03,0,-.01),(.004,0,-.004)],[.038,.032]),.024);er=ell(e,(.028,0,.002),(.042,.037,.024));er=cut(er,ell(e,(.032,0,.024),(.029,.025,.024)),.006);d=J(d,er,.012)      # small round ears
        d=cut(d,E((0,-.225,.37),(.100,.050,.190)),.016)      # the roof of the mouth
        return d*f4(s.k['hk'])
    def jaw(s,p):
        q=s.i(p);q[...,0]=np.abs(q[...,0]);d=path(q,[(.105,-.215,.10),(.135,-.226,.27),(.132,-.226,.42),(.085,-.226,.545)],[.072,.056,.054,.052]);d=join(d,ell(q,(0,-.245,.36),(.130,.050,.215)),.04);d=join(d,ell(q,(0,-.228,.560),(.092,.048,.044)),.03)
        return cut(d,ell(q,(0,-.168,.33),(.092,.040,.200)),.014)*f4(s.k['hk'])
    def solid(s,p):
        q=p.copy();q[...,0]=np.abs(q[...,0]);d=join(s.skull(q),s.body(q),.045)
        if hasattr(s,'bare'):      # troughs where bones lie open: (tree of points, how wide at each)
            near=np.abs(d)<.09;w=q[near]
            if len(w):t,wd=s.bare;e,i=t.query(w,distance_upper_bound=.14);k=np.isfinite(e);v=np.full(len(w),.2,f4);v[k]=(e[k]-wd[i[k]]).astype(f4);d[near]=cut(d[near],v,f4(.012))
        return d
    def open(s,P,R):s.proxy();s.bare=(cKDTree(P),np.asarray(R))
    def foot(s,p,front=True):      # a pillar's foot: four thick toes
        p=s.low(p);l=s.k['leg'];c=np.array([.260,0,.350] if front else [.250,0,-.485],f4);q=(p-c)/f4(l);d=ell(q,(0,.060,.0),(.108,.082,.112));d=join(d,path(q,[(0,.17,-.015),(0,.08,-.005)],[.098,.104]),.03)
        for a,r in TOES:t=np.radians(a);u=np.array([np.sin(t),0,np.cos(t)]);d=join(d,path(q,[tuple(u*.045+[0,.085,0]),tuple(u*r*.86+[0,.060,0]),tuple(u*r*1.06+[0,.034,0])],[.046,.043,.036]),.013)
        return np.maximum(d,-q[...,1])*f4(l)
    def nails(s):
        l=s.k['leg'];o=[]
        for f in (1,0):
            c=np.array([.260,0,.350] if f else [.250,0,-.485])
            for a,r in TOES:t=np.radians(a);u=np.array([np.sin(t),0,np.cos(t)]);o.append((f,c+l*(u*r*1.20+[0,.027,0]),u))
        return o
    def segs(s,_=None):
        J=s.J;a=lambda *v:np.array(v,float)+[0,s.k['up'],0];o=super().segs();o.update(hips=(a(0,.62,-.66),a(0,.68,-.42)),spine_01=(a(0,.64,-.30),a(0,.66,-.10)),spine_02=(a(0,.66,-.04),a(0,.66,.10)),chest=(a(0,.64,.18),a(0,.64,.32)),neck=(J['neck']*.85+J['chest']*.15,J['head']*.6+J['neck']*.4),head=(s.o((0,-.05,.05)),s.o((0,-.12,.50))))
        for S in 'LR':
            for n in (f'fore_{S}_4',f'hind_{S}_4'):o[n]=(J[n],J[n]+[0,-.05,.06])
        return o
    def follow(s,V,F=None,rounds=16):
        beast.segments=s.segs;beast.RAD.update(hips=.30,spine_01=.33,spine_02=.33,chest=.32,neck=.27,head=.20,fore_0=.16,fore_1=.15,fore_2=.115,fore_3=.10,fore_4=.10,hind_1=.18,hind_2=.125,hind_3=.095,hind_4=.10);return beast.follow(s,V,F,rounds)
    def proxy(s):
        if not hasattr(s,'_x'):v,f=sparse(s.solid,(-.56,.0,-.95),(.56,1.45,1.35),.021);W=s.follow(v,f);s._x=(cKDTree(v),W,v,f)
        return s._x
