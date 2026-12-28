# Two stars: as tall as a man, plaited from roots over a fire, with a mane of flame leaves, an old man's face and the dog's snapped rope. (run by baaras.py)
J=P.J;side=lambda p:np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1)
def torso(p):
    q=side(p);d=join(ell(q,(0,1.40,-.01),(.235,.205,.165)),ell(q,(0,1.17,.0),(.165,.21,.125)),.07);d=join(d,ell(q,(0,.99,-.005),(.195,.125,.145)),.06);d=join(d,ell(q,(.105,1.455,.095),(.125,.085,.075)),.03);d=join(d,ell(q,(.20,1.50,-.05),(.12,.085,.10)),.05)
    for y in (1.29,1.20,1.11):d=join(d,ell(q,(.050,y,.115),(.046,.040,.028)),.014)
    return join(d,path(q,[(0,1.50,-.01),(0,1.68,.01)],[.115,.085]),.07)
tk=['hips','spine_01','spine_02','spine_03','neck_01'];plait('torso',torso,((-.36,.82,-.22),(.36,1.76,.24)),tk,[(0,1.72,.0),(0,1.45,0),(0,1.2,0),(0,.90,0)],58,60,1,L=(.30,.52),R=(.026,.042),turn=.22,reach=.42,span=(-.02,1.02),fuzz=24,step=.017,faces=2600,rad=dict(spine_03=.16,hips=.14),rows=11,wander=.28)
for S,m in (('L',1),('R',-1)):
    a=[J[f'arm_{S}_{k}'] for k in ('01','02','03')];g=a[2]+[m*.012,-.06,.035]
    sd=lambda p:join(join(join(path(p,[a[0]-[m*.05,0,0],a[1],a[2]],[.118,.074,.056]),ell(p,tuple(a[0]*.52+a[1]*.48+[0,0,.012]),(.082,.13,.086)),.05),ell(p,tuple(a[1]*.66+a[2]*.34),(.078,.115,.080)),.04),ell(p,tuple(g),(.056,.075,.050)),.03)
    k=[f'arm_{S}_collar',f'arm_{S}_01',f'arm_{S}_02',f'arm_{S}_twist',f'arm_{S}_03'];plait('arm',sd,(np.minimum.reduce(a)-.17,np.maximum.reduce(a)+.17),k,[a[0]+[-m*.16,.02,0],a[0]+[m*.02,.02,0],a[1],a[2],g+[0,-.05,.01]],36,34,10+m,L=(.34,.56),R=(.022,.036),fuzz=16,step=.017,faces=1200,span=(-.06,1.04),ends={f'arm_{S}_03':g},rad={f'arm_{S}_collar':.08});fingers(S,m,1.15)
    b=[J[f'leg_{S}_0{i}'] for i in (1,2,3)]
    sl=lambda p:join(join(join(path(p,[b[0]+[0,.02,0],b[1],b[2]+[0,.02,0]],[.142,.096,.092]),ell(p,tuple(b[0]*.55+b[1]*.45+[m*.01,0,.02]),(.125,.19,.125)),.05),ell(p,tuple(b[1]*.62+b[2]*.38+[0,0,-.03]),(.100,.14,.105)),.05),ell(p,tuple(b[2]+[m*.012,-.03,.03]),(.135,.095,.140)),.06)
    k=[f'leg_{S}_01',f'leg_{S}_02',f'leg_{S}_03'];plait('leg',sl,(np.minimum.reduce(b)-[.22,.13,.20],np.maximum.reduce(b)+[.20,.16,.22]),k,[b[0]+[-m*.02,.10,0],b[1],b[2],b[2]+[m*.05,-.12,.06]],42,36,20+m,L=(.36,.58),R=(.026,.042),fuzz=20,step=.018,faces=1500,ends={f'leg_{S}_03':b[2]+[0,-.10,.03]});foot(S,m,b[2],11,.047,.33,30+m)
