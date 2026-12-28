# armour of the second and third stars: Persian enamel in gold, then black damascened plate over fire
gold=G_(198,150,72) if STAR==2 else G_(186,136,62);BL=lambda *b:(lambda W:[W.__setitem__((0,ix(k)),v) for k,v in b] and W)(np.zeros((1,len(Bn))))
red=G_(132,34,30) if STAR==2 else G_(104,24,22)
AX=np.array([-.236,.04]);full=bvh(allP,allF)
zs=np.linspace(-1.02,.80,92);ph=np.radians(np.linspace(-125,125,101));RB=np.zeros((92,101))
for i,z_ in enumerate(zs):
    for j,a in enumerate(ph):d=np.array([np.sin(a),np.cos(a),0]);h=full.ray_cast(tuple(np.array([AX[0],AX[1],z_])+d*1.1),tuple(-d),1.1);RB[i,j]=1.1-h[3] if h[0] is not None else 0
RB=np.maximum(RB,.16);RB=nd.gaussian_filter(np.maximum(nd.maximum_filter(RB,(5,7)),RB),(6,7),mode='nearest');from scipy.interpolate import RegularGridInterpolator as RGI
rb=RGI((zs,ph),RB,bounds_error=False,fill_value=None)
def shell(P,U,W,mat,thick=.010,rim=.011,tone=None,inner=True,rimat='metal|gold',lining=('silk|leather',None)):      # P: (rows, columns, 3), outside facing out
    a,b=P.shape[:2];F=np.array([q for i in range(a-1) for j in range(b-1) for k in [i*b+j] for q in ((k,k+1,k+b),(k+1,k+b+1,k+b))]);V=P.reshape(-1,3);c=V.mean(0)-[0,.25,0]
    N=normals(V,F)
    if np.einsum('ij,ij->',N,V-c)<0:F=F[:,::-1];N=-N
    Wv=np.broadcast_to(W,(len(V),W.shape[1])) if W.shape[0]==1 else W;FG.put(mat,V,F,U,Wv,tone,N)
    if inner:FG.put(lining[0],V-N*thick,F[:,::-1],U*[3,1.]*(1 if lining[0]=='silk|leather' else .55),Wv,red*.75 if lining[1] is None else lining[1],-N)
    if rim:
        id_=np.arange(a*b).reshape(a,b);lp=np.r_[id_[0],id_[1:,-1],id_[-1,::-1][1:],id_[::-1,0][1:-1]];lp=np.r_[lp,lp[0]];C=V[lp]-N[lp]*thick*.4;s=np.linalg.norm(np.diff(C,axis=0),axis=1).sum()
        p,f,uv,n__=tube(C,np.full(len(C),rim),8,None,cap=False,u0=None);FG.put(rimat,p,f,np.c_[uv[:,1]*max(1,round(s/.12))%1.0001*.98,uv[:,0]*.10+.02] if 0 else np.c_[uv[:,1]*max(1,round(s/.10)),uv[:,0]*.10],np.repeat(Wv[lp],9,0)[:len(p)],gold,n__)
    return V.reshape(P.shape),N.reshape(P.shape)
