# Three stars: a cliff that walks. One carved crag full of mouths, on three legs of boulders, with stones circling it (run by asag.py)
lo,hi=v3(-1.15,.55,-1.15),v3(1.15,2.75,1.15);legy=lambda p:smooth(p[:,1],HIPS[1]+.02,HIPS[1]-.20);hard=lambda w:(lambda o:(o.__setitem__(w.argmax(),1.),o)[1])(np.zeros(NB))
mass=lambda p:join(join(ell(p,(0,1.47,0),(.76,.44,.62)),ell(p,(0,1.06,-.0),(.54,.36,.48)),.16),cap(p,v3(0,1.65,-.02),v3(.02,2.0,-.03),.46,.24),.16)
r=np.random.default_rng(12);SPIRE=[(v3(.01,1.80,-.03),v3(.05,2.55,-.05),.250,.012)]      # the peak, and the crags leaning in on it
for i,a in enumerate(np.linspace(0,2*np.pi,10)[:-1]+.35):R_=r.uniform(.22,.34);h=r.uniform(.30,.58);b=v3(np.sin(a)*R_,1.80,np.cos(a)*R_*.85-.03);SPIRE.append((b,b+v3(np.sin(a)*.05,h,np.cos(a)*.05),r.uniform(.10,.145),.008))
for i,a in enumerate(np.linspace(0,2*np.pi,10)[:-1]+.1):b=v3(np.sin(a)*.58,1.68+.05*np.sin(i*2.3),np.cos(a)*.50);SPIRE.append((b,b+v3(np.sin(a)*.13,r.uniform(.20,.36),np.cos(a)*.13),r.uniform(.08,.11),.006))
MF=[]
for c,d,a,b in MAW:      # each mouth is moved out to the skin of the crag
    c=c+d*0;
    for _ in range(6):c=c-d*mass(c[None])[0]
    u=n_(np.cross([0,1,0],d));w=np.cross(d,u);MF.append((c+d*.01,d,u,w,a,b))
for i,(c,d,u,w,a,b) in enumerate(MF):J[f'maw_{i}_a']=J[f'maw_{i}_b']=c-d*.17
ragged=lambda t,m:1+.13*np.sin(2*t+9*m[0][0])+.09*np.sin(3*t+7*m[0][1]+1)+.05*np.sin(5*t+5*m[0][0])      # no mouth is quite round
def inmaw(p,m):c,d,u,w,a,b=m;q=p-c;x,y,z=q@u,q@w,q@d;e=ragged(np.arctan2(y/b,x/a),m);x,y=x/e,y/e;return x,y,z,np.hypot(x/a,y/b)
def rough(p):      # the crag's own shape: beds of stone, upright cracks and broken steps
    st=NZ[3](np.c_[p[:,0]*.5,p[:,1]*3.6+.3*NZ[0](p,1.4),p[:,2]*.5],2.0,2);a=NZ[1](p,3.0,3);b=NZ[2](p,8.,2);fl=np.abs(NZ[0](np.c_[p[:,0],p[:,1]*.16,p[:,2]],9.,2));q=NZ[1](p+4,2.1,2)*3;step=(q-np.floor(q));step=np.minimum(step*4,1)*.5+np.floor(q);k=smooth(p[:,1],1.6,1.9);return .020*st+.024*a+.011*b+.014*step-.050*(1-smooth(fl,0,.30))*(.35+.65*k)
def crag(p):
    s=mass(p)
    for a,b,ra,rb in SPIRE:s=join(s,cap(p,a,b,ra,rb),.045)
    s=s-rough(p)
    for i,m in enumerate(MF):
        x,y,z,q=inmaw(p,m);a,b=m[4],m[5];k=min(a,b);near=q<2.4
        if not near.any():continue
        X=x[near],y[near],z[near],q[near];lump=.018*NZ[2](p[near],9.,2);s[near]=join(s[near],ell(np.c_[X[0],X[1],X[2]+.12],(0,0,0),(a*1.22,b*1.22,.36 if k>.15 else .26))-lump,.09);lip=np.hypot((X[3]-1.13)*k,(X[2]-.015)*.9)-(.052 if k>.15 else .034)-lump;s[near]=join(s[near],lip,.13);hole=ell(np.c_[X[0],X[1],X[2]-.03],(0,0,0),(a,b,.30 if k>.15 else .2));s[near]=cut(s[near],hole+lump*.4,.02)
    return s
