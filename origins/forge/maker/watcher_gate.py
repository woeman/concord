# Three stars: the King's Gate, broken in two. Two broad arcs of carved stone stand from a bronze harness on his back (run by watcher_armour.py)
from PIL import Image,ImageDraw
CY,RO,RI,TH_=1.70,.70,.385,.185
ARCS=((1,-66,66,3),(-1,-62,74,8))      # side, first and last angle from level (degrees), seed
def carve():     # the face of the stone, laid out along the arc: blocks outside and inside, and between them a band of figures and signs in relief
    w,h=2048,640;r=np.random.default_rng(12);im=Image.new('L',(w,h),0);D=ImageDraw.Draw(im);y0,y1=int(h*.30),int(h*.72);n=17;c=w/n;yc=(y0+y1)/2;H_=(y1-y0)*.40
    for i in range(n):
        x=(i+.5)*c;k=i%6;s=H_;f=dict(fill=255);ln=lambda *p,wd=13:D.line([(x+a*s,yc+b*s) for a,b in p],fill=255,width=wd,joint='curve');ov=lambda a,b,p,q,**z:D.ellipse([x+(a-p)*s,yc+(b-q)*s,x+(a+p)*s,yc+(b+q)*s],**(z or f))
        if k==0:       # a man walking, in a tall hat, with a staff
            D.polygon([(x-.12*s,yc-.62*s),(x+.14*s,yc-.62*s),(x+.02*s,yc-1.02*s)],**f);ov(0,-.52,.15,.16);D.polygon([(x-.26*s,yc-.34*s),(x+.26*s,yc-.34*s),(x+.17*s,yc+.42*s),(x-.17*s,yc+.42*s)],**f);ln((-.08,.4),(-.24,.95),(-.05,.97));ln((.08,.4),(.24,.95),(.42,.97));ln((.2,-.25),(.46,-.02),(.5,-.1));ln((.52,-.85),(.52,.95),wd=8)
        elif k==1:ov(0,0,.62,.62,outline=255,width=14);ov(0,0,.22,.22);[ln((.26*np.cos(a),.26*np.sin(a)),(.58*np.cos(a),.58*np.sin(a)),wd=9) for a in np.arange(8)*np.pi/4]
        elif k==2:      # a lion, walking
            D.rounded_rectangle([x-.60*s,yc-.22*s,x+.42*s,yc+.22*s],radius=int(.2*s),**f);ov(.52,-.28,.30,.32);ov(.80,-.18,.13,.11);[ln((a,.1),(a+b,.85),(a+b+.12,.87)) for a,b in ((-.5,-.08),(-.32,.12),(.18,-.06),(.36,.14))];ln((-.58,-.1),(-.80,-.35),(-.72,-.62),wd=10)
        elif k==3:D.polygon([(x-.4*s,yc+.6*s),(x+.4*s,yc+.6*s),(x,yc-.1*s)],**f);ov(0,-.48,.42,.24);ov(0,-.62,.42,.24,fill=0);ln((-.5,.82),(.5,.82),wd=12)
        elif k==4:ln((-.45,.8),(-.45,-.2),(-.2,-.7),(.1,-.2),(.1,.8));ov(.42,-.5,.14,.22);ov(.42,.1,.14,.22);ln((-.45,.2),(.1,.2))
        else:         # two birds' heads and a knot
            ov(-.3,-.42,.24,.24);D.polygon([(x-.1*s,yc-.5*s),(x+.24*s,yc-.36*s),(x-.1*s,yc-.3*s)],**f);ln((-.3,-.3),(-.42,.3),(.1,.72),(.45,.3),(.2,.0),(-.1,.3),wd=14)
    fig=nd.gaussian_filter(np.asarray(im)/255.,2.2);g=lambda q:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(h,w)),q,mode='wrap'));b1,b2,b3=g(2),g(9),g(34);Y=(np.arange(h)[:,None]+.5)/h*np.ones((1,w));X=(np.arange(w)[None]+.5)/w*np.ones((h,1));warp=b3*.0025
    j=np.zeros((h,w));L=lambda d,k:np.exp(-(d/k)**2)
    for e in (.27,.75):j=np.maximum(j,L(Y+warp-e,.008))
    for e in (.295,.725):j=np.maximum(j,.55*L(Y+warp-e,.005))
    for lo,hi,m,o in ((0,.27,13,.3),(.75,1.,15,.0)):fx=((X+warp*.6)*m+o)%1;j=np.maximum(j,L(np.minimum(fx,1-fx)/m,.0022)*((Y>=lo)&(Y<=hi)))
    crk=np.exp(-(g(22)/.035)**2)*smooth(b3,.3,1.2);H=fig*4.2-5*j+b1*.20+b2*.7-2.6*crk;lit=nd.gaussian_filter(H,1.)-nd.gaussian_filter(H,14);c=np.clip(.70+.05*b2+.06*b3+.020*b1+.10*fig+.095*np.clip(lit,-3,3)-.32*j-.25*crk,.12,1.05)
    save(np.clip(c[...,None]*np.array([1,.965,.90]),0,1),'gate-c.png');gx,gy=np.gradient(H,axis=1)*.42,np.gradient(H,axis=0)*.42;z=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),'gate-n.png');print('gate',H.std(),fig.max());FG.tex['gate']=dict(c='gate-c.png',n='gate-n.png',rough=.93,metal=0,size=1024,bumps=1024)
