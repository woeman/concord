# Fire that burns nothing, and the water round the rocks. All of it unlit, with its light painted in.
def flamepic(n=1024):      # four fires side by side, each of several tongues
    m=n//2;y,x=np.mgrid[0:m,0:n];y=y/m;x=x/n;c=np.zeros((m,n,4));r=np.random.default_rng(12);f=lambda s:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(m,n)),s));w=f((44,16));w2=f((20,8));t=1-y
    for i in range(4):
        X=(x*4-i)*2-1;inn=np.abs(X)<.97;K=np.zeros((m,n))
        for j,(x0,h,wd,ph,am) in enumerate(((0.,.98,.46,0.,.26),(-.40,.62,.30,1.7,.18),(.42,.70,.30,3.1,.20),(.16,.80,.24,4.4,.24),(-.18,.84,.24,5.3,.22))):
            h=h*r.uniform(.86,1.);u=np.clip(t/h,0,1);xc=x0*np.clip(u*3.4,0,1)**.8*(1-.25*u)+am*np.sin(u*6.4+ph+i*1.9)*(.25+u)+.13*w*u;W=wd*np.clip(u*3.2,0,1)**.6*(1-u)**1.15*1.45;K=np.maximum(K,(1-np.abs(X-xc)/(W+1e-3)+.16*w2*u)*(t<h)*(t>.012))
        a=(K>.02)&inn;k=np.clip(K*1.15-(.42*t if STAR<3 else .30*t+.34*np.exp(-(t/.30)**2))+.12,0,1)[...,None];s=smooth;q=G_(222,70,6)*(1-s(k,.0,.26))+G_(255,128,14)*s(k,.0,.26);q=q*(1-s(k,.26,.58))+G_(255,186,46)*s(k,.26,.58);q=q*(1-s(k,.62,.98))+G_(255,226,112)*s(k,.62,1.02);z=(x*4>=i)&(x*4<i+1);c[...,:3]=np.where(z[...,None],q,c[...,:3]);c[...,3]=np.where(z,a,c[...,3])
    save(c,FG.tag+'-fire-c.png');FG.tex['fire']=dict(c=FG.tag+'-fire-c.png',rough=1,metal=0,mask=1,cut=.5,size=512,unlit=1,q=90)
flamepic();FB=[]
for i in range(pick(1,3,5)):a=i/pick(1,3,5)*tau+.5;bone(f'fire_{i+1}',CC+CR*A_([np.sin(a)*.5,.25,np.cos(a)*.5])*(0 if STAR==1 else 1),'crown');FB.append(J[f'fire_{i+1}'])
FG.B=B
def pad(W):return np.pad(np.atleast_2d(W),((0,0),(0,len(B)-np.atleast_2d(W).shape[1])))
def refit():
    for k,l in FG.p.items():FG.p[k]=[(X,F,N,U,pad(W),C) for X,F,N,U,W,C in l]
refit()
def flame(p,h,wd,yaw,cell,lean=(0,0,0),W=None,cross=True,tint=1.):
    C=A_(p)+np.linspace(0,1,5)[:,None]*A_([0,h,0])+np.linspace(0,1,5)[:,None]**1.6*A_(lean)*h;b=int(np.argmin([np.linalg.norm((p-q)*[1,.3,1]) for q in FB]));W=FG.bone(f'fire_{b+1}',1)[0] if W is None else W
    for z in ((0,90) if cross else (0,)):
        e=np.radians(yaw+z);sd=A_([np.cos(e),0,-np.sin(e)])*wd*.5;P=np.vstack([C-sd,C+sd]);u=np.linspace(1,0,5);U=np.vstack([np.c_[np.full(5,(cell+.02)/4),u],np.c_[np.full(5,(cell+.98)/4),u]]);k=np.arange(4);F=np.vstack([np.c_[k,k+5,k+1],np.c_[k+5,k+6,k+1]]);FG.put('silk|fire',P,F,U,W,np.full(3,tint),np.tile([0,1.,0],(10,1)))