# ornament: vines and flowers on enamel, inside worked borders
def ornament(tag,field,metal,seed,n=1024):
    m=n//2;S=2;im=Image.new('L',(n*S,m*S),0);d=ImageDraw.Draw(im);r=np.random.default_rng(seed);X=lambda x:x*n*S;Y=lambda y:y*m*S;pts=lambda P:[(X(a),Y(b)) for a,b in P]
    def leaf(x,y,a,l,w):t=np.linspace(0,1,12);e=w*np.sin(np.pi*t)**.8;c,s=np.cos(a),np.sin(a);P=[(x+(l*u*c-v*s)*.5,y+(l*u*s+v*c)) for u,v in zip(np.r_[t,t[::-1]],np.r_[e,-e[::-1]])];d.polygon(pts(P),fill=255)
    def spiral(x,y,R,h,turn,ph):
        t=np.linspace(0,1,60);rr=R*(1-t)**.8;a=ph+h*t*turn*6.283;P=np.c_[x+np.cos(a)*rr*.5,y+np.sin(a)*rr];d.line(pts(P),fill=255,width=int(3.4*S),joint='curve')
        for k in range(6,54,8):an=a[k]+h*1.0+(k%16>8)*3.1;leaf(P[k][0],P[k][1],an,.050,.013)
        for k in range(6):leaf(x,y,ph+k*1.047,.045,.015)
    for i in range(6):
        cx=(i+.5)/6;up_=i%2
        for sg in (1,-1):spiral(cx,.5+sg*.17,.145,sg*(1 if up_ else -1),1.25,(-1.57 if sg>0 else 1.57))
        for k in range(8):leaf(cx+1/12,.5,k*.785,.078 if k%2==0 else .055,.018)
    t=np.linspace(.03,.97,200)
    for o in (0,.5):d.line(pts(np.c_[t,.5+.055*np.sin((t*6+o)*6.283)]),fill=255,width=int(3*S))
    g=np.asarray(im.resize((n,m),Image.LANCZOS)).astype('f4')/255;yy,xx=np.mgrid[0:m,0:n];xx=(xx+.5)/n;yy=(yy+.5)/m;e=np.minimum(np.minimum(yy,1-yy),np.minimum(xx,1-xx)*2);al=np.where(np.minimum(yy,1-yy)<np.minimum(xx,1-xx)*2,xx*2,yy)
    band=smooth(.105-e,0,.006);ed=np.exp(-((e-.105)/.007)**2)+np.exp(-((e-.020)/.010)**2);wv=np.sin(al*6.283*14);bead=np.clip(1-np.hypot(((al*28)%1-.5)*2.2/1.,(e-.062)/.020)**2,0,1);sw=np.exp(-((e-.062-.018*wv)/.006)**2)
    inn=np.exp(-((e-.135)/.0045)**2);gd=np.clip(np.maximum(np.maximum(g*(e>.15),inn),band),0,1);gd=nd.gaussian_filter(gd,.6);h=2.6*nd.gaussian_filter(g*(e>.15)+inn,1.1)+band*1.6+2.2*ed+1.8*np.sqrt(bead)*band+1.2*sw*band
    b=nd.gaussian_filter(r.normal(size=(m,n)),14,mode='wrap');b/=b.std();b2=nd.gaussian_filter(r.normal(size=(m,n)),1.3,mode='wrap');b2/=b2.std();dm=np.sin((b*1.6+yy*26+.4*nd.gaussian_filter(r.normal(size=(m,n)),5,mode='wrap')*12)*3.)
    c=np.ones((m,n,3))*field*(1+.07*b+.04*b2+(.16*dm if STAR==3 else 0))[...,None];gg=metal*(1+.07*b2+.10*b)[...,None]*(1-.55*band*np.clip(1-(ed+np.sqrt(bead)+sw),0,1))[...,None];c=c*(1-gd[...,None])+gg*gd[...,None];ch=smooth(nd.gaussian_filter(r.normal(size=(m,n)),2.2,mode='wrap')*8,1.9,2.3)*smooth(b,.2,1.4);c=c*(1-.6*ch[...,None])+G_(52,40,34)*.6*ch[...,None];gr=np.clip(nd.gaussian_filter(gd,4)-gd,0,1);c*=(1-.55*gr)[...,None]
    save(c,tag+'-c.png');h+=.08*b2-1.*ch;gx,gy=np.gradient(h,axis=1)*.55,np.gradient(h,axis=0)*.55;z=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),tag+'-n.png');base=.12 if STAR==2 else .55;save(np.stack([np.ones_like(gd),np.clip((.30 if STAR==2 else .44)+.06*gd+.05*b+.2*ch,.18,1),np.clip(base+(.86-base)*gd,0,1)],-1),tag+'-s.png',512);return dict(c=tag+'-c.png',n=tag+'-n.png',s=tag+'-s.png',size=1024,bumps=640)
