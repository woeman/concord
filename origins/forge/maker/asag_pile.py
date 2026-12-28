# One and two stars: the pile. Boulders all over a molten soul, one eye among them (run by asag.py)
lo,hi=v3(-1.1,.0,-1.1),v3(1.1,2.5,1.1)
EYE=[(v3(-.02,.755,.655),n_(v3(-.10,.12,1.)),.062),(v3(.02,1.62,.335),n_(v3(.03,-.02,1.)),.178)][STAR-1];ec,ed,er=EYE;ec=ec-ed*(soul(ec[None])[0]-(.075 if STAR==1 else .10))      # the eye: where, which way it looks, how large
legy=lambda p:smooth(p[:,1],HIPS[1]-.02,HIPS[1]-.25)
if STAR==1:gap=lambda p:.185-.045*legy(p)-.035*smooth(p[:,1],.22,.05)-.045*np.exp(-((p-ec)**2).sum(1)/.05)
else:gap=lambda p:.225-.015*legy(p)-.055*smooth(p[:,1],.26,.05)-.055*smooth(p[:,1],1.85,2.2)-.060*np.exp(-((p-ec)**2).sum(1)/.07)
p,n,g=scattered(soul,lo,hi,gap);k=p[:,1]>.03;p,n,g=p[k],n[k],g[k]
away=lambda q:np.linalg.norm((q-ec)-np.outer((q-ec)@ed,ed),axis=1)+(1-((q-ec)@ed>-.32))*9.
clear=away(p)>er*1.05;p,n,g=p[clear],n[clear],g[clear];W=nearest(p,30.)
hard=lambda w:(lambda o:(o.__setitem__(w.argmax(),1.),o)[1])(np.zeros(NB))
for q,m,s,w in zip(p,n,g,W):
    r=s*rng.uniform(.62,.76);far=away(q[None])[0]
    if far<er*1.12+r*.75:
        r=(far-er*1.12)/.75
        if r<.05:continue
    stone(q+m*r*.12+v3(0,max(0,r*.72-q[1]-m[1]*r*.12),0),r,hard(w),m,rng.uniform(.70,.92),big=True)
big=len(STONES);BC=cKDTree(p)
p,n,g=scattered(soul,lo,hi,lambda q:np.full(len(q),.088 if STAR==1 else .105),seed=5);d,_=BC.query(p);o=(d>(.082 if STAR==1 else .105))&(p[:,1]>.04)&(away(p)>er*1.25)      # pebbles where the big ones leave room
for q,m,w in zip(p[o],n[o],nearest(p[o],30.)):r=rng.uniform(.042,.066)*(1 if STAR==1 else 1.2);stone(q+m*.045,r,hard(w),m,.85,big=False)
for k_,(a,b,c) in LEG.items():      # knuckles of stone round each foot
    out=n_(c*[1,0,1]-HIPS*[1,0,1]) if STAR>1 else v3(np.sign(c[0])*.35,0,.95)
    for t in np.linspace(-1.05,1.05,5):
        d_=v3(out[0]*np.cos(t)+out[2]*np.sin(t),0,out[2]*np.cos(t)-out[0]*np.sin(t));r=(.088 if STAR==1 else .115)*(1-.16*abs(t))*rng.uniform(.92,1.1);stone(c*[1,0,1]+d_*(RL[2]+.005)+v3(0,r*.66,0),r,f'leg_{k_}_3',None,big=True)
if STAR==1:      # packing behind the head, seen only when it turns
    pp,pn,_=scattered(lambda q:soul(q)+.055,np.array([-.6,.2,.16]),np.array([.6,1.2,.50]),lambda q:np.full(len(q),.115),seed=9)
    for a,b in zip(pp,pn):
        if .20<a[2]<.46 and a[1]>.46:stone(a,.092,hard(W1('spine_02' if a[2]<.36 else 'head')),b,flat=.8,big=True,moss=.6,tone=.72);STONES[-1]['keep']=1
