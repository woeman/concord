# A bird and its own skeleton: a smooth body to carve, a coat of real feathers laid on it, wings that fold and open feather by feather,
# a tail that fans, scaled legs and a head with a beak. Two feet, z forward, y up. The Eagle of Baalshamin is the worked example.
#   bird=Bird(SPEC)          joints from the spec (EAGLE below is one; a wader only changes numbers)
#   bird.body / head / foot  solids to carve;  skin() paints one picture for carved parts, with feathers drawn into it
#   coat()                   small feathers laid along the skin like tiles;  wing(), tail()  the great feathers
# Wings are built open, flat in a plane of their own: u out along the wing, v toward the leading edge, n out of the bird's back.
import os,sys,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[HERE,os.path.join(HERE,'../flesh')]
from sculpt import *;from kit import *;from kit import n_,smooth
f4=np.float32
G_=lambda *c:np.array(c,float)/255
def fold(p):q=p.copy();q[...,0]=np.abs(q[...,0]);return q
SIDES=(('L',1),('R',-1))
EAGLE=dict(
    # torso, tail end first: bone, place, how thick. One line that leans from the tail up to a deep chest
    line=[('rump',(0,.715,-.455),.092),('hips',(0,.775,-.295),.158),('spine',(0,.875,-.105),.208),('chest',(0,.985,.090),.220),('neck_1',(0,1.135,.215),.152),('neck_2',(0,1.265,.285),.118),('head',(0,1.385,.330),.100)],
    keel=((0,.920,.165),(.195,.210,.180)),shoulder=((.165,1.030,.02),(.085,.135,.150)),belly=((0,.735,-.03),(.190,.165,.250)),
    leg=dict(hip=(.088,.740,-.085),knee=(.112,.490,.060),ankle=(.118,.210,-.030),foot=(.126,.055,.020),thigh=(.132,.090),shin=(.080,.052),shank=(.042,.038),toe=1.30,hem=.10),
    head=1.30,beak='hook',tail=dict(at=(0,.715,-.475),dir=(0,-.36,-.93),n=9,L=.62,w=.150,fan=30),
    wing=dict(at=(.150,1.085,-.015),E=(.27,-.10),W=(.50,.085),T=(.80,.04),scale=1.,up=(0,.95,.30),out=(1,.10,-.12),L=(.62,.74,.79,.78,.74,.69,.64,.60,.57),S=(.56,.55,.54,.53,.51,.49,.47,.45),Te=(.46,.44,.42,.39,.36),w=.140))
