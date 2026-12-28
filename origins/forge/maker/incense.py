# The Incense Serpents (Sheba): one on a twig, three in a frankincense tree, seven round a burning altar. python incense.py STAR      (QUICK=1 leaves out the soft shading)
# Every serpent shares one picture of scales, one head and one sheet of wings; its colour is painted on the corners. So seven cost little more than one.
import bpy,sys,os,time,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from serpent import *
from gear import *
from scipy.spatial import ConvexHull
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True)
N1,N2,N3=Noise(5),Noise(13),Noise(29);A_=np.array;tau=2*np.pi
OCHRE,GREEN,RED=(A_([1.25,.84,.30]),A_([1.,.86,.58])),(A_([.27,.60,.24]),A_([.80,.88,.50])),(A_([.88,.17,.13]),A_([1.,.60,.42]))
SAND=(A_([1.45,1.06,.54]),A_([1.,.88,.66]))
def ry(d):a=np.radians(d);return A_([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]])
def rx(d):a=np.radians(d);return A_([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]])
# ------------------------------------------------------------------ who they are. axis: what each winds round, bottom to top; thick: how thick that is; r: the serpent's own thickness
def snake(pre,tint,cell,axis,thick,turns,at,r,head,look,hs,wing,neck=4,coils=3,hand=1,nod=0,a=.42,b=.34,wu=.10):return dict(locals())
if STAR==1:
    STEM=[[0,0,0],[.015,.22,.01],[-.015,.45,-.01],[.01,.68,0],[0,.90,-.02],[.03,1.10,-.03]]
    WHO=[snake('a_',SAND,0,STEM[:-1],lambda u:.040-.008*u,2.35,2.2,.098,[.02,1.17,.36],0,.50,.80,neck=5,coils=4,nod=6,a=.38,b=.34)]
if STAR==2:
    STEM=[[.02,0,0],[0,.24,0],[-.07,.52,-.02],[-.17,.82,-.02],[-.20,1.12,-.03],[-.15,1.40,-.05]]
    BOUGH=[[.0,.26,-.03],[.16,.50,-.09],[.28,.78,-.11],[.30,1.05,-.11],[.38,1.24,-.12]]
    FORE=[[.06,.02,.10],[.16,.22,.17],[.23,.46,.19],[.24,.66,.18]]
    WHO=[snake('a_',OCHRE,1,STEM[1:],lambda u:.105-.050*u,1.9,1.6,.098,[-.25,1.86,.30],-12,.46,.74,nod=4,wu=.08),
         snake('b_',GREEN,2,BOUGH,lambda u:.070-.025*u,1.75,3.4,.086,[.44,1.62,.22],20,.41,.60,hand=-1,nod=4,wu=.08),
         snake('c_',RED,3,FORE,lambda u:.070-.030*u,1.55,.6,.086,[.30,1.06,.56],8,.41,.60,nod=6,a=.30,b=.26,wu=.10)]
if STAR==3:
    side=lambda m,z=0:[[m*.44,.34,.04+z],[m*.44,.60,.02+z],[m*.47,.85,z],[m*.53,1.06,-.02+z],[m*.52,1.24,-.03+z]]
    WHO=[snake('a_',RED,3,[[0,.10,-.40],[.02,.50,-.42],[-.02,.90,-.42],[0,1.22,-.36]],lambda u:.03,1.3,0.,.098,[0,2.36,.06],0,.50,1.05,nod=8,a=.40,b=.24,wu=.30)]
    for m,k in ((1,'l'),(-1,'r')):
        WHO+=[snake(k+'1_',GREEN,2,side(m),lambda u:.052,1.15,.4*m+(np.pi if m<0 else 0),.088,[m*.86,2.02,.14],m*42,.42,.60,hand=m,nod=2,a=.46,b=.34,wu=.34),
              snake(k+'2_',OCHRE,1,side(m),lambda u:.052,1.25,.4*m+2.09*m+(np.pi if m<0 else 0),.088,[m*1.04,1.56,.28],m*46,.42,.56,hand=m,nod=2,a=.34,b=.36,wu=.40),
              snake(k+'3_',RED,3,side(m),lambda u:.052,1.10,.4*m+4.19*m+(np.pi if m<0 else 0),.084,[m*.90,1.12,.50],m*36,.40,.46,hand=m,nod=4,a=.24,b=.34,wu=.40)]
# ------------------------------------------------------------------ each one's line, back and bones
B=['root','hips'];UPS={'root':None,'hips':'root'};J={'root':np.zeros(3),'hips':np.zeros(3)}
def wind(w):
    A=curve(w['axis'],200);T=n_(np.gradient(A,axis=0));f=frame(T,A_([1.,0,0]));u=np.linspace(0,1,200);R=A_([w['thick'](x) for x in u])+w['r']*(.35+.60*smooth(u,0,.35));th=w['at']+w['hand']*tau*w['turns']*u;e=A_([p for p,q in f]);g=A_([q for p,q in f])
    O=np.cos(th)[:,None]*e+np.sin(th)[:,None]*g;P=A+R[:,None]*O;l=ry(w['look'])@rx(w['nod'])@A_([0,0,1.]);t=n_(P[-1]-P[-4]);H=A_(w['head'],float);z=bez([P[-1],P[-1]+t*w['a'],H-l*w['b'],H],80)
    C=np.vstack([P,z[1:]]);return C,A,T,O,H
for w in WHO:
    C,A,T,O,H=wind(w);k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];hip=k[199];S=Serpent(C,hip,w['neck'],w['coils'],w['pre']);w['S']=S;pre=w['pre'];w['Rh']=ry(w['look'])@rx(w['nod']*.4)
    # his back faces out from what he winds round, then comes round to face up behind his head
    want=np.stack([np.interp(S.t,k[:200],O[:,i]) for i in range(3)],1);f=smooth(S.t,hip-.02,S.L-.10)[:,None];up=w['Rh']@A_([0,1.,0]);D=n_(want*(1-f)+up*f*1.15);D=n_(D-S.T*(D*S.T).sum(1,keepdims=True));S.D=n_(nd.gaussian_filter1d(D,6,axis=0));S.D=n_(S.D-S.T*(S.D*S.T).sum(1,keepdims=True))
    n=w['coils'];names=[f'{pre}coil_{i+1}' for i in range(n)]+[f'{pre}neck_{i+1}' for i in range(w['neck']-1)]+[pre+'head'];w['names']=names;w['cuts']=np.r_[np.linspace(0,hip,n+1)[:-1],np.linspace(hip,S.L,w['neck'])];w['turn']=[]
    for i in range(n):q=int((i+.5)/n*199);B.append(names[i]);UPS[names[i]]='hips';J[names[i]]=A[q].copy();w['turn'].append(T[q])
    p=names[n-1]
    for i,b in enumerate(names[n:]):B.append(b);UPS[b]=p;J[b]=S.at(w['cuts'][n+i]) if b!=pre+'head' else S.at(S.L);p=b
    B.append(pre+'jaw');UPS[pre+'jaw']=pre+'head';J[pre+'jaw']=J[pre+'head']+w['Rh']@(A_([0,-.07,-.05])*w['hs'])
    w['ws']=hip+(S.L-hip)*w['wu'];i=n+int(np.searchsorted(w['cuts'][n:],w['ws'],side='right'))-1;w['wp']=names[min(i,len(names)-2)]
