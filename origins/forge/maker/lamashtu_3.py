# Three stars: the seal that holds her, six shadows of herself, broken amulets and a black river. (run by lamashtu.py)
SHD=[(1,.235,-.035,-.150,.90,14),(1,.395,-.130,-.190,.80,46),(1,.525,-.265,-.215,.74,78)];AM=[(-.62,.62,.30,1.),(-.50,.24,.56,1.1),(.60,.26,.50,1.05),(.66,.68,.22,.62),(.12,.42,.66,.45),(-.30,.90,.44,.35),(.48,.98,.36,.40)]
if PART=='joints':
    P.add('seal','spine_03',v3(0,NKJ[1]-.13,NKJ[2]+.14))
    for S,m in (('L',1),('R',-1)):
        for i,(_,x_,y_,z_,k_,a_) in enumerate(SHD):P.add(f'shade_{S}_{i+1}','spine_01',v3(m*x_*.35,.95,-.17))
        P.add(f'claw_{S}_1',f'shade_{S}_3',v3(m*.44,1.24,-.20));P.add(f'claw_{S}_2',f'claw_{S}_1',v3(m*.585,.985,-.13))
    P.add('river','root',v3(0,.01,0));[P.add(f'wave_{i+1}','river',v3(np.cos(i/6*2*np.pi)*.70,.02,np.sin(i/6*2*np.pi)*.70)) for i in range(6)]
    [P.add(f'amulet_{i+1}','root',v3(*q[:3])) for i,q in enumerate(AM)]
