# The Goat in the Thicket (Ur), from his painting: python goat.py STAR. He stands on his hind legs with his forefeet in a tree, and is carved that way.
# GoatBody bends cattle.py's head, meshing and weights to an upright body; leaves() lays the fleece and the flowers; the tree has bones of its own.
import bpy,os,sys,time,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from cowhide import *
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);rng=np.random.default_rng(80+STAR)
TRUNK=[(0,0,.30),(.01,.16,.325),(.02,.40,.375),(-.01,.75,.510),(0,1.12,.625),(0,1.32,.685)]
class GoatBody(Cattle):
    def __init__(s,look={}):
        s.k=k={**LOOK,**dict(leg=1.,head=(0,1.80,.13),tilt=17.,hk=.92,girth=1.,face=1.1),**look};s.pre='';s.x=0.;H=s.H=np.array(k['head'],float);t=np.radians(k['tilt']);s.R=np.array([[1,0,0],[0,np.cos(t),-np.sin(t)],[0,np.sin(t),np.cos(t)]])
        L=[('root',None,(0,0,0)),('hips','root',(0,.72,-.11)),('spine_01','hips',(0,.90,-.02)),('spine_02','spine_01',(0,1.08,.05)),('chest','spine_02',(0,1.25,.10)),('neck','chest',(0,1.46,.12)),('head','neck',tuple(H+s.R@np.array([0,-.05,.0]))),('jaw','head',tuple(s.o((0,-.085,.06)))),('tail_1','hips',(0,.86,-.29)),('tail_2','tail_1',(0,.90,-.39))]
        for S,m in (('L',1),('R',-1)):
            L+=[(f'fore_{S}_0','chest',(m*.10,1.38,.10)),(f'fore_{S}_1',f'fore_{S}_0',(m*.165,1.30,.23)),(f'fore_{S}_2',f'fore_{S}_1',(m*.185,1.12,.23)),(f'fore_{S}_3',f'fore_{S}_2',(m*.135,1.29,.49)),(f'fore_{S}_4',f'fore_{S}_3',(m*.095,1.185,.61)),
                (f'hind_{S}_1','hips',(m*.12,.72,-.11)),(f'hind_{S}_2',f'hind_{S}_1',(m*.16,.565,.05)),(f'hind_{S}_3',f'hind_{S}_2',(m*.15,.39,-.235)),(f'hind_{S}_4',f'hind_{S}_3',(m*.145,.125,-.175))]
        s.B=[j[0] for j in L];s.UP={j[0]:j[1] for j in L};s.J={j[0]:np.array(j[2],float) for j in L};s.tip=(0,.97,-.45)
        s.fh=(np.array([.085,1.105,.665]),n_(np.array([.0,.080,-.055])));s.hh=(np.array([.145,0,-.140]),np.array([0,1.,0]))      # where each hoof stands, and which way is up from it
    def arm(s,q,r=1.):l=s.k['leg']*r;return path(q,[(.178,1.145,.27),(.135,1.29,.48)],[.082*l,.060*l])
    def body(s,q):
        k=s.k;g=k['girth'];l=k['leg'];P=lambda *a:path(q,*a);E=lambda *a:ell(q,*a);J=join
        d=P([(0,.74,-.10),(0,.90,-.01),(0,1.08,.06),(0,1.26,.11)],[.185*g,.215*g,.228*g,.215*g]);d=J(d,P([(0,1.26,.10),(0,1.46,.115),(0,1.64,.115),tuple(s.H+[0,-.05,-.03])],[.205*g,.168*g,.132,.105]),.09)
        d=J(d,E((0,.75,-.13),(.190*g,.170,.185)),.09);d=J(d,E((.10,.72,-.10),(.120*g,.165,.165)),.06);d=J(d,E((.085,1.23,.19),(.125,.185,.120)),.07);d=J(d,P([(0,1.40,.22),(0,1.60,.21),tuple(s.H+[0,-.13,.04])],[.105,.085,.075]),.07)
        # hind leg: a full thigh, a lean shank, a big hock
        d=J(d,P([(.10,.74,-.12),(.145,.62,-.01),(.16,.565,.045)],[.150,.125*l,.090*l]),.05);d=J(d,E((.135,.63,-.15),(.075*l,.150,.080)),.05)
        d=J(d,P([(.16,.56,.045),(.156,.47,-.10),(.150,.40,-.220)],[.088*l,.068*l,.050*l]),.035);d=J(d,P([(.150,.55,-.13),(.150,.41,-.255)],[.026*l,.024*l]),.03);d=J(d,E((.150,.385,-.235),(.052*l,.064*l,.060*l)),.018)
        d=J(d,P([(.150,.36,-.230),(.146,.17,-.183)],[.044*l,.040*l]),.022);d=J(d,P([(.150,.35,-.262),(.146,.17,-.216)],[.018*l,.017*l]),.012);d=J(d,E((.145,.15,-.176),(.054*l,.046*l,.052*l)),.018);d=J(d,P([(.145,.115,-.17),(.145,.075,-.150)],[.045*l,.054*l]),.016)
        for m in (1,-1):d=J(d,E((.145+m*.024,.108,-.228),(.015,.020,.018)),.008)
        # foreleg, bent, its hoof against the trunk
        d=J(d,P([(.10,1.40,.10),(.16,1.30,.20),(.185,1.14,.215)],[.085,.115,.092*l]),.05);d=J(d,s.arm(q),.035);d=J(d,E((.178,1.115,.195),(.036,.045,.040)),.025);d=J(d,P([(.200,1.17,.28),(.165,1.27,.42)],[.042*l,.022*l]),.022);d=J(d,E((.135,1.292,.488),(.062*l,.062*l,.060*l)),.016)
        a,b=s.J['fore_L_3'],s.J['fore_L_4'];d=J(d,P([tuple(a+[0,-.01,.01]),tuple(b)],[.046*l,.042*l]),.022);v=np.array([0,-.030,-.018]);d=J(d,P([tuple(a+v),tuple(b+v*1.1)],[.019*l,.018*l]),.012);d=J(d,E(tuple(b+[0,-.004,.004]),(.053*l,.050*l,.050*l)),.018);c,u=s.fh;d=J(d,P([tuple(b),tuple(c+u*.075)],[.044*l,.053*l]),.016)
        return d
    def skull(s,p):      # a goat's: long, straight in the nose, narrow in the muzzle, ears like leaves
        q=s.i(p);q[...,0]=np.abs(q[...,0]);E=lambda *a:ell(q,*a);C=lambda a,b,ra,rb:cap(q,a,b,ra,rb);P=lambda *a:path(q,*a);J=join
        d=E((0,-.022,.040),(.098,.096,.112));d=J(d,E((0,.032,.080),(.080,.056,.105)),.03);d=J(d,E((0,.050,-.005),(.072,.046,.055)),.03)
        d=J(d,P([(0,.018,.15),(0,-.002,.27),(0,-.026,.360)],[.071,.056,.046]),.035);d=J(d,E((.058,-.082,.085),(.046,.086,.100)),.035);d=J(d,P([(0,-.082,.08),(0,-.084,.24),(0,-.078,.33)],[.068,.045,.038]),.03);d=J(d,P([(.074,-.028,.17),(.050,-.052,.27),(.030,-.056,.35)],[.034,.029,.028]),.026)
        d=J(d,E((0,-.046,.372),(.062,.053,.052)),.028);d=J(d,E((.032,-.074,.362),(.034,.030,.050)),.016);d=J(d,P([(.018,-.010,.404),(.044,-.016,.396),(.054,-.036,.384)],[.013,.017,.014]),.014);d=cut(d,P([(.024,-.022,.426),(.042,-.026,.416),(.054,-.040,.400)],[.006,.0095,.004]),.007)
        d=cut(d,C((0,-.028,.432),(0,-.078,.424),.0025,.003),.008);d=cut(d,P([(0,-.092,.424),(.036,-.094,.400),(.050,-.092,.34),(.056,-.084,.28)],[.003,.004,.004,.002]),.008)      # nose cleft and the line of the mouth
        d=J(d,P([(.030,.062,.110),(.062,.058,.142),(.096,.040,.134),(.108,.012,.108)],[.020,.026,.026,.018]),.022)      # brow
        d=cut(d,E((.088,.012,.158),(.028,.023,.031)),.010);d=J(d,P([(.062,-.010,.186),(.090,-.018,.170),(.110,-.004,.135)],[.0095,.0105,.009]),.007);d=J(d,P([(.062,.022,.186),(.088,.040,.172),(.110,.022,.138)],[.008,.0105,.008]),.007)
        d=J(d,C((.040,.062,.016),(.062,.098,-.008),.052,.050),.022)
        r=q-np.array([.092,-.002,-.020],f4);u=n_(np.array([.92,-.10,-.38]));v=n_(np.cross(u,[0,.55,1.]));n=np.cross(u,v);e=np.stack([r@u.astype(f4),r@v.astype(f4),(r@n.astype(f4))*2.4],-1);er=path(e,[(0,0,0),(.08,.006,0),(.150,.004,0),(.255,-.012,0)],[.030,.056,.052,.006])/1.6;er=cut(er,path(e,[(.050,0,-.062),(.140,0,-.058),(.220,-.008,-.034)],[.036,.041,.010])/1.6,.006);d=J(d,er,.012)
        return d*f4(s.k['hk'])
    def jaw(s,p):
        q=s.i(p);q[...,0]=np.abs(q[...,0]);d=path(q,[(.050,-.120,.055),(.042,-.138,.15),(.022,-.124,.27),(.012,-.114,.345)],[.036,.036,.030,.027]);return join(d,ell(q,(0,-.112,.338),(.046,.027,.042)),.016)*f4(s.k['hk'])
    def hoof(s,p,front=True):
        c,u=s.fh if front else s.hh;l=s.k['leg']*.86;x_=np.array([1.,0,0]);f_=np.cross(x_,u);q=(p-c.astype(f4))@np.stack([x_,u,f_],1).astype(f4)/f4(l);d=None
        for m in (1,-1):
            x=(q[...,0]-m*.037)*m;z=q[...,2];y=q[...,1];t=np.clip(y/.10,0,1);w=.0365-.006*t;cz=.012-.026*t;lz=.074-.020*t;xx=x+.010*np.clip(z/.08,0,1);e=(np.sqrt((xx/w)**2+((z-cz)/lz)**2)-1)*.034;e=np.maximum(np.maximum(e,y-.098),-y)
            for yy in (.030,.052,.072):e=e+f4(.0011)*np.exp(-((y-yy)/.004)**2)
            r=np.sqrt((xx/(w+.004))**2+((z-cz-.001)/(lz+.004))**2)-1;b=np.maximum(np.abs(y-.094)-.007,r*.034);e=join(e,b,.006);d=e if d is None else np.minimum(d,e)
        return d*f4(l)
    def lines(s):
        o=[];O=lambda *a:[tuple(s.o(v)) for v in a];a,b=s.J['fore_L_3'],s.J['fore_L_4']
        for y in (.405,.360):o.append(([(.10,y,-.20),(.150,y-.006,-.165),(.20,y,-.20)],.006,.004))
        for y in (.165,.150):o.append(([(.10,y,-.15),(.146,y-.006,-.12),(.19,y,-.15)],.006,.004))
        o+=[([(.205,.60,.02),(.205,.50,-.08),(.19,.42,-.19)],.011,.008),([(.19,.34,-.23),(.185,.26,-.21),(.18,.18,-.19)],.007,.006),([(.105,.34,-.23),(.105,.26,-.21),(.105,.18,-.19)],.007,.006),([(.25,1.15,.30),(.21,1.24,.40),(.18,1.29,.46)],.009,.007),([(.14,1.10,.32),(.13,1.17,.40),(.11,1.22,.46)],.009,.006),([a+[.05,.0,.0],(a+b)/2+[.046,.0,-.005],b+[.044,.01,-.01]],.007,.006)]
        for i in range(3):o.append((O((0,.070-.014*i,.215+.030*i),(.028,.054-.012*i,.225+.030*i),(.054,.018-.010*i,.245+.030*i)),.0065,.0048))
        o+=[(O((0,.090,.05),(0,.085,.12),(0,.07,.19)),.010,.006),(O((.028,.075,.17),(.020,.082,.12),(.026,.088,.06)),.008,.005),(O((.060,-.02,.215),(.070,-.075,.20),(.075,-.13,.16)),.012,.008),(O((.064,-.045,.24),(.062,-.062,.30),(.060,-.060,.35)),.008,.005),(O((.03,.09,.13),(.066,.088,.14),(.100,.066,.13)),.007,.005),(O((.110,.02,.10),(.115,-.02,.09),(.110,-.06,.08)),.010,.005),(O((.070,-.045,.185),(.095,-.052,.165),(.110,-.04,.13)),.006,.005)]
        for i in range(3):o.append((O((.012,.078-.004*i,.120+.024*i),(.042,.070-.006*i,.150+.022*i),(.068,.050-.008*i,.165+.022*i)),.0065,.0048))
        for i in range(3):o.append((O((.092-.004*i,-.040-.012*i,.150+.022*i),(.086-.004*i,-.075-.008*i,.125+.024*i),(.072,-.115,.105+.026*i)),.008,.0055))
        for i in range(2):o.append((O((.062,-.030-.012*i,.205+.008*i),(.088,-.042-.014*i,.182+.004*i),(.110,-.036-.014*i,.150)),.0055,.0045))
        return s.press(o)
    def segs(s,_=None):
        J=s.J;a=lambda *v:np.array(v,float);o=dict(hips=(a(0,.66,-.15),a(0,.82,-.06)),spine_01=(a(0,.90,-.02),a(0,1.02,.04)),spine_02=(a(0,1.08,.05),a(0,1.18,.09)),chest=(a(0,1.25,.11),a(0,1.38,.13)),neck=(a(0,1.48,.12),J['head']+[0,-.10,0]),head=(s.o((0,-.02,.03)),s.o((0,-.04,.38))))
        for S in 'LR':
            m=1 if S=='L' else -1;f=[J[f'fore_{S}_{i}'] for i in range(5)];h=[J[f'hind_{S}_{i}'] for i in range(1,5)];o.update({f'fore_{S}_{i}':(f[i],f[i+1]) for i in range(4)});o[f'fore_{S}_4']=(f[4],s.fh[0]*[m,1,1]);o.update({f'hind_{S}_{i+1}':(h[i],h[i+1]) for i in range(3)});o[f'hind_{S}_4']=(h[3],s.hh[0]*[m,1,1])
        return o
    def follow(s,V,F=None,rounds=16):
        S=s.segs();R=dict(hips=.19,spine_01=.21,spine_02=.22,chest=.21,neck=.15,head=.11,fore_0=.09,fore_1=.10,fore_2=.072,fore_3=.048,fore_4=.050,hind_1=.13,hind_2=.075,hind_3=.048,hind_4=.050);n=list(S);D=np.zeros((len(V),len(n)))
        for i,b in enumerate(n):
            a,c=S[b];t=np.clip((V-a)@(c-a)/((c-a)@(c-a)),0,1);D[:,i]=np.maximum(np.linalg.norm(V-a-t[:,None]*(c-a),axis=1),.02)/R[b.replace('_L_','_').replace('_R_','_')];sd=1 if '_L_' in b else -1 if '_R_' in b else 0
            if sd:D[:,i]+=np.clip(-V[:,0]*sd,0,1)*30
            if 'hind' in b:D[:,i]+=np.clip(V[:,1]-.70,0,1)*14
            if 'fore' in b:D[:,i]+=np.clip(.16-V[:,2],0,1)*12+np.clip(1.0-V[:,1],0,1)*12
            if b in ('hips','spine_01'):D[:,i]+=np.clip(.58-V[:,1],0,1)*20
        w=1/D**5;w/=w.sum(1,keepdims=True)
        if F is not None:
            import scipy.sparse as sp;E=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);A=sp.coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),shape=(len(V),)*2).tocsr();A=((A+A.T)>0).astype(float);d=np.asarray(A.sum(1)).ravel()[:,None]+1e-9
            for _ in range(rounds):w=.4*w+.6*(A@w)/d
        W=np.zeros((len(V),len(s.B)));W[:,[s.B.index(b) for b in n]]=w;return W
    def proxy(s):
        if not hasattr(s,'_x'):v,f=sparse(s.solid,(-.50,.0,-.45),(.50,2.05,.80),.017);s._x=(cKDTree(v),s.follow(v,f),v,f)
        return s._x
