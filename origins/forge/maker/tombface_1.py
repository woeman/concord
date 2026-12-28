# One star: a boulder that broke off the cliff with half a face on it. (run by tombface.py)
def boulder(p):
    q=np.stack([p[...,0],p[...,1],p[...,2]],-1);y=q[...,1];d=path(q,[(.02,.07,0),(-.01,.36,0),(-.02,.66,-.02),(.03,.93,-.05)],[.16,.33,.385,.24]);d=join(d,ell(q,(-.08,1.08,-.06),(.20,.22,.17)),.10);d=join(d,ell(q,(.18,.90,-.04),(.22,.20,.19)),.08);d=join(d,ell(q,(-.36,.62,-.03),(.18,.27,.20)),.08);d=join(d,ell(q,(.34,.52,-.04),(.17,.25,.20)),.08)
    d=np.maximum(d,q[...,2]-.245+.16*(1-smooth(edge(p),.0,.42))-.03*np.sin(q[...,1]*6));d=np.maximum(d,-q[...,2]-.30);e=smooth(edge(p),.05,.5);d=d-beds(q,.17,.30,.058)*(.25+.75*e)+.018*N1(q,5)*e;return np.maximum(d,-y+.004)
sd=lambda p:join(boulder(p),facesdf(p)+.012*smooth(N1(p,2.6),.1,1.)*FS/3+.035*smooth(p[...,0]-EYE[0],.10,.26)*smooth(p[...,1]-EYE[1],-.02,.14),.045).astype('f4')
V,F=mesh(sd,(-.66,-.02,-.44),(.64,1.38,.50),.0088 if not QUICK else .012,30000);m=np.clip(faceon(V),0,1);V,Nn=hew(V,F,.060,.80,2,m*.92+.03)
bake(FG,'rock',V,F,P.one('hips',len(V)),lambda p,n:stone(p,n,.0),n=2048 if not QUICK else 1024,N=Nn,rough=.94,size=1152,bumps=896);now('boulder')
for i in range(9):      # what it sheds as it goes
    a=rng.uniform(0,6.28);r=np.random.default_rng(i);v=n_(r.normal(size=(14,3)))*r.uniform(.020,.045)*[1.2,.8,1.];H=ConvexHull(v);f=orient(v,H.simplices);X=v[f].reshape(-1,3)+[np.sin(a)*.24,.02,np.cos(a)*.22];FG.put('hide|scale',X,np.arange(len(X)).reshape(-1,3),X[:,:2]*.2,P.one('root',len(X)),rock(X)*1.1)
