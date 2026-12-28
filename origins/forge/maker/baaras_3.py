# Three stars: the root has become a tree on fire. A face in the trunk, two great root hands it drags itself by, spirits flying from the light. (run by baaras.py)
J=P.J;side=lambda p:np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1);W1=lambda n:(lambda C:P.one(n,len(C)))
TK=['hips','trunk_1','trunk_2','head','crown'];tr=dict(hips=.42,trunk_1=.36,trunk_2=.32,head=.12,crown=.30)
def trunk(p):
    q=side(p);d=path(p,[(0,.05,-.04),(0,.40,-.02),(0,.80,.0),(0,1.30,.0),(0,1.75,-.02)],[.60,.47,.375,.315,.285]);d=join(d,ell(q,(.18,1.90,-.02),(.20,.18,.19)),.10);d=join(d,ell(q,(.23,.50,.18),(.18,.40,.18)),.12);return join(d,ell(q,(0,1.44,.16),(.20,.26,.14)),.08)
tw=lambda V:P.follow(V,TK,tr)
plait('trunk',trunk,((-.62,-.02,-.62),(.62,2.12,.62)),TK,[(0,2.02,-.02),(0,1.5,-.0),(0,.9,0),(0,.0,-.02)],78,54,1,L=(.36,.62),R=(.034,.056),turn=.16,reach=.62,span=(-.02,1.10),fuzz=20,step=.022,faces=3000,rad=tr,rows=13,wander=.20)
for n,(pts,r) in BR.items():
    C=curve(pts,13);rr=np.linspace(r,r*.26,13);sd=lambda p:path(p,[tuple(c) for c in C],list(rr));k=['crown',f'branch_{n}_1',f'branch_{n}_2'];plait('br'+n,sd,(np.min(C,0)-.2,np.max(C,0)+.2),k,pts,13,9,60+ord(n),L=(.50,.78),R=(.022,.036),turn=.35,span=(-.02,1.0),step=.020,faces=600,ends={k[2]:pts[3]},rad=dict(crown=.16),rows=9,reach=.3)
for S,m in (('L',1),('R',-1)):
    a=[J[f'arm_{S}_{k}'] for k in ('01','02','03')];st=np.array([m*.18,.72,.10]);g=a[2]+[m*.02,-.02,.07]
    sd=lambda p:join(path(p,[tuple(q) for q in (st,a[0],a[1],a[2])],[.17,.158,.135,.108]),ell(p,tuple(g),(.155,.075,.125)),.06);k=['hips']+[f'arm_{S}_0{i}' for i in (1,2,3)]
    plait('arm',sd,(np.minimum(st,np.minimum.reduce(a))-.22,np.maximum(st,np.maximum.reduce(a))+.24),k,[tuple(q) for q in (st,a[0],a[1],a[2],a[2]*.4+g*.6)],34,26,10+m,L=(.36,.58),R=(.030,.050),turn=.35,span=(0,1.05),fuzz=8,step=.022,faces=1500,ends={k[3]:g},rad=dict(hips=.10),rows=10,reach=.3)
    for i in range(5):
        c=[a[2]*.7+J[f'claw_{S}_{i}_1']*.3+[0,.01,0],J[f'claw_{S}_{i}_1'],J[f'claw_{S}_{i}_2'],TIP[S,i]*.55+J[f'claw_{S}_{i}_2']*.45+[0,.02,.02],TIP[S,i]];kk=[f'arm_{S}_03',f'claw_{S}_{i}_1',f'claw_{S}_{i}_2'];finger(c,.076 if i else .066,lambda V:P.follow(V,kk,ends={kk[2]:TIP[S,i]}),n=13)
for k,(d,L) in enumerate(RT):    # the spread of roots round his foot
    for q in range(3):
        s=np.array([d[2],0,-d[0]])*(q-1)*(1 if k%2 else -1);l=L*(1.05 if q==1 else rng.uniform(.74,.92));pts=[np.array([0,.98+.12*(q==1),-.02])+d*.27+s*.06,np.array([0,.60,-.01])+d*.40+s*.10,d*.55+s*.15+[0,.27,0],d*.68+s*.23+[0,.085+.03*(q==1),0]*np.ones(3),d*(l*.86)+s*(.34+.05*k%2*.1)+[0,.055,0],d*l*1.06+s*.30+[0,.008,0]];kk=['hips',f'root_{k}_1',f'root_{k}_2'];finger(pts,.098 if q==1 else .070,lambda V:P.follow(V,kk,dict(hips=.45),{kk[2]:d*L}),n=15)
