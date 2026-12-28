# Litan, the twisting serpent with seven heads (Ugarit, 1200s BC, before the Phoenicians): one great head and three buds; four heads crusted with salt and shells;
# seven heads with manes like breaking waves, sea light in their throats, and a wrecked ship in the coils.      python litan.py STAR      (QUICK=1 leaves out the soft shading)
import bpy,sys,os,time,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from viper import *
from gear import *
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True)
N1,N2,N3=Noise(6),Noise(17),Noise(41);rg=np.random.default_rng(8);B=['root','hips'];UPS={'root':None,'hips':'root'};J={'root':np.zeros(3),'hips':A_([0,.4,0])}
def bone(n,at,up='root'):B.append(n);UPS[n]=up;J[n]=A_(at,float)
F_,K_=A_([0,0,-1.]),UP      # where his back faces: up on the ground, away from us where he rises
HS={1:.92,2:.76,3:.82}[STAR]
# ------------------------------------------------------------------ the lines he lies along
LINE={1:([[-.96,.90,-.50],[-1.10,.70,-.46],[-1.10,.42,-.42],[-.86,.20,-.44],[-.42,.15,-.56],[.06,.19,-.62],[.50,.215,-.42],[.66,.22,-.02],[.50,.22,.32],[.14,.23,.46],[-.17,.32,.36],[-.27,.56,.20],[-.20,.80,.06]],[0,0,0,0,0,0,0,0,0,.1,.5,.9,1.]),
 2:([[-1.02,1.12,-.42],[-1.20,.90,-.38],[-1.22,.54,-.34],[-1.00,.24,-.36],[-.62,.15,-.50],[-.12,.21,-.68],[.42,.26,-.58],[.72,.27,-.16],[.66,.27,.26],[.30,.27,.52],[-.10,.32,.46],[-.28,.56,.26],[-.24,.78,.08]],[0,0,0,0,0,0,0,0,0,.05,.4,.85,1.]),
 3:([[.52,.40,1.06],[.70,.42,1.10],[.98,.30,.98],[1.24,.17,.62],[1.32,.19,.10],[1.12,.22,-.42],[.68,.25,-.80],[.14,.28,-.96],[-.42,.30,-.88],[-.88,.31,-.52],[-1.05,.32,-.02],[-.90,.33,.44],[-.50,.34,.74],[.00,.36,.76],[.33,.46,.56],[.36,.70,.26],[.22,.94,.02]],[0,0,0,0,0,0,0,0,0,0,0,0,0,0,.35,.9,1.])}[STAR]
P=curve(LINE[0],620);ix=np.maximum.accumulate(cKDTree(P).query(A_(LINE[0]))[1]);w=np.interp(np.arange(620),ix+np.arange(len(ix))*1e-3,LINE[1])[:,None];OUT=n_(UP*(1-w)+A_([0,.15,-1.])*w);Tn=n_(np.gradient(P,axis=0))
if STAR<3:
    for i_ in range(ix[5],-1,-1):OUT[i_]=n_(OUT[i_+1]-Tn[i_]*(OUT[i_+1]@Tn[i_]))      # and his back turns with his tail where it stands up
tl_=(np.arange(620)<ix[5])*(STAR<3)
r_={1:.215,2:.262,3:.335}[STAR];NR={1:.17,2:.150,3:.165}[STAR]
if STAR==1:thick=lambda s:r_*np.interp(np.asarray(s,float)/L_,[0,.03,.10,.20,.36,.55,.68,.80,.90,1.],[.05,.17,.36,.56,.82,.96,1.10,1.06,.90,.82])
else:thick=lambda s:r_*np.interp(np.asarray(s,float)/L_,{2:[0,.03,.10,.20,.36,.55,.72,.86,.945,.98,1.],3:[0,.02,.07,.16,.32,.52,.75,.88,.95,.985,1.]}[STAR],[.05,.15,.34,.56,.86,1.0,1.10,1.12,1.10,.80,.06])
def grounded(P,make):      # he lies on the ground all the way along, thin parts lower than thick ones
    global L_;Q=P.copy()
    for _ in range(3):
        sn=make(Q);L_=sn.L;k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))];kk=sn.rope()[3];t=thick(np.clip(k-(kk[-1]-sn.L),0,sn.L));g=smooth(P[:,1],.36,.56);Q=P.copy();Q[:,1]=np.where(tl_,t-.022+np.logaddexp(0,(P[:,1]-.19-t)/.05)*.05,(t-.022)*(1-g)+P[:,1]*g);Q[:,1]=nd.gaussian_filter1d(Q[:,1],15,mode='nearest')
    return make(Q)
