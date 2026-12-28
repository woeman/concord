# Illuyanka, the serpent who beat the storm god (Hittites): python illuyanka.py STAR      (QUICK=1 leaves out the soft shading; KEEP=1 keeps the carved head)
import bpy,sys,os,time,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from serpent import *
from gear import *
from scipy.spatial import ConvexHull
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True)
N1,N2,N3=Noise(3),Noise(11),Noise(23)
# ------------------------------------------------------------------ the line he lies along
#          ring  thick neck  times round  neck's height
SHAPE={1:(.52,.185,.190,1.20,1.16),2:(.56,.232,.250,2.12,1.44),3:(.68,.292,.315,2.42,1.84)}
RG,TH,NK,LOOPS,TALL=SHAPE[STAR];HS={1:1.00,2:1.20,3:1.46}[STAR]      # and how large his head is
def coilpts(v=None):      # one line wound round and round: the tail outside, one coil on the ground, each next one lying in the lap of the last, and the neck rising from the middle
    g=lambda k,i=0:float(v[k][i]) if v is not None else 0.
    end=-1.5*np.pi;a=np.linspace(end+2*np.pi*LOOPS,end,int(60*LOOPS)+30);u=(a[0]-a)/(2*np.pi);left=(a-end)/(2*np.pi)
    R=RG*(1+.10*g('loose'))-TH*(.46 if STAR>1 else .20)*np.maximum(0,u-.45);ins={1:.50,2:.40,3:.40}[STAR];R=.13*RG+(R-.13*RG)*smooth(left,-.02,ins);R=R+RG*.42*(1-smooth(u,.0,.36))+RG*.16*(1-smooth(u,.2,.62))
    up=sum(smooth(u,k-.06,k+.44) for k in range(1,int(LOOPS+.2)))*(STAR>1);y=TH*.98+TH*1.50*up*(1-.16*g('flat'));f=np.clip(u/LOOPS,0,1);y=y-TH*.98*(1-np.interp(f*LOOPS,[0,.10,.22,.36,.6],[.10,.30,.55,.82,1.]))
    a=a+g('turn')*np.pi/180;tl=1-smooth(u,.02,.42);a=a+g('tail')*.24*tl*np.sin(g('tail',1)-5.*u);w=g('wave');R=R*(1+w*np.sin(g('wave',1)-u*7.5)*smooth(left,.15,.6))
    k=smooth(u,.4,LOOPS);return np.stack([np.sin(a)*R*1.06+g('lean')*k,y,np.cos(a)*R*.94-.02+g('lean',1)*k],1)
def line(v=None):
    P=coilpts(v);h=P[-1];t=n_(P[-1]-P[-4]);hip=np.linalg.norm(np.diff(P,axis=0),axis=1).sum()
    q=np.array([[0,0,0],[-.03,.05,.13],[-.07,.17,.235],[-.09,.33,.225],[-.09,.51,.08],[-.09,.69,-.11],[-.09,.86,-.225],[-.09,1.00,-.19],[-.09,1.085,-.05],[-.09,1.10,.06]])*[1,TALL,TALL*{1:1.,2:.96,3:.92}[STAR]]
    q[:,0]*=(h[0]/.09);C=curve(np.vstack([P[:-3:2],h+q]),900);return C,hip
C,hip=line();SP=Serpent(C,hip*1.0,9,{1:12,2:18,3:24}[STAR]);L=SP.L
B=['root'];UPS={'root':None};J={'root':np.zeros(3)};SP.bones(B,UPS,J)
def bone(n,up,at):B.append(n);UPS[n]=up;J[n]=np.array(at,float)
HJ=J['head'];hw=lambda p:HJ+HS*np.asarray(p,float)      # a place in the head's own measure, to the figure
bone('jaw','head',hw([0,-.07,-.05]))
for i,z in enumerate((.18,.40,.58)):bone(f'tongue_{i+1}','jaw' if i==0 else f'tongue_{i}',hw([0,-.125,z]))
if STAR==2:
    for k,(q,a) in enumerate(((.33,1.9),(.30,-2.35))):
        p,o,d=SP.spot(SP.hip+(L-SP.hip)*q,a,NK*1.12);nm=f'rope{k+1}_'
        for i in range(4):bone(nm+str(i+1),'neck_3' if i==0 else nm+str(i),p+o*.03+np.array([0,-.085*i,0]))