for i,a in enumerate((-40,-27,-13,0,13,27,40)):     # and before him, between the hands
    q=np.random.default_rng(40+i);a=np.radians(a+q.uniform(-3,3));d=np.array([np.sin(a),0,np.cos(a)]);s=np.array([d[2],0,-d[0]])*q.uniform(-.07,.07);l=q.uniform(.80,.98);finger([np.array([0,.92,.0])+d*.33,np.array([0,.55,0])+d*.44+s,d*.56+s+[0,.25,0],d*.70-s+[0,.075,0],d*l+[0,.008,0]],q.uniform(.075,.095),lambda V:P.one('hips',len(V))*smooth(-V[:,1],-.75,-.45)[:,None]+P.one('trunk_1',len(V))*(1-smooth(-V[:,1],-.75,-.45))[:,None],n=12)
# the face, half the height of a man, sunk into the wood
eye=np.array([0,1.53,.392]);sc=3.05;hw=lambda V:P.follow(V,['trunk_2','head','jaw'],dict(trunk_2=.03,head=.16,jaw=.04),dict(head=(0,1.75,.25),jaw=(0,1.27,.36)))
visage(eye,sc,hw,STERN,'face',-.128*sc,1024,blendz=-.075*sc)
rb=np.random.default_rng(5)
def hang(p0,d,L,R,seed,W,sag=.6,sides=7,out=.3,rows=9,ton=1.):
    r=np.random.default_rng(seed);t=np.linspace(0,1,rows)[:,None];p0=np.asarray(p0,float);d=n_(d);C=p0+d*L*t*(1-.35*t)+np.array([0,-1,0])*L*sag*t**1.6+np.array([r.normal(),0,r.normal()])*.05*L*np.sin(t*5+r.uniform(0,6));M=np.tile(n_(np.array([d[0],.05,d[2]+out]))[None],(rows,1));lay(C[None],M[None],(R*np.interp(t[:,0],[0,.3,.7,1],[.8,1,.7,.12]))[None],W(C),sides=sides,k=.1,ton=np.ones((1,3))*ton*r.uniform(.82,1.15))
bw=lambda C:(lambda u:P.one('jaw')*(1-smooth(u,0,.35))[:,None]+P.one('beard_1')*(smooth(u,0,.35)*(1-smooth(u,.45,.9)))[:,None]+P.one('beard_2')*smooth(u,.45,.9)[:,None])(np.linspace(0,1,len(C)))
for i in range(44):u=rb.uniform(-1,1);p=eye+np.array([u*.050,-.098-.026*rb.random()+.030*u*u,-.010-.045*u*u+.016*(1-abs(u))])*sc;hang(p,np.array([u*.55,-.6,.42]),rb.uniform(.42,.70)*(1.1-.5*abs(u)),rb.uniform(.015,.027),i,bw,ton=1.05,sag=.62)
for m in (1,-1):
    for i in range(5):hang(eye+np.array([m*(.010+.010*i),-.060-.003*i,.018-.004*i])*sc,np.array([m*.8,-.35,.45]),rb.uniform(.24,.34),.015,100+i,bw,sag=.8,ton=1.2)
    for i in range(7):hang(eye+np.array([m*(.006+.0075*i),.016+.0050*i-.0005*i*i,.024-.0040*i])*sc,np.array([m*1.,.42-.02*i,.35]),rb.uniform(.13,.20),.022,120+i,W1('head'),sag=.05,ton=.85,sides=5,rows=6)
    for i in range(11):    # roots that frame the face and lead the eye to it
        y=.115-.024*i;x=.074-.020*(i-4.5)**2/20;hang(eye+np.array([m*x,y,-.050+.012*np.sin(i)])*sc,np.array([m*.35,.5-.16*i,.35]),rb.uniform(.22,.36),rb.uniform(.018,.028),150+i,W1('trunk_2') if i<5 else W1('head'),sag=.5,ton=.9,rows=8)