cv,cf=carve(crag,lo,hi,.0105,30000);cn=facing(crag,cv,.006);now(f'crag {len(cf)}')
cw=nearest(cv,9.,('hips','spine_01','spine_02','head'))
for i,m in enumerate(MF):      # lips open and close
    x,y,z,q=inmaw(cv,m);k=np.exp(-((q-1.05)/.42)**2)*smooth(np.abs(y)/m[5],.0,.35)*(np.abs(z)<.30)*.85
    for up,t in ((y>0,'a'),(y<=0,'b')):kk=(k*up)[:,None];cw=cw*(1-kk)+W1(f'maw_{i}_{t}')*kk
def cliff(p,n):
    a,b,c,e,g=NZ[0](p,1.6,3),NZ[1](p,5.,3),NZ[2](p,16.,2),NZ[3](p,46.,2),NZ[0](p+9,120.);st=NZ[3](np.c_[p[:,0]*.5,p[:,1]*3.6+.3*NZ[0](p,1.4),p[:,2]*.5],2.0,4);cr=np.exp(-(NZ[1](p+5,2.6,3)/.045)**2)*smooth(a,-.7,.4);cr2=np.exp(-(NZ[2](p+3,6.5,2)/.07)**2)*smooth(b,-.2,.9);h=.0065*b+.0045*c+.0022*e+.0009*g+.0045*st-.012*cr-.005*cr2
    v=(.98+.13*a+.12*b+.08*c+.07*e+.05*g+.12*st)*(1-.55*cr)*(1-.35*cr2);C=WET*.92*v[:,None];C=C*(1+np.array([.05,0,-.06])*st[:,None]);m=np.clip(smooth(n[:,1]+.45*b+.25*e,.35,1.05)*smooth(a,-1.2,.4),0,1)[:,None];C=C*(1-.75*m)+MOSS*.9*(1+.18*e+.12*g)[:,None]*.75*m
    run=smooth(NZ[1](np.c_[p[:,0],p[:,1]*.10,p[:,2]],13.,2)+.4*NZ[2](p,3.),.95,1.7)*smooth(p[:,1],.8,1.3)*(n[:,1]<.75);C=C*(1-.42*run[:,None])+G_(196,190,176)*.42*run[:,None]      # water running down, white with salt
    hot=np.zeros(len(p));dark=np.zeros(len(p))
    for m_ in MF:x,y,z,q=inmaw(p,m_);d_=np.clip((-z)/.24,0,1.2)*(z<.02)*(q<1.12)*np.exp(-(ell(np.c_[x,y,z-.03],(0,0,0),(m_[4],m_[5],.30 if min(m_[4],m_[5])>.15 else .2))/.045)**4);hot=np.maximum(hot,d_*smooth(1.12,.95,.6) if False else d_);dark=np.maximum(dark,np.exp(-((q-1.02)/.13)**2)*(np.abs(z)<.10))
    rib=.5+.5*np.sin(38*p[:,1]+6*a+3*b);hh=np.clip(smooth(hot,.08,.75)*(.36+.34*rib+.20*b+.16*c)*(1-.62*smooth(hot,.80,1.12)),0,.92);sm=np.clip(np.exp(-(NZ[1](p+5,2.6,3)/.022)**2)*smooth(-p[:,1]+.25*a,-1.42,-1.0)*smooth(a,-.4,.6),0,1)*.8;e_=np.maximum(hh,sm*(1-hot));C=C*(1-.55*dark[:,None])*(1-.6*np.clip(hot,0,1)[:,None])+G_(120,34,22)*.5*np.clip(hot,0,1)[:,None]
    return np.clip(C,0,1),h,np.stack([e_,e_**1.9*.42,e_**4*.14],-1)
cm,ci,cuv=coat(FG,'crag',cv,cf,None,cn,cliff,n=2048,size=1024,bumps=1024,rough=.66,cav=18,es=512);FG.put('silk|crag',cv[cm],ci,cuv,cw[cm],np.ones(3),cn[cm]);now('crag painted');MAWS=[[list(map(float,q)) for q in (m[1],m[3])] for m in MF]
# teeth: stone fangs, two rows, no two alike
_c=cliff(cv[cm],cn[cm]);_k=_c[0].min(1)-9*_c[2].max(1);PALE=int(_k.argmax());BONE=G_(196,180,150)/np.maximum(_c[0][PALE],.05)
for i,(c,d,u,w,a,b) in enumerate(MF):
    r=np.random.default_rng(80+i);sm_=min(a,b)<.15;n1=7 if sm_ else 12
    for row,(cnt,rad,L,z0,rr) in enumerate(((n1,1.03,.215,.035,.043),(n1-3,.88,.13,-.055,.027))):
        for j in range(cnt):
            t=(j+.5*(row%2)+r.uniform(-.2,.2))/cnt*2*np.pi;s_,k_=np.sin(t),np.cos(t);ln=L*(.62 if sm_ else 1)*r.uniform(.5,1.35)*(.45+.55*abs(s_)**.6);e=ragged(t,MF[i]);p0=c+u*k_*a*rad*e+w*s_*b*rad*e+d*(z0-.012);inn=n_(-(u*k_*a+w*s_*b));tip=p0+inn*ln*.80+d*ln*.50;mid=p0+inn*ln*.28+d*ln*.40
            R=np.array([1.,.86,.62,.34,.06])*rr*(.7 if sm_ else 1)*r.uniform(.85,1.2);v,f,uv,nn=tube(bez([p0-inn*.02,mid,tip],5),R,6);y=uv[:,1:];FG.put('silk|crag',v,f,np.tile(cuv[PALE],(len(v),1))+uv*.0004,(lambda q:(W1(f'maw_{i}_a') if s_>0 else W1(f'maw_{i}_b'))*q+W1('spine_02' if c[1]>1.3 else 'spine_01')*(1-q))(.85*smooth(abs(s_),0,.35)+.0),np.clip(BONE*(.30+.75*smooth(y,.05,.7))*r.uniform(.8,1.1)*(1 if row==0 else .8),0,4),nn)
