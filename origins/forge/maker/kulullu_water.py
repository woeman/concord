# Kulullu's water. Run by kulullu.py in two halves: first the joints it hangs on, then, once the skeleton is whole, the water itself.
# At two stars it pours from his jar; at three it comes down out of his beard and turns round him as a river with fish in it.
if STAR==2:
    from move import eu
    TILT=eu((74,38,0));MOU=v3(0,.172*1.18,0);m0=JAR+TILT@MOU;ax0=TILT@v3(0,1,0);VEL=.50;GR_=9.8;NF=7;tE=(ax0[1]*VEL+np.sqrt((ax0[1]*VEL)**2+2*GR_*(m0[1]-.02)))/GR_      # how long a drop takes to the floor
    drop=lambda t:m0+ax0*VEL*t+v3(0,-GR_/2,0)*t*np.maximum(t,0)*1. if np.ndim(t)==0 else m0+ax0*VEL*t[:,None]+v3(0,-GR_/2,0)*(t*np.maximum(t,0))[:,None]
    TF=np.r_[-.13,np.linspace(.0,1.,NF)**.8*tE]
    for k,t in enumerate(TF):P.add(f'fall_{k}','root',drop(t))
    LANDS=drop(tE)*[1,0,1];P.add('splash','root',LANDS)
if STAR==3:
    RC=v3(0,.70,-.02);RX,RZ=.74,.62;NR=10;PHI=lambda n:np.arange(n)/n*TAU
    ringp=lambda f:np.stack([RC[0]+RX*np.sin(f),RC[1]-.27*np.cos(f-.35)+.05*np.sin(2*f+1.),RC[2]+RZ*np.cos(f)],-1)      # f: 0 in front of him, going round to his left. low before him, high behind
    for k,f in enumerate(PHI(NR)):P.add(f'river_{k+1}','root',ringp(np.array(f)))
    MEET=.62;_o=v3(0,0,.030);POUR=curve([ctr[34]+_o*.4,ctr[52]+_o,ctr[70]+_o*1.2,ctr[79]*.62+ringp(np.array(MEET-.32))*.38+v3(.01,.0,.030),ctr[79]*.24+ringp(np.array(MEET-.20))*.76+v3(.0,.035,.030),ringp(np.array(MEET+.02)),ringp(np.array(MEET+.34))],60)      # out of the middle of his beard, down his front and into the river
    PE=int(np.argmin(np.linalg.norm(POUR-ctr[74],axis=1)));P1,P2=PE+(50-PE)//3,PE+(50-PE)*2//3
    P.add('pour_1','root',POUR[P1]);P.add('pour_2','root',POUR[P2])
    for k in range(6):P.add(f'fish_{k+1}','root',ringp(np.array(k/6*TAU)))
# ---- drawn
def flow(q):      # broad twisting currents with white crests: crest, how light the body of it is, and two heights
    q=q+.09*np.stack([N1(q,4.),N2(q,4.),N3(q,4.)],-1)+.03*np.stack([N2(q,11.),N3(q,11.),N1(q,11.)],-1);a,b,c=N1(q,8.6),N2(q+3.,15.),N3(q+1.,6.);w=np.maximum(.24+.18*np.clip(N2(q+5.,5.),-1,1.6),.06);crest=np.exp(-(a/w)**2)*(.30+.70*smooth(N3(q+2.,5.),-1.2,.4));thin=np.exp(-(b/.15)**2)*smooth(N1(q+7.,6.)+.3*c,-.4,.8);return np.clip(crest+.40*thin,0,1),np.clip(smooth(c+.55*a+.25*b,-1.25,1.35),0,1)**1.25,np.tanh(a*.9),np.tanh(b)
def wet(name,q,sh,size,bumps,rim=None):      # one picture of water, for places q on it
    # no light of the court falls on it: water that takes light turns to chrome there, so its light and shade are in the picture
    b,dp,a_,b_=flow(q);b=b if rim is None else np.clip(b+rim,0,1);lt=np.clip(.90+.26*np.roll(a_.reshape(sh),3,0).ravel()-.10*b_,.72,1.10)[:,None];w=(np.array([.400,.560,.595])*(1-dp[:,None])+np.array([.650,.800,.820])*dp[:,None])*lt;w=w*(1-.80*b[:,None])+np.array([.95,.99,.98])*.80*b[:,None];f=tg+name
    save(np.clip(w,0,1).reshape(*sh,3),f+'-c.png');FG.tex[name]=dict(c=f+'-c.png',rough=.7,size=size,unlit=1)