FANS=5
class Bird:
    def __init__(s,S):
        s.S=S;s.B=[];s.UP={};s.J={};L={n:(np.array(p,float),r) for n,p,r in S['line']};s.L=L;s.add('root',None,(0,0,0));up='root'
        for n in [q[0] for q in S['line'] if q[0]!='rump']:s.add(n,up,L[n][0]);up=n
        s.add('jaw','head',s.H((0,-.012,.075)));t=S['tail'];d=n_(np.array(t['dir'],float));s.td=d;at=np.array(t['at'],float);s.add('tail_1','hips',at);s.add('tail_2','tail_1',at+d*t['L']*.5)
        for q,m in SIDES:s.add(f'tail_{q}','tail_1',at+[.02*m,0,0])
        g=S['leg']
        for q,m in SIDES:
            z=np.array([m,1,1.])
            for i,k in enumerate(('hip','knee','ankle','foot')):s.add(f'leg_{q}_{i+1}','hips' if i==0 else f'leg_{q}_{i}',np.array(g[k])*z)
            f=np.array(g['foot'])*z;s.add(f'toes_{q}',f'leg_{q}_4',f+[0,-.012,.05*g['toe']]);s.add(f'hal_{q}',f'leg_{q}_4',f+[0,-.012,-.028*g['toe']])
        w=S['wing'];s.lay=wingplan(w)
        for q,m in SIDES:
            R=s.wframe(m);at=np.array(w['at'])*[m,1,1.];P=lambda uv,n=0:at+R@np.array([uv[0],uv[1],n]);E,W,T=[np.array(w[k])*w['scale'] for k in 'EWT']
            s.add(f'wing_{q}_1','chest',at);s.add(f'wing_{q}_2',f'wing_{q}_1',P(E));s.add(f'wing_{q}_3',f'wing_{q}_2',P(W))
            for i,(r,d,L_) in enumerate(s.lay['fans']):s.add(f'fan_{q}_{i+1}',f'wing_{q}_{2 if i<2 else 3}',P(r));s.add(f'flex_{q}_{i+1}',f'fan_{q}_{i+1}',P(r+d*L_*.52,-.02))
    def add(s,n,up,at):s.B.append(n);s.UP[n]=up;s.J[n]=np.array(at,float)
    def wframe(s,m):      # columns u, v, n for the left wing (m=1) or its mirror
        u=n_(np.array(s.S['wing']['out'],float));v=np.array(s.S['wing']['up'],float);v=n_(v-u*(v@u));n=np.cross(v,u);return np.stack([u,v,n],1)*np.array([m,1,1])[:,None]
    def H(s,p):p=np.asarray(p,float);return s.L['head'][0]+p*s.S['head']
    def h_(s,p):return (p-s.L['head'][0].astype(f4))/f4(s.S['head'])
    # ------------------------------------------------------------- solids
    def body(s,p):
        S=s.S;q=fold(p);l=S['line'];d=path(q,[a[1] for a in l],[a[2] for a in l])
        for i in range(len(l)-1):d=join(d,cap(q,l[i][1],l[i+1][1],l[i][2],l[i+1][2]),.05)
        c,r=S['keel'];d=join(d,ell(q,c,r),.13);c,r=S['shoulder'];d=join(d,ell(q,c,r),.06);g=S['leg'];d=join(d,ell(q,*S['belly']),.13) if 'belly' in S else d;a,b=g['thigh'];d=join(d,cap(q,g['hip'],g['knee'],a,b),.16);a,b=g['shin'];h=g.get('hem',.14);return join(d,cap(q,g['knee'],g.get('end',np.array(g['ankle'])*(1-h)+np.array(g['foot'])*h),a,b),.05)
    def headsolid(s,p):
        q=fold(s.h_(p));e=lambda c,r:ell(q,c,r);k=s.S['beak']
        if k=='hook':
            d=e((0,.014,.004),(.096,.078,.130));d=join(d,e((.050,-.016,.045),(.050,.058,.080)),.03);d=join(d,e((0,.044,.050),(.066,.036,.090)),.03);d=join(d,cap(q,(0,-.09,-.03),(0,-.01,.0),.100,.092),.04)      # skull, cheeks, the root of the neck
            d=join(d,e((0,.010,.118),(.052,.052,.060)),.030)      # where the beak grows out
            d=cut(d,e((.090,.026,.100),(.044,.022,.052)),.018)      # the hollow of the eye
            d=join(d,path(q,[(.030,.036,.142),(.054,.048,.122),(.080,.056,.072),(.084,.048,.004)],[.010,.018,.022,.012]),.014)      # brows that give him his scowl
            return join(d,path(q,[(.052,.010,.125),(.080,.006,.080)],[.010,.014]),.018)*s.S['head']
        d=e((0,.030,.0),(.066,.066,.098));d=join(d,e((.030,.0,.045),(.040,.046,.070)),.03);d=join(d,cap(q,(0,-.09,-.035),(0,.0,-.01),.070,.062),.04);d=join(d,e((0,.012,.090),(.034,.036,.050)),.03)
        d=cut(d,e((.066,.030,.070),(.026,.017,.034)),.012);d=join(d,path(q,[(.020,.050,.105),(.042,.056,.078),(.058,.052,.030)],[.008,.013,.010]),.010);return d*s.S['head']
    def beak(s,p):
        q=fold(s.h_(p)).copy()
        if s.S['beak']=='hook':
            q[...,0]*=f4(1.42);d=path(q,[tuple(v) for v in curve([(0,.014,.100),(0,.026,.155),(0,.021,.202),(0,-.004,.239),(0,-.043,.254),(0,-.079,.246)],20)],list(np.interp(np.linspace(0,1,20),[0,.2,.42,.62,.8,1],[.048,.045,.039,.029,.017,.003])))
            d=join(d,path(q,[(.030,.006,.10),(.026,.002,.16),(.014,-.006,.21)],[.026,.022,.014]),.010);d=cut(d,ell(q,(.043,.027,.150),(.011,.0065,.011)),.004);d=cut(d,path(q,[(.052,.038,.132),(.044,.044,.150),(.0,.072,.150)],[.0035,.0045,.003]),.006)      # nostril, and the edge of the soft part
            return np.maximum(d,(-.016-q[...,1]-smooth(q[...,2],.17,.24)*.2)*.9)*s.S['head']
        q[...,0]*=f4(1.15);k=s.S.get('bill',.36);d=path(q,[(0,.018,.085),(0,.016,.10+k*.35),(0,-.006,.10+k*.8),(0,-.018,.10+k)],[.034,.026,.013,.003]);d=cut(d,path(q,[(.034,.026,.115),(.028,.022,.115+k*.3)],[.004,.003]),.004);return np.maximum(d,(-.002-.045*(q[...,2]-.09)-q[...,1])*.9)*s.S['head']
    def lower(s,p):
        q=fold(s.h_(p)).copy()
        if s.S['beak']=='hook':q[...,0]*=f4(1.35);d=path(q,[(0,-.020,.09),(0,-.031,.14),(0,-.030,.180),(0,-.024,.204)],[.033,.025,.017,.006]);return np.maximum(d,(q[...,1]+.0165)*.9)*s.S['head']
        k=s.S.get('bill',.36);q[...,0]*=f4(1.15);d=path(q,[(0,-.012,.08),(0,-.014,.10+k*.4),(0,-.021,.10+k*.96)],[.027,.018,.003]);return np.maximum(d,(q[...,1]+.0035+.045*(q[...,2]-.09))*.9)*s.S['head']
    def eye(s):return [s.H((m*.0650,.020,.102)) for m in (1,-1)],.0200*s.S['head'],(.86,.02,.50) if s.S['beak']=='hook' else (.96,.02,.25)
    def eyes(s):
        if s.S['beak']=='hook':return s.eye()
        return [s.H((m*.0455,.028,.068)) for m in (1,-1)],.0165*s.S['head'],(.95,.05,.30)
    def foot(s,p):      # the left one: a scaled shank, three toes before and one behind, thick, with pads
        g=s.S['leg'];k=g['toe'];a,f=np.array(g['ankle'],float),np.array(g['foot'],float);d=path(p,[a+(a-f)*.12,a,a*.5+f*.5,f+[0,.012,0]],[g['shank'][0]*1.02,g['shank'][0]*1.10,g['shank'][1],g['shank'][1]*1.10]);d=join(d,ell(p,f+[0,-.012*k,.008],(.042*k,.036*k,.046*k)),.02)
        if 'end' in g:e=np.array(g['end'],float);d=join(d,cap(p,e*1.25-a*.25,a,g['shank'][0]*1.12,g['shank'][0]*.98),.012);d=join(d,ell(p,a,(g['shank'][0]*1.42,g['shank'][0]*1.7,g['shank'][0]*1.5)),.012)      # the bare leg above the joint, and the joint
        for pts,r in s.toes():
            c=[tuple(v) for v in curve(pts,14)];t=np.linspace(0,1,14);d=join(d,path(p,c,list(r*(1.0-.30*t)*(1+.16*np.cos(t*3*2*np.pi)))),.012*k)
        return np.maximum(d,.002-p[...,1])
    def toes(s):
        g=s.S['leg'];k=g['toe'];f=np.array(g['foot'],float);o=[]
        for a,L in ((-27,.150),(4,.175),(36,.148),(176,.092)):
            a=np.radians(a);d=np.array([np.sin(a),0,np.cos(a)]);y=f[1];o.append(([f+[0,-.010*k,0],f+d*L*.38*k+[0,.034*k-y+.012*k,0],f+d*L*.74*k+[0,.026*k-y,0],f+d*L*k+[0,.024*k-y,0]],.0265*k*(1 if L>.1 else .92)))
        return o
    # ------------------------------------------------------------- what follows what
    def follow(s,V,F=None,rounds=10,keep=None,power=5):
        L=s.L;J=s.J;sg={};nm=[n for n in L if n!='rump']
        for i,n in enumerate(nm):sg[n]=(L[n][0],L[nm[i+1]][0] if i<len(nm)-1 else L[n][0]+[0,.03,.08],L[n][1])
        sg['hips']=(L['rump'][0],L['hips'][0]*.4+L['spine'][0]*.6,L['hips'][1]);g=s.S['leg']
        for q,m in SIDES:sg[f'leg_{q}_1']=(J[f'leg_{q}_1']*.75+J[f'leg_{q}_2']*.25,J[f'leg_{q}_2'],g['thigh'][1]);sg[f'leg_{q}_2']=(J[f'leg_{q}_2'],J[f'leg_{q}_3'],g['shin'][0]);sg[f'leg_{q}_3']=(J[f'leg_{q}_3'],J[f'leg_{q}_4'],g['shin'][1])
        N=[n for n in sg if keep is None or n in keep];D=np.zeros((len(V),len(N)))
        for i,n in enumerate(N):
            a,b,r=sg[n];t=np.clip((V-a)@(b-a)/((b-a)@(b-a)+1e-12),0,1);D[:,i]=np.maximum(np.linalg.norm(V-a-t[:,None]*(b-a),axis=1),.02)/r
            if n[:3]=='leg':D[:,i]+=np.clip(-V[:,0]*(1 if '_L_' in n else -1)+.02,0,1)*30
        w=1/D**power;w/=w.sum(1,keepdims=True)
        if F is not None:
            A,d=links(F,len(V))
            for _ in range(rounds):w=.4*w+.6*(A@w)/d
        W=np.zeros((len(V),len(s.B)))
        for i,n in enumerate(N):W[:,s.B.index(n)]=w[:,i]
        return W
    def footw(s,V,q='L'):
        J=s.J;W=np.zeros((len(V),len(s.B)));i=lambda n:s.B.index(n);f=J[f'leg_{q}_4'];k=s.S['leg']['toe'];lo=smooth(-V[:,1],-f[1]-.05,-f[1]+.005);W[:,i(f'leg_{q}_3')]=1-lo;fr=smooth(V[:,2]-f[2],.030*k,.075*k)*lo;bk=smooth(f[2]-V[:,2],.018*k,.045*k)*lo;W[:,i(f'toes_{q}')]=fr;W[:,i(f'hal_{q}')]=bk;W[:,i(f'leg_{q}_4')]=lo-fr-bk
        if 'end' in s.S['leg']:a=J[f'leg_{q}_3'];u=smooth(V[:,1],a[1]-.02,a[1]+.03);W*=(1-u)[:,None];W[:,i(f'leg_{q}_2')]+=u
        return W
