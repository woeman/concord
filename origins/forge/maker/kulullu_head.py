# Kulullu's beard, hair, cap and the fins behind his ears. Run by kulullu.py.
HEADT=bvh(V,F_);Y=P.hd(P.eye)[1];ks=np.array([(k+.15)/BN for k in range(BN)]);pick=lambda n,k:np.repeat(one(n)[None],k,0)
def beardw(t):
    W=np.zeros((len(t),len(P.B)));k=np.clip(np.interp(t,np.r_[ks,1.2],np.arange(BN+1)),0,BN-.001);i=np.minimum(k.astype(int),BN-1);f=smooth(k-i,.35,1.);n=np.arange(len(t));B=[P.B.index(b) for b,_ in BC];hd=smooth(t,.02,.20);W[n,np.array(B)[i]]+=(1-f)*hd;W[n,np.array(B)[np.minimum(i+1,BN-1)]]+=f*hd;W[:,P.B.index('jaw')]+=(1-hd);return W
def snap(p,o=.004):q=HEADT.find_nearest(tuple(p));return np.array(q[0])+np.array(q[1])*o,np.array(q[1])
r=np.random.default_rng(40+STAR);NL={1:(19,17,13),2:(21,19,15),3:(21,19,15)}[STAR];LW={1:.0185,2:.0200,3:.0215}[STAR];wide={1:.082,2:.098,3:.104}[STAR];curl_={1:.006,2:.013,3:.012}[STAR]
for lay,n in enumerate(NL):
    for i in range(n):
        a=(i+.5)/n*2-1;ax=abs(a);sg=np.sign(a);w=lay/2
        root=P.hd([sg*np.interp(ax,[0,.35,.7,1],[0,.036,.060,.069]),np.interp(ax,[0,.35,.7,1],[.728,.733,.752,.800])+.014*w+.004*r.normal(),np.interp(ax,[0,.35,.7,1],[.150,.132,.088,.055])]);root,no=snap(root,.002)
        end=np.clip((.97-.58*ax**1.3-.20*w*r.random())*r.uniform(.84,1.05),.14,1.);m=int(8+end*{1:7,2:12,3:16}[STAR]);t=np.linspace(0,1,m);q=t*end;C_=np.array([np.interp(q,np.linspace(0,1,80),ctr[:,j]) for j in range(3)]).T
        sp_=wide*(1-{1:.42,2:.50,3:.62}[STAR]*smooth(q,.35,1.))*a*(1.0-.25*w);dep=(.028+.020*(w-.4))*np.sqrt(max(.05,1-a*a*.8))*(1-.5*q);ph=r.uniform(0,6.28);wv=curl_*np.sin(q*(8 if STAR==1 else 21)+ph)
        G=C_+np.c_[sp_+wv,0*t,dep+.6*wv*np.cos(ph)];k=smooth(t,0,.30+.45*smooth(ax,.6,1.))[:,None];st=root+no*(.010+.008*w)*np.minimum(t*8,1)[:,None]+(v3(0,-1,0)*.7+no*.3)*(t*end*LB)[:,None];C=st*(1-k)+G*k;C[0]=root-no*.006;C=nd.gaussian_filter1d(C,.8,axis=0,mode='nearest')
        Rr=LW*r.uniform(.8,1.2)*(.50+.75*np.sin(np.pi*np.clip(t*.75+.15,0,1)))*(1-.90*smooth(t,.76,1.))*(1-.35*smooth(ax,.75,1.));tn=HAIR*r.uniform(.72,1.15)
        R.lock(C,Rr,tn,beardw(q),5,.62,1.2 if STAR==1 else 2.2,seed=i+lay*7)