FG.tex['plate']=ornament(TAG+'-plate',G_(22,132,140) if STAR==2 else G_(44,40,44),gold*1.08,7)
n=256;yy,xx=np.mgrid[0:n,0:n]/n;r_=np.random.default_rng(3).normal(size=(n,n));b=nd.gaussian_filter(r_,6,mode='wrap');b/=b.std();rope=np.sin((xx*8+yy*10)*6.283);c=np.ones((n,n,3))*(.92+.08*b+.06*rope)[...,None];save(c,'kgold-c.png');h=.7*rope;gx,gy=np.gradient(h,axis=1)*.5,np.gradient(h,axis=0)*.5;z=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),'kgold-n.png');FG.tex['gold']=dict(c='kgold-c.png',n='kgold-n.png',rough=.40,metal=.85,size=256,bumps=256)
# leather: stitched edges, a stamped row down the middle
n=512;m=128;yy,xx=np.mgrid[0:m,0:n];xx=xx/n;yy=yy/m;r_=np.random.default_rng(4);gr=nd.gaussian_filter(r_.normal(size=(m,n)),1.2,mode='wrap');gr/=gr.std();bb=nd.gaussian_filter(r_.normal(size=(m,n)),12,mode='wrap');bb/=bb.std();st_=((np.abs(np.abs(yy-.5)-.38)<.018)&((xx*48)%1<.6)).astype(float);u=(xx*12)%1-.5;w=(yy-.5)*1.9;rr=np.hypot(u,w);an=np.arctan2(w,u);fl=np.exp(-((rr-.30*(.7+.3*np.cos(6*an)))/.05)**2)+np.exp(-((np.abs(yy-.5)-.27)/.02)**2);c=np.ones((m,n,3))*(.86+.08*gr+.10*bb)[...,None]*(1-.45*fl)[...,None];c=c*(1-st_[...,None])+np.array([1.,.95,.8])*st_[...,None];save(np.clip(c,0,1),'kleather-c.png');h=.4*gr-1.5*nd.gaussian_filter(fl,1)+1.5*st_;gx,gy=np.gradient(h,axis=1)*.6,np.gradient(h,axis=0)*.6;z=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),'kleather-n.png');FG.tex['leather']=dict(c='kleather-c.png',n='kleather-n.png',rough=.62,metal=0,size=512,bumps=256)
wear.begin(FG=FG,J=J,P0=allP,used=np.arange(len(allP)),W0=allW,Bn=Bn,L=dict(metal=gold))
# ---- the back, in three great plates that ride one over the next
nV,nU=15,49;us=np.linspace(-1,1,nU);vs=np.linspace(0,1,nV)
def back(z0,z1,A0,A1,lift0,lift1,crest,bone,sc=0.,bow=.0,order=0):
    P=np.zeros((nV,nU,3))
    for i,v in enumerate(vs):
        for j,u in enumerate(us):
            A=np.radians(A0+(A1-A0)*v+sc*np.sin(np.pi*v)*1.);a=u*A;z_=z0+(z1-z0)*v+bow*u*u*(1-v)-.05*crest*0;pk=np.exp(-(u/.20)**2) if STAR==2 else np.exp(-abs(u)/.13);r_=float(rb((min(max(z_,-1.02),.80),a)))+lift0+(lift1-lift0)*v+crest*pk*(1-v)**1.6+.030*np.sin(np.pi*v)*(1-u*u);zz=z_-(crest*.9*pk*(1-v)**2)*(1 if STAR==3 else .4);P[i,j]=(AX[0]+np.sin(a)*r_,AX[1]+np.cos(a)*r_,zz)
    U=np.c_[np.tile((us+1)/2,nV),np.repeat(vs,nU)];return shell(P,U,BL((bone,1.)),'silk|plate',.012,.0125,lining=('silk|fire',np.ones(3)) if STAR==3 and bone[0]!='W' else ('silk|leather',None))
if STAR==2:
    pl_=[back(-.46,-1.0,62,40,.030,.022,.05,'Croup_Cuirass',18,.10),back(-.02,-.58,66,58,.044,.034,.055,'Mantle_Cuirass',22,.08),back(.52,-.12,50,60,.056,.046,.060,'Withers_Cuirass',34,-.10)]
