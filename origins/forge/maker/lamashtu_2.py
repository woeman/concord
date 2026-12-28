# Two stars: a snake in each hand, and the reed boat that carries her away. (run by lamashtu.py)
import serpent as SP
SKH={}
for S in 'LR':
    H=M0.hand[S];fr=lambda q,H=H:H['at']+np.asarray(q,float)@np.stack([H['f'],H['g'],np.cross(H['f'],H['g'])])
    up=curve(fr([(0,0,0),(.050,.030,.0),(.125,.050,.01),(.200,.125,.02),(.185,.235,.02),(.105,.285,.0),(.050,.270,-.01)]),60);dn=curve(fr([(0,0,0),(-.012,-.06,0),(.020,-.15,.01),(.065,-.25,0),(.030,-.36,-.02),(-.030,-.45,0),(.010,-.55,.02),(.060,-.60,.0)]),60);SKH[S]=(up,dn)
if PART=='joints':
    for S in 'LR':
        up,dn=SKH[S];par=f'arm_{S}_03'
        for i,k in enumerate((8,24,40)):P.add(f'snk_{S}_{i+1}',par,up[k]);par=f'snk_{S}_{i+1}'
        P.add(f'snk_{S}_head',par,up[56]);par=f'arm_{S}_03'
        for i,k in enumerate((5,22,40)):P.add(f'tail_{S}_{i+1}',par,dn[k]);par=f'tail_{S}_{i+1}'
    P.add('boat','root',v3(0,.16,0));P.add('water','root',v3(0,.01,0))