# ---------------------------------------------------------------- leaves: the fleece, the flowers and the foliage are all one curved leaf
CELL=dict(shell=0,shell2=1,lapis=2,gold=3)
T_=np.array([0,.20,.42,.64,.83,1.]);WD_=np.array([.50,.86,1.,.86,.52,.04])
def leaves(put,mat,P0,N0,D0,L,w,cell,tone,W,lift=.15,curl=.10,cup=.22,wave=0.,seed=0,cols=5,two=False,soft=.5,root=.5,W2=None):
    """one leaf a point: P0 its root, N0 out of the body, D0 the way it lies, L long, w wide. cell: which picture. curl: how its tip lifts. wave: how it snakes. W2: what its tip hangs from"""
    r=np.random.default_rng(seed);n=len(P0);A=lambda v:np.broadcast_to(np.asarray(v,float),(n,)).copy();L,w,lift,curl,cup,wave=map(A,(L,w,lift,curl,cup,wave));D=n_(D0-N0*(D0*N0).sum(1,keepdims=True));S=np.cross(D,N0);u=np.linspace(-1,1,cols);ph=r.uniform(-.6,.6,n)+np.where(r.random(n)<.5,0,np.pi);X=[];U=[];K=[];cell=np.asarray(cell)
    for t,b in zip(T_,WD_):
        off=wave*L*(np.sin(t*4.4+ph)-np.sin(ph))*t**.7
        for a in u:X.append(P0+D*(L*t)[:,None]*np.sqrt(np.clip(1-.35*(lift+curl*t)**2,.2,1))[:,None]+S*(a*b*w*.5+off)[:,None]+N0*(L*(lift*t+curl*t*t)-w*cup*a*a*b+w*.07*np.exp(-(a/.3)**2)*np.sin(np.pi*min(1,t*1.05)))[:,None]);U.append(np.c_[(cell+.5+a*b*.46)/4,np.full(n,.03+.94*t)]);K.append(np.full(n,root+(1-root)*smooth(np.array([t]),.02,.45)[0]))
    m=len(T_)*cols;X=np.array(X).transpose(1,0,2).reshape(-1,3);U=np.array(U).transpose(1,0,2).reshape(-1,2);K=np.array(K).T.reshape(-1);t=np.tile(np.repeat(T_,cols),n);f=np.array([q for i in range(len(T_)-1) for j in range(cols-1) for q in ((i*cols+j,i*cols+j+1,(i+1)*cols+j),(i*cols+j+1,(i+1)*cols+j+1,(i+1)*cols+j))]);F=(f[None]+np.arange(n)[:,None,None]*m).reshape(-1,3);N=normals(X,F);No=np.repeat(N0,m,0)
    if (N*No).sum()<0:F=F[:,::-1];N=-N
    N=n_(N+No*soft);C=np.repeat(np.broadcast_to(np.asarray(tone,float),(n,3)),m,0)*K[:,None];Wv=np.repeat(W,m,0)
    if W2 is not None:g=smooth(t,.15,1.)[:,None]*.85;Wv=Wv*(1-g)+np.repeat(W2,m,0)*g
    put(mat,X,F,U,Wv,C,N)
    if two:put(mat,X-No*.002,F[:,::-1],U,Wv,C*.8,-N)
    return len(F)*(2 if two else 1)
