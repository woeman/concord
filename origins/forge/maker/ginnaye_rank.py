# The men set side by side (run by ginnaye.py at two and three stars): one body and a few pictures, a face and a place for each
PRE=['','b_','c_','d_','e_'][:len(MEN)];CB=['root'];UPS={'root':None};CJ={'root':v3(0,0,0)};PUPS=dict(P.UP);YAW=[eu((0,m[2],0)) for m in MEN]
def near_(b):      # the nearest joint above this one that a man keeps
    b=PUPS[b]
    while b not in KEEP_ and b!='root':b=PUPS[b]
    return b
for (x,z,_t,_f,_c2,s,_k),pre,Y in zip(MEN,PRE,YAW):
    for b in KEEP_:u=near_(b);CB.append(pre+b);UPS[pre+b]='root' if u=='root' else pre+u;CJ[pre+b]=v3(x,0,z)+Y@(J[b]*s)
if STAR==3:
    CB+=['shield','rays'];UPS['shield']=UPS['rays']='root';CJ['shield']=v3(*GREAT);CJ['rays']=v3(0,1.70,-.52)
OUT=Figure(TAG,CB,CJ);OUT.tex=FG.tex;COL=[]
for pre in PRE:
    M_=np.zeros((len(B),len(CB)))
    for i,b in enumerate(B):
        for t,w in ({b:1} if b in KEEP_ else INTO[b]).items():M_[i,CB.index(pre+t)]=w
    COL.append(M_)
def fist(X,N,W,much):      # the fingers closed for good, so that they need no joints
    G={};XX={}
    for S in 'LR':
        H=M0.hand[S];G[f'arm_{S}_03']=np.eye(3);XX[f'arm_{S}_03']=J[f'arm_{S}_03'];ax0=np.cross(H['f'],H['p'])
        for nm,am in (('index',(68,74,44)),('fist',(74,78,44)),('thumb',(8,26,38))):
            for k in range(3):b=f'{nm}_{S}_{k+1}';u=P.UP[b];ax=ax0 if nm!='thumb' else n_(np.cross(J[f'thumb_{S}_2']-J[f'thumb_{S}_1'],H['p']-H['g']*.6));XX[b]=XX[u]+G[u]@(J[b]-J[u]);G[b]=G[u]@Rt.from_rotvec(ax*np.radians(am[k]*much[S])).as_matrix()
    o=X.copy();n=N.copy()
    for b in G:
        if b.startswith('arm'):continue
        w=W[:,B.index(b)][:,None];o+=w*((X-J[b])@G[b].T+XX[b]-X);n+=w*(N@G[b].T-N)
    return o,n_(n)
from scipy.spatial.transform import Rotation as Rt
SKINP={k:list(l) for k,l in FG.p.items()};hw=np.clip(P.W[:,ix('head','jaw')].sum(1)*1.15,0,1)[:,None];BASEV=P.V.copy();TV=cKDTree(BASEV)
SETS={}
for c in sorted({m[4] for m in MEN}):FG.p={};clothes(c);SETS[c]=FG.p;now(f'clothes {c}')
for i,(x,z,yaw,fc,cl,s,kit) in enumerate(MEN):
    Pf=P if fc==0 else person(FACES[fc]);Vf=BASEV+((Pf.V-Pf.J['head'])-(BASEV-J['head']))*hw if fc else BASEV;d_eye=0 if not fc else ((Pf.hd(sum((lambda E:(E.max(0)+E.min(0))/2)(Pf.S[np.unique([c[0] for q in Pf.F[f'helper-{q_}-eye'] for c in q])]) for q_ in 'lr')/2)-Pf.J['head'])-(P.hd(sum((lambda E:(E.max(0)+E.min(0))/2)(P.S[np.unique([c[0] for q in P.F[f'helper-{q_}-eye'] for c in q])]) for q_ in 'lr')/2)-J['head']))
    FG.p={};beard(fc,Vf);st=STAND(i);Mi=Mover(P,(),st);Gs,Xs=Mi.solve(Mi.stand);lowest=0
    spear(total=(2.36 if i else 2.52)/s,seed=i)
    if kit=='round':round_(n=v3(.10*np.sign(x),.02,1.))
    mine={k:list(l) for k,l in FG.p.items()};Y=YAW[i];o=v3(x,0,z);much=dict(R=1.,L=1. if kit in('round','great') else .85);tw=1+.05*np.random.default_rng(i).normal();nf=normals(Vf,F_)
    for src in (SKINP,SETS[cl],mine):
        for k,l in src.items():
            for (X,F,N,U,W,C) in l:
                X=np.asarray(X,float);W=np.asarray(W);W=np.repeat(W,len(X),0) if len(W)==1 else W
                if W.shape[1]<len(B):W=np.c_[W,np.zeros((len(W),len(B)-W.shape[1]))]
                C=np.broadcast_to(np.asarray(C,float),(len(X),3))
                if k.startswith('hide'):
                    j=TV.query(X)[1];X=Vf[j];N=nf[j] if fc else N;X,N=fist(X,N,W,much);C=C*[1,.88,1.06,.82,.95][i]
                elif k=='silk|eye':
                    X=X+d_eye;F=F[X[F][:,:,2].mean(1)>X[:,2].mean()+.0]
                elif k in('silk|mud','silk|headwrap'):C=C*tw*np.array([[1,1,1],[.84,.80,.78],[1.10,1.06,.98],[.92,.95,1.],[1.04,.94,.84]])[i]
                OUT.put(k,o+(X*s)@Y.T,F,U,W@COL[i],C,N@Y.T)
now('five in line' if STAR==3 else 'three abreast')
if STAR==3:exec(open(os.path.join(HERE,'ginnaye_great.py')).read())