# his face, long and old, and a beard of rootlets
eye=np.array([0,1.785,.190]);sc=1.62;hw=lambda V:P.follow(V,['neck_01','head'],dict(neck_01=.05,head=.17),dict(head=(0,1.86,.06)))
visage(eye,sc,hw,STERN,'face',-.128*sc,1024)
rb=np.random.default_rng(5)
def hang(p0,d,L,R,n,seed,W,sag=.6,sides=6,out=.3,rows=8,ton=1.):   # a rootlet let down from a place on him
    r=np.random.default_rng(seed);t=np.linspace(0,1,rows)[:,None];p0=np.asarray(p0,float);d=n_(d);C=p0+d*L*t*(1-.35*t)+np.array([0,-1,0])*L*sag*t**1.6+np.array([r.normal(),0,r.normal()])*.05*L*np.sin(t*5+r.uniform(0,6))
    M=np.tile(n_(np.array([d[0],0.05,d[2]+out]))[None],(rows,1));lay(C[None],M[None],(R*np.interp(t[:,0],[0,.3,.7,1],[.8,1,.7,.12]))[None],W(C),sides=sides,k=.1,ton=np.ones((1,3))*ton*r.uniform(.82,1.15))
bw=lambda C:(lambda u:P.one('jaw')*(1-smooth(u,0,.35))[:,None]+P.one('beard_1')*(smooth(u,0,.35)*(1-smooth(u,.45,.9)))[:,None]+P.one('beard_2')*smooth(u,.45,.9)[:,None])(np.linspace(0,1,len(C)))
for i in range(46):
    u=rb.uniform(-1,1);y=-.098-.028*rb.random()+.030*u*u;p=eye+np.array([u*.050,y,-.012-.045*u*u+.018*(1-abs(u))])*sc;hang(p,np.array([u*.7,-.4,.55]),rb.uniform(.20,.34)*(1.1-.4*abs(u)),rb.uniform(.009,.016),0,i,bw,ton=1.05)
for m in (1,-1):
    for i in range(5):hang(eye+np.array([m*(.010+.010*i),-.060-.003*i,.020-.004*i])*sc,np.array([m*.8,-.3,.5]),rb.uniform(.13,.19),.0085,0,100+i,bw,sag=.8,ton=1.2)
    for i in range(7):hang(eye+np.array([m*(.006+.0075*i),.016+.0050*i-.0005*i*i,.024-.0040*i])*sc,np.array([m*1.,.42-.02*i,.35]),rb.uniform(.08,.12),.0125,0,120+i,lambda C:P.one('head',len(C)),sag=.05,ton=.85,sides=5,rows=6)
# the mane: roots for hair, and leaves the colour of flame laid over one another like feathers
hc=np.array([0,1.80,-.0]);mw=lambda p:(lambda i:(lambda u:P.one('head')[0]*(1-u*.9)+(P.one(f'mane_{i}_1')[0]*(1-smooth(p[1],-1.72,-1.4)*0)*smooth(-p[1],-1.90,-1.66)*(1-smooth(-p[1],-1.62,-1.42))+P.one(f'mane_{i}_2')[0]*smooth(-p[1],-1.62,-1.42))*u)(float(smooth(-p[1],-1.88,-1.60))))(0 if abs(p[0])<.10 else 1 if p[0]>0 else 2)
def norm_(w):return w/w.sum()
fib=[];n=330
for i in range(n):
    y=1-1.55*(i+.5)/n;a=i*2.39996;q=np.sqrt(max(0,1-y*y));v=np.array([np.cos(a)*q,y,np.sin(a)*q])
    if v[2]>.56-.10*max(0,v[1]) and v[1]<.72:continue      # his face stays clear
    fib.append(v)
fib.sort(key=lambda v:v[1])
for i,v in enumerate(fib):
    r=np.random.default_rng(500+i);p=hc+v*[.150,.185,.165];d=n_(v*[.95,.50,.8]+np.array([0,.42*v[1]+.02,-.62])+r.normal(size=3)*.24);L=r.uniform(.20,.34)*(1.15 if v[1]>.2 else 1.);W=norm_(mw(p+d*L*.5));k=int(r.integers(4));ton=r.uniform(.78,1.12)
    leaf(p,d,v+np.array([0,.25,.15]),L,L*r.uniform(.34,.46),W,k,.55,.12,ton,3,.30)
    if i%2==0:hang(p,d,L*r.uniform(1.0,1.35),r.uniform(.009,.014),0,600+i,lambda C,w=W:np.repeat(w[None],len(C),0),sag=.35,sides=5,rows=7)