def leafpicture(FG,star,n=512):      # four leaves side by side: two of shell, one of lapis edged in gold, one of beaten gold
    r=np.random.default_rng(12);g=lambda s_,q=(n,n):(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=q),s_,mode='wrap'));T=FG.tag+'-leaf';U,V=np.meshgrid((np.arange(n)+.5)/n*4,(np.arange(n)+.5)/n);c=np.zeros((n,n,3));h=np.zeros((n,n));sp=np.zeros((n,n,3));sp[...,0]=1;e=np.zeros((n,n,3));fine,mid_,big=g(1.),g(4),g(16);streak=g((14,1.2));GD=G_(240,180,84)
    for i in range(4):
        m=(U>=i)&(U<i+1);x=(U-i-.5)/.46;t=np.clip((V-.03)/.94,0,1);w=np.maximum(np.interp(t,T_,WD_),.03);a=x/w;ed=1-np.abs(a);tip=1-t;E=np.minimum(ed*w*1.0,tip*1.4)      # how far in from the edge
        rib=np.exp(-(a/.055)**2)*(t<.93);barb=np.sin((t*15-np.abs(a)*2.6)*2*np.pi*(.75 if i<2 else 1.));bh=.5+.5*barb
        if i<2 and star>1:col=np.ones((n,n,3))*G_(238,224,202)*(1+.035*streak+.03*mid_)[...,None];col=mixc(col,G_(250,206,190),np.clip(mid_*.5+.1,0,1)*.38);col=mixc(col,G_(196,220,212),np.clip(-big*.6,0,1)*.36);col=mixc(col,G_(172,134,96),np.clip((1-bh)*.24+np.exp(-(E/.050)**2)*.45,0,1));H=.35*bh+.9*rib+.20*streak;met,ro=np.zeros((n,n)),np.full((n,n),.30);rim=np.exp(-(E/.022)**2)*(.75 if i else .35)
        elif i==2 and star>1:col=np.ones((n,n,3))*G_(24,48,156)*(1+.10*mid_+.10*streak)[...,None];col=mixc(col,G_(14,24,86),np.clip((1-bh)*.45+.25*np.clip(big,0,1),0,1));col=mixc(col,G_(96,130,226),np.clip(fine-1.7,0,1)*.7);H=.40*bh+.7*rib+.12*streak;met,ro=np.zeros((n,n)),np.full((n,n),.34);rim=np.clip(np.exp(-(E/.040)**2)+rib*.75+(mid_>1.75)*.6,0,1)
        elif i==3:col=np.ones((n,n,3))*GD*(1+.05*mid_+.06*streak)[...,None];col=mixc(col,GD*[.42,.30,.22],np.clip((1-bh)*.42*(1-rib)+.10*big,0,1));H=.55*bh+1.*rib+.15*mid_;met,ro=np.ones((n,n))*.95,np.full((n,n),.30);rim=np.exp(-(E/.035)**2)*.8
        else:col=np.ones((n,n,3))*(G_(158,114,78) if i<2 else G_(126,90,62))*(1+.14*streak+.10*mid_)[...,None];col=mixc(col,G_(40,28,24),np.clip((1-bh)*.5+.2*np.clip(big,0,1),0,1));H=.55*bh+.9*rib+.5*streak;met,ro=np.zeros((n,n)),np.full((n,n),.52);rim=np.exp(-(E/.030)**2)*np.clip(mid_*.8+.1,0,1)*.9
        gl=np.clip(rim,0,1);col=mixc(col,GD*1.03,gl);met=np.maximum(met,gl);H=H+rim*.5-np.exp(-(E/.012)**2)*.3
        c[m]=col[m];h[m]=H[m];sp[...,1][m]=ro[m];sp[...,2][m]=met[m];e[m]=(mixc(np.zeros((n,n,3)),G_(255,168,60),np.clip((rib*.8+.40+.25*bh)*(1-.45*t),0,1)) if i==3 else mixc(np.zeros((n,n,3)),G_(40,84,255),np.full((n,n),.30)) if i==2 else np.zeros((n,n,3)))[m]
    save(np.clip(c,0,1),T+'-c.png');save(bumpmap(nd.gaussian_filter(h,.7),1.5,(False,False)),T+'-n.png');save(np.clip(sp,0,1),T+'-s.png');base=dict(c=T+'-c.png',n=T+'-n.png',s=T+'-s.png',size=n,bumps=n,shine=256,q=90);FG.tex['leaf']=base
    if star==3:save(np.clip(e,0,1)*.62,T+'-e.png');FG.tex['bloom']={**base,'e':T+'-e.png'}
