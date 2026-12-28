# things to wear, shared by the figures. begin(...) says who is being dressed.
from kit import *
def begin(**k):globals().update(k)          # FG, J, P0 (body), used (its corners), W0, Bn, L (colours)
def hoop(pts,hw,th,mat,W,tone,wide=5,uvs=6.):   # a band round a closed ring of points: pts (n,3), hw half height along up, outwards given by the ring itself
    m=len(pts);c=pts.mean(0);t=n_(np.roll(pts,-1,0)-np.roll(pts,1,0));up=np.array(hoop.up,float) if hoop.up is not None else np.array([0,1.,0]);out=n_(np.cross(t,up));out*=np.sign(np.einsum('ij,ij->i',out,pts-c).mean());P=[];U=[]
    sh=[(-1,0),(-1.,.55),(-.82,1.),(-.4,1.12),(0,1.15),(.4,1.12),(.82,1.),(1.,.55),(1,0)]
    for i in range(m+1):
        for a_,b_ in sh:P.append(pts[i%m]+up*a_*hw+out[i%m]*b_*th);U.append((i/m*uvs,a_*.2+.5))
    P=np.array(P);F=[];k=len(sh)
    for i in range(m):
        for j in range(k-1):q=i*k+j;F+=[(q,q+1,q+k),(q+1,q+k+1,q+k)]
    F=np.array(F);nn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);
    if np.einsum('ij,ij->',nn,P[F].mean(1)-c)<0:F=F[:,::-1]
    N=normals(P,F);N[:k]=N[-k:]=n_(N[:k]+N[-k:]);FG.put(mat,P,F,np.array(U),W,tone,N)
hoop.up=None
def limb(bone_a,bone_b,t,hw,th,mat,W,tone,off=.004):   # a band round an arm, fitted to its flesh
    A,B=J[bone_a],J[bone_b];d=n_(B-A);c=A+(B-A)*t;ii=used[(np.abs((P0[used]-c)@d)<.028)&(np.linalg.norm(P0[used]-c,axis=1)<.13)&(W0[used][:,Bn.index(bone_a)]>.3)];q=P0[ii]-c;u=n_(np.cross(d,[0,0,1.]));v=np.cross(d,u);an=np.arctan2(q@v,q@u);ra_=np.hypot(q@v,q@u);aa=np.linspace(-np.pi,np.pi,41)[:-1];o=np.argsort(an);rr=np.interp(aa,np.r_[an[o]-6.283,an[o],an[o]+6.283],np.r_[ra_[o]]*0+0 if 0 else np.r_[ra_[o],ra_[o],ra_[o]]);rr=np.maximum(nd.gaussian_filter1d(rr,2,mode='wrap'),nd.maximum_filter1d(rr,5,mode='wrap')*.97)
    hoop.up=d;hoop(c+(np.cos(aa)*(rr+off))[:,None]*u+(np.sin(aa)*(rr+off))[:,None]*v,hw,th,mat,W,tone,uvs=3.);hoop.up=None
def disc(c,nr,r,rays,mat='metal|gold'):   # a round plate with raised rays
    R=np.linspace(0,1,14);A=np.linspace(0,2*np.pi,65);P=[];
    for q in R:
        for b in A:hgt=.10*(1-q**2)+.055*np.exp(-((q-.93)/.06)**2)+(.05*(.5+.5*np.cos(rays*b))*smooth(q,.22,.35)*smooth(.86-q,0,.12) if rays else 0)+.10*np.exp(-(q/.16)**2);P.append((np.cos(b)*q,np.sin(b)*q,hgt))
    P=np.array(P)*r;F=[]
    for i in range(13):
        for j in range(64):k=i*65+j;F+=[(k,k+65,k+1),(k+1,k+65,k+66)]
    z=n_(np.array(nr,float));x=n_(np.cross([0,1,0],z));y=np.cross(z,x);V=c+P@np.array([x,y,z]);N=normals(V,np.array(F));FG.put(mat,V,F,P[:,:2]/r*.8+.5,'spine_01',L['metal'],N)