class P_:pass
P=P_();P.B=B;P.UP=UPS;P.J=J
FG=Figure(f'il{STAR}',B,J);SM=Smith(FG,B,1.4);stuffs(FG.tex,seed=5,tarnish=.55,tag=FG.tag+'-');FG.tex['stone'].update(rough=.86,bump=1.1)
# ------------------------------------------------------------------ how thick he is, all the way along
def r_(s):
    s=np.asarray(s,float);f=s/SP.hip;n=np.clip((s-SP.hip)/(L-SP.hip),0,1.2);r=TH*np.interp(f,{1:[0,.04,.12,.24,.42,.7,1.],2:[0,.025,.07,.14,.26,.7,1.],3:[0,.02,.055,.11,.20,.7,1.]}[STAR],[.07,.18,.42,.72,.95,1.,1.]);r=nd.gaussian_filter1d(r,1) if r.ndim and len(r)>9 else r
    return np.where(s<SP.hip,r,NK*np.interp(n,[0,.12,.30,.50,.75,.92,1.,1.2],{1:[.97,1.,1.03,.98,.86,.80,.78,.70],2:[.99,1.04,1.10,1.02,.88,.80,.78,.70],3:[.97,1.10,1.32,1.18,.95,.86,.82,.74]}[STAR]))
# colours: near black green on his back, bronze and old gold down the sides, a warm horn-coloured belly
LIT={1:1.55,2:1.45,3:1.08}[STAR]      # the courts are darker than a painting: his back is painted lighter than it should look, most of all when he is small
def tone(K,a,I,y,x):
    c0,c1,c2=np.array([.150,.165,.120]),np.array([.335,.285,.150]),np.array([.62,.46,.285]);t=smooth(a+.05*I[...,0],.16,.62)[...,None];c=c0*(1-t)+c1*t
    teal=np.array([.115,.225,.205]);w=(smooth(I[...,1],.6,1.8)*.62*(a<.62))[...,None];c=c*(1-w)+teal*w;tip=(smooth(y,.55,.95)*(1-.5*x))[...,None]      # some scales shine green and blue; every tip is worn to bronze
    c=c*LIT*(.66+.50*y[...,None])*(1+.08*I[...,2:3])+tip*np.array([.135,.098,.040])*(.6+t)
    b=c2*(1+.09*I[...,0:1])*(.50+.58*smooth(y,.15,.90)[...,None])*(1-.34*smooth(x,.55,1.)[...,None])*({3:np.array([.80,.80,.76])}.get(STAR,1.));return np.where((K==2)[...,None],b,c)
FG.tex['skin']=scales(FG.tag+'-skin',1024,1024,back={1:20,2:20,3:18}[STAR],rows={1:20,2:20,3:18}[STAR],belly=.165,tone=tone,rough={1:(.36,.66),2:(.36,.66),3:(.20,.52)}[STAR],deep={1:1.,2:1.1,3:1.35}[STAR],keel=.7,scute=1.5);FG.tex['skin'].update(size={1:768,2:896,3:896}[STAR],bumps={1:768,2:896,3:896}[STAR],shine=256);now('scales')
V,F,U,q,a,N=SP.skin(r_,sides={1:36,2:38,3:40}[STAR],ring=.20,s0=.012,s1=L+.02)
def shade(p,q,a):      # what the small picture can't show: broad bands, darker along the back of the coil, light under the jaw
    n=np.clip((q-SP.hip)/(L-SP.hip),0,1);k=.80+.12*N1(p,2.2)+.08*N2(p,6.);band=smooth(np.sin(q/TH*1.05+1.2*N1(p,1.1)),-.1,.8)*smooth(-abs(a),-2.2,-1.);k=k*(1-.30*band);c=np.stack([k,k*(1+.03*N2(p,1.7)),k*(.97+.06*N3(p,1.3))],-1);tail=1-.35*smooth(-q/SP.hip,-.20,-.0);return np.clip(c*tail[:,None]*1.06,0,1)
W=SP.weigh(q,B);CH=(L-SP.hip)*.27+SP.hip      # the heart lies about a quarter of the way up his neck
if STAR==3:
    v0=SP.v_at(CH)-.5;U=U-[0,v0];i=(U[F][:,:,1].min(1)>=0)&(U[F][:,:,1].max(1)<=1.0001)
    FG.tex['heart']={**FG.tex['skin'],'e':FG.tag+'-heart-e.png'}
    for m,k in (('hide|skin',~i),('hide|heart',i)):FG.put(m,V,F[k],U,W,shade(V,q,a)*(1 if m.endswith('skin') else np.array([.42,.58,.80])*np.ones((len(V),1))),N)