def links(F,n):
    import scipy.sparse as sp;E=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);A=sp.coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),shape=(n,n)).tocsr();A=((A+A.T)>0).astype(float);return A,np.asarray(A.sum(1)).ravel()[:,None]+1e-9
# ------------------------------------------------------------------ the plan of a wing
def wingplan(w):
    k=w['scale'];S_=np.zeros(2);E,W,T=[np.array(w[q],float)*k for q in 'EWT'];D=lambda a:np.array([np.cos(np.radians(a)),np.sin(np.radians(a))]);Q=[]
    nP,nS,nT=len(w['L']),len(w['S']),len(w['Te']);out,mid=w.get('fan',(-6,-74))
    for i,L in enumerate(w['L']):t=i/(nP-1);Q.append(dict(root=T*(1-t)+(W*.93+T*.07)*t,ang=out+(mid-out)*t**.86,L=L*k,c=4-2*t,kind='P',i=i))      # tip first, inward
    for i,L in enumerate(w['S']):t=(i+.55)/nS;Q.append(dict(root=W*(1-t)+E*t,ang=mid-4+(-99-mid)*t,L=L*k,c=2-1.7*t,kind='S',i=i))
    for i,L in enumerate(w['Te']):t=(i+.7)/(nT+.4);Q.append(dict(root=E*(1-t)+S_*t,ang=-101-9*t,L=L*k,c=.3-.3*t,kind='T',i=i))
    c=np.array([q['c'] for q in Q])[::-1];g=lambda f:[np.interp(j,c,np.array([f(q) for q in Q])[::-1]) for j in range(FANS)]
    a,L=g(lambda q:q['ang']),g(lambda q:q['L']);r=[np.array(v) for v in ((E*.75+W*.25),W*.85+E*.15,W*.95+T*.05,(W+T)/2,T*.96+W*.04)]
    return dict(Q=Q,fans=[(r[j],D(a[j]),L[j]) for j in range(FANS)],angs=a,E=E,W=W,T=T,D=D)
def outline(kind,seed=0):      # places along a feather, and how wide it is there before and behind the quill (1 is full)
    r=np.random.default_rng(seed)
    if kind=='great':
        t0=np.array([0,.07,.18,.32,.47,.60,.72,.82,.90,.96,1.]);full=lambda t:np.interp(t,[0,.07,.18,.45,.72,.86,.95,1],[.20,.62,.86,1,.95,.76,.42,.05]);cuts=[]
        for side in (1,)*r.integers(1,3)+(0,)*r.integers(0,2):      # splits, where the vane has come apart
            x=r.uniform(.36,.86)
            if all(abs(x-c[1])>.07 for c in cuts):cuts.append((side,x,r.uniform(.40,.64)))
        t=np.sort(np.r_[[v for v in t0 if all(abs(v-c[1])>.034 for c in cuts)],[c[1]+o for c in cuts for o in (-.022,0,.013)]]);w=[full(t)*.70,full(t)]
        for side,x,d in cuts:w[side][np.argmin(np.abs(t-x))]*=d
        return t,w[0],w[1]
    if kind=='covert':t=np.array([0,.16,.36,.58,.77,.91,1.]);h=np.array([.40,.80,.98,1,.86,.52,.08]);return t,h*r.uniform(.84,.95),h
    t=np.array([0,.30,.58,.84,1.]);h=np.array([.62,1.,.90,.46,.03]);return t,h,h
class Blades:      # great feathers, gathered up and written out together
    def __init__(s):s.P=[];s.F=[];s.N=[];s.U=[];s.W=[];s.C=[];s.X=[];s.n=0
    def add(s,root,d,nor,L,w,kind,weight,col,cell=0,curl=.10,sweep=0.,roll=0.,th=.010,cup=.10,seed=0,both=True,cols=5,flip=1,place=None,wide=1.,cutoff=None,lead=1):
        """root, d, nor: where it grows, which way, which side is up. weight(t): rows of bone weights. col(t,x): colour. cutoff: broken off at that part of its length"""
        t,a,b=outline(kind,seed);d=n_(d);nor=n_(nor-d*(nor@d));lat=np.cross(nor,d)*flip
        if cutoff:t=np.minimum(t*1.,cutoff);k=np.r_[True,np.diff(t)>1e-6];t,a,b=t[k],a[k],b[k];a[-1]=max(a[-1],.55);b[-1]=max(b[-1],.62)
        if roll:c_,s_=np.cos(np.radians(roll)),np.sin(np.radians(roll));lat,nor=lat*c_+nor*s_*flip,nor*c_-lat*s_*flip
        c=root+L*(d*t[:,None]+lat*(sweep*t**2)[:,None]-nor*(curl*t**2)[:,None]);T=n_(np.gradient(c,t,axis=0));up=n_(nor-T*(T@nor)[:,None]);la=np.cross(up,T)*flip;xs=np.linspace(-1,1,cols);rows=len(t);P=[];Q=[];U=[];X=[]
        for i in range(rows):
            for x in xs:
                half=(a if x*lead<0 else b)[i];y=x*half*w*.5*wide;z=th*(1-x*x)*(1-.55*t[i])+(.35*th*(1-t[i]) if x==0 else 0);base=c[i]+la[i]*y-up[i]*cup*w*(x*half)**2;P.append(base+up[i]*z);Q.append(base-up[i]*z*.55);U.append(((cell+.5+.485*x*half)/4,.006+.988*t[i]));X.append((t[i],x))
        P,Q,U,X=map(np.array,(P,Q,U,X));m=cols;F=np.array([q for i in range(rows-1) for j in range(m-1) for q in ((i*m+j,i*m+m+j,i*m+j+1),(i*m+j+1,i*m+m+j,i*m+m+j+1))])
        N=normals(P,F);
        if (N@nor).sum()<0:F=F[:,::-1];N=-N
        Wt=np.repeat(weight(t),m,0);C=col(X[:,0],X[:,1]);
        for A,f,n in ((P,F,N),(Q,F[:,::-1],None))[:2 if both else 1]:
            s.P.append(A);s.F.append(f+s.n);s.N.append(normals(A,f) if n is None else n);s.U.append(U);s.W.append(Wt);s.C.append(C);s.X.append(np.c_[X,np.full(len(X),seed)]);s.n+=len(A)
    def put(s,FG,mat,uv=None):
        if s.n:P=np.vstack(s.P);FG.put(mat,P,np.vstack(s.F),np.vstack(s.U) if uv is None else uv(P),np.vstack(s.W),np.clip(np.vstack(s.C),0,1),np.vstack(s.N))
def fanw(bird,q,c,B):      # which fans carry a feather at c along the wing; past its middle it hangs from the bending joints
    lo=int(np.clip(np.floor(c),0,FANS-2));f=float(np.clip(c-lo,0,1))
    def w(t):
        W=np.zeros((len(t),len(B)));k=.85*smooth(np.asarray(t),.30,.80)
        for j,a in ((lo,1-f),(lo+1,f)):W[:,B.index(f'fan_{q}_{j+1}')]+=a*(1-k);W[:,B.index(f'flex_{q}_{j+1}')]+=a*k
        return W
    return w