now(f'{big} boulders, {len(STONES)-big} smaller')
# round the eye: a ring of stones, leaning in
u=n_(np.cross([0,1,0],ed));w_=np.cross(ed,u);EB=hard(nearest((ec-ed*.1)[None],30.)[0]);cnt=9 if STAR==1 else 12
for i in range(cnt):
    t=i/cnt*2*np.pi+.2;q=ec+(u*np.cos(t)+w_*np.sin(t))*er*(1.62 if STAR==1 else 1.42);r=er*(.66 if STAR==1 else .47)*rng.uniform(.88,1.14);stone(q-ed*(.012+.02*(np.sin(t)<-.3)),r,EB,ed,1.05,big=STAR==2,moss=.35,tone=.9)
if STAR==1:      # a heavy brow over it, and a lip below
    for m in (-1,0,1):stone(ec+u*m*.095+v3(0,.125-.02*abs(m),.03),.078,EB,None,big=True)
    for m in (-1,1):stone(ec+u*m*.065+v3(0,-.13,.0),.07,EB,None,big=True)
T_=np.linspace(0,2*np.pi,33);prof=[(1.25,-.03,.05),(1.02,-.05,.16),(.90,-.10,.30),(.62,-.17,.55),(.30,-.24,.80),(.0,-.27,.95)] if STAR==2 else [(1.35,-.045,.40),(.9,-.02,.70),(.5,.008,.9),(.0,.018,.97)]      # how wide, how deep, where on the picture
P0=np.array([ec+(u*np.cos(t)+w_*np.sin(t))*er*a+ed*(z if STAR==2 else z*.8) for a,z,_ in prof for t in T_]);f=np.array([q for i in range(len(prof)-1) for j in range(32) for q in ((i*33+j,i*33+33+j,i*33+j+1),(i*33+j+1,i*33+33+j,i*33+34+j))]);N=normals(P0,f)
if (N@ed).sum()<0:f=f[:,::-1];N=-N
FG.put('silk|eye',P0,f,np.array([(t/(2*np.pi),v) for _,_,v in prof for t in T_]),EB,np.ones(3),N)
r=np.random.default_rng(5);n=256;vv,uu=np.mgrid[:n,:n]/n;g=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(n,n)),s_,mode=('nearest','wrap')))
if STAR==2:heat=np.clip(np.exp(-((vv-.20-.035*g(9))/.13)**2)*(.75+.35*g(7))+.25*np.exp(-((vv-.5)/.10)**2)*smooth(g((14,3)),.0,1.2),0,1.2)
else:heat=np.clip(smooth(vv,.30,.62)*(.62+.24*g((12,4)))+.35*smooth(vv,.66,.8)-1.1*np.exp(-(((uu-.25)/.05)**2))*0,0,1.25)*(1-.95*smooth(vv,.86,.92))
E_=np.stack([heat,heat**1.8*.42,heat**3.4*.12],-1);save(np.clip(E_*.5+np.array([.05,.035,.03]),0,1),FG.tag+'-eye-c.png');save(np.dstack([np.full((n,n),.5),np.full((n,n),.5),np.ones((n,n))]),FG.tag+'-eye-n.png');save(E_,FG.tag+'-eye-e.png');FG.tex['eye']=dict(c=FG.tag+'-eye-c.png',n=FG.tag+'-eye-n.png',e=FG.tag+'-eye-e.png',rough=.8,metal=0,size=256,bumps=64,es=256)
# the soul: what glows between the stones. At one star only a little, at two it runs in every seam
hole=(lambda p:cut(soul(p)+.012,cap(p,ec+ed*.3,ec-ed*.22,er*1.25,er*.9),.02)) if STAR==2 else (lambda p:soul(p)+.012+.095*np.exp(-((p[:,2]-.34)/.13)**4))
sv,sf=carve(hole,lo,hi,.016,{1:5000,2:6500}[STAR]);sn=facing(hole,sv,.01);sw=nearest(sv,14.);c3=n_(np.random.default_rng(1).normal(size=(3,3)))
tile(FG.tag+'-lava',FG.tex,lambda r,g:(np.clip(np.array([.10,.075,.06])*(1+.25*g(3)+.3*g(12))[...,None],0,1),g(3)*.6+g(12)*1.2),256,256,.9,.4);FG.tex['lava']=FG.tex.pop(FG.tag+'-lava')
r=np.random.default_rng(9);g=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(256,256)),s_,mode='wrap'));H_=np.clip((smooth(g(16),-.7,1.) if STAR==2 else .75*smooth(g(18),.35,1.7))*(.72+.25*g(5)),0,1.1);save(np.stack([H_,H_**1.9*.40,H_**4*.12],-1),FG.tag+'-lava-e.png');FG.tex['lava'].update(e=FG.tag+'-lava-e.png',es=256)
an=np.abs(sn);U=np.where((an[:,0]>an[:,2])[:,None],sv[:,[2,1]],sv[:,[0,1]])*1.6;FG.put('silk|lava',sv,sf,U,sw,np.ones(3),sn);now('soul')
if STAR==2:      # it weeps: runs of melt down from the eye, over the stones
    cs=np.array([s['c'] for s in STONES]);AV=np.vstack([s['V'] for s in STONES]);AF=np.vstack([s['F']+o for s,o in zip(STONES,np.r_[0,np.cumsum([len(s['V']) for s in STONES])[:-1]])]);TR=bvh(AV,AF)
    for x0,L,r0 in ((-.012,.50,.030),(.055,.24,.022),(-.075,.16,.018)):
        y=np.linspace(0,1,30);q=np.array([ec+u*(x0+.012*np.sin(t*9+x0*50))+v3(0,-er*1.02-t*L,.3) for t in y]);X=[]
        for a in q:h=TR.ray_cast(tuple(a),(0,0,-1),.6);X.append(np.array(h[0])+[0,0,.004] if h[0] is not None else a*[1,1,0]+[0,0,X[-1][2] if X else .3])
        X=np.array(X);X[:,2]=nd.gaussian_filter1d(nd.maximum_filter1d(X[:,2],3),1.);R=r0*(1-.55*y)*(1+.25*np.sin(y*17+x0*90));R[-3:]*=[1.35,1.5,.6];v,f,uv,nn=tube(X,R,7);FG.put('silk|lava',v,f,np.c_[uv[:,0]*.30+x0*7,uv[:,1]/max(uv[:,1].max(),1e-6)*L*1.9],nearest(v,14.,('hips','spine_01','spine_02')),np.ones(3),nn)
