# (part of belserpent.py) three stars: the bronze snakes wound about him, the helmet they make, and the broken beam on his back
FG.tex['coil']=dict(c=FG.tex['skin']['c'],n=FG.tex['skin']['n'],rough=.27,metal=.55,size=384,bumps=384)
def bronzehead(p,n,d):c=BRONZE*(.80+.26*smooth(p[:,1],-.1,.2))[:,None];d['inside']=A_([.20,.10,.07]);return c*(1-.35*d['stripe'][:,None])
VB=Viper(FG,(1050,420),bronzehead,squash=(.90,.90,1.0),name='coilhead',mat='silk|coilhead',rough=(.40,.2),n=512,size=320,cell=(.026,.030),seam=.75,carve=shapehead,label='bel',pack=.024);FG.tex['coilhead'].pop('s',None);FG.tex['coilhead'].update(rough=.42,metal=.3)
wc=[(V,TSO)];trunkskin=[q for q in FG.p['hide|skin']][0];BODYT=bvh(np.vstack([V,trunkskin[0]]),np.vstack([TSO,trunkskin[1]+len(V)]));ALLW=np.vstack([VQ,trunkskin[0]]);ALLP=np.vstack([WQ,trunkskin[4]])
def hug(C,r,T=BODYT,n=3,sm=1.5):
    O=None
    for k in range(n):
        q=[T.find_nearest(tuple(c)) for c in C];P0=A_([a[0] for a in q]);N0=A_([a[1] for a in q]);d=((C-P0)*N0).sum(1);C=C+N0*np.maximum(0,r-d)[:,None];O=N0
        if k<n-1:C=nd.gaussian_filter1d(C,sm,axis=0,mode='nearest')
    return C,n_(nd.gaussian_filter1d(O,3,axis=0,mode='nearest'))
def wound(C,O,r,W,shade=1.,sides=12,ring=.62,head=None,hs=.26,hb='spine_03',tail=.35,turn=(0,0,0)):      # one bronze snake: its back turned outward; r may be a function of 0..1
    S=Serpent(C,.5,2,2,'w');k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];S.D=n_(np.stack([np.interp(S.t,k,O[:,i]) for i in range(3)],1));L0=S.L
    th=lambda s_:r*np.interp(np.asarray(s_,float)/L0,[0,tail*.4,tail,.9,1.],[.10,.55,1.,1.,.80]);V_,F,U,q,a,N=S.skin(th,sides=sides,ring=ring);bk=(1-smooth(np.abs(a)/np.pi,.05,.55))[:,None];t=BRONZE*(.34+.74*bk)*(1+.10*NZ[1](V_,8.))[:,None]*shade;gr=smooth(NZ[2](V_,5.),.6,1.6)[:,None]*.45;t=t*(1-gr)+G_(104,116,84)*gr*shade;wq=np.stack([np.interp(q,k,W[:,i]) for i in range(W.shape[1])],1);FG.put('silk|coil',V_,F,U*[1,1.],wq,t,N)
    if head is not None:
        at,R=head;VB.place(at,R,hs,hb,hb,eye=(.98,.66,.20),tongue=None,fangs=(.8,.7,.5),fine=80,big=.85);FG.p.setdefault('silk|eye2',[]).extend(FG.p.pop('silk|eye'))