def wing(bird,m,col,blades,under=None,keep=None,seed=0,th=.010,stiff=False,cell=(0,1),covers=(.46,.27)):
    """one wing. col(kind,c,i): a colour function of (t,x) for a great feather, covert or lesser one; blades: where they go (kind -> Blades); keep(Q)-> None to leave one out, 1 whole, or where it snaps"""
    q='L' if m>0 else 'R';w=bird.S['wing'];k=w['scale'];R=bird.wframe(m);at=np.array(w['at'])*[m,1,1.];pl=bird.lay;B=bird.B;r=np.random.default_rng(seed+(m<0)*50);n=R[:,2];V=lambda uv,z=0:at+R@np.array([uv[0],uv[1],z]);D=lambda a:R@np.array([np.cos(np.radians(a)),np.sin(np.radians(a)),0.])
    for j,Q in enumerate(pl['Q']):
        cut_=keep(Q) if keep else 1
        if cut_ is None:continue
        co=None if cut_>=1 else cut_;L=Q['L']*r.uniform(.97,1.03);ang=Q['ang']+r.normal()*1.0;out=Q['kind']=='P';wd=w['w']*k*(1. if out else 1.06);W=fanw(bird,q,Q['c'],B);sw=(-.06 if out else -.02)
        blades('great').add(V(Q['root'],-.004+.0018*j),D(ang),n,L,wd,'great',W,col('great',Q['c'],j),cell[0],curl=.10 if out else .15,sweep=sw,roll=-7,th=th*(1 if out else .9),seed=(seed*7+j)%9,flip=m,cutoff=co,lead=m*1 if False else 1)
        for s_,z in ((1,.012),(-1,-.012)):      # the row that covers the quills, above and below
            blades('covert').add(V(Q['root']+np.array([0,.010*k]),z*k**.5+.0012*j*s_),D(ang+r.normal()*2),n*s_,L*(covers[0] if not out else covers[0]*.86)*r.uniform(.94,1.05),wd*1.10,'covert',W,col('covert',Q['c'],j),cell[1],curl=.06*s_+.04,sweep=sw*s_,roll=-8,th=th*.7,seed=j%5+10,flip=m*s_,both=False,cutoff=min(1,co/covers[0]) if co and co<covers[0] else None)
    E,Wr,T=pl['E'],pl['W'],pl['T'];arm=[np.zeros(2),E,Wr,T]      # and a shorter row over that, spaced along the bones
    for a,(p0,p1,c0,c1,nn) in enumerate(((np.zeros(2),E,0,.3,4),(E,Wr,.3,2,7),(Wr,T,2,4,7))):
        for i in range(nn):
            t=(i+.5)/nn;c=c0+(c1-c0)*t;an=np.interp(c,range(FANS),pl['angs']);p=p0*(1-t)+p1*t;Qf=dict(kind='STP'[a] if False else ('T','S','P')[a],c=c,i=i,root=p,L=0)
            if keep and keep(Qf) is None:continue
            L=np.interp(c,[0,.3,2,4],[.32,.36,.40,.42])*k*covers[1]*1.55
            for s_,z in ((1,.024),(-1,-.022)):blades('covert').add(V(p+np.array([0,.018*k]),z*k**.5+.001*i*s_),D(an*.96+r.normal()*3),n*s_,L*r.uniform(.92,1.08),w['w']*k*.92,'covert',fanw(bird,q,c,B),col('lesser',c,i),cell[1],curl=.10*s_+.02,roll=-6,th=th*.6,seed=i%5+20,flip=m*s_,both=False)
    return V
def armsolid(bird,m=1):      # the flesh of the wing, to carve and to lay small feathers on (left; mirror it)
    w=bird.S['wing'];k=w['scale'];R=bird.wframe(1);at=np.array(w['at'],float);pl=bird.lay;g=k**.75*w.get('arm',.66);P=[tuple(at+R@np.array([*c,0.])) for c in (np.array([-.03,-.02]),np.zeros(2),pl['E']*.5+[0,.006],pl['E'],pl['E']*.5+pl['W']*.5+[0,.012],pl['W'],pl['W']*.45+pl['T']*.55,pl['T'])];g0=k**.6*w.get('root',1.);rr=[.080*g0,.084*g0,.070*g0*.6+.062*g*.4,.056*g,.048*g,.044*g,.030*g,.014*g]
    def f(p):return path(p,P,rr)
    a=np.array(P);return f,a.min(0)-.12*g,a.max(0)+.12*g
def armw(bird,V,q='L'):
    J=bird.J;B=bird.B;W=np.zeros((len(V),len(B)));n=[f'wing_{q}_{i}' for i in (1,2,3)];pt=[J[n[0]],J[n[1]],J[n[2]],J[f'fan_{q}_5']];D=[]
    for i in range(3):a,b=pt[i],pt[i+1];t=np.clip((V-a)@(b-a)/((b-a)@(b-a)),0,1);D.append(np.linalg.norm(V-a-t[:,None]*(b-a),axis=1)+.012)
    w=1/np.array(D).T**4;w/=w.sum(1,keepdims=True);c=.55*smooth(-np.linalg.norm(V-pt[0],axis=1),-.13,-.02);W[:,B.index('chest')]=c
    for i in range(3):W[:,B.index(n[i])]=w[:,i]*(1-c)
    return W
def tail(bird,col,B_,layers=2,th=.010,seed=3,cell=(0,1)):
    t=bird.S['tail'];d=bird.td;B=bird.B;at=np.array(t['at'],float);n=n_(np.cross(d,[1.,0,0]));n=n if n[1]>0 else -n;sd=np.array([1.,0,0]);N=t['n'];r=np.random.default_rng(seed);k=t['w']/.135
    def W(x,flat=1):
        def f(q):
            W=np.zeros((len(q),len(B)));h=.8*smooth(np.asarray(q),.28,.75)*flat;s=abs(x);W[:,B.index('tail_1')]=(1-s)*(1-h);W[:,B.index('tail_2')]=h*(1-.5*s);W[:,B.index('tail_L' if x>0 else 'tail_R')]=s*(1-h)+h*.5*s;return W
        return f
    for i in range(N):
        x=(i-(N-1)/2)/((N-1)/2);a=np.radians(x*t['fan']);dd=n_(d*np.cos(a)+sd*np.sin(a));B_('great').add(at+sd*x*.050*k+n*(.012-.010*abs(x))+d*.02,dd,n,t['L']*(1-.10*x*x)*r.uniform(.97,1.02),t['w'],'great',W(x),col('great',x,i),cell[0],curl=.05,roll=0,th=th,seed=i%9,flip=1 if x>=0 else -1,sweep=.02)
    for l in range(layers):
        for s_ in (1,-1):
            M=[7,6][l];LL=t['L']*[.44,.28][l]
            for i in range(M):x=(i-(M-1)/2)/((M-1)/2);a=np.radians(x*t['fan']*1.15);dd=n_(d*np.cos(a)+sd*np.sin(a));B_('covert').add(at+sd*x*.060*k+n*s_*(.022+.012*l)-d*.03*l,dd,n*s_,LL*r.uniform(.93,1.07),t['w']*.95,'covert',W(x*.8,.5),col('covert',x,i),cell[1],curl=.05*s_,th=th*.6,seed=i%5+10,flip=s_,both=False)