else:
    pl_=[back(-.40,-1.0,72,42,.050,.022,.20,'Croup_Cuirass',20,.12),back(.04,-.56,78,66,.066,.030,.23,'Mantle_Cuirass',24,.12),back(.52,-.12,58,70,.074,.036,.20,'Withers_Cuirass',38,-.06)]
def studs(V,N,row,js,r,W,mat='metal|gold'):
    for j in js:v,f=boss(r,26,.7);z=N[row,j];x=n_(np.cross([.1,1.,.2],z));P=V[row,j]+v@np.array([x,np.cross(z,x),z]);FG.put(mat,P,orient(P,f),np.zeros((len(P),2)),W,gold*1.05)
for (V,N),bn in zip(pl_,('Croup_Cuirass','Mantle_Cuirass','Withers_Cuirass')):
    for rw in (1,13):studs(V,N,rw,range(3,46,6),.0095,bn)
# ---- the sun on each shoulder
for sg in (1,-1):
    V,N=pl_[2];j=int(round((sg*.60+1)/2*(nU-1)));c=V[7,j]+N[7,j]*.004;z=N[7,j];wear.disc(c,z,.068 if STAR==2 else .078,12);FG.p['metal|gold'][-1]=(*FG.p['metal|gold'][-1][:4],np.repeat(BL(('Withers_Cuirass',1.)),len(FG.p['metal|gold'][-1][0]),0),FG.p['metal|gold'][-1][5]);x=n_(np.cross([0,1.,0],z));y=np.cross(z,x);T_=bvh(V.reshape(-1,3),np.array([q for i in range(nV-1) for jj in range(nU-1) for k in [i*nU+jj] for q in ((k,k+1,k+nU),(k+1,k+nU+1,k+nU))]))
    for k in range(20):
        a=k*2*np.pi/20;R0=.066 if STAR==2 else .076;ln=(.060 if k%2 else .040)*(1.25 if STAR==3 else 1);pp=[]
        for t in np.linspace(0,1,6):
            q=c+(np.cos(a+.10*np.sin(t*6)*(k%2))*x+np.sin(a+.10*np.sin(t*6)*(k%2))*y)*(R0+ln*t);h=T_.find_nearest(tuple(q));pp.append(np.array(h[0])+np.array(z)*.006)
        p,f,uv,n__=tube(np.array(pp),np.linspace(.0095,.0012,6),6);FG.put('metal|gold',p,f,uv*.1,'Withers_Cuirass',gold*1.05,n__)
# ---- face armour: brow, bridge of the nose, cheeks; then a collar round the horn
hs=headsdf;zz=np.linspace(.04,1.02,15);aa=np.linspace(-1,1,33);PHI=np.interp(zz,[.04,.18,.40,.50,.62,.75,.90,1.02],[88,96,86,52,42,50,66,72]);P=np.zeros((15,33,3))
RH=np.zeros((15,33))
for i,z_ in enumerate(zz):
    for j,u in enumerate(aa):
        a=np.radians(PHI[i])*u;d=np.array([np.sin(a),np.cos(a),0]);c0=np.array([0,.02,z_]);ts=np.linspace(1.15,.2,96);q=(c0+ts[:,None]*d).astype('f4');dd=hs(q,False);k=np.argmax(dd<0);RH[i,j]=ts[k] if dd[k]<0 else .4
RH=nd.gaussian_filter(nd.maximum_filter(RH,(3,3)),(1.2,1.8),mode='nearest')
for i,z_ in enumerate(zz):
    for j,u in enumerate(aa):a=np.radians(PHI[i])*u;r_=RH[i,j]+.055+(.10*np.exp(-(u/.10)**2)*(1-i/14) if STAR==3 else .03*np.exp(-(u/.08)**2));P[i,j]=H((np.sin(a)*r_,.02+np.cos(a)*r_,z_))
