# A rat's body on the joints of cattle.py, so prowl.py can move it: a high round back, short bent legs, a long wedge of a head, naked hands, and a thick tail that lies along the ground. rat.py dresses it.
from cowhide import *
MURID=dict(girth=1.,leg=1.,head=(0,.865,.36),tilt=13.,hk=1.14,seed=6,open=0.)
DRAWN=1.0      # how far the face is drawn out in front of the eyes
EARN=n_(np.array([.66,.16,.74]));EARU=n_(np.array([.42,.70,-.58]));EARU=n_(EARU-EARN*(EARU@EARN));EARC=np.array([.080,.074,-.022])      # which way an ear faces, which way it stands, and where it grows
class Murid(Cattle):
    def __init__(s,look={}):
        super().__init__({**MURID,**look});H=s.H;a=lambda n,*p:s.J.__setitem__(n,np.array(p,float))
        for n,p in dict(hips=(0,.60,-.40),spine_01=(0,.66,-.20),spine_02=(0,.66,.0),chest=(0,.62,.16)).items():a(n,*p)
        a('neck',0,.5*(.64+H[1]-.06),.5*(.24+H[2]-.02));a('head',*(H+s.R@np.array([0,-.04,-.02])));a('jaw',*s.o((0,-.060,.050)))
        for i,p in enumerate([(0,.33,-.60),(0,.15,-.80),(.05,.062,-1.02),(.22,.052,-1.17),(.43,.048,-1.15)]):a(f'tail_{i+1}',*p)
        s.tip=(.60,.050,-.93)
        for S,m in (('L',1),('R',-1)):
            for n,p in dict(fore_0=(.10,.70,.20),fore_1=(.190,.54,.26),fore_2=(.225,.34,.165),fore_3=(.215,.105,.340),fore_4=(.217,.045,.385),hind_1=(.14,.60,-.37),hind_2=(.245,.375,-.15),hind_3=(.215,.120,-.50),hind_4=(.225,.040,-.345)).items():b,i=n.split('_');a(f'{b}_{S}_{i}',p[0]*m,p[1],p[2])
    # The head is drawn short and then drawn out: everything on it, teeth and whiskers too, goes through i and o, so it all stays together.
    def o(s,p):
        p=np.array(p,float);z=p[...,2].copy();t=smooth(z,-.02,.16);p[...,0]=p[...,0]*(1-.06*t);p[...,2]=np.where(z>.06,.06+(z-.06)*DRAWN,z);return super().o(p)
    def i(s,p):
        q=np.array(super().i(p));z=q[...,2];z=np.where(z>.06,.06+(z-.06)/DRAWN,z).astype(q.dtype);t=smooth(z,-.02,.16);q[...,0]=q[...,0]/(1-.06*t);q[...,2]=z;return q
    def lines(s):return s
    def body(s,q):
        k=s.k;g=k['girth'];l=k['leg'];P=lambda *a:path(q,*a);E=lambda *a:ell(q,*a);J=join;H=s.H
        d=E((0,.635,-.29),(.320*g,.350,.450));d=J(d,E((0,.560,.15),(.250*g,.300,.330)),.14);d=J(d,P([(0,.80,-.46),(0,.885,-.26),(0,.80,.0),(0,.735,.20)],[.12,.125,.13,.12]),.11)      # low at the shoulder, and rising all the way to the hips
        d=J(d,P([(0,.66,.20),(0,(.70+H[1])/2,(.26+H[2])/2),tuple(H+[0,-.02,.0])],[.225*g,.190,.135]),.10);d=J(d,E((0,.50,.33),(.115*g,.130,.100)),.08)      # a neck as thick as the head, and the breast
        d=J(d,E((.225*g,.440,-.285),(.140*l,.285,.235)),.07);d=J(d,E((.255*g,.375,-.170),(.090*l,.130,.110)),.06)      # the great haunch
        d=J(d,P([(.238,.345,-.175),(.222,.225,-.36),(.216,.125,-.485)],[.090*l,.068*l,.045*l]),.04);d=J(d,P([(.216,.125,-.490),(.218,.070,-.440)],[.038*l,.036*l]),.02)
        d=J(d,E((.170*g,.540,.225),(.110*l,.205,.150)),.05);d=J(d,P([(.190,.52,.27),(.225,.345,.175)],[.105*l,.080*l]),.05)      # shoulder and arm
        d=J(d,P([(.226,.345,.170),(.222,.22,.262),(.216,.110,.338)],[.088*l,.066*l,.043*l]),.03);d=J(d,E((.228,.335,.125),(.034,.045,.036)),.025)
        d=J(d,P([(0,.44,-.55),(0,.34,-.64)],[.120,.078]),.09)      # where the tail begins
        for a,b,ra,rb,kk in (((.265*g,.58,-.36),(.290*g,.36,-.24),.075,.050,.05),((.205*g,.68,.16),(.245,.44,.235),.062,.045,.05)):d=J(d,cap(q,a,b,ra*l,rb*l),kk)
        d=cut(d,P([(.385*g,.36,-.02),(.375*g,.55,-.03),(.30*g,.76,-.05)],[.034,.030,.010]),.13)      # the hollow between arm and haunch
        return d
    def skull(s,p):
        q=s.i(p);q[...,0]=np.abs(q[...,0]);E=lambda *a:ell(q,*a);P=lambda *a:path(q,*a);J=join
        d=E((0,-.008,.010),(.104,.084,.135));d=J(d,E((.058,-.052,.075),(.058,.066,.105)),.045)      # skull and full cheeks
        d=J(d,P([(0,-.010,.09),(0,-.020,.20),(0,-.028,.310)],[.092,.079,.058]),.05);d=J(d,P([(.040,-.056,.15),(.033,-.056,.27)],[.058,.049]),.035);d=J(d,P([(0,.030,.12),(0,.012,.22),(0,.000,.300)],[.050,.044,.033]),.04)      # one long wedge
        d=J(d,E((.030,-.050,.318),(.039,.039,.054)),.018);d=J(d,E((0,-.020,.366),(.031,.025,.026)),.012);d=J(d,E((.016,-.028,.366),(.013,.013,.014)),.006)      # whisker pads and nose
        d=cut(d,P([(.010,-.028,.392),(.022,-.024,.374)],[.0045,.0065]),.004);d=cut(d,cap(q,(0,-.042,.394),(0,-.094,.376),.0035,.0085),.008)      # nostrils, and the split lip
        d=J(d,P([(.030,.036,.170),(.058,.042,.140),(.084,.036,.095)],[.014,.017,.016]),.024)      # a low brow
        d=cut(d,E((.080,.018,.146),(.027,.022,.031)),.010);d=J(d,P([(.050,.012,.186),(.072,.037,.164),(.098,.037,.116)],[.0055,.0080,.0060]),.008);d=J(d,P([(.052,.006,.186),(.079,-.007,.160),(.100,.018,.116)],[.0045,.0060,.0050]),.006)      # a small slanting eye, half closed under a heavy lid
        if s.k.get('fierce',0):d=J(d,P([(.018,.014,.205),(.046,.027,.184),(.078,.043,.146),(.100,.050,.090)],[.010,.014,.014,.010]),.012)      # a frown that comes down over the eye
        d=J(d,P([(.070,-.012,.20),(.088,-.022,.12),(.096,-.030,.05)],[.014,.022,.024]),.025)
        for i in range(4):d=cut(d,P([(.050-.002*i,-.034-.011*i,.352-.012*i),(.062,-.036-.011*i,.310),(.066,-.036-.010*i,.262)],[.0012,.0022,.0012]),.005)
        d=cut(d,E((0,-.104,.210),(.034,.030,.130)),.010)      # the roof of the mouth
        c=EARC.astype(f4);n=EARN.astype(f4);u=EARU.astype(f4);v=np.cross(n,u).astype(f4);r=q-c;e=np.stack([r@u,r@v,r@n],-1);er=ell(e,(.028,0,.002),(.045,.035,.011));er=cut(er,ell(e,(.031,0,.014),(.037,.028,.0155)),.004);d=J(d,er,.012)      # a thin round cup of an ear
        return d*f4(s.k['hk'])
    def jaw(s,p):
        q=s.i(p);q[...,0]=np.abs(q[...,0]);d=path(q,[(.052,-.088,.045),(.038,-.120,.15),(.018,-.118,.275)],[.046,.043,.033]);d=join(d,ell(q,(0,-.112,.13),(.050,.030,.10)),.02);return cut(d,path(q,[(0,-.070,.10),(0,-.076,.29)],[.020,.012]),.008)*f4(s.k['hk'])
    def foot(s,p,front=True):      # a thin naked hand with long fingers; behind, a long flat foot
        l=s.k['leg'];c=np.array([.217,0,.372] if front else [.224,0,-.350],f4);q=(p-c)/f4(l);d=ell(q,(0,.037,.0),(.050,.032,.052))
        d=join(d,path(q,[(0,.085,-.030),(0,.045,-.005)],[.036,.036]) if front else path(q,[(-.006,.075,-.135),(-.004,.042,-.075),(0,.038,-.01)],[.037,.034,.036]),.02)
        for x,z in (((-.052,.070),(-.019,.105),(.019,.108),(.054,.078)) if front else ((-.054,.066),(-.028,.100),(.0,.112),(.030,.102),(.056,.066))):d=join(d,path(q,[(x*.55,.044,.022),(x*.86,.047,.022+z*.45),(x*1.05,.017,.022+z*.88)],[.0185,.0165,.0125]),.008);d=join(d,ell(q,(x*.86,.049,.022+z*.45),(.018,.016,.016)),.006)
        return np.maximum(d,-q[...,1])*f4(l)
    def claws(s):      # where each claw starts, and where it ends
        l=s.k['leg'];o=[]
        for f in (1,0):
            c=np.array([.217,0,.372] if f else [.224,0,-.350])
            for x,z in (((-.052,.070),(-.019,.105),(.019,.108),(.054,.078)) if f else ((-.054,.066),(-.028,.100),(.0,.112),(.030,.102),(.056,.066))):o.append((f,[c+l*np.array(v) for v in ((x*1.03,.020,.022+z*.84),(x*1.10,.022,.022+z*1.02),(x*1.16,.002,.022+z*1.24))]))
        return o
    def segs(s,_=None):
        J=s.J;a=lambda *v:np.array(v,float);o=super().segs();o.update(hips=(a(0,.55,-.54),a(0,.60,-.32)),spine_01=(a(0,.60,-.24),a(0,.62,-.08)),spine_02=(a(0,.60,-.03),a(0,.60,.10)),chest=(a(0,.56,.16),a(0,.56,.30)),neck=(J['neck']*.9+a(0,.06,.02),J['head']*.7+J['neck']*.3));return o
    def proxy(s):
        if not hasattr(s,'_x'):v,f=sparse(s.solid,(-.48,.0,-.85),(.48,1.30,1.05),.018);W=s.follow(v,f);s._x=(cKDTree(v),W,v,f)
        return s._x
