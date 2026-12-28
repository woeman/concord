# Trees, rock and rope for any figure: gnarled wood, foliage cut from one picture, stones that break in flat planes, and rope laid in three strands.
from cowhide import *
from PIL import Image,ImageDraw
from scipy.spatial import ConvexHull
from scipy.spatial.transform import Rotation as Rt
def noise2(r,n):return lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(n,n)),s_,mode='wrap'))
def barkpicture(FG,name='bark',base=(128,96,66),deep=(46,33,25),n=512,seed=31,moss=0.):      # v runs along the wood: long ridges, split by cracks
    r=np.random.default_rng(seed);g=noise2(r,n);a=g((34,2.6));b=g((60,6));f=g((9,1));k=g(26);rid=np.abs(a+.5*b);crack=np.exp(-(rid/.20)**2);h=.8*np.clip(rid,0,1.6)+.25*f+.2*k
    c=np.ones((n,n,3))*G_(*base)*(1+.13*f+.10*k+.10*np.clip(rid,0,2))[...,None];c=mixc(c,G_(*deep),np.clip(crack*.85,0,1));c=mixc(c,G_(176,146,110),np.clip(rid-1.1,0,1)*.45)
    if moss:c=mixc(c,G_(104,112,56),smooth(k+.35*g(5),.4,1.5)*moss)
    T=FG.tag+'-'+name;save(np.clip(c,0,1),T+'-c.png');save(bumpmap(nd.gaussian_filter(h,.7),2.2),T+'-n.png');FG.tex[name]=dict(c=T+'-c.png',n=T+'-n.png',rough=.86,metal=0,size=n//2,bumps=n//2)
def leafpicture(FG,name='foliage',n=512,seed=5,cols=((70,88,42),(104,114,54),(146,134,68),(86,100,48))):      # four sprigs of small leaves, one in each quarter, cut out. Unlit: a court's gold rim would turn every leaf to gold
    r=np.random.default_rng(seed);im=Image.new('RGBA',(n,n),(74,86,40,0));D=ImageDraw.Draw(im);h=n//2
    for q in range(4):
        ox,oy=(q%2)*h,(q//2)*h;L=[]
        def twig(p,a,l,d):
            e=p+np.array([np.cos(a),np.sin(a)])*l;D.line([ox+p[0]*h,oy+p[1]*h,ox+e[0]*h,oy+e[1]*h],fill=(86,64,42,255),width=max(2,int(h*.016*(d+1))))
            for i in range(5):t=.25+.75*i/4;L.append((p+(e-p)*t,a+(1 if i%2 else -1)*r.uniform(.5,1.1)))
            if d:
                for s in (-1,1):twig(p+(e-p)*r.uniform(.45,.9),a+s*r.uniform(.5,.9),l*r.uniform(.55,.7),d-1)
        twig(np.array([.5,.97]),-np.pi/2+r.uniform(-.1,.1),.52,2)
        for p,a in sorted(L,key=lambda v:-v[0][1]):
            l=r.uniform(.085,.135);d=np.array([np.cos(a),np.sin(a)]);s=np.array([-d[1],d[0]]);w=l*.30;P=[p,p+d*l*.35+s*w,p+d*l*.75+s*w*.8,p+d*l,p+d*l*.75-s*w*.8,p+d*l*.35-s*w];P=[(float(np.clip(x,.012,.988))*h+ox,float(np.clip(y,.012,.988))*h+oy) for x,y in P]
            c=np.array(cols[r.integers(len(cols))])*r.uniform(.72,1.20);D.polygon(P,fill=tuple(int(min(255,v)) for v in c)+(255,));D.line([P[0],P[3]],fill=tuple(int(min(255,v*1.25)) for v in c)+(255,),width=max(1,h//130))
    f=FG.tag+'-'+name+'-c.png';im.save(f);FG.tex[name]=dict(c=f,unlit=1,mask=1,cut=.45,size=n//2)
def cloud(put,c,r,n,W,seed,size=.13,flat=.62,tone=(1.,1.,1.),mat='silk|foliage'):      # a head of leaves round c: every card is lit as part of one round mass, dark within and below
    g=np.random.default_rng(seed);P=[];F=[];U=[];N=[];K=[];c=np.asarray(c,float);r=np.asarray(r,float)*np.ones(3)
    for i in range(n):
        y=1-2*(i+.5)/n;a=i*2.39996;d=np.array([np.sqrt(1-y*y)*np.cos(a),y,np.sqrt(1-y*y)*np.sin(a)]);rr=g.uniform(.62,1.02);p=c+d*r*rr*[1,1 if y>0 else flat,1];ax=n_(d+g.normal(size=3)*.55+[0,.25,0]);t=n_(np.cross(ax,g.normal(size=3)));s=size*g.uniform(.8,1.3);q=g.integers(4);u0,v0=(q%2)*.5,(q//2)*.5;o=len(P)
        for x_,y_ in ((-1,0),(1,0),(1,1),(-1,1)):P.append(p+t*x_*s*.5+ax*(y_-.35)*s);U.append((u0+.25+x_*.245,v0+.495-y_*.49));N.append(n_(d*1.+(P[-1]-c)/r*.6+[0,.35,0]));K.append((.42+.58*smooth(np.array(rr*.5+.5*y),-.1,.85))*g.uniform(.86,1.12))
        F+=[(o,o+1,o+2),(o,o+2,o+3)]
    put(mat,np.array(P),np.array(F),np.array(U),W,np.array(K)[:,None]*np.asarray(tone,float),np.array(N))
def wood(put,pts,rad,W,mat='hide|bark',n=None,sides=10,strands=0,twist=0.,tone=np.ones(3),rep=2.4,rough=.10):      # a trunk, bough or root. W: weights of a point array, or one row
    c=curve(pts,n or max(5,int(np.linalg.norm(np.diff(np.array(pts,float),axis=0),axis=1).sum()/.05)));t=np.linspace(0,1,len(c));R=np.interp(t,np.linspace(0,1,len(rad)),rad);f=(lambda v,a:.20*np.cos(strands*a+twist*v)+rough*np.sin(5*a-9*v)) if strands else (lambda v,a:rough*np.sin(3*a+11*v)+rough*.6*np.sin(2*a-23*v));P,F,U,N=tube(c,R,sides,f);Lg=np.linalg.norm(np.diff(c,axis=0),axis=1).sum()
    sh=1. if not strands else (.74+.26*np.cos(strands*U[:,0]*6.283+twist*U[:,1]))[:,None];put(mat,P,F,np.c_[U[:,0]*2+twist*U[:,1]/6.283,U[:,1]*Lg*rep],W(P) if callable(W) else W,np.asarray(tone)*np.ones((len(P),1))*sh,N);return c
def rockpicture(FG,name='rock',base=(150,134,112),n=512,seed=8):
    r=np.random.default_rng(seed);g=noise2(r,n);a,b,k,f=g(3),g(9),g(34),g(1);cr=np.abs(b+.45*a+.4*k);v=np.exp(-(cr/.07)**2);c=np.ones((n,n,3))*G_(*base)*(1+.07*f+.09*a+.10*k)[...,None];c=mixc(c,G_(92,80,66),np.clip(-b*.45,0,1)*.5);c=mixc(c,G_(60,50,42),v*.75);c=mixc(c,G_(184,166,136),np.clip(k-.4,0,1)*.4);h=.35*a+.5*b-.9*v+.15*f
    T=FG.tag+'-'+name;save(np.clip(c,0,1),T+'-c.png');save(bumpmap(nd.gaussian_filter(h,.6),1.7),T+'-n.png');FG.tex[name]=dict(c=T+'-c.png',n=T+'-n.png',rough=.88,metal=0,size=n//2,bumps=n//2)
def rock(put,c,size,W,seed,up=(0,1,0),n=20,moss=.8,mat='hide|rock',rep=2.2,turn=None,tone=1.):      # one stone with sharp planes and worn edges, mossy on top
    g=np.random.default_rng(seed);v=n_(g.normal(size=(n,3)));v=np.sign(v)*np.abs(v)**.72;v=v/np.abs(v).max()*np.asarray(size,float)*.5
    if turn is not None:v=v@turn.T
    H=ConvexHull(v);F=orient(v,H.simplices);T_=v[F];fn=n_(np.cross(T_[:,1]-T_[:,0],T_[:,2]-T_[:,0]));vn=np.zeros_like(v)
    for k in range(3):np.add.at(vn,F[:,k],fn)
    vn=n_(vn);P=[];N=[];U=[];K=[];tn=tone*g.uniform(.84,1.14)
    for f,n0 in zip(F,fn):
        ax=np.argmax(np.abs(n0));o=[i for i in range(3) if i!=ax];up_=max(0,n0[1])
        for i in f:P.append(c+v[i]);N.append(n_(n0*.72+vn[i]*.28));U.append((c+v[i])[o]*rep+seed*.37);K.append(mixc(np.ones(3)[None]*tn*(.80+.24*n0[1]),G_(150,156,84)[None],np.array([moss*np.clip(up_*1.3-.35+.25*np.sin(seed*3.+i),0,1)]))[0])
    put(mat,np.array(P),np.arange(len(P)).reshape(-1,3),np.array(U),W,np.array(K),np.array(N))
def rope(put,pts,r,W,tone=(1.,.80,.52),mat='silk|rope',lay=26.,sides=9,closed=False,fray=False):      # three strands. W: a row, or a function of points
    c=np.array(pts,float);k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))];n=max(6,int(k[-1]/(r*1.5)));t=np.linspace(0,k[-1],n);C=np.stack([np.interp(t,k,c[:,i]) for i in range(3)],1);C=nd.gaussian_filter1d(C,1.,axis=0,mode='wrap' if closed else 'nearest')
    if closed:C[-1]=C[0]
    tw=k[-1]/r/2.6;P,F,U,N=tube(C,np.full(n,r),sides,lambda v,a:.17*np.cos(3*a+v*tw),cap=not closed);s=.70+.36*np.cos(3*U[:,0]*6.283+U[:,1]*tw);put(mat,P,F,U*[1,k[-1]*8],W(P) if callable(W) else W,np.asarray(tone)*s[:,None],N);return C
def lashing(put,c,axis,ro,r,turns,W,**kw):      # rope wound round a horn or beam at c
    ax=n_(np.asarray(axis,float));u=n_(np.cross(ax,[.1,.3,1.]));v=np.cross(ax,u);t=np.linspace(0,1,int(turns*16)+1);return rope(put,[c+ax*(q-.5)*turns*r*1.9+(u*np.cos(q*turns*6.283)+v*np.sin(q*turns*6.283))*(ro+r*.7) for q in t],r,W,**kw)
def tassel(put,p,d,L,r,W,seed=0,tone=(1.,.80,.52),n=9):      # the frayed end of a rope
    g=np.random.default_rng(seed);SMk=[]
    for i in range(n):a=i/n*6.283;e=n_(np.cross(d,[.3,.2,1.]));s=e*np.cos(a)+np.cross(d,e)*np.sin(a);l=L*g.uniform(.7,1.1);P,F,U,N=tube([p,p+d*l*.4+s*r*1.1,p+d*l+s*r*g.uniform(.8,2.)],[r*.45,r*.42,r*.10],5);put('silk|rope',P,F,U,W,np.asarray(tone)*g.uniform(.7,1.05)*np.ones((len(P),1)),N)
def plank(put,a,b,w,h,W,seed,mat='hide|plank',up=(0,1,0),n=9,splinter=.35,tone=1.):      # a broken beam: square, its ends split into splinters
    g=np.random.default_rng(seed);a,b=np.array(a,float),np.array(b,float);d=n_(b-a);s=n_(np.cross(d,up));u=np.cross(s,d);L=np.linalg.norm(b-a);m=6;Q=[]
    prof=[(x*w/2,y*h/2) for x,y in ((-1,-1),(-.33,-1),(.33,-1),(1,-1),(1,-.2),(1,1),(.33,1),(-.33,1),(-1,1),(-1,.2))];k=len(prof);cut0=g.uniform(0,splinter,k)*w*2.2;cut1=g.uniform(0,splinter,k)*w*2.2;X=[];U=[]
    for i in range(n):
        t=i/(n-1)
        for j,(x,y) in enumerate(prof):z=cut0[j]*(1-t)+(L-cut1[j])*t;e=min(z,L-z);sh=1-.35*np.exp(-e/(w*.6));X.append(a+d*z+s*(x*sh+g.normal()*w*.012)+u*(y*sh+g.normal()*h*.012));U.append((j/k*2,z*2.6))
    X=np.array(X);F=[q for i in range(n-1) for j in range(k) for q in ((i*k+j,i*k+(j+1)%k,(i+1)*k+j),(i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j))];c0,c1=len(X),len(X)+1;X=np.vstack([X,a+d*w*.7,b-d*w*.7]);U+= [(.5,.2),(.5,.4)];F+=[(c0,(j+1)%k,j) for j in range(k)]+[(c1,(n-1)*k+j,(n-1)*k+(j+1)%k) for j in range(k)];F=orient(X,np.array(F)) if False else np.array(F);U=np.array(U)
    T_=X[F];fn=np.cross(T_[:,1]-T_[:,0],T_[:,2]-T_[:,0]);mid=T_.mean(1)-(a+d*((T_.mean(1)-a)@d)[:,None])
    if (fn*mid).sum()<0:F=F[:,::-1];fn=-fn
    fn=n_(fn);uu=U[F].copy()      # a face that runs over the seam keeps its picture whole
    for q in uu:
        if q[:,0].max()-q[:,0].min()>1:q[q[:,0]<1,0]+=2
    put(mat,X[F].reshape(-1,3),np.arange(len(F)*3).reshape(-1,3),uu.reshape(-1,2),W,np.ones((len(F)*3,3))*tone*np.repeat(g.uniform(.86,1.1,len(F)),3)[:,None],np.repeat(fn,3,0))