else:FG.put('hide|skin',V,F,U,W,shade(V,q,a),N)
now('body')
# ------------------------------------------------------------------ the head: heavy at the jaw, flat on top, blunt at the nose, under a hard brow. In its own measure, forward is z
def fold(p):q=p.copy();q[...,0]=np.abs(q[...,0]);return q
lip=lambda x,z:-.075-.050*smooth(-z,-.12,.18)-.018*np.exp(-((z-.42)/.10)**2)+.026*smooth(z,.52,.66)      # the line of his mouth: up at the nose, down over the fangs, down again at the corner
def skull(p):
    q=fold(p);x,z,y=q[...,0],q[...,2],q[...,1];e=lambda c,r:ell(q,c,r)
    d=e((0,.045,-.04),(.235,.165,.34));d=join(d,e((.150,-.045,-.12),(.135,.165,.235)),.07)      # the back of the head, and the great muscles of the jaw
    d=join(d,path(q,[(.045,.045,.18),(.050,.020,.40),(.048,.004,.555)],[.135,.115,.100]),.07);d=join(d,e((.062,-.030,.565),(.088,.085,.105)),.05)      # a broad muzzle and the swell of his lip
    d=join(d,e((.050,.050,.600),(.070,.058,.075)),.035)      # nose
    d=join(d,path(q,[(.070,.105,.400),(.140,.132,.275),(.200,.124,.130),(.215,.075,-.02)],[.028,.046,.046,.030]),.022)      # brow, running down to the nose
    d=cut(d,e((.176,.070,.238),(.060,.033,.060)),.010);d=join(d,path(q,[(.112,.036,.318),(.166,.026,.276),(.200,.034,.190)],[.017,.019,.017]),.012)      # the hollow of the eye and its lower lid
    d=join(d,path(q,[(.170,.052,.10),(.215,.0,-.02),(.215,-.06,-.14)],[.035,.045,.05]),.04)
    d=cut(d,e((.088,.056,.665),(.020,.024,.040)),.012);d=join(d,path(q,[(.070,.086,.628),(.104,.080,.640),(.116,.052,.640)],[.012,.013,.010]),.010)      # nostrils with a raised rim
    d=cut(d,path(q,[(0,.150,.18),(0,.130,.36),(0,.095,.55)],[.018,.016,.010]),.030)      # the furrow down his face
    d=cut(d,(y-lip(x,z)).astype(f4)*np.where(z>-.16,1,0)+np.where(z>-.16,0,9.),.012)      # what lies under the line of the mouth is the jaw's
    if STAR==3:      # two more eyes opened in his brow, under folds of their own
        d=join(d,e((.086,.150,.170),(.074,.056,.105)),.030);d=cut(d,e((.092,.176,.226),(.050,.028,.050)),.010);d=join(d,path(q,[(.040,.182,.262),(.092,.148,.282),(.142,.160,.238)],[.013,.016,.013]),.012);d=join(d,path(q,[(.036,.196,.240),(.088,.216,.212),(.140,.190,.190)],[.014,.020,.015]),.014)
    return cut(d,path(q,[(0,-.125,-.02),(0,-.115,.30),(0,-.10,.54)],[.105,.100,.075]),.02)      # the roof of the mouth
def under(p):
    q=fold(p);x,z,y=q[...,0],q[...,2],q[...,1];e=lambda c,r:ell(q,c,r)
    d=path(q,[(.150,-.150,-.10),(.128,-.165,.10),(.082,-.160,.34),(.048,-.146,.52)],[.105,.095,.080,.072]);d=join(d,e((0,-.175,.10),(.13,.075,.26)),.06);d=join(d,e((0,-.128,.560),(.092,.078,.078)),.035)
    d=join(d,path(q,[(.0,-.20,-.10),(0,-.215,.20)],[.09,.05]),.06)
    d=np.maximum(d,(y-(lip(x,z)+.002)).astype(f4)*np.where(z>-.14,1,.3)-np.where(z>-.14,0,.03));return cut(d,path(q,[(0,-.090,-.02),(0,-.095,.28),(0,-.080,.50)],[.090,.082,.055]),.018)
_c=f'/tmp/illuyanka-head{STAR}.pkl'
if os.environ.get('KEEP') and os.path.exists(_c):hv,hf,jv,jf=pickle.load(open(_c,'rb'))
else:
    hv,hf=mesh(skull,(-.36,-.30,-.42),(.36,.30,.74),.0085,{1:7000,2:8000,3:9000}[STAR]);jv,jf=mesh(under,(-.30,-.36,-.26),(.30,-.02,.68),.0085,{1:3000,2:3400,3:4200}[STAR]);pickle.dump((hv,hf,jv,jf),open(_c,'wb'))