carve();GREY=G_(132,124,112)
for sg,a0,a1,sd in ARCS:
    nz_=Noise(sd);r=np.random.default_rng(sd);na,nr_=84,12;T=np.linspace(0,1,na);S_=np.linspace(0,1,nr_)
    def pt(t,s,z):      # t along the arc from the bottom, s from the inner edge to the outer, z out of the face
        t,s,z=np.broadcast_arrays(t,s,z);e1=.050*np.sin(s*7+sd)+.050*np.round(nz_(np.c_[s.ravel()*3,0*s.ravel(),0*s.ravel()+sd],1.7).reshape(s.shape)*1.6)/1.6+.10*(s-.5);e0=.02*np.sin(s*9+sd);tt=t+(e1-.05)*smooth(t,.80,1.)+e0*(1-smooth(t,0,.15));a=np.radians(a0+(a1-a0)*tt);q=np.stack([t*6,s*2,z*0+sd],-1).reshape(-1,3);bl=np.floor(t*14+.3);chip=.010*nz_(q,2.2).reshape(t.shape)+.014*(np.modf(np.abs(np.sin(bl*12.99+sd)*43758.5))[0]-.5);R_=RI+(RO-RI)*s+chip*(np.where(s>.95,1.,0)+np.where(s<.05,-1.5,0));dome=1-.18*(2*s-1)**2
        X=np.stack([sg*np.cos(a)*R_,CY+np.sin(a)*R_,-.315-.05*np.cos(a)+z*TH_*.5*dome],-1);return X
    def sheet(X,uv,tone,flat_=False,mat='silk|gate'):
        a,b=X.shape[:2];P_=X.reshape(-1,3);F=np.array([q for i in range(a-1) for j in range(b-1) for q in ((i*b+j,i*b+b+j,i*b+j+1),(i*b+j+1,i*b+b+j,i*b+b+1+j))]);N=normals(P_,F);am=np.radians((a0+a1)/2);cen=pt(np.repeat(np.linspace(0,1,a),b) if a==na else np.full(a*b,.98 if tone is None else .5),np.full(a*b,.5),np.zeros(a*b))
        if ((P_-cen)*N).sum()<0:F=F[:,::-1];N=-N
        tone=GREY if tone is None else tone
        if flat_:T3=P_[F];fn=n_(np.cross(T3[:,1]-T3[:,0],T3[:,2]-T3[:,0]));FG.put(mat,T3.reshape(-1,3),np.arange(len(T3)*3).reshape(-1,3),uv.reshape(-1,2)[F.ravel()],'gate',tone,n_(np.repeat(fn,3,0)*.7+N[F.ravel()]*.4))
        else:FG.put(mat,P_,F,uv.reshape(-1,2),'gate',tone,N)
    tg,s_=np.meshgrid(T,S_,indexing='ij')
    for z in (1,-1):sheet(pt(tg,s_,z),np.stack([tg if sg>0 else 1-tg,1-s_],-1),GREY)
    zz=np.linspace(-1,1,4)
    for s0 in (0.,1.):t2,z2=np.meshgrid(T,zz,indexing='ij');X=pt(t2,np.full_like(t2,s0),z2);X=X+(nz_(X.reshape(-1,3),16,2)[:,None]*.004).reshape(na,4,1);X[:,[0,-1]]=pt(t2,np.full_like(t2,s0),z2)[:,[0,-1]];sheet(X,np.stack([t2*5,z2*.25],-1),GREY*1.02,True,'silk|stone')
    for t0 in (0.,1.):
        s2,z2=np.meshgrid(S_,zz,indexing='ij');X=pt(np.full_like(s2,t0),s2,z2);am=X.mean((0,1));P_=X.reshape(-1,3).copy();a,b=X.shape[:2];ix=np.arange(a*b).reshape(a,b);inn=np.zeros(a*b,bool);inn[ix[1:-1,1:-1].ravel()]=True;dr=n_(pt(np.array(t0),np.array(.5),np.array(0.))-pt(np.array(abs(t0-.03)),np.array(.5),np.array(0.)));P_[inn]+=dr*r.uniform(-.012,.030,(inn.sum(),1));F=np.array([q for i in range(a-1) for j in range(b-1) for q in ((i*b+j,i*b+b+j,i*b+j+1),(i*b+j+1,i*b+b+j,i*b+b+1+j))]);T3=P_[F];fn=n_(np.cross(T3[:,1]-T3[:,0],T3[:,2]-T3[:,0]))
        if (fn@dr).sum()<0:T3=T3[:,::-1];fn=-fn
        FG.put('silk|stone',T3.reshape(-1,3),np.arange(len(T3)*3).reshape(-1,3),(T3.reshape(-1,3)[:,[0,2]])*7,'gate',GREY*1.05,np.repeat(fn,3,0))
    # storm light: a hard line along the outer edge, and small forks that jump from it
    E_=pt(np.linspace(.02,.97,90),np.full(90,1.),np.zeros(90));C_=np.array([0,CY,-.33]);o_=n_(E_-C_);SM.bead(E_+o_*.004,.0120,'silk|storm',STORM,pick('gate',90),5,False,step=.02)
    for z in (.92,-.92):SM.bead(pt(np.linspace(.02,.97,90),np.full(90,.985),np.full(90,z))+[0,0,.003*z],.0048,'silk|storm',STORM,pick('gate',90),5,False,step=.03)
    for i in r.choice(np.arange(6,86),13,False):
        p=E_[i];d=o_[i];tn=n_(E_[min(i+1,89)]-E_[i-1]);path=[p];dd=n_(d*.55+tn*r.choice([-1,1])*.8)
        for k in range(5):dd=n_(dd+tn*r.normal()*.7+d*.15+[0,0,r.normal()*.25]);path.append(path[-1]+dd*r.uniform(.012,.030))
        path=np.array(path);X,F,U,N=tube(path,np.linspace(.0052,.0010,6),4);FG.put('silk|storm',X,F,U,'gate',STORM,N)
    # the bronze arm that carries it
    a_=np.radians(a0+ (a1-a0)*.13);end=np.array([sg*np.cos(a_)*(RI+.05),CY+np.sin(a_)*(RI+.05),-.30]);C=bez([(sg*.05,1.30,-.225),(sg*.15,1.27,-.27),end],14);SM.tube(C,np.linspace(.038,.028,14),'metal|metal','gate',PLATE,10,flat=.6)
    for t in (.10,.17):     # clasps round the stone
        q=np.r_[np.linspace(-.02,1.02,9),np.full(3,1.02),np.linspace(1.02,-.02,9),np.full(3,-.02)];z=np.r_[np.full(9,1.10),[.5,0,-.5],np.full(9,-1.10),[-.5,0,.5]];X=pt(np.full(24,t),np.clip(q,0,1),z);SM.bead(np.vstack([X,X[:1]]),.0125,'metal|metal',PLATE,pick('gate',25),7,True,step=.012)
# the harness on his back, over the cloak
z=Vb[:,2];x=np.abs(Vb[:,0]);y=Vb[:,1];f=np.minimum(np.minimum(.150-x,y-(1.215+.35*x)),1.455-.25*x-y);f=np.where((z<.0)&(ARMf<.3),f,-.1);K=plain(nd_ease(B1,f,6));K.eased(8,.6);off=np.maximum(.040,(-K.V[:,2]-.215)*-1);K.N=n_(K.N*[.4,.2,1]);SM.shell(K,'metal|engraved',PLATE,off,.008,5.,rim=.0060,rimtone=PLATE)
SM.lathe([(0,.050),(.008,.050),(.013,.044),(.010,.034),(.016,.020),(.019,0)],[0,1.32,-.222],[0,0,-1],'metal|metal','spine_03',PLATE,28)