def weave(tag,cloth,trim,metal,star,hem,seed=1,rows=0,ragged=1.,n=1536):   # woven cloth: threads, worn places, a worked border, a torn hem, stars sown in rows
    rng=np.random.default_rng(seed);m_=n//2;U,V=np.meshgrid((np.arange(n)+.5)/n,(np.arange(m_)+.5)/m_);thr=np.sin(U*n*np.pi/2.5)*np.where(np.floor(V*m_/2.5)%2,1,-1);sl1=nd.gaussian_filter(rng.normal(size=(m_,n)),(1,26),mode='wrap')*8;sl2=nd.gaussian_filter(rng.normal(size=(m_,n)),(26,1),mode='wrap')*8;big=nd.zoom(nd.gaussian_filter(rng.normal(size=(m_//4,n//4)),14,mode='wrap')*48,4,order=1)
    cc=np.ones((m_,n,3))*cloth;cc*=(1+.10*thr+.13*sl1+.13*sl2+.16*big)[...,None];g=np.zeros((m_,n));band=lambda a,b:smooth(V,a-.003,a)*smooth(b-V,0,.003);bb=band(.81,.93);cc=cc*(1-bb[...,None])+trim*(1+.12*thr+.15*sl1)[...,None]*bb[...,None]
    u_=(U*28)%1-.5;v_=(V-.81)/.12-.5;v_=v_*.12*hem/(2.2/28);r=np.hypot(u_,v_);an=np.arctan2(v_,u_);g=np.maximum(g,band(.81,.82)+band(.92,.93));g=np.maximum(g,((r<.40*(.55+.45*np.cos(4*an)**2))&(r>.07)).astype(float)*bb)
    if rows:
        k=rows*4;gx=(U*k+.5*(np.floor(V*rows*1.6)%2))%1-.5;gy=((V*rows*1.6)%1-.5)*(hem/(rows*1.6))/(2.2/k);r=np.hypot(gx,gy*1.);an=np.arctan2(gy,gx);g=np.maximum(g,((r<.20*(.40+.60*np.cos(4*an)**2))&(V<.76)).astype(float))
    g=nd.gaussian_filter(np.clip(g,0,1),.8);cc=cc*(1-g[...,None])+metal*(.85+.22*np.sin((U*n+V*m_)*.9))[...,None]*g[...,None];dirt=smooth(V+.10*big,.5,1.05);cc*=1-dirt[...,None]*np.array([.30,.30,.34])
    edge=.955-(.03+.07*ragged)*np.clip(nd.gaussian_filter1d(rng.normal(size=n),9,mode='wrap')*3.6,-.2,2.2)-.010*np.abs(rng.normal(size=n));al=(V<edge[None]).astype(float);fr=(rng.random(n//3+1)>.40).repeat(3)[:n]*(edge+.03+.035*np.repeat(rng.random(n//3+1),3)[:n]);al=np.maximum(al,(V<fr[None]).astype(float));al[(U<.003)|(U>.997)]=0
    ch=.0003*(thr+sl1+sl2)+.0005*g;gx=np.gradient(ch,axis=1)*n/2.6;gy=np.gradient(ch,axis=0)*m_/hem;zz=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*zz*.5+.5,gy*zz*.5+.5,zz*.5+.5],-1),tag+'-n.png');save(np.dstack([cc,al]),tag+'-c.png');save(np.stack([np.ones_like(g),.86-.4*g,g*.55],-1),tag+'-s.png')
    return dict(c=tag+'-c.png',n=tag+'-n.png',s=tag+'-s.png',mask=1,size=1024,bumps=768)