def treepictures(FG,star,n=512):      # u runs round one strand of the twisted trunk, so the inlay lies in the groove between strands
    r=np.random.default_rng(31);g=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(n,n)),s_,mode='wrap'));U,V=np.meshgrid((np.arange(n)+.5)/n,(np.arange(n)+.5)/n);T=FG.tag+'-';grain=g((30,2.2));fine=g((8,1));big=g(30);knot=g(9);GD=G_(238,176,80);x=np.abs(((U+.02*np.sin(V*12.57))%1)-.5)*2;gr=np.exp(-((x-1)/.20)**2)      # 1 in the groove
    h=.9*grain+.35*fine+.4*np.clip(knot-1,0,2)
    if star==1:c=np.ones((n,n,3))*G_(156,114,78)*(1+.12*grain+.08*big)[...,None];c=mixc(c,G_(42,29,24),np.clip(-grain*.5+gr*.5,0,1)*.8);fl=smooth(knot+.5*g(3)+.3*big,1.25,1.6);c=mixc(c,GD,fl*.95);met=fl;ro=.60-.28*fl;h=h+fl*.9
    else:
        bl=smooth(gr+.10*fine*.3,.42,.60)*(smooth(np.sin(V*6.283*2+1.3*np.sin(V*6.283))+.25*big,-.25,.1));wire=np.exp(-((gr-.42)/.10)**2)*(bl>.02)+0*gr;c=np.ones((n,n,3))*GD*(1+.07*grain+.05*big)[...,None];c=mixc(c,GD*[.36,.25,.18],np.clip(-grain*.42+.28*gr,0,1));cell=np.abs(((V*26+x*3)%1)-.5)*2;lp=np.ones((n,n,3))*G_(22,46,154)*(1+.14*knot+.12*fine)[...,None];lp=mixc(lp,GD*.9,smooth(cell,.86,.96)*.8);c=mixc(c,lp,bl);met=1-bl*.95;ro=.32+.05*grain*(1-bl);h=h*(1-.7*bl)-bl*.4+.9*np.clip(wire,0,1)
    save(np.clip(c,0,1),T+'bark-c.png');save(bumpmap(nd.gaussian_filter(h,.9),.9),T+'bark-n.png');save(np.clip(np.stack([np.ones((n,n)),ro*np.ones((n,n)),met*np.ones((n,n))],-1),0,1),T+'bark-s.png');FG.tex['bark']=dict(c=T+'bark-c.png',n=T+'bark-n.png',s=T+'bark-s.png',size=n,bumps=n,shine=256)
    # one ring of a horn: a fat ridge of lapis (or dark wood) between bands of gold wire
    m=256;U,V=np.meshgrid((np.arange(m)+.5)/m,(np.arange(m)+.5)/m);gg=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(m,m)),s_,mode='wrap'));a,b=gg((6,1.2)),gg(12);d=np.minimum(V,1-V);band=smooth(d,.150,.125);wire=.5+.5*np.sin((U*30+np.where(V<.5,V,V-1)*9)*6.283);body_=np.sqrt(np.clip(1-((V-.5)/.42)**2,0,1))
    if star==1:c=np.ones((m,m,3))*G_(108,78,56)*(.62+.45*body_+.10*a+.08*b)[...,None];gd=smooth(b+.4*a,1.0,1.4)*.95;hh=body_*3+a*.4+gd*.6
    else:c=np.ones((m,m,3))*G_(20,42,146)*(.55+.52*body_+.10*a+.10*b)[...,None];c=mixc(c,G_(110,146,235),np.clip(gg(1.)-1.9,0,1)*.7);crack=smooth(np.abs(gg(9)),.07,.03)*.8;gd=np.maximum(band,crack);hh=body_*2.2+a*.3+band*(1.5+1.1*wire)+crack*.6
    c=mixc(c,GD*(.80+.25*wire if star>1 else 1.)[...,None] if star>1 else GD,gd);save(np.clip(c,0,1),T+'ring-c.png');save(bumpmap(nd.gaussian_filter(hh,.7),1.1),T+'ring-n.png');save(np.clip(np.stack([np.ones((m,m)),np.where(gd>.5,.30,.36),gd],-1),0,1),T+'ring-s.png');FG.tex['ring']=dict(c=T+'ring-c.png',n=T+'ring-n.png',s=T+'ring-s.png',size=m,bumps=m,shine=128)
# ================================================================ the figure
C=GoatBody({1:dict(leg=1.14,girth=1.02,hk=.92),2:dict(leg=1.22,girth=1.12,hk=.96),3:dict(leg=1.26,girth=1.16,hk=.98)}[STAR]);H=C.H
C.add('beard_1','jaw',C.o((0,-.135,.27)));C.add('beard_2','beard_1',C.o((0,-.135,.27))+[0,-.11,.01])
top={1:(0,1.72,.76),2:(0,1.86,.80),3:(0,2.02,.80)}[STAR];C.add('tree_1','root',(0,0,.29));C.add('tree_2','tree_1',(.02,1.32,.685));C.add('tree_3','tree_2',(.27,)+top[1:])
BOW=[(.27,2.02,.80),(.20,2.50,.64),(.04,2.72,.22),(0,2.70,-.24),(0,2.48,-.66)]
if STAR==3:
    for i in range(1,4):C.add(f'bough_{i}','tree_3' if i==1 else f'bough_{i-1}',BOW[i-1] if i>1 else BOW[0])
    for i,(up,p) in enumerate([('neck',(0,1.52,-.06)),('spine_02',(0,1.16,-.20)),('hips',(0,.88,-.28))]):C.add(f'flame_{i+1}',up,p)
C.lines();FG=Figure(f'g{STAR}',C.B,C.J);X_=Hide(FG,C);SM=Smith(X_,C.B,1.5);stuffs(FG.tex,seed=5,tarnish={1:1,2:.35,3:.2}[STAR],tag=FG.tag+'-');leafpicture(FG,STAR);treepictures(FG,STAR);GOLD=G_(240,180,84);bn=lambda n,k=1:X_.bone(n,k)
def blue_at(p):      # where the fleece is lapis, 1, and where it is shell, 0. a runs from his spine, 0, to his breast, 1
    ax=np.interp(p[:,1],[.55,.74,.90,1.08,1.26,1.46,1.64,1.8],[-.12,-.10,-.01,.06,.11,.115,.115,.1]);a=np.arctan2(np.abs(p[:,0]),-(p[:,2]-ax))/np.pi;n=.5*N1(p,5.)+.35*N2(p,11.)
    if STAR==2:return smooth(p[:,1]-(1.03-.10*np.sin(a*np.pi)+.05*n),-.02,.02)*(1-smooth(a+.04*n,.80,.86)*smooth(p[:,1],1.12,1.2))
    c=np.interp(p[:,1],[.5,.8,1.05,1.3,1.6],[.17,.26,.36,.44,.46]);w=np.interp(p[:,1],[.5,.8,1.05,1.3,1.6],[.11,.12,.15,.23,.27]);return smooth(w-np.abs(a-c)+.05*n,-.015,.015)
