# (part of belserpent.py) two and three stars: a living man from the waist up, on a trunk like a python's
SK={2:G_(152,110,82),3:G_(154,112,84)}[STAR];TOPK={2:.985,3:1.0}[STAR]
if STAR==2:HID=V[:,1]<TOPK-.10
else:HID=(V[:,1]<TOPK+.0)|(V[:,1]>J['neck_01'][1]+.05)&(_hd>.05)
L=dict(skin=SK,hair=SK*A_([.50,.48,.48]),scalp=SK*A_([.80,.79,.78]),age={2:.45,3:.6}[STAR],dust={2:.12,3:.22}[STAR],dusty=G_(150,116,84),stubble=.8,iris=G_(150,110,50));_c=f'/tmp/bel-skin{STAR}.pkl'
if KEEP>1 and os.path.exists(_c):a,b,P.eye=pickle.load(open(_c,'rb'));FG.p.update(a);FG.tex.update(b)
else:
    t0=set(FG.tex);skin(P,FG,FG.tag,L,hide=HID,sizes=(1024,2048),out=(448 if STAR==2 else 64,{2:768,3:640}[STAR]),seed=STAR+3);pickle.dump((dict(FG.p),{k:v for k,v in FG.tex.items() if k not in t0},P.eye),open(_c,'wb'))
if STAR==3:FG.p={k:l for k,l in FG.p.items() if k not in ('hide|head','silk|eye')};FG.tex.pop('head',None);FG.tex.pop('eye',None)
for k,l in FG.p.items():      # the courts are lit from above and behind: his face carries a little light of its own
    for i,q in enumerate(l):c=np.broadcast_to(np.asarray(q[5],float),(len(q[0]),3));k_=smooth(q[0][:,1],P.hd([0,.70,.1])[1],P.hd([0,.76,.1])[1])*smooth(q[0][:,2],.0,.10);l[i]=(*q[:5],c*(1.06+.30*k_)[:,None])
now('skin')
# ------------------------------------------------------------------ the snakes' skins
def coatsnake(v,sides,ring,s0=.004,s1=None,k=1.,off=0.):
    S=v.S;V_,F,U,q,a,N=S.skin(v.R,sides=sides,ring=ring,s0=s0,s1=S.L if s1 is None else s1)
    if v in NK:      # the neck's open end dives in under the head, the back of it most
        k_=smooth(q,S.L-.085,S.L+.008);V_=V_-N*(v.R(S.L)*(.26+.42*np.clip(np.cos(a),0,1))*k_)[:,None]
    FG.put('hide|skin',V_,F,U*[1,1.15]+[0,off],v.weigh(q,B),snaketone(V_,a,N,k),N)
coatsnake(TV,{2:32,3:34}[STAR],{2:.165,3:.16}[STAR]);[coatsnake(n,20,.27,s0=.05,s1=n.S.L+.012,off=.31*i+.2) for i,n in enumerate(NK)];now('snakes')
BB=Surface(V,MF,PW);BB.m=dict(arm=ARM0,hd=_hd);BT=bvh(V,MF);TSO=MF[(ARM0[MF].max(1)<.5)];TT=bvh(V,TSO);TC=TV.S.C;TRr=TV.R(TV.S.t)
FG.tex['plate']=dict(FG.tex['metal'],rough=1.,metal=.35,size=384,bumps=256);FG.tex['plate'].pop('s',None);FG.tex['plate'].update(rough=.42)
def girth(y,a,far=.7):      # how far out he, or the trunk under him, reaches at this height and turn
    o=[]
    for q,h in zip(np.atleast_1d(a),np.broadcast_to(y,np.shape(np.atleast_1d(a)))):
        d=np.array([np.sin(q),0,np.cos(q)]);c=np.array([0,h,-.01]);t=TT.ray_cast(tuple(c+d*far),tuple(-d),far) if h>TOPK-.06 else (None,)*4;r1=far-t[3] if t[0] is not None else 0
        i=len(TC)-1-int(np.argmin(np.abs(TC[::-1][:int(len(TC)*.3),1]-h)));o.append(max(r1,TRr[i]*(h<TOPK+.03)+0*r1+(TC[i][2]+.01)*d[2]*(h<TOPK+.03)))
    return np.array(o)
