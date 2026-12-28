# One star: the mask in its pieces, and the sheet it hangs over. Run by grinmask.py.
J=[('root',None,(0,0,0)),('hips','root',(0,1.20,0)),('head','hips',fig([0,.7700,.075])),('jaw','head',fig([0,.7400,.045])),('shard','head',fig([.055,.80,.07]))]
SW,SD,SY=.76,.46,.62;GX,GZ=5,3
for i in range(GX):
    for k in range(GZ):J.append((f'sheet_{i}_{k}','root',((i/(GX-1)-.5)*2*SW*.92,SY,(k/(GZ-1)-.5)*2*SD*.9+.02)))
P=Bones(J);FG=Figure(f'm{STAR}',P.B,P.J);BI={b:i for i,b in enumerate(P.B)}
MA=np.vstack([CRK[0][0],CRK[1][0]]);side=lambda s:s[:,0]-np.interp(-s[:,1],-MA[:,1],MA[:,0])      # which side of the great crack
W=np.zeros((len(fv),len(P.B)));sh=(side(fv)>0).astype(float);j1,j2=CRK[4][0],CRK[5][0];y=fv[:,1];lo=np.interp(-y,-j1[:,1],j1[:,0]);hi=np.interp(-y,-j2[:,1],j2[:,0]);x=fv[:,0]
a_,b_=g.teeth(ab(fv));low=(b_<.0012)&(fv[:,2]>.05)&(y<g.mid(np.abs(x))+.001);jw=(((y<g.lb(np.abs(x))+.0012)&(x>lo)&(x<hi)&(y<.722))|low)&(sh<1);W[:,BI['jaw']]=jw;W[:,BI['shard']]=sh*(1-jw);W[:,BI['head']]=1-W.sum(1);pc=W.argmax(1)      # which piece each corner belongs to: no skin is left between them
def painted():_clay.unwrap=laid_front(fv,ff);m,i,uv=coat(FG,'face',fv,ff,np.zeros((len(fv),1)),fn,clayed(g,fv,ff,fn,CRK,HAIR,SPL),PX,1024,768,rough=.78,cav=0,q=86);_clay.unwrap=_unwrap;return m,i,uv,FG.tex['face']
m,i,uv,FG.tex['face']=kept('paint',painted) if KEEP>1 else painted();keep_=(pc[m][i]==pc[m][i][:,:1]).all(1);i=i[keep_];FG.put('hide|face',fig(fv[m]),i,uv,W[m],V3(.74,.64,.56),fn[m]);now('face painted')
# the sheet: real cloth, let fall on a swell of air
def wave(x,z):return .085*np.sin(x*4.6+.9*z+.7)+.050*np.sin(x*2.1-z*5.2+1.9)+.10*x+.030*np.sin(x*9.5+z*4.+.4)*(z>-.2)
def fallen():
    r=np.random.default_rng(3);c=[(-SW,-.10),(-SW*.55,-SD),(.12,-SD*1.05),(SW*.72,-SD*.92),(SW,-.02),(SW*.62,SD*.80),(.18,SD*1.04),(-.10,SD*.98),(-SW*.52,SD*.90)];at,T,k=DR.sheet(np.array(c)*[1.12,1.10]+r.normal(size=(9,2))*.02,.024);q=np.array([[x,z] for x in np.linspace(-SW*.98,SW*.98,60) for z in np.linspace(-SD*.96,SD*.96,40)]);B=np.c_[q[:,0],SY-.03+wave(*q.T),q[:,1]];n=40;f=np.array([k for a in range(59) for b in range(39) for k in ((a*n+b,a*n+b+1,(a+1)*n+b),((a+1)*n+b,a*n+b+1,(a+1)*n+b+1))])
    return at,T,k,DR.drape([dict(at=at,F=T[:,::-1],X=np.c_[at[:,0]*.93,SY+.05+wave(*at.T)*1.05,at[:,1]*.93])],[],(B,f),frames=26,sew=0,bend=.12,stiff=12.,own=False,air=2.)[0]
at,T,ne,X=kept('sheet',fallen);X=eased(X,T,1,.4);X[:,1]+=.045*smf(np.hypot(at[:,0]/SW,at[:,1]/SD),.8,1.25)*np.sin(np.arctan2(at[:,1],at[:,0])*3+.5)
rg=lambda q,f,s_:np.exp(-(NZ[s_](np.c_[q@[.93,.36],q@[-.36,.93]*3.6,0*q[:,0]],f,2)/.42)**2);X[:,1]+=.034*(rg(at,.9,0)-.4)+.016*(rg(at,2.1,1)-.4)

for _ in range(4):X[:ne]=.5*X[:ne]+.25*(np.roll(X[:ne],1,0)+np.roll(X[:ne],-1,0))
N=normals(X,T)
if N[:,1].mean()<0:T=T[:,::-1];N=-N
def linen(r,g_):n=512;yy,xx=np.mgrid[:n,:n];th=np.sin(xx*np.pi/2)*.5+np.sin(yy*np.pi/2)*.5;a=nd.gaussian_filter(r.normal(size=(n,n)),(1.,20),mode='wrap');a/=a.std();b=nd.gaussian_filter(r.normal(size=(n,n)),(20,1.),mode='wrap');b/=b.std();c=G_(214,192,150)*(1+.03*th+.02*a+.02*b+.05*g_(26))[...,None];s=smooth(g_(30)+.4*g_(8),.7,2.)[...,None]*.42;return c*(1-s)+G_(140,106,70)*s,1.0*th+.6*a+.5*b
tile('m-linen',FG.tex,linen,512,640,.92,.20);FG.tex['linen']={**FG.tex.pop('m-linen'),'bumps':512}
def sheetW(p):
    u=np.clip((p[:,0]/(SW*.92*2)+.5)*(GX-1),0,GX-1);v=np.clip(((p[:,2]-.02)/(SD*.9*2)+.5)*(GZ-1),0,GZ-1);W=np.zeros((len(p),len(P.B)));i=np.minimum(u.astype(int),GX-2);k=np.minimum(v.astype(int),GZ-2);a,b=smooth(u-i,0,1),smooth(v-k,0,1);n=np.arange(len(p))
    for di,wa in ((0,1-a),(1,a)):
        for dk,wb in ((0,1-b),(1,b)):W[n,[BI[f'sheet_{q}_{r}'] for q,r in zip(i+di,k+dk)]]+=wa*wb
    return W
SWt=sheetW(X);ev=eased(np.clip(((X-eased(X,T,8))*N).sum(1)/.007,-1.4,1.4),T,1);tone=(.93+.10*np.clip(ev,0,1)-.52*np.clip(-ev,0,1.2))[:,None]**np.array([.92,1.03,1.12]);edge=np.zeros(len(X));edge[:ne]=1
FG.put('hide|linen',X,T,at*1.7,SWt,tone,n_(N+[0,.0,.35]));dn=.42*tone*V3(.92,.80,.66);FG.put('hide|linen',X-N*.012,T[:,::-1],at*1.7,SWt,dn,-N)
i0=np.arange(ne);i1=(i0+1)%ne;rx=np.vstack([X[:ne],X[:ne]-N[:ne]*.012]);f=np.vstack([np.c_[i0,i0+ne,i1],np.c_[i1,i0+ne,i1+ne]]);f=np.vstack([f,f[:,::-1]]);FG.put('hide|linen',rx,f,np.r_[at[:ne],at[:ne]]*1.7,np.r_[SWt[:ne],SWt[:ne]],np.full(3,.95),np.r_[N[:ne],N[:ne]]);now('sheet')