if STAR==1:TR=grounded(P,lambda P:Laid('',P,OUT,[.02,1.44,.36],(9,-6,0),r_,5.65,25,.62,.62));TR.J=J;TR.bones(B,UPS,J,[0,-.07*HS,-.05*HS]);NECKS=[]
else:
    TOP={2:([.0,1.10,-.04],(-78,0,0)),3:([.02,1.40,-.08],(-84,0,0))}[STAR];TR=grounded(P,lambda P:Laid('t',P,OUT,TOP[0],TOP[1],r_,{2:5.50,3:8.1}[STAR],{2:20,3:21}[STAR],.45,.35));TR.J=J;TR.bones(B,UPS,J)
    H={2:[([.12,1.98,.26],(2,12,2)),([-.58,1.70,.42],(8,-26,-6)),([.66,1.52,.50],(12,24,6)),([-.66,1.10,.56],(14,-30,-8))],
       3:[([-.02,2.86,.24],(0,-12,0)),([-.86,2.52,.26],(0,-40,-6)),([.86,2.52,.24],(0,40,6)),([.24,1.98,.82],(8,8,0)),([-1.28,1.90,.34],(2,-46,-6)),([-.84,1.34,.76],(14,-20,-8)),([1.08,1.44,.68],(12,24,8))]}[STAR]
    S_=TR.S;bq=np.linspace(S_.L-{2:.60,3:.80}[STAR],S_.L-.10,12);NECKS=[]
    b0=TR.sample(*TR.rope()[:4],bq)
    for i,(h,lk) in enumerate(H):
        pre='' if i==0 else f'n{i}';pb,ob=footing(*b0,h,TOP[0],r_);low=h[1]<TOP[0][1]+.45;LN=np.linalg.norm(A_(h)-pb[-1]);n=Laid(pre,pb,ob,h,lk,NR,LN*(1.28 if low else 1.13)+.42,{2:7,3:6}[STAR],{2:.75,3:.80}[STAR] if low else .55,.62 if low else .50);n.J=J;n.bones(B,UPS,J,[0,-.07*HS,-.05*HS]);NECKS.append(n)
if STAR==1:
    BUDS=[]
    for k,(q,a,l,s) in enumerate(((.845,1.75,.20,.36),(.795,2.05,.25,.40),(.825,-1.95,.30,.46))):
        S=TR.S;p,o,t=S.spot(S.L*q,a,r_*.8);d=n_(o+UP*.55+A_([0,0,.35]));e=p+d*l+UP*.05;nb=TR.names[int(np.argmin(abs(TR.s-S.L*q)))];bone(f'bud{k}_1',p,nb);bone(f'bud{k}_2',e,f'bud{k}_1');bone(f'bud{k}_jaw',e+[0,-.02,0],f'bud{k}_2');BUDS.append((p,o,d,e,s,nb))
if STAR==3:bone('ship',[.80,.2,.45]);bone('wreck',[-.42,.2,.05])
FG=Figure(f'lt{STAR}',B,J);now(f'{len(B)} bones, spare '+' '.join(str(round(n.rope()[3][-1]-n.L,2)) for n in [TR]+NECKS));stuffs(FG.tex,seed=5,tarnish=.5,tag=FG.tag+'-')
# ------------------------------------------------------------------ colours
SEA=A_([.16,.56,.50]);BRZ,DEEP,BEL,HORN={1:(A_([.86,.60,.34]),A_([.42,.27,.16]),A_([1.,.76,.44]),A_([.80,.60,.38])),2:(A_([.80,.56,.33]),A_([.36,.29,.25]),A_([1.,.72,.42]),A_([.86,.66,.43])),3:(A_([.60,.53,.38]),A_([.24,.31,.31]),A_([.86,.80,.58]),A_([.80,.72,.54]))}[STAR]
def tone(K,a,I,y,x):c=A_([.80,.79,.77])*(.46+.64*smooth(y,.05,.9)[...,None])*(1+.12*I[...,:1])+(smooth(y,.62,.97)*(1-.4*x))[...,None]*A_([.20,.19,.16]);b=A_([.88,.86,.82])*(.46+.58*smooth(y,.1,.9)[...,None])*(1-.25*smooth(x,.6,1.)[...,None]);return np.where((K==2)[...,None],b,c)
FG.tex['skin']=scales(FG.tag+'-skin',1024,1024,back={1:20,2:20,3:22}[STAR],rows=18,belly=.150,tone=tone,rough=(.40,.68),deep=1.5,keel=.6,scute=1.7);FG.tex['skin'].update(size=768,bumps=768,shine=256);now('scales')
def coat(V,q,a,N,L,neck,seed=0):
    n=.7*N1(V,2.6)+.5*N2(V,7.)+.3*N3(V,18.);be=smooth(np.abs(a)/np.pi,.60,.84)[:,None];bk=(1-smooth(np.abs(a)/np.pi,.05,.42))[:,None];c=BRZ*(1-.62*bk)+DEEP*.62*bk;c=c*(1-.20*smooth(n,-.2,1.2)[:,None]);c=c*(1-be)+BEL*be;hi=smooth(V[:,1],.1,{1:1.0,2:1.2,3:1.2}[STAR])[:,None];c=c*(.70+.34*hi)
    if STAR==1:t=(1-smooth(q/L,.0,.30))[:,None];c=c*(1-.5*t)+DEEP*.9*.5*t
    if STAR==2:
        t=(1-smooth(q/L,.10,.42))[:,None] if not neck else 0*hi;c=c*(1-.75*t)+A_([.42,.45,.47])*.75*t;s_=smooth(N2(V,5.)+.8*N3(V,13.)+.5*N1(V,31.),.75,1.5)[:,None]*(.35+.65*smooth(N[:,1],-.4,.6))[:,None]*(1-.7*be);c=c*(1-s_)+A_([1.02,1.0,.95])*s_
    if STAR==3:
        t=(smooth(N1(V,1.7)+.4*N2(V,5.),-.1,1.3)*.42)[:,None]*(1-.6*be);c=c*(1-t)+SEA*A_([.75,.80,.85])*t;tp=np.exp(-((V[:,1]-1.40)/.26)**2)[:,None]*(np.hypot(V[:,0],V[:,2])<.6)[:,None]*.45;c=c*(1-tp)+A_([.20,.66,.56])*tp
        if not neck:t=(1-smooth(q/L,.25,.62))[:,None]*.55;c=c*(1-t)+A_([.34,.42,.44])*t
    return np.clip(c,0,1.3)