for sg in (-1,1):
    for i in range(4):
        root,no=snap(P.hd([sg*(.004+.008*i),.7655-.001*i,.165]),.003);e=P.hd([sg*(.028+.011*i),.722-.014*i*(1 if STAR<3 else 1.8),.158-.006*i]);C=bez([root-no*.003,root+no*.014+v3(sg*.018,-.002,0),e+v3(0,.03,.016),e],10);t=np.linspace(0,1,10);R.lock(C,.0105*(1.1 if STAR<3 else 1.2)*(.5+.75*np.sin(np.pi*np.clip(t*.75+.15,0,1)))*(1-.92*smooth(t,.6,1)),HAIR*r.uniform(.8,1.12),beardw(t*.12),6,.65,seed=i)
    def onface(x,y,o=0.):h=HEADT.ray_cast((x,y,P.hd([0,0,.045])[2]+.4),(0,0,-1),.5);return np.array(h[0])+np.array(h[1])*o
    q=np.linspace(0,1,17);bx=sg*P.hd([1,0,0])[0]*np.linspace(.0085,.0530,17);by=Y+np.interp(q,[0,.3,.65,1],[.0185,.0255,.0300,.0205])      # a brow: one full soft band lying along the ridge over his eye
    C=nd.gaussian_filter1d(np.array([onface(a,b) for a,b in zip(bx,by)]),1.2,axis=0,mode='nearest');X,F,U,N=tube(C,np.interp(q,[0,.10,.35,.7,1],[.0030,.0078,.0088,.0066,.0010]),12,None,.38,u0=v3(0,1,0));FG.put('silk|hair',X,F,U*[.9,.8],'head',HAIR*.80,N)
    g=np.random.default_rng(7+sg)
    for i in range(44):      # and fine hairs over it: standing up by the nose, lying outward along the rest
        t0=g.uniform(-.02,.80);k=np.linspace(0,1,5);u=t0+k*g.uniform(.12,.20);up=np.interp(t0,[0,.3,.8],[.0085,.0030,-.0010]);x=np.interp(u,q,bx);y=np.interp(u,q,by)+g.uniform(-.0060,.0050)*(1-.5*max(t0,0))+up*k;R.lock(np.array([onface(a,b,.0026+.0010*np.sin(np.pi*w)) for a,b,w in zip(x,y,k)]),.0011*g.uniform(.8,1.3)*np.array([.5,1,1,.7,.1]),HAIR*g.uniform(.75,1.25),pick('head',5),4,.7,seed=i)
def hang(n,ln,sweep,lays,wd,tone,top_=.080):      # hair laid from the brow back over the skull and down the neck
    for i in range(n):
        a=np.pi+(i+.5-n/2)/n*sweep+r.normal()*.05;lay=i%len(lays);y=Y+lays[lay];d=v3(np.sin(a),0,np.cos(a));h=HEADT.ray_cast(tuple(P.hd([0,0,.045])*[1,0,1]+[0,y,0]+d*.4),tuple(-d),.4)
        if h[0] is None:continue
        p=np.array(h[0]);out=[p-d*.008,p+d*(.008+.003*lay)+v3(0,.003,0)];v=n_(d*.5+v3(0,-1,-.4));ph=r.uniform(0,6.28);L_=ln*(1-.30*abs(np.sin(a)))*r.uniform(.8,1.15);m=9
        for k in range(m):
            v=n_(v*.7+v3(-d[0]*.05,-1,-.16)*.45);p=out[-1]+v*L_/m;q=HEADT.find_nearest(tuple(p));c,no=np.array(q[0]),np.array(q[1]);s_=(p-c)@no;g=.011+.006*lay
            if s_<g:p=p+no*(g-s_)
            out.append(p+v3(np.cos(a),0,-np.sin(a))*.004*np.sin(k*.9+ph))
        t=np.linspace(0,1,len(out));k_=.6*smooth(t,.4,1)[:,None];R.lock(nd.gaussian_filter1d(np.array(out),.8,axis=0,mode='nearest'),wd*r.uniform(.8,1.2)*(.6+.6*np.sin(np.pi*np.clip(t*.8+.12,0,1)))*(1-.92*smooth(t,.66,1)),tone*r.uniform(.70,1.12),pick('head',len(out))*(1-k_)+pick('spine_03',len(out))*k_,5,.6,1.6,seed=i)