def paint(p,n,kind):
    y=p[:,1];hl=C.i(p.astype(f4)).astype(float);f=lambda P:C.solid(P.astype(f4)).astype(float);skin=kind==0;h=np.zeros(len(p));h[skin]=-np.clip(f(p[skin]),-.007,.007);hair=N1(p*[90,30,40],1.)*.5+N2(p*[60,20,30],1.)*.5;h+=.0006*hair*np.where(skin,1,.3)+.0007*N3(p,42)+.0009*N2(p,20)*skin;h-=.0010*np.exp(-((np.abs(N3(p,14))+.3*N1(p,40))/.15)**2)*skin
    big=N1(p,2.6)+.5*N2(p,6.);fl=N2(p,9.)+.55*N3(p,21)+.30*N1(p,48);head=(hl[:,2]>-.07)&(hl[:,1]>-.20)&(np.abs(hl[:,0])<.36)|(hl[:,1]>-.16)&(np.abs(hl[:,0])>.13)&(hl[:,2]>-.30)|(kind==2);eye=np.clip(np.exp(-(np.linalg.norm((np.abs(hl)-[.090,.010,.152])/[.030,.026,.034],axis=1))**2)*(hl[:,1]>-.1)*skin,0,1);nose=np.clip(np.exp(-((hl[:,2]-.405)/.035)**2)*head,0,1);fleece=(d_leg(p)>0)&~head&skin;fw=fleece*1.
    if STAR==1:
        c=np.ones((len(p),3))*G_(138,96,60);c=mixc(c,G_(92,62,40),smooth(big,-.5,1.2)*.8);c=mixc(c,G_(178,130,82),smooth(N3(p,5)+.4*N1(p,12),.2,1.6)*.45);gr=np.abs(N1(p*[64,16,42],1.)+.5*N2(p*[90,26,60],1.));gm=np.exp(-(gr/.17)**2)*(.45+.55*smooth(N3(p,7),-.6,.8));st=np.abs(N1(p*[70,9,70],1.)+.6*N2(p*[150,14,150],1.));c=mixc(c,G_(58,38,26),np.exp(-(st/.30)**2)*.55+gm*.14);h-=.0011*np.exp(-(st/.30)**2)+.0004*gm
        g=smooth(fl+.35*big+.25*head,1.02,1.16)*(1-eye);c=mixc(c,G_(248,184,84),g);h+=.0012*g;c=mixc(c,G_(38,26,22),eye*.7+nose*.3);c=mixc(c,G_(84,58,42),fw*.7)
    else:
        c=np.ones((len(p),3))*G_(246,186,92);c=mixc(c,G_(255,218,150),smooth(N3(p,4)+.4*N1(p,10),.3,1.7)*.45);c=mixc(c,G_(170,112,48),smooth(big,.1,1.8)*.40+.18*np.clip(-hair,0,1));c=mixc(c,G_(120,72,32),eye*.8+nose*.25);wr=np.abs(N1(p,17)+.4*N2(p,40));c=mixc(c,G_(150,96,42),np.exp(-(wr/.09)**2)*.35)
        b=blue_at(p);c=np.where(fleece[:,None],mixc(np.ones((len(p),3))*G_(176,150,124),G_(20,34,104),b),c)
    hv=kind==1
    if hv.any():ch=np.ones((len(p),3))*({1:G_(128,92,66),2:G_(226,164,78),3:G_(232,170,82)}[STAR]);b=.5+.5*np.sin(h*0+N1(p,60)*3);ch=mixc(ch,ch*.5,smooth(N2(p,12),-.2,1.4)*.6);ch=mixc(ch,G_(248,184,84),smooth(fl,1.,1.2)*(STAR==1));c=np.where(hv[:,None],ch,c);h=np.where(hv,.0009*b,h)
    return np.clip(c,0,1),h
def d_leg(p):      # above nought where the fleece grows: not on the legs below the stifle, nor the forelegs past the elbow
    q=np.abs(p)*[1,0,0]+p*[0,1,1];q=q.astype(f4);arm=np.minimum(C.arm(q,1.15),path(q,[(.135,1.29,.48),tuple(C.J['fore_L_4'])],[.07,.07])).astype(float)-.012;return np.minimum(np.where(p[:,2]>.27,arm,1.),p[:,1]-(.600-.07*smooth(np.abs(p[:,0]),.06,.16)+.05*np.clip(-p[:,2]*3,-.3,.5))+0*arm)*1.
keep_h=lambda m:lambda c:(lambda q:(q[:,2]>-.075-m)&(q[:,1]>-.17-m)&(np.abs(q[:,0])<.36))(C.i(c.astype(f4)))
nb,nh={1:(11000,6000),2:(7500,6000),3:(7500,6000)}[STAR];lo,hi=(0,.0,-.42),(.46,1.95,.80)
b=half(C.solid,lo,hi,.0070,nb,keep=lambda c:~keep_h(-.008)(c));now('body')
hd=half(C.solid,(0,1.50,-.06),(.44,2.05,.62),.0044,nh,keep=keep_h(0));jw=half(C.jaw,(0,1.35,.10),(.16,1.80,.60),.006,650);now('head')
hf=half(lambda p:C.hoof(p,True),(.0,1.03,.50),(.20,1.26,.80),.0044,760,mid=False);hb=half(lambda p:C.hoof(p,False),(.03,-.012,-.28),(.27,.13,-.0),.0044,760,mid=False)
wb,wh=C.weights(b[0]),C.weights(hd[0]);jwt=smooth(C.i(jw[0].astype(f4))[:,2:3].astype(float),.03,.10);wj=bn('jaw',len(jw[0]))*jwt+bn('head',len(jw[0]))*(1-jwt)
X_.skin('body',[(*b,wb,0),(*hf,bn('fore_L_4',len(hf[0])),1),(*hb,bn('hind_L_4',len(hb[0])),1)],paint,1024,size={1:704,2:704,3:704}[STAR],bumps={1:704,2:640,3:704}[STAR],rough={1:.66,2:.34,3:.32}[STAR],q=88)
X_.skin('head',[(*hd,wh,0),(*jw,wj,2)],paint,1024,size=640,bumps=640,rough={1:.60,2:.33,3:.31}[STAR],q=90);now('painted')
for k in ('body','head'):FG.tex[k]['metal']={1:.15,2:.80,3:.80}[STAR]
TR=X_.tree();two_=lambda a:np.vstack([a,a*[-1,1,1]]);BF=two_(b[0]);BFf=np.vstack([b[1],b[1][:,::-1]+len(b[0])]);BN=two_(b[2]);BW=np.vstack([wb,C.mirror(wb)])
# eyes: a goat's, the pupil a bar
for m in (1,-1):
    c=C.o((m*.082,.012,.152));r_=C.k['hk']*.0245;q,qf=boss(r_,700,1.);hd_=lambda v:n_(np.asarray(C.o(tuple(v)),float)-np.asarray(C.o((0,0,0)),float));f_=hd_((m*.74,-.02,.66));u_=n_(np.cross(hd_((0,1,0)),f_));v_=np.cross(f_,u_);z,a,e_=q@f_/r_,q@u_/r_,q@v_/r_;pu=(np.abs(a)<.56)&(np.abs(e_)<.25)&(z>0);FG.tex['eye']=dict(rough=.10,metal=0,);X_.put('silk|eye',c+q,qf,None,'head',np.where(pu[:,None],G_(14,9,8),np.where((z>.50)[:,None],G_(252,176,58) if STAR>1 else G_(214,146,60),G_(64,38,24))))