Vh,Nh=shell(P[::-1],np.c_[np.tile((aa+1)/2,15),np.repeat(np.linspace(0,1,15),33)],BL(('head',1.)),'silk|plate',.010,.0085)
hb=np.array([H(q) for q in bez(hc,46)]);dr=n_(np.gradient(hb,axis=0));Rr=HS*(.235 if STAR==2 else .265)
for t_,hw,ex,mt in ((2,.034,.016,'silk|plate'),(5,.012,.020,'metal|gold'),(1,.012,.024,'metal|gold'),(8,.020,.006,'silk|plate'),(10,.007,.010,'metal|gold')):
    u0=n_(np.cross(dr[t_],[0,0,1.]));v0=np.cross(dr[t_],u0);an=np.linspace(0,2*np.pi,33)[:-1];rr=Rr*((1-t_/45)**.62*(1-.1*t_/45)*(1+.16*np.exp(-t_/45/.045)))+ex*.6;wear.hoop.up=dr[t_];wear.hoop(hb[t_]+np.cos(an)[:,None]*u0*rr+np.sin(an)[:,None]*v0*rr,hw,.012,mt,'horn' if 0 else 'head',None if mt=='silk|plate' else gold,uvs=2.);wear.hoop.up=None
# ---- plates of the neck
for t0,t1,A,lf,bn in ((.245,.120,62,.034,(('neck_02',.7),('neck_01',.3))),(.150,.0,66,.046,(('neck_01',.75),('spine_02',.25)))):
    P=np.zeros((9,33,3));up=n_(np.array([0,1.,0])-na*na[1]);sd=np.cross(up,na);RR=np.zeros((9,33))
    for i,v in enumerate(np.linspace(0,1,9)):
        c0=N0+na*(t0+(t1-t0)*v)
        for j,u in enumerate(aa):a=np.radians(A)*u;d=np.sin(a)*sd+np.cos(a)*up;h=full.ray_cast(tuple(c0+d*.9),tuple(-d),.9);RR[i,j]=.9-h[3]
    RR=nd.gaussian_filter(nd.maximum_filter(RR,(3,5)),(2,3),mode='nearest')
    for i,v in enumerate(np.linspace(0,1,9)):
        c0=N0+na*(t0+(t1-t0)*v)
        for j,u in enumerate(aa):a=np.radians(A)*u;P[i,j]=c0+(np.sin(a)*sd+np.cos(a)*up)*(RR[i,j]+lf-.012*(1-v)+(.05 if STAR==3 else .015)*np.exp(-(u/.12)**2)*(1-v))
    V,N=shell(P,np.c_[np.tile((aa+1)/2,9),np.repeat(np.linspace(0,1,9),33)],BL(*bn),'silk|plate',.010,.0095);[studs(V,N,1,range(3,31,5),.008,b_[0]) for b_ in bn[:1]]
# ---- harness
def slice_(c,nr,k=96):   # the skin's outline in a plane
    nr=n_(np.array(nr,float));u=n_(np.cross([1.,0,0],nr));u=u*np.sign(u[1]+1e-9);v=np.cross(nr,u);O=[]
    for a in np.linspace(0,2*np.pi,k,endpoint=False):
        d=np.cos(a)*u+np.sin(a)*v;ts=np.linspace(.05,.9,171);q=S((np.array(c)+ts[:,None]*d).astype('f4'));O.append(ts[np.argmax(q>0)])
    O=np.array(O);O=nd.median_filter(O,5,mode='wrap');O=nd.gaussian_filter1d(nd.maximum_filter1d(O,5,mode='wrap'),2.2,mode='wrap');a=np.linspace(0,2*np.pi,k,endpoint=False)[:,None];return np.array(c)+(np.cos(a)*u+np.sin(a)*v)*O[:,None],nr