def lay(w,q):      # which bones hold a place that far along him
    q=np.asarray(q,float);W=np.zeros((len(q),len(B)));c=w['cuts'];n=len(c);idx=[B.index(x) for x in w['names']];i=np.clip(np.searchsorted(c,q,side='right')-1,0,n-1);h=.5*np.r_[np.diff(c),c[-1]-c[-2]].min()*.95
    W[np.arange(len(q)),[idx[j] for j in i]]=1.
    for j in range(1,n):
        near=np.abs(q-c[j])<h;f=smooth(q[near],c[j]-h,c[j]+h);W[near]=0;W[near,idx[j]]=f;W[near,idx[j-1]]=1-f
    return W
# wings: where they leave him, and which way they go
for w in WHO:
    S=w['S'];q=w['ws'];r=w['r'];p,o,t=S.spot(q,0,r*.72);Y=w['Rh'];
    for m,k in ((1,'L'),(-1,'R')):
        Yw=ry(w['look']*.25);s_=Yw@A_([m*1.,0,0]);bk=Yw@A_([0,0,-1.]);out=n_(s_*.92+UP*.52+bk*.50);root=S.at(q)+n_(s_*.62+bk*.75)*r*.74;w[k]=(root,out)
        for i in (1,2):b=f"{w['pre']}wing_{k}{i}";B.append(b);UPS[b]=w['wp'] if i==1 else f"{w['pre']}wing_{k}1";J[b]=root+(out*w['wing']*.42 if i==2 else 0)
if STAR==3:B.append('fire');UPS['fire']='hips';J['fire']=A_([0,1.06,0.]);[(B.append(f'smoke_{i}'),UPS.__setitem__(f'smoke_{i}','fire' if i==1 else f'smoke_{i-1}'),J.__setitem__(f'smoke_{i}',A_([0,1.10+.24*(i-1),0]))) for i in (1,2,3)]
print(len(B),'bones')
FG=Figure(f'in{STAR}',B,J);SM=Smith(FG,B,1.4);stuffs(FG.tex,seed=9,tarnish=.4,tag=FG.tag+'-');FG.tex['stone'].update(rough=.88,bump=1.1)
# ------------------------------------------------------------------ one small picture of scales, near white: each serpent's colour is laid over it
def tone(K,a,I,y,x):
    t=smooth(a+.06*I[...,0],.10,.60)[...,None];c=A_([.46,.44,.42])*(1-t)+A_([.80,.78,.74])*t;d=(smooth(I[...,1],.9,1.7)*.5*(a<.7))[...,None];c=c*(1-d*.55)
    c=c*(.58+.60*y[...,None])*(1+.10*I[...,2:3])+(smooth(y,.6,.97)*(1-.5*x))[...,None]*A_([.16,.13,.09]);b=A_([.86,.82,.76])*(1+.07*I[...,0:1])*(.50+.55*smooth(y,.15,.9)[...,None])*(1-.32*smooth(x,.55,1.)[...,None]);return np.where((K==2)[...,None],b,c)
FG.tex['skin']=scales(FG.tag+'-skin',768,768,back=13,rows=12,belly=.150,tone=tone,rough=(.28,.56),deep=1.25,keel=.6,scute=1.4);FG.tex['skin'].update(size=640 if STAR<3 else 512,bumps=640 if STAR<3 else 512,shine=256);now('scales')
def thick(w):
    S=w['S'];hip,L,r=S.hip,S.L,w['r'];return lambda s:r*np.where(np.asarray(s)<hip,np.interp(np.asarray(s,float)/hip,[0,.06,.18,.38,.62,1.],[.10,.24,.50,.80,.98,1.04]),np.interp((np.asarray(s,float)-hip)/(L-hip),[0,.18,.45,.8,1.],[1.04,1.02,.90,.78,.76]))
for w in WHO:
    S=w['S'];r_=thick(w);w['r_']=r_;V,F,U,q,a,N=S.skin(r_,sides={1:26,2:22,3:17}[STAR],ring={1:.20,2:.24,3:.30}[STAR],s0=.008,s1=S.L+.01);bk,be=w['tint'];t=smooth(np.abs(a)/np.pi,.52,.80)[:,None];c=bk*(1-t)+be*t
    band=smooth(np.sin(q/w['r']*1.15+1.3*N1(V,3.)),-.15,.75)*smooth(-np.abs(a),-2.0,-.9);c=c*(1-.34*band)[:,None]*(.94+.10*N1(V,6.)+.05*N2(V,17.))[:,None];FG.put('hide|skin',V,F,U*[1,1.25],lay(w,q),np.clip(c,0,1),N)