# ------------------------------------------------------------------ small feathers, laid down the skin like tiles
def sow(V,F,size,gap,seed=0,over=9):      # points spread as far apart as the feathers there are long
    r=np.random.default_rng(seed);a=V[F];A=np.linalg.norm(np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]),axis=1)/2;s=size[F].min(1);ok=s>.004;rate=np.where(ok,A/np.maximum(s*gap,.004)**2,0);n=int(rate.sum()*over);f=r.choice(len(F),n,p=rate/rate.sum());u=r.random((n,2));u=np.where(u.sum(1,keepdims=True)>1,1-u,u);b=np.c_[1-u.sum(1),u];p=np.einsum('ij,ijk->ik',b,V[F[f]]);g=(b*size[F[f]]).sum(1)*gap;T=cKDTree(p);dead=np.zeros(n,bool);out=[]
    for i in range(n):
        if not dead[i]:out.append(i);dead[T.query_ball_point(p[i],g[i])]=True
    return p[out],f[out],b[out]
def coat(V,F,W,N,size,flow,col,gap=.50,ratio=.66,tilt=.13,lift=.004,cell=2,seed=0,cols=3,puff=.10):
    """size (one a corner, metres, 0 for bare), flow (one a corner): which way they lie. col(p,t): colours at the root points for rows t. Gives what Figure.put wants"""
    p,f,b=sow(V,F,size,gap,seed);r=np.random.default_rng(seed+1);mix=lambda A:np.einsum('ij,ij...->i...',b,A[F[f]]);nn=n_(mix(N));L=mix(size)*r.uniform(.88,1.14,len(p));d=mix(flow)+r.normal(size=(len(p),3))*.10;d=n_(d-nn*(d*nn).sum(1,keepdims=True));T=cKDTree(V);t,h,_=outline('small');xs=np.linspace(-1,1,cols)
    def near(q):dd,i=T.query(q,k=3);w=1/(dd+1e-4)**2;w/=w.sum(1,keepdims=True);m=n_((N[i]*w[...,None]).sum(1));v=(V[i]*w[...,None]).sum(1);return m,q-m*((q-v)*m).sum(1,keepdims=True),i[:,0]
    P=[];O=[];U=[];C=[];X=[];q=p-d*(L*.10)[:,None];step=np.diff(np.r_[0,t]);jit=r.uniform(.85,1.15,len(p))
    for i in range(len(t)):
        q=q+d*(L*step[i])[:,None];m,q,_=near(q);d=n_(d-m*(d*m).sum(1,keepdims=True));la=np.cross(m,d);w=L*ratio*h[i]*.5;H=(lift+L*tilt*t[i]+puff*L*np.sin(np.pi*min(1,t[i]*.9))*.5)*jit
        for x in xs:e=q+la*(x*w)[:,None];m2,e,_=near(e);P.append(e+m2*(H*(1-.42*x*x))[:,None]);O.append(n_(m2+la*(x*.30)+d*(.35*(t[i]-.35))));U.append(np.tile([(cell+.5+.48*x*h[i])/4,.22+.77*t[i]],(len(p),1)));C.append(col(p,np.full(len(p),t[i]))*jit[:,None]**.6)
    P,O,U,C=[np.array(a).transpose(1,0,2).reshape(-1,a[0].shape[1]) for a in (P,O,U,C)];M=len(t)*cols;c=cols;ff=np.array([z for i in range(len(t)-1) for j in range(c-1) for z in ((i*c+j,i*c+j+1,i*c+c+j),(i*c+j+1,i*c+c+j+1,i*c+c+j))]);G=(ff[None]+np.arange(len(p))[:,None,None]*M).reshape(-1,3)
    if (np.cross(P[G[:,1]]-P[G[:,0]],P[G[:,2]]-P[G[:,0]])*O[G[:,0]]).sum()<0:G=G[:,::-1]
    w0=mix(W);wt=np.repeat(w0,M,0)*.55+W[T.query(P)[1]]*.45;return dict(P=P,F=G,UV=U,W=wt,C=np.clip(C,0,1),N=O)
# ------------------------------------------------------------------ pictures
def feathersheet(file,n=1024,seed=3,worn=0.):
    """four feathers side by side, quill at the top: great, covert, breast, plume. Near white, so the corner colours tint them"""
    r=np.random.default_rng(seed);w=n//4;C=np.zeros((n,n,3));H=np.zeros((n,n));y,x=np.mgrid[0:n,0:w];v=(y+.5)/n;u=(x+.5)/w*2-1;au=np.abs(u)
    for c in range(4):
        rows,slope=[(150,.20),(62,.34),(34,.46),(120,.16)][c];ph=v*rows-au*slope*rows*.5;side=(u>0)*137;k=np.floor(ph).astype(int)+side;fx=ph-np.floor(ph);tone=r.normal(size=1200);barb=.5+.5*np.cos((fx-.5)*2*np.pi);clump=nd.gaussian_filter1d(tone,2.2);clump/=clump.std()
        split=np.zeros_like(u)
        for _ in range((9,5,3,7)[c]):
            q,sd,dp=r.uniform(.22,.95),r.choice([-1,1]),r.uniform(.35,.8);dv=(v-au*slope*.5+.1*0)-(q-slope*.5*.7);split=np.maximum(split,np.exp(-(dv/(.0035+.010*np.clip(au-dp+.2,0,1)))**2)*(np.sign(u)==sd)*smooth(au,dp*.45,dp))
        shaft=np.exp(-(u/(.050*(1.1-.8*v)))**2);by=np.exp(-((au-.095)/.05)**2);edge=smooth(au,.72,1.);tip=smooth(v,.80,1.)
        g=.80+.075*barb*(c!=2)+.045*tone[np.clip(k+300,0,1199)]*.6+.050*clump[np.clip(k+300,0,1199)]-.40*split-.10*by+.10*shaft+.07*edge+.05*tip-.26*smooth(-v,-.20,0)+.05*(u>0)
        h=.40*barb+.30*clump[np.clip(k+300,0,1199)]*.35-1.6*split+2.6*shaft-1.2*au**2
        if c==2:fr=np.sin(np.arctan2(u*.8,v+.15)*46+3*np.sin(v*7))*.5+.5;g=g+.10*(fr-.5)*smooth(v,.2,.8);h=h+.9*fr
        C[:,c*w:(c+1)*w]=g[...,None]*np.array([1,.985,.96]);H[:,c*w:(c+1)*w]=h
    z=nd.gaussian_filter(H,.9);gx,gy=np.gradient(z,axis=1)*2.4,np.gradient(z,axis=0)*2.4;q=1/np.sqrt(1+gx**2+gy**2);save(np.clip(C,0,1),file+'-c.png');save(np.stack([-gx*q*.5+.5,gy*q*.5+.5,q*.5+.5],-1),file+'-n.png')
