# The bows of a warship, carved with him: strakes of old planking, a heavy stem, eyes to see the way with, rails, sweeps and a purple sail
sm_=lambda x,a,b:smooth(x,a,b)
KY=np.array([.0,.12,.30,.55,.80,1.05,1.30]);KWD=np.array([.34,.50,.66,.775,.825,.83,.80])
wide=lambda y:np.interp(y,KY,KWD);bow=lambda y:.60+.30*y-.05*y*y;Z0=-.30;REAR=-.88
def plan(y,z):      # half breadth of the hull at a height and a place along it
    t=np.clip((z-Z0)/(bow(y)-Z0),0,1.);return wide(y)*np.maximum(1-t**2.4,0)**.52
sheer=lambda z:.16*np.clip((z+.1)/.9,-1,1)**2*np.sign(z+.1)      # the planks sweep up to the stem
TOP=lambda z:1.17+.10*sm_(z,.1,.8)+.10*sm_(-z,.2,.9)
SK=.152
def strake(y,z):q=(y-sheer(z)*.9)/SK;return q-np.floor(q),np.floor(q)
ES=1.28;EY=np.array([.420,.900,0.]);t_=np.linspace(-.2,.85,400);EY[2]=t_[np.argmin(np.abs(plan(np.full(400,EY[1]),t_)-EY[0]))];EN=n_([.50,.16,.85]);EU=n_(np.array([0,1.,0])-EN*EN[1]);ER=np.cross(EU,EN);EA=np.stack([ER,EU,EN],1)
def hull(p):
    s=p.shape[:-1];p=p.reshape(-1,3);x,y,z=np.abs(p[:,0]),p[:,1],p[:,2];w=plan(y,z);e=.01;gz=(plan(y,z+e)-plan(y,z-e))/(2*e);gy=(plan(y+e,z)-plan(y-e,z))/(2*e);d=(x-w)/np.sqrt(1+np.minimum(gz*gz,60)+gy*gy);f,k=strake(y,z);d=np.maximum(d,(z-bow(y))*.95)
    d=d-.020*(1-f)*(d>-.1)                                      # each plank laps the one below
    for yy,h_,o_ in ((.60,.050,.050),(1.06,.055,.060)):q=np.abs(y-yy-sheer(z)*1.0)-h_;d=join(d,np.maximum(d-o_,q),.012)
    d=np.maximum(d,-y+.02);rag=.07*np.sin(k*2.4)+.05*np.sin(k*5.1+x*3);d=np.maximum(d,REAR+rag-z);d=np.maximum(d,y-TOP(z))
    inn=np.maximum(np.maximum(x-w+.085,DK-.012-y),z-bow(y)+.16);d=np.maximum(d,-inn)      # hollow above the deck
    st=np.maximum(np.abs(z-bow(y)+.02)*.95-.125+.02*np.cos(y*9),np.maximum(x-.128+.030*sm_(z-bow(y),-.02,.13)+.006*np.sin(y*14),np.maximum(-y,y-1.235-.05*np.sin(x*22+1)-.03*p[:,0]*8)));d=join(d,st,.018)
    d=d/ES;q=(np.c_[x,y,z]-EY)@EA/ES                           # the eye: a ball in a carved almond, heavy lids over and under
    al=np.maximum(np.hypot(q[:,0],q[:,1]+.150)-.245,np.hypot(q[:,0],q[:,1]-.150)-.245);d=cut(d,np.maximum(al,-q[:,2]-.055),.010);d=join(d,ell(q,[0,0,-.075],[.205,.125,.115]),.004)
    up_=np.abs(np.hypot(q[:,0],q[:,1]+.150)-.252);lo_=np.abs(np.hypot(q[:,0],q[:,1]-.150)-.250);fr=np.abs(q[:,2]-.005)
    for a_,on,r_ in ((up_,q[:,1]>.008,.026),(lo_,q[:,1]<-.008,.018),(np.abs(np.hypot(q[:,0],q[:,1]+.150)-.325),q[:,1]>.060,.018)):d=np.where(on&(np.abs(q[:,0])<.235)&(q[:,2]>-.12)&(q[:,2]<.12),join(d,np.hypot(a_,np.maximum(fr-.02,0))-r_*(1-.5*np.abs(q[:,0])/.235),.010),d)
    d=d*ES
    for m in (1,):d=join(d,np.minimum(rbox(np.c_[x,y,z],[.90,.74,-.15],[.105,.120,.46],.012),np.maximum(rbox(np.c_[x,y,z],[.905,.865,-.15],[.130,.020,.49],.008),-9)),.006);d=cut(d,rbox(np.c_[x,y,z],[1.0,.735,-.15],[.030,.072,.41],.006),.004)
    return d.reshape(s)