S=TR.S;L=S.L
fan=None if STAR==1 else (lambda q,a:1+.24*np.sin(a)**2*smooth(q,L-.55,L-.12))
V,F,U,q,a,N=S.skin(thick,sides={1:40,2:38,3:38}[STAR],ring={1:.125,2:.135,3:.15}[STAR],s0=.004,s1=L+(.012 if STAR==1 else 0),shape=fan);FG.put('hide|skin',V,F,U*[1,1.2],TR.weigh(q,B),coat(V,q,a,N,L,False),N);now(f'body {len(F)}')
nthick=lambda n:(lambda s:NR*np.interp(np.asarray(s,float)/n.S.L,[0,.15,.42,.75,.92,1.],[.70,1.05,1.16,.98,.92,.94]))
for i,n in enumerate(NECKS):
    V,F,U,q,a,N=n.S.skin(nthick(n),sides={2:26,3:22}[STAR],ring={2:.20,3:.24}[STAR],s0=.02,s1=n.S.L+.012);FG.put('hide|skin',V,F,U*[1,1.2]+[0,.31*i],n.weigh(q,B),coat(V,q,a,N,n.S.L,True),N)
now('necks')
# ------------------------------------------------------------------ spikes, spines and teeth
def cone(p,d,l,r,bend=None,sides=5,rings=(0,.35,.72)):
    d=n_(A_(d,float));b=A_([0,0,0.]) if bend is None else A_(bend,float);u=n_(np.cross(d,[.31,.52,.79]));w=np.cross(d,u);g=np.arange(sides)*tau/sides;P=[]
    p=p-d*(l*.10+r*.95)
    for t in rings:c=p+d*l*t+b*l*t*t;P+=[c+(u*np.cos(x)+w*np.sin(x))*r*(1-t)**.8 for x in g]
    P.append(p+d*l+b*l);P=A_(P);F=[];m=sides
    for k in range(len(rings)-1):F+=[t for j in range(m) for t in ((k*m+j,k*m+(j+1)%m,(k+1)*m+j),(k*m+(j+1)%m,(k+1)*m+(j+1)%m,(k+1)*m+j))]
    k=len(rings)-1;F+=[(k*m+j,k*m+(j+1)%m,len(P)-1) for j in range(m)];F=A_(F);N=normals(P,F);c=p+d*l*.3
    if ((P-c)*N)[:m].sum()<0:F=F[:,::-1];N=-N
    return P,F,N
FG.tex['spike']=dict(rough=.60,metal=0)
def spike(p,d,l,r,bn,col=None,bend=None,sides=5,tip=1.25,rings=(0,.35,.72)):
    P,F,N=cone(A_(p),d,l,r,bend,sides,rings);t=np.clip((P-p)@n_(A_(d,float))/l,0,1)[:,None];c=(HORN if col is None else col)*(.42+(tip-.42)*t);FG.put('silk|spike',P,F,None,bn,np.clip(c,0,1.2),N)
def ridge(S,L,qs,ls,rad,n,sp=.0,lean=.8,col=None,th=None):      # a row of spines down his back
    for k,(q,l) in enumerate(zip(qs,ls)):
        p,o,t=S.spot(q,sp*(1 if k%2 else -1),float(th(q))*.93);W=n.weigh([q],B)[0];W=np.repeat(W[None],16,0);P,F,N=cone(p,n_(o+t*lean),l,l*rad,t*.25);T=np.clip((P-p)@n_(o+t*lean)/l,0,1)[:,None];FG.put('silk|spike',P,F,None,W[:len(P)],np.clip((HORN if col is None else col)*(.45+.75*T),0,1.2),N)
if STAR==1:qs=np.arange(L*.16,L-.06,.092);ridge(S,L,qs,np.interp(qs/L,[.16,.5,.75,.93,1],[.05,.09,.10,.125,.10]),.42,TR,th=thick)
if STAR==2:qs=np.arange(L*.10,L-.25,.112);ridge(S,L,qs,np.interp(qs/L,[.1,.4,.7,.95],[.07,.16,.19,.13])*rg.uniform(.75,1.2,len(qs)),.30,TR,th=thick,sp=.10)
if STAR==3:qs=np.arange(L*.08,L*.80,.125);ridge(S,L,qs,np.interp(qs/L,[.08,.4,.8],[.06,.13,.13]),.42,TR,th=thick,sp=.0,col=A_([.50,.60,.56]))
if STAR==2:
    for n in NECKS:qs=np.arange(n.S.L*.42,n.S.L-.05,.080);ridge(n.S,n.S.L,qs,rg.uniform(.09,.15,len(qs)),.28,n,th=nthick(n),sp=.16)