now('bodies')
# ------------------------------------------------------------------ one head for all, borrowed in shape from Illuyanka and made slimmer and finer
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'illuyanka.py')).read();ns=dict(np=np,smooth=smooth,ell=ell,join=join,cut=cut,path=path,f4=f4,STAR=1);exec(src[src.index('def fold(p)'):src.index("_c=f'/tmp/")],ns);skull,under,lip=ns['skull'],ns['under'],ns['lip']
SQ=A_([.86,.90,1.02]);k_=[(5200,2100),(4200,1700),(3000,1200)][STAR-1];hv,hf=mesh(skull,(-.36,-.30,-.42),(.36,.30,.74),.0095,k_[0]);jv,jf=mesh(under,(-.30,-.36,-.26),(.30,-.02,.68),.0095,k_[1]);now('head carved')
def headpaint(n=768):
    Vs=np.vstack([hv,jv]);Fs=np.vstack([hf,jf+len(hv)]);Nn=np.vstack([normals(hv,hf),normals(jv,jf)]);m,i,uv=unwrap(Vs,Fs,n);isj=(np.arange(len(Vs))>=len(hv))*1.;Q,ok=spread(raster(uv,i,np.c_[Vs[m],Nn[m],isj[m]],n));p=Q[...,:3].reshape(-1,3);nr=n_(Q[...,3:6].reshape(-1,3));jw=Q[...,6].ravel()>.5;ax=np.abs(p[:,0]);z=p[:,2];y=p[:,1];lp=lip(ax,z)
    c_=np.stack([0*z,np.full_like(z,-.105),np.clip(z,-.05,.50)],1);inn=((nr*(c_-p)).sum(1)>.015)&(np.where(jw,p[:,1]>-.19,p[:,1]<.06))&(ax<np.interp(z,[-.1,.3,.55,.62],[.115,.108,.080,.02]))&(z<.60);inn=nd.gaussian_filter(inn.reshape(n,n).astype('f4'),1.).ravel()
    A=[];r=np.random.default_rng(4)
    for V_,F_,jj in ((hv,hf,0),(jv,jf,1)):
        s=scatter(V_,F_,np.ones(len(V_)),.024,5+jj)[0];s=s[~((abs(s[:,1]-lip(abs(s[:,0]),s[:,2]))<.056)&(s[:,2]>-.14))];gap=.036+.040*smooth(s[:,1],.02,.14)*smooth(s[:,2],-.22,.05)+.016*jj;T=cKDTree(s);dead=np.zeros(len(s),bool)
        for k in range(len(s)):
            if not dead[k]:A.append(np.r_[s[k],jj]);l=T.query_ball_point(s[k],gap[k]);dead[l]=True
        t=cKDTree(V_)
        for sg in (1,-1):
            for zz in np.linspace(-.12,.61,11):g=A_([sg*np.interp(zz,[-.14,0,.2,.45,.6,.64],[.29,.28,.215,.165,.135,.09]),lip(.15,zz)+(.028 if not jj else -.030),zz]);A.append(np.r_[V_[t.query(g)[1]],jj])
    A=A_(A);id_,e,_=plates(np.c_[p,jw*.35],A*[1,1,1,.35],None,.13);rr=r.normal(size=(len(A),4))[id_];h=.013*e+.0012*rr[:,3]+.0008*N2(p,28);h=h*(1-inn)
    t=smooth(-y+.02*rr[:,0],-.09,.05)[:,None];c=A_([.46,.44,.41])*(1-t)+A_([.80,.77,.72])*t;d=np.abs(y-lp);t=np.clip((1-smooth(d,.03,.075))*(z>-.20)*.7+smooth(-y,.15,.24)*jw,0,1)[:,None];c=c*(1-t)+A_([1.,.95,.86])*t
    st=(np.exp(-((y-np.interp(z,[-.35,-.05,.24,.45],[.03,.045,.075,.05]))/.034)**2)*smooth(ax,.09,.14)*smooth(-z,-.44,-.30))[:,None]*.80;c=c*(1-st)+A_([.12,.10,.09])*st
    c=c*(.42+.62*e**.8)[:,None]*(1+.09*rr[:,2]+.07*N1(p,5))[:,None];c=c*(1-inn[:,None])+A_([.95,.42,.36])*(.5+.5*smooth(z,-.05,.35))[:,None]*inn[:,None]
    X=Q[...,:3]*.45;f=FG.tag+'-head';save(np.clip(c,0,1).reshape(n,n,3),f+'-c.png');save(height_normal(h.reshape(n,n)*.45,X,1.15),f+'-n.png');save(np.stack([np.ones(n*n),np.clip(.30+.30*(1-e)-.10*inn,.12,.9),np.zeros(n*n)],-1).reshape(n,n,3),f+'-s.png');FG.tex['head']=dict(c=f+'-c.png',n=f+'-n.png',s=f+'-s.png',rough=1,metal=0,size=512,bumps=512,shine=256,q=90);return Vs[m],i,uv,Nn[m],isj[m]>.5
HV,HF,HU,HN,HJ=headpaint();now('head painted')
FG.tex['eye']=dict(rough=.10,metal=0,glow=[.20,.10,.012]);FG.tex['bone']=dict(rough=.32,metal=0)
bb,bq=boss(1.,{1:300,2:200,3:130}[STAR],1.)
for w in WHO:
    pre=w['pre'];hs=w['hs'];Rh=w['Rh'];O=J[pre+'head'];X=lambda p:O+(np.asarray(p,float)*SQ*hs)@Rh.T;bk,be=w['tint'];t=np.clip(smooth(-HV[:,1],.0,.14)+HJ*.5,0,1)[:,None];W=np.where(HJ[:,None],FG.bone(pre+'jaw',1),FG.bone(pre+'head',1));FG.put('hide|head',X(HV),HF,HU,W,np.clip((bk*(1-t)+be*t)*1.02,0,1),n_((HN/SQ)@Rh.T))
    for m in (1,-1):
        c=X([m*.146,.066,.238]);R=.060*hs;z=n_(Rh@A_([m*.72,.10,.60]));xx=n_(np.cross(UP,z));yy=np.cross(z,xx);q=bb;u,v,s=q@xx,q@yy,q@z;t=np.hypot(u,v);g=np.where((s<.60)[:,None],G_(24,16,12),np.where((t>.72)[:,None],G_(96,52,16),G_(240,160,40)));FG.put('silk|eye',bb*R+c,bq,None,pre+'head',g,q)
        k=7;g=np.linspace(-.62,.62,k);P_=np.vstack([(xx*(e*.20*np.sqrt(max(0,1-(h/.625)**2)))+yy*h+z*np.sqrt(max(0,1-h*h-(e*.2)**2)))*R*1.015+c for h in g for e in (-1,0,1)]).reshape(-1,3);f=A_([t for i in range(k-1) for j in (0,1) for t in ((i*3+j,i*3+j+1,i*3+j+3),(i*3+j+1,i*3+j+4,i*3+j+3))]);FG.put('silk|bone',P_,f,None,pre+'head',G_(9,6,5),n_(P_-c))
        for a_,b_,rr,bn in (([m*.108,-.070,.505],[m*.110,-.165,.490],.021,'head'),([m*.070,-.130,.520],[m*.072,-.070,.530],.015,'jaw')):P_,f,uu,nn=tube(bez([X(a_),X((A_(a_)+b_)/2+[0,0,.02]),X(b_)],5),hs*rr*A_([1.,.95,.75,.45,.05]),6);FG.put('silk|bone',P_,f,None,pre+bn,G_(214,192,140),nn)
    q=bez([X([0,-.120,.42]),X([0,-.115,.66]),X([0,-.15,.80])],7);P_,f,uu,nn=tube(q,hs*np.linspace(.030,.018,7),6,None,.45,u0=Rh@A_([1.,0,0]));FG.put('silk|bone',P_,f,None,pre+'jaw',G_(120,30,34),nn)
    for m in (1,-1):P_,f,uu,nn=tube(bez([X([0,-.147,.79]),X([m*.02,-.16,.86]),X([m*.085,-.15,.97])],5),hs*np.linspace(.017,.004,5),5);FG.put('silk|bone',P_,f,None,pre+'jaw',G_(92,20,28),nn)