def aim(f,up):f=n_(A_(f,float));up=A_(up,float);u=n_(up-f*(up@f));return np.stack([np.cross(u,f),u,f],1)
def intohead(C,O,d,up,l=.10,hs=.26):e=C[-1]+n_(A_(d,float))*l;R=aim(d,up);T=n_(C[-1]-C[-4]);b=bez([C[-1],C[-1]+T*l*.5,e-R[:,2]*l*.5,e],8)[1:];return np.vstack([C,b]),np.vstack([O,np.tile(R[:,1],(7,1))]),(e,R)
# ------------------------------------------------------------------ round his waist and ribs, across his chest and about his neck
KY=[(24,.60),(10,.74),(-18,.86),(-70,.90),(-150,.925),(-240,.945),(-330,.97),(-400,1.03),(-490,1.06),(-580,1.08),(-670,1.125),(-735,1.19),(-800,1.225),(-890,1.21),(-985,1.22),(-1050,1.27),(-1095,1.36),(-1130,1.44),(-1190,1.485),(-1280,1.515),(-1370,1.485),(-1440,1.445),(-1530,1.485),(-1620,1.53),(-1710,1.49),(-1766,1.42)]
an=np.radians([k[0] for k in KY]);yy=A_([k[1] for k in KY]);u=np.linspace(0,1,len(KY));from scipy.interpolate import PchipInterpolator as PI
uu=np.linspace(0,1,420);aa=nd.gaussian_filter1d(PI(u,an)(uu),4,mode='nearest');hy=nd.gaussian_filter1d(PI(u,yy)(uu),6,mode='nearest');rr=girth(hy,aa);rr=np.where(rr<.05,.12,rr);rr=nd.gaussian_filter1d(np.maximum(rr,nd.maximum_filter1d(rr,9)*.96),3);RB=.050
C=np.c_[np.sin(aa)*(rr+RB*.95),hy,np.cos(aa)*(rr+RB*.95)-.01];C,O=hug(C,RB*.80+.012);C,O,hd_=intohead(C,O,(.25,-.35,.9),(.1,.9,.35),.12);WW=share(ALLP,C,ALLW,8);WW[:,[i for i,b in enumerate(B) if b.startswith(('fist','index','thumb'))]]=0;ar=[i for i,b in enumerate(B) if b.startswith('arm') and 'collar' not in b];WW[:,ar]*=.2;WW/=WW.sum(1,keepdims=True);WW=nd.gaussian_filter1d(WW,5,axis=0,mode='nearest');wound(C,O,RB,WW,head=hd_,hs=.29,hb='spine_03',tail=.10);now('coils')
# ------------------------------------------------------------------ one on each arm, wound down to the wrist
for S,m in (('R',-1),('L',1)):
    A1,E1,W0=[J[f'arm_{S}_{i}'] for i in ('01','02','03')];tt=np.linspace(0,1,150);T0_=PI([0,.10,.28,.42,.55,.95,1.],[.50,.62,.86,1.10,1.36,1.86,1.93])(tt);turns=PI([0,.25,.42,.55,1.],[0,1.15,1.55,1.9,4.5])(tt)*tau*m;ax_=np.where((T0_<1)[:,None],A1+(E1-A1)*T0_[:,None],E1+(W0-E1)*(T0_-1)[:,None]);d1,d2=n_(E1-A1),n_(W0-E1);kk=smooth(T0_,.85,1.15)[:,None];dd_=n_(d1*(1-kk)+d2*kk);e1=n_(np.cross(dd_,[0,0,1.]));e2=np.cross(dd_,e1);oo=v3(m*.8,.35,.35);turns=turns-turns[-1]+np.arctan2(oo@e2[-1],oo@e1[-1]);o=np.cos(turns)[:,None]*e1+np.sin(turns)[:,None]*e2;rr=[]
    for c,q in zip(ax_,o):h=BT.ray_cast(tuple(c+q*.22),tuple(-q),.22);rr.append(.22-h[3] if h[0] is not None else .06)
    ra_=.036;rr=nd.gaussian_filter1d(np.minimum(rr,.135),3);C=ax_+o*(rr+ra_*.70)[:,None];w=share(WQ,C,VQ,8);w[:,[i for i,b in enumerate(B) if not b.startswith('arm_'+S)]]=0;w/=w.sum(1,keepdims=True)+1e-9;w=nd.gaussian_filter1d(w,3,axis=0,mode='nearest');C,O,hd_=intohead(C,o,n_(d2*.8+o[-1]*.8),o[-1],.10);w=np.vstack([w,np.repeat(w[-1:],7,0)]);kw_=np.r_[np.zeros(len(w)-22),np.linspace(0,1,16),np.ones(6)][:,None];w=w*(1-kw_)+W1(f'arm_{S}_03')*kw_;wound(C,O,ra_,w,head=hd_,hs=.24,hb=f'arm_{S}_03',tail=.25)