def shingle(p,Q,D,M,L,ratio=.50,k=12):
    """drawn feathers: for skin points p and feathers growing at Q, lying along D on normals M, long L: height 0..1, how near an edge, a number for each feather"""
    T=cKDTree(Q);H=np.zeros(len(p));E=np.ones(len(p));I=np.zeros(len(p));ids=np.modf(np.abs(np.sin(np.arange(len(Q))*12.9898)*43758.5))[0]
    for a in range(0,len(p),200000):
        z=p[a:a+200000];i=T.query(z,k=k)[1];o=z[:,None]-Q[i];l=L[i];t=(o*D[i]).sum(-1)/l+.12;x=(o*np.cross(M[i],D[i])).sum(-1)/(l*ratio*.5);half=np.clip(1-np.clip((t-.42)/.58,0,1)**1.9,0,1)**.8*np.interp(t,[0,.3],[.7,1]);ins=np.where((t>0)&(t<1),half-np.abs(x),-1);on=ins>0;pr=np.where(on,t,-9);j=pr.argmax(1);r=np.arange(len(z));got=on.any(1);tt=t[r,j];ed=ins[r,j]
        H[a:a+200000]=np.where(got,(.35+.65*tt)*np.sqrt(np.clip(ed*2.2,0,1))*(1-.18*np.exp(-(x[r,j]/.10)**2)),0);E[a:a+200000]=np.where(got,np.clip(ed,0,1),0);I[a:a+200000]=ids[i[r,j]]
    return H,E,I
def skin(FG,parts,name,n,size,bumps,paint,q=88):
    """parts: (corners, faces, weights, which part). paint(p,normal,bend,part) gives colour, height in metres, rough, metal"""
    V=np.vstack([a[0] for a in parts]);o=np.r_[0,np.cumsum([len(a[0]) for a in parts])];F=np.vstack([a[1]+k for a,k in zip(parts,o)]);W=np.vstack([a[2] for a in parts]);G=np.concatenate([np.full(len(a[0]),a[3],float) for a in parts]);N=normals(V,F);A,d=links(F,len(V));bend=-((A@V/d-V)*N).sum(1)
    for _ in range(3):bend=.5*bend+.5*(A@bend)/d[:,0]
    bend/=np.std(bend)+1e-9;m,i,uv=unwrap(V,F,n);Q,ok=spread(raster(uv,i,np.c_[V[m],N[m],bend[m],G[m]].astype('f4'),n));ok=nd.binary_dilation(ok,iterations=6);X=Q[...,:3];k=ok.ravel();c=np.full((n*n,3),.5);h=np.zeros(n*n);ro=np.full(n*n,.7);me=np.zeros(n*n);Z=Q.reshape(-1,8)[k].astype(float);c[k],h[k],ro[k],me[k]=paint(Z[:,:3],n_(Z[:,3:6]),np.clip(Z[:,6],-3,3),np.round(Z[:,7]))
    t=FG.tag+'-'+name;save(np.clip(c,0,1).reshape(n,n,3),t+'-c.png');save(height_normal(h.reshape(n,n),X,1.1),t+'-n.png');save(np.stack([np.ones(n*n),np.clip(ro,.1,1),me],-1).reshape(n,n,3),t+'-s.png',max(256,size//3));FG.tex[name]=dict(c=t+'-c.png',n=t+'-n.png',s=t+'-s.png',size=size,bumps=bumps,shine=256,q=q);FG.put('silk|'+name,V[m],i,uv,W[m],np.ones(3),N[m]);return V[m],i,uv
def eyepaint(FG,iris,dark=G_(20,14,10),slit=.36,glow=None,seed=1):
    n=256;g=np.stack(np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n)),-1);r=np.hypot(g[...,0],g[...,1]);an=np.arctan2(g[...,1],g[...,0]);fib=np.interp(an%6.283,np.linspace(0,6.283,200),np.random.default_rng(seed).random(200));ir=iris*(.62+.55*fib[...,None])*(1.15-.45*smooth(r,.2,.8))[...,None];k=smooth(r,.80,.94)[...,None];e=ir*(1-k)+dark*k;pu=smooth(r,slit-.04,slit+.03)[...,None];e=e*(pu*.97+.03);gl=np.exp(-(((g[...,0]+.24)/.13)**2+((g[...,1]+.32)/.13)**2)**2)[...,None];save(np.clip(e*(1-gl)+gl,0,1),FG.tag+'-eye-c.png');FG.tex['eye']=dict(c=FG.tag+'-eye-c.png',rough=.08,metal=0,size=128)
    if glow:FG.tex['eye'].update(e=FG.tag+'-eye-c.png')
def eyeballs(FG,bird):
    C,r,look=bird.eyes()
    for m,c in zip((1,-1),C):
        b,bq=boss(r,260,1.);out=n_(np.array(look)*[m,1,1]);s1=n_(np.cross([0,1.,0],out));u1=np.cross(out,s1);b=b[:,0:1]*s1+b[:,1:2]*u1+b[:,2:3]*out;uv=np.c_[b@s1,-(b@u1)]/(r*1.45)*.5+.5;uv[(b@out)<0]=(.99,.5);FG.put('silk|eye',b+c,orient(b,bq),uv,'head')
def brows(FG,bird,mat,tone,up=0.):      # the ridge over an eagle's eye: it is what makes him scowl
    if bird.S['beak']!='hook':return
    C=curve([(.024,.028+up,.152),(.050,.039+up,.136),(.078,.046+up,.100),(.091,.042+up,.050),(.088,.030+up,.0)],15);r=np.interp(np.linspace(0,1,15),[0,.25,.6,1],[.007,.0165,.0165,.004])*bird.S['head']
    for m in (1,-1):P,F,U,N=tube(bird.H(C),r,9,None,.62,u0=np.array([1.,0,.3]));FG.put(mat,P*[m,1,1],F if m>0 else F[:,::-1],np.c_[U[:,0]*.10+.56,.35+.5*U[:,1]],'head',tone,N*[m,1,1])
def claws(FG,bird,mat,tone,long=1.):
    g=bird.S['leg'];k=g['toe']
    for q,m in SIDES:
        for i,(pts,r) in enumerate(bird.toes()):
            e=np.array(pts[-1]);d=n_((e-np.array(pts[-2]))*[1,0,1]);t=np.linspace(0,1,9);L=.082*k*long*(1 if i<3 else 1.15);C=e+d*(L*np.sin(t*1.25)*.86-.012*k)[:,None]+np.array([0,1.,0])*(.024*k*np.sin(t*2.5)-.040*k*t**1.8)[:,None];C[:,1]=np.maximum(C[:,1],.004);P,F,U,N=tube(C,r*.82*(1-t)**.72+.0006,8,None,1.1);z=np.array([m,1,1.]);FG.put(mat,P*z,F if m>0 else F[:,::-1],U,f'hal_{q}' if i==3 else f'toes_{q}',tone,N*z)
def save_bones(FG,bird,**k):json.dump(dict(order=bird.B,up=bird.UP,**k),open(FG.tag+'-bones.json','w'))
def mirror(V,F,N=None):return V*[-1,1,1],F[:,::-1],None if N is None else N*[-1,1,1]
def swapw(bird,W):      # weights of a left-hand part for its mirror
    k=[bird.B.index(n.replace('_L','_R',1)) if '_L' in n else bird.B.index(n.replace('_R','_L',1)) if '_R' in n else i for i,n in enumerate(bird.B)];return W[:,k]