now('faces')
# ------------------------------------------------------------------ wings like stained glass: a sheet with a fore wing and a hind wing in each of four colours
FL,HL=2.25,1.50      # length to breadth
CELLS=1 if STAR==1 else 4      # one star has only the first colour
def wingpic():
    N=2048;row=N//4;M=row*CELLS;im=np.zeros((M,N,4),'f4');em=np.zeros((M,N,3),'f4');nm=np.zeros((M,N,2),'f4')
    PAN=[[(.86,.70,.42),(.70,.66,.46),(.52,.58,.46),(.92,.80,.56)],[(.95,.52,.10),(.86,.36,.06),(.98,.68,.22),(.74,.28,.05)],[(.44,.58,.20),(.26,.46,.18),(.62,.68,.32),(.20,.38,.20)],[(.88,.16,.07),(.70,.07,.06),(.95,.34,.12),(.56,.05,.07)]]
    for c in range(CELLS):
        for kind,(x0,wd,asp) in enumerate(((0,1190,FL),(1200,840,HL))):
            h=row;r=np.random.default_rng(31+kind);Y,X=np.mgrid[0:h,0:wd].astype('f4');x=X/wd;y=1-Y/h      # x out from him, y up to the leading edge
            top=(lambda q:.70+.27*np.sin(np.clip(q/.86,0,1)*np.pi*.62)-.30*smooth(q,.80,1.)**1.5) if kind==0 else (lambda q:.60+.34*np.sin(np.clip(q/.8,0,1)*np.pi*.6)-.42*smooth(q,.62,1.)**1.4)
            n=7 if kind==0 else 6;tip=1. if kind==0 else .98
            # veins fan out from the root to points round the trailing edge; between each two the edge bows out
            root=A_([.0,.62]);ang=np.linspace(0,1,n+1);ends=[];
            for i,f in enumerate(ang):ends.append((np.array([.985,.66]) if kind==0 else np.array([.97,.52]))*(1-f)+0) if f==0 else ends.append(A_([.97*(1-f)**.80+.06*f+.10*np.sin(f*np.pi),.60-.60*np.sin(min(1,f*1.12)*np.pi*.5)**1.0+.10*smooth(A_(f),.82,1.)]) if kind==0 else A_([.95*(1-f)**.70+.05*f+.12*np.sin(f*np.pi),.50-.50*np.sin(min(1,f*1.15)*np.pi*.5)+.08*smooth(A_(f),.85,1.)]))
            S=2;I_=Image.new('L',(wd*S//2,h*S//2),0);s=S/2;d=ImageDraw.Draw(I_);P2=lambda p:(p[0]*wd*s,(1-p[1])*h*s);edge=[P2((q,top(q))) for q in np.linspace(0,.985 if kind==0 else .97,50)]
            for i in range(n):
                a,b=ends[i],ends[i+1];m=(a+b)/2;o=m-root;o=o/np.linalg.norm(o);L_=np.linalg.norm((b-a)*[wd/h,1]);bw=.055+.10*L_;edge+=[P2((1-t)**2*a+2*t*(1-t)*(m+o*[bw*h/wd*1.6,bw*1.6])+t*t*b) for t in np.linspace(0,1,14)]
            edge.append(P2(root-[0,.06]));d.polygon(edge,fill=255);al=np.asarray(I_)>128;V=Image.new('L',I_.size,0);d=ImageDraw.Draw(V)
            def vein(p,q,bow,w0,w1,fill=255):
                m=(p+q)/2+A_([0,bow]);pts=[(1-t)**2*p+2*t*(1-t)*m+t*t*q for t in np.linspace(0,1,24)]
                for j in range(23):d.line([P2(pts[j]),P2(pts[j+1])],fill=fill,width=max(1,int(w0+(w1-w0)*j/22)))
                return pts
            R=[vein(root,e,.10*(1-i/n)-.02,13,5) for i,e in enumerate(ends)]
            for q in (.17,.29,.41,.52,.62,.72,.81,.89):      # small panes along the leading edge
                j=int(np.argmin([abs(p[0]-q-.03) for p in R[0]]));e_=A_([q,top(q)])
                if e_[1]-R[0][j][1]>.03:vein(A_(R[0][j]),e_,0,5,4)
            for i in range(n):      # rungs between the ribs: a long pane near him, smaller ones toward the edge
                for f in (.36,.55,.70,.83,.93)[:5 if kind==0 else 4]:
                    j=int(23*(f+r.uniform(-.05,.05)));j2=int(np.clip(23*(f+r.uniform(-.09,.09)),1,23));vein(A_(R[i][j]),A_(R[i+1][j2]),r.uniform(-.02,.02),5,4)
                    if f>.5 and r.random()<.6:m=(A_(R[i][j])+A_(R[i+1][j2]))/2;j3=min(23,j+4);vein(m,(A_(R[i][j3])+A_(R[i+1][min(23,j2+4)]))/2,0,4,3)
            v=np.asarray(V)>100;rim=nd.distance_transform_edt(al)<8;line=(v|rim)&al;dv=nd.distance_transform_edt(~line);lab,k=nd.label(al&~line);pv=r.random((k+1,3));pal=A_(PAN[c]);w=nd.gaussian_filter(r.normal(size=(h,wd)),14);w=w/w.std()
            ci=(pv[:,0]*4).astype(int);col=pal[ci][lab]*(.70+.55*pv[:,1])[lab][...,None];col=col*(.62+.60*np.clip(dv/26,0,1))[...,None]*(1+.10*w)[...,None];fade=smooth(x,.0,.30)[...,None];col=col*(.55+.45*fade)      # each pane brighter at its middle, all darker near his back
            vc=A_([.20,.115,.05])*(1+.8*smooth(nd.gaussian_filter(line.astype('f4'),1.5),.6,1.)[...,None]);gold=(rim&al)[...,None]*A_([.42,.26,.08]);cc=np.where(line[...,None],vc+gold,col);H=np.maximum(0,1-dv/7)*5+np.where(line,2.,0)-np.clip(1-dv/20,0,1)*0+.6*w*.3;H=nd.gaussian_filter(H,1.4)
            y0=c*row;im[y0:y0+h,x0:x0+wd,:3]=cc;im[y0:y0+h,x0:x0+wd,3]=al;em[y0:y0+h,x0:x0+wd]=np.where(line[...,None],cc*.10,cc**1.25*.52);nm[y0:y0+h,x0:x0+wd]=np.stack([np.gradient(H,axis=1),np.gradient(H,axis=0)],-1)*.55
            _,ix=nd.distance_transform_edt(~al,return_indices=True);sub=im[y0:y0+h,x0:x0+wd,:3];im[y0:y0+h,x0:x0+wd,:3]=sub[ix[0],ix[1]]
    z=1/np.sqrt(1+(nm**2).sum(-1));f=FG.tag+'-wing';half=lambda a,k:np.asarray(a).reshape(M//k,k,N//k,k,-1).mean((1,3));save(half(im,2),f+'-c.png');save(half(em,4),f+'-e.png');save(half(np.stack([-nm[...,0]*z*.5+.5,nm[...,1]*z*.5+.5,z*.5+.5],-1),4),f+'-n.png');FG.tex['wing']=dict(c=f+'-c.png',n=f+'-n.png',e=f+'-e.png',rough=.26,metal=0,mask=1,cut=.5,q=90)
wingpic();now('wings painted')
def wing(w,m,k):
    root,out=w[k];pre=w['pre'];l=w['wing'];Rh=w['Rh'];b1,b2=B.index(pre+f'wing_{k}1'),B.index(pre+f'wing_{k}2');back=ry(w['look']*.25)@A_([0,0,-1.]);dn=n_(-UP+out*(UP@out)+back*.15)
    for kind,(asp,ln,turn,off) in enumerate(((FL,1.,0,0),(HL,.62,-40,.02))):
        nx,ny=(9,6) if STAR<3 else (8,5);u,v=np.meshgrid(np.linspace(0,1,nx),np.linspace(0,1,ny),indexing='ij');L_=l*ln;H_=L_/asp;t=np.radians(turn);o=n_(out*np.cos(t)-dn*np.sin(t));d=n_(dn*np.cos(t)+out*np.sin(t));nr=np.cross(o,d);nr=nr*np.sign(nr@back)
        cam=.10*np.sin(u*np.pi*.9)*L_+.05*L_*np.sin(v*np.pi)*(.3+u)-.10*L_*u*u*(kind==0);P=root+back*(off+.012)*(1 if kind else 0)+o*(u*L_)[...,None]+d*((v-.38)*H_*(.55+.45*smooth(u,0,.25)))[...,None]+nr*cam[...,None];x0,wd=((0,1190),(1200,840))[kind];U=np.stack([(x0+u*wd)/2048,(w['cell']+v*.998+.001)/CELLS],-1).reshape(-1,2);P=P.reshape(-1,3);i=np.arange(nx*ny).reshape(nx,ny);F=np.vstack([np.c_[i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[:-1,1:].ravel()],np.c_[i[:-1,1:].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel()]]);N=normals(P,F)
        if (N*nr).sum()<0:F=F[:,::-1];N=-N
        t=smooth((u*ln).ravel(),.26,.60)*(1 if kind==0 else .6);W=np.zeros((len(P),len(B)));W[:,b1]=1-t;W[:,b2]=t;FG.put('silk|wing',P,F,U,W,np.ones(3),N)
        top=(lambda q:.70+.27*np.sin(np.clip(q/.86,0,1)*np.pi*.62)-.30*smooth(q,.80,1.)**1.5) if kind==0 else (lambda q:.60+.34*np.sin(np.clip(q/.8,0,1)*np.pi*.6)-.42*smooth(q,.62,1.)**1.4)      # a strong rib along the leading edge, so it is not a sheet of paper
        g=np.linspace(0,.95,14);e=1-top(g);cm=.10*np.sin(g*np.pi*.9)*L_+.05*L_*np.sin(e*np.pi)*(.3+g)-.10*L_*g*g*(kind==0);C=root+back*(off+.012)*(1 if kind else 0)+o*(g*L_)[:,None]+d*((e-.38)*H_*(.55+.45*smooth(g,0,.25)))[:,None]+nr*cm[:,None];P,F,U,N=tube(C,L_*np.linspace(.026,.006,14),6);t=smooth(np.interp(U[:,1],[0,1],[0,.95])*ln,.26,.60)*(1 if kind==0 else .6);W=np.zeros((len(P),len(B)));W[:,b1]=1-t;W[:,b2]=t;FG.put('hide|skin',P,F,U*[1,6],W,w['tint'][0]*.55,N)
for w in WHO:
    for m,k in ((1,'L'),(-1,'R')):wing(w,m,k)
now('wings')
# ------------------------------------------------------------------ what they guard
def barkpic(n=512):
    r=np.random.default_rng(3);f=lambda s:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(n,n)),s,mode='wrap'));w=f((26,9));y,x=np.mgrid[0:n,0:n]/n;ridge=np.abs(np.sin((x*7+.16*w)*np.pi));pl=np.abs(np.sin((y*5+.30*f((9,16))+.5*np.floor((x*7+.16*w)))*np.pi));H=ridge**.6*2.2+.9*pl**.4+.25*f((5,2))+.12*f(1.2);H=nd.gaussian_filter(H,.8,mode='wrap');gx,gy=(np.roll(H,-1,1)-np.roll(H,1,1))*1.3,(np.roll(H,-1,0)-np.roll(H,1,0))*1.3;z=1/np.sqrt(1+gx**2+gy**2);h=(H-H.min())/(H.max()-H.min())
    save(np.clip((.26+.95*h**1.3)[...,None]*A_([.62,.45,.31])*(1+.08*f(20))[...,None],0,1),FG.tag+'-bark-c.png');save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),FG.tag+'-bark-n.png');FG.tex['bark']=dict(c=FG.tag+'-bark-c.png',n=FG.tag+'-bark-n.png',rough=.86,metal=0,size=384,bumps=384)