lit=lambda N,X=None:np.clip(.90+.17*N[:,1:2]+.07*N[:,2:3],.66,1.12)*np.array([1.,1.,1.])
WM='silk|river'
if STAR==2:
    n=512;v_,u_g=np.mgrid[:n,:n]/n;q=np.stack([np.cos(u_g*TAU)*.16,np.cos(v_*TAU)*.16+.3,np.sin(u_g*TAU)*.16+np.sin(v_*TAU)*.16],-1).reshape(-1,3);wet('river',q,(n,n),384,384)
    FB=[P.B.index(f'fall_{k}') for k in range(NF+1)]
    def fw(t):W=np.zeros((len(t),len(P.B)));k=np.clip(np.interp(t,TF,np.arange(NF+1)),0,NF-.001);i=k.astype(int);W[np.arange(len(t)),np.array(FB)[i]]=1-(k-i);W[np.arange(len(t)),np.array(FB)[i+1]]+=k-i;return W
    side_=n_(np.cross(ax0,[0,1,0]));r=np.random.default_rng(6);ts=np.linspace(-.13,tE*1.03,30);v=np.linspace(0,1,30)
    for j,(o,up_,r0,r1,t0) in enumerate(((0,0,.052,.052,-.13),(.030,.012,.020,.024,-.02),(-.030,.010,.021,.022,-.02),(.012,-.030,.018,.020,.02),(-.046,-.004,.008,.011,.05),(.050,.0,.007,.012,.08),(.0,.040,.010,.010,.06))):
        tt=np.linspace(t0,tE*1.03,30);C=drop(tt)+side_*(o*(1+.35*v)+.006*np.sin(v*15+j*2))[:,None]+v3(0,up_,0)*(1-v)[:,None]+.005*np.cos(v*17+j)[:,None]*np.cross(side_,[0,1,0]);Rr=(r0+(r1-r0)*v)*(1+.14*np.sin(v*27+j*2)+.09*np.sin(v*49+j))*(np.minimum(1,v*12+.3) if j else 1);X,F,U,N=tube(C,Rr,12,lambda v_,a:.15*np.sin(3*a+v_*9+j)+.08*np.sin(5*a-v_*13),.82 if j==0 else 1.,u0=side_);id_=np.r_[np.repeat(np.arange(30),13),[0,29]];FG.put(WM,X,F,U*[1,1.6]+[j*.21,j*.13],fw(tt[id_]),lit(N),N)
    c0=LANDS;nr,na=13,49;X=[]
    for i in range(nr):
        for j in range(na):q=i/(nr-1);a=j/(na-1)*TAU;rr=.30*q*(1+.10*np.sin(3*a+1)+.07*np.sin(5*a)+.04*np.sin(9*a+2));X.append(c0+[np.sin(a)*rr,.012+.014*np.cos(q*17)*(1-q)-.018*q**6,np.cos(a)*rr])
    X=np.array(X);F=np.array([f for i in range(nr-1) for j in range(na-1) for a in [i*na+j] for f in ((a,a+na,a+1),(a+1,a+na,a+na+1))]);U=np.array([[j/(na-1)*2,i/(nr-1)*.5] for i in range(nr) for j in range(na)]);N=normals(X,F)
    if N[:,1].mean()<0:F=F[:,::-1];N=-N
    FG.put(WM,X,F,U,'splash',lit(N),N)
    for i in range(26):a=i/26*TAU+r.uniform(-.2,.2);rr=r.uniform(.045,.13);b_=c0+[np.sin(a)*rr,.0,np.cos(a)*rr];o=v3(np.sin(a),0,np.cos(a));hh=r.uniform(.05,.15)*(1.2-rr*4);X,F,U,N=tube(bez([b_,b_+o*.014+[0,hh*.7,0],b_+o*.060+[0,hh,0]],6),np.array([.015,.011,.007,.005,.009,.002]),6);FG.put(WM,X,F,U*[1,.4],'splash',lit(N),N)
    for i in range(14):a=r.uniform(0,TAU);rr=r.uniform(.10,.24);b,bq=boss(r.uniform(.006,.012),24,1.);FG.put(WM,b+c0+[np.sin(a)*rr,r.uniform(.04,.20),np.cos(a)*rr],bq,b[:,:2]*4,'splash',np.array([1.1,1.1,1.1]))