# ---------------------------------------------------------------- the fleece
gap,LL,ww={1:(.054,(.12,.17),(.066,.088)),2:(.052,(.125,.17),(.084,.106)),3:(.052,(.13,.19),(.082,.106))}[STAR]
HD=two_(hd[0]);hq=C.i(HD.astype(f4)).astype(float);sv=np.vstack([BF,HD]);sf=np.vstack([BFf,np.vstack([hd[1],hd[1][:,::-1]+len(hd[0])])+len(BF)]);sn=np.vstack([BN,two_(hd[2])]);sw=np.vstack([BW,wh,C.mirror(wh)])
nape=smooth(-hq[:,2]+1.1*np.clip(-hq[:,1]-.02,-.05,.2)-.015,0,.012)*(np.abs(hq[:,0])<.100)      # it climbs the neck to the back of his skull and the turn of the jaw
mask=np.r_[smooth(d_leg(BF),0,.02),nape];pt,fi,bc=scatter(sv,sf,mask,gap,7);n=len(pt);nr=n_(np.einsum('ij,ijk->ik',bc,sn[sf[fi]]));wt=np.einsum('ij,ijk->ik',bc,sw[sf[fi]]);r=np.random.default_rng(4);up=smooth(pt[:,1],.5,1.7);back=smooth(-nr[:,2],.25,.85);L=r.uniform(*LL,n)*(1-.14*up);w=r.uniform(*ww,n)*(1-.18*up);flow=np.tile([0,-1.,0],(n,1))+np.c_[np.sign(pt[:,0])*.10,np.zeros(n),-.42*(nr[:,2]<.6)]+r.normal(size=(n,3))*.10;blu=blue_at(pt)>r.uniform(.35,.65,n)
if STAR==1:cell=np.where(N2(pt,4.2)+.7*N3(pt,9)+.25*r.normal(size=n)>.72,3,np.where(r.random(n)<.35,2,r.integers(0,2,n)));tone=np.where((cell==3)[:,None],1.05,1.)*r.uniform(.78,1.22,(n,1))*np.ones(3);k=leaves(X_.put,'metal|leaf',pt+nr*.002,nr,flow,L,w,cell,tone,wt,r.uniform(.10,.24,n),r.uniform(.02,.18,n),.15,.05,3)
else:
    cell=np.where(blu,2,r.integers(0,2,n));breast=(nr[:,2]>.72)&(pt[:,1]>1.05);cell=np.where(breast&(r.random(n)<.45),3,cell) if STAR==2 else np.where(breast&(r.random(n)<.25),3,cell);cell=np.where((r.random(n)<.05)&blu,3,cell);tone=r.uniform(.86,1.12,(n,1))*np.where((cell<2)[:,None],[1.06,.97,.86],1.)
    if STAR==2:k=leaves(X_.put,'metal|leaf',pt+nr*.004,nr,flow,L,w,cell,tone,wt,r.uniform(.10,.20,n),r.uniform(.04,.18,n),.16,.03,3)
    else:      # flames: the leaves of his back and flanks stream off him, the longest down his spine
        fl=back*(pt[:,1]>.70);k=leaves(X_.put,'metal|leaf',pt+nr*.004,nr,flow,L*(1+.35*fl),w,cell,tone,wt,r.uniform(.10,.22,n)+.10*fl,r.uniform(.06,.22,n)+.25*fl,.16,.10+.06*fl,3)
now(f'{n} leaves, {k} faces')
hem=[];      # longer leaves hang over the stifles and the elbows
for S,m in (('L',1),('R',-1)):
    for i in range(16):a=i/16*2*np.pi;d=np.array([np.cos(a),0,np.sin(a)]);p=np.array([m*.150,.625,-.035])+d*[.095,0,.115];h=TR.find_nearest(tuple(p));hem.append((np.array(h[0]),n_(d+[0,.15,0]),np.array([0,-1,-.15]),bn(f'hind_{S}_1')[0]*.6+bn('hips')[0]*.4 if d[0]*m<.2 else bn(f'hind_{S}_1')[0]))
    for i in range(12):a=i/12*2*np.pi;ax=n_(C.J[f'fore_{S}_3']-C.J[f'fore_{S}_2']);e1=n_(np.cross(ax,[0,1,0]));e2=np.cross(ax,e1);d=np.cos(a)*e1+np.sin(a)*e2;p=C.J[f'fore_{S}_2']+ax*.045+d*.10;h=TR.find_nearest(tuple(p));hem.append((np.array(h[0]),n_(d),ax*.75+np.array([0,-.55,0]),bn(f'fore_{S}_2')[0]*.7+bn(f'fore_{S}_1')[0]*.3))
P_,N_,D_,W_=map(np.array,zip(*hem));nn=len(P_);b_=blue_at(P_)>.5;leaves(X_.put,'metal|leaf',P_+N_*.004,N_,D_,r.uniform(.13,.18,nn),r.uniform(.072,.092,nn),np.where(b_,2,r.integers(0,2,nn)) if STAR>1 else np.where(r.random(nn)<.18,3,r.integers(0,3,nn)),r.uniform(.85,1.1,(nn,1))*np.ones(3),W_,.16,.10,.24,.04,5)
if STAR==3:      # the long tongues of his back, which stream when he moves
    P=[];N=[];D=[];W=[];W2=[];Lq=[];cl=[]
    for i in range(46):
        y=.80+.94*((i*.618)%1);x=r.uniform(-.115,.115);h=TR.ray_cast((x,y,-1.),(0,0,1.),2.)
        if h[0] is None:continue
        p=np.array(h[0]);nq=n_(np.array(h[1]));P.append(p-nq*.015);N.append(n_(nq*.6+[0,.35,-.35]));D.append([x*1.6,-.62,-.72]);j=np.argmin(np.linalg.norm(BF-p,axis=1));W.append(BW[j]);W2.append(bn('flame_1' if y>1.36 else 'flame_2' if y>1.02 else 'flame_3')[0]);Lq.append(r.uniform(.20,.33)*(1-.25*(y>1.55)));cl.append(2 if r.random()<.42 else r.integers(0,2))
    leaves(X_.put,'metal|leaf',np.array(P),np.array(N),np.array(D),np.array(Lq),np.array(Lq)*.34,cl,r.uniform(.92,1.12,(len(P),1))*np.ones(3),np.array(W),.10,.42,.22,.16,6,two=True,W2=np.array(W2))
# cheeks and beard: pale hair running into the gold; and the tail
TP={1:G_(176,130,84),2:G_(255,226,170),3:G_(255,232,184)}[STAR];DK={1:G_(74,52,38),2:G_(214,150,70),3:G_(222,160,80)}[STAR]
for i in range(18):
    u=(i%6)/5*2-1;row=i//6;p=C.o((u*.036,-.122+.004*abs(u),.325-.050*row));X_.lock(p,n_(np.array([u*.6,-.5,.6-.5*row])),np.array([u*.10,-1.,.16-.06*row]),({1:.21,2:.25,3:.27}[STAR]-.045*row)*rng.uniform(.85,1.12),.048,bn('beard_1')[0]*.45+bn('beard_2')[0]*.55 if row<2 else bn('beard_1')[0],DK*rng.uniform(.9,1.1),None,i,8,6,lift=.1,fall=.55,curl=.12,tip=TP)