for i in range(110):      # and down over his shoulders and back
    r=np.random.default_rng(900+i);a=np.radians(r.uniform(58,302));t=r.random();y=1.66-.30*t;rad=.13+.15*np.sin(min(1,t*1.25)*1.57);p=np.array([np.sin(a)*rad*1.35,y,np.cos(a)*rad*.95-.02]);d=n_(np.array([np.sin(a)*.8,-.55,np.cos(a)*.75])+r.normal(size=3)*.15);L=r.uniform(.22,.34);i_=0 if abs(p[0])<.10 else 1 if p[0]>0 else 2;W=norm_(P.one('spine_03')[0]*.45+P.one(f'mane_{i_}_{2+(t>.5)}')[0]*.55);leaf(p,d,n_(np.array([np.sin(a),.55,np.cos(a)])),L,L*.42,W,int(r.integers(4)),.45,.1,r.uniform(.72,1.08),3,.28)
for S,m in (('L',1),('R',-1)):
    for i,(b_,t,o) in enumerate((('01',.45,(.9,.1,-.5)),('01',.8,(1,-.1,.3)),('02',.35,(.9,.1,-.5)),('02',.7,(1.,.0,.35)))):
        a,b=J[f'arm_{S}_{b_}'],J[f'arm_{S}_'+{'01':'02','02':'03'}[b_]];p=a+(b-a)*t+np.array([m*.06,0,0]);leaf(p,np.array([m*o[0],o[1],o[2]]),np.array([m*.3,1.,.2]),.19,.115,P.one(f'arm_{S}_{b_}'),i,.8,.2,.95)
# the rope that was tied to a dog: two turns about his waist, a knot, and the frayed end
n=512;u=(np.arange(n)+.5)/n;X,Y=np.meshgrid(u,u);st=np.abs(np.sin(np.pi*(X*3+Y*6)));fb=rnoise(n,40,40,61);h=.006*st**.6+.0007*fb;save(np.clip((G_(150,118,76)*(.35+.65*st[...,None]**.7))*(1+.09*fb[...,None]),0,1),tag+'-rope-c.png');save(tile_normal(h,.14,.20),tag+'-rope-n.png');FG.tex['rope']=dict(c=tag+'-rope-c.png',n=tag+'-rope-n.png',rough=.95,metal=0,size=256,bumps=256)
def rope(C,R,W,N=None,sides=8,ton=1.):
    C=np.asarray(C,float);N=np.tile([[0,.2,1.]],(len(C),1)) if N is None else N;V,F,U,Nn=cords(C[None],N[None],np.broadcast_to(R,(1,len(C))).astype(float),sides);FG.put('hide|rope',V,F,U*[1,5.],np.repeat(W,sides+1,0),np.ones(3)*ton,Nn)
for y0,tl,q in ((1.045,.05,0),(1.000,-.03,1.2)):
    a=np.linspace(0,2*np.pi,49);rd=np.stack([np.sin(a),0*a,np.cos(a)],1);d=np.full(49,.12);base=np.array([0,y0,0])+np.stack([0*a,tl*np.cos(a+q),0*a],1)
    for _ in range(30):d=np.clip(d-torso((base+rd*d[:,None]).astype(f4))*.8,.05,.4)
    d=nd.gaussian_filter1d(d,1.5,mode='wrap');d[-1]=d[0];C=base+rd*(d+.040)[:,None];rope(C,.027,P.follow(C,['hips','spine_01']),rd)
k0=np.array([-.085,1.01,.205]);
for q in range(2):a=np.linspace(0,2*np.pi,19);C=k0+np.stack([.034*np.cos(a+q),.030*np.sin(a+q)+.012*q,.020*np.sin(2*a)+.010],1);rope(C,.024,P.one('hips',19),sides=7)
C=curve([k0,(-.115,.90,.232),(-.105,.76,.235),(-.125,.62,.232),(-.115,.55,.225)],16);rw=P.follow(C,['hips','rope_1','rope_2','rope_3'],dict(hips=.03),dict(rope_3=C[-1]));rope(C,.023,rw)
for i in range(9):r=np.random.default_rng(i);a=r.uniform(0,6.28);d=np.array([np.cos(a)*.03,-r.uniform(.07,.13),np.sin(a)*.03]);c=bez([C[-1]+[0,.01,0],C[-1]+d*.5+[d[0]*.4,0,d[2]*.4],C[-1]+d],5);rope(c,np.linspace(.0075,.002,5),P.one('rope_3',5),sides=4,ton=1.15)
C=curve([k0+[.03,0,0],(-.03,.94,.240),(-.01,.86,.238)],8);rope(C,np.linspace(.023,.016,8),P.follow(C,['hips','rope_1'],dict(hips=.05)))