else:
    olive=lambda K,u,g,y,x:np.where((K==2)[...,None],G_(196,178,126),np.where(((u*7.+.15*g[...,0])%1<.42)[...,None],G_(82,80,48),G_(134,126,80))*(1+.10*g[...,1:2]))*(.70+.45*y)[...,None]
    FG.tex['scale']=SP.scales(FG.tag+'-scale',512,512,back=13,rows=14,belly=.16,tone=olive);FG.tex['scale'].update(size=256,bumps=256,shine=128);sk_=lambda P_,F,U,N,W,t=1.:FG.put('silk|scale',P_,F,U,W,np.ones(3)*t,N)
    for S in 'LR':
        up,dn=SKH[S];C=np.vstack([dn[::-1],up[1:]]);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];n=74;t=np.linspace(0,L[-1],n);C=np.stack([np.interp(t,L,C[:,i]) for i in range(3)],1);mid=L[59];Rr=np.interp(t/L[-1],[0,.15,.45,.70,.90,.96,1.],[.003,.013,.0250,.0295,.0215,.0175,.0190]);H=M0.hand[S];P_,F,U,N=tube(C,Rr,12,u0=H['p']);q=np.minimum(np.arange(len(P_))//13,n-1);q[-2]=0;v=np.r_[0,np.cumsum(np.diff(t)/(2*np.pi*(Rr[1:]+Rr[:-1])/2))]
        ku=[mid+np.linalg.norm(np.diff(up[:k+1],axis=0),axis=1).sum() for k in (8,24,40,56)];kd=[mid-np.linalg.norm(np.diff(dn[:k+1],axis=0),axis=1).sum() for k in (5,22,40)];W=np.zeros((n,len(P.B)));A=P.B.index(f'arm_{S}_03')
        for i,s_ in enumerate(t):
            nm=[A]+([P.B.index(f'snk_{S}_{j}') for j in (1,2,3,'head')] if s_>mid else [P.B.index(f'tail_{S}_{j}') for j in (1,2,3)]);k=ku if s_>mid else kd;w=1.
            for j,kk in enumerate(k):a=smooth(np.array((s_-kk)*(1 if s_>mid else -1)),-.030,.030);W[i,nm[j]]+=w*(1-a);w=w*a
            W[i,nm[-1]]+=w
        sk_(P_,F,np.c_[U[:,0]+.5,v[q]*.55],N,W[q])
        # his head: broad behind, mouth wide open
        at=C[-1];fz=n_(C[-1]-C[-4]);uy=n_((H['g'] if S=='L' else H['g'])-fz*(H['g']@fz));sx=np.cross(uy,fz);M_=np.stack([sx,uy,fz]);k_=1.25;w=lambda q:at+np.asarray(q,float)*k_@M_
        def hd_(p):
            q=((p-at)@M_.T)/k_;a=q.copy();a[:,0]=np.abs(a[:,0]);c,s_=np.cos(.42),np.sin(.42);u_=np.stack([a[:,0],(a[:,1]-.004)*c-a[:,2]*s_,a[:,1]*s_+a[:,2]*c],-1);d=join(ell(u_,(0,.008,.022),(.021,.0125,.030)),ell(u_,(.009,.006,.052),(.0115,.0085,.024)),.008);d=join(d,ell(u_,(.0135,.0165,.026),(.006,.005,.014)),.003);d=join(d,ell(a,(0,-.001,.002),(.0155,.0145,.020)),.012)
            c,s_=np.cos(-.62),np.sin(-.62);l=np.stack([a[:,0],(a[:,1]+.004)*c-a[:,2]*s_,a[:,1]*s_+a[:,2]*c],-1);d=join(d,ell(l,(0,-.004,.034),(.0145,.0055,.036)),.006);return d*k_
        v_,f_=carve(hd_,at-.12,at+.12,.0032,900);nn=facing(hd_,v_,.002);q=(v_-at)@M_.T/k_;inn=smooth(-(np.abs(q[:,1]-.00*q[:,2])-.012-.0*q[:,2]),-.004,.006)*smooth(q[:,2],.018,.034)*(1-smooth(np.abs(nn@uy),.0,.2)*0);col=np.where((nn@uy*np.where(q[:,1]>.0,-1,1)>.35)[:,None]&(q[:,2]>.016)[:,None]&(np.abs(q[:,1])<.032)[:,None],G_(176,96,84),G_(116,110,66)*(1+.25*(nn@uy))[:,None]);FG.put('silk|grain',v_,f_,q[:,[0,2]]*14,f'snk_{S}_head',col,nn)
        for m in (1,-1):
            e,ef=boss(.0050*k_,60,1.);FG.put('silk|iris',e+w([m*.0165,.024,.030]),ef,np.full((len(e),2),.33),f'snk_{S}_head',G_(255,220,120));X,F,U,N=tube(bez([w([m*.008,.022,.060]),w([m*.008,.012,.064]),w([m*.008,.001,.060])],5),np.array([.0026,.0024,.0018,.0010,.0002])*k_,5);FG.put('silk|grain',X,F,U,f'snk_{S}_head',G_(240,230,206),N)
            X,F,U,N=tube(bez([w([0,-.012,.030]),w([0,-.008,.066]),w([m*.004,-.006,.082]),w([m*.010,-.010,.094])],7),np.array([.0022,.0020,.0018,.0016,.0013,.0010,.0003])*k_,4);FG.put('silk|grain',X,F,U,f'snk_{S}_head',G_(150,40,40),N)
    now('snakes')
    # ---------------------------------------------------------------- the boat: bundles of marsh reeds, tied
    def reed(r,g):x=np.arange(256)[None]*np.ones((256,1));y=np.arange(256)[:,None]*np.ones((1,256));k=x/256*6;i=np.floor(k).astype(int)%6;u=k%1*2-1;b=np.sqrt(np.clip(1-u*u,0,1));t=r.uniform(.72,1.08,6)[i];kn=np.exp(-(((y+r.uniform(0,256,6)[i])%128-64)/2.2)**2);return (t*(.42+.58*b)*(1-.35*kn)+.05*g(2)+.05*g((30,2)))[...,None]*np.array([1,.985,.94]),7*b+2.*kn+.4*g((14,1))
    tile(FG.tag+'-reed',FG.tex,reed,256,256,.80,.40,two=1);FG.tex['reed']=FG.tex.pop(FG.tag+'-reed');YAW=np.radians(27);ca,sa=np.cos(YAW),np.sin(YAW);RT=np.array([[ca,0,sa],[0,1,0],[-sa,0,ca]]);pl=lambda q:np.asarray(q,float)@RT      # her boat lies across her, its bow toward us on her left
    LN=.98;w_=lambda s:.335*np.clip(1-np.abs(s)**2.6,0,1)**.62+.030;yb=lambda s:.055+.27*np.abs(s)**2.4;yg=lambda s:.315+.15*np.abs(s)**2.2+.055*s*(np.abs(s))
    def hull(s,f):return np.stack([s*LN*(1-.02*np.cos(f)),yg(s)-(yg(s)-yb(s))*np.sign(np.cos(f))*np.abs(np.cos(f))**.8,w_(s)*np.sin(f)],-1)
    NS=13;STR=G_(206,166,96);r=np.random.default_rng(3)
    for i,f in enumerate(np.linspace(-1.5,1.5,NS)):
        s_=np.linspace(-.985,.985,30);C=hull(s_,np.full(30,f));C=C+r.normal(size=(1,3))*.004;Rr=(.0305 if abs(f)<1.4 else .036)*(1-.45*np.abs(s_)**6);X,F,U,N=tube(pl(C),Rr,8,lambda q,a:.07*np.cos(a*5+i));FG.put('silk|reed',X,F,U*[1.,6.]+[i*.17,i*.31],'boat',STR*r.uniform(.84,1.10)*(1-.22*(abs(f)<.5)),N)
    X=[];nn_=17      # the floor inside
    fl=np.array([hull(s,f)*[1,0,.86]+[0,.17+.10*abs(s)**3,0] for s in np.linspace(-.9,.9,nn_) for f in np.linspace(-1.5,1.5,7)]);F=np.array([q for i in range(nn_-1) for j in range(6) for q in ((i*7+j,i*7+j+1,i*7+7+j),(i*7+j+1,i*7+8+j,i*7+7+j))]);N=normals(pl(fl),F);F=F if N[:,1].sum()>0 else F[:,::-1];FG.put('silk|reed',pl(fl),F,fl[:,[2,0]]*[3.4,3.],'boat',STR*.52,np.abs(N))
    CORD=G_(170,132,78);hc=lambda C,rr,t=1.:SM.bead(pl(C),rr,'silk|reed',CORD*t,'boat',6,False,twist=40,step=.02)
    for s in (-.80,-.54,-.27,.0,.27,.54,.80):
        f=np.linspace(-1.62,1.62,26);C=hull(np.full(26,s),f);o=np.c_[np.zeros(26),-np.cos(f),np.sin(f)]*.034;hc(C+o,.0095);hc(C+o+[.022,0,0],.0085,.92)
    for a,b in ((-.27,.0),(.27,.54),(-.80,-.54)):      # crossed ties on the side that shows
        for u,v in ((a,b),(b,a)):t=np.linspace(0,1,16);f=.45+t*1.05;s=u+(v-u)*t;C=hull(s,f);hc(C+np.c_[0*t,-np.cos(f),np.sin(f)]*.036,.0080,.95)
    def sheaf(s,n,h,rr,lean,seed):      # the bundle that stands up at an end
        r=np.random.default_rng(seed);base=np.array([s*LN*.93,yb(s*.93)-.0,0.]);d=n_(np.array([lean,1.,0]))
        for i in range(n):
            a=i*2.4;q=np.sqrt((i+.5)/n)*rr;o=np.array([np.cos(a)*q*.9,0,np.sin(a)*q]);hh=h*r.uniform(.84,1.08);top=base+d*hh+o*1.55+[0,0,0];C=bez([base+o*.75+[-.10*np.sign(s),-.02,0],base+o+d*hh*.35,base+o*.92+d*hh*.62,top],9);X,F,U,N=tube(pl(C),np.full(9,rr*.36)*np.linspace(1.05,.92,9),7,lambda q_,b:.05*np.cos(b*4));FG.put('silk|reed',X,F,U*[.5,2.2],'boat',STR*r.uniform(.84,1.14),N)
        for u in (.40,.47,.72):
            A=np.linspace(0,2*np.pi,22);c=base+d*h*u;ra=rr*1.42*(1.0 if u<.6 else 1.03);SM.bead(pl(c+np.c_[np.cos(A)*ra,np.sin(A*2)*.006,np.sin(A)*ra*1.02]),.0110,'silk|reed',CORD,'boat',6,True,twist=40,step=.02)
    sheaf(1.,17,.70,.082,.17,5);sheaf(-1.,9,.46,.050,-.20,6);now('boat')
    # ---------------------------------------------------------------- the dark water it floats on
    nr,na=15,64;A=np.linspace(0,2*np.pi,na+1);zz=Noise(12);V_=[]
    for i,u in enumerate(np.linspace(0,1,nr)):
        e=1+.07*np.sin(A*3+1)+.05*np.sin(A*5+2)+.03*np.sin(A*9);x_,z_=np.cos(A)*u*1.10*e,np.sin(A)*u*.66*e;q=np.stack([x_,0*x_,z_],-1)@RT;h=.030+.013*np.sin(u*26+1.5*np.sin(A*2))+.006*zz(q,6.);V_.append(q+v3(0,1,0)*(h*(1-u**5))[:,None])
    V_=np.array(V_).reshape(-1,3);k=na+1;F=np.array([q for i in range(nr-1) for j in range(na) for q in ((i*k+j,i*k+j+1,i*k+k+j),(i*k+j+1,i*k+k+j+1,i*k+k+j))]);N=normals(V_,F);F=F if N[:,1].sum()>0 else F[:,::-1];N=np.where(N[:,1:2]>0,N,-N);ripple('water',(25,38,56),(112,150,186));FG.put('silk|water',V_,F,np.c_[np.tile(np.linspace(0,2,k),nr),np.repeat(np.linspace(0,1,nr),k)*1.3],'water',np.clip((.6+.5*smooth(N@n_(v3(-.45,.55,.7)),.72,.96))[:,None]*np.ones(3),0,1),N)
