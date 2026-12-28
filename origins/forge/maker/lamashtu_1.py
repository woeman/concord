# One star: the cracked clay that has not let go of her. (run by lamashtu.py)
if PART=='joints':P.add('mound','root',v3(0,.02,0))
else:
    TOPM=J['hips'][1]-.02;PEAK=[((-.130,TOPM-.075,.285),.085),((.265,TOPM+.010,.165),.080),((-.255,TOPM-.03,.02),.075),((.05,TOPM-.02,-.21),.10),((.02,TOPM-.22,.27),.09)];nA,nB=Noise(31),Noise(32)
    def cone(p):
        x,y,z=p[:,0],p[:,1],p[:,2];a=np.arctan2(z,x);r_=np.hypot(x,z/.86);R_=np.interp(y,[-.05,.03,.12,.28,.50,.72,TOPM+.05],[.74,.62,.48,.395,.325,.262,.205])*(1+.07*np.sin(a*3+1)+.05*np.sin(a*5+2.2));d=np.maximum((r_-R_)*.80,(y-TOPM+.05)*.9)
        for c,q in PEAK:c=np.array(c);d=join(d,cap(p,c-[c[0]*-.30,.42,c[2]*-.30],c-[0,.045,0],q*1.7,q*.80),.05)
        return d+.018*nA(p,3.,2)
    r=np.random.default_rng(8);S0=r.uniform([-.75,-.02,-.7],[.75,TOPM+.05,.7],(60000,3))
    for _ in range(3):S0=S0-facing(cone,S0,.01)*cone(S0)[:,None]*.9
    S0=S0[(np.abs(cone(S0))<.006)&(S0[:,1]>-.03)];SC_=np.array([1.15,.62,1.15]);S0=thinned(S0*SC_,.165,3)/SC_;SN=n_(facing(cone,S0,.03)+r.normal(size=S0.shape)*.20);SO=r.uniform(-.022,.022,len(S0));ST_=cKDTree(S0*SC_);print('plates',len(S0))
    def near_(p):q=p+.020*np.stack([nA(p,9.),nB(p,9.),nA(p+4,9.)],-1);d,i=ST_.query(q*SC_,k=2,workers=-1);return (d[:,1]-d[:,0])*.5/.9,i
    CHIP=[(boulder((r.uniform(.05,.12),r.uniform(.020,.040),r.uniform(.04,.09)),9,50+i,.004),np.array([np.cos(a)*(k:=r.uniform(.60,.80)),.012,np.sin(a)*k*.86]),r.uniform(0,3)) for i,a in enumerate(r.uniform(0,6.28,16))]
    def solid(p):
        p=np.asarray(p,float);c=cone(p);g,i=near_(p);k=i[:,0];pl=((p-S0[k])*SN[k]).sum(1)-SO[k];d=np.maximum(np.clip(pl,c-.06,c+.055),c-.035)+.030*np.exp(-(g/.0046)**2)*smooth(p[:,1],-.01,.05)
        for f,o,a in CHIP:q=p-o;m=np.linalg.norm(q,axis=1)<.20;e=f(np.stack([q[m,0]*np.cos(a)-q[m,2]*np.sin(a),q[m,1],q[m,0]*np.sin(a)+q[m,2]*np.cos(a)],-1)) if m.any() else 0;d[m]=np.minimum(d[m],e)
        return np.maximum(d*.8,-p[:,1]-.01)
    v,f=carve(solid,[-.92,-.02,-.85],[.92,TOPM+.16,.85],.0095,20000);n=facing(solid,v,.005);Sh=eased(np.clip(((v-eased(v,f,10))*n).sum(1)/.010,-1.6,1.6),f,1)
    def look(p,nr):
        fo=np.concatenate([share(Sh[:,None],q,v)[:,0] for q in np.array_split(p,8)]);g,i=near_(p);a,b,e=nA(p,4.,3),nB(p,16.,3),nA(p,70.,2);g2=CR2(p)[0];fine=np.exp(-(g2/.0024)**2)*smooth(a+.3*b,-.5,.5);ck=np.exp(-(g/.0060)**2);t=r_t[i[:,0]]
        c=G_(150,102,62)*(1+.09*a+.08*b+.05*e+.10*t)[:,None]*(1+.34*np.clip(fo,0,1.4)-.42*np.clip(-fo,0,1.4))[:,None];pal=(smooth(nr[:,1]+.3*b,.35,.95)*.40)[:,None];c=c*(1-pal)+G_(180,132,86)*pal;c=c*(1-.80*ck-.62*fine)[:,None]*(1-.30*smooth(-p[:,1],-.16,.0))[:,None]**np.array([1,1.1,1.2]);return np.clip(c,0,1),.0022*b+.0009*e-.004*fine-.006*ck,None
    CR2=Craze(v,.075,5,.35);r_t=np.random.default_rng(4).uniform(-1,1,len(S0));m,i,uv=coat(FG,'clay',v,f,None,n,look,2048,704,640,rough=.93,cav=22);FG.put('silk|clay',v[m],i,uv,'mound',np.ones(3),n[m]);now(f'mound {len(f)}')