def rails(p):      # the bulwark behind him, rising aft
    s=p.shape[:-1];p=p.reshape(-1,3);q=np.c_[np.abs(p[:,0]),p[:,1:]];zz=np.linspace(.30,-.80,12);yy=1.33+.34*sm_(-zz,-.3,.8);xx=plan(np.full(12,1.12),zz)-.035;d=path(q,np.c_[xx,yy,zz].tolist(),[.042]*12)
    for z in (.22,.02,-.18,-.38,-.58,-.76):x=float(plan(np.array([1.12]),np.array([z]))[0])-.035;y1=1.33+.34*float(sm_(np.array(-z),-.3,.8));d=join(d,cap(q,[x,1.08,z],[x,y1,z],.030,.024),.008)
    return d.reshape(s)
def whole(p):return np.minimum(hull(p),rails(p))
hf='/tmp/pat-hull.pkl'
if KEEP and os.path.exists(hf):hv,hF,hN=pickle.load(open(hf,'rb'))
else:hv,hF=carve(whole,[-1.10,-.03,-1.02],[1.10,1.78,1.02],.0085,30000);hN=facing(whole,hv,.005);pickle.dump((hv,hF,hN),open(hf,'wb'))
now(f'hull {len(hF)}');SP=[(hv,hF,hN,np.repeat(W1('ship')[None],len(hv),0),np.zeros(len(hv)))]
def spiece(V,F,W,kind,N=None):SP.append((V,F,normals(V,F) if N is None else N,np.repeat(W1(W)[None],len(V),0) if isinstance(W,str) else W,np.full(len(V),float(kind))))
def stick(C,Rr,W,kind,sides=10):v,f,_,N=tube(np.asarray(C,float),np.asarray(Rr,float),sides);spiece(v,f,W,kind,N)
OARS={}
for S_,m in (('R',-1),('L',1)):
    for k in (1,2):
        o=J[f'oar_{S_}_{k}'];tip=np.array([m*1.42,.05,o[2]+.10*(1.5-k)]);d=n_(tip-o);L=np.linalg.norm(tip-o);OARS[S_,k]=(o,d,L);s1=n_(np.cross(d,[0,0,1.]));B=np.stack([np.cross(s1,d),d,s1],1)
        def one(p):q=(p.reshape(-1,3)-o)@B;t=q[:,1];sh=np.maximum(np.hypot(q[:,0],q[:,2])-.026,np.maximum(-.16-t,t-L*.72));w=.112*np.sqrt(np.clip(1-((t-L*.80)/(L*.26))**2,0,1));bl=np.maximum(np.maximum(np.abs(q[:,0])-w,np.abs(q[:,2])-.018),t-L);return join(sh,bl,.02).reshape(p.shape[:-1])
        c=o+d*L*.42;e=np.abs(d)*L*.62+.14;v,f=carve(one,c-e,c+e,.0085,1300);spiece(v,f,f'oar_{S_}_{k}',2,facing(one,v))