# ------------------------------------------------------------------ the heads: a sea dragon's, long in the muzzle, hard in the brow
def carve(sk,un):
    fo=lambda p:np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1)
    def skull(p):
        q=fo(p);d=sk(p);d=join(d,path(q,[(.075,.120,.42),(.150,.165,.28),(.215,.150,.10),(.235,.110,-.08)],[.024,.036,.036,.026]),.030);d=join(d,ell(p,(0,.075,.30),(.085,.075,.16)),.04);d=join(d,path(q,[(.0,.170,.30),(.0,.215,.05),(0,.200,-.20)],[.022,.040,.040]),.040)
        d=join(d,path(q,[(.060,.085,.60),(.085,.115,.545),(.080,.110,.47)],[.026,.034,.020]),.018);d=join(d,path(q,[(.17,-.02,.30),(.235,-.03,.10),(.265,-.05,-.12)],[.026,.045,.055]),.030);return d
    def under(p):q=fo(p);return join(un(p),path(q,[(.05,-.215,.56),(.13,-.215,.28),(.22,-.20,.0)],[.026,.034,.040]),.025)
    return skull,under
GLOW=A_([.06,1.,.76])
def headcolour(p,n,d):
    d['inside']=A_([.55,.20,.15]) if STAR<3 else A_([.03,.22,.19]);be=d['belly'][:,None];c=BRZ*(1-be)+BEL*A_([.82,.82,.84])*be;dk=smooth(p[:,1]+.05*d['n1'](p,6.),.06,.20)[:,None];c=c*(1-.42*dk)+DEEP*.42*dk;c=c*(1-.40*d['stripe'][:,None])
    if STAR==2:s_=smooth(d['n2'](p,8.)+.8*d['n1'](p,19.)+.3*d['rand'][:,1],.75,1.5)[:,None]*(1-be*.6);c=c*(1-s_)+A_([1.02,1.,.95])*s_
    if STAR==3:t=smooth(d['n1'](p,4.)+.5*d['n2'](p,9.),.1,1.2)[:,None]*.5;c=c*(1-t)+SEA*.85*t;d['throat']=GLOW;return c,0*c
    return c
FC={1:(6600,2700),2:(3900,1500),3:(3000,1150)}[STAR];VP=Viper(FG,FC,headcolour,squash=(.90,.94,1.10),mat='hide|head',rough=(.62,.26),n=1024,size=768 if STAR<3 else 704,cell=(.011,.014),seam=.55,carve=carve,label='litan',pack=.015);now('head')
FG.tex['eye']=dict(rough=.10,metal=0,**(dict(glow=[.04,.75,.58]) if STAR==3 else {}));FG.tex['bone']=dict(rough=.35,metal=0);TOOTH=A_([.93,.85,.66])
FG.tex['glowing']=dict(rough=.35,metal=0,glow=[.02,.62,.47])
def dress(at,R,hs,hb,jb,i,kind=STAR,seed=0):
    X=VP.X;D=lambda d:R@A_(d,float);g=np.random.default_rng(30+i);bk=.10 if kind==1 else 1.
    if kind>1:
        zs=np.linspace(.12,.555,8)
        for m in (1,-1):
            for k,z in enumerate(zs):x=np.interp(z,[-.1,.2,.45,.6,.64],[.215,.170,.128,.075,.04]);y=float(VP.lip(x,z));l=hs*(.085 if k in(5,7) else .046)*g.uniform(.85,1.2)*(1.15 if kind==3 else .8);spike(X([m*x,y+.012,z]),D([m*.10,-1,.10]),l,l*.27,hb,TOOTH,None,4,1.05,(0,.55));spike(X([m*x*.90,y-.022,z-.022]),D([m*.12,1,.12]),l*.85,l*.24,jb,TOOTH,None,4,1.05,(0,.55))
    hl={1:.6,2:1.,3:1.15}[kind]
    for m in (1,-1):
        if kind>1:spike(X([m*.205,.165,.02]),D([m*.45,.55,-1]),hs*.30*hl,hs*.060,hb,None,D([m*.05,.45,.10]),6,1.2,(0,.25,.5,.78))
        for k,(p,d,l) in enumerate((((.225,.08,-.16),(.9,.25,-1),.20),((.255,-.02,-.17),(1,0,-1),.21),((.250,-.11,-.15),(1,-.35,-.9),.18),((.16,.150,-.20),(.5,.7,-1),.19),((.19,.16,.17),(.55,.75,-.7),.11))):spike(X([m*p[0],p[1],p[2]]),D([m*d[0],d[1],d[2]]),hs*l*hl*.92*g.uniform(.85,1.15),hs*.046*(.9 if kind==1 else 1.),hb,None,D([0,.12,0]))
        for k,(z,l) in enumerate(((-.02,.15),(.12,.12),(.26,.095),(.40,.07))):x=np.interp(z,[0,.45],[.225,.095]);spike(X([m*x,-.185,z]),D([m*.75,-.55,-.75]),hs*l*hl*g.uniform(.85,1.15),hs*.034,jb,None)
    if kind<3:
        for k,z in enumerate(np.linspace(.30,-.26,7)):spike(X([(.02 if k%2 else -.02)*(kind==2),np.interp(z,[-.3,-.1,.1,.3],[.205,.235,.235,.175]),z]),D([0,.75,-1]),hs*np.interp(z,[-.26,.05,.30],[.24,.20,.09])*(.50 if kind==1 else .95),hs*(.040 if kind==1 else .052),hb,None,D([0,.10,0]))