rr=np.random.default_rng(21)
def limb(pts,r0,r1,sides=10,knots=.22,shade=1.,bone='hips',tw=2.,uv=None):
    C=curve(pts,max(8,int(np.linalg.norm(np.diff(A_(pts,float),axis=0),axis=1).sum()/max(.018,r0*.55))));n=len(C);C=C+np.stack([N1(C,7.+i)*r0*.22*smooth(np.linspace(0,1,n),0,.2) for i in range(3)],1);ph=rr.uniform(0,6);R=np.linspace(r0,r1,n)*(1+.10*N2(C,9.));P,F,U,N=tube(C,R,sides,lambda q,a:knots*np.sin(a*3+q*tw*3+ph)*.5+knots*.5*np.sin(a*5-q*4+ph));FG.put('hide|bark',P,F,U*(uv or [max(1,round(r0*14)),n*r0*1.1]),bone,shade,N);return C
def gnarl(p,d,l,r,deep,seed):      # a branch that forks and forks again
    g=np.random.default_rng(seed);p=A_(p,float);d=n_(d);k=[p]
    for i in range(3):d=n_(d+g.normal(size=3)*.38+[0,.10,0]);k.append(k[-1]+d*l/3)
    limb(k,r,r*.42,7 if r>.012 else 5,.25);out=[(k[-1],d)]
    if deep:
        for i in range(2):out+=gnarl(k[2+i],n_(d+g.normal(size=3)*.9),l*.62,r*.50,deep-1,seed*3+i)
    return out