now('head carved')
def seeds(V,F,gap,seed):p=scatter(V,F,np.ones(len(V)),gap,seed)[0];return p
def headpaint(n=1024):
    Vs=np.vstack([hv,jv]);Fs=np.vstack([hf,jf+len(hv)]);W=np.vstack([FG.bone('head',len(hv)),FG.bone('jaw',len(jv))]);Nn=np.vstack([normals(hv,hf),normals(jv,jf)]);m,i,uv=unwrap(Vs,Fs,n);isj=(np.arange(len(Vs))>=len(hv))*1.
    Q,ok=spread(raster(uv,i,np.c_[Vs[m],Nn[m],isj[m]],n));p=Q[...,:3].reshape(-1,3);nr=n_(Q[...,3:6].reshape(-1,3));jw=Q[...,6].ravel()>.5;ax=np.abs(p[:,0]);z=p[:,2];y=p[:,1];lp=lip(ax,z)
    # inside the mouth: whatever faces the hollow between the jaws
    c_=np.stack([0*z,np.full_like(z,-.105),np.clip(z,-.05,.50)],1);inn=((nr*(c_-p)).sum(1)>.015)&(np.where(jw,p[:,1]>-.19,p[:,1]<.06))&(ax<np.interp(z,[-.1,.3,.55,.62],[.115,.108,.080,.02]))&(z<.60);inn=nd.gaussian_filter(inn.reshape(n,n).astype('f4'),1.2).ravel()
    # seeds: a row of tall plates along each lip, large plates on the crown and nose, small ones behind the jaw
    A=[];r=np.random.default_rng(4)
    for V_,F_,jj in ((hv,hf,0),(jv,jf,1)):
        s=scatter(V_,F_,np.ones(len(V_)),.017,5+jj)[0];big=smooth(s[:,1],.02,.14)*smooth(s[:,2],-.22,.05);gap=.024+.022*big+.016*smooth(s[:,2],.42,.58)*(1-jj)+.012*jj+.010*smooth(-s[:,2],.05,.25);near=abs(s[:,1]-lip(abs(s[:,0]),s[:,2]))<.050;s=s[~(near&(s[:,2]>-.14))];gap=gap[~(near&(s[:,2]>-.14))] if len(gap)==len(s) else .024+.022*smooth(s[:,1],.02,.14)*smooth(s[:,2],-.22,.05)+.016*smooth(s[:,2],.42,.58)*(1-jj)+.012*jj+.010*smooth(-s[:,2],.05,.25)
        T=cKDTree(s);dead=np.zeros(len(s),bool)
        for k in range(len(s)):
            if not dead[k]:A.append(np.r_[s[k],jj]);l=T.query_ball_point(s[k],gap[k]);dead[l]=True
        t=cKDTree(V_)
        for sg in (1,-1):      # the plates of the lips
            for zz in np.linspace(-.13,.62,17):
                w=np.interp(zz,[-.14,0,.2,.45,.6,.64],[.29,.28,.215,.165,.135,.09]);g=np.array([sg*w,lip(w,zz)+(.024 if not jj else -.026),zz]);A.append(np.r_[V_[t.query(g)[1]],jj])
        for xx in (-.045,0,.045):g=np.array([xx,lip(0,.66)+(.024 if not jj else -.026),.68]);A.append(np.r_[V_[t.query(g)[1]],jj])
    A=np.array(A);pp=np.c_[p,jw*.35];id_,e,_=plates(pp,A*[1,1,1,.35],None,.13);rr=r.normal(size=(len(A),4))[id_];ce=np.linalg.norm(p-A[id_,:3],axis=1)
    h=.0105*e*(1-.35*smooth(ce,0,.05))+.0012*rr[:,3]+.0007*N3(p,60)+.0008*N2(p,28);h=h*(1-inn)+inn*(.0022*np.sin(z*95+3*N1(p,6))*(~jw)+.0012*N2(p,26))
    # colour: dark on the crown, a black stripe through the eye, gold cheeks, horn-pale lips
    dark=np.array([.135,.140,.098]);gold=np.array([.36,.285,.145]);pale=np.array([.56,.42,.255]);t=smooth(-y+.03*N2(p,7)+.02*rr[:,0],-.09,.05)[:,None];c=(dark*(1-t)+gold*t)*LIT;d=np.abs(y-lp);t=(1-smooth(d,.03,.075))*(z>-.20)*.62+smooth(-y,.17,.25)*.9*jw;t=np.clip(t,0,1)[:,None];c=c*(1-t)+pale*t
    st=(np.exp(-((y-np.interp(z,[-.35,-.05,.24,.45],[.03,.045,.075,.05]))/.030)**2)*smooth(ax,.09,.14)*smooth(-z,-.44,-.30))[:,None]*.75;c=c*(1-st)+np.array([.050,.050,.038])*st
    teal=(smooth(rr[:,1],.7,1.5)*.55*smooth(y,.02,.10))[:,None];c=c*(1-teal)+np.array([.115,.225,.205])*LIT*teal
    c=c*(.46+.58*e**.8)[:,None]*(1+.10*rr[:,2]+.05*N3(p,40)+.09*N1(p,5))[:,None]+(smooth(e,.55,1.)*np.exp(-(ce/.013)**2))[:,None]*np.array([.10,.072,.030]);fle=np.array([.42,.150,.120])*(1+.12*N1(p,9)+.10*np.sin(z*95+3*N1(p,6))*(~jw))[:,None]*(.45+.55*smooth(z,-.05,.35))[:,None];c=c*(1-inn[:,None])+fle*inn[:,None]
    X=Q[...,:3]*HS;nm=height_normal(h.reshape(n,n)*HS,X,1.15);f=FG.tag+'-head';save(c.reshape(n,n,3),f+'-c.png');save(nm,f+'-n.png');save(np.stack([np.ones(n*n),np.clip((.40 if STAR<3 else .26)+.30*(1-e)-.16*inn,.12,.9),np.zeros(n*n)],-1).reshape(n,n,3),f+'-s.png')
    FG.tex['head']=dict(c=f+'-c.png',n=f+'-n.png',s=f+'-s.png',rough=1,metal=0,size={1:576,2:640,3:704}[STAR],bumps={1:576,2:640,3:704}[STAR],shine=256,q=90);FG.put('hide|head',hw(Vs[m]),i,uv,W[m],np.ones(3),Nn[m])
