# (part of belserpent.py) one star: one piece of worn stone, the man and his two snakes together, his arms broken off above the elbow
_e=S0[np.unique([c[0] for q in P.F['helper-l-eye'] for c in q])];EC=(_e.max(0)+_e.min(0))/2;ER=(_e.max(0)-_e.min(0)).max()/2;LIPY=.7520;R=P.head;HC=J['head']+[0,P.g,0];un_=lambda p:(p-J['head'])/R+HC      # back to MakeHuman's own numbers on the head
CUT={'R':.62,'L':.52};LG=[(TV,'t'),(NK[0],'n0')]
def carved():
    A0=ARM0;drop=np.zeros(len(V),bool)
    for m in (1,-1):drop|=np.linalg.norm((S0-EC*[m,1,1])*[1,1.25,1],axis=1)<ER*1.30
    drop|=P.W[:,[i for i,b in enumerate(B) if b.startswith(('fist','index','thumb','arm_R_02','arm_L_02','arm_R_03','arm_L_03','arm_R_twist','arm_L_twist'))]].sum(1)>.75;drop|=(V[:,1]<.52)|(np.linalg.norm((S0-[0,LIPY,.145])*[.5,1.6,.8],axis=1)<.0135)&(S0[:,2]<.1535);drop|=(np.linalg.norm((np.abs(S0*[1,0,0])+S0*[0,1,1]-[.010,.777,.140])*[1,1,.7],axis=1)<.0105)&(S0[:,2]<.150)
    sk=flesh(V,MF,drop,soft=lambda p:.0042+.007*np.exp(-(((p-P.hd([0,LIPY,.150]))*[.55,1,.6]/(.013*R))**2).sum(1)))
    tubes=[]
    for v,_ in LG:C=v.S.C;t=v.S.t;k=t<v.L-.02 if v is not TV else t>-1;tubes.append((cKDTree(C[k]),v.R(t[k])))
    ends=[(S,J[f'arm_{S}_01'],n_(J[f'arm_{S}_02']-J[f'arm_{S}_01']),np.linalg.norm(J[f'arm_{S}_02']-J[f'arm_{S}_01'])*CUT[S]) for S in 'RL']
    def solidman(p):
        d=sk(p);d=cut(d.astype(f4),(p[:,1]-.57).astype(f4),.05)
        for S,a,u,l in ends:
            m=(p[:,0]<0) if S=='R' else (p[:,0]>0);m&=(p[:,1]<J[f'arm_{S}_01'][1]+.05)&(np.abs(p[:,0])>.155)
            if m.any():q=p[m];c=(q-a)@u-l+.010*NZ[1](q,9.,2)+.006*NZ[2](q,28.,2)+.028*(q[:,2]-a[2])*4*.3;d[m]=cut(d[m].astype(f4),-c.astype(f4),.006)
        m=p[:,1]>J['head'][1]-.10
        if m.any():q=un_(p[m]);e=np.c_[np.abs(q[:,0]),q[:,1:]];d[m]=join(d[m],ell(e,tuple(EC+[0,0,-.0005]),(ER*1.02,ER*.72,ER*1.03))*R,.0030)
        # smooth where a statue is smooth
        hip=ell(p,(0,.86,.045),(.115,.10,.075));d=join(d,hip,.05)
        t=None
        for T,r in tubes:q,i=T.query(p,workers=-1);q=q-r[i]*(1+.0*q);t=q if t is None else np.minimum(t,q)
        return join(d,t,.045)
    import fast_simplification as fs
    v,f=solid(solidman,(-1.30,-.03,-.75),(.95,1.86,.65),.0050,10**9);O=J['head'];kk=lambda y:.0+1.5*smooth(y,O[1]-.06,O[1]+.02);w=O+(v-O)*(1+kk(v[:,1]))[:,None];w,f=fs.simplify(w.astype(f4),f.astype(np.int32),target_count=34000,agg=2);w=w.astype(float);f=f.astype(int);y=w[:,1].copy()      # his head is laid out larger while the faces are thinned, so it keeps more of them
    for _ in range(60):y=y+.5*(O[1]+(w[:,1]-O[1])/(1+kk(y))-y)
    v=O+(w-O)/(1+kk(y))[:,None];n=facing(solidman,v,.0035);g=normals(v,f);bad=(n*g).sum(1)<.35;n[bad]=g[bad];return v,f,n
c_='/tmp/bel-body1.pkl'
if KEEP and os.path.exists(c_):bv,bf,bn=pickle.load(open(c_,'rb'))
else:bv,bf,bn=carved();pickle.dump((bv,bf,bn),open(c_,'wb'))
now(f'carved {len(bf)}')
arms=[i for i,b in enumerate(B) if b.startswith(('leg','toe'))];w0=share(WQ,bv,VQ,6);best=None;d_=[];w_=[]
for v,_ in LG:
    d,i=cKDTree(v.S.C).query(bv);s=v.S.t[i];d_.append(d-v.R(s));u=v.L-s if v is TV else s;w_.append((v.weigh(s,B),u))