heads=[(J['head'],TR.R0,'head','jaw')] if STAR==1 else [(J[n.pre+'head'],n.R0,n.pre+'head',n.pre+'jaw') for n in NECKS]
EY={1:(1.,.60,.18),2:(1.,.62,.20),3:(.40,1.,.85)}[STAR]
for i,(at,R,hb,jb) in enumerate(heads):VP.place(at,R,HS,hb,jb,eye=EY,fine=150 if STAR==3 else 200,big=.86,fangs=TOOTH,tongue=(.05,.55,.45) if STAR==3 else None);dress(at,R,HS,hb,jb,i)
now('heads placed')
if STAR==1:
    VB=Viper(FG,(1500,650),headcolour,squash=(.98,1.02,.86),name='bud',mat='hide|bud',rough=(.62,.26),n=512,size=320,cell=(.022,.024),seam=.55,carve=carve,label='litan',pack=.024)
    for k,(p,o,d,e,s,nb) in enumerate(BUDS):
        yaw=np.degrees(np.arctan2(d[0],d[2]))*.55;R=eu((8,yaw,0));tip=e-R@A_([0,0,.10*s]);C=bez([p-o*.10,p+d*.10,tip-R@A_([0,-.02,.10]),tip],12);P,F,U,N=tube(C,s*np.interp(np.linspace(0,1,12),[0,.3,1],[.33,.27,.22]),16);t=np.clip(U[:,1],0,1);W=np.zeros((len(P),len(B)));f=smooth(t,.05,.5);g=smooth(t,.6,1.);W[:,B.index(nb)]=1-f;W[:,B.index(f'bud{k}_1')]=f*(1-g);W[:,B.index(f'bud{k}_2')]=f*g
        be=smooth(N@n_(A_([0,-.3,1.])),.0,.8)[:,None];FG.put('hide|skin',P,F,U*[.5,.6]+[.25,0],W,BRZ*.86*(1-be*.6)+BEL*.55*be,N);VB.place(e,R,s,f'bud{k}_2',f'bud{k}_jaw',eye=EY,fine=120,fangs=TOOTH,tongue=None);VP_=VP;VP=VB;dress(e,R,s,f'bud{k}_2',f'bud{k}_jaw',9+k,1);VP=VP_
# ------------------------------------------------------------------ what the sea has left on him
def scallop(p,o,up,s,bn,col,seed=0):      # a ribbed fan shell
    n,m=13,5;o=n_(A_(o,float));u=n_(up-o*(up@o));w=np.cross(u,o);P=[];C=[]
    for i in range(m):
        t=i/(m-1)
        for j in range(n):x=(j/(n-1)-.5)*2;an=x*1.18;rb=.5+.5*np.cos(j*np.pi);R=s*t*(1-.10*abs(x)**3);P.append(p+w*np.sin(an)*R+u*(np.cos(an)*R-.45*s)+o*s*(.42*np.sin(np.pi*min(1,t*.62+.05))*(1-.55*x*x)+.055*rb*t));C.append(col*(.62+.30*rb+.12*t)*(1-.22*(i%2)))
    P=A_(P);i=np.arange(n*m).reshape(m,n);F=np.vstack([np.c_[i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,:-1].ravel()],np.c_[i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel()]]);N=normals(P,F)
    if (N@o).sum()<0:F=F[:,::-1];N=-N
    FG.put('silk|spike',P,F,None,bn,np.clip(A_(C),0,1.2),N)
def pebble(p,o,s,bn,col,seed,n=60):v,f=boss(1.,n,1.);g=Noise(seed);v=v*(1+.22*g(v,1.8))[:,None];o=n_(A_(o,float));v=v-o*(v@o)[:,None]*.45;FG.put('hide|stone',v*s+p+o*s*.2,f,v[:,:2]*.4,bn,col*(.86+.2*g(v,3.))[:,None],normals(v,f))
FG.tex['stone'].update(size=256)
SHELL=[A_([.98,.62,.40]),A_([.95,.80,.62]),A_([.80,.45,.32])]
def onbody(S,n,q,a,th):p,o,t=S.spot(q,a,float(th(q))*.97);return p,o,-t,np.asarray(n.weigh([q],B)[0])
wt=lambda w,k:np.repeat(w[None],k,0)
if STAR>1:
    big=[(.80,2.2),(.835,1.75),(.865,2.35),(.60,1.3),(.655,1.7),(.70,1.45),(.50,1.2)] if STAR==2 else [(.90,1.9),(.875,2.15),(.915,1.6),(.66,1.4),(.74,1.55),(.55,1.3),(.46,1.6),(.80,1.8)]
    for k,(q,an) in enumerate(big):
        for sg in ((1,) if k%3 else (1,-1)):p,o,u,w=onbody(S,TR,L*q,an*sg,thick);scallop(p,o,u,.115*(1.15 if STAR==2 else 1.)*rg.uniform(.75,1.15),wt(w,65),SHELL[k%3])
    for k in range({2:34,3:26}[STAR]):q=L*rg.uniform(.36,.93);p,o,u,w=onbody(S,TR,q,rg.uniform(.5,2.3)*rg.choice([1,-1]),thick);v0=len(boss(1.,60,1.)[0]);pebble(p,o,rg.uniform(.022,.05),wt(w,v0),(A_([1.02,1.,.94]) if (STAR==2 and k%3) else SHELL[k%3]*.95),k)
    for i,n in enumerate(NECKS):
        for k in range(5 if STAR==2 else 2):q=n.S.L*rg.uniform(.55,.93);p,o,u,w=onbody(n.S,n,q,rg.uniform(.5,1.5)*rg.choice([1,-1]),nthick(n));pebble(p,o,rg.uniform(.022,.040),wt(w,v0),(A_([1.02,1.,.94]) if (STAR==2 and k%2) else SHELL[k%3]),50+k+9*i)