g=np.random.default_rng(31+STAR)
nf=pick(13,26,64)
for i in range(nf):
    y=1-pick(1.25,1.25,1.12)*(i+.5)/nf;a=i*2.39996+.9;q=np.sqrt(max(0,1-y*y)) if y>0 else 1.;d=A_([np.sin(a)*q,y,np.cos(a)*q]);k=pick(1.02,1.02,.98);p=CC+CR*d*k*A_([1,1 if y>0 else .55,1]);h=pick(g.uniform(.15,.24),g.uniform(.24,.44),g.uniform(.50,.82)*(.45+.55*smooth(y,.05,.35))*(1+.25*max(0,y)));o=A_([d[0]*.22,0,d[2]*.22]);yaw=np.degrees(np.arctan2(d[0],d[2]))+g.uniform(-25,25)
    flame(p-[0,h*pick(.2,.25,.30),0],h,h*pick(.62,.60,.62),yaw,i%4,o,cross=STAR>1)
if STAR==3:      # the heart of it: tall fires standing up out of the middle, and a glow low among the boughs
    for i in range(11):a=i*2.39996;d=.62*np.sqrt((i+.5)/11);p=CC+A_([np.sin(a)*d*CR[0],.12,np.cos(a)*d*CR[2]]);h=(1.10-.45*d)*g.uniform(.85,1.12);flame(p,h,h*.62,g.uniform(0,180),i%4,(np.sin(a)*.12,0,np.cos(a)*.12))
    for i in range(12):a=i*2.39996;d=.7*np.sqrt((i+.5)/12);p=CC+A_([np.sin(a)*d*CR[0],-.36+.1*(i%3),np.cos(a)*d*CR[2]]);flame(p,.30,.22,g.uniform(0,180),i%4)
# ------------------------------------------------------------------ water
def seapic(n=512):
    r=np.random.default_rng(3);f=lambda s:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(n,n)),s,mode='wrap'));a=f((5,26))+.5*f((3,10));b=f(9);cr=np.exp(-(a/.22)**2)*smooth(b,-.7,.6);d=smooth(f((12,34))+.4*a,-1.2,1.3)[...,None];c=G_(*pick((150,176,182),0,(118,122,124)))*(1-d)+G_(*pick((206,224,228),0,(196,202,204)))*d;c=c*(1-.8*cr[...,None])+G_(232,244,244)*.8*cr[...,None];save(c,FG.tag+'-sea-c.png');FG.tex['sea']=dict(c=FG.tag+'-sea-c.png',rough=.4,metal=0,size=512,unlit=1,two=1)