for m in (1,-1):      # soft hair from under the ear, over the corner of the jaw, to the chin
    for i in range(22):
        u=(i%11)/10;row=i//11;q=C.o((m*.16,-.060-.055*np.sin(u*2.6)-.030*row,.045+.185*u));h=TR.find_nearest(tuple(q));p=np.array(h[0]);nq=n_(np.array(h[1]));X_.lock(p,nq,C.R@np.array([m*.05,-.80,-.45+.5*u]),rng.uniform(.075,.105),.034,bn('head')[0]*(1-u*.6)+bn('jaw')[0]*u*.6,DK*rng.uniform(.95,1.1),TR,40+i,5,5,lift=.22,fall=.3,curl=.12,tip=TP)
nt={1:14,2:16,3:22}[STAR];P=[];N=[];D=[];W=[]
for i in range(nt):a=i*2.4;u=(i/nt);d=np.array([np.cos(a),np.sin(a)*.8,0]);P.append(C.J['tail_1']*(1-u)+C.J['tail_2']*u+d*.020);N.append(n_(d+[0,.25,-.15]));D.append(np.array([0,.45,-1.])+d*.35);W.append(bn('tail_1')[0]*(1-u)+bn('tail_2')[0]*u)
leaves(X_.put,'metal|leaf',np.array(P),np.array(N),np.array(D),rng.uniform(.14,.20,nt)*(1.35 if STAR==3 else 1),{1:.050,2:.056,3:.066}[STAR],[3 if i%3 else 0 for i in range(nt)] if STAR==2 else rng.integers(0,3,nt) if STAR==1 else [0,1,2][:1]*nt,np.ones(3),np.array(W),.10,.45,.25,.10,9,two=True)
# ---------------------------------------------------------------- horns, ringed
def horns(pts,rad,rings,sides=16):
    n_r=rings*4+1
    for m in (1,-1):
        Cn=curve(np.array(pts,float)*[m,1,1],n_r);t=np.linspace(0,1,n_r);R=np.interp(t,np.linspace(0,1,len(rad)),rad);ph=(t*rings)%1;R=R*(1+np.where(t<.93,.11,.0)*np.sin(np.pi*ph)**.8);Xh,Fh,Uh,Nh=tube(Cn,R,sides,lambda v,a:.05*np.cos(2*a));X_.put('metal|ring',Xh,Fh,Uh*[1,rings],'head',np.ones(3)*(1-.4*(1-smooth(Uh[:,1],0,.06)))[:,None],Nh)
h0=C.o((.044,.080,.004));rel=lambda *P:[tuple(h0+np.array(v)) for v in P]
if STAR==1:horns(rel((-.005,-.05,.03),(.022,.055,-.03),(.055,.105,-.14),(.095,.075,-.27),(.120,-.020,-.36)),[.048,.047,.041,.030,.005],9,14)
elif STAR==2:horns(rel((-.005,-.05,.04),(.030,.085,-.03),(.085,.175,-.19),(.160,.190,-.40),(.225,.105,-.57),(.245,-.020,-.60),(.225,-.085,-.51)),[.062,.061,.056,.048,.038,.026,.005],15)
else:horns(rel((-.005,-.05,.05),(.040,.110,-.02),(.115,.240,-.20),(.215,.270,-.46),(.310,.150,-.71),(.355,-.080,-.82),(.340,-.270,-.74),(.310,-.320,-.59),(.330,-.240,-.49)),[.074,.074,.070,.064,.055,.044,.032,.021,.005],24)
now('horns')
# ---------------------------------------------------------------- the tree
def treeweight(P):      # still below his hooves, bending above them
    y=P[:,1];W=np.zeros((len(P),len(C.B)));a=smooth(y,1.20,1.48);t3=C.J['tree_3'][1];q=smooth(y,t3-.12,t3+.16);W[:,C.B.index('tree_1')]=1-a;W[:,C.B.index('tree_2')]=a*(1-q);W[:,C.B.index('tree_3')]=a*q
    if STAR==3:
        c=curve(BOW,101);k=cKDTree(c[:,1:]).query(P[:,1:])[1]/100*4;up=smooth(y,2.10,2.30)
        for i in range(1,4):g=up*(smooth(k,i-.6,i+.2)-(smooth(k,i+.4,i+1.2) if i<3 else 0));W[:,C.B.index(f'bough_{i}')]=g
        W[:,C.B.index('tree_3')]*=1-0*up;s_=sum(W[:,C.B.index(f'bough_{i}')] for i in range(1,4));o=[C.B.index(b) for b in ('tree_1','tree_2','tree_3')];W[:,o]*=(1-s_)[:,None]
    return W/W.sum(1,keepdims=True)
def limb(pts,rad,n=None,sides=10,strands=0,twist=0.,tone=np.ones(3),bark=True,rep=1.):
    c=curve(pts,n or max(5,int(np.linalg.norm(np.diff(np.array(pts,float),axis=0),axis=1).sum()/.05)));t=np.linspace(0,1,len(c));R=np.interp(t,np.linspace(0,1,len(rad)),rad);f=(lambda v,a:.17*np.cos(strands*a+twist*v)+.04*np.sin(5*a-7*v)) if strands else (lambda v,a:.09*np.sin(3*a+9*v));P,F,U,N=tube(c,R,sides,f);k=strands or 1;Lg=np.linalg.norm(np.diff(c,axis=0),axis=1).sum();X_.put('metal|bark',P,F,np.c_[U[:,0]*k+twist*U[:,1]/6.283+(0 if strands else .10),U[:,1]*Lg*1.15*rep],treeweight(P),np.asarray(tone)*np.ones((len(P),1)),N);return c
aside=lambda p:np.array(p,float)+np.array([.27*float(smooth(np.array(p[1]*1.),1.22,1.80)),0,0])*(np.array(p)[2]>.5)
TN=np.ones(3) if STAR>1 else np.ones(3)*1.12;rt={1:.078,2:.090,3:.108}[STAR];TK=[tuple(aside(p)) for p in TRUNK+[(.0,1.52,.72),top]]
limb(TK,[rt*1.5,rt*1.04,rt*.86,rt*.78,rt*.66,rt*.56,rt*.46,rt*(.34 if STAR==3 else .24 if STAR==2 else .16)],64,18,3,{1:11.,2:17.,3:19.}[STAR],TN)
for i in range({1:7,2:8,3:10}[STAR]):      # roots that grip the ground
    a=i/({1:7,2:8,3:10}[STAR])*6.283+rng.uniform(-.2,.2);d=np.array([np.cos(a),0,np.sin(a)]);s_=np.array([-d[2],0,d[0]])*rng.uniform(-.09,.09);Lr=rng.uniform(.17,.26)*rt/.085;o_=np.array(TRUNK[0]);limb([o_+d*.02+[0,.24,.03],o_+d*rt*1.05+[0,.10,.01],o_+d*(rt+Lr*.45)+s_*.6+[0,.030,0],o_+d*(rt+Lr)+s_+[0,.004,0]],[rt*.48,rt*.60,rt*.46,rt*.16],10,9,0,tone=TN)
BL=dict(P=[],N=[],D=[],L=[],w=[],c=[],W=[],l=[],u=[]);UPT=[]
def petal(p,n,d,L,w,c,lift=.1,curl=.1):BL['P'].append(p);BL['N'].append(n);BL['D'].append(d);BL['L'].append(L);BL['w'].append(w);BL['c'].append(c);BL['l'].append(lift);BL['u'].append(curl);UPT.append(p)
JEW=[]
def flower(p,ax,r,big=False):      # the Ur rosette: eight leaves of gold, eight petals of lapis over them, a lapis boss in a gold ring; the same from behind
    ax=n_(np.array(ax,float));e1=n_(np.cross(ax,[.13,.9,.4]));e2=np.cross(ax,e1);n8=8;o_=rng.uniform(0,.7)
    for i in range(n8):a=o_+i/n8*6.283;d=np.cos(a)*e1+np.sin(a)*e2;petal(p+d*r*.16,ax,d,r*rng.uniform(.86,1.0),r*.60,3,.12,.14)
    for sg in (1,-1):
        for i in range(n8):a=o_+(i+.5)/n8*6.283;d=np.cos(a)*e1+np.sin(a)*e2;petal(p+d*r*.13+ax*sg*r*.07,ax*sg,d,r*.50,r*.30,2,.16,.06)
        JEW.append((p+ax*sg*r*.10,r*.150,ax*sg))