k=np.argmin(d_,0);dd=np.min(d_,0);W=np.where((k==0)[:,None],w_[0][0],w_[1][0]);u=np.where(k==0,w_[0][1],w_[1][1]);g=(smooth(u,.10,.50)*(1-smooth(bv[:,1],.62,.84))*(1-smooth(dd,.05,.10)*(bv[:,1]>.5)))[:,None];bw=w0*(1-g)+W*g
# ---- worn limestone: warm grey, rubbed pale on what stands out, dirt in the hollows, long cracks, small holes
def shapeof(n,k):return eased(np.clip(((bv-eased(bv,bf,n))*bn).sum(1)/k,-1.6,1.6),bf,2)
SHD=shapeof(18,.0070);CR=Craze(bv,.20,3,1.3);snake=g[:,0]
def look(p,n):
    a,b,c,e,h_=NZ[0](p,2.2,3),NZ[1](p,7.,3),NZ[2](p,24.,2),NZ[3](p,80.,2),NZ[4](p,170.);form=np.concatenate([share(SHD[:,None],s,bv)[:,0] for s in np.array_split(p,8)]);d,_=CR(p);on=smooth(a+.35*b,-.1,.9);ck=np.exp(-(d/.0022)**2)*on;pit=smooth(NZ[4](p+7,120.),1.4,2.)*smooth(b,-.4,.8);chip=smooth(NZ[2](p+2,11.,2)+.4*c,1.15,1.6)
    q=un_(p);onh=p[:,1]>J['head'][1]-.10;face=np.exp(-(((q-[0,.80,.15])/[.055,.065,.06])**2).sum(1)*1.1)*onh;ck*=1-.85*face;pit*=1-.7*face;chip*=1-.95*face
    v=(1+.05*a+.05*b+.04*c+.035*e+.03*h_)*(1+.20*np.clip(form,0,1.3)-.34*np.clip(-form,0,1.4)*(1-.4*face));C=STONE*v[:,None];w=smooth(a-.5*b,.2,1.6)[:,None];C=C*(1+w*A_([.05,.0,-.09]));low=(1-smooth(p[:,1]+.05*a,.02,.45))[:,None];C=C*(1-low*A_([.20,.22,.24]));st=smooth(NZ[1](p*[1,.25,1]+4,6.,2),.5,1.7)[:,None];C=C*(1-st*A_([.20,.19,.17]))
    C=C*(1-.60*ck)[:,None]*(1-.42*pit)[:,None]*(1-.16*chip)[:,None];h=.0006*b+.0005*c+.00025*e+.0001*h_-.0042*ck-.0011*pit-.0028*chip
    m=np.exp(-((np.abs(q[:,0])-EC[0])/.019)**4)*(np.abs(q[:,1]-EC[1])<.02)*(q[:,2]>.09)*onh;x=(np.abs(q[:,0])-EC[0])/.0165;y=(q[:,1]-EC[1]+.0004-.0010*x)/.0058;al=np.abs(y)-np.sqrt(np.clip(1-np.abs(x)**2.2,0,1))**1.15;inn=smooth(-al,-.06,.12)*m;lid=np.exp(-((al-.24)/.17)**2)*m;ir=np.hypot(np.abs(q[:,0])-EC[0],(q[:,1]-EC[1]));ring=np.exp(-((ir-.0052)/.0009)**2)*inn;h=h+.0004*inn+.0026*lid-.0008*ring
    C=C*(1-.42*np.exp(-(al/.12)**2)*m)[:,None]*(1+.10*inn-.10*ring+.06*lid)[:,None]*(1+.16*face)[:,None];lip=np.exp(-((q[:,1]-LIPY)/.0016)**2)*(np.abs(q[:,0])<.027)*(q[:,2]>.12)*onh;h-=.0012*lip;C=C*(1-.42*lip)[:,None];return np.clip(C,0,1),h,None
def closer(X):k=smooth(X[:,1],J['neck_01'][1]+.02,J['neck_01'][1]+.09)[:,None]*1.1;return X+(X-J['head'])*k
s_='/tmp/bel-skin1.pkl'
if KEEP>1 and os.path.exists(s_):(m_,bi_,buv),FG.tex['stoneskin']=pickle.load(open(s_,'rb'))
else:m_,bi_,buv=coat(FG,'stoneskin',bv,bf,bw,bn,look,2048,1024,1024,boost=closer,rough=.88,cav=60,q=84);pickle.dump(((m_,bi_,buv),FG.tex['stoneskin']),open(s_,'wb'))
FG.put('hide|stoneskin',bv[m_],bi_,buv,bw[m_],np.ones(3),bn[m_]);now('painted')