else:
    n=256;y,x=np.mgrid[:n,:n]
    tile(FG.tag+'-pelt',FG.tex,lambda r,g:((.90+.07*g((9,1.1))+.06*g((18,3)))[...,None]*np.ones(3),.9*g((9,1.1))+.9*g((20,4))),256,256,.86,.35);FG.tex['pelt']=FG.tex.pop(FG.tag+'-pelt');BLK=G_(17,15,17)
    for S,m in (('L',1),('R',-1)):
        for i,(_,x_,y_,z_,k_,a_) in enumerate(SHD):
            at=HD+v3(m*x_,y_,z_);a=np.radians(a_)*m;Ry=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]]);nk=[at+v3(0,-.03,-.01),at+v3(-m*.03,-.19,-.03),v3(m*x_*.86,at[1]-.36,z_-.03),v3(m*x_*.62,at[1]-.62,z_-.02),v3(m*x_*.45,.62,z_+.0),v3(m*x_*.5,.30,z_-.04)];rs=[.085*k_,.080*k_,.125*k_,.120*k_,.085,.012]
            L=Lioness(at,k_*1.12,.86,(nk,rs),turn=Ry);c_=f'/tmp/lam-shade{S}{i}.pkl'
            if KEEP and os.path.exists(c_):L.H,L.Jw=pickle.load(open(c_,'rb'))
            else:L.carve(faces=(4200,420),step=.0075);pickle.dump((L.H,L.Jw),open(c_,'wb'))
            for (v,f),sd in ((L.H,L.head),(L.Jw,L.jaw)):
                nn=facing(sd,v,.003);q=L.q(v);sh=np.clip(((v-eased(v,f,8))*nn).sum(1)/.006,-1,1.3);sl,_=L.slit(np.c_[np.abs(q[:,0]),q[:,1],np.where(q[:,2]>.12,.12+(q[:,2]-.12)/L.nose,q[:,2])]);FG.put('silk|pelt',v,f,np.c_[np.arctan2(q[:,0],q[:,2]+.1)*1.6,q[:,1]*4.5],f'shade_{S}_{i+1}',BLK*(1+.75*sh)[:,None]*(.55+.45*smooth(v[:,1],.35,1.1))[:,None],nn)
            for c in L.eye()[0]:e,ef=boss(L.k*.0195,90,1.);FG.put('silk|iris',e+c,ef,np.full((len(e),2),.5)+(e@np.stack([Ry@v3(1,0,0),v3(0,-1,0)],1))/(L.k*.0195)*.46,f'shade_{S}_{i+1}',G_(96,80,60))
        # one long arm on each side, reaching past hers
        A0,A1,A2=J[f'claw_{S}_1'],J[f'claw_{S}_2'],v3(m*.60,.735,.03);fg=[]
        for j,o in enumerate((-.052,-.018,.018,.052)):b=A2+v3(m*.02,-.075,.02)+v3(m*o*.35,0,o);fg.append(([A2,b,b+v3(m*.028,-.055,.012),b+v3(m*.006,-.105,.020)],[.030,.0175,.0145,.0085]))
        fg.append(([A2,A2+v3(-m*.040,-.05,.04),A2+v3(-m*.052,-.10,.052)],[.026,.0165,.0085]))
        def ar(p):
            d=path(p,[A0+v3(-m*.06,.03,0),A0,A0*.5+A1*.5+v3(m*.01,0,-.02),A1],[.085,.078,.062,.048]);d=join(d,path(p,[A1,A1*.65+A2*.35+v3(0,0,-.01),A2],[.048,.055,.034]),.03)
            for q,k in fg:d=join(d,path(p,q,k),.010)
            return d
        lo=np.minimum(A0,A2)-.17;hi=np.maximum(A0,A1)+.17;lo[1]=A2[1]-.24;v,f=carve(ar,lo,hi,.0068,3400);nn=facing(ar,v,.003);k=smooth(-v[:,1],-A1[1]-.05,-A1[1]+.05)[:,None];sh=np.clip(((v-eased(v,f,6))*nn).sum(1)/.005,-1,1.3);FG.put('silk|pelt',v,f,np.c_[np.arctan2(v[:,0]-A1[0],v[:,2]-A1[2])*.5,v[:,1]*2.6],pick(f'claw_{S}_1',len(v))*(1-k)+pick(f'claw_{S}_2',len(v))*k,BLK*(1+.75*sh)[:,None],nn)
        for q,_k in fg:d=n_(q[-1]-q[-2]);b=q[-1];X,F,U,N=tube(bez([b-d*.01,b+d*.02,b+d*.040+v3(-m*.012,0,.004)],6),np.array([.0095,.0088,.0072,.0052,.0028,.0004]),6);FG.put('silk|pelt',X,F,U*.3,f'claw_{S}_2',G_(92,84,82),N)
    now('shades')
    # ---------------------------------------------------------------- Pazuzu's face on the seal, still hot
    c0=J['seal'];chn=BODYT;z0=max([q[0][(np.abs(q[0][:,0])<.09)&(np.abs(q[0][:,1]-(c0[1]-.105))<.09)][:,2].max(initial=0) for q in FG.p['silk|mud']])+.022;SC=v3(0,c0[1]-.105,z0);RS=.104
    def rel(x,y):      # his face as heights, in parts of the seal's half width: brow, round eyes, snarling mouth, horns and ears
        a=np.abs(x);G=lambda cx,cy,rx,ry:np.exp(-(((a-cx)/rx)**2+((y-cy)/ry)**2)**1.5);h=.70*G(0,.0,.42,.52)+.30*G(.30,.10,.20,.16)+.42*G(0,-.02,.10,.26)+.30*G(.10,-.17,.10,.09)+.38*G(.24,.20,.20,.075)-.55*G(.21,.085,.085,.060)+.30*G(.21,.085,.045,.040)-.62*G(0,-.36,.25,.085)+.30*G(0,-.52,.20,.09)
        for i in range(4):h=h+.42*G(.045+.085*i,-.325,.022,.040)*(i<3)
        h=h+.40*G(.17,-.36,.030,.075);t=np.clip((y-.35)/.38,0,1);h=h+.55*np.exp(-((a-(.20+.26*t-.12*t*t*2))/.060)**2)*(y>.32)*(y<.74)+.40*G(.50,.18,.11,.20);return h
    def disc(p):q=p-SC;r_=np.hypot(q[:,0],q[:,1]);x_,y_=q[:,0]/RS*1.18,q[:,1]/RS*1.18;f=.009+.028*np.clip(rel(x_,y_),-.3,1.5)*(r_<RS*.86)+.013*np.exp(-((r_-RS*.93)/(RS*.07))**4);return np.maximum(np.maximum(q[:,2]-f,-q[:,2]-.012),(r_-RS))*.7
    v,f=carve(disc,SC-[.112,.112,.02],SC+[.112,.112,.06],.0026,5200);nn=facing(disc,v,.0016);q=(v-SC)/RS*1.18;h=rel(q[:,0],q[:,1])*(np.hypot(q[:,0],q[:,1])<1.0);lo=smooth(-h,-.55,-.05)*(np.hypot(q[:,0],q[:,1])<1.0);FG.tex['seal']=dict(rough=.38,metal=.5);FG.tex['ember']=dict(rough=.5,metal=0,glow=[.95,.30,.05])
    FG.put('metal|metal' if 'metal' in FG.tex else 'silk|grain',v,f,q[:,:2]*2,'seal',G_(178,104,66)*(1.08-.46*lo)[:,None],nn);e,ef=boss(.0062,60,1.)
    for m in (1,-1):FG.put('silk|ember',e+SC+[m*.21*RS/1.18,.085*RS/1.18,.026],ef,None,'seal',G_(255,190,90))
    HT=[(q[0],q[1]) for q in FG.p['silk|mud'][:3]]+[(V,F_)];tr=bvh(np.vstack([a for a,b in HT]),np.vstack([b+o for (a,b),o in zip(HT,np.r_[0,np.cumsum([len(a) for a,b in HT])[:-1]])]))
    for m in (1,-1):      # the chain
        C=curve([SC+v3(m*.012,RS+.012,.004),v3(m*.055,c0[1]+.055,z0-.03),v3(m*.088,NKJ[1]+.015,NKJ[2]+.05),v3(m*.080,NKJ[1]+.055,NKJ[2]-.05)],200)
        C=np.array([(lambda q:c+np.array(q[1])*max(0,.012-(c-np.array(q[0]))@np.array(q[1])))(tr.find_nearest(tuple(c))) for c in C]);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];nl=int(L[-1]/.0205)
        for i in range(nl):
            c=np.array([np.interp((i+.5)/nl*L[-1],L,C[:,j]) for j in range(3)]);d=n_(np.array([np.interp((i+.9)/nl*L[-1],L,C[:,j])-np.interp((i+.1)/nl*L[-1],L,C[:,j]) for j in range(3)]));sd=n_(np.cross(d,[0,0,1.]) if i%2 else np.cross(np.cross(d,[0,0,1.]),d));A=np.linspace(0,2*np.pi,9);X=c+np.cos(A)[:,None]*d*.0145+np.sin(A)[:,None]*sd*.0085;SM.bead(X,.0030,'silk|grain',G_(150,112,84),'seal' if i<nl*.4 else 'spine_03',4,True,step=.011)
    now('seal')
    # ---------------------------------------------------------------- the black river, curling up round her
    ripple('ink',(25,27,34),(132,152,180));lit=lambda N,X:(.62+.75*smooth(N[:,1],.1,1.)+.9*smooth(N@n_(v3(-.45,.55,.7)),.80,1.)+.5*smooth(np.hypot(X[:,0],X[:,2]),.4,.95))[:,None]*np.ones(3);nr,na=20,72;A=np.linspace(0,2*np.pi,na+1);V_=[]
    for u in np.linspace(0,1,nr):e=1+.05*np.sin(A*3+1+u*3)+.035*np.sin(A*7+2+u*5);h=.032+.030*np.maximum(np.sin(A*3-u*13),-.3)*smooth(np.array([u]),.15,.4)[0]+.012*np.sin(A*5-u*20);V_.append(np.c_[np.cos(A)*u*.80*e,.62*h*(1-u**6),np.sin(A)*u*.78*e])
    V_=np.array(V_).reshape(-1,3);k=na+1;F=np.array([q for i in range(nr-1) for j in range(na) for q in ((i*k+j,i*k+j+1,i*k+k+j),(i*k+j+1,i*k+k+j+1,i*k+k+j))]);N=normals(V_,F);F=F if N[:,1].sum()>0 else F[:,::-1];N=np.where(N[:,1:2]>0,N,-N);FG.put('silk|ink',V_,F,np.c_[np.tile(A/(2*np.pi)*2,nr),np.repeat(np.linspace(0,1,nr),k)*1.3],'river',np.clip(lit(N,V_)*.85,0,1),N);r=np.random.default_rng(6)
    for i in range(6):
        for j in range(3):      # water sweeping round her: tall at her sides, low before her, each running out to a point and the tallest curling over
            am=i/6*2*np.pi;side=np.cos(am)**2;a0=am-1.15+j*.30;hh=((.20+.40*side),.17,.06)[j]*r.uniform(.85,1.15);R0=(.74,.86,.97)[j];t=np.linspace(0,1,32);a=a0+t*(1.55,1.7,1.4)[j];y_=.03+hh*smooth(t,.22,.94)**1.2;rd=R0*(1-.13*np.sin(np.pi*t))+(.16*smooth(t,.55,.95) if j==0 else 0);C=np.c_[np.cos(a)*rd,y_,np.sin(a)*rd]
            if j<2:o_=n_(v3(np.cos(a[-1]),0,np.sin(a[-1])));e=n_((C[-1]-C[-3])*[1,.6,1]);cu=np.linspace(0,1,16)[1:];rc=(.085,.045)[j];q=cu*5.0;sp=rc*(1-.45*cu);C=np.vstack([C,C[-1]+(np.sin(q)*sp)[:,None]*e+((1-np.cos(q))*sp)[:,None]*(v3(0,.95,0)-o_*.35)])
            C=nd.gaussian_filter1d(C,1.1,axis=0,mode='nearest');t=np.linspace(0,1,len(C));Rr=np.interp(t,[0,.12,.35,.62,.80,.93,1.],[.003,.030,.066,.044,.024,.012,.001])*(1.,.72,.55)[j];X,F,U,N=tube(C,Rr,10,lambda q,b:.12*np.cos(b*2+.6)+.08*np.cos(b*5+q*8),flat=.42);k=smooth(U[:,1],.20,.62)[:,None];FG.put('silk|ink',X,F,np.c_[U[:,1]*.8,U[:,0]*.35+j*.31+i*.17],pick('river',len(X))*(1-k)+pick(f'wave_{i+1}',len(X))*k,np.clip(lit(N,X)*1.,0,1),N)
    # ---------------------------------------------------------------- the amulets that did not hold her
    r=np.random.default_rng(21)
    for i,(x_,y_,z_,k_) in enumerate(AM):
        big=k_>.7;R_=.145*k_;ang=r.uniform(0,6.28);jag=Noise(40+i);ax=n_(v3(-x_*.5,.25+.3*r.random(),1.0-abs(x_)*.5)+r.normal(size=3)*.15);u_=n_(np.cross([0,1,0],ax));t_=np.cross(ax,u_);ct=v3(x_,y_,z_)
        def sd(a,b,R_=R_,ang=ang,jag=jag,big=big):c=np.hypot(a,b)-R_;l=(a*np.cos(ang)+b*np.sin(ang))-(.12 if big else -.25)*R_+R_*.16*jag(np.stack([a/R_*.4,b/R_*.4,0*a],-1),2.,3);return np.maximum(c,l)
        off=np.array([np.cos(ang),np.sin(ang)])*R_*.42
        def boss_(a,b,R_=R_,off=off):q=np.hypot(a,b)/R_;p=[(a+off[0])/R_,(b+off[1])/R_];g=lambda cx,cy,rx,ry:np.exp(-(((p[0]-cx)/rx)**2+((p[1]-cy)/ry)**2)**2);return R_*(.12*np.exp(-((q-.86)/.07)**4)+.17*g(0,.18,.14,.14)+.15*g(0,-.14,.11,.22)+.12*g(.24,.0,.20,.055)+.12*g(-.24,.02,.20,.055)-.035*np.exp(-((np.abs(jag2(np.stack([p[0]*.5,p[1]*.5,0*a],-1),2.)))/.05)**2))
        jag2=Noise(70+i);SM.flat(sd,(-R_*1.05,-R_*1.05,R_*1.05,R_*1.05),R_/17,.020*np.sqrt(k_)+.004,2.2,lambda q,ct=ct,u_=u_,t_=t_,ax=ax,off=off:ct+(q[:,:1]+off[0])*u_+(q[:,1:2]+off[1])*t_+q[:,2:]*ax,'silk|grain',f'amulet_{i+1}',G_(178,112,78)*r.uniform(.86,1.1),edge=.010,edgetone=G_(120,70,50),uv=7.,boss=boss_)
        for k_i in (-2,-1):q=FG.p['silk|grain'][k_i];hh=np.abs((q[0]-ct)@ax)/R_;hh=(hh-np.percentile(hh,8))/(np.percentile(hh,96)-np.percentile(hh,8)+1e-6);FG.p['silk|grain'][k_i]=(*q[:5],q[5]*(.42+.80*np.clip(hh,0,1))[:,None])
    now('river and amulets')