if STAR==2:      # the children: small men of stones, no two alike
    for i,(p,h) in enumerate(KIDS):
        t='child_%d'%i;tp=t+'_top';s=h;s_=np.random.default_rng(60+i);jt=lambda:s_.normal(size=3)*.012*s/.4
        for m in (-1,1):
            for y,r in ((.07,.105),(.20,.085)):stone(p+v3(m*.105*s,y*s,.02*s)+jt(),r*s*1.05,t,None,big=r*s>.05)
            for k,(x,y,r) in enumerate(((.22,.66,.105),(.285,.52,.088),(.30,.38,.095))):stone(p+v3(m*x*s,y*s,.03*s+.02*k*s)+jt(),r*s*1.05,tp,None,big=False)
        for y,r in ((.33,.155),(.48,.185),(.64,.205)):stone(p+v3(0,y*s,0)+jt(),r*s,t if y<.4 else tp,None,big=True)
        for a in range(6):b=a*1.05;stone(p+v3(np.sin(b)*.13*s,(.52+.1*(a%2))*s,np.cos(b)*.11*s),.085*s,tp,None,big=False)
        stone(p+v3(0,.86*s,.03*s),.150*s,tp,None,big=True,moss=1.5)
        for m in (-1,1):e=p+v3(m*.052*s,.875*s,.168*s);v,f=ball(1);FG.put('silk|eye',e+v*.021*s,f,np.full((len(v),2),(.4,.20)),tp,np.ones(3),v)
