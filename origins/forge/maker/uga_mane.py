# ------------------------------------------------------------------ the mane: one combed mass, and long fine hair laid over it in wavy tresses. Run inside ugallu.py
def strands(r,g):n=512;s=nd.gaussian_filter(r.normal(size=(n,n)),(60,1.1),mode='wrap');s/=s.std();t=nd.gaussian_filter(r.normal(size=(n,n)),(70,5),mode='wrap');t/=t.std();return np.clip(.72+.15*s+.13*t,.15,1.15)[...,None]*np.array([1,.99,.98]),s*1.2+t*3
clay.tile(tg+'mane',FG.tex,strands,size=416,rough=.92,bump=.5);FG.tex['mane']=FG.tex.pop(tg+'mane');FG.tex['mane']['metal']=.2 if not k1 else 0;MN='hide|mane'
MC={1:(G_(168,76,32),G_(250,160,80)),2:(G_(54,70,108),G_(180,204,240)),3:(G_(70,80,122),G_(204,212,244))}[STAR]
def tresses(n=1024):      # four tresses of fine hair, painted: root at the top, each hair running out to its own point
    out=np.zeros((n,n,2));w=n//4;S=2;r=np.random.default_rng(4);from PIL import Image,ImageDraw
    for c in range(4):
        im=Image.new('L',(w*S,n*S),0);sh=Image.new('L',(w*S,n*S),150);D=ImageDraw.Draw(im);E_=ImageDraw.Draw(sh);t=np.linspace(0,1,60);nb=5+c%2
        for k in range(78):
            b=k%nb;xb=.5+(b/(nb-1)-.5)*.62;x0=xb+r.normal()*.055;end=(.70+.28*((b*.618+c*.3)%1))*r.uniform(.80,1.0) if k>12 else .55;ph=b*1.7+c;am=.045+.02*(b%2);x=x0+(xb-x0)*.7*t**1.5+am*np.sin(t*7.5+ph)*t+(.5-xb)*.25*t+r.normal()*.02*np.sin(t*5+k)*t;wd=r.uniform(4.5,9)*S*np.clip(1-(t/end)**2.2,0,1)**.8;g=int(np.clip(148+r.normal()*42,50,255))
            for i in range(59):
                if t[i+1]>end:break
                a,b_=(x[i]*w*S,t[i]*n*S),(x[i+1]*w*S,t[i+1]*n*S+1);ww=max(1,int(wd[i]));D.line([a,b_],fill=255,width=ww);E_.line([a,b_],fill=g,width=ww)
                if ww>5:E_.line([(a[0]-ww*.2,a[1]),(b_[0]-ww*.2,b_[1])],fill=min(255,g+40),width=max(1,ww//4))
        out[:,c*w:(c+1)*w,1]=np.asarray(im.resize((w,n),Image.LANCZOS))/255.;out[:,c*w:(c+1)*w,0]=np.asarray(sh.resize((w,n),Image.LANCZOS))/255.
    al=out[...,1];i=nd.distance_transform_edt(al<.6,return_distances=False,return_indices=True);c_=out[...,0][tuple(i)];y=np.linspace(0,1,n)[:,None];c_=np.clip(c_*1.18*(.72+.42*y),0,1);save(np.dstack([c_,c_*.99,c_*.98,al]),tg+'hair-c.png')
tresses();FG.tex['hair']=dict(c=tg+'hair-c.png',rough=.92,metal=.2 if not k1 else 0,mask=1,cut=.34,size=512 if k3 else 448,q=84);HR='hide|hair'
def manew(X,w0=None):      # high up it goes with the head, low down with the neck and the breast, and the ends follow what hangs
    d=X-HC;W=np.zeros((len(X),len(B)));lo=smooth(-d[:,1],.13,.27);lw=smooth(-d[:,1],.22,.36);W[:,IX('head')]=1-lo;W[:,IX('neck_01')]=lo*(1-lw);W[:,IX('spine_03')]=lo*lw
    back=smooth(-d[:,2],.12,.24)*smooth(-d[:,1],-.12,.05);low=smooth(-d[:,1],.16,.32);W*=(1-back)[:,None];W[:,IX('mane_1')]+=back*(1-low);W[:,IX('mane_2')]+=back*low
    if STAR>1:s=smooth(d[:,0],.24,.36)*smooth(d[:,1],-.26,-.10);f=smooth(d[:,0],.36,.54);W*=(1-s)[:,None];W[:,IX('stream_1')]+=s*(1-f);W[:,IX('stream_2')]+=s*f
    return W
ks=(V[F0][:,:,1].min(1)>1.10)&(ARM[F0].max(1)<.75)&(~gone[F0].any(1));au,ai=np.unique(F0[ks],return_inverse=True);CH=bvh(V[au],ai.reshape(-1,3))
def chest(x,y,z=1.):h=CH.ray_cast((x,y,z),(0,0,-1.),2.);return np.array(h[0]) if h[0] is not None else np.array([x,y,.1])
TIP={1:1.335,2:1.300,3:1.295}[STAR];qc=lambda p:(np.asarray(p)-HC)/HK
def hood(p):      # the mass of it, in the head's own measure
    q=qc(p);x=np.abs(q[...,0]);e=lambda c,r:ell(q,c,r)
    s={1:(1.,1.,1.),2:(1.13,1.08,1.12),3:(1.10,1.0,1.10)}[STAR]
    d=e((0,.035,-.055),(.172*s[0],.168*s[1],.150*s[2]));d=join(d,ell(np.stack([x,q[...,1],q[...,2]],-1),(.085*s[0],-.105,-.030),(.130*s[0],.165,.125)),.05);d=join(d,e((0,-.185,-.055),(.185*s[0],.130,.135)),.06)
    A=[qc(chest(0,y)) for y in np.linspace(HC[1]-.23,TIP,4)];d=join(d,path(q,[(0,-.165,.105)]+[tuple(a-[0,0,.008]) for a in A],[.075,.095,.080,.052,.012]),.045)
    d=cut(d,ell(q,(0,.0,.150),(.112,.135,.105)),.02)      # the face looks out of it
    if not k3:d=cut(d,ell(np.stack([x,q[...,1],q[...,2]],-1),(.142,.128,.050),(.046,.046,.050)),.012)      # round ears show
    return d*HK
def polar(p):q=qc(p)-[0,-.02,-.02];l=np.linalg.norm(q,axis=-1)+1e-9;return np.arctan2(q[...,0],-q[...,1]),np.arccos(np.clip(q[...,2]/l,-1,1)),l
wv=Noise(31)
def comb(p):th,ph,l=polar(p);a=th+.13*np.sin(ph*6.5+th*3+2*wv(p,3));return a,ph,l
def groove(p):a,ph,l=comb(p);k=smooth(ph,.5,.9)*smooth(np.pi-ph,.1,.5);return ((np.abs(np.sin(a*9.5))**.7-.55)*.016+(np.abs(np.sin(a*21+1))**.7-.5)*.007)*k
hs=lambda p:hood(p)-groove(p)*HK
hdv,hdf=clay.carve(hs,HC+[-.40,-.52,-.36],HC+[.40,.34,.36],.0075,{1:7000,2:7600,3:7000}[STAR],coarse=4)
smo=clay.facing(hood,hdv,.012);N_=n_(.6*smo+.4*normals(hdv,hdf));a,ph,l=comb(hdv);g_=groove(hdv);k=np.clip(.40+g_*26+.16*wv(hdv,9)+.12*smo[:,1],0,1)[:,None]
wrapd=(np.ptp(a[hdf],axis=1)>np.pi);F2=hdf.copy();hi=F2[wrapd];low_=a[hi]<0;ex=np.unique(hi[low_]);mp={v:i+len(hdv) for i,v in enumerate(ex)};F2[wrapd]=np.where(low_,np.vectorize(lambda v:mp.get(v,v))(hi),hi);ID=np.r_[np.arange(len(hdv)),ex];aa=np.r_[a,a[ex]+2*np.pi]
edge=smooth(ph,.75,1.15)[:,None];FG.put(MN,hdv[ID],F2,np.c_[aa*5/(2*np.pi),ph[ID]*.55],manew(hdv)[ID],((MC[0]*(1-k)+MC[1]*k)*(.70+.30*edge)*.86)[ID],N_[ID]);HT=bvh(hdv,hdf);now('hood')
def hair(root,nor,d,L,w,wind=(0,0,0),fall=.2,curl=.06,rows=8,ph=0.,hug=1.,tone=1.,W=None,cup=.22,freq=6.2,surf=None):      # one flat tress, curved across, its ends fine points
    T_=surf or HT;d=n_(np.asarray(d,float));p=root-nor*.006;nn=nor.copy();P_=[p.copy()];Q=[nn];st=L/(rows-1);wind=np.asarray(wind,float)
    for s in range(rows-1):
        t=s/(rows-1);d=n_(d+np.array([0,-1.,0])*fall*1.6/rows+wind*(t**1.1)*2.4/rows);p=p+d*st;h=T_.find_nearest(tuple(p))
        if h[0] is not None and hug:
            m=np.array(h[1]);g=(p-np.array(h[0]))@m;far=np.linalg.norm(p-np.array(h[0]))
            if far<.10:
                lift=.010+.016*t
                if g<lift:p=p+m*(lift-g)
                elif t<.7:p=p-m*(g-lift)*.35*hug
                nn=n_(nn*.6+m*.4)
        P_.append(p.copy());Q.append(nn)
    P_=np.array(P_);r0=P_[0].copy();P_=nd.gaussian_filter1d(P_,.9,axis=0,mode='nearest');P_[0]=r0;Q=n_(nd.gaussian_filter1d(np.array(Q),1.2,axis=0,mode='nearest'));t=np.linspace(0,1,rows);T=n_(np.gradient(P_,axis=0));la=n_(np.cross(T,Q));up=np.cross(la,T);P_=P_+la*(curl*L*np.sin(t*freq+ph)*(t*1.15)**.8)[:,None]+up*(curl*.45*L*np.cos(t*freq*.9+ph)*t)[:,None];T=n_(np.gradient(P_,axis=0));la=n_(np.cross(T,Q));up=np.cross(la,T)
    c=rng.integers(4);xs=np.array([-1,0,1.]);hw=w*.5*np.interp(t,[0,.2,.6,1],[.72,1,1,.80]);X=P_[:,None]+la[:,None]*(hw[:,None]*xs)[...,None]-up[:,None]*(hw[:,None]*cup*2*xs**2)[...,None];N=n_(up[:,None]*1.+la[:,None]*(xs*.35)[None,:,None])
    U=np.stack([(c+.5+.47*np.broadcast_to(xs,(rows,3))*rng.choice([-1,1]))/4,np.broadcast_to(np.linspace(.005,.995,rows)[:,None],(rows,3))],-1);F=grid(rows,3);X=X.reshape(-1,3);N=N.reshape(-1,3);fn=np.cross(X[F[:,1]]-X[F[:,0]],X[F[:,2]]-X[F[:,0]]);F=F[:,::-1] if (fn*N[F[:,0]]).sum()<0 else F
    k=np.clip(.52+.42*np.repeat(t,3)+rng.normal()*.17,0,1.1)[:,None];FG.put(HR,X,F,U.reshape(-1,2),manew(X) if W is None else W,(MC[0]*(1-k)+MC[1]*k)*tone,N)
def lay(gap,L,w,wind,fall,curl,seed,where=None,tone=1.):      # tresses all over it, combed out from the face; neighbours wave together
    m=np.ones(len(hdv)) if where is None else where;pt,f,b=scatter(hdv,hdf,m,gap,seed)
    for p,fa,bb in zip(pt,f,b):
        n=n_(np.einsum('i,ij->j',bb,smo[hdf[fa]]));q=qc(p)
        if not k3 and np.linalg.norm((np.abs(q)-[.128,.105,.055])*[1,1,.7])<.056:continue      # nothing grows over his ears
        o=n_(q*[1,1,0]+[0,.02,0]);front=smooth(q[2],-.02,.06);low=smooth(-q[1],.08,.18);d=o*(.75-.35*low)+np.array([0,-.10-.95*low,-.75*(1-low*.8)]);bk=smooth(-q[2],.02,.13);d=d*(1-bk)+np.array([q[0]*1.2,-1.,-.25+.0*bk])*bk;d=d-n*(d@n)*.95;ln=rng.uniform(*L)*(1-.38*low*front)*(1+.45*bk)
        hair(p,n,n_(d)+rng.normal(size=3)*.07,ln,rng.uniform(*w),wind,fall,curl,8,2.2*wv(p[None],3)[0]+3*p[0],1.,tone*rng.uniform(.9,1.1))
    return len(pt)
q=qc(hdv);nr=smooth(ph,.62,.8)
if k1:c=lay(.034,(.16,.24),(.055,.080),(0,0,0),.35,.045,7,nr)+lay(.050,(.13,.18),(.05,.07),(0,0,0),.2,.05,8,nr*(q[:,1]>-.05),1.12)
if k2:w=np.array([.50,.06,-.16]);c=lay(.038,(.22,.32),(.065,.095),w*.55,.22,.060,7,nr)+lay(.052,(.22,.34),(.06,.09),w,.10,.075,8,nr*(q[:,1]>-.10),1.12)
if k3:w=np.array([.50,.03,-.16]);c=lay(.038,(.22,.32),(.060,.090),w*.55,.25,.060,7,nr)+lay(.052,(.24,.36),(.06,.085),w,.12,.075,8,nr*(q[:,1]>-.10),1.12)
def stream(n,L,seed,rise=.0):      # long tresses that the storm draws out to his left, each of several strands that wave as one
    r=np.random.default_rng(seed)
    for i in range(n):
        y=.13-.30*((i*.618)%1);z=.02-.13*((i*.382)%1);h=HT.ray_cast(tuple(HC+np.array([.6,y,z])*HK),(-1.,0,0),1.);
        if h[0] is None:continue
        p=np.array(h[0]);m=np.array(h[1]);ph=r.uniform(0,6.28);L_=r.uniform(*L);d=np.array([.85,.30*(y+.02)/.15+rise,-.30])+r.normal(size=3)*.08;cu=r.uniform(.055,.080)
        for j in range(4):hair(p+r.normal(size=3)*[.006,.018,.014]-m*.02,n_(np.array([.0,.35,.95])*(1 if j%2 else 1)+m*.2),d+r.normal(size=3)*.05,L_*(1-.13*j),.075-.009*j,(.25,.10,-.12),.10,cu,11,ph+j*.22,.0,1.0+.06*j,freq=8.)
if k2:stream(19,(.44,.68),5)
if k3:stream(17,(.42,.64),6,.05)
for sg in (1,-1):      # short hair from the cheeks into the mane
    for k in range(22):
        kk=(k%11)/10;y=.085-.200*kk;h=bvh_head.ray_cast(tuple(HC+np.array([sg*.4,y,.070+.030*kk+.026*(k>10)])*HK),(-sg,0,0),1.)
        if h[0] is None:continue
        hair(np.array(h[0]),np.array(h[1]),np.array([sg*.40,-.45+.5*(kk<.3),-.75]),{1:.12,2:.15,3:.15}[STAR]*rng.uniform(.85,1.2),.050,(0,0,0),.3,.05,6,rng.uniform(0,6),.4,.95,surf=bvh_head)
for i in range({1:12,2:18,3:16}[STAR]):      # the point of it on his breast
    x=(((i*.618)%1)-.5)*.19;y=TIP+.17-.075*((i*.382)%1)-abs(x)*.1;h=HT.ray_cast((x,y,1.),(0,0,-1.),2.);p=np.array(h[0]) if h[0] is not None else chest(x,y);n=n_(np.array(h[1]) if h[0] is not None else np.array([0,0,1.]));hair(p,n,np.array([-x*3.2,-1.,.05]),p[1]-TIP+.03+.03*rng.random(),.060,(0,0,0),.1,.05,7,i*1.1,1.,1.05)
now(f'mane {c}')