if STAR<3:barkpic()
def roots(n,r,far,seed,c=(0,0)):
    g=np.random.default_rng(seed)
    for i in range(n):b=i/n*tau+g.uniform(-.25,.25);f=far*g.uniform(.7,1.15);s,k=np.sin(b),np.cos(b);limb([[c[0]+s*r*.2,.20*far/.3,c[1]+k*r*.2],[c[0]+s*r*.9,.085,c[1]+k*r*.9],[c[0]+s*f*.62,.030,c[1]+k*f*.62],[c[0]+np.sin(b+.25)*f,.006,c[1]+np.cos(b+.25)*f]],r*.55,.004,7,.18)
def resin(p,s,seed,drop=True):      # tears of frankincense: a cluster of pale beads and one long drop
    g=np.random.default_rng(seed);p=A_(p,float)
    for i in range(6):v,q=boss(s*g.uniform(.45,.95),34,1.);c=p+g.normal(size=3)*s*.75;FG.put('silk|resin',v*[1,1.2,1]+c,q,None,'hips',A_([.98,.76,.44])*g.uniform(.75,1.05),n_(v))
    if drop:l=s*g.uniform(3.2,4.6);P,F,U,N=tube(A_([p-[0,l*t,0] for t in (0,.3,.55,.72,.86,.96,1.)]),s*A_([.5,.22,.22,.50,.70,.45,.05]),9);FG.put('silk|resin',P,F,None,'hips',A_([.98,.66,.28]),N)
FG.tex['resin']=dict(rough=.12,metal=0,glow=[.10,.055,.015])
if STAR==1:
    limb(STEM,.060,.026,10,.20);roots(6,.062,.26,4)
    for p,d,l,r,s in (([.03,1.06,-.03],[-.35,1,-.1],.34,.020,3),([.03,1.08,-.03],[.55,1,-.05],.32,.018,5),([.0,.60,0],[-.9,.35,-.25],.24,.015,7),([.01,.30,.02],[-1,.45,.2],.22,.015,9),([.03,.10,.03],[.75,.7,.25],.44,.026,12),([0,.78,-.02],[.9,.3,-.5],.22,.014,15)):gnarl(p,d,l,r,1,s)
    
if STAR==2:
    limb(STEM,.215,.050,16,.26,uv=[3,4]);limb(BOUGH,.105,.036,12,.26);limb(FORE,.105,.034,12,.26);roots(9,.20,.56,6)
    limb([[-.05,.0,.02],[-.10,.30,.09],[-.02,.52,.10],[-.13,.80,.05]],.085,.030,9,.25);limb([[.10,.0,-.06],[.11,.26,-.12],[-.01,.50,-.12],[-.10,.76,-.10]],.085,.030,9,.25)      # the trunk is twisted from several
    L1=limb([[-.10,.55,.0],[-.32,.72,.06],[-.50,.92,.08],[-.60,1.16,.06]],.058,.020,8,.25);L2=limb([[.08,.20,.05],[.34,.28,.20],[.52,.42,.24],[.60,.60,.20]],.046,.016,8,.25);L3=limb([[-.12,.20,.08],[-.34,.26,.20],[-.46,.44,.24]],.044,.018,8,.25);L4=limb([[-.18,1.10,-.04],[-.02,1.30,-.14],[.08,1.50,-.16]],.036,.014,7,.25)
    k=[]
    for L_,s in ((L1,4),(L2,6),(L3,8),(L4,10)):k+=[L_[-1],L_[int(len(L_)*.7)]];gnarl(L_[-1],L_[-1]-L_[-4],.20,.014,1,s);gnarl(L_[int(len(L_)*.6)],A_([.3*np.sign(L_[-1][0]),1,.2]),.18,.012,1,s+1)
    gnarl(STEM[-1],[.1,1,0],.26,.030,1,31);gnarl(BOUGH[-1],[.5,.8,-.2],.22,.022,1,33);gnarl(FORE[-1],[.6,.6,-.3],.16,.018,1,35)
    for i,p in enumerate(k):resin(p-[0,.03,0],.040-.004*(i%3),40+i,True)
    resin([.05,.34,.20],.034,60);resin([-.16,.66,.09],.034,61)