def strap(c,nr,hw,off=.006,buckles=(),edge=True):
    R_,nr=slice_(c,nr);out=n_(R_-np.array(c));R_=R_+out*off;i=cKDTree(allP).query(R_)[1];w=allW[i];w=nd.gaussian_filter1d(w,2,axis=0,mode='wrap');W=np.repeat(np.vstack([w,w[:1]]),9,0);wear.hoop.up=nr;wear.hoop(R_,hw,.010,'silk|leather',W,red*1.35,uvs=4.)
    if edge:
        for s in (1,-1):wear.hoop(R_+nr*s*hw*.93+out*.006,.0036,.0065,'metal|gold',W,gold,uvs=10.)
    wear.hoop.up=None
    for b_ in buckles:
        p=R_[b_]+out[b_]*.018;t=n_(R_[(b_+1)%96]-R_[b_-1]);q=np.array([p+t*a*.034+nr*b*(hw+.012) for a,b in ((-1,-1),(-1,0),(-1,1),(0,1.08),(1,1),(1,0),(1,-1),(0,-1.08),(-1,-1),(-1,0))]);P,F,UV,N=tube(q,np.full(10,.0075),8,cap=False);FG.put('metal|gold',P,F,UV*[.1,3],np.repeat(w[b_][None],len(P),0),gold*1.1,N);P,F,UV,N=tube(np.array([p-t*.036,p+out[b_]*.008,p+t*.040]),np.full(3,.006),7);FG.put('metal|gold',P,F,UV*.1,np.repeat(w[b_][None],len(P),0),gold*1.1,N)
strap((-.235,.05,.10),(0,.10,1.),.030,buckles=(24,72));strap((-.235,.03,-.03),(0,.0,1.),.026,buckles=(26,70))
strap((-.215,.10,.50),(.10,.46,.88),.032,off=.010,buckles=(20,30,66,76))
# ---- red cloth at the tail of each plate, on Agora's own swinging bones
import re
FG.tex['cloth']=wear.weave(TAG+'-cloth',G_(168,34,34),G_(120,24,26),gold,STAR,.42,seed=STAR+3,rows=0,ragged=1.);FG.tex['cloth'].update(size=384,bumps=256)
for a in sorted({k.split('_')[1] for k in Bn if k.startswith('Pennant')}):
    p=[J[f'Pennant_{a}_{i}'] for i in (1,2,3)];sp=1.0 if STAR==3 else .75;V,N=pl_[0 if int(a)<4 else 0];top=V[2,24+int((int(a)-3)*2.2)]+[0,.012,0];off=top-p[0]
    for i in (1,2,3):J[f'Pennant_{a}_{i}']=p[i-1]+off*(1,1,1)[i-1]
    p=[q+off for q in p];C=curve([p[0],p[1],p[2],p[2]*2-p[1]+[0,-.05,0]],22);s=np.linspace(0,1,22);sd=np.array([1.,0,.12]);wd=(.050+.055*np.sin(np.pi*np.clip(s*.8+.1,0,1)))*(1.25 if STAR==3 else 1.)
    P=[];U=[]
    for i in range(22):
        for j,u in enumerate(np.linspace(-1,1,9)):P.append(C[i]+sd*u*wd[i]+np.array([0,1.,0])*(.020*np.sin(s[i]*9+u*2.2+int(a))*smooth(s[i],0,.3)+.012*np.cos(u*5+int(a))));U.append(((int(a)*.17+(u+1)*.045)%.9+.04,.02+s[i]*.96))
    F=np.array([q for i in range(21) for j in range(8) for k in [i*9+j] for q in ((k,k+9,k+1),(k+1,k+9,k+10))]);P=np.array(P);N=normals(P,F);N,F=(N,F) if N[:,1].sum()>0 else (-N,F[:,::-1]);v=np.repeat(s,9);W=np.zeros((len(P),len(Bn)));a1,a2,a3=[ix(f'Pennant_{a}_{i}') for i in (1,2,3)];W[:,a1]=1-smooth(v,.2,.45);W[:,a2]=smooth(v,.2,.45)-smooth(v,.5,.75);W[:,a3]=smooth(v,.5,.75);FG.put('silk|cloth',P,F,np.array(U),W,(.75+.25*np.cos(np.tile(np.linspace(-1,1,9),22)*5+int(a)))[:,None],N)