# ------------------------------------------------------------------ the whole carved bird at once, for a bird that wants nothing unusual
def flow_body(p):x,y,z=p[:,0],p[:,1],p[:,2];d=np.stack([x*.35,np.full(len(p),-1.),-.10-.55*smooth(-z,-.02,.14)],1);l=smooth(-y,-.62,-.48)[:,None];return d*(1-l)+np.array([0,-1.,-.12])*l
def dress(FG,bird,body,head,foot,claw=G_(40,32,28),iris=G_(190,120,40),glow=False,sizes=(1024,640,448),necks=('neck_2','head'),faces=(11000,6500),lapse=(.055,.066,.074,.092),clawr=.3,eyes=True,feet=True,tall=None):
    """carve, paint and hang the plain parts. body(p,H,I,bend), head(q,p,H,I,bend,beak), foot(p,front,groove,bend): each gives colour, height, rough, metal. Gives the body: corners, faces, weights, normals"""
    J=bird.J;S=bird.S;h=bird.L['head'][0];y1=h[1]+.16;bv,bf=mesh(bird.body,(-.50,.10,-.60),(.50,y1,max(.56,h[2]+.2)),.010,faces[0]);long=.58 if S['beak']=='hook' else (.12+S.get('bill',.36))*S['head']+.06
    hv,hf=mesh(bird.headsolid,(-.24,h[1]-.24,h[2]-.27),(.24,h[1]+.26,h[2]+.31),.0055,faces[1]);bk=mesh(bird.beak,(-.12,h[1]-.20,h[2]+.05),(.12,h[1]+.14,h[2]+long),.0038,2600);lo=mesh(bird.lower,(-.10,h[1]-.16,h[2]+.05),(.10,h[1]+.05,h[2]+long),.0045,700);fv,ff=mesh(bird.foot,(.0,-.01,-.22),(.42,tall or .36+max(0,S['leg']['ankle'][1]-.265),.34),.0052,4200) if feet else (None,None)
    bw=bird.follow(bv,bf);hw=bird.follow(hv,hf,4,list(necks));hN=normals(hv,hf);bN=normals(bv,bf);k=smooth(((hv-J['head'])@[0,1,.6])/S['head'],-.10,.0)[:,None];hw=hw*(1-k)+FG.bone('head',len(hv))*k
    def seeds(V,F,N,size,fl):p,f,b=sow(V,F,size,.46,5,7);n=n_(np.einsum('ij,ijk->ik',b,N[F[f]]));d=fl(p);d=n_(d-n*(d*n).sum(1,keepdims=True));return p,d,n,np.einsum('ij,ij->i',b,size[F[f]])
    hf_=lambda p:(lambda q:np.stack([q[:,0]*2.2,.25-1.1*smooth(-q[:,2],-.10,.06),-1+.6*smooth(-q[:,2],-.02,.10)],1))((p-J['head'])/S['head'])
    SH=seeds(hv,hf,hN,np.interp((hv[:,2]-J['head'][2])/S['head'],[-.12,.0,.09,.13],[.080,.060,.040,.028])*(1 if S['beak']=='hook' else .8),hf_);SB=seeds(bv,bf,bN,np.interp(bv[:,1],[.25,.5,.9,1.3],lapse),flow_body);f0=np.array(S['leg']['foot'])
    skin(FG,[(bv,bf,bw,0)],'body',1024,sizes[0],448,lambda p,n,b,g:body(p,*(lambda r:(r[0],r[2]))(shingle(p,*SB)),b))
    skin(FG,[(hv,hf,hw,0),(*bk,FG.bone('head',len(bk[0])),1),(*lo,FG.bone('jaw',len(lo[0])),2)],'head',1024,sizes[1],448,lambda p,n,b,g:head((p-J['head'])/S['head'],p,*(lambda r:(r[0],r[2]))(shingle(p,*SH)),b,g>0))
    def pf(p,n,b,g):r=np.hypot(p[:,0]-f0[0],p[:,2]-f0[2]);sh=p[:,1]>.095;s=np.where(sh,p[:,1]/.021,r/.0185);fr=np.abs(s%1-.5)*2;front=np.where(sh,smooth(n[:,2],-.2,.3),smooth(n[:,1],.0,.45));return foot(p,front,fr,b)
    if feet:
        V_,F_,U_=skin(FG,[(fv,ff,bird.footw(fv),0)],'leg',1024,sizes[2],384,pf);W_=FG.p['silk|leg'][0][4];mv,mf,_=mirror(V_,F_);FG.put('silk|leg',mv,mf,U_,swapw(bird,W_))
        save(np.full((8,8,3),.9),FG.tag+'-claw-c.png');FG.tex['claw']=dict(c=FG.tag+'-claw-c.png',rough=clawr,metal=0,size=8);claws(FG,bird,'hide|claw',claw)
    if eyes:eyepaint(FG,iris,glow=glow);eyeballs(FG,bird)
    return bv,bf,bw,bN
def lick(C,w,flat=.30,sides=6):      # a tongue of flame, or any long soft plume: thick near the root, whipped to nothing at the end. Gives corners, faces, uv, normals and how far along
    C=np.asarray(C,float);t=np.linspace(0,1,len(C));r=w*np.interp(t,[0,.12,.35,.7,1],[.55,.9,1,.62,.02])*(1+.10*np.sin(t*17));P,F,U,N=tube(C,r,sides,None,flat);return P,F,U,N
def sway(root,d,side,L,amp,turns=1.,n=11,up=(0,0,0),ph=0.):      # an S from the root
    t=np.linspace(0,1,n);return np.asarray(root)+np.asarray(d)*(L*t)[:,None]+np.asarray(side)*(amp*(np.sin(t*tau_*turns+ph)-np.sin(ph))*t**.7)[:,None]+np.asarray(up,float)*(L*t**2)[:,None]
tau_=2*np.pi
def armcoat(FG,bird,m,color,size=.09,mat='hide|feather',under=G_(120,90,60),seed=7):      # the leading edge of a wing
    f,lo,hi=armsolid(bird);v,F=mesh(f,lo,hi,.0085,2000);W=armw(bird,v)
    if m<0:v,F,_=mirror(v,F);W=swapw(bird,W)
    N=normals(v,F);R=bird.wframe(m);at=bird.J['wing_L_1']*[m,1,1.];k=bird.S['wing']['scale'];q=(v-at)@R/k;e=np.radians(np.interp(q[:,0],[0,.27,.5,.8,1.],[-100,-96,-78,-40,-10]));d=np.cos(e)[:,None]*R[:,0]+np.sin(e)[:,None]*R[:,1];sz=np.interp(q[:,0],[-.05,.5,.8],[1.05,.9,.55])*size*k**.8
    FG.put(mat,v,F,np.full((len(v),2),(.12,.5)),W,under);FG.put(mat,**coat(v,F,W,N,sz,d,color,gap=.44,ratio=.72,tilt=.065,puff=.05,seed=seed+(m<0)))

def footing(FG,rest=()):
    """Agora stands a figure by the middle of its box. Two specks, too small to see, put that middle over his feet. Prints how the box will be fitted. rest: parts that must not count can't be left out, so keep them inside"""
    lo=np.min([q[0].min(0) for L in FG.p.values() for q in L],0);hi=np.max([q[0].max(0) for L in FG.p.values() for q in L],0);x=max(-lo[0],hi[0]);z=max(-lo[2],hi[2]);e=.0006
    for s_ in (1,-1):c=np.array([s_*x,max(lo[1],0)+.3,s_*z]);FG.put(next(k for k in FG.p if k.startswith('hide')),c+np.array([[0,0,0],[-s_*e,0,0],[0,e,0]]),[(0,1,2)],np.full((3,2),.5),'root',(0,0,0))
    fit=max(hi[1]-lo[1],max(2*x,2*z)*1.15/1.7);print('fit %.3f  low %.3f'%(fit,lo[1]),'a size of 1 makes a metre of him %.3f'%(1.15/fit))