def spray(p,d,n,L):      # small leaves along a twig
    for i in range(n):q=p+d*L*.32*i;s_=n_(np.cross(d,[.2,1,.3])*(1 if i%2 else -1)+d*.7+rng.normal(size=3)*.2);petal(q,n_(np.cross(s_,d)+[0,.5,0]),s_,L*rng.uniform(.8,1.2),L*.42,3,.15,.2)
if STAR==1:      # a dry twig, forked and forked again
    def fork(p,d,L,r_,dep):
        pts=[p]
        for i in range(3):d=n_(d+rng.normal(size=3)*.20+[0,.06,0]);pts.append(pts[-1]+d*L/3)
        limb(pts,[r_,r_*.80,r_*.62,r_*.42 if dep else r_*.12],7,7,0,tone=TN)
        if dep:
            for sg in (1,-1):
                q=np.array(pts[2 if sg>0 else 3]);s_=n_(np.cross(d,rng.normal(size=3)));fork(q,n_(d*.75+s_*.75+[0,.18,0]),L*rng.uniform(.55,.75),r_*.55,dep-1)
    fork(aside([.02,1.56,.715]),n_(np.array([.40,.9,.10])),.34,.030,2);fork(aside([-.01,1.20,.65]),n_(np.array([-.80,.42,.42])),.32,.028,2);fork(aside([.0,1.68,.75]),n_(np.array([-.12,.95,-.25])),.26,.026,1);fork(aside([.03,1.22,.655]),n_(np.array([.55,.5,.75])),.30,.026,1);fork(aside([-.03,.62,.46]),n_(np.array([-.7,.8,.35])),.24,.022,1);fork(aside([.03,.42,.39]),n_(np.array([.8,.75,.2])),.20,.020,1)
else:
    if STAR==2:B_=[((0,1.86,.80),(.03,2.08,.80),.19,(.3,.75,.6)),((.0,1.62,.74),(.30,1.84,.70),.175,(.75,.55,-.35)),((0,1.56,.72),(-.74,1.50,.60),.175,(-.75,.55,.30)),((0,1.36,.69),(-.36,1.38,.86),.175,(-.6,.5,.62)),((.02,1.34,.69),(.36,1.46,.86),.18,(.65,.45,.6)),((0,1.20,.65),(.06,1.30,1.00),.16,(.25,.5,.83)),((.03,.92,.56),(.30,1.05,.70),.15,(.7,.45,.55)),((-.03,.80,.52),(-.30,.96,.66),.15,(-.7,.45,.55)),((0,.60,.45),(.05,.70,.76),.13,(.3,.45,.84)),((.03,.44,.40),(.26,.60,.46),.125,(.8,.45,.35)),((-.03,.36,.37),(-.24,.50,.44),.12,(-.8,.45,.35))]
    else:
        bow=[limb([tuple(aside(top))]+BOW[1:],[.040,.034,.028,.020,.009],34,9,tone=TN),limb([(.27,1.86,.785),(.46,2.24,.68),(.60,2.50,.30),(.66,2.50,-.10),(.60,2.32,-.44)],[.038,.032,.026,.019,.009],34,9,tone=TN),limb([(.27,1.90,.775),(.02,2.26,.72),(-.34,2.50,.34),(-.54,2.50,-.08),(-.56,2.32,-.42)],[.038,.032,.026,.019,.009],34,9,tone=TN)]
        B_=[];at=lambda j,t:bow[j][int(t*33)]
        for j,t,o_,r_ in ((0,.22,(.05,.20,.18),.20),(0,.46,(-.04,.17,.02),.225),(0,.70,(.04,.17,-.05),.20),(0,1.,(0,.02,-.09),.185),(1,.30,(.18,.17,.14),.20),(1,.56,(.17,.14,.0),.21),(1,.80,(.14,.10,-.08),.18),(1,1.,(.03,-.05,-.08),.165),(2,.34,(-.18,.17,.12),.20),(2,.60,(-.17,.14,.0),.21),(2,.82,(-.14,.10,-.08),.18),(2,1.,(-.03,-.05,-.08),.165)):q=at(j,t);B_.append((q,q+np.array(o_),r_,(o_[0]*2.2,.85,o_[2]*2.4+(.35 if t<.4 else -.25))))
        B_+=[((0,1.70,.76),(.12,1.94,1.02),.20,(.3,.6,.75)),((.0,1.52,.72),(.36,1.70,.88),.18,(.6,.5,.62)),((0,1.42,.70),(-.56,1.50,.90),.18,(-.6,.5,.62)),((0,1.26,.67),(.05,1.36,1.02),.16,(.2,.5,.85)),((.03,1.0,.59),(.34,1.16,.74),.15,(.7,.45,.55)),((-.03,.86,.54),(-.33,1.02,.70),.15,(-.7,.45,.55)),((0,.62,.46),(.04,.72,.80),.12,(.2,.5,.85)),((.03,.46,.41),(.28,.62,.48),.11,(.8,.45,.35)),((-.03,.38,.38),(-.26,.52,.46),.105,(-.8,.45,.35))]
    for a,e,r_,ax in B_:
        a,e=(aside(a),aside(e)) if e[1]<2.1 else (np.array(a,float),np.array(e,float));d=e-a;L_=np.linalg.norm(d);mid=(a+e)/2+np.array([0,-.06*L_/.3,0])+rng.normal(size=3)*.012;c=limb([a-n_(d)*.03,mid,e],[r_*.125,r_*.10,r_*.08],8,7,0,tone=TN);flower(e,ax,r_)
        if STAR==3 or r_>.12:spray(c[4],n_(c[5]-c[3]),3 if STAR==3 else 2,r_*.55)
    if STAR==3:
        for b_ in bow:
            for i in range(3,33,3):d=n_(b_[min(33,i+1)]-b_[i-1]);spray(b_[i],d,2,rng.uniform(.085,.115))
    P,N,D=map(lambda k:np.array(BL[k],float),'PND');k=leaves(X_.put,'metal|bloom' if STAR==3 else 'metal|leaf',P,N,D,np.array(BL['L']),np.array(BL['w']),BL['c'],np.ones(3),treeweight(P),np.array(BL['l']),np.array(BL['u']),.20,.0,11,cols=3 if STAR==3 else 5,two=True,soft=.12,root=.62)
    FG.tex['gem']=dict(rough=.16,metal=0,**({'glow':[.05,.10,.42]} if STAR==3 else {}))
    for p,r_,ax in JEW:
        q,f=boss(r_,34,.8);z=n_(ax);x=n_(np.cross([.1,1,.2],z));P=p+q@np.stack([x,np.cross(z,x),z]);w=treeweight(p[None]);X_.put('silk|gem',P,f,None,w,G_(34,62,190)*np.ones((len(P),1)),n_(P-p));SM.lathe([(-.3*r_,r_*.95),(.05*r_,r_*1.28),(.35*r_,r_*.98)],p,z,'metal|metal',w,GOLD,10)
    now(f'{len(B_)} flowers, {k} faces')
if not os.environ.get('QUICK'):settle(FG)
FG.out();json.dump(dict(up=C.UP,order=C.B,tip=C.tip,star=STAR,bow=BOW,hoof=list(map(float,C.fh[0]))),open(FG.tag+'-bones.json','w'));now('done')
