# ------------------------------------------------------------------ what each star adds. Run inside ashmedai.py
if k1:      # stockings, so that nobody sees
    Q=body.part((V[:,1]<.62)&(ARM<.1)).finer(1);SM.shell(Q,'silk|satin',G_(122,104,56),.012+.004*np.sin(Q.V[:,1]*70+np.sin(Q.V[:,0]*40)*2)*smooth(Q.V[:,1],.10,.2),.004,5.);X=J['neck_01']
if STAR>1:
    S_=wingspec(STAR);SH=Shim(P,S_);f0=np.array(S_['leg']['foot']);HORN=G_(150,112,70)
    fv,ff=bd.mesh(SH.foot,(-.04,-.01,-.26),(.50,.44,.42),.0062,4400)
    W=np.zeros((len(fv),len(B)));lo=smooth(-fv[:,1],-.13,-.06);fr=smooth(fv[:,2]-f0[2],.04,.12)*lo;W[:,IX('leg_L_02')]=1-lo;W[:,IX('leg_L_03')]=lo-fr;W[:,IX('toe_L')]=fr;nz=Noise(5)
    def pf(p,n,b,g):r=np.hypot(p[:,0]-f0[0],p[:,2]-f0[2]);sh=p[:,1]>.105;s=np.where(sh,p[:,1]/.027,r/.024);fr=np.abs(s%1-.5)*2;front=np.where(sh,smooth(n[:,2],-.2,.3),smooth(n[:,1],.0,.45));gr=smooth(fr,.70,1.)*front;c=HORN*(1+.12*nz(p,14,3)+.08*nz(p,60))[:,None];c=c*(1-.55*gr)[:,None]+G_(214,170,110)*(.16*np.clip(b,0,1.5))[:,None];return c,.0034*np.sqrt(np.clip(1-fr**2,0,1))*front+.0006*nz(p,90),.62+0*fr,0*fr
    V_,F_,U2=bd.skin(FG,[(fv,ff,W,0)],'leg',1024,400,320,pf);W_=FG.p['silk|leg'][0][4];mv,mf,_=bd.mirror(V_,F_);SW=[B.index(n.replace('_L','_R',1)) if '_L' in n else B.index(n.replace('_R','_L',1)) if '_R' in n else i for i,n in enumerate(B)];FG.put('silk|leg',mv,mf,U2,W_[:,SW])
    save(np.full((8,8,3),.9),tg+'claw-c.png');FG.tex['claw']=dict(c=tg+'claw-c.png',rough=.35,metal=0,size=8)
    for m,q in ((1,'L'),(-1,'R')):
        z=np.array([m,1,1.])
        for i,(pts,r) in enumerate(SH.toes()):e=np.array(pts[-1]);d=n_((e-np.array(pts[-2]))*[1,0,1]);t=np.linspace(0,1,9);k=1.62;L=.085*k;Cn=e+d*(L*np.sin(t*1.25)*.86-.012*k)[:,None]+np.array([0,1.,0])*(.024*k*np.sin(t*2.5)-.040*k*t**1.8)[:,None];Cn[:,1]=np.maximum(Cn[:,1],.004);X,Fc,U3,Nc=tube(Cn,r*.82*(1-t)**.72+.0006,8,None,1.1);FG.put('hide|claw',X*z,Fc if m>0 else Fc[:,::-1],U3,f'leg_{q}_03' if i==3 else f'toe_{q}',G_(196,172,132)*(.55+.45*t[np.minimum(np.arange(len(X))//9,8)])[:,None],Nc*z)
        t=np.linspace(0,1,9);b0=np.array(S_['leg']['ankle'])*.35+f0*.65+[0,.035,-.035];Cn=b0+np.array([.10,.10,-1.])*(.135*t)[:,None]+np.array([0,1.,0])*(.060*t**2)[:,None];X,Fc,U3,Nc=tube(Cn,.020*(1-t)**.8+.0006,8);FG.put('hide|claw',X*z,Fc if m>0 else Fc[:,::-1],U3,f'leg_{q}_02',G_(206,184,146),Nc*z)      # the cock's spur
    # wings blacker than the night behind them, the edges catching a little fire
    bd.feathersheet(tg+'feather',1024,7);FG.tex['feather']=dict(c=tg+'feather-c.png',n=tg+'feather-n.png',rough=.60,metal=.8,size=576,bumps=480,q=82,nq=80);INK=G_(44,52,80);BLUE=G_(62,82,132);EMB=G_(120,74,48);BL=bd.Blades()
    def col(kind,c,i):
        b=.80+.30*np.modf(i*.618+.2)[0]
        def f(t,x):base=INK*b*(.70+.42*t)[:,None];sheen=np.clip(np.sin(t*5+x*1.4+i),0,1)[:,None]*(.40 if kind=='great' else .30);rim=(smooth(np.abs(x),.75,1.)*smooth(t,.3,1.)*(.20 if kind=='great' else .34))[:,None];return (base*(1-sheen)+BLUE*b*sheen)*(1-rim)+EMB*rim
        return f
    for m in (1,-1):bd.wing(SH,m,col,lambda k:BL,seed=5+m,th=.014,covers=(.50,.30));bd.armcoat(FG,SH,m,lambda p,t:INK*(.85+.45*t)[:,None]+EMB*(.14*t)[:,None],.092,under=INK*.8)
    BL.put(FG,'hide|feather');now('wings')
metal=lambda r,g:((.90+.05*g(3)-.10*smooth(g(20),.2,1.6)+.03*g(1))[...,None]*np.array([1,.97,.92]),g(2)*.4+g(9)*.8)
if STAR>1:clay.tile(tg+'metal',FG.tex,metal,n=256,size=256,rough=.30,bump=.25);FG.tex['metal']=FG.tex.pop(tg+'metal');FG.tex['metal'].update(metal=.55);MT='silk|metal'
if k2:      # the chain that Benaiah put on him, broken off
    w=J['arm_L_03'];e=n_(w-J['arm_L_02']);IRON=G_(128,122,120);SM.lathe([(-.034,.050),(-.030,.058),(-.012,.055),(.012,.055),(.030,.058),(.034,.050),(.034,.044),(-.034,.044)],w-e*.005,e,MT,'arm_L_03',G_(200,160,96),22)
    top=J['chain_1'];n=21;ln=.047
    for i in range(n):
        p=top+[0,-ln*i,0];t=np.linspace(0,2*np.pi,13);a=np.array([1,0,0]) if i%2 else np.array([0,0,1.]);C_=p+np.cos(t)[:,None]*[0,.032,0]+np.sin(t)[:,None]*a*.0185;X,Fc,U3,Nc=tube(C_,np.full(13,.0078),6,cap=False);c=min(i*ln/.30,2.999);k=int(c);FG.put(MT,X,Fc,U3*2,f'chain_{k+1}',IRON,Nc)
if k3:
    # the crown he took from Solomon
    H0=hd([0,.905,.028]);rx,rz=.0885*HEAD,.112*HEAD;A=np.linspace(0,2*np.pi,97);v=np.linspace(0,1,7);prof=np.interp(v,[0,.12,.2,.8,.88,1],[1.02,1.05,1.0,1.03,1.09,1.07]);tilt=lambda X:X+np.array([0,0,0])*0
    nA=161;A=np.linspace(0,2*np.pi,nA);saw=np.abs(((A/(2*np.pi)*8+.5)%1)-.5)*2;big=np.cos(A*4)>0;tall=np.where(big,.085,.060)*(1+.25*(np.cos(A)>.92));hb=.050+tall*(1-saw)**1.7;nv=9;v=np.linspace(0,1,nv)[:,None]
    def ring(h,o=0):q=1.03+.55*np.maximum(h-.03,0)+3.2*np.maximum(h-.03,0)**2+o;return np.stack([H0[0]+np.sin(A)*rx*q,H0[1]-.012+h-.010*np.cos(A),H0[2]+np.cos(A)*rz*q],-1)
    G=ring(v*hb);W=np.zeros((nv,nA,len(B)));W[...,IX('head')]=1;N=C.sheet(G,W,MT,GOLD*1.05,lining=GOLD*.55,out=(G-H0)*[1,0,1],uv=6,th=.009);C.border(G,W,N,'bottom',.044,tone=1.2,lift=.004,rep=4,inset=.004)
    C.cord(G[0],.0085,MT,GOLD*1.1,W[0],8);C.cord(G[-1],.0052,MT,GOLD*1.2,W[-1],6);C.cord(ring(np.full((1,nA),.049))[0]+0,.0060,MT,GOLD*1.1,W[0],6)
    for i in range(8):      # a pearl on each low point, a lily on each tall one, garnets in the band
        a=i/8*2*np.pi;o=np.array([np.sin(a),0,np.cos(a)]);la=np.array([np.cos(a),0,-np.sin(a)]);j=int(round(i/8*(nA-1)));p=G[-1,j]
        if i%2:vb,fb=boss(.0085,60,1.);FG.put(MT,vb+p+[0,.004,0],fb,vb[:,:2]*9,'head',G_(236,206,150))
        else:
            for ang in (-1.05,0,1.05):d=np.array([0,1.,0])*np.cos(ang)+la*np.sin(ang);l=.034 if ang==0 else .024;SM.tube(p+d*np.linspace(-.004,l,6)[:,None]+o*(.006*np.linspace(0,1,6)**2)[:,None],np.array([.005,.0085,.0095,.0075,.004,.0008]),MT,'head',GOLD*1.25,6)
            vb,fb=boss(.0150,70,.7);R=np.stack([la,[0,1,0],o],1);FG.put('silk|gem',vb@R.T+ring(np.full((1,nA),.062))[0][j]+o*.004,fb,vb[:,:2]*20+.5,'head',G_(170,16,26))
    save(np.full((8,8,3),.95),tg+'gem-c.png');FG.tex['gem']=dict(c=tg+'gem-c.png',rough=.34,metal=0,size=8)
    # jars of wine and mirrors, going round him
    def jar(at,bone,h,tone,lean,seed):
        r=np.random.default_rng(seed);ax=n_(np.array(lean,float));p=np.array([(0,.0),(0,.16),(.03,.17),(.06,.12),(.14,.22),(.28,.31),(.42,.33),(.56,.27),(.68,.15),(.76,.105),(.88,.105),(.95,.145),(1.,.150),(.985,.115),(.90,.075)])*h;SM.lathe(p,np.array(at)-ax*h*.45,ax,MT,bone,tone,20,uv=(3,3));o=np.array(at)-ax*h*.45;u=n_(np.cross(ax,[.3,.2,1.]));Cn=bez([o+ax*h*.93+u*h*.12,o+ax*h*1.02+u*h*.30,o+ax*h*.80+u*h*.42,o+ax*h*.50+u*h*.30],14);SM.tube(Cn,np.full(14,.030*h/ .3*.3+.004),MT,bone,tone,8)
        for q,rr in ((.36,.335),(.50,.312),(.72,.13)):t=np.linspace(0,2*np.pi,25);v_=np.cross(ax,u);SM.tube(o+ax*h*q+(np.cos(t)[:,None]*u+np.sin(t)[:,None]*v_)*h*rr,np.full(25,.016*h),MT,bone,np.minimum(tone*1.5,1),6)
    def mirror_(at,bone,h,face_,lean):
        n=n_(np.array(face_,float));up=n_(np.array(lean,float));up=n_(up-n*(up@n));u=np.cross(up,n);t=np.linspace(0,2*np.pi,41);c=np.array(at)+up*h*.18;E=c+np.cos(t)[:,None]*u*h*.27+np.sin(t)[:,None]*up*h*.36;SM.tube(E,.026*h*(1+.35*np.abs(np.sin(t*8))),MT,bone,GOLD,8);X=np.vstack([c+n*.01*h,c+n*.004+(E[:-1]-c)*.97]);Fm=np.array([(0,i+1,(i+1)%40+1) for i in range(40)]);nn=np.vstack([n]*41)+(X-c)*1.2
        for sg in (1,-1):Y=X if sg>0 else X-n*.02*h;f_=Fm if (np.cross(Y[1]-Y[0],Y[2]-Y[0])@n)*sg>0 else Fm[:,::-1];uv=np.c_[(X-c)@u/(h*.6)+.5,(X-c)@up/(h*.8)+.5];FG.put('silk|glass' if sg>0 else MT,Y,f_,uv,bone,np.ones(3) if sg>0 else BRONZE,n_(nn*sg))
        SM.lathe(np.array([(0,.02),(.04,.045),(.10,.03),(.22,.026),(.28,.05),(.31,.13),(.335,.14),(.34,0)])*h,c-up*h*.38,-up,MT,bone,GOLD,14);vb,fb=boss(.05*h,60,1.);FG.put(MT,vb+c+up*h*.40,fb,vb[:,:2]*9,bone,GOLD)
    y,x=np.mgrid[0:128,0:128]/127.;g=np.clip(.35+.55*(1-y)+.25*np.exp(-((x-y*.6-.25)/.10)**2),0,1.2);save(np.clip(g[...,None]*np.array([.66,.72,.80]),0,1),tg+'glass-c.png');FG.tex['glass']=dict(c=tg+'glass-c.png',rough=.10,metal=.2,size=128,lift=.35)
    WINE=G_(92,40,34);CLAY=G_(124,108,92);BR=G_(150,96,56)      # an arch of them over him, as if on a wheel standing behind his back
    def p(a,r=.97):t=np.radians(a);return np.array([np.sin(t)*r,1.42+np.cos(t)*r,.30])
    jar(p(-106,.90),'ring_a',.36,WINE,(-.25,1,.1),1);jar(p(-13,1.0),'ring_b',.36,WINE,(.4,1,.1),2);jar(p(15,1.02),'ring_c',.37,CLAY,(-.5,1,.1),3);jar(p(43),'ring_a',.35,WINE,(-.35,1,0),4);jar(p(97,.98),'ring_c',.35,GOLD*.85,(.12,1,.1),5)
    mirror_(p(69),'ring_b',.46,(-.25,0,1),(.22,1,0));mirror_(p(-134,.92),'ring_c',.44,(.3,.1,1),(-.38,1,0));now('jars and mirrors')