if STAR==2:      # brine hanging from him
    for i,n in enumerate(NECKS):
        for k in range(5):q=n.S.L*rg.uniform(.50,.86);p,o,u,w=onbody(n.S,n,q,np.pi+rg.uniform(-.5,.5),nthick(n));l=rg.uniform(.05,.13);spike(p,[0,-1,0],l,.011,wt(w,16),A_([.95,.97,.95]))
if STAR==3:
    # ---------------------------------------------------------- a mane like a breaking wave: a sheet of water down each neck, torn to foam along its edge
    w_,h_=1024,256;r=np.random.default_rng(4);y,x=np.mgrid[0:h_,0:w_];x=x/w_;y=1-y/h_;gw=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(h_,w_)),s_,mode='wrap'));xs=x*13+.55*y**1.5*3.2;cur=.40+.44*(xs%1)**1.3;cur=cur*(1+.10*np.sin(x*tau*5))-.05*gw((2,7))-.03*gw(1.6)*(y>.3);al=(y<cur)*1.;d=np.clip((cur-y)/.22,0,1);st=gw((9,2.2));foam=(1-smooth(d,.05,.55))*smooth(y,.18,.45);foam=np.clip(foam+.55*smooth(st+.5*gw(2),.9,1.8)*smooth(y,.3,.7),0,1)[...,None]
    c=A_([.10,.40,.40])*(1-y[...,None])+A_([.30,.86,.80])*y[...,None];c=c*(1+.20*st[...,None]);c=c*(1-foam)+A_([.74,.90,.88])*foam;save(np.dstack([np.clip(c,0,1),al]),FG.tag+'-mane-c.png');save(np.clip(c*A_([.14,.30,.28])*(.4+.6*y[...,None]),0,1),FG.tag+'-mane-e.png');gx,gy=np.gradient(st*1.2+foam[...,0]*3,axis=1)*.5,np.gradient(st*1.2+foam[...,0]*3,axis=0)*.5;z=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),FG.tag+'-mane-n.png');FG.tex['mane']=dict(c=FG.tag+'-mane-c.png',e=FG.tag+'-mane-e.png',n=FG.tag+'-mane-n.png',rough=.30,metal=0,mask=1,two=1,size=768,bumps=512)
    for i,n in enumerate(NECKS):
        S1=n.S;VP.X=lambda p,at=J[n.pre+'head'],R=n.R0:at+(np.asarray(p,float)*VP.SQ*HS)@R.T;q=np.linspace(S1.L*.40,S1.L-.02,17);C=[];O=[];W=[]
        for z in q:p,o,t=S1.spot(z,0,float(nthick(n)(z))*.80);C.append(p);O.append(n_(o+t*.55));W.append(n.weigh([z],B)[0])
        for p,o in (((0,.17,-.18),(0,1,-.55)),((0,.20,-.03),(0,1,-.50)),((0,.19,.12),(0,1,-.45)),((0,.15,.25),(0,.8,-.6))):C.append(VP.X(p));O.append(n_(n.R0@A_(o,float)));e=np.zeros(len(B));e[B.index(n.pre+'head')]=1;W.append(e)
        C,O,W=A_(C),A_(O),A_(W);m=len(C);u=np.linspace(0,1,m);T=n_(np.gradient(C,axis=0));X_=n_(np.cross(T,O));hh=.42*np.interp(u,[0,.25,.6,.85,1],[.35,.8,1.,1.05,.62])
        for sg in (1,-1,0):
            P=[];Uv=[];WW=[]
            for k,v in enumerate((0,.34,.68,1.)):cu=X_*(sg*(.018+.085*v**1.4))+np.sin(u*17+i*2+k*.6)[:,None]*X_*.030*v;P.append(C+O*(hh*v)[:,None]+cu-T*(hh*.30*v*v)[:,None]);Uv.append(np.c_[u*.82+.31*i+.17*sg,np.full(m,1-v*.985-.005)]);WW.append(W)
            P=np.vstack(P);j=np.arange(4*m).reshape(4,m);F=np.vstack([np.c_[j[:-1,:-1].ravel(),j[:-1,1:].ravel(),j[1:,:-1].ravel()],np.c_[j[:-1,1:].ravel(),j[1:,1:].ravel(),j[1:,:-1].ravel()]]);N=n_(np.tile(X_*(sg or .3),(4,1))+np.tile(O,(4,1))*.6);nn=normals(P,F)
            if (nn*N).sum()<0:F=F[:,::-1]
            FG.put('silk|mane',P,F,np.vstack(Uv),np.vstack(WW),np.ones(3),N)
    now('manes')
    # ---------------------------------------------------------- the wrecks: planks on ribs, torn open
    def ship(place,bn,Lh,W2,Hh,seed,mast=True,rows=8,left=(0,1)):
        lay=place;place=lambda p:(lambda q:np.c_[q[:,0],np.maximum(q[:,1],-.012),q[:,2]])(lay(p))      # nothing of her goes under the ground, or he would be lifted off it
        g=np.random.default_rng(seed);wood=[A_([.66,.42,.24]),A_([.52,.33,.20]),A_([.74,.50,.29]),A_([.40,.27,.18])]
        def hull(u,v,sg):half=W2*np.clip(1-u**2.6,0,1)**.62*(.30+.70*v**.55);return A_([sg*half,Hh*(v**1.35+.42*u**3*v+.10*u**2),u*Lh])
        def plank(pts,nor,w,th,c):
            pts=A_(pts);nor=n_(A_(nor));T=n_(np.gradient(pts,axis=0));B_=n_(np.cross(T,nor));P=[];n=len(pts)
            for a,b in ((-1,-1),(1,-1),(1,1),(-1,1)):P.append(pts+B_*a*w/2+nor*b*th/2)
            P=np.vstack(P);F=[]
            for k in range(4):F+=[t for i in range(n-1) for t in ((k*n+i,k*n+i+1,(k+1)%4*n+i),(k*n+i+1,(k+1)%4*n+i+1,(k+1)%4*n+i))]
            F+=[(0,n,2*n),(0,2*n,3*n),(n-1,3*n-1,2*n-1),(n-1,4*n-1,3*n-1)];F=A_(F);Q=place(P[F].reshape(-1,3));f=np.arange(len(Q)).reshape(-1,3);N=np.repeat(n_(np.cross(Q[f[:,1]]-Q[f[:,0]],Q[f[:,2]]-Q[f[:,0]])),3,0);ce=place(np.repeat(pts.mean(0)[None],2,0))[0];cen=np.repeat(place(pts)[np.minimum(np.repeat((F%n).min(1),1),n-1)],3,0)
            s_=np.sign(((Q-cen)*N).reshape(-1,3,3).sum((1,2)));bad=s_<0;f[bad]=f[bad][:,::-1];N=N*np.repeat(np.where(bad,-1,1),3)[:,None];k_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))];uv=np.c_[np.tile(k_,4)*1.3,np.repeat([0,.12,.16,.28],n)][F].reshape(-1,2)+g.random(2);FG.put('hide|plank',Q,f,uv,bn,c,N)
        for sg in (1,-1):
            for k in range(rows):
                v0=(k+.55)/rows;a,b=g.uniform(-.55,-.15),1.-.02*k/rows;holes=g.random()<.30;runs=[(a,b)] if not holes else [(a,g.uniform(.1,.3)),(g.uniform(.45,.6),b)]
                for a_,b_ in runs:
                    u=np.linspace(a_,b_,8);uu=np.clip(u,0,1)*1.+np.minimum(u,0);p=[hull(max(z,0),v0+.0,sg)+A_([0,0,min(z,0)*Lh]) for z in uu];e=[hull(max(z,0),min(v0+.06,1),sg)-hull(max(z,0),v0-.06,sg) for z in uu];T=np.gradient(A_(p),axis=0);no=np.cross(T,A_(e))*sg;p=A_(p)+n_(no)*g.uniform(-.004,.008);plank(p,no,Hh/rows*1.08*(1+.0*k),.022,wood[g.integers(4)]*g.uniform(.8,1.1))
            for z in np.linspace(-.35,.8,7):      # ribs standing up out of the break
                top=1.+g.uniform(.02,.30)*(z<.35);p=[hull(max(z,0),v,sg)*[.93,1,1]+A_([0,0,min(z,0)*Lh]) for v in np.linspace(.12,top if top<1.01 else 1.,5)]+([hull(max(z,0),1.,sg)*[.93,1,1]+A_([0,(top-1)*Hh,min(z,0)*Lh])] if top>1.01 else []);p=A_(p);no=np.tile([[sg*1.,.2,0]],(len(p),1));plank(p,no,.040,.034,wood[3]*g.uniform(.9,1.2))
            u=np.linspace(-.05,1.,9);plank([hull(max(z,0),1.,sg)+[0,.018,min(z,0)*Lh] for z in u],np.tile([[sg*1.,.1,0.]],(9,1)),.050,.045,wood[2]*.95)
        st=A_([hull(1.,v,1)*[0,1,1]+[0,0,.02] for v in np.linspace(.0,1.,7)]+[hull(1.,1.,1)*[0,1,1]+[0,.16*Hh/.4,.05],hull(1.,1.,1)*[0,1,1]+[0,.34*Hh/.4,.03]]);plank(st,np.tile([[0,.2,1.]],(9,1)),.052,.070,wood[0]*.9)
        for z in np.linspace(.0,.6,5):w=hull(z,.86,1)[0]*.96;y=hull(z,.86,1)[1];plank([[-w,y,z*Lh],[-w*.3,y+g.uniform(-.02,.02),z*Lh+g.uniform(-.02,.02)],[w*g.uniform(.0,1.),y+g.uniform(-.09,.02),z*Lh]],np.tile([[0,1.,0]],(3,1)),.075,.018,wood[g.integers(4)]*.85)
        if mast:
            m0,m1=A_([0,.10,.12*Lh]),A_([.10,Hh*1.0+.62,-.10*Lh]);C=np.linspace(m0,m1,8);P,F,U,N=tube(C,np.interp(np.linspace(0,1,8),[0,.9,1],[.030,.022,.010]),7);Q=place(P);FG.put('hide|plank',Q,F,U*[.5,2],bn,wood[1]*.95,normals(Q,F));y=C[6];C2=A_([y+[-.30,-.04,.05],y+[0,.02,.03],y+[.24,.10,-.02]]);P,F,U,N=tube(C2,[.012,.018,.010],6);Q=place(P);FG.put('hide|plank',Q,F,U*[.5,1],bn,wood[3],normals(Q,F))
            for e in (hull(.95,1.,1)*[0,1,1]+[0,.1,0],hull(.4,1.,1),hull(.4,1.,-1)):a_=C[6];C2=bez([a_,(a_+e)/2-[0,.12,0],e],9);P,F,U,N=tube(C2,np.full(9,.006),4);Q=place(P);FG.put('hide|plank',Q,F,U*[.3,3],bn,A_([.52,.43,.30]),normals(Q,F))
    n=512;r=np.random.default_rng(12);y,x=np.mgrid[0:n,0:n]/n;gg=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(n,n)),s_,mode='wrap'));gr=gg((1.1,38))+.5*gg((.7,16));bd=np.minimum((y*n/36)%1,1-(y*n/36)%1);H_=gr*.6;c=(.74+.13*gr+.10*gg((6,60)))[...,None]*A_([1.,.97,.93])*(1-.25*smooth(gg((2,24)),1.,2.))[...,None];gx,gy=np.gradient(H_,axis=1)*.6,np.gradient(H_,axis=0)*.6;z=1/np.sqrt(1+gx**2+gy**2);save(np.clip(c,0,1),FG.tag+'-plank-c.png');save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),FG.tag+'-plank-n.png');FG.tex['plank']=dict(c=FG.tag+'-plank-c.png',n=FG.tag+'-plank-n.png',rough=.85,metal=0,size=384,bumps=384)
    R1=eu((-30,72,-12));ship(lambda p:p@R1.T+A_([.44,.07,.30]),'ship',1.16,.27,.50,3);R2=eu((-10,-60,14));ship(lambda p:p@R2.T+A_([-.26,.10,.18]),'wreck',.40,.17,.30,6,mast=True,rows=5);now('ships')
    # ---------------------------------------------------------- weed
    FG.tex['weed']=dict(rough=.55,metal=0,two=1)
    for k in range(17):
        nk=k>=13;n=NECKS[(k-13)%7] if nk else TR;S1=n.S;th=nthick(n) if nk else thick;q=S1.L*(rg.uniform(.45,.7) if nk else rg.uniform(.36,.90));an=rg.uniform(1.1,2.0)*rg.choice([1,-1]);p,o,u,w=onbody(S1,n,q,an,th);l=rg.uniform(.22,.46);l=min(l,max(.12,p[1]-.02));m=7;t=np.linspace(0,1,m)
        for j in range(3):
            o2=n_(o*[1,.1,1]);C=p+o*.012+np.outer(t,[0,-l*rg.uniform(.6,1.),0])+np.outer(np.sin(t*rg.uniform(4,7)+j*2)*.02+np.sqrt(t)*.030,o2)+np.outer(np.sin(t*5+j)*.022+(j-1)*.035,np.cross(o2,UP));wd=rg.uniform(.014,.026)*(1-t)**.4*(1+.35*np.sin(t*19+j));sd=np.cross(o2,UP);P=np.vstack([C-sd*wd[:,None],C+o2*.006,C+sd*wd[:,None]]);i_=np.arange(3*m).reshape(3,m);F=np.vstack([np.c_[i_[:-1,:-1].ravel(),i_[:-1,1:].ravel(),i_[1:,:-1].ravel()],np.c_[i_[:-1,1:].ravel(),i_[1:,1:].ravel(),i_[1:,:-1].ravel()]]);N=normals(P,F)
            if (N@o2).sum()<0:F=F[:,::-1];N=-N
            P[:,1]=np.maximum(P[:,1],-.01);FG.put('silk|weed',P,F,None,wt(w,len(P)),np.clip(A_([.40,.42,.10])*(.6+.6*rg.random())*np.tile(1-.35*t,3)[:,None]*A_([1,1,1.]),0,1),N)
if not os.environ.get('QUICK'):settle(FG,skip=('eye','mane','spike','bone','weed'),floor=.38,cast=lambda k:'mane' not in k);now('settled')
[FG.tex[k].update(q=80,nq=76) for k in ('skin','head','bud','plank') if k in FG.tex];FG.out();json.dump(dict(up=UPS,order=B),open(FG.tag+'-bones.json','w'));dump=lambda s:dict(pre=s.pre,base=s.base,out=s.out,head=s.head,look=s.look,r=s.r,L=s.L,n=len(s.names)-1,a=s.a,b=s.b)
pickle.dump(dict(trunk=dump(TR),necks=[dump(n) for n in NECKS],H=None if STAR==1 else H,top=None if STAR==1 else TOP,bq=None if STAR==1 else bq,buds=None if STAR>1 else [(b[5],b[2]) for b in BUDS]),open(FG.tag+'-line.pkl','wb'));now('done')