if STAR==3:
    nh,nw=2048,512;v_,u_g=np.mgrid[:nh,:nw];v_=v_/nh;u_g=u_g/nw;f=v_*TAU;q=np.stack([np.sin(f)*.42+.20*np.cos(u_g*TAU),.34*np.sin(u_g*TAU)*1.0,np.cos(f)*.42+.05*np.sin(u_g*TAU*2)],-1).reshape(-1,3);rim=(np.exp(-((np.abs(np.sin(u_g*TAU))-1)/.035)**2)*(.35+.4*np.clip(N2(q*2.,6.).reshape(nh,nw),0,1.5))).ravel();wet('river',q,(nh,nw),1024,768,rim)
    RB=[P.B.index(f'river_{k+1}') for k in range(NR)]
    def rw(f):W=np.zeros((len(f),len(P.B)));k=(f%TAU)/TAU*NR;i=np.floor(k).astype(int);t=smooth(k-i,0,1);W[np.arange(len(f)),np.array(RB)[i%NR]]+=1-t;W[np.arange(len(f)),np.array(RB)[(i+1)%NR]]+=t;return W
    m,ns=120,16;f=np.linspace(0,TAU,m+1);C=ringp(f);T=n_(ringp(f+.01)-ringp(f-.01));out=n_(C-RC-[0,0,0]);out=n_((out-T*(out*T).sum(1,keepdims=True))*[1,.0,1]);upv=np.cross(out,T);upv=upv*np.sign(upv[:,1:2]);A=np.linspace(0,TAU,ns+1);X=[];U=[]
    q3=np.stack([np.cos(f)*1.,np.sin(f)*1.,0*f],-1);hb=.112*(1+.16*N1(q3,1.7)+.08*N2(q3,4.));tb=.050*(1+.22*N3(q3,2.1))
    for i in range(m+1):
        for a in A:e=np.sin(a);z=np.cos(a);p3=v3(np.cos(f[i])*1.3,np.sin(f[i])*1.3,e*.4);X.append(C[i]+upv[i]*hb[i]*np.sign(e)*abs(e)**.9*(1+.20*N2(p3,5.)*max(0,abs(e)-.55)*2.2)+out[i]*(tb[i]*z*(1+.25*N1(p3+3,4.))+.028*np.sin(3*f[i]+e*2.2)));U.append((a/TAU,f[i]/TAU))
    X=np.array(X);w=ns+1;F=np.array([z for i in range(m) for j in range(ns) for a in [i*w+j] for z in ((a,a+1,a+w),(a+1,a+w+1,a+w))]);N=normals(X,F);cc=np.repeat(C,w,0)
    if ((X-cc)*N).sum()<0:F=F[:,::-1];N=-N
    for i in range(m+1):N[i*w]=N[i*w+ns]=n_(N[i*w]+N[i*w+ns])
    N[:w]=N[-w:]=n_(N[:w]+N[-w:]);FG.put(WM,X,F,np.array(U),rw(np.repeat(f,w)),lit(N),N)
    # the fall: strands of beard run together into water, down his front and into the ring
    r=np.random.default_rng(3)
    def pw(i):
        i=np.asarray(i,float);bw=beardw(np.interp(i,[0,PE],[.43,1.]));o1,o2=one('pour_1')[None],one('pour_2')[None];rv=rw(np.interp(i,[P2,59],[MEET-.35,MEET+.34]));f=lambda a,b:smooth(i,a,b)[:,None];return ((bw*(1-f(PE-6,P1))+o1*f(PE-6,P1))*(1-f(P1,P2))+o2*f(P1,P2))*(1-f(P2,52))+rv*f(P2,52)
    TP=n_(np.gradient(POUR,axis=0));la=n_(np.cross(TP,[0,0,1.])+1e-6);la=la*np.sign(la[:,:1]+1e-9);fn=np.cross(la,TP);fn=fn*np.sign(fn[:,2:3]+1e-9);ii=np.linspace(0,59,34);vi=np.linspace(0,1,34);G3=lambda Y_:np.stack([np.interp(ii,np.arange(60),Y_[:,k]) for k in range(3)],1);Pc_,Lc,Nc=G3(POUR),n_(G3(la)),n_(G3(fn))
    for j,(o,dz,r0,r1) in enumerate(((0,0,.046,.088),(.036,.012,.024,.036),(-.038,.010,.024,.038),(.016,.026,.020,.028),(-.018,.028,.019,.026),(.062,-.004,.013,.022),(-.066,-.006,.013,.024))):
        s0=0. if j<1 else .02*j;C=Pc_+Lc*(o*(1+.25*vi)*(1-.35*smooth(vi,.7,1.))+.014*np.sin(vi*13+j*2.1))[:,None]+Nc*(dz*(1-.5*smooth(vi,.7,1))+.010*np.cos(vi*15+j))[:,None];Rr=(r0+(r1-r0)*vi)*(1+.13*np.sin(vi*23+j*2)+.08*np.sin(vi*41+j))*np.minimum(1,.15+vi*7)*(1-.75*smooth(vi,.84,1.));X,F,U,N=tube(C,Rr,10,lambda v_,a:.16*np.sin(3*a+v_*9+j)+.07*np.sin(5*a-v_*12),.62,u0=v3(1,0,0));id_=np.r_[np.repeat(ii,11),[0,59]];FG.put(WM,X,F,np.c_[U[:,0]+j*.2,U[:,1]*.22+j*.13],pw(id_),lit(N),N)
    for i in range(46):      # drops thrown off the outside of it
        f_=np.array(r.uniform(0,TAU));p=ringp(f_)+n_((ringp(f_)-RC)*[1,0,1])*r.uniform(.05,.13)+v3(0,r.choice([-1,1])*r.uniform(.08,.17),0);b,bq=boss(r.uniform(.005,.012),20,1.);FG.put(WM,b*[1,1.3,1]+p,bq,b[:,:2]*2+.3,rw(np.array([float(f_)])),np.array([1.1,1.1,1.1]))
    # six small fish that go round with the river
    for k in range(6):
        f_=k/6*TAU;c=ringp(np.array(f_));t=n_(ringp(np.array(f_+.02))-ringp(np.array(f_-.02)));o=n_((c-RC)*[1,0,1]);o=n_(o-t*(o@t));u=np.cross(o,t);u=u*np.sign(u[1]);c=c+o*.060;z=np.linspace(-1,1,13);sz_=.105*(1+.2*(k%2));C=c+t*(z*sz_)[:,None]+o*(.010*np.sin(z*2.5))[:,None];Rr=.030*np.sqrt(np.clip(1-np.abs(z)**2.4,0,1))*np.interp(z,[-1,-.7,.1,1],[.35,.45,1.,.9])*(1+.2*(k%2))+.0015;X,F,U,N=tube(C,Rr,10,None,.52,u0=u);bl=((X-c)@u)/.03;col=G_(206,206,190)*(1-smooth(bl,-.2,.7))[:,None]+G_(74,96,92)*smooth(bl,-.2,.7)[:,None];FG.put('silk|shingle',X,F,np.c_[U[:,0]*.4+.05,U[:,1]*.4+.05],f'fish_{k+1}',col*1.15,N)
        b=[c-t*sz_*.92-u*.004,c-t*sz_*.95,c-t*sz_*.92+u*.004];K.sail(b,[c-t*sz_*1.42-u*.045,c-t*sz_*1.22,c-t*sz_*1.42+u*.045],one(f'fish_{k+1}'),one(f'fish_{k+1}'),o,0,bow=0,rows=3,cols=5,spines=0);K.sail([c+t*.03+u*.026,c-t*.03+u*.024],[c-t*.01+u*.056,c-t*.06+u*.034],one(f'fish_{k+1}'),one(f'fish_{k+1}'),o,1,bow=0,rows=3,cols=5,spines=0)
        for m_ in (1,-1):e,eq=boss(.0062,30,1.);FG.put('silk|shingle',e+c+t*sz_*.70+o*m_*.011+u*.006,eq,None,f'fish_{k+1}',G_(20,18,14))
now('water')