stick(np.c_[np.zeros(9),np.linspace(DK-.05,3.30,9),np.full(9,MAST[2])],np.linspace(.052,.034,9),'mast',3);yx=np.linspace(-1.20,1.20,13);stick(np.c_[yx,YARD+.03*np.cos(yx*1.2),np.full(13,MAST[2]+.05)],.036-.014*np.abs(yx/1.2),'mast',3)
for x in np.linspace(-.96,.96,9):A_=np.linspace(0,2*np.pi,9);stick(np.c_[np.full(9,x)+.01*np.sin(A_),YARD+.03*np.cos(x*1.2)-.012+.050*np.cos(A_),MAST[2]+.055+.048*np.sin(A_)],np.full(9,.011),'mast',4,5)
stick(bez([[0,YARD,MAST[2]-.05],[0,YARD+.1,MAST[2]-.07],[0,3.26,MAST[2]]],5),np.full(5,.012),'mast',4,5)
def prow_dress():
    V,N,W,K=[np.concatenate([q[i] for q in SP]) for i in (0,2,3,4)];o=np.r_[0,np.cumsum([len(q[0]) for q in SP])];F=np.vstack([q[1]+b for q,b in zip(SP,o)]);T=cKDTree(V);EV=eased(np.clip(((hv-eased(hv,hF,16))*hN).sum(1)/.010,-1.5,1.5),hF,1);EV=np.r_[EV,np.zeros(len(V)-len(hv))];DR={k:v[1] for k,v in OARS.items()}
    def look(p,n):
        d_,i=T.query(p,k=3,workers=-1);w=1/(d_+1e-4);w/=w.sum(1,keepdims=True);form=(EV[i]*w).sum(1);k=K[i[:,0]];x,y,z=np.abs(p[:,0]),p[:,1],p[:,2];f,kk=strake(y,z)
        # the grain follows the planks round the bow; on stem and rails it stands up
        ang=np.where(k==0,np.hypot(p[:,0]*.9,z-.9)*np.sign(p[:,0]+1e-9),0);stem=(x<.112)&(z>bow(y)-.15)&(k==0);dk=(k==0)&(n[:,1]>.8)&(y<DK+.03)&(x<plan(y,z)-.06);q=np.c_[ang*.10,(y-sheer(z))*1.,z*.12+kk*1.7];q=np.where(stem[:,None],p*[1,.10,.6],q);q=np.where(dk[:,None],p*[1,1,.10],q)
        for (S_,j_),(oo,dd,L) in OARS.items():m=(k==2)&(np.sign(p[:,0])==(1 if S_=='L' else -1));q=np.where(m[:,None],(p-((p@dd)*.9)[:,None]*dd),q)
        q=np.where((k==3)[:,None],p*np.array([.3,.12,1]),q);g1=NZ[1](q,62.,2);g2=NZ[2](q,170.);g3=NZ[3](q,17.,2);big=NZ[4](p,3.,3);med=NZ[5](p,11.,3);r=np.random.default_rng(8);pl=r.normal(size=400)[(kk.astype(int)*7+np.floor(p[:,0]*1.3+kk*.37+20).astype(int)*13)%400]
        planks=(k==0)&~stem&~dk&(y<1.12);lap=np.exp(-(np.minimum(f,1-f)*SK/.0065)**2)*planks;butt=np.exp(-(((p[:,0]*1.3+kk*.37)%1-.5)/1.3*1./.006)**2)*planks*(np.abs(n[:,0])<.97);dl=np.exp(-(((p[:,0]/.115)%1-.5)*.115/.006)**2)*dk;crack=np.exp(-(NZ[1](q,24.)/.07)**2)*smooth(NZ[2](p,3.2),.15,.8)*(k!=4);nail=np.exp(-((((p[:,0]*1.3+kk*.37)*4%1)-.5)/4/1.3/.009)**2-((f-.72)*SK/.009)**2)*planks
        eq=(np.c_[x,y,z]-EY)@EA/ES;er=np.hypot(eq[:,0],eq[:,1]);al=np.maximum(np.hypot(eq[:,0],eq[:,1]+.150)-.245,np.hypot(eq[:,0],eq[:,1]-.150)-.245);ey_=smooth(-al,.000,.006)*(np.abs(eq[:,2])<.14)*(k==0)
        dark=np.clip(lap+.8*butt+dl+crack,0,1)*(1-ey_);h=.0018*g1+.0008*g2+.0016*med-.014*dark-.004*nail;h=h*(1-.93*ey_)
        c=WOOD*np.array([.80,.76,.72])*(1+.15*g1+.06*g2+.14*g3+.09*big+.10*pl)[:,None];pale=smooth(med+.7*big+.7*form,.4,1.8)[:,None]*.36;c=c*(1-pale)+G_(112,82,54)*pale
        # paint left on the planks below the wale, and a line of red along it
        rag=NZ[1](q,48.,2);fl=NZ[3](q,8.,3);want=planks*(.62*np.exp(-((y-.36-sheer(z))/.17)**2)+.42*np.exp(-((y-.84)/.12)**2));s_=fl*.60+.28*rag+want*1.45-1.00;s_=np.where(want>.05,s_,-1);gs=smooth(s_,-.16,-.06)[:,None]*.62;ks=smooth(s_,.05,.12)[:,None]*.85;hue=smooth(med+.6*big+.5*np.sin(kk*2.1),-.1,.1)[:,None];c=c*(1-gs)+GESSO*.92*gs;c=c*(1-ks)+(RED*hue+BLUE*(1-hue))*(1+.1*rag)[:,None]*ks
        c=np.where((k==4)[:,None],G_(120,98,66)*(1+.2*np.sin(p.sum(1)*260))[:,None],c);wet=smooth(.20+.05*med-y,0,.14)[:,None]*(k==0)[:,None];c=c*(1-.42*wet)
        c=c*(1+.26*np.clip(form,0,1.3)-.60*np.clip(-form,0,1.3))[:,None]**np.array([.9,1.05,1.15]);c=c*(1-.82*dark-.5*nail)[:,None]
        # the eyes, painted fresh by somebody: white, a brown ring, a black middle, a line of kohl
        w_=G_(214,202,178)*(1-.38*smooth(er,.05,.20)+.05*g1)[:,None];ir=smooth(.078-er,-.004,.004)[:,None];w_=w_*(1-ir)+G_(96,58,30)*(1+.35*np.sin(np.arctan2(eq[:,1],eq[:,0])*26)*.5+.5*smooth(er,.075,.045)-.2)[:,None]*ir;pu=smooth(.040-er,-.003,.003)[:,None];w_=w_*(1-pu)+G_(14,11,10)*pu;ln=np.exp(-((er-.078)/.0065)**2)[:,None];w_=w_*(1-.75*ln);gl=smooth(.0165-np.hypot(eq[:,0]*np.where(p[:,0]>0,1,-1)+.024,eq[:,1]-.030),-.003,.003)[:,None];w_=w_*(1-gl)+G_(236,228,212)*gl;w_=w_*(1-.35*smooth(eq[:,1],.05,.10))[:,None]
        c=c*(1-ey_[:,None])+w_*ey_[:,None];koh=np.exp(-((al-.004)/.011)**2)*(np.abs(eq[:,2])<.14)*(k==0);c=c*(1-.80*koh)[:,None];return c,h,None
    sk='/tmp/pat-ship.pkl'
    if KEEP>1 and os.path.exists(sk):(m_,i_,uv),FG.tex['ship']=pickle.load(open(sk,'rb'))
    else:m_,i_,uv=coat(FG,'ship',V,F,W,N,look,2048,1024,896,rough=.82,cav=26,q=78);pickle.dump(((m_,i_,uv),FG.tex['ship']),open(sk,'wb'))
    global ROPE;ROPE=uv[np.where(K[m_]==4)[0][3]]
    FG.tex['ship']['nq']=68;FG.put('hide|ship',V[m_],i_,uv,W[m_],np.ones(3),N[m_])
    # the sail: heavy cloth in seven breadths sewn together, dyed with sea snails, bleached and torn at the foot
    n=768;r=np.random.default_rng(3);gn=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(n,n)),s_));u,v=np.meshgrid((np.arange(n)+.5)/n,(np.arange(n)+.5)/n);sq=np.abs((u*7)%1-.5);seam=np.exp(-((.5-sq)*n/7/2.6)**2);st=nd.gaussian_filter(r.normal(size=(n,n)),(60,9));st/=st.std();b1,b2=gn(40),gn(12);thr=np.sin(np.arange(n)*np.pi/1.5)[None]*.5+np.sin(np.arange(n)*np.pi/1.5)[:,None]*.5
    c=G_(86,44,104)*((1+.05*st+.05*b1+.03*thr)*(.96-.12*np.cos(sq*4*np.pi)*(sq<.25)-.0*sq))[...,None];sun=smooth(v+.12*b1+.05*st,.62,1.1)[...,None];c=c*(1-.62*sun)+G_(150,92,96)*.62*sun;c=c*(1-.30*seam-.12*np.exp(-(((.5-sq)*n/7-6)/2.)**2))[...,None];hemb=(v>.965)|(v<.02);c=c*np.where(hemb,.70,1)[...,None];edge=nd.gaussian_filter1d(r.normal(size=n),7)*.09;tear=np.where(r.random(n)>.997,.10,0);tear=nd.maximum_filter1d(tear,5);al=(v<(.985-np.abs(edge)-nd.gaussian_filter1d(tear,2))[None])*1.
    for cx,cy,q in ((.23,.70,.016),(.64,.80,.022),(.80,.42,.013)):al*=(np.hypot((u-cx)*1.0,(v-cy)*.45+.004*b2)>q)
    save(np.dstack([np.clip(c,0,1),al]),'p3-sail-c.png');h=1.2*st-2.2*seam+.3*thr;gx,gy=np.gradient(h,axis=1)*.22,np.gradient(h,axis=0)*.22;zz=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*zz*.5+.5,gy*zz*.5+.5,zz*.5+.5],-1),'p3-sail-n.png');FG.tex['sail']=dict(c='p3-sail-c.png',n='p3-sail-n.png',rough=.86,metal=0,mask=1,two=False,size=512,bumps=384,lift=.16)
    nu,nv=43,15;U,Vv=np.meshgrid(np.linspace(-1,1,nu),np.linspace(0,1,nv));X=sail(U,Vv);X[...,2]+=.040*np.abs(np.cos(U*np.pi*3.5))**.8*(.35+Vv)+.014*np.sin(U*9+Vv*4);X=X.reshape(-1,3);F_=np.array([q for i in range(nv-1) for j in range(nu-1) for q in ((i*nu+j,i*nu+nu+j,i*nu+j+1),(i*nu+j+1,i*nu+nu+j,i*nu+nu+1+j))]);N_=normals(X,F_)
    if N_[:,2].sum()<0:F_=F_[:,::-1];N_=-N_
    WW=np.zeros((len(X),len(P.B)));uu,vv=U.ravel(),Vv.ravel();cu=np.exp(-((uu[:,None]-np.array(SU))/.42)**2);cu/=cu.sum(1,keepdims=True);top=smooth(vv,.0,.10);r1=smooth(vv,.26,.46);r2=smooth(vv,.60,.80);rows=np.stack([1-r1,r1*(1-r2),r1*r2],1);WW[:,IX('mast')]=1-top
    for a in range(3):
        for b in range(3):WW[:,IX(f'sail_{a}_{b}')]+=top*cu[:,a]*rows[:,b]
    uv=np.c_[(uu+1)/2,vv];fold=(.84+.20*np.cos(uu*np.pi*3.5)**2)[:,None];FG.put('silk|sail',X+N_*.004,F_,uv,WW,np.ones(3)*fold,N_);FG.put('silk|sail',X-N_*.004,F_[:,::-1],uv,WW,np.ones(3)*fold*.72,-N_)
    for m in (1,-1):      # sheets from the foot of the sail to the rail
        a=sail(m*.97,.97);b=np.array([m*.78,1.62,-.62]);C=bez([a,(a+b)/2+[0,-.10,0],b],7);v_,f_,_,n__=tube(C,np.full(7,.010),5);w=np.zeros((len(v_),len(P.B)));k=np.clip((v_-b)@(a-b)/((a-b)@(a-b)),0,1);w[:,IX(f'sail_{2 if m>0 else 0}_2')]=k;w[:,IX('ship')]=1-k;FG.put('hide|ship',v_,f_,np.zeros((len(v_),2))+ROPE,w,np.ones(3),n__)
ROPE=np.zeros(2)