if STAR==2:
    PL=G_(158,146,98);EDGE=G_(176,134,80);R_=PW[:,B.index('arm_R_01')]+PW[:,B.index('arm_R_02')];x,y,z=V.T;n5=NZ[2](V,14.,2)*.012;AX,EL,WR=[J[f'arm_R_{i}'] for i in ('01','02','03')]
    up=n_(EL-AX);t1=((V-AX)@up)/np.linalg.norm(EL-AX);t2=((V-EL)@n_(WR-EL))/np.linalg.norm(WR-EL)
    # where the scales lie: his right shoulder and arm, his right breast, his flanks and belt
    shoulder=np.minimum(np.minimum(.84-t1+n5*4,t1-.16),np.where((x<-.13)&(y>1.18),.3,-.3));chest=np.minimum.reduce([-(x-.02)*.9-(1.40-y)*.05+n5,(y-1.335)+.10*np.clip(-x-.02,0,.2)+n5,(1.545-y)]);belt=np.minimum(1.115+.10*np.clip(x/.12,-1,1)*(np.abs(x)>.02)+.13*smooth(x,.03,.15)*1.-y+n5,y-(TOPK-.12));fore=np.where((R_>.2)&(t1>.9),np.minimum(t2-.22,.92-t2),-.3)
    head_=np.where(_hd>.25,-.3,1.);tors=np.where(ARM0>.42,-.3,1.)
    area=[(np.minimum(np.maximum(chest,belt),np.minimum(head_,tors)),.0285,(.043,.060),.0),(shoulder,.031,(.048,.066),.35)]
    for k,(f,gap,sz,lf) in enumerate(area):
        Q=BB.cut(f);SM.shell(Q,'silk|leather',G_(58,44,34),.006+.010*(k==1),.006,5.);D=np.where(np.abs(Q.N[:,1:2])>.92,[[0,0,1.]],[[0,-1.,0]]) if k==0 else np.repeat((up-[0,.25,0])[None],len(Q.V),0)
        p,f_,b_=scatter(Q.V,Q.F,np.ones(len(Q.V)),gap,3+k);w=share(Q.W,p,Q.V);N=n_(share(Q.N,p,Q.V));d=share(D,p,Q.V);o=np.argsort(p[:,1]);t=PL*(1+.10*NZ[1](p,5.))[:,None];rust=smooth(NZ[2](p,6.),.5,1.4)[:,None];t=t*(1-rust)+EDGE*.92*rust;SM.scales(p+N*(.010+.012*(k==1)),N,d,w,sz,'silk|plate',t,.14,.002,.07,seed=k,rows=4,cols=5)
    now('scale coat')
    # shoulder plates: three broad lames over the scales, and a tall collar piece beside his neck
    c=AX+[.015,.0,0]
    def lame(t0,t1_,r0,r1,a0,a1,tone_,W,flare=.0,n=17,m=5):
        u=n_(up*[1,.9,1]);e1=n_(np.cross(u,[0,0,1]));e2=np.cross(u,e1);a=np.linspace(a0,a1,n);X=[]
        for i in range(m):k=i/(m-1);r=(r0+(r1-r0)*k+.016*np.sin(np.pi*k)+flare*k**3)*(1+.03*np.cos(a*6));X.append(c+u*(t0+(t1_-t0)*k)+(np.cos(a)*r)[:,None]*e1+(np.sin(a)*r)[:,None]*e2*.98)
        X=A_(X);Q=X.reshape(-1,3);j=np.arange(m*n).reshape(m,n);F=np.vstack([np.c_[j[:-1,:-1].ravel(),j[:-1,1:].ravel(),j[1:,:-1].ravel()],np.c_[j[:-1,1:].ravel(),j[1:,1:].ravel(),j[1:,:-1].ravel()]]);N=normals(Q,F)
        if (N*(Q-c-u*((Q-c)@u)[:,None])).sum()<0:F=F[:,::-1];N=-N
        FG.put('silk|engraved',Q,F,np.stack(np.meshgrid(a*.35,np.linspace(0,.35,m)),-1).reshape(-1,2),W,tone_,N);E=np.r_[X[-1],X[::-1,-1][1:],X[0][::-1][1:],X[1:,0]];SM.bead(E,.0062,'silk|plate',EDGE,np.repeat(W[None],len(E),0),6,True,step=.022);return X
    WS=W1('arm_R_01')*.6+W1('arm_R_collar')*.4;ra=.150
    FG.tex['engraved'].pop('s',None);FG.tex['engraved'].update(rough=.45,metal=.35,size=384,bumps=384)
    for k,(t0,t1_) in enumerate(((.085,.170),(.020,.115),(-.065,.055))):lame(t0,t1_,ra*(.98 if k<2 else .72),ra*(1.10 if k<2 else 1.08),-2.2,2.2,PL*A_([1.02,.96,.86])*(.9+.08*k),W1('arm_R_01')*(1-.2*k)+W1('arm_R_collar')*.2*k,.016)
    y0=1.50;a=np.linspace(-1.1,1.1,11);G=A_([[[-.135-.055*np.cos(q)*(1-.25*h),y0-.03+.115*h*(1-.35*(q/1.1)**2)+.0*q,-.005+.115*np.sin(q)] for q in a] for h in np.linspace(0,1,4)]);Q=G.reshape(-1,3);Q[:,0]+=.035;j=np.arange(44).reshape(4,11);F=np.vstack([np.c_[j[:-1,:-1].ravel(),j[:-1,1:].ravel(),j[1:,:-1].ravel()],np.c_[j[:-1,1:].ravel(),j[1:,1:].ravel(),j[1:,:-1].ravel()]]);N=normals(Q,F)
    if (N[:,0]).sum()>0:F=F[:,::-1];N=-N
    wc=W1('arm_R_collar')*.5+W1('spine_03')*.5;uv=np.stack(np.meshgrid(a*.3,np.linspace(0,.25,4)),-1).reshape(-1,2);FG.put('silk|engraved',Q,F,uv,wc,PL,N);FG.put('silk|engraved',Q-N*.006,F[:,::-1],uv,wc,PL*.6,-N);E=np.r_[Q[j[:,0]],Q[j[-1]][1:],Q[j[::-1,-1]][1:]];SM.bead(E,.007,'silk|plate',EDGE,np.repeat(wc[None],len(E),0),6,False)
    # a long guard on his right forearm, a band above his left elbow, and the strap
    Q=BB.cut(fore);Q=Q.finer(1);SM.shell(Q,'silk|plate',PL*A_([1.02,.95,.84]),.012,.008,5.,rim=.0062,rimmat='silk|plate',rimtone=EDGE)
    for t in (.36,.58,.78):
        cc=EL+(WR-EL)*t;d=n_(WR-EL);e1=n_(np.cross(d,[0,0,1]));e2=np.cross(d,e1);a=np.linspace(0,tau,25);rr=[]
        for q in a:o=np.cos(q)*e1+np.sin(q)*e2;h=BT.ray_cast(tuple(cc+o*.2),tuple(-o),.2);rr.append(.2-h[3] if h[0] is not None else .05)
        rr=np.minimum(nd.gaussian_filter1d(rr,1,mode='wrap'),.085)+.016;SM.bead(cc+(np.cos(a)*rr)[:,None]*e1+(np.sin(a)*rr)[:,None]*e2,.0068,'silk|plate',EDGE,share(WQ,cc+(np.cos(a)*rr)[:,None]*e1+(np.sin(a)*rr)[:,None]*e2,VQ),6,True,step=.024)
    def onbody(pts,lift,T=TT,sm=2,n=70):
        C=curve(pts,n)
        for _ in range(3):C=A_([(lambda q:np.asarray(c)+A_(q[1])*max(0,lift-(c-A_(q[0]))@A_(q[1])))(T.find_nearest(tuple(c))) for c in C]);C=nd.gaussian_filter1d(C,sm,axis=0,mode='nearest')
        return C
    for off in (-.012,.012):C=onbody([[-.13,1.50,.09],[-.02,1.40,.17],[.09,1.24,.17],[.165,1.10,.10]],.012);SM.bead(C+[off*.7,off*.7,0],.0085,'silk|leather',G_(96,62,40),share(WQ,C,VQ),6,False,step=.022)
    now('plates')
    # ------------- the skirt: long leaves of bronze in rows over the top of the trunk
    WH=W1('hips')*.75+W1('spine_01')*.25
    for row,(yy,n,wd,hh) in enumerate(((.80,15,.105,.215),(.865,17,.095,.180),(.925,18,.088,.150),(.985,19,.080,.120),(1.035,20,.070,.090))):
        a=(np.arange(n)+.5*(row%2))/n*tau;r_=girth(np.full(n,yy),a);r_=np.maximum(nd.gaussian_filter1d(r_,1.5,mode='wrap'),r_*.98)+.022+.004*row;d=np.c_[np.sin(a),0*a,np.cos(a)];p=d*r_[:,None]+[0,0,-.01];p[:,1]=yy+.012*np.sin(a*3);t=PL*(1.02+.10*rg.normal(size=n))[:,None]*A_([1.,.97,.90]);SM.scales(p,n_(d+[0,.10,0]),np.tile([[0,-1.,0]],(n,1))+d*.10,np.repeat(WH[None],n,0),(wd,hh*np.where(np.cos(a)>.6,1.15,1.)),'silk|plate',t,.10,.004,.05,seed=9+row,point=1.,rows=6,cols=5)
    a=np.linspace(0,tau,49)
    for yy,rr in ((1.055,.012),(1.082,.009)):g=girth(np.full(49,yy),a)+.030;g[-1]=g[0];SM.bead(np.c_[np.sin(a)*g,np.full(49,yy),np.cos(a)*g-.01],rr,'silk|leather',G_(92,60,38),np.repeat((W1('hips')*.4+W1('spine_01')*.6)[None],49,0),7,True,twist=24,step=.026)
    now('skirt')
    # ------------- the trident: bronze, driven through his shoulder, its shaft snapped off
    TRI=G_(158,112,72);A,Z=v3(-.53,1.93,-.02),v3(.27,.965,-.255);u=n_(Z-A);W3=W1('spine_03');s_=n_(np.cross(u,[0,.2,1.]));f3=np.cross(u,s_);on=lambda t,x=0,z=0:A+u*t+s_*x+f3*z;Lt=np.linalg.norm(Z-A)
    SM.tube(A_([on(t) for t in np.linspace(.26,Lt,14)]),np.full(14,.0165),'silk|plate',W3,TRI*.62,9,uv=(1,6))
    SM.lathe([(.20,.020),(.22,.030),(.25,.030),(.27,.022),(.30,.028),(.33,.022),(.36,.027),(.39,.017)],A,u,'silk|plate',W3,TRI,12)
    for i in range(7):q=i/7*tau;SM.tube(A_([Z-u*.03+(np.cos(q)*s_+np.sin(q)*f3)*.010,Z+u*rg.uniform(.02,.07)+(np.cos(q)*s_+np.sin(q)*f3)*.012]),A_([.010,.001]),'silk|plate',W3,TRI*.8,4)
    for m in (-1,0,1):      # three prongs, barbed
        C=bez([on(.22),on(.20,m*.10),on(.13,m*.155),on(.02,m*.15)],9) if m else A_([on(t) for t in np.linspace(.22,-.05,6)]);SM.tube(C,np.linspace(.017,.012,len(C)),'silk|plate',W3,TRI,8);e=C[-1];h=.115
        X=A_([e+u*.012,e-u*.012+s_*.012,e+u*.020+s_*.040,e-u*(h*.55)+s_*.014,e-u*h,e-u*(h*.55)-s_*.014,e+u*.020-s_*.040,e-u*.012-s_*.012,e-u*.02+f3*.013,e-u*.02-f3*.013,e-u*(h*.55)+f3*.010,e-u*(h*.55)-f3*.010]);F=[]
        for zz,z2 in ((8,10),(9,11)):F+=[(0,1,zz),(1,2,zz),(2,3,zz),(3,z2,zz),(3,4,z2),(4,5,z2),(5,zz,z2),(5,6,zz),(6,7,zz),(7,0,zz)]
        F=A_(F);T_=X[F];fn=n_(np.cross(T_[:,1]-T_[:,0],T_[:,2]-T_[:,0]));o_=(fn*(T_.mean(1)-(e-u*.02))).sum(1);T_[o_<0]=T_[o_<0][:,::-1];fn[o_<0]*=-1;FG.put('silk|plate',T_.reshape(-1,3),np.arange(len(F)*3).reshape(-1,3),T_.reshape(-1,3)[:,:2]*4,W3,TRI*1.12,np.repeat(fn,3,0))
    for t in (.60,.66):      # torn flesh and dark blood where it goes in
        pass
    now('trident')
else:
    BR=BRONZE*A_([.86,.84,.82]);x,y,z=V.T;f=np.minimum.reduce([y-(TOPK-.055),(1.475-.9*np.maximum(0,.09-np.abs(x))*0)-y+.0*x,.44-ARM0,np.where(_hd>.2,-.3,1.)]);Q=BB.cut(f+.004*NZ[2](V,20.));FG.tex['engraved'].pop('s',None);FG.tex['engraved'].update(rough=.42,metal=.40,size=512,bumps=512)
    SM.shell(Q,'silk|engraved',BR*.62*(1+.12*NZ[1](Q.V,6.))[:,None],.016,.010,2.6,rim=.010,rimmat='silk|plate',rimtone=BR*.9);now('cuirass')