now('arm coils')
# ------------------------------------------------------------------ the helmet: bronze, open only at the eyes and down the middle, and nothing to be seen inside
Rh=P.head;HC=J['head']+[0,P.g,0];un_=lambda p:(p-J['head'])/Rh+HC
def win(q):x=np.abs(q[...,0]);y=q[...,1];w=np.interp(y,[.68,.720,.788,.808,.840,.875],[.044,.024,.031,.062,.067,.062])-.0;top=(y-(.882-.22*np.maximum(x-.030,0)))*.8;return np.maximum(np.maximum(x-w,top),.06-q[...,2])
def helm(q):
    e=np.stack([np.abs(q[...,0]),q[...,1],q[...,2]],-1);d=ell(e,(0,.862,.042),(.098,.112,.124));d=join(d,cap(e,(.064,.840,.070),(.052,.722,.112),.040,.024),.022);d=join(d,cap(e,(.045,.83,-.03),(.050,.700,-.030),.055,.050),.03);w=win(q);ck=(q[...,1]<.812)*(q[...,2]>.03);rim=.0085*np.exp(-((w-.004)/.0075)**2)+ck*(.0055*np.exp(-((w-.024)/.0045)**2)+.0045*np.exp(-((w-.041)/.0045)**2))+.007*np.exp(-((q[...,1]-.905-.05*(q[...,2]-.05))/.0055)**2)*(w>.012)+.007*np.exp(-((np.abs(q[...,0])-.075+.35*(q[...,1]-.78))/.005)**2)*(q[...,2]>.07)*(q[...,1]<.80)*(q[...,1]>.70);o=(d-rim).astype(f4);inn=ell(e,(0,.835,.040),(.083,.150,.102));return cut(cut(o,inn.astype(f4),.004),w.astype(f4),.004)