headpaint();now('head painted')
# ------------------------------------------------------------------ eyes, teeth, tongue
IV=np.array([.80,.70,.50]);FG.tex['eye']=dict(rough=.10,metal=0,glow=[.16,.085,.012]);FG.tex['bone']=dict(rough=.30,metal=0);FG.tex['pupil']=dict(rough=.06,metal=0);FG.tex['spark']=dict(rough=.1,metal=0,glow=[.55,.85,1.])
def eye(c,r,look,iris,rim,pupil,mat,slit=.17,flat=1.):      # a ball with the pupil drawn on it, slit upright
    b,bq=boss(r,360,flat);z=n_(look);xx=n_(np.cross(UP,z));yy=np.cross(z,xx);q=n_(b);u,v,w=q@xx,q@yy,q@z;t=np.hypot(u,v)
    c_=np.where((w<.62)[:,None],G_(26,18,12),np.where((t>.70)[:,None],rim,iris*(1.12-.6*np.clip(t/.72,0,1))[:,None]));FG.put(mat,b+c,bq,None,'head',c_,q);k=11;g=np.linspace(-.62,.62,k);X=np.vstack([(xx*(e*slit*np.sqrt(max(0,1-(h/.625)**2)))+yy*h+z*np.sqrt(max(0,1-h*h-(e*slit)**2*max(0,1-(h/.625)**2))))*r*1.012+c for h in g for e in (-1,0,1)]).reshape(-1,3);F=np.array([t for i in range(k-1) for j in (0,1) for t in ((i*3+j,i*3+j+1,i*3+j+3),(i*3+j+1,i*3+j+4,i*3+j+3))]);FG.put('silk|pupil' if mat.endswith('eye') else 'silk|spark',X,F,None,'head',pupil,n_(X-c))
for m in (1,-1):eye(hw([m*.146,.066,.238]),.052*HS,np.array([m*.72,.06,.60]),G_(232,158,44),G_(96,52,16),G_(10,7,5),'silk|eye')
def tooth(a,b,r,bn,back=-.02):X,F_,U_,N_=tube(bez([hw(a),hw((np.array(a)+b)/2+[0,0,-back]),hw(b)],7),HS*r*np.array([1.,1.,.90,.75,.54,.30,.04]),8);FG.put('silk|bone',X,F_,U_,bn,IV*(.55+.45*smooth(U_[:,1],0,.4))[:,None],N_)
big={1:.70,2:.80,3:1.35}[STAR]
for m in (1,-1):
    tooth([m*.108,-.070,.505],np.array([m*.112,-.070-.125*big,.500]),.021*big**.5,'head');tooth([m*.072,-.130,.520],np.array([m*.074,-.130+.085*big,.530]),.017*big**.5,'jaw')
    for z in (.42,.34,.26,.18,.10):tooth([m*np.interp(z,[.1,.42],[.128,.094]),-.075,z],np.array([m*np.interp(z,[.1,.42],[.128,.096]),-.085-.038*big**.7,z-.012]),.0105,'head');tooth([m*np.interp(z,[.1,.42],[.112,.078]),-.140,z+.03],np.array([m*np.interp(z,[.1,.42],[.112,.080]),-.140+.034*big**.7,z+.025]),.0095,'jaw')
    for x in (.022,.052):tooth([m*x,-.055,.605],np.array([m*x,-.055-.030*big**.6,.602]),.0085,'head')
T=[J[f'tongue_{i}'] for i in (1,2,3)];tp=hw([0,-.120,.70]);X_=curve(T+[tp],20)
def twist_(k,n):
    u=k*3;W=np.zeros((n,len(B)));w=[1-smooth(u,.7,1.3),smooth(u,.7,1.3)*(1-smooth(u,1.7,2.3)),smooth(u,1.7,2.3)]
    for i in range(3):W[:,B.index(f'tongue_{i+1}')]=w[i]
    return W