if STAR==3:
    # the altar: steps, a carved pillar, a moulded cap and a broad bowl. Square things are cut from one profile, so the edges can be chipped
    def altarpic(n=768):
        r=np.random.default_rng(7);f=lambda s:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(n,n)),s,mode='wrap'));y,x=np.mgrid[0:n,0:n]/n;x=x-.5;H=np.zeros((n,n));L=Image.new('L',(n,n),0);d=ImageDraw.Draw(L);q=lambda a,b:(a*n+n/2,b*n)
        for cx,w,t,b in ((-.23,.085,.40,.90),(0,.105,.26,.90),(.23,.085,.40,.90)):d.polygon([q(cx-w,b),q(cx-w,t+.13),q(cx,t),q(cx+w,t+.13),q(cx+w,b)],fill=255)
        a=nd.gaussian_filter(np.asarray(L)/255.,1.6);d.rectangle([0,0,n,n],fill=0)
        for cx,w,t,b in ((-.23,.045,.50,.90),(0,.058,.37,.90),(.23,.045,.50,.90)):d.polygon([q(cx-w,b),q(cx-w,t+.09),q(cx,t),q(cx+w,t+.09),q(cx+w,b)],fill=255)
        a2=nd.gaussian_filter(np.asarray(L)/255.,1.6);d.rectangle([0,0,n,n],fill=0)
        for i in range(9):c=(i+.5)/9-.5;d.polygon([q(c-.045,.05),q(c+.045,.05),q(c,.15)],fill=255)
        z=nd.gaussian_filter(np.asarray(L)/255.,1.4);fr=((y>.185)&(y<.205))|((y>.93)&(y<.945))|(abs(x)>.46)&(abs(x)<.475)&(y>.2);crk=np.exp(-(f(26)/.03)**2)*smooth(f(50),.2,1.2);H=-a*9-a2*11-z*8-nd.gaussian_filter(fr*1.,1.)*4+f(2)*.30+f(7)*.8-3.*crk-1.5*smooth(f(3),1.7,2.6);gx,gy=np.gradient(H,axis=1)*.5,np.gradient(H,axis=0)*.5;g=1/np.sqrt(1+gx**2+gy**2);oc=np.clip(nd.gaussian_filter(H,10)-H,-3,8);c=np.clip(.74+.05*f(9)+.06*f(40)-.075*oc-.18*crk,.15,1);soot=smooth(-y,-.16,.0)*.35
        save(np.clip(c[...,None]*(1-soot[...,None])*A_([.80,.665,.49]),0,1),FG.tag+'-altar-c.png');save(np.stack([-gx*g*.5+.5,gy*g*.5+.5,g*.5+.5],-1),FG.tag+'-altar-n.png');FG.tex['altar']=dict(c=FG.tag+'-altar-c.png',n=FG.tag+'-altar-n.png',rough=.90,metal=0,size=512,bumps=512)
    altarpic();STONE=A_([.62,.51,.375])
    def block(prof,mat,seed,uvs=3.,face=False):      # a square tower: (height, half its width) from the bottom
        prof=A_(prof,float);per=[];m=10
        for s in range(4):
            for j in range(m):t=j/m*2-1;per.append(ry(90*s)@A_([t,0,1.]))
        per=A_(per+[per[0]]);n=len(per);cn=np.maximum(abs(per[:,0]),abs(per[:,2]));P=np.stack([np.stack([per[:,0]*w,np.full(n,y),per[:,2]*w],1) for y,w in prof]);k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(prof,axis=0),axis=1))]
        q=P.reshape(-1,3);cor=smooth(np.minimum(abs(q[:,0]),abs(q[:,2]))/np.maximum(abs(q[:,0]),abs(q[:,2])),.75,1.);chip=np.clip(N1(q+seed,6.),0,3)*cor*.012+.0035*N2(q,14.);d=q.copy();d[:,1]=0;q=q-n_(d)*chip[:,None]*1.4;q[:,1]+=.004*N3(q,5.);F=A_([z for i in range(len(prof)-1) for j in range(n-1) for z in ((i*n+j,i*n+j+1,(i+1)*n+j),(i*n+j+1,(i+1)*n+j+1,(i+1)*n+j))]);T3=q[F];fn=n_(np.cross(T3[:,1]-T3[:,0],T3[:,2]-T3[:,0]));cen=T3.mean(1)*[1,0,1]
        if (fn*cen).sum()<0:F=F[:,::-1];fn=-fn;T3=q[F]
        a=(np.tile(np.arange(n),len(prof))%m)/m;b=(q[:,1]-prof[0,0])/(prof[-1,0]-prof[0,0]);U=np.stack([(np.tile(np.arange(n),len(prof))/m) if face else np.tile(np.arange(n),len(prof))/m*uvs*prof[:,1].max(),1-b if face else np.repeat(k,n)*uvs],1);FG.put(mat,T3.reshape(-1,3),np.arange(len(F)*3).reshape(-1,3),U[F.ravel()],'hips',1. if face else STONE*np.repeat(np.random.default_rng(seed).uniform(.90,1.06,(len(F),1)),3,0),np.repeat(fn,3,0))
    block([[0,.43],[.02,.44],[.15,.435],[.165,.42],[.165,.34]],'hide|stone',1);block([[.165,.345],[.18,.355],[.27,.35],[.285,.335],[.285,.27]],'hide|stone',2);block([[.285,.275],[.30,.28],[.345,.275],[.375,.235],[.375,.20]],'hide|stone',3)
    block([[.37,.215],[.50,.212],[.65,.208],[.80,.212]],'hide|altar',4,face=True);block([[.795,.215],[.81,.245],[.84,.25],[.86,.27],[.905,.275],[.92,.25],[.92,.10]],'hide|stone',5)
    prof=[[.90,.12],[.93,.20],[.965,.285],[1.01,.340],[1.03,.355],[1.075,.360],[1.085,.345],[1.075,.310],[1.04,.270],[1.02,.10],[1.02,.002]];SM.lathe(prof,[0,0,0],[0,1,0],'hide|stone','hips',STONE*1.05,28,(6,5))
    g=np.random.default_rng(5);FG.tex['coal']=dict(rough=.8,metal=0,glow=[1.,.26,.03]);FG.tex['ash']=dict(rough=.95,metal=0)
    for i in range(46):
        a=g.uniform(0,tau);d=.25*g.random()**.6;s=g.uniform(.030,.052);v=n_(g.normal(size=(10,3)))*[s,s*.8,s]+[np.sin(a)*d,1.045+.05*(1-d/.25)*g.random(),np.cos(a)*d];h=ConvexHull(v);f=orient(v,h.simplices);X_=v[f].reshape(-1,3);nn=np.repeat(n_(np.cross(X_[1::3]-X_[0::3],X_[2::3]-X_[0::3])),3,0);FG.put('silk|coal' if i%3==0 else 'silk|ash',X_,np.arange(len(X_)).reshape(-1,3),None,'hips',A_([.9,.35,.08]) if i%3==0 else A_([.16,.12,.10])*g.uniform(.7,1.6),nn)
    def flamepic(n=512):      # one tongue of fire to a quarter of the sheet; the last quarter is smoke
        y,x=np.mgrid[0:n,0:n]/n;c=np.zeros((n,n,4));r=np.random.default_rng(8);f=lambda s:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(n,n)),s));w=f((40,22));w2=f((16,8))
        for i in range(4):
            X=(x*4-i)*2-1;t=1-y;X=X+(.30*np.sin(t*5+i*2.1)+.10*w)*t;W=.80*np.sqrt(np.clip(t+.02,0,1))*(1-t)**.75*1.9*np.clip(.55+t*1.2,0,1);k=1-np.abs(X)/(W+1e-3)+.10*w2*t;m=(x*4>=i+.02)&(x*4<i+.98)&(k>.0);h=np.clip(k*1.3-.45*t,0,1)[...,None];q=A_([.80,.13,.01])*(1-smooth(h,.0,.35))+A_([1.,.48,.05])*smooth(h,.0,.35);q=q*(1-smooth(h,.4,.95))+A_([1.,.90,.50])*smooth(h,.4,.95);c[m]=np.concatenate([q,np.ones((n,n,1))],-1)[m];c[...,:3]=np.where((c[...,3:]==0)&(x[...,None]*4>=i)&(x[...,None]*4<i+1),A_([.8,.2,.02]),c[...,:3])
        save(c[...,:3]*c[...,3:]*A_([.80,.62,.5]),FG.tag+'-fire-e.png');c[...,:3]*=.35;save(c,FG.tag+'-fire-c.png');FG.tex['fire']=dict(c=FG.tag+'-fire-c.png',e=FG.tag+'-fire-e.png',rough=1,metal=0,mask=1,cut=.5,size=384)
    flamepic()
    def card(C,wd,side,i,W,mat):      # a bent strip carrying one tongue
        n=len(C);P=np.vstack([C-side*wd,C,C+side*wd]);U=np.vstack([np.c_[np.full(n,(i+u)/4),1-np.linspace(0,1,n)] for u in (.02,.5,.98)]);k=np.arange(n-1);F=np.vstack([np.vstack([np.c_[k+o,k+n+o,k+1+o],np.c_[k+n+o,k+n+1+o,k+1+o]]) for o in (0,n)]);FG.put(mat,P,F,U,W,np.ones(3),np.tile(n_(np.cross(side,[0,1.,0])+[0,.6,0]),(len(P),1)))
    for i in range(18):a=i*2.39996;d=.23*np.sqrt((i+.5)/18);b=a+1.2;h=.52*(1-d/.36)*g.uniform(.75,1.2);p=A_([np.sin(a)*d,1.03,np.cos(a)*d]);C=p+np.linspace(0,1,6)[:,None]*A_([-p[0]*.45,h,-p[2]*.45]);card(C,h*.27,A_([np.cos(b),0,np.sin(b)]),i%4,'fire','silk|fire')
    FG.tex['smoke']=dict(rough=1.,metal=0,glow=[.055,.050,.060])
    for i in range(3):      # smoke, in ropes that wind round each other as they rise
        n=34;t=np.linspace(0,1,n);a=i/3*tau+t*(4.6+i*.5);R=.03+.11*t*(1+.3*np.sin(i*2.))+.025*np.sin(t*13+i*2);C=np.stack([np.sin(a)*R,1.30+t*(.86-.08*(i%3)),np.cos(a)*R*.8-.02],1);P,F,U,N=tube(C,.062*np.sin(np.clip(t*1.02+.02,0,1)*np.pi)**.6*(1.05-.62*t)*(1+.22*np.sin(t*17+i*2))+.002,9,None,.5);u=np.clip((P[:,1]-1.10)/.24,0,2.999);W=np.zeros((len(P),len(B)));k=[B.index(f'smoke_{j}') for j in (1,2,3)];f=u-np.floor(u);j=np.floor(u).astype(int);W[np.arange(len(P)),[k[q] for q in j]]=1-smooth(f,.5,1.)*(j<2);W[np.arange(len(P)),[k[min(2,q+1)] for q in j]]+=smooth(f,.5,1.)*(j<2);FG.put('silk|smoke',P,F,None,W,A_([.60,.585,.62])*(.62+.38*smooth(U[:,1],0,.5))[:,None],N)
    for m in (1,-1):      # frankincense left on the steps
        for i in range(7):v,q=boss(g.uniform(.018,.034),30,1.);c=A_([m*g.uniform(.05,.30),.19,.38+g.uniform(-.02,.02)]);FG.put('silk|resin',v+c,q,None,'hips',A_([1.,.82,.52])*g.uniform(.8,1.05),n_(v))