def skirt(wy,hem,cols,legs,mat='silk|cloth',spine='spine_01',seed=1,turns=17,follow=.36,flare=1.,avoid=None):
    rng=np.random.default_rng(seed);bz=P0[used];arm=W0[used][:,[i for i,k in enumerate(Bn) if k.startswith(('arm','hand'))]].sum(1);ring=bz[(np.abs(bz[:,1]-wy)<.035)&(arm<.05)];X0=J[spine][0];ce=np.array([X0,0,(ring[:,2].min()+ring[:,2].max())/2]);ra=np.arctan2(ring[:,0]-ce[0],ring[:,2]-ce[2]);rr=np.hypot(ring[:,0]-ce[0],ring[:,2]-ce[2]);aa=np.linspace(-np.pi,np.pi,49);rm=np.array([rr[np.abs((ra-a+np.pi)%(2*np.pi)-np.pi)<.14].max(initial=0) for a in aa]);rm[rm==0]=rm.max();rm=nd.gaussian_filter1d(rm[:-1],1,mode='wrap');rm=np.r_[rm,rm[0]]
    waist=lambda a:np.interp((a+np.pi)%(2*np.pi)-np.pi,aa,rm);nU,nV=150,34;TH=np.linspace(-.55,2*np.pi+.35,nU);VV=np.linspace(0,1,nV);fold=np.cumsum(rng.uniform(.5,1.5,nU));fold=fold/fold[-1]*2*np.pi*turns;dirs=np.c_[np.sin(TH),0*TH,np.cos(TH)];P=[]
    for v in VV:
        r=waist(TH)+.010+.012*(TH>2*np.pi-.55)+.022*(np.sin(fold)*.5+.5)*(.35+.65*smooth(v,0,.25))+v*(.05+.03*np.abs(np.sin(TH)))*flare;y=wy+.012-v*hem*(1+.05*np.sin(TH+.7)+.03*np.sin(3*TH))
        near=legs[np.abs(legs[:,1]-y.mean())<.05]
        if v>0 and len(near):r=np.maximum(r,(((near-ce*[1,0,1])@dirs.T).max(0)+.008+.010*(TH>2*np.pi-.55)+.016*(np.sin(fold)*.5+.5))*smooth(v,-.1,.25)+waist(TH)*(1-smooth(v,-.1,.25)))
        P.append(np.c_[ce[0]+dirs[:,0]*r,np.broadcast_to(y,nU),ce[2]+dirs[:,2]*r])
    P=np.array(P).reshape(-1,3);F=np.array([q for i in range(nV-1) for j in range(nU-1) for a in [i*nU+j] for q in ((a,a+nU,a+1),(a+1,a+nU,a+nU+1))]);vc=np.repeat(VV,nU);uc=np.tile(np.linspace(0,1,nU),nV);P=drape(P,F,(vc<.05).astype(float),cols,frames=34,thick=.007);N=normals(P,F)
    sw=smooth(np.clip((wy-P[:,1])/hem,0,1),.02,1.)**.8*.95;sd=smooth((P[:,0]-X0)/follow+.5,0,1);mid=np.exp(-((P[:,0]-X0)/.08)**2)*.12;bk=np.where(P[:,2]<ce[2],.25,0);lg=sw*(1-mid)*(1-bk);W=np.zeros((len(P),len(Bn)));W[:,Bn.index('leg_L_01')]=lg*sd;W[:,Bn.index('leg_R_01')]=lg*(1-sd);W[:,Bn.index('drape')]=sw*mid*.8;W[:,Bn.index(spine)]=1-W.sum(1)
    ao=ambient(P,N,F,[bvh(P,F)],18,.10);FG.put(mat,P,F,np.c_[uc,vc],W,(.42+.58*np.minimum(ao*1.15,1))[:,None],N);return waist,ce
def leathers(seed=5):
    rng=np.random.default_rng(seed);n=512;g=lambda s:(lambda q:q/q.std())(nd.gaussian_filter(rng.normal(size=(n,n)),s,mode='wrap'));b1,b2,b3=g(2),g(14),g(.8)
    def nm(h,k):gx,gy=np.gradient(h,axis=1)*k,np.gradient(h,axis=0)*k;z=1/np.sqrt(1+gx**2+gy**2);return np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1)
    save(np.clip(.80+.05*b1+.10*b2+.03*b3,0,1)[...,None]*np.ones(3),'leather-c.png');save(nm(.8*b1+.4*b3+2*b2,.22),'leather-n.png');pt=rng.random((420,2))*n;pt=np.vstack([pt+[i*n,j*n] for i in (-1,0,1) for j in (-1,0,1)]);dd=cKDTree(pt).query(np.stack(np.meshgrid(np.arange(n),np.arange(n)),-1).reshape(-1,2))[0].reshape(n,n);save(nm(np.minimum(dd,16)**2/16*.16,1),'beaten-n.png');t=smooth(b2,.2,1.8);save(np.stack([.95-.35*t+.03*b3,.93-.38*t+.03*b3,.90-.36*t+.03*b3],-1),'beaten-c.png')
    FG.tex['leather']=dict(c='leather-c.png',n='leather-n.png',rough=.62,metal=0,size=256);FG.tex['gold']=dict(c='beaten-c.png',n='beaten-n.png',rough=.36,metal=1,size=256)