X,F_,U_,N_=tube(X_,HS*np.interp(np.linspace(0,1,20),[0,.3,.75,1],[.052,.050,.034,.022]),10,None,.42,u0=np.array([1.,0,0]));FG.put('silk|bone',X,F_,U_,twist_(U_[:,1],len(X)),G_(104,38,40)*(.55+.45*smooth(U_[:,1],0,.4))[:,None],N_)
for m in (1,-1):X,F_,U_,N_=tube(bez([tp-[0,0,.02*HS],tp+HS*np.array([m*.02,.005,.06]),tp+HS*np.array([m*.075,-.03,.17])],7),HS*np.linspace(.016,.003,7),6);FG.put('silk|bone',X,F_,U_,'tongue_3',G_(66,26,32),N_)
# the fold of skin at the corner of the mouth, stretched between the two jaws
for m in (1,-1):
    top=[[m*.150,-.112,-.10],[m*.168,-.105,.0],[m*.160,-.095,.10],[m*.148,-.085,.20]];bot=[[m*.150,-.135,-.10],[m*.142,-.140,.0],[m*.128,-.142,.08],[m*.110,-.142,.16]];k=9;g=np.linspace(0,1,k);A=hw(curve(top,k));Z=hw(curve(bot,k));mid=(A+Z)/2+HS*np.array([-m*.012,0,-.055])*g[:,None];rows=[A,(A*.45+mid*.55),mid,(Z*.45+mid*.55),Z];wj=[0,.25,.5,.75,1];X=np.vstack(rows);W_=np.vstack([FG.bone('head',k)*(1-w)+FG.bone('jaw',k)*w for w in wj]);i=np.array([(r*k+c,r*k+c+1,(r+1)*k+c) for r in range(4) for c in range(k-1)]+[(r*k+c+1,(r+1)*k+c+1,(r+1)*k+c) for r in range(4) for c in range(k-1)]);FG.tex['flesh']=dict(rough=.34,metal=0,two=1);FG.put('silk|flesh',X,i,None,W_,G_(134,62,50)*np.repeat([.6,.85,1,.85,.6],k)[:,None])
now('mouth')
# ------------------------------------------------------------------ what grows on him: spines of stone down his back, and scales that stand up
def rockbit(pts,W,tone,seed,mat='hide|stone',uv=5):      # a lump with flat faces, each its own shade
    r=np.random.default_rng(seed);H=ConvexHull(pts);F=orient(pts,H.simplices);X=pts[F].reshape(-1,3);f=np.arange(len(X)).reshape(-1,3);n=n_(np.cross(X[f[:,1]]-X[f[:,0]],X[f[:,2]]-X[f[:,0]]));N=np.repeat(n,3,0);b=np.repeat(np.abs(n).argmax(1),3);U=np.stack([np.where(b==0,X[:,2],X[:,0]),np.where(b==1,X[:,2],X[:,1])],1)*uv;FG.put(mat,X,f,U,np.repeat(W,len(X),0) if len(W)==1 else W,np.asarray(tone)*np.repeat(r.uniform(.72,1.12,(len(f),1)),3,0),N)
STONE=np.array([.335,.300,.250])
def spine(q,a,h,w,seed,l=1.):      # one stone fin: broad where it leaves him, swept back to a point, chipped along its edge
    r=np.random.default_rng(seed);R=float(r_(q));p,o,t=SP.spot(q,a,R*.90);T,D=t,o;s_=np.cross(T,D);W=SP.weigh([q-.3*w],B);pts=[]
    for u,f in ((0,1.),(.34,.86),(.66,.55),(.88,.24)):
        c=p+D*(h*u)+T*(h*.62*u**1.6*l);k=w*f
        for x,y in ((-1.,0),(-.35,.36),(.35,.36),(1.,0),(.35,-.36),(-.35,-.36)):pts.append(c+T*(x*k*.62)+s_*(y*k*.62)+r.normal(size=3)*w*.045)
    pts.append(p+D*h+T*(h*.70*l));pts=np.array(pts)
    for i in range(3):rockbit(pts[i*6:(i+2)*6+(1 if i==2 else 0)] if i<2 else pts[12:],W,STONE*(.80+.14*i),seed*7+i)
if STAR>1:
    q=SP.hip*.40;i=0
    while q<L-NK*.15:
        n=(q-SP.hip)/(L-SP.hip);f=np.interp(n,[-1.4,-.5,0,.2,.55,.85,1],[.25,.42,.45,.62,1.,.72,.45]);h=NK*(.95 if STAR==2 else 1.22)*f;w=h*.90
        hid=(-.35<n<.12)      # none where the coils press on each other
        if not hid:
            spine(q,.06*np.sin(i*2.1),h,w,40+i)
            if STAR==3 and n>.12:
                for m in (1,-1):spine(q+w*.30,m*.52,h*.52,w*.60,140+i*2+(m>0))
        q+=w*(1.00 if n>0 else 1.35);i+=1
    now('spines')
def raised(q0,q1,a0,a1,size,seed,lift=.10,keep=1.):      # plates standing off him, laid tail over head like tiles, so his outline is rough
    r=np.random.default_rng(seed);pts=[];nor=[];dn=[];Q=[];q=q0;j=0;ang=[]
    while q<q1:
        R=float(r_(q));w=size*R/NK;n=int((a1-a0)*R/(w*.92));
        for m in (1,-1):
            for i in range(n):
                b=(a0+(a1-a0)*(i+.5*(j%2)+.25)/n)*m
                if r.random()>keep:continue
                p,o,t=SP.spot(q,b,R*.985);pts.append(p);nor.append(o);dn.append(t);Q.append(q);ang.append(abs(b))
        q+=w*.80;j+=1
    pts,nor,dn,Q,ang=map(np.array,(pts,nor,dn,Q,ang));W=SP.weigh(Q,B);t=smooth(ang,.5,1.9)[:,None];c=(np.array([.150,.165,.120])*(1-t)+np.array([.38,.31,.155])*t)*.98;FG.tex['plate']=dict(rough={1:.42,2:.42,3:.27}[STAR],metal=0)
    SM.scales(pts,nor,dn,W,(size*1.05*np.interp(Q,[q0,q1],[1,.9]),size*1.62),'silk|plate',c,.16,lift=.002,tilt=lift,seed=seed,point=1,rows=4,cols=5);return len(pts)
