# A bearded head as the carvers of the Aramaean gates cut one: a man's face from MakeHuman's body turned into a solid, with hair combed under a band,
# a roll of curls on the neck, and a beard of drilled curls set in rows. Everything is in a man's own measures (eyes at y .808, chin .70, face toward +z).
#   head(q)   the solid;  hair(q)  how far a place is from hair and beard (less than nothing inside);  look(q)  drawn curls and combed strands: height 0..1
from clay import *
from person import Person,man
from kit import tris as tri_
FACE={'nose/nose-hump-incr':.5,'nose/nose-scale-vert-incr':.45,'nose/nose-scale-depth-incr':.35,'nose/nose-width1-incr':.35,'eyebrows/eyebrows-trans-forward':.7,'eyebrows/eyebrows-trans-down':.15,'eyebrows/eyebrows-angle-down':.25,'cheek/*-cheek-bones-incr':.6,'cheek/*-cheek-volume-decr':.25,'head/head-rectangular':.4,'head/head-age-incr':.35,'eyes/*-eye-scale-incr':.55,'mouth/mouth-laugh-lines-in':.4,'mouth/mouth-lowerlip-volume-incr':.4,'chin/chin-width-incr':.4}
class Graven:
    def __init__(s,curl=.0124,soft=.0032,lid=0.):
        s.lid=lid
        P=Person(man(.55,.35,(.9,.1,0),FACE));V=P.S;F=np.array(tri_([[c[0] for c in q] for q in P.F['body']]));c=V[F].mean(1);F=F[(c[:,1]>.640)&(np.abs(c[:,0])<.12)]
        lip=(V[F].mean(1)[:,2]<.140)&(np.abs(V[F].mean(1)[:,1]-.75)<.02)&(np.abs(V[F].mean(1)[:,0])<.03)      # not the inside of the mouth
        s.f=flesh(V,F[~lip],n=200000,soft=soft);s.eyes=[]
        for q in 'lr':E=V[np.unique([k[0] for g in P.F[f'helper-{q}-eye'] for k in g])];s.eyes.append(((E.max(0)+E.min(0))/2,(E.max(0)-E.min(0)).max()/2))
        # the beard: rows of curls from ear to ear, and a long squared fall in front
        C=[];st=curl*1.46
        for i,y in enumerate(np.arange(.728,.556,-st)):
            w=np.interp(y,[.55,.62,.70,.74],[.046,.057,.068,.074]);n=max(2,int(round(2*w/st)));n+=(n+i)%2
            for x in np.linspace(-w,w,n):
                if y>.700 and abs(x)<.018:continue
                C.append((x,y+.004*np.cos(x*40),s.front(x,y)))
        for m in (1,-1):
            for a,(p0,p1,k) in enumerate((((.066,.742,.108),(.081,.822,.052),7),((.082,.735,.075),(.092,.800,.030),5),((.050,.742,.132),(.070,.765,.095),4))):
                for t in np.linspace(0,1,k):C.append(tuple((np.array(p0)*(1-t)+np.array(p1)*t)*[m,1,1]))
        s.C=np.array(C);s.r=curl;s.T=cKDTree(s.C)
        # the roll of curls low on his neck, and a lock before and behind each ear
        B=[]
        for j,y in enumerate((.740,.708,.676)):
            for a in np.linspace(-1.15,1.15,7 if j<2 else 6):B.append((np.sin(a)*(.108-.006*j),y,.005-np.cos(a)*(.118-.010*j)))
        s.B=np.array(B);s.TB=cKDTree(s.B)
    def front(s,x,y):return np.interp(y,[.55,.62,.68,.735],[.168,.172,.170,.152])-np.asarray(x)**2*7.5
    def hair(s,q):
        x=np.abs(q[...,0]);y,z=q[...,1],q[...,2];g=q.copy();g[...,0]=x
        top=np.minimum(ell(g,(0,.838,.038),(.0985,.096,.122)),join(ell(g,(0,.838,.038),(.0985,.096,.122)),ell(g,(0,.806,.028),(.103,.066,.116)),.012));open_=ell(g,(0,.775,.150),(.074,.105,.085));edge=.0030*np.cos(np.arctan2(x,z-.03)*30+y*60);d=cut(top-edge*smooth(-y,-.90,-.86),open_,.012)
        yb=.900-.22*(.15-z);band=np.abs(top-.001)-.0058;d=np.minimum(d,np.maximum(band,np.abs(y-yb)-.0085))
        n=np.minimum(cap(g,(.082,.80,-.02),(.090,.72,-.055),.034,.040),ell(g,(0,.735,-.055),(.100,.060,.060)));dB=s.TB.query(q.reshape(-1,3),workers=-1)[0].reshape(q.shape[:-1])-.0205;d=join(d,join(n,dB,.006),.010)
        return d
    def beard(s,q):
        x=np.abs(q[...,0]);y,z=q[...,1],q[...,2];g=q.copy();g[...,0]=x;w=np.interp(y,[.55,.62,.70,.74],[.046,.057,.068,.074]);zf=np.interp(y,[.55,.62,.68,.735],[.168,.172,.170,.152])-x*x*7.5
        d=np.maximum(np.maximum(x-w,np.abs(z-(zf-.030))-.026),np.maximum(y-.742,.550-y));d=join(d,cap(g,(.060,.735,.100),(.080,.815,.050),.020,.013),.012);dC=s.T.query(q.reshape(-1,3),workers=-1)[0].reshape(q.shape[:-1])-s.r;d=join(d,dC,.004)
        d=np.maximum(d,-(cap(g,(0,.7475,.170),(.014,.7470,.165),.0085,.007)));return np.minimum(d,path(g,[(.003,.7665,.172),(.018,.7620,.166),(.034,.7500,.151),(.046,.7360,.138)],[.0062,.0076,.0070,.0050]))
    def __call__(s,q):
        q=np.asarray(q,f4);sh=q.shape[:-1];d=s.f(q.reshape(-1,3).astype(float)).reshape(sh).astype(f4);d=np.maximum(d,ell(q,(0,.80,.035),(.16,.150,.21)))      # the neck stops inside his shoulders
       
        g=q.copy();g[...,0]=np.abs(g[...,0]);c=np.abs(s.eyes[0][0]);d=join(d,ell(g,(0,.752,.140),(.026,.012,.020)),.004);b=ell(g,c+[.0015,-.0005,.0035],(.0200,.0112,.0165));d=np.minimum(cut(d,ell(g,c+[.0015,-.0005,.016],(.0215,.0128,.012)),.003),b)      # wide blank eyes, each in a cut rim
        if s.lid:      # and a clear lid above and below
            o=c+[.0015,-.0005,.0155];d=join(d,path(g,[o+[x,.0100-.0125*(x/.0200)**2-.0006,-.0004*0-9.*x*x] for x in np.linspace(-.0205,.0205,7)],[.0016,.0026,.0031,.0033,.0031,.0026,.0016]),.0010);d=join(d,path(g,[o+[x,-.0092+.0105*(x/.0200)**2,-9.*x*x-.001] for x in np.linspace(-.0195,.0195,7)],[.0012,.0018,.0021,.0022,.0021,.0018,.0012]),.0010)
        return join(join(d,s.hair(q),.004),s.beard(q),.004)
    def look(s,q):
        """0..1 relief drawn on: a drilled spiral on every curl, combed strands on the crown. And how much of a place is hair"""
        dC,iC=s.T.query(q);dB,iB=s.TB.query(q);o=np.where((dC<dB)[:,None],q-s.C[iC],q-s.B[iB]);R=np.where(dC<dB,s.r,.0205);n=n_(np.where((dC<dB)[:,None],np.array([0,0,1.])+s.C[iC]*[6,0,0],s.B[iB]*[1,0,1]-[0,0,.0]));u=n_(np.cross([0,1.,0],n));v=np.cross(n,u);a,b=(o*u).sum(1),(o*v).sum(1);r=np.hypot(a,b)/R;sp=.5+.5*np.cos(r*9.5-np.arctan2(b,a)*np.where(q[:,0]>0,1,-1));sp=np.where(r<.2,1,sp)*np.where(np.minimum(dC-s.r,dB-.0205)<.006,1,.6)
        h1,h2=s.hair(q.astype(f4)),s.beard(q.astype(f4));is_=np.minimum(h1,h2)<.0018;crown=(h1<h2)&(q[:,1]>.765);w=np.arctan2(np.abs(q[:,0]),np.maximum(q[:,1]-.780,.004))+.030*np.sin(q[:,2]*80);st=.62*(.5+.5*np.cos(w*42))**.7+.38*(.5+.5*np.cos(w*126+3*np.sin(w*7)));part=np.exp(-(q[:,0]/.0035)**2)*smooth(q[:,1],.86,.90);band=np.exp(-((q[:,1]-(.900-.22*(.15-q[:,2])))/.0095)**4);st=np.clip((.22+.78*st-.5*part)*(1-band)+band*.85,0,1)      # parted in the middle and combed back in waves, under a plain band
        return np.where(crown,st,sp),is_*1.