now('teeth')
# legs of boulders, over a soul that shows in the seams
soul=lambda p:join(legs(p,-.05),ell(p,(0,1.02,0),(.40,.26,.36)),.10);l0,h0=v3(-1.1,0,-1.1),v3(1.1,1.12,1.1);LB=[n for n in P.B if n.startswith('leg')]+['hips']
for seed,gp,rr,mn in ((1,lambda p:.215-.03*smooth(p[:,1],.26,.05),(.62,.76),None),(5,lambda p:np.full(len(p),.100),(.42,.60),.103)):
    p,n,g=scattered(soul,l0,h0,gp,seed=seed);k=(p[:,1]>.03)&(p[:,1]<1.02)&(crag(p+n*.05)>-.03)&np.all([(lambda x,y,z,q:(q>1.55)|(z<-.40))(*inmaw(p,m_)) for m_ in MF],0)
    if mn:k&=BC.query(p)[0]>mn
    else:BC=cKDTree(p)
    p,n,g=p[k],n[k],g[k]
    for q,m,s,w in zip(p,n,g,nearest(p,30.,LB)):r=s*rng.uniform(*rr);stone(q+m*r*.12+v3(0,max(0,r*.72-q[1]-m[1]*r*.12),0),r,hard(w),m,rng.uniform(.72,.95),big=mn is None)
for k_,(a,b,c) in LEG.items():
    out=n_(c*[1,0,1]-HIPS*[1,0,1])
    for t in np.linspace(-1.05,1.05,5):d_=v3(out[0]*np.cos(t)+out[2]*np.sin(t),0,out[2]*np.cos(t)-out[0]*np.sin(t));r=.125*(1-.16*abs(t))*rng.uniform(.92,1.1);stone(c*[1,0,1]+d_*(RL[2]+.005)+v3(0,r*.66,0),r,f'leg_{k_}_3',None,big=True)
sv,sf=carve(lambda p:soul(p)+.012,l0,h0,.018,4000);sn=facing(lambda p:soul(p),sv,.01);tile(FG.tag+'-lava',FG.tex,lambda r,g:(np.clip(np.array([.10,.075,.06])*(1+.25*g(3)+.3*g(12))[...,None],0,1),g(3)*.6+g(12)*1.2),256,256,.9,.4);FG.tex['lava']=FG.tex.pop(FG.tag+'-lava')
r=np.random.default_rng(9);g=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(256,256)),s_,mode='wrap'));H_=np.clip(smooth(g(16),-.7,1.)*(.72+.25*g(5)),0,1.1);save(np.stack([H_,H_**1.9*.40,H_**4*.12],-1),FG.tag+'-lava-e.png');FG.tex['lava'].update(e=FG.tag+'-lava-e.png',es=256)
an=np.abs(sn);FG.put('silk|lava',sv,sf,np.where((an[:,0]>an[:,2])[:,None],sv[:,[2,1]],sv[:,[0,1]])*1.6,nearest(sv,14.,LB),np.ones(3),sn)
for i,(a,y,R_,r_) in enumerate(ORB):      # his children, circling
    q=C0+v3(np.sin(a)*R_,y,np.cos(a)*R_);stone(q,r_,f'orb_{i}',None,big=True,moss=1.2,seed=300+i);s=np.random.default_rng(400+i)
    for _ in range(3):d_=n_(s.normal(size=3))*r_*s.uniform(1.35,1.9);stone(q+d_,s.uniform(.022,.045),f'orb_{i}',None,big=False)
now('legs and stones')