now('dressed')
def settle(n=16,far=.16):
    al=[(k,q) for k,l in FG.p.items() for q in l if not any(w in k for w in ('fire','smoke'))];tr=bvh(np.vstack([q[0] for k,q in al]),np.vstack([q[1]+o for (k,q),o in zip(al,np.r_[0,np.cumsum([len(q[0]) for k,q in al])[:-1]])]))
    for k,l in FG.p.items():
        if any(w in k for w in ('eye','fire','smoke','wing','coal','resin')):continue
        for i,(X,F,N,U,W,C) in enumerate(l):a=ambient(X,N,F,[tr],n,far);l[i]=(X,F,N,U,W,np.asarray(C)*(.30+.70*np.clip(a*1.25,0,1))[:,None]**A_([.92,1.0,1.08]))
if not os.environ.get('QUICK'):settle()
FG.out();json.dump(dict(up=UPS,order=B),open(FG.tag+'-bones.json','w'));pickle.dump([dict(pre=w['pre'],coil=w['names'][:w['coils']],neck=w['names'][w['coils']:],turn=w['turn'],look=w['look'],hs=w['hs'],r=w['r'],wp=w['wp'],Rh=w['Rh'],out={k:w[k][1] for k in 'LR'},axis=n_(np.interp(w['ws'],w['S'].t,w['S'].T[:,0])*A_([1,0,0])+np.interp(w['ws'],w['S'].t,w['S'].T[:,1])*A_([0,1,0])+np.interp(w['ws'],w['S'].t,w['S'].T[:,2])*A_([0,0,1]))) for w in WHO],open(FG.tag+'-who.pkl','wb'));now('done')