def spraypic(n=512):      # two bursts of broken water, cut out
    y,x=np.mgrid[0:n//2,0:n];y=y/(n//2);x=x/n;r=np.random.default_rng(9);A=np.zeros((n//2,n));t=1-y;f=lambda s:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(n//2,n)),s));w=f(7)
    for i in range(2):
        X=(x*2-i)*2-1;K=np.zeros_like(A)
        for j in range(13):x0=r.uniform(-.75,.75);h=r.uniform(.45,.95)*(1-.4*abs(x0));u=np.clip(t/h,0,1);xc=x0*.75+x0*.40*u;K=np.maximum(K,(1-np.abs(X-xc)/(.15*(1-u)**.6+.012))*(t<h))
        for j in range(70):x0,y0,s=r.uniform(-.92,.92),r.uniform(.25,.97),r.uniform(.012,.035);K=np.maximum(K,1.6*(1-np.hypot((X-x0),(t-y0)*1.)/s))
        K=np.maximum(K,(.30-t+.07*w)*4*(np.abs(X)<.86));A=np.where((x*2>=i)&(x*2<i+1),K*(np.abs(X)<.97),A)
    k=np.clip(A,0,1)[...,None];c=G_(136,188,196)*(1-smooth(k,.1,.6))+G_(246,252,252)*smooth(k,.1,.6);save(np.concatenate([c,(A>.06)[...,None]*1.],-1),FG.tag+'-spray-c.png');FG.tex['spray']=dict(c=FG.tag+'-spray-c.png',mask=1,cut=.5,size=512,unlit=1,rough=1,metal=0)
if STAR==1:      # water still running off them, weed and barnacles
    seapic()
    for i in range(13):
        a=g.uniform(-1.2,1.2)+(np.pi if i>8 else 0);x=(-1 if i%2 else 1)*g.uniform(.20,.80);z=np.cos(a);p0=ROCK.ray_cast((x,.24,1.2*np.sign(z)),(0,0,-np.sign(z)))[0]
        if p0 is None:continue
        c,s=crawl(A_(p0)+[0,.10,0],(0,-1,0),.42,lambda t:.004,400+i,fall=2.,wander=.05,step=.03);w=.007*g.uniform(.7,1.4);P,F,U,N=tube(c,w*np.interp(np.linspace(0,1,len(c)),[0,.2,.8,1],[.2,1,.9,1.2]),6);FG.put('silk|sea',P,F,U*[.12,.6]+g.uniform(0,1,2),pad(rk(s[0])),(1.,1.,1.),N)
        q=c[-1]*[1,0,1]+[0,.006,0];n_f=14;an=np.arange(n_f)/n_f*tau;R_=g.uniform(.05,.09);P=np.vstack([q+[0,.006,0]]+[q+A_([np.sin(b)*R_*1.5,-.004,np.cos(b)*R_])*(1+.2*np.sin(3*b+i)) for b in an]);FG.put('silk|sea',P,A_([(0,1+j,1+(j+1)%n_f) for j in range(n_f)]),P[:,[0,2]]*2.,'root',(.75,.85,.85),np.tile([0,1.,0],(len(P),1)))
    FG.tex['weed']=dict(rough=.5,metal=0)
    for i in range(12):      # bunches of brown weed, each a few fat straps that hang down the stone
        sg=-1 if i%2 else 1;x=sg*g.uniform(.20,.92);z=1 if i<8 else -1;p0=ROCK.ray_cast((x,g.uniform(.30,.46),1.2*z),(0,0,-z))[0]
        if p0 is None:continue
        for j in range(7):
            c,s=crawl(A_(p0)+A_([g.normal()*.035,g.normal()*.02,0]),(g.normal()*.5,-1,.1*z),g.uniform(.16,.36),lambda t:.010+.016*t,500+i*9+j,fall=1.5,wander=.35,step=.028);m=len(c);w=g.uniform(.012,.022)*np.interp(np.linspace(0,1,m),[0,.3,.8,1],[.5,1.,.9,.15])*(1+.25*np.sin(np.arange(m)*2.1+j));P,F,U,N=tube(smoothline(c,.8),w,6,None,.42);k=(U[:,1]*.6+.55)[:,None];FG.put('silk|weed',P,F,None,pad(rk(s[0])),G_(*[(116,86,28),(92,64,22),(134,108,38)][j%3])*k,N)
    for i in range(16):      # barnacles, in patches
        sg=-1 if i%2 else 1;d=n_(A_([g.normal()*.8,g.uniform(.1,1.),g.normal() if i%4==3 else abs(g.normal())]));h=ROCK.ray_cast(tuple(A_([sg*.51,.3,0])+d*1.2),tuple(-d))
        if h[0] is None:continue
        c0=A_(h[0])
        for j in range(int(g.integers(8,17))):
            c,nn,isL=touch(c0+g.normal(size=3)*.055);s=g.uniform(.011,.024);e=n_(np.cross(nn,[.3,.2,1.]));f_=np.cross(nn,e);m=7;an=np.arange(m)/m*tau;ring=lambda R,y:[c+nn*y*s+(e*np.cos(b)+f_*np.sin(b))*R*s*(1+.12*np.sin(3*b+j)) for b in an];P=A_(ring(1.1,-.2)+ring(.62,1.)+ring(.36,.80)+[c+nn*.15*s]);F=[t for l in (0,1) for q_ in range(m) for t in ((l*m+q_,l*m+(q_+1)%m,(l+1)*m+q_),(l*m+(q_+1)%m,(l+1)*m+(q_+1)%m,(l+1)*m+q_))]+[(2*m+q_,2*m+(q_+1)%m,3*m) for q_ in range(m)];F=A_(F);N=normals(P,F)
            if (N[:m]*(P[:m]-c)).sum()<0:F=F[:,::-1];N=-N
            k=np.r_[np.full(m,.62),np.full(m,1.),np.full(m,.45),.12];FG.put('silk|bone',P,F,None,'rock_L' if isL else 'rock_R',G_(214,196,174)*g.uniform(.85,1.05)*k[:,None],N)
if STAR==3:
    seapic();spraypic()
    for i in range(3):a=i/3*tau;bone(f'sea_{i+1}',[np.sin(a)*.8,0,np.cos(a)*.7])
    FG.B=B;refit();SA=[i/3*tau for i in range(3)]
    def sw(a):W=np.zeros((len(a),len(B)));f=np.stack([np.clip(np.cos(a-b)*.5+.5,0,1)**3 for b in SA],1);f/=f.sum(1,keepdims=True);W[:,[B.index(f'sea_{i+1}') for i in range(3)]]=f;return W
    na,nr=120,13;an=np.linspace(0,tau,na+1);rr=np.linspace(0,1,nr);P=[];U=[];C=[]
    lob=lambda a:.5+.5*np.sin(5*a+1.1*np.sin(2*a)+.6)
    for a in an:
        e=lob(a);rim=1.30+.10*np.sin(3*a+1)+.05*np.sin(7*a);c0=.42+.20*(.5+.5*np.sin(4*a+2))
        for q in rr:
            z=.62+(rim-.62)*q;cr=np.exp(-((q-c0)/.13)**2);y=.018+.085*np.sin(q*np.pi)**.6+(.08+.20*e)*cr+.022*np.sin(9*a+q*8)*(1-q)*q*4;y*=1-smooth(q,.90,1.);z=z+.10*cr*e*(-1);P.append([np.sin(a)*z*1.02,y,np.cos(a)*z*.86]);U.append((a/tau*5,q*1.1));w=np.clip(cr*(.35+.65*e)*1.2+.75*smooth(q+.05*np.sin(23*a),.84,.97)+.5*(1-smooth(q,0,.12)),0,1);C.append(A_([.20,.50,.56])*(1-w)*(.66+.55*q)+A_([1.,1.,1.])*w)
    P=A_(P);w_=nr;F=A_([t for i in range(na) for j in range(nr-1) for t in ((i*w_+j,i*w_+j+1,(i+1)*w_+j),(i*w_+j+1,(i+1)*w_+j+1,(i+1)*w_+j))]);N=normals(P,F)
    if N[:,1].mean()<0:F=F[:,::-1];N=-N
    FG.put('silk|sea',P,F,A_(U),sw(np.repeat(an,nr)),A_(C),N)
    for i in range(34):      # it breaks on the rock and falls back
        a=i/34*tau+g.uniform(-.06,.06);e=lob(a);z=g.uniform(.92,1.12);p=A_([np.sin(a)*z*1.02,.02,np.cos(a)*z*.86]);h=(.20+.34*e)*g.uniform(.8,1.2);o=n_(p*[1,0,1]);t=n_(np.cross([0,1.,0],o)+o*g.uniform(-.4,.4));wd=h*1.25;P=[];U=[]
        for v in (0,.5,1.):
            for u in (-1,1):P.append(p+t*u*wd*.5*(1+.15*v)+A_([0,h*v,0])+o*h*(.10-.42*v**1.5)*(-1 if i%3 else 1));U.append(((i%2+.5+u*.485)/2,1-v*.99))
        FG.put('silk|spray',A_(P),A_([(0,1,2),(1,3,2),(2,3,4),(3,5,4)]),A_(U),sw(np.full(6,a)),(1.,1.,1.),np.tile([0,1.,0],(6,1)))