hv,hf=solid(helm,(-.16,.62,-.13),(.16,1.02,.22),.0042,5200);hn=facing(helm,hv);hp=J['head']+(hv-HC)*Rh;v_,f_,uv=boxmap(hp,hf,3.2);ed=np.exp(-((win(hv)-.003)/.007)**2)[:,None];dark=(ell(hv,(0,.835,.040),(.087,.154,.106))<.006)[:,None];tn=(BRONZE*1.15*(1-ed)+BRONZE*1.6*ed)*np.where(dark,.10,1.);FG.put('silk|engraved',hp[v_],f_,uv,'head',tn[v_],hn[v_])
HT=bvh(hp,hf);ys_=np.r_[np.linspace(.705,.788,10),.795,.802,np.linspace(.808,.868,7)];hw=lambda y:np.interp(y,[.68,.720,.788,.808,.840,.875],[.044,.024,.031,.062,.067,.062])+.004
half=[(-hw(y),y) for y in ys_]+[(x,.882-.22*max(abs(x)-.030,0)+.003) for x in np.linspace(-.048,.048,7)]+[(hw(y),y) for y in ys_[::-1]];E=[]
for x,y in half:p_=J['head']+(A_([x,y,.30])-HC)*Rh;h=HT.ray_cast(tuple(p_),(0,0,-1.),.5);E.append(A_(h[0]) if h[0] is not None and h[3]<.24*Rh else (E[-1]*[0,0,1]+A_([p_[0],p_[1],0]) if E else p_*[1,1,0]+[0,0,J['head'][2]+.14*Rh]))
E=A_(E);E[:,2]=nd.gaussian_filter1d(E[:,2],1.);SM.bead(E+[0,0,.004],.0062,'silk|plate',BRONZE*1.35,pick('head',len(E)),8,False,step=.009)
bv,bq=boss(1.,200,1.);FG.tex['void']=dict(rough=1.,metal=0);FG.put('silk|void',J['head']+(bv*[.076,.115,.082]+[0,.815,.030]-HC)*Rh,bq,None,'head',A_([.012,.009,.008]),bv)
# coils over the crown: one long snake, in and out of itself
def crown(pts,r,n=170):C=[];O=[];p=A_(pts,float);u=np.linspace(0,1,len(p));q=np.linspace(0,1,n);az,el,li=[nd.gaussian_filter1d(PI(u,p[:,i])(q),3,mode='nearest') for i in range(3)];d=np.stack([np.sin(np.radians(az))*np.cos(np.radians(el)),np.sin(np.radians(el)),np.cos(np.radians(az))*np.cos(np.radians(el))],1);R_=1/np.linalg.norm(d/A_([.100,.114,.126]),axis=1);return J['head']+(d*R_[:,None]+[0,.862,.042]-HC)*Rh+d*(li*1.)[:,None],d
rc=.034;pts=[(112,-30,.120),(103,-10,.150),(98,14,.090),(80,34,.036),(35,42,.034),(-20,42,.034),(-75,34,.034),(-140,20,.034),(-215,20,.036),(-265,36,.044),(-300,52,.066),(-345,60,.062),(-385,56,.060),(-430,40,.068),(-480,36,.052),(-540,46,.060),(-600,62,.088),(-650,76,.092),(-690,72,.094)]
C,O=crown(pts,rc);C,O,hd_=intohead(C,O,(-.18,.10,1),(0,1,-.1),.09);wound(C,O,rc,pick('head',len(C)),head=hd_,hs=.23,hb='head',tail=.12)
pts=[(-108,-34,.110),(-100,-12,.150),(-96,14,.095),(-72,44,.046),(-20,56,.050),(35,54,.048),(80,40,.056),(130,30,.040),(190,14,.034),(235,8,.034),(262,-8,.075),(268,-26,.120),(258,-42,.095)]
C,O=crown(pts,rc,130);wound(C,O,rc*.92,pick('head',len(C)),shade=.92,tail=.15);now('helmet')
# ------------------------------------------------------------------ a beam from the temple, broken at both ends: mouldings along its face, worn and bitten
BL,BH,BD=2.10,.38,.33;tilt=np.radians(-25);RB_=np.array([[np.cos(tilt),-np.sin(tilt),0],[np.sin(tilt),np.cos(tilt),0],[0,0,1.]])@eu((8,0,0)).T
def beam(p):      # x along, y up, z towards us
    x,y,z=p[...,0],p[...,1],p[...,2];fy=BH/2;st=.050*smooth(y,.045,.055)+.022*smooth(y,.095,.102)+.014*np.exp(-((y+.005)/.012)**2)+.014*np.exp(-((y+.105)/.014)**2)-.012*np.exp(-((y-.075)/.007)**2);d=np.maximum(np.maximum(np.abs(y)-fy,z-(BD/2-.050+st)),-z-BD/2)
    a,b,c=NZ[0](p.reshape(-1,3),3.,2).reshape(x.shape),NZ[1](p.reshape(-1,3),8.,2).reshape(x.shape),NZ[2](p.reshape(-1,3),26.).reshape(x.shape);eg=np.maximum(np.abs(y)-fy,np.maximum(z-BD/2,-z-BD/2));cor=smooth(np.abs(y)/fy+np.abs(z)/(BD/2),1.45,2.);d=d+.0025*c+.004*b+.050*np.clip(b*.8+a*.5-.55,0,1.4)*cor;e=np.abs(x)-BL/2+.035*a+.030*b+.012*c+.16*np.where(x<0,y,-y);return np.maximum(d,e*.8)