hn=L-SP.hip
if STAR==3:print('raised',raised(SP.hip+hn*.12,L+.02,.30,2.0,.074,3,.34))
elif STAR==2:print('raised',raised(SP.hip+hn*.62,L+.02,.28,1.7,.056,3,.24))
else:print('raised',raised(SP.hip+hn*.84,L+.01,.0,1.9,.034,3,.16))
# ------------------------------------------------------------------ one star: the broken rock he is rising from
if STAR==1:
    r=np.random.default_rng(9);W=FG.bone('root',1);line_=cKDTree(SP.C[SP.t<SP.hip]*[1,0,1])
    for i in range(64):      # slabs shouldered aside by the coil: the largest lean against him
        b=i*2.39996;k=.58+.34*r.random()**1.4;p=np.array([np.sin(b)*k,0,np.cos(b)*k*.95]);d=line_.query(p)[0]-TH
        if not -.05<d<.17:continue
        s=r.uniform(.050,.105)*(1.25 if i%4==0 else .8);v=n_(r.normal(size=(12,3)))*[s,s*r.uniform(.55,1.),s*.8];o=n_(p);v=v+np.outer(v[:,1],o)*.5;rockbit(v+p+[0,s*.30,0],W,np.array([.235,.205,.180])*r.uniform(.75,1.15),60+i,uv=6)
# ------------------------------------------------------------------ two stars: the gold rope they bound him with, snapped
if STAR==2:
    GOLD=G_(196,136,60);qr=SP.hip+hn*.34;c=[];ws=[]
    for b in np.linspace(0,2*np.pi,61):
        q=qr+NK*(.42*np.cos(b-.5)+.10*np.sin(2*b));p,o,t=SP.spot(q,b,float(r_(q))+.034+.05*max(0,-np.cos(b-.4)));c.append(p);ws.append(SP.weigh([q],B)[0])
    c=np.array(c);ws=np.array(ws);k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))];n=170;t=np.linspace(0,k[-1],n);cc=np.stack([np.interp(t,k,c[:,i]) for i in range(3)],1);wc=np.stack([np.interp(t,k,ws[:,i]) for i in range(ws.shape[1])],1);cc[-1]=cc[0]
    def strands(C,W,r,turns,tone=1.,ends=False):      # three cords laid round each other
        T=n_(np.gradient(C,axis=0));f=np.array([x for x in __import__('kit').frame(T)]);s=np.linspace(0,1,len(C))
        for z in range(3):b=2*np.pi*(turns*s+z/3);k_=1. if not ends else 1+1.4*smooth(s,.70,1.);X=C+(r*k_*.56)[:,None]*(np.cos(b)[:,None]*f[:,0]+np.sin(b)[:,None]*f[:,1]) if np.ndim(k_) else C+r*.56*(np.cos(b)[:,None]*f[:,0]+np.sin(b)[:,None]*f[:,1]);P_x,F_,U_,N_=tube(X,np.full(len(C),r*.60)*(1-.55*smooth(s,.8,1.) if ends else 1),7,cap=ends);j=np.r_[np.repeat(np.arange(len(C)),8),[0,len(C)-1] if ends else []].astype(int);FG.put('metal|metal',P_x,F_,U_*[1,18],W[j],GOLD*tone*(.62+.38*smooth(np.cos(2*np.pi*U_[:,0]-b[j]),-1,.4))[:,None],N_)
    strands(cc,wc,.043,13)
    for k_ in (1,2):      # the two torn ends
        A=[J[f'rope{k_}_{i}'] for i in (1,2,3,4)];A=curve(A+[A[-1]+[0,-.085,0]],40);u=np.linspace(0,4,40);W_=np.zeros((40,len(B)))
        for i in range(4):W_[:,B.index(f'rope{k_}_{i+1}')]=np.clip(1-abs(u-.5-i),0,1)+(i==0)*(u<.5)*(.5-u)+(i==3)*(u>3.5)*(u-3.5)
        strands(A,W_/W_.sum(1,keepdims=True),.036,2.6,1.,True);p=A[0];v=n_(np.random.default_rng(k_).normal(size=(16,3)))*.050;rockbit(v+p,FG.bone(f'rope{k_}_1',1),np.array([.42,.385,.33]),300+k_)      # a lump of the wall they tied it to
        rr=np.random.default_rng(70+k_)
        for i in range(9):e=A[-6+i%4];d=n_(np.array([rr.normal()*.6,-1,rr.normal()*.6]));X,F_,U_,N_=tube(bez([e,e+d*.04,e+d*.08+[rr.normal()*.02,0,rr.normal()*.02]],5),np.linspace(.0055,.0015,5),5);FG.put('metal|metal',X,F_,U_,f'rope{k_}_4',GOLD*.8,N_)