if STAR==1:
    for i in range(46):      # combed back wet from the brow, over the crown
        a=(i%23+.5)/23*2-1;lay=i//23;x0=a*.062;out=[];x=x0*P.head;s_=v3(0,Y+.03,J['head'][2]+.02)
        el=np.linspace(.62-.25*abs(a)**2+.22*lay,3.35 if abs(a)<.5 else 3.0,13)      # over the top in an arc from the brow to the nape
        for e_ in el:
            d=n_(v3(np.sin(a*1.15)*max(.25,abs(np.sin(e_))*.55+.45),np.sin(e_),np.cos(e_)));h=HEADT.ray_cast(tuple(s_+d*.45),tuple(-d),.45)
            if h[0] is None:continue
            out.append(np.array(h[0])+np.array(h[1])*(.006+.006*lay+.004*np.sin(e_*5+i)))
        if len(out)<6:continue
        out=np.array(out);out[0]-=n_(out[0]-s_)*.012;t=np.linspace(0,1,len(out));R.lock(nd.gaussian_filter1d(out,.8,axis=0,mode='nearest'),.0165*r.uniform(.8,1.2)*(.55+.6*np.sin(np.pi*np.clip(t*.75+.12,0,1)))*(1-.9*smooth(t,.72,1)),HAIR*r.uniform(.8,1.35),pick('head',len(out)),5,.45,1.8,seed=i)
    for m in (1,-1):      # and back from the temples, over the ears
        for i in range(10):
            y0=Y+.100-.0135*i;out=[]
            for a in np.linspace(.62+.05*max(0,i-3),2.75,12):
                d=v3(m*np.sin(a),0,np.cos(a));yy_=y0-(.050+.006*i)*smooth(a,1.,2.7)+.016*np.sin((a-.6)*1.6)+.004*np.sin(a*5+i*2);h=HEADT.ray_cast(tuple(P.hd([0,0,.045])*[1,0,1]+[0,yy_,0]+d*.4),tuple(-d),.4)
                if h[0] is not None:out.append(np.array(h[0])+d*(.006+.004*(i%2)))
            out=np.array(out);out[0]-=n_(out[0]*[1,0,0])*.010;t=np.linspace(0,1,len(out));R.lock(nd.gaussian_filter1d(out,1.,axis=0,mode='nearest'),.0205*r.uniform(.85,1.2)*(.45+.7*np.sin(np.pi*np.clip(t*.75+.12,0,1)))*(1-.9*smooth(t,.74,1)),HAIR*r.uniform(.8,1.3),pick('head',len(out)),6,.34,1.8,seed=i)
    hang(20,.15,2.1,(.02,-.01,-.04),.017,HAIR)