bv_,bf_=solid(beam,(-1.30,-.26,-.24),(1.30,.26,.26),.0095,7200);bn_=facing(beam,bv_,.004);v_,f_,uv=boxmap(bv_,bf_,1.9);FG.tex['beam']=stonepic(FG.tag+'-beam',base=(.80,.735,.62),n=768,seed=9,size=448);end=smooth(np.abs(bv_[:,0]),BL/2-.14,BL/2-.04);hol=np.exp(-((bv_[:,1]-.075)/.012)**2)+np.exp(-((bv_[:,1]-.045)/.012)**2)+.8*np.exp(-((bv_[:,1]+.028)/.012)**2)+.8*np.exp(-((bv_[:,1]+.082)/.012)**2);t=(1+.10*NZ[0](bv_,3.)+.07*NZ[1](bv_,9.))*(1-.42*np.clip(hol,0,1)*(bv_[:,2]>.05)*(1-end))*(1+.10*end);st=smooth(NZ[1](bv_*[1,.4,1]+3,5.,2),.4,1.6)[:,None];tn=np.clip(t[:,None]*A_([.78,.74,.68])*(1-st*A_([.16,.20,.25])),0,1.15)
toB=lambda p:J['beam']+np.asarray(p)@RB_.T;FG.put('hide|beam',toB(bv_[v_]),f_,uv,'beam',tn[v_],bn_[v_]@RB_.T)
FG.tex['rope']=dict(FG.tex['leather'],size=128);ROPE=G_(150,116,74);r2=np.random.default_rng(5)
for xx,k in ((-.50,0),(-.455,1),(-.41,2),(.52,3),(.565,4),(.61,5)):
    lp=A_([[xx+.02*np.sin(q*2+k),0,0] for q in np.linspace(0,tau,41)]);q=np.linspace(0,tau,41);d=np.stack([0*q,np.sin(q),np.cos(q)],1);rad=[]
    for c,dd in zip(lp,d):
        s_=np.linspace(.08,.34,53);vv=beam(c+dd*s_[:,None]);i=np.where(vv>0)[0];rad.append(s_[i[0]] if len(i) else .24)
    rad=np.maximum(nd.maximum_filter1d(rad,3,mode='wrap'),.1)+.012;pp=toB(lp+d*rad[:,None]);SM.bead(pp,.0165,'silk|rope',ROPE*(.9+.05*(k%3)),np.repeat(W1('beam')[None],41,0),7,True,twist=70,step=.022)
for x0,l in ((-.45,.34),(-.40,.20),(.55,.36),(.60,.22)):p0=toB([x0,-.20,.12]);q=np.linspace(0,1,9);C=p0+np.c_[.03*np.sin(q*5+x0*9),-l*q,.02*np.sin(q*4)];SM.bead(C,.014,'silk|rope',ROPE*.92,np.repeat(W1('beam')[None],9,0),6,False,twist=50,step=.024);SM.bead(C[-1:]+np.linspace(0,1,6)[:,None]*[0,-.06,0],.020,'silk|rope',ROPE*.8,np.repeat(W1('beam')[None],6,0),6,False)
for m,(xa,ya) in ((-1,(-.36,.10)),(1,(.32,.12))):      # over both shoulders and under his arms, so that he really carries it
    a0=toB([xa,ya,.16]);a1=toB([xa*.9,-.16,.16]);C=curve([a0,[m*.165,1.555,-.12],[m*.150,1.535,.02],[m*.150,1.43,.14],[m*.175,1.31,.15],[m*.20,1.22,.05],[m*.17,1.16,-.12],a1],90);C,_=hug(C,.026,TT,3,1.);w=share(WQ,C,VQ,6);w[:,ar]*=.15;w/=w.sum(1,keepdims=True);SM.bead(C,.020,'silk|rope',ROPE,w,7,False,twist=60,step=.026)
now('beam')