if STAR==3:
    # fire under the plates, seen where they lift
    n=512;yy,xx=np.mgrid[0:n,0:n]/n;w=lambda s,k:(lambda q:q/q.std())(nd.gaussian_filter(np.random.default_rng(k).normal(size=(n,n)),s,mode='wrap'));se=np.random.default_rng(6).random((170,2));se=np.vstack([se+[a,b] for a in (-1,0,1) for b in (-1,0,1)]);D=cKDTree(se).query(np.c_[(xx+.012*w(7,1)).ravel(),(yy+.012*w(7,2)).ravel()],2,workers=3)[0];v=(D[:,1]-D[:,0]).reshape(n,n);e=G_(255,84,10)*np.exp(-(v/.022)**2)[...,None]*.95+G_(255,190,80)*np.exp(-(v/.008)**2)[...,None]*.9+G_(190,44,6)*.50;save(np.ones((n,n,3))*G_(26,18,18)*(1+.2*w(2,4))[...,None],TAG+'-fire-c.png');save(e,TAG+'-fire-e.png');FG.tex['fire']=dict(c=TAG+'-fire-c.png',e=TAG+'-fire-e.png',rough=.8,metal=0,size=384)
    for z0,z1,A,bn in ((.10,-.10,72,'spine_02'),(-.34,-.54,66,'spine_01')):
        P=np.zeros((7,41,3))
        for i,v_ in enumerate(np.linspace(0,1,7)):
            for j,u in enumerate(np.linspace(-1,1,41)):a=np.radians(A)*u;z_=z0+(z1-z0)*v_+.10*u*u;r_=float(rb((z_,a)))+.020+.12*np.exp(-(u/.2)**2)*np.sin(np.pi*min(1,v_*1.3));P[i,j]=(AX[0]+np.sin(a)*r_,AX[1]+np.cos(a)*r_,z_-.02)
        shell(P,np.c_[np.tile(np.linspace(0,2.4,41),7),np.repeat(np.linspace(0,.42,7),41)],BL((bn,1.)),'silk|fire',0,0,inner=False)
    # banded greaves
    for a,b,c in (('hind_leg_L_01','hind_leg_L_02','hind_leg_L_03'),('hind_leg_R_01','hind_leg_R_02','hind_leg_R_03'),('front_leg_L_01','front_leg_L_02','front_leg_L_03'),('front_leg_R_01','front_leg_R_02','front_leg_R_03')):
        fr=a[0]=='f'
        for yy_ in ((-.27,-.335,-.40,-.465,-.53) if fr else (-.40,-.465,-.53)):
            t=np.clip((yy_-J[b][1])/(J[c][1]-J[b][1]),0,1) if yy_<J[b][1] else 0;c0=J[b]+(J[c]-J[b])*t if yy_<J[b][1] else J[b]+(J[a]-J[b])*(yy_-J[b][1])/(J[a][1]-J[b][1]);c0=np.array([c0[0]+(.02 if a[-4]=='L' else -.02)*(yy_>-.4),yy_,c0[2]+.01]);O=[]
            for an_ in np.linspace(0,2*np.pi,40,endpoint=False):d=np.array([np.sin(an_),0,np.cos(an_)]);h=full.ray_cast(tuple(c0+d*.02),tuple(d),.24);O.append(.02+h[3] if h[0] is not None else np.nan)
            O=np.array(O);O=np.where(np.isnan(O)|(O>.20),np.nanmedian(O),O);O=nd.gaussian_filter1d(nd.maximum_filter1d(O,5,mode='wrap'),2,mode='wrap')+.010;an_=np.linspace(0,2*np.pi,40,endpoint=False);R_=c0+np.c_[np.sin(an_)*O,0*an_,np.cos(an_)*O];bn=b if yy_>-.56 else c;wear.hoop(R_,.034,.014,'silk|plate',bn if yy_<-.33 else BL((a,.5),(b,.5)).repeat(41*9,0),None,uvs=3.)
            wear.hoop(R_+[0,-.030,0]+n_(R_-c0)*.012,.007,.008,'metal|gold',bn if yy_<-.33 else BL((a,.5),(b,.5)).repeat(41*9,0),gold)
