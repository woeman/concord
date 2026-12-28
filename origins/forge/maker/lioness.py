# The head of a lioness for a figure that stands on two legs: carved from beast.py's lion, with fur painted along the way it grows.
from rags import *
EYE=np.array([.0500,.054,.1385])      # where her eye sits, in her own numbers
class Lioness:
    """at: where the skull sits; k: how large; nose: how long the muzzle is; neck: points and radii of the neck it stands on, highest first"""
    def __init__(s,at,k=1.15,nose=.82,neck=None,turn=None,wide=1.):
        s.at,s.k,s.nose,s.neck,s.wide=np.array(at,float),k,nose,neck,wide;s.R=np.eye(3) if turn is None else turn
    def q(s,p):return ((np.asarray(p,float)-s.at)@s.R/s.k/[s.wide,1,1])      # her own numbers: x to the side, y up, z to the nose
    def w(s,q):return s.at+(np.asarray(q,float)*s.k*[s.wide,1,1])@s.R.T
    def slit(s,a):      # the opening between her lids: below zero inside. Long, narrow, the outer corner a little higher
        v=a-EYE;t=np.array([.93,.075,-.33]);t/=np.linalg.norm(t);u=np.array([-.12,.985,.12]);l=v@t;h=v@u-.0010;return (np.sqrt((l/.0205)**2+(h/np.where(h>0,.0030,.0048))**2)-1)*.0075,v
    def head(s,p):      # measured from the painting: a broad flat crown, a long straight nose, a deep square muzzle
        q=s.q(p);a=q.copy();a[:,0]=np.abs(a[:,0]);z=a[:,2];a[:,2]=np.where(z>.12,.12+(z-.12)/s.nose,z);a=a.astype(np.float32);e=lambda c,r:ell(a,c,r);c_=lambda P_,R_:path(a,P_,R_)
        d=join(e((0,.040,.000),(.106,.100,.122)),e((.030,.088,.070),(.066,.046,.074)),.03);d=join(d,e((.074,.016,.056),(.040,.060,.070)),.035);d=join(d,e((.046,-.044,.080),(.044,.046,.070)),.04)
        d=join(d,c_([(.014,.086,.112),(.018,.034,.180),(.018,.002,.236)],[.042,.034,.026]),.022);d=join(d,c_([(.036,.004,.130),(.042,-.030,.190)],[.046,.038]),.024)
        d=join(d,e((.042,-.035,.214),(.042,.034,.046)),.012);d=join(d,e((.046,-.046,.196),(.030,.026,.046)),.012)
        d=join(d,c_([(0,-.007,.260),(.029,-.004,.246)],[.0150,.0105]),.006);d=join(d,c_([(0,-.012,.262),(0,-.034,.256)],[.012,.006]),.006)
        d=cut(d,c_([(.017,-.013,.274),(.034,-.006,.254)],[.0055,.0045]),.004);d=cut(d,c_([(0,-.030,.270),(0,-.052,.262)],[.0026,.0030]),.007);d=join(d,c_([(.036,.004,.150),(.044,-.018,.200)],[.040,.034]),.02)
        d=join(d,c_([(.016,.070,.166),(.042,.079,.156),(.082,.078,.112)],[.0175,.0185,.0120]),.010);d=cut(d,c_([(0,.140,.105),(0,.098,.158),(0,.066,.186)],[.006,.007,.003]),.016);d=cut(d,c_([(.019,.062,.176),(.029,.046,.186)],[.004,.004]),.010)
        d=join(d,e(EYE-[0,0,.004],(.0235,.0205,.0235)),.007);d=join(d,c_([(.034,.036,.166),(.054,.033,.160),(.076,.040,.134)],[.006,.007,.006]),.008)      # lids, and the ridge of the cheek under them
        pass
        for i in range(3):d=cut(d,c_([(.026+.004*i,-.030-.010*i,.262-.004*i),(.050,-.030-.009*i,.244),(.070,-.027-.008*i,.206)],[.0010,.0016,.0010]),.004)
        E=np.array([.112,.118,-.004]);d=join(d,c_([(.078,.082,-.004),(.104,.108,-.006)],[.034,.036]),.02);d=join(d,e(E,(.044,.046,.024)),.014);d=cut(d,c_([(.092,.092,.030),(.113,.120,.026)],[.020,.029]),.008)
        sl,_=s.slit(a);d=np.where((z>.08)&(np.abs(a[:,1]-.054)<.03),cut(d,np.where(z>.08,sl,1.),.0012),d)
        d=cut(d,c_([(0,-.078,.03),(0,-.070,.232)],[.020,.009]),.006)*s.k*.85
        if s.neck:d=join(d,path(np.asarray(p,float),*s.neck),.05)
        return d
    def jaw(s,p):
        q=s.q(p);a=q.copy();a[:,0]=np.abs(a[:,0]);z=a[:,2];a[:,2]=np.where(z>.12,.12+(z-.12)/s.nose,z);a=a.astype(np.float32);d=path(a,[(.054,-.052,.050),(.038,-.072,.130),(.018,-.080,.200)],[.034,.029,.024]);d=join(d,ell(a,(0,-.077,.207),(.031,.028,.035)),.014);d=join(d,path(a,[(0,-.090,.208),(0,-.103,.200)],[.022,.014]),.012);d=join(d,ell(a,(0,-.092,.12),(.052,.026,.09)),.02)
        return cut(d,path(a,[(0,-.060,.05),(0,-.0560,.215)],[.018,.0065]),.006)*s.k*.85
    def carve(s,faces=(9000,1500),step=.0052):
        lo,hi=np.array([-.19,-.17,-.15])*s.k,np.array([.19,.19,.36])*s.k;c=np.array([[x,y,z] for x in (lo[0],hi[0]) for y in (lo[1],hi[1]) for z in (lo[2],hi[2])])@s.R.T+s.at;a,b=c.min(0),c.max(0)
        if s.neck:n=np.array(s.neck[0]);r=max(s.neck[1])+.02;a=np.minimum(a,n.min(0)-r);b=np.maximum(b,n.max(0)+r)
        s.H=carve(s.head,a,b,step,faces[0]);s.Jw=carve(s.jaw,a,b,step,faces[1]);return s.H,s.Jw
    def eye(s):return [s.w([m*EYE[0],EYE[1],EYE[2] if EYE[2]<.12 else .12+(EYE[2]-.12)*s.nose]) for m in (1,-1)],s.k*.0205
    def fur(s,N,tone,pale,dark,seed=3,skin=None):      # the picture: colour, height
        NZ=[Noise(seed*9+i) for i in range(4)]
        def look(p,n):
            q=s.q(p);x,y,z=np.abs(q[:,0]),q[:,1],q[:,2];zz=np.where(z>.12,.12+(z-.12)/s.nose,z);A=np.c_[x,y,zz];nk=smooth(-y,.10,.17)*(zz<.15)
            v=A-[0,-.005,.30];r=np.linalg.norm(v,axis=1);a=np.arctan2(q[:,1]+.005,q[:,0]);b=np.arctan2(np.hypot(v[:,0],v[:,1]),-v[:,2])      # hair runs back from the nose
            st=NZ[0](np.c_[np.cos(a)*b*46,np.sin(a)*b*46,r*8],1.)*.5+NZ[1](np.c_[np.cos(a)*b*95,np.sin(a)*b*95,r*17],1.)*.6;sn=NZ[2](np.c_[q[:,0]*80,q[:,1]*9,q[:,2]*80],1.);st=st*(1-nk)+sn*nk;big=NZ[3](q,8.,3);g=lambda c,w:np.exp(-(((A-c)/w)**2).sum(1))
            c=tone*(1+.09*big+.085*st)[:,None]
            sh=np.clip(.48*np.exp(-(x/.010)**2)*smooth(y,.065,.10)*(zz>.0)+.80*smooth(x,.058,.100)*smooth(.105-y,.0,.05)+.45*smooth(-y,.045,.075)*smooth(.175-zz,0,.07)+.28*g((.022,.066,.168),(.013,.020,.03))+.60*g((.029,.010,.19),(.012,.036,.06))+.50*smooth(y,.094,.14),0,.75)[:,None];c=c*(1-sh*np.array([.52,.59,.62]))      # shadow: the line of the crown, the sides, beside the nose
            pl=.80*g((.050,.029,.150),(.026,.0085,.04))+.50*g((.040,.094,.145),(.022,.009,.04))+.62*g((.036,-.040,.226),(.034,.020,.05))+.42*smooth(-y,.066,.080)*smooth(.045-x,0,.025)*smooth(zz,.10,.16)+.35*g((.0,.02,.19),(.012,.030,.06));pl=np.clip(pl*(1+.22*st),0,1)[:,None];c=c*(1-pl)+pale*(1+.08*st)[:,None]*pl
            sl,_=s.slit(A);ln=(1-smooth(sl,.0020,.0068))*(zz>.09)*(np.abs(y-.054)<.03);sk=np.exp(-(np.maximum(sl,0)/.013)**2)*(zz>.09)*smooth(.045-np.abs(y-.054),0,.025)*.60;tear=np.exp(-((x-.029-.20*(y-.030))/.0042)**2)*smooth(y,.012,.026)*smooth(.052-y,0,.008)*(zz>.15)*.45
            ns=smooth(np.maximum(1-np.linalg.norm((A-[0,-.005,.258])/[.039,.017,.030],axis=1),1-np.linalg.norm((A-[0,-.022,.260])/[.015,.018,.022],axis=1)),-.02,.14);lip=np.exp(-((y+.0665-.16*np.maximum(x-.030,0))/.0072)**2)*(x<.076)*smooth(zz,.12,.17);wh=np.exp(-((((y+.030+.010*np.sin(x*60))*100)%1-.5)/.17)**2)*np.exp(-((((x+zz)*90)%1-.5)/.18)**2)*(x>.026)*(x<.066)*(y<-.026)*(y>-.056)*(zz>.2);ear=np.exp(-(np.linalg.norm((A-[.106,.110,.012])/[.032,.036,.026],axis=1))**4)*.66
            c=c*(1-ns[:,None])+G_(84,52,44)*(1.12+.10*big-.5*smooth(-y,.008,.026))[:,None]*ns[:,None];dk=np.clip(np.maximum.reduce([.97*ln,tear,.86*lip,.50*wh,ear*(1-.25*st),sk]),0,.97)[:,None];c=c*(1-dk)+dark*dk
            if skin is not None:t=smooth(-q[:,1],*skin[1])[:,None];c=c*(1-t)+skin[0]*(1+.05*big)[:,None]*t;st=st*(1-t[:,0])
            return np.clip(c,0,1),(.0006*st+.0006*big)*(1-.8*ns)*(1-np.clip(ln,0,1)),None
        return look
    def place(s,FG,key,W,tone,pale=None,dark=None,n=1024,size=640,bumps=512,seed=3,skin=None,iris=None,light=None,whiskers=5,jawbone='jaw',headbone='head',eyes=True):      # W(points): weights for head and neck
        pale=G_(222,198,164) if pale is None else pale;dark=G_(38,20,14) if dark is None else dark;(hv,hf),(jv,jf)=s.H,s.Jw;hn,jn=facing(s.head,hv,.0022),facing(s.jaw,jv,.0022)
        V=np.vstack([hv,jv]);F=np.vstack([hf,jf+len(hv)]);N=np.vstack([hn,jn]);w=np.vstack([W(hv),FG.bone(jawbone,len(jv))]);grow=lambda X:s.at+(X-s.at)*(1+.9*smooth(s.q(X)[:,2:3],.0,.10)*smooth(s.q(X)[:,1:2],-.17,-.10))      # the face gets the larger share of the picture
        m,i,uv=coat(FG,key,V,F,w,N,s.fur(N,tone,pale,dark,seed,skin),n,size,bumps,boost=grow,rough=.82,cav=60);c=np.ones(3) if light is None else light(s.q(V[m]));FG.put('hide|'+key,V[m],i,uv,w[m],c,N[m])
        if not eyes:return
        f=FG.tag+'-iris';k=256;g=np.stack(np.meshgrid(np.linspace(-1,1,k),np.linspace(-1,1,k)),-1);r=np.hypot(g[...,0],g[...,1]);a=np.arctan2(g[...,1],g[...,0]);fib=np.interp(a%6.283,np.linspace(0,6.283,180),np.random.default_rng(4).random(180));ir=.80;I=(G_(214,146,46) if iris is None else iris)*(.70+.5*fib[...,None])*(1.15-.55*smooth(r,.40,ir))[...,None]*(1-.92*smooth(r,ir-.12,ir))[...,None];e=np.where((r>ir)[...,None],G_(60,40,30),I)*(smooth(r,.20,.25)[...,None]*.97+.03)*(1-.55*smooth(-g[...,1],.05,.7))[...,None];gl=np.exp(-(((g[...,0]+.22)/.10)**2+((g[...,1]+.26)/.10)**2)**2)[...,None];save(e*(1-gl)+gl,f+'-c.png');FG.tex['iris']=dict(c=f+'-c.png',rough=.10,metal=0,size=128)
        ec,er=s.eye()
        for c_,m_ in zip(ec,(1,-1)):
            v,q=boss(er,320,1.);look=n_(s.R@np.array([m_*.10,-.03,1.]));u=n_(np.cross([0,1,0],look));t=np.cross(look,u);uv=np.c_[v@u,-(v@t)]/(er*.92)*.5+.5;uv[v@look<0]=(.99,.5);FG.put('silk|iris',v+c_,q,np.clip(uv,0,1),FG.bone(headbone,len(v)),np.ones(3)*1.0)
        r=np.random.default_rng(5)
        for m_ in (1,-1):
            for q0,q1,rr,bn in (([.0220,-.046,.218],[.0225,-.076,.212],.0074,headbone),([.0150,-.076,.206],[.0165,-.050,.206],.0060,jawbone)):
                z_=lambda q:s.w([m_*q[0],q[1],.12+(q[2]-.12)*s.nose]);A_,B_=z_(q0),z_(q1);X,F_,U,N_=tube(bez([A_,(A_+B_)/2+s.R@np.array([0,0,.003]),B_],6),np.array([1,.95,.8,.6,.35,.05])*rr*s.k,7);FG.put('silk|grain',X,F_,U*.3,bn,G_(238,226,200),N_)
            for j in range(whiskers):
                a=s.w([m_*(.056+.005*(j%2)),-.030-.007*j,.12+.095*s.nose]);d=n_(s.R@np.array([m_*1.,.16-.13*j+r.normal()*.05,.12+r.normal()*.1]));L=s.k*r.uniform(.12,.17);C=np.array([a-d*.004,a+d*L*.5+[0,.004,0],a+d*L-[0,.012,0]]);X,F_,U,N_=tube(bez(C,5),np.array([.0010,.0010,.0008,.0006,.0002])*s.k*1.1,3);FG.put('silk|hair',X,F_,U,headbone,G_(200,180,150)*.8,N_)