# the crown: boughs of burning leaves in thick clumps
def boughs():   # a spray of leaves painted on one sheet, so that a card holds a whole twig
    from PIL import Image as I
    A=I.open(tag+'-leaf-c.png').convert('RGBA');E_=I.open(tag+'-leaf-e.png').convert('RGB');n=1024;o=I.new('RGBA',(n,n));g=I.new('RGB',(n,n));r=np.random.default_rng(4)
    for k in range(4):
        cx,cy=(k%2)*512,(k//2)*512;lay_=[]
        for i in range(19):t=(i+.5)/19;sd=1 if i%2 else -1;lay_.append((t,sd*(82-52*t+r.uniform(-22,22)) if i<18 else 0,r.uniform(.27,.40)*(1.05-.30*t)))
        C=I.new('RGBA',(512,512));G=I.new('RGB',(512,512))
        for t,a,s in lay_:
            q=int(r.integers(4));b=(q%2*512,q//2*512,q%2*512+512,q//2*512+512);z=int(512*s);im=A.crop(b).resize((z,z),1);em=E_.crop(b).resize((z,z),1);big=I.new('RGBA',(2*z,2*z));big.paste(im,(z//2,0));eb=I.new('RGB',(2*z,2*z));eb.paste(em,(z//2,0));big=big.rotate(a,resample=2);eb=eb.rotate(a,resample=2);p=(256+int(18*np.sin(t*7+k))-z,int(500-t*400)-z);al=big.getchannel('A').point(lambda v:255 if v>120 else 0)
            f=float(r.uniform(.15,1.));big=I.merge('RGBA',[c.point(lambda v:int(v*(.45+.55*f))) for c in big.split()[:3]]+[al]);C.paste(big,p,al);G.paste(eb.point(lambda v:int(v*f)),p,al)
        o.paste(C,(cx,cy));g.paste(G,(cx,cy))
    a=np.asarray(o).astype('f4')/255;A_=a[...,3]>.5;i=nd.distance_transform_edt(~A_,return_distances=False,return_indices=True);a[...,:3]=a[i[0],i[1],:3];save(a,tag+'-bough-c.png');e=np.asarray(g).astype('f4')/255;save(e[i[0],i[1]],tag+'-bough-e.png')
    FG.tex['bough']=dict(c=tag+'-bough-c.png',e=tag+'-bough-e.png',rough=.97,metal=0,size=768,mask=True,two=False,cut=.45)
boughs();cen=np.array([0,2.30,-.12]);nb=0
def bough(p,d,up,L,w,W,k,ton):leaf(p,d,up,L,w,W,k,.35,.25,ton,3,.16)
_l=len(FG.p.get('hide|leaf',[]))
for n,(pts,r) in BR.items():
    C=curve(pts,41);T=n_(np.gradient(C,axis=0));kw=['crown',f'branch_{n}_1',f'branch_{n}_2']
    for i in range(46):
        q=np.random.default_rng(3000+i+97*ord(n));t=q.uniform(.30,1.)**.8;c=C[int(t*40)];ax_=T[int(t*40)];a=i*2.39996;u=n_(np.cross(ax_,[.2,.3,1]));v=np.cross(ax_,u);o=u*np.cos(a)+v*np.sin(a);p=c+o*(r*(1-.7*t)+.0);d=n_(o*(1.0-.4*t)+ax_*(.45+.55*t)+np.array([0,.14,0])+n_(c-cen)*.35);L=q.uniform(.42,.66);up=n_(n_(c-cen)*.6+np.array([0,.8,.25])+q.normal(size=3)*.35);bough(p,d,up,L,L*q.uniform(.78,.95),P.follow(p[None],kw,ends={kw[2]:pts[3]})[0],int(q.integers(4)),q.uniform(.72,1.1))
B_=FG.p['hide|leaf'][_l:];del FG.p['hide|leaf'][_l:];FG.p['hide|bough']=B_
for i in range(40):   # loose leaves low on the boughs and caught in the roots
    q=np.random.default_rng(7000+i);a=q.uniform(0,6.28);r=q.uniform(.55,1.15);p=np.array([np.sin(a)*r,.10+.05*q.random()+.12*(1.15-r),np.cos(a)*r]);leaf(p,n_(np.array([q.normal(),.12,q.normal()])),np.array([q.normal()*.3,1.,q.normal()*.3]),.19,.13,P.one('hips'),int(q.integers(4)),.2,.2,q.uniform(.7,1.),3)
# the spirits: thin people of smoke, more gaps than body, and gone altogether below the knee
def wisp(h=512,w=256):   # down the picture is head to foot; long torn threads that open wider the further down they are
    q=np.random.default_rng(5);g=lambda a,b:(lambda x:(x-x.mean())/x.std())(nd.gaussian_filter(q.normal(size=(h,w)),(a,b),mode=('nearest','wrap')))
    v=np.linspace(0,1,h)[:,None];n=.70*g(30,3.2)+.40*g(10,2.0)+.45*g(34,10);a=np.clip(.5+.42*(n+.62-2.0*v**1.1),0,1)*smooth(1-v,.02,.14)
    b=(.62+.13*g(30,2.2))*(1-.45*v);c=np.array([.80,.86,.84])*(1-smooth(v,.35,.95))[...,None]+np.array([.95,.62,.36])*smooth(v,.35,.95)[...,None];c=np.clip(c*b[...,None],0,1)
    save(np.dstack([c,a]),FG.tag+'-ghost-c.png')
wisp();FG.tex['ghost']=dict(c=FG.tag+'-ghost-c.png',rough=.9,metal=0,glow=[.045,.052,.050],mask=True,two=False,size=256,cut=.5)
def ghost(k):
    q=np.random.default_rng(k);o=J[f'spirit_{k}'];an=np.arctan2(o[0],o[2]);out=np.array([np.sin(an),0,np.cos(an)]);tn=np.array([np.cos(an),0,-np.sin(an)]);f=n_(tn+out*.45+np.array([0,.55,0]));s=n_(out-f*(out@f));u=np.cross(f,s);M_=np.stack([s,u,f],1);z=1.35
    def sd(p):
        d=join(ell(p,(0,.010,.232),(.040,.044,.052)),cap(p,(0,0,.12),(0,0,.19),.020,.018),.012);d=join(d,ell(p,(0,0,.085),(.052,.034,.068)),.02);d=join(d,ell(p,(0,0,-.01),(.034,.026,.07)),.02)
        for m in (1,-1):
            a=[(m*.050,.0,.115),(m*.105,.02,.150+.05*(m>0)),(m*(.10 if m>0 else .15),.05,.255 if m>0 else .20)];d=join(d,path(p,a,[.020,.016,.013]),.012);d=join(d,path(p,[(m*.02,0,-.05),(m*.032,-.01,-.18),(m*.022,.012,-.31),(m*.01,.03,-.42)],[.025,.018,.011,.004]),.02)
        return d
    v,g=mesh(sd,(-.19,-.10,-.45),(.19,.12,.30),.0075,900);X=v*z@M_.T+o;U=np.c_[v[:,0]*3.1+v[:,1]*2.3+.13*k,np.clip((.285-v[:,2])/.70,0,1)];FG.put('silk|ghost',X,g,U,P.one(f'spirit_{k}'),np.ones(3))
    for i in range(5):   # hair and torn smoke
        a=i*2.4;b=np.array([.03*np.cos(a),.03*np.sin(a),.22 if i<4 else -.10]);e=b+np.array([.09*np.cos(a),.08*np.sin(a)+.03,-.24-.12*q.random()]);C=bez([b,(b+e)/2+q.normal(size=3)*.05,e],7)*z@M_.T+o;V,F,U,N=cords(C[None],np.tile(s,(1,7,1)),np.array([[.004,.007,.008,.007,.005,.003,.0008]])*z,4);U=np.c_[U[:,0]*.05+.17*i,.12+.62*np.repeat(np.linspace(0,1,7),len(V)//7)];FG.put('silk|ghost',V,F,U,P.one(f'spirit_{k}'),np.ones(3)*.8,N)
for k in range(4):ghost(k)