# ------------------------------------------------------------------ three stars: the storm god's eyes in his brow, and his heart beating in him
if STAR==3:
    FG.tex['storm']=dict(rough=.12,metal=0,glow=[.02,.20,.72])
    for m in (1,-1):
        eye(hw([m*.090,.166,.208]),.052*HS,np.array([m*.26,.52,.80]),np.array([.16,.52,1.]),np.array([.04,.16,.62]),np.array([.80,.95,1.]),'silk|storm',.20)
    n=512;r=np.random.default_rng(12);im=Image.new('L',(n*2,n*2),0);D=ImageDraw.Draw(im);belly=lambda u:((u-.5)*n*2)%(2*n)
    glow=np.zeros((n,n),'f4')
    def bolt(x,y,ang,l,w,depth):
        for _ in range(int(l/14)):
            ang+=r.normal()*.38;nx,ny=x+np.cos(ang)*14,y+np.sin(ang)*14
            for o in (-2*n,0,2*n):D.line([(x+o,y),(nx+o,ny)],fill=int(np.clip(255*(1-.18*depth),0,255)),width=max(1,int(w)))
            x,y=nx,ny;w*=.965
            if depth<3 and r.random()<.17:bolt(x,y,ang+r.choice([-1,1])*r.uniform(.5,1.1),l*.45,w*.7,depth+1)
    # the belly is at both edges of the picture, so everything is drawn at x=0 and wraps
    for b,l in ((-1.55,560),(-1.1,430),(-2.05,430),(1.45,620),(1.0,360),(2.2,380),(.2,230),(2.95,230)):bolt(0,n,b,l,11,0)
    v=np.asarray(im.resize((n,n),1)).astype('f4')/255;w1=nd.gaussian_filter(v,(3,3),mode='wrap');w2=nd.gaussian_filter(v,(13,13),mode='wrap');y,x=np.mgrid[0:n,0:n];x=np.where(x>n/2,x-n,x);rr=np.hypot(x/1.0,(y-n/2)/1.0);hot=np.exp(-(rr/30)**2);halo=np.exp(-(rr/105)**1.5);fade=smooth(-abs(y-n/2)/(n/2),-1.,-.80);hn_=np.asarray(Image.open(FG.tag+'-skin-c.png').convert('L').resize((n,n),1)).astype('f4')/255;sk=.55+1.3*hn_
    e=(np.stack([.42*v+.04*w1,.74*v+.26*w1+.12*w2,1.*v+.9*w1+.85*w2],-1)+hot[...,None]*np.array([.85,.97,1.])+(halo*sk)[...,None]*np.array([.004,.085,.42])*.8)*fade[...,None];save(e,FG.tag+'-heart-e.png')
    # rain running off him: long drops under the jaw and the coil
    FG.tex['rain']=dict(rough=.05,metal=0,glow=[.10,.14,.18]);r=np.random.default_rng(2)
    def drop(p,W,l,w):X,F_,U_,N_=tube(np.array([p+[0,-l*t,0] for t in (0,.3,.6,.80,.93,1.)]),w*np.array([.25,.22,.35,.95,.90,.05]),6);FG.put('silk|rain',X,F_,U_,W,np.array([.62,.72,.80]),N_)
    for i in range(12):z=r.uniform(.0,.60);x=r.choice([-1,1])*np.interp(z,[0,.6],[.15,.06])*r.uniform(.3,1.);drop(hw([x,-.215+.05*(z>.4),z]),FG.bone('jaw',1),r.uniform(.05,.16),r.uniform(.006,.010))
now('dressed')
def settle(n=16,far=.20):
    al=[(k,q) for k,l in FG.p.items() for q in l];tr=bvh(np.vstack([q[0] for k,q in al]),np.vstack([q[1]+o for (k,q),o in zip(al,np.r_[0,np.cumsum([len(q[0]) for k,q in al])[:-1]])]))
    for k,l in FG.p.items():
        if any(w in k for w in ('eye','storm','rain')):continue
        for i,(X,F,N,U,W,C) in enumerate(l):a=ambient(X,N,F,[tr],n,far);l[i]=(X,F,N,U,W,np.asarray(C)*(.30+.70*np.clip(a*1.25,0,1))[:,None]**np.array([.92,1.0,1.08]))
if not os.environ.get('QUICK'):settle()
FG.out();json.dump(dict(up=UPS,order=B),open(FG.tag+'-bones.json','w'));pickle.dump(dict(C=C,hip=hip),open(FG.tag+'-line.pkl','wb'));now('done')