else:hang({2:26,3:30}[STAR],{2:.22,3:.34}[STAR],{2:3.6,3:3.9}[STAR],(.045,.022,-.005),{2:.018,3:.020}[STAR],HAIR)
now('hair')
if STAR>1:
    MT='metal|metal';stuffs(FG.tex,seed=31,tarnish={2:1.,3:.35}[STAR],tag=tg);FG.tex['metal'].update(size=384);TONE={2:BRONZE,3:GOLD}[STAR]
    A=np.arange(48)/48*TAU;yb=Y+.052;cz=(P.hd([0,.85,.045]))[2]
    def skull(y):
        o=[]
        for a in A:d=v3(np.sin(a),0,np.cos(a));h=HEADT.ray_cast(tuple(v3(0,y,cz)+d*.4),tuple(-d),.4);o.append(.4-h[3] if h[0] is not None else 0)
        return nd.gaussian_filter1d(np.array(o),1.5,mode='wrap')
    r0=np.maximum(skull(yb),skull(yb+.02))+.012;ax_=r0.mean();TH={2:.27,3:.36}[STAR];nv=22;v=np.linspace(0,1,nv);pr=nd.gaussian_filter1d(np.interp(v,[0,.10,.45,.66,.80,.90,.96,1.],[1.,1.,.95,.90,.80,.62,.40,.0]),.6,mode='nearest');pr[-1]=0      # tall, a little narrower toward the top, and closed with a low dome
    rise=np.interp(v,[0,.80,.90,.96,1],[0,TH*.80,TH*.91,TH*.98,TH*1.01]);X=[];U=[]
    for q,(k,h_) in enumerate(zip(pr,rise)):
        rr=(r0*(1-smooth(v[q],0,.4))+ax_*smooth(v[q],0,.4)*(r0/ax_)**.5)*k
        for j in range(49):a=j/48*TAU;X.append([np.sin(a)*rr[j%48],yb+h_-.012*np.cos(a)*(1-v[q])*0,cz+np.cos(a)*rr[j%48]-.03*h_]);U.append((j/48*4,v[q]*2))
    X=np.array(X);F=np.array([z for i in range(nv-1) for j in range(48) for a in [i*49+j] for z in ((a,a+1,a+49),(a+1,a+50,a+49))]);N=normals(X,F);cc=X-[0,0,cz];
    if (N*(cc*[1,0,1])).sum()<0:F=F[:,::-1];N=-N
    for i in range(nv):N[i*49]=N[i*49+48]=n_(N[i*49]+N[i*49+48])
    y_=np.repeat(v,49);FG.put(MT,X,F,np.array(U),'head',TONE*(.80+.22*smooth(y_,.1,.9))[:,None],N)
    rad=lambda h,a:np.interp((a%TAU)/TAU*48,np.arange(49),np.r_[r0,r0[:1]])**1*np.interp(h/TH,rise/TH,pr)*(lambda k:(1-k)+k*(ax_/np.interp((a%TAU)/TAU*48,np.arange(49),np.r_[r0,r0[:1]]))**.5)(smooth(h/TH,0,.4))
    on=lambda h,a,o=0.:np.stack([np.sin(a)*(rad(h,a)+o),yb+h,cz+np.cos(a)*(rad(h,a)+o)-.03*h],-1)
    a=np.linspace(0,TAU,65)
    for h_,rr,k in ((.006,.0105,1.12),(.030,.0060,1.0)):SM.bead(on(np.full(65,h_),a,.002),rr/1.4,MT,TONE*k,pick('head',65),8,True,step=.016)
    SM.bead(on(np.full(65,TH*.70),a,.001),.0062/1.4,MT,TONE*1.1,pick('head',65),7,True,step=.016)
    for t_,(h0,up_,sz_) in enumerate({2:((.030,.105,1.),),3:((.028,.095,1.08),(.150,.085,.86))}[STAR]):      # bull's horns, laid close: thick where they spring from the side, sweeping forward and up, the tips turned out over the brow
        for m in (1,-1):
            q=np.linspace(0,1,22);an=m*np.interp(q,[0,.6,1],[2.05,.86,.46]);an=nd.gaussian_filter1d(an,2.,mode='nearest');h=h0+.012*(1-q)+up_*q**2.1;Rh=.0275*sz_*np.interp(q,[0,.05,.5,.85,1],[.80,1.,.80,.40,.09]);C=on(h,an,Rh*.62+.020*smooth(q,.70,1.)*sz_);X_,F,U,N=tube(C,Rh,10,lambda v_,b:.075*np.cos(v_*62)*(1-smooth(v_,.35,.75)),.92,u0=v3(0,1,0));FG.put(MT,X_,F,U*[1,3],'head',(TONE*1.22 if STAR==3 else G_(186,164,128))*(.66+.50*U[:,1:2]),N)
    c=on(np.array([.040]),np.array([0.]),.006)[0];SM.lathe([(-.004,.022),(.004,.022),(.007,.017),(.005,.011),(.010,.008),(.013,.0)],c,(0,.05,1),MT,'head',TONE*1.25,16)      # a sun disc over the brow
    if STAR==3:
        for i in range(26):      # a crown of short upright plumes round the rim, as on the caps of the gods
            q=i/26*TAU;o=v3(np.sin(q),0,np.cos(q));p=on(np.array([TH*.66]),np.array([q]),.001)[0];C=np.array([p,p+v3(0,.030,0)+o*.004,p+v3(0,.058,0)+o*.006]);SM.tube(C,np.array([.0085,.0125,.004]),MT,'head',GOLD*1.15,6,flat=.45,uv=(1,1))
    for m in (1,-1):      # fins where his ears would be
        e_=P.hd([m*.078,.815,.035]);k={2:.076,3:.104}[STAR];b=[e_+v3(0,.030,.012),e_+v3(m*.004,.0,.004),e_+v3(0,-.034,.006)];tp=[e_+v3(m*.55,1.25,-.45)*k,e_+v3(m*.95,.55,-.55)*k,e_+v3(m*.80,-.05,-.65)*k,e_+v3(m*.35,-.55,-.35)*k];K.sail(b,tp,one('head'),one('head'),v3(m*.3,0,1),0,bow=.10,rows=6,cols=9,spines=5,thick=SP*.62,ray=RAY)
    now('cap')