# ------------------------------------------------------------------ feathers that really stand off him: the outline is ragged, the legs come out from under the breast, and the wings grow out of the back
def tips(p,n,d,L,W,col,ratio=.60,tilt=.22,bend=.20,cell=2,seed=0,lift=.004,shade=.82):
    """thick pointed ends of feathers, one at each skin point p (normal n, lying along d, L long, bones W). col(p): their colours. Gives what Figure.put wants"""
    r=np.random.default_rng(seed);k=len(p);d=n_(d+r.normal(size=(k,3))*.10);d=n_(d-n*(d*n).sum(1,keepdims=True));la=np.cross(n,d);L=L*r.uniform(.86,1.16,k);L_=L[:,None];C0=col(p)*r.uniform(.82,1.14,(k,1));P=[];O=[];U=[];C=[]
    for t,h in ((0,.62),(.36,1.),(.72,.74),(1.,.03)):
        for x in (-1,0,1):
            P.append(p+d*L_*(t-.12)+la*(x*h*ratio*.5*L_)+n*(lift+L_*(tilt*t-bend*t*t*.6+(.085*(1-t) if x==0 else -.03*h))));O.append(n_(n+la*(x*.42)+d*(.30*(t-.3))));U.append(np.tile([(cell+.5+.47*x*h)/4,.24+.75*t],(k,1)));C.append(C0*(shade+.36*t))
    S=lambda A:np.array(A).transpose(1,0,2).reshape(k*12,-1);f=np.array([z for i in range(3) for j in (0,1) for z in ((i*3+j,i*3+j+1,i*3+3+j),(i*3+j+1,i*3+4+j,i*3+3+j))]);P,O=S(P),S(O);G=(f[None]+np.arange(k)[:,None,None]*12).reshape(-1,3)
    if (np.cross(P[G[:,1]]-P[G[:,0]],P[G[:,2]]-P[G[:,0]])*O[G[:,0]]).sum()<0:G=G[:,::-1]
    return dict(P=P,F=G,UV=S(U),W=np.repeat(W,12,0),C=np.clip(S(C),0,1),N=O)
def plumage(FG,bird,part,col,mat='hide|feather',shoulder=None,smat=None,gap=.70,shade=.82,size=1.,seed=5,skirt=1.,cover=1.,flow=flow_body,sizes=None):
    """part: what dress() gives. col(p): the colour of a feather that grows at p. shoulder(p): the same for the feathers over the root of each wing, or None for no wings to cover"""
    V,F,W,N=part;S=bird.S;J=bird.J;g=S['leg'];y=V[:,1];top=g['hip'][1];knee=g['knee'][1];hem=g['end'][1] if 'end' in g else g['ankle'][1]*(1-g.get('hem',.14))+g['foot'][1]*g.get('hem',.14);hd=J['head'][1]
    s=np.interp(y,[hem+.03,knee,top-.05,top+.15,hd-.22,hd-.06],[.075,.105,.125,.125,.105,.080])*size if sizes is None else sizes(V);s[(y<hem+.035)|(y>hd-.045)]=0;s[np.linalg.norm(V-(J['tail_1']+[0,-.03,-.04]),axis=1)<.030]=0
    def lay(size_,gp,sd,**k):p,f,b=sow(V,F,size_,gp,sd,7);m=lambda A:np.einsum('ij,ijk->ik',b,A[F[f]]);n=n_(m(N));w=m(W);return tips(p,n,flow(p),np.einsum('ij,ij->i',b,size_[F[f]]),w,col,seed=sd,shade=shade,**k)
    FG.put(mat,**lay(s,gap,seed))
    if skirt:      # one sheet from the breast falls over the tops of his legs, longest in front; and a fringe where each thigh ends
        x=np.abs(V[:,0]);band=np.exp(-((y-(top-.075))/.075)**4)*(N[:,1]<.35);k=np.where(band>.35,(.165+.045*smooth(V[:,2],-.10,.16))*skirt,0);k[s==0]=0;c=lay(k,.40,seed+1,tilt=.20,bend=.10,ratio=.52,lift=.012)
        w=c['W'];leg=[bird.B.index(f'leg_{q}_{i}') for q in 'LR' for i in (1,2)];h=[bird.B.index(n) for n in ('hips','spine')];a=w[:,leg].sum(1);w[:,leg]*=.45;w[:,h[0]]+=.55*a;FG.put(mat,**c)
        k=np.where((y>hem+.02)&(y<hem+.095),.105*skirt,0);FG.put(mat,**lay(k,.44,seed+2,tilt=.24,bend=.05,ratio=.55,lift=.004))
    if shoulder:
        T=cKDTree(V);ww=S['wing'];sc=ww['scale'];E=bird.lay['E'];r=np.random.default_rng(seed);ch=bird.B.index('chest')
        for q,m in SIDES:
            R=bird.wframe(m);at=J['wing_L_1']*[m,1,1.];up0=R[:,2] if R[2,2]<0 else -R[:,2];B_=Blades();w1=bird.B.index(f'wing_{q}_1');D=R@np.array([np.cos(np.radians(-99)),np.sin(np.radians(-99)),0.])
            for row in (-1,0,1,2,9):      # the first laps up the nape; the last lies on the front of the wing
                M=7-max(0,row) if row<9 else 5;up=up0*(1 if row<9 else -1)
                for i in range(M):
                    u=(i+.5*(row%2))/(M-.5) if row<9 else .42+.62*i/4
                    if row<0 and u>.55:continue
                    a=np.array([m*.030,at[1]+.035,at[2]-.02]);b=at+R@np.array([*(E*.98),0.]);c=a*(1-u)+b*u;back=np.array([m*.10,-.50,-.86]);d=n_(back*(1-smooth(u,.1,.8))+D*smooth(u,.1,.8));c=c+d*(.085*(row if row<9 else .2)-.03)*sc**.5
                    j=T.query(c+[0,.05,-.10])[1];on=1-smooth(u,.22,.50) if row<9 else 0.;p=(V[j]*on+(c+up*.055*sc**.5)*(1-on));nn=n_(N[j]*on+up*(1-on));g_=.10+.72*smooth(u,.1,.8)
                    def wt(t,g_=g_,ch=ch,w1=w1):W=np.zeros((len(t),len(bird.B)));W[:,ch]=1-g_;W[:,w1]=g_;return W
                    co=shoulder(p[None],u)[0];jt=r.uniform(.88,1.08);B_.add(p+nn*(.020-.004*row),d,nn,(.23-.015*(row%9))*cover*sc**.35*(size**.5)*r.uniform(.92,1.08),.125*sc**.35,'covert',wt,lambda t,x,co=co,jt=jt:co*((.68+.38*smooth(t,0,.8))*jt)[:,None],1,curl=.10,roll=-6*m,th=.010,seed=i+(row+1)*3,flip=m,both=True,cols=3)
            B_.put(FG,smat or mat)
