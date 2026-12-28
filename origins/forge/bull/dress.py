import numpy as np,sys,json
from PIL import Image,ImageFilter
from scipy import ndimage as nd
from scipy.spatial import cKDTree
STAR=int(sys.argv[1]);rng=np.random.default_rng(7);d=np.load('base.npz');B=list(d['B']);J={b:d['J'][i] for i,b in enumerate(B)}
LOOK={1:dict(skin=(138,90,64),fur=(74,42,28),hair=(66,41,30),cloth=(112,58,34),metal=(150,98,50),horn=(92,74,56),tip=(38,30,28),horns=.86,curl=.95),
      2:dict(skin=(142,86,56),fur=(48,30,26),hair=(46,29,26),cloth=(128,22,26),metal=(206,142,62),horn=(120,92,62),tip=(40,30,26),horns=1.0,curl=1.0),
      3:dict(skin=(186,152,124),fur=(206,192,170),hair=(196,180,156),cloth=(24,44,112),metal=(236,178,76),horn=(214,190,148),tip=(236,178,76),horns=1.2,curl=1.06)}[STAR]
n_=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9)
parts={}
def put(mat,P,F,UV=None,W=None,C=None,N=None):
    P=np.asarray(P,float);F=np.asarray(F,int)
    if N is None:
        fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);N=np.zeros_like(P)
        for k in range(3):np.add.at(N,F[:,k],fn)
        N=n_(N)
    parts.setdefault(mat,[]).append((P,F,N,np.zeros((len(P),2)) if UV is None else UV,W,np.ones((len(P),3)) if C is None else C))
def bone(n,k):W=np.zeros((k,len(B)));W[:,B.index(n)]=1;return W
def frame(T):
    out=[];u=np.cross(T[0],[0,1,0.03]);u=n_(u if np.linalg.norm(u)>.1 else np.cross(T[0],[1,0,0]))
    for t in T:u=n_(u-t*(u@t));out.append((u,np.cross(t,u)))
    return out
def tube(C,R,sides=12,ridge=None,flat=1.,cap=True,u0=None):
    C=np.asarray(C,float);T=n_(np.gradient(C,axis=0));Fm=frame(T)
    if u0 is not None:
        Fm=[];
        for t in T:u=n_(u0-t*(u0@t));Fm.append((u,np.cross(t,u)))
    P=[];UV=[];m=len(C)
    for i in range(m):
        for j in range(sides+1):
            a=2*np.pi*j/sides;r=R[i]*(1+(ridge(i/(m-1),j%sides) if ridge else 0));P.append(C[i]+r*(np.cos(a)*Fm[i][0]+flat*np.sin(a)*Fm[i][1]));UV.append((j/sides,i/(m-1)))
    F=[];q=sides+1
    for i in range(m-1):
        for j in range(sides):a=i*q+j;F+=[(a,a+1,a+q),(a+1,a+q+1,a+q)]
    P=np.array(P);UV=np.array(UV)
    if cap:
        for i,s in ((0,1),(m-1,-1)):
            c=len(P);P=np.vstack([P,C[i]]);UV=np.vstack([UV,(.5,i/(m-1))])
            for j in range(sides):a=i*q+j;F.append((c,a+1,a) if s>0 else (c,a,a+1))
    return P,np.array(F),UV
def bez(p,n=20):
    p=np.array(p,float);t=np.linspace(0,1,n)[:,None];P=p.copy()
    from math import comb
    k=len(p)-1;return sum(comb(k,i)*t**i*(1-t)**(k-i)*p[i] for i in range(k+1))

# ---------- skin: what each point of the sculpt is
P,N,UV,W,F,S=[d['a'+k] for k in ('P','N','UV','W','F','S')];O=S*.95+[0,.916,0]
seg=lambda p,a,b:np.linalg.norm(p-(a+np.clip(((p-a)@(b-a))/((b-a)@(b-a)),0,1)[:,None]*(b-a)),axis=1)
def region(o,head,arm):   # o: points on the still sculpt, metres
    x,y,z=np.abs(o[:,0]),o[:,1],o[:,2];r=np.zeros(len(o),int)      # 0 skin 1 hair 2 metal 3 cloth 4 lips 5 enamel
    beardline=np.interp(x,[0,.036,.05,.075,.10,.13],[1.443,1.443,1.440,1.447,1.462,1.50]);face=(y>beardline)&(y<1.583)&(x<.105)&(z>.0)
    lips=((x/.034)**2+((y-1.427)/.0125)**2<1)&(z>.05)
    r[head&~face]=1;r[head&(((x>np.interp(y,[1.18,1.33,1.40],[.080,.090,.112]))&(y<1.44))|((z<-.0)&(y<1.40)))]=0;brow=np.abs(y-np.interp(x,[.012,.04,.075],[1.547,1.556,1.543]))<np.interp(x,[.012,.075],[.006,.0035]);r[head&brow&(x>.012)&(x<.078)&(z>0)]=1;r[head&lips]=4;r[head&(y<1.418)&(z>-.0)&(x<np.interp(y,[1.10,1.18,1.33,1.40,1.42],[.085,.090,.100,.118,.125]))]=1
    r[head&(x>.105)&(y>1.44)&(y<1.545)&(z>-.04)&(z<.03)]=0          # his ears
    r[~head&(((z<.0)&(y>1.16)&(x<.5))|((y>1.27)&(x>.2)))]=1        # what lies under the mane is hair too
    low=(y<.905)&~arm;r[low]=3
    q=np.c_[x,y];band=np.full(len(o),9.)
    pts=np.array([[.093,.80],[.096,.74],[.105,.66],[.13,.604],[.168,.573],[.209,.554],[.30,.54]])
    for a,b in zip(pts[:-1],pts[1:]):band=np.minimum(band,seg(q,a,b))
    front=z>.02;apron=front&(x<np.interp(y,[.53,.545,.555,.80],[.07,.07,.108,.092]))&(y<.80)
    inner=front&(x<np.interp(y,[.553,.556,.585,.59,.80],[.0,.028,.028,.061,.057]))&(y>.556)
    r[low&front&~apron&(band<.043)]=2;r[low&~front&(y<.592)]=2;r[low&apron]=2;r[low&apron&inner]=3
    r[low&(y>.79)]=2;r[low&(y>.803)&(y<.888)&(x<.043)&front]=5
    return r
wb=lambda *n:W[:,[B.index(k) for k in n]].sum(1)
head=wb('head','neck')>.5;arm=wb('arm_L_01','arm_L_02','hand_L','arm_R_01','arm_R_02','hand_R')>.4
# paint in the sculpt's own skin map: find the place on the body of every texel
def raster(UV,F,vals,n):
    out=np.full((n,n,vals.shape[1]),np.nan,'f4');T=UV*n-.5
    for f in F:
        a,b,c=T[f];lo=np.floor(np.minimum(np.minimum(a,b),c)-.6).astype(int).clip(0,n-1);hi=np.ceil(np.maximum(np.maximum(a,b),c)+.6).astype(int).clip(0,n-1)
        gx,gy=np.meshgrid(np.arange(lo[0],hi[0]+1),np.arange(lo[1],hi[1]+1));D=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
        if abs(D)<1e-9:continue
        u=((b[1]-c[1])*(gx-c[0])+(c[0]-b[0])*(gy-c[1]))/D;v=((c[1]-a[1])*(gx-c[0])+(a[0]-c[0])*(gy-c[1]))/D;w=1-u-v;k=(u>-.12)&(v>-.12)&(w>-.12)
        if k.any():out[gy[k],gx[k]]=u[k][:,None]*vals[f[0]]+v[k][:,None]*vals[f[1]]+w[k][:,None]*vals[f[2]]
    return out
tex=np.asarray(Image.open('r-ullikummi-t1.png').convert('RGB')).astype('f4');n=len(tex)
R=raster(UV,F,np.c_[O,head,arm].astype('f4'),n);ok=~np.isnan(R[...,0]);reg=np.full((n,n),-1);reg[ok]=region(R[ok][:,:3],R[ok][:,3]>.5,R[ok][:,4]>.5)
idx=nd.distance_transform_edt(reg<0,return_distances=False,return_indices=True);reg=reg[idx[0],idx[1]];Ro=np.nan_to_num(R)[idx[0],idx[1]]
# hollows and heights from the relief itself, not the old stone paint (snow, moss and cracks are painted out)
nm=np.asarray(Image.open('r-ullikummi-t0.png').convert('RGB').resize((n,n),Image.LANCZOS)).astype('f4')/127.5-1
curv=nd.gaussian_filter(-(np.gradient(nm[...,0],axis=1)-np.gradient(nm[...,1],axis=0)),1.2);curv=np.clip(curv/.09,-1,1);broad=nd.gaussian_filter(curv,5);broad=np.clip(broad*3,-1,1)
lum=tex.mean(2);snow=nd.gaussian_filter(((lum>118)|(tex[...,2]-tex[...,0]>28)).astype('f4'),2)>.05;base_=nd.gaussian_filter(np.where(snow,70,lum),9);fine=np.where(snow,0,np.clip((lum-base_)/40,-1,1));fine=nd.gaussian_filter(fine,.7)
noise=lambda s,a:a*(lambda q:q/q.std())(nd.gaussian_filter(np.random.default_rng(int(s*10)).normal(size=(n,n)),s,mode='wrap'))
c=lambda k:np.array(LOOK[k],'f4');col=np.zeros((n,n,3),'f4');orm=np.zeros((n,n,3),'f4');orm[...,0]=1
def fill(m,rgb,shade,rough,metal):col[m]=np.clip(rgb*shade[m][:,None],0,255);orm[m,1]=rough;orm[m,2]=metal
yy=Ro[...,1];xx=np.abs(Ro[...,0]);zz=Ro[...,2]
sh=1+.20*fine+.16*broad+noise(9,.05)+noise(2,.025);skin=c('skin')*np.ones((n,n,1),'f4')
flush=np.exp(-((xx-.0)/.03)**2-((yy-1.485)/.03)**2)*(zz>.08)+.8*np.exp(-((xx-.065)/.028)**2-((yy-1.475)/.022)**2)*(zz>.02)      # nose and cheeks
hands=np.clip((.80-yy)/.12,0,1)*(xx>.45);warm=np.clip(flush+.5*hands,0,1)[...,None];skin=skin*(1-warm*[.0,.16,.20]);dark=np.clip(-broad,0,1)[...,None];skin=skin*(1-dark*[.16,.24,.26])
hairy=np.clip(1-np.abs(xx-.03)/.09,0,1)*np.clip((1.30-yy)/.2,0,1)*np.clip((yy-.93)/.1,0,1)*(zz>.05);skin=skin*(1-.22*hairy[...,None])
m=reg==0;col[m]=np.clip(skin[m]*sh[m][:,None],0,255);orm[m,1]=.62;orm[m,2]=0
sock=((xx-.042)/.030)**2+((yy-1.53)/.018)**2;m=(reg==0)&(sock<1.7)&(zz>.03);col[m]*=(1-.42*np.clip(1.7-sock[m],0,1))[:,None]                      # kohl round the eyes
eye=((xx-.0425)/.0195)**2+((yy-1.5295)/.0074)**2;m=(eye<1)&(zz>.03)&ok;col[m]=(176,156,128);orm[m,1]=.22;m=(eye<1.35)&(eye>=.86)&(zz>.03);col[m]=(22,14,12)
fill(reg==1,c('hair'),1+.75*np.clip(fine,-.6,1)+.55*np.clip(curv,-.7,1)+.35*broad+noise(3,.05),.66,0)
fill(reg==4,np.array((128,62,50.)),1+.25*fine+.2*broad,.45,0)
fill(reg==2,c('metal'),1+.34*np.clip(fine,-1,1)+.40*np.clip(curv,-1,1)+.26*broad+noise(5,.05),.36,1)
fill(reg==5,np.array((28,62,132.)if STAR<3 else (150,28,30.)),1+.3*fine+.3*broad,.24,.1)
weave=.05*np.sign(np.sin(Ro[...,1]*900))*np.sign(np.sin(Ro[...,0]*900));fill(reg==3,c('cloth'),1+.22*fine+.30*broad+weave+noise(7,.07),.82,0)
if STAR>1:   # small gold stars woven in the cloth
    gx,gy=(Ro[...,0]*26)%1-.5,(Ro[...,1]*26+.5*(np.floor(Ro[...,0]*26)%2))%1-.5;a=np.arctan2(gy,gx);st=np.hypot(gx,gy)<.17*(.62+.38*np.cos(8*a)**2);m=(reg==3)&st;col[m]=c('metal')*.9;orm[m,1]=.45;orm[m,2]=.8
grime=np.clip(-curv,0,1)*(np.isin(reg,(2,5)));col*=(1-.55*grime)[...,None]
Image.fromarray(col.astype('u1')).save(f'o{STAR}-body-c.png');Image.fromarray((orm*255).astype('u1')).resize((768,768),Image.LANCZOS).save(f'o{STAR}-body-s.png');Image.open('r-ullikummi-t0.png').convert('RGB').save(f'o{STAR}-body-n.png')
fr=region(O[F].mean(1),head[F].mean(1)>.5,arm[F].mean(1)>.5);clo=np.isin(fr,(2,3,5))
drape=np.clip((-.17-P[:,1])/.18,0,1)*(np.abs(P[:,0]+.03)<.13)*(P[:,2]>-.05);Wd=W*(1-.75*drape[:,None]);Wd[:,B.index('drape')]+=.75*drape
# the kilt hangs from the belt: still at the waist, following each thigh more and more towards the hem
kv=np.zeros(len(P),bool);kv[np.unique(F[clo])]=True;kv&=(P[:,1]<.0);top=-.045;hm=np.quantile(P[kv,1],.03);tt=np.clip((top-P[:,1])/(top-hm),0,1);tt=(tt*tt*(3-2*tt))**.75*.98;sd=np.clip((P[:,0]-J['spine_01'][0])/.26+.5,0,1);sd=sd*sd*(3-2*sd)
Wk=np.zeros_like(Wd);mid_=np.exp(-((P[:,0]-J['spine_01'][0])/.085)**2)*.55;back_=np.where(P[:,2]<J['spine_01'][2],.30,0);lg_=tt*(1-mid_)*(1-back_)
Wk[:,B.index('leg_L_01')]=lg_*sd;Wk[:,B.index('leg_R_01')]=lg_*(1-sd);Wk[:,B.index('drape')]=tt*mid_*.8;Wk[:,B.index('spine_01')]=1-Wk.sum(1);Wd=np.where(kv[:,None],Wk,Wd)
# the beard hangs from the jaw alone: no skin joins it to the chest, and it has a back
rv=region(O,head,arm);hw=W[:,[B.index('head'),B.index('neck')]].sum(1);bd=(rv==1)&(O[:,1]<1.42)&(O[:,2]>-.0)&head;Wd=np.where(bd[:,None],bone('head',len(P)),Wd)
fm=O[F].mean(1);cutf=(bd[F].any(1)&~bd[F].all(1)&(fm[:,1]<1.40))|((~bd[F]).any(1)&(hw[F].max(1)>.12)&(hw[F].min(1)<.6)&(fm[:,1]<1.36)&(fm[:,2]>.04)&(np.abs(fm[:,0])<.10));scr=(P[F].mean(1)[:,1]>.40)&(np.abs(P[F].mean(1)[:,0]-J['neck'][0])>.09)&~bd[F].any(1)&((fm[:,2]<.02)|(fm[:,1]<1.40))&(P[F].mean(1)[:,2]<.06);cutf|=scr;F=F[~cutf];clo=clo[~cutf]
from scipy.spatial import ConvexHull as CH
hb=P[bd];cb=hb.mean(0);hb=cb+(hb-cb)*[.93,.95,.93]-[0,0,.012];h_=CH(hb);f_=h_.simplices.copy();c_=np.einsum('ij,ij->i',np.cross(hb[f_[:,1]]-hb[f_[:,0]],hb[f_[:,2]]-hb[f_[:,0]]),hb[f_].mean(1)-cb);f_[c_<0]=f_[c_<0][:,::-1];put('hide|hair',hb,f_,hb[:,:2]*4,bone('head',len(hb)),np.tile(np.array(LOOK['hair'])/255*.55,(len(hb),1)))
put('hide|body',P,F[~clo],UV,Wd,None,N);put('silk|body',P,F[clo],UV,Wd,None,N)

# ---------- legs: the same fur, a bull's colours
lP,lN,lUV,lW,lF=[d['l'+k] for k in ('P','N','UV','W','F')];t=np.asarray(Image.open('r-karakoncolos-t1.png').convert('RGB').resize((1024,1024),Image.LANCZOS)).astype('f4');L=t.mean(2);n2=1024
lum2=np.clip(L/62,0,2.2)
RL=raster(lUV,lF,lP.astype('f4'),n2);okl=~np.isnan(RL[...,1]);idx=nd.distance_transform_edt(~okl,return_distances=False,return_indices=True);h=np.nan_to_num(RL)[...,1][idx[0],idx[1]]
hoof=np.clip((-.905-h)/.02,0,1);sock_=np.clip((-.62-h)/.18,0,1);fur=c('fur')*(1-sock_[...,None]*(.45 if STAR<3 else .18))
C=fur*(.42+.62*lum2)[...,None];C=C*(1-hoof[...,None])+np.array(LOOK['tip'] if STAR<3 else (180,128,58),'f4')*(.6+.5*lum2)[...,None]*hoof[...,None];Image.fromarray(np.clip(C,0,255).astype('u1')).save(f'o{STAR}-leg-c.png')
s=np.zeros((512,512,3),'u1');s[...,0]=255;s[...,1]=190;Image.fromarray(s).save(f'o{STAR}-leg-s.png');Image.open('r-karakoncolos-t0.png').convert('RGB').save(f'o{STAR}-leg-n.png')
kc=P[np.unique(F[clo])];kc=kc[kc[:,1]<-.02];k0=np.array([J['spine_01'][0],J['spine_01'][2]]);pol=lambda p:(np.arctan2(p[:,0]-k0[0],p[:,2]-k0[1]),np.hypot(p[:,0]-k0[0],p[:,2]-k0[1]))
ka,kr=pol(kc);la,lr=pol(lP);KT=cKDTree(np.r_[np.c_[ka*.35,kc[:,1]],np.c_[(ka+2*np.pi)*.35,kc[:,1]],np.c_[(ka-2*np.pi)*.35,kc[:,1]]]);dd,ii=KT.query(np.c_[la*.35,lP[:,1]],k=10);kk=np.sort(np.tile(kr,3)[ii],1)[:,1:4].mean(1)-.048
hem=np.quantile(kc[:,1],.03);w_=np.clip((lP[:,1]-(hem-.05))/.07,0,1);nr=np.where(lr>kk,lr+(kk-lr)*w_,lr);lP=lP.copy();f_=(nr/np.maximum(lr,1e-6))[:,None];lP[:,[0,2]]=k0+(lP[:,[0,2]]-k0)*f_
lF=lF[(lP[lF][:,:,1].max(1)<hem+.125)]
put('hide|leg',lP,lF,lUV,lW,None,lN)

# ---------- locks of hair, in the carvers' way: rows of ringlets
body=cKDTree(P);tone=np.array(LOOK['hair'],float)/255
E=[]   # soft shapes under the mane: middle, radii
for s_ in (1,-1):
    a=J['arm_L_01' if s_>0 else 'arm_R_01'];E+=[(a+[.012*s_,-.005,.005],(.150,.185,.175)),((a+J['neck'])/2+[0,.030,-.02],(.24,.125,.175))]
E+=[((-.03,.33,-.25),(.33,.24,.175)),((-.03,.50,-.225),(.150,.17,.130)),((-.03,.14,-.27),(.25,.24,.125))]
E=[(np.array(a,float),np.array(b,float)) for a,b in E]
def sdf(q):
    v=np.stack([(np.linalg.norm((q-a)/b,axis=1)-1)*b.min() for a,b in E]);k=.035;return -k*np.log(np.exp(-v/k).sum(0))
def grad(q,e=.004):return n_(np.stack([sdf(q+np.eye(3)[i]*e)-sdf(q-np.eye(3)[i]*e) for i in range(3)],1))
q=rng.uniform((-.75,-.12,-.55),(.70,.66,.10),(260000,3))
for _ in range(5):q=q-(sdf(q)[:,None]*grad(q))*.9
g=grad(q);q=q[np.abs(sdf(q))<.004]
def neckline(q):  # keep it off the chest and face: a yoke open at the front, ending in a point down the back
    x=q[:,0]+.03;ax=np.abs(x);front=q[:,2]>-.13
    lowf=np.interp(ax,[0,.12,.2,.33,.45,.62],[.44,.42,.36,.22,.13,.12]);lowb=np.interp(ax,[0,.1,.3,.42,.62],[-.03,.0,.16,.13,.12]);hd=(ax<.125)&(q[:,1]>.40)&(q[:,2]>-.20);inside=(q[:,1]<np.where(front,lowf,lowb));return ~inside&~hd
q=q[neckline(q)]
def thin(q,r):
    keep=[];T=cKDTree(q);dead=np.zeros(len(q),bool)
    for i in np.argsort(-q[:,1]):
        if dead[i]:continue
        keep.append(i);dead[T.query_ball_point(q[i],r)]=True
    return q[keep]
def under(q):        # a dark skin beneath, so no gap shows between locks
    nn=grad(q);return nn
def lock(root,down,nor,L,w,curl,sides=7,seg_=9,lift=.35,side=1):
    down=n_(down-nor*(down@nor));lat=np.cross(down,nor);C=[];Rr=[]
    for i in range(seg_):
        t=i/(seg_-1)
        if t<.62:u=t/.62;p=down*L*u*.78+nor*(w*lift*np.sin(u*np.pi*.6)+.004)+lat*side*w*.10*np.sin(u*3)
        else:
            a=(t-.62)/.38*curl;rr=w*.62*(1-.55*(t-.62)/.38);p0=down*L*.78+nor*(w*lift*np.sin(np.pi*.6)+.004)+lat*side*w*.014;p=p0+down*rr*np.sin(a)+(nor*.55+lat*side*.83)*rr*(1-np.cos(a))
        C.append(root+p);Rr.append(w*np.interp(t,[0,.12,.4,.62,.85,1],[.30,.52,.60,.50,.34,.12]))
    P_,F_,U_=tube(C,Rr,sides,lambda t,j:-0+.08*(1 if j%2 else -1),.62,True,lat);return P_,F_,U_
def tress(q,nn,down,L,w,curl,tint,bones=None,mat='hide|hair',sides=7,seg_=9):
    for i in range(len(q)):
        k=rng.uniform(.9,1.1);P_,F_,U_=lock(q[i],down[i],nn[i],L[i]*k,w[i]*k,curl*rng.uniform(.9,1.1),sides,seg_,side=rng.choice((-1,1)) if abs(q[i][0]+.03)<.05 else np.sign(q[i][0]+.03))
        if bones is None:_,j=body.query(q[i],k=6);w_=W[j].copy();w_[:,B.index('head')]*=.0;w_=w_.mean(0);w_=w_/w_.sum() if w_.sum()>.05 else bone('spine_02',1)[0]
        else:w_=bone(bones,1)[0]
        v=U_[:,1:2];C_=tone*np.clip(tint*rng.uniform(.82,1.2)*(.62+.75*v),0,3)*np.array([1.06,1,.94])**rng.uniform(-1,1.5);put(mat,P_,F_,U_*[1,1],np.tile(w_,(len(P_),1)),C_)
# the skin under the mane: a shell cut from the same soft shapes
m0=thin(q,.026);nn=grad(m0)
import scipy.spatial as ssp
from under import shell
sP,sF=shell(sdf,(-.80,-.20,-.62),(.75,.72,.15),.034);keepv=neckline(sP);sF=sF[keepv[sF].all(1)];use=np.unique(sF);mp=-np.ones(len(sP),int);mp[use]=range(len(use));sP=sP[use]-grad(sP[use])*.006;sF=mp[sF];_,j=body.query(sP,k=6);w_=W[j].mean(1);w_[:,B.index('head')]*=.3;w_/=w_.sum(1,keepdims=True);put('hide|hair',sP,sF,np.c_[sP[:,0]*4,sP[:,1]*4],w_,np.tile(tone*.5,(len(sP),1)))
rows=thin(q,.069);nn=grad(rows);nk=J['neck'];out=rows-nk;out[:,1]*=.0;down=n_(np.array([0,-1.,0])+.55*n_(out));k=LOOK['curl'];size=np.interp(np.linalg.norm(rows-nk,axis=1),[.1,.45],[.92,1.08])
tress(rows,nn,down,np.full(len(rows),.120)*size*k,np.full(len(rows),.052)*size*k,4.6,1.);print('mane',len(rows))

from scipy.interpolate import RBFInterpolator
cx,cy=-.03,.36;m=(np.abs(P[:,0]-cx)<.30)&(P[:,1]>.10)&(P[:,1]<.50)&(P[:,2]>-.10)&(wb('head','neck')<.05)&(N[:,2]>.25);cp=P[m];cp=cp[rng.choice(len(cp),min(700,len(cp)),False)];zr_=RBFInterpolator(cp[:,:2],cp[:,2],smoothing=.02,kernel='thin_plate_spline',degree=1)
zf_=lambda p:np.minimum(zr_(p),np.quantile(cp[:,2],.97))-.050*np.clip((p[:,1]-.20)/.07,0,1)-.75*np.clip(p[:,1]-.30,0,1)
bib=lambda x,y:y>np.interp(np.abs(x-cx),[0,.10,.17,.23,.27],[.155,.19,.25,.34,.44])
gx_,gy_=np.meshgrid(np.linspace(cx-.27,cx+.27,28),np.linspace(.08,.50,22));g2=np.c_[gx_.ravel(),gy_.ravel()];z_=zf_(g2);cap_=np.quantile(cp[:,2],.97);z_=np.minimum(z_,cap_)-.004;V_=np.c_[g2,z_];F_=[]
for i in range(21):
    for j in range(27):
        a_=i*28+j
        for f in ((a_,a_+1,a_+28),(a_+1,a_+29,a_+28)):
            if bib(*V_[list(f)][:,:2].mean(0)):F_.append(f)
F_=np.array(F_);cw=np.tile(bone('spine_02',1),(len(V_),1));put('hide|hair',V_,F_,g2*4,cw,np.tile(tone*.5,(len(V_),1)))
q=np.c_[rng.uniform(cx-.26,cx+.26,9000),rng.uniform(.13,.50,9000)];q=q[bib(q[:,0],q[:,1]-.03)];q=np.c_[q,np.minimum(zf_(q),cap_)-.002];q=thin(q,.050);e_=.01;gz=np.c_[(zf_(q[:,:2]+[e_,0])-zf_(q[:,:2]-[e_,0]))/(2*e_),(zf_(q[:,:2]+[0,e_])-zf_(q[:,:2]-[0,e_]))/(2*e_)];nn=n_(np.c_[-gz.clip(-1.5,1.5),np.ones(len(q))])
tress(q,nn,n_(np.c_[(q[:,0]-cx)*-.6,-np.ones(len(q)),0*q[:,0]]),np.full(len(q),.092),np.full(len(q),.040),4.6,.95,'spine_02')
# ---------- his head: curls, a band of gold, a bull's horns and ears
hc=J['head']+np.array([0,.0,0]);H=lambda x,y,z:hc+np.array([x*1.205,(y-1.436)*1.205,(z+.03)*1.205])*1.0     # from the still sculpt to where his head is now
def dome(n,lo):
    a=np.pi*(3-5**.5);i=np.arange(n);y=1-i*(1-lo)/n;r=np.sqrt(1-y*y);return np.c_[np.cos(a*i)*r,y,np.sin(a*i)*r]
sc=np.array([.124,.105,.142]);mid=(0,1.575,-.022);D=dome(900,-.62);SP=np.array([H(*(np.array(mid)+v*sc)) for v in D]);
hull=ssp.ConvexHull(SP);hF=hull.simplices.copy();cn=np.einsum('ij,ij->i',np.cross(SP[hF[:,1]]-SP[hF[:,0]],SP[hF[:,2]]-SP[hF[:,0]]),SP[hF].mean(1)-H(*mid));hF[cn<0]=hF[cn<0][:,::-1];put('hide|hair',SP,hF,D[:,[0,1]],bone('head',len(SP)),np.tile(tone*.5,(len(SP),1)))
D=dome(210,-.60);D=D[~((D[:,1]<.10)&(D[:,2]>.25))];D=D[~((D[:,1]<.16)&(D[:,2]>-.05))];q=np.array([H(*(np.array(mid)+v*sc)) for v in D]);nn=n_(D/sc);dn=n_(np.c_[D[:,0]*.7,-1.*np.ones(len(D)),D[:,2]*.8-.15]);top=D[:,1:2]>.75;dn=np.where(top,n_(np.c_[D[:,0],0*D[:,0],D[:,2]+.12]),dn)
tress(q,nn,dn,np.full(len(q),.074),np.full(len(q),.032),4.4,1.12,'head')
a=np.linspace(-1.12,1.12,13);q=np.array([H(np.sin(t)*.108,1.592,-.012+np.cos(t)*.118) for t in a]);nn=n_(np.c_[np.sin(a),0*a+.15,np.cos(a)]);tress(q,nn,np.tile([0,-1.,0],(len(a),1)),np.full(len(a),.036),np.full(len(a),.027),5.2,1.2,'head')   # the fringe, one snail curl after another
nb=J['neck']+np.array([0,-.10,.01]);P_,F_,U_=tube([nb,J['neck']+[0,.02,.0],H(0,1.44,-.045),H(0,1.52,-.04)],[.17,.135,.118,.118],18);wn=np.zeros((len(P_),len(B)));t_=np.clip(U_[:,1]*1.4,0,1);wn[:,B.index('head')]=t_;wn[:,B.index('neck')]=1-t_;put('hide|hair',P_,F_,U_*[3,2],wn,np.tile(tone*.5,(len(P_),1)))
v=dome(260,-1);hh=ssp.ConvexHull(v);f=hh.simplices.copy();c_=np.einsum('ij,ij->i',np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]),v[f].mean(1));f[c_<0]=f[c_<0][:,::-1];put('hide|hair',np.array([H(*(np.array([0,1.50,-.018])+k_*[.098,.10,.098])) for k_ in v]),f,v[:,:2],bone('head',len(v)),np.tile(tone*.45,(len(v),1)))
for s_ in (1,-1):   # locks down the side of the jaw
    for row,(y_,n__) in enumerate(((1.525,4),(1.475,4),(1.425,4))):
        q=np.array([H(s_*(.104+.006*row),y_,.040-.036*i-.010*(row%2)) for i in range(n__)]);tress(q,np.tile(n_(np.array([s_*1.,.05,.1])),(n__,1)),np.tile([.12*s_,-1.,-.05],(n__,1)),np.full(n__,.105),np.full(n__,.040),4.8,1.05,'head')
for s_ in (1,-1):   # long tresses behind the ears
    q=np.array([H(s_*(.112+.012*i),1.50-.012*i,-.045-.028*i) for i in range(4)]);tress(q,np.tile(n_(np.array([s_*1.,.1,.25])),(4,1)),np.tile([.10*s_,-1.,.12],(4,1)),np.array([.17,.18,.18,.17]),np.full(4,.036),5.,1.1,'head')
    t=np.linspace(0,1,24)
met=np.array(LOOK['metal'])/255.;met=met**.9
a=np.linspace(0,2*np.pi,49);ring=np.array([H(np.sin(t)*.146,1.606+.010*np.cos(t),-.020+np.cos(t)*.164) for t in a]);P_,F_,U_=tube(ring,np.full(49,.0165),8,None,.55,False,np.array([0,1.,0]));put('metal|plain',P_,F_,U_,bone('head',len(P_)),np.tile(met,(len(P_),1)))
for t in np.linspace(-1.2,1.2,9 if STAR>1 else 5):   # studs along the band
    e=H(np.sin(t)*.152,1.606+.01*np.cos(t),-.02+np.cos(t)*.170);v=dome(40,-1)*.0105;h_=ssp.ConvexHull(v);f=h_.simplices.copy();c_=np.einsum('ij,ij->i',np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]),v[f].mean(1));f[c_<0]=f[c_<0][:,::-1];put('metal|plain' if abs(t)>.01 else 'hide|plain',e+v*(1.7 if abs(t)<.01 else 1),f,None,bone('head',len(v)),np.tile(met if abs(t)>.01 else (.04,.11,.42),(len(v),1)))
hs=LOOK['horns']
for s_ in (1,-1):
    b0=H(s_*.088,1.632,-.020);pts=[b0,b0+np.array([s_*.17,.012,-.01])*hs,b0+np.array([s_*.335,.02,.035])*hs,b0+np.array([s_*.36,.20,.09])*hs,b0+np.array([s_*.255,.37,.135])*hs]
    C_=bez(pts,40);t=np.linspace(0,1,40);r=.0560*(.72+.28*hs)*(1-t)**.62*(1-.12*t)+.0022
    P_,F_,U_=tube(C_,r,16,lambda v,j:(.055*np.sin(v*58)*max(0,1-v*1.55))+.018*np.cos(j*np.pi/2)*(1-v),.92)
    v=U_[:,1:2];g_=np.clip(.62+.38*np.sin(v*58),.5,1)**np.clip(1-v*1.55,0,1);col_=(np.array(LOOK['horn'])*(1-np.clip((v-.55)/.35,0,1))+np.array(LOOK['tip'])*np.clip((v-.55)/.35,0,1))/255*g_*(.8+.2*np.random.default_rng(3).random((len(v),1)));put('wood|plain',P_,F_,U_,bone('head',len(P_)),col_)
    for v0 in ((.02,) if STAR==1 else (.02,.30) if STAR==2 else (.02,.30,.52)):  # collars of metal on the horns
        i0=v0*39;i=np.linspace(i0,i0+2.2,5);Cc=np.array([[np.interp(k_,range(40),C_[:,x_]) for x_ in range(3)] for k_ in i]);rc=np.interp(i,range(40),r)*1.13+.002;P_,F_,U_=tube(Cc,rc*np.array([.97,1.05,1,1.05,.97]),18);put('metal|plain',P_,F_,U_,bone('head',len(P_)),np.tile(met,(len(P_),1)))
    # ear: a soft leaf, cupped, just under the horn
    e0=H(s_*.112,1.565,-.045);ax=n_(np.array([s_*1.,-.30,-.05]));up=n_(np.cross(ax,[0,0,1.])*s_);fw=np.cross(ax,up);G_=[];U2=[]
    for i in range(12):
        t=i/11;wd=.050*np.sin(np.pi*min(1,.14+t*.86))**.75*(1-.25*t)
        for j in range(9):u=j/8*2-1;G_.append(e0+ax*.185*t+up*wd*u+np.array([0,0,1.])*(.020*(u*u)*(1-t*.5)-.006)-up*.035*t*t);U2.append((j/8,t))
    G_=np.array(G_);fF=[]
    for i in range(11):
        for j in range(8):a_=i*9+j;fF+=[(a_,a_+1,a_+9),(a_+1,a_+10,a_+9)]
    fF=np.array(fF);inn=np.abs(np.array(U2)[:,0]*2-1)<.62;cF=np.where(inn[:,None],np.array([.44,.25,.19]) if STAR<3 else np.array([.66,.42,.36]),np.array(LOOK['fur'])/255*1.0);put('hide|hair',G_,fF,np.array(U2),bone('head',len(G_)),cF);put('hide|hair',G_-[0,0,.007],fF[:,::-1],np.array(U2),bone('head',len(G_)),np.tile(np.array(LOOK['fur'])/255*.9,(len(G_),1)))
    # the eye: amber, lit from inside
    q_=O[(np.abs(O[:,0]-s_*.0425)<.012)&(np.abs(O[:,1]-1.5295)<.008)&(O[:,2]>.03)];zf=q_[:,2].max() if len(q_) else .085
    for mat,rad,dz,cc in (('soul|plain',.0092,.0012,(1,1,1)),('hide|plain',.0040,.0026,(.01,.008,.008))):
        a_=np.linspace(0,2*np.pi,17)[:-1];rim=[H(s_*.0415+rad*np.cos(t),1.5298+min(rad,.0070)*np.sin(t),zf+dz-.0007) for t in a_];V_=np.array([H(s_*.0415,1.5298,zf+dz+.0012)]+rim);put(mat,V_,np.array([(0,1+i,1+(i+1)%16) for i in range(16)]),None,bone('head',17),np.tile(cc,(17,1)))
# ---------- arm-rings, bracers, tail
def armring(b,c_,t,R_,h,n_lobes=0):
    a,e=J[b],J[c_];ax=n_(e-a);o=a+(e-a)*t;q=P[(np.abs((P-o)@ax)<.022)&(W[:,B.index(b)]+W[:,B.index(c_)]>.6)&(np.linalg.norm((P-o)-((P-o)@ax)[:,None]*ax,axis=1)<.135)];q=q if len(q)>8 else P[np.abs((P-o)@ax)<.022][:1]+0;ctr=q.mean(0);ctr=ctr-ax*((ctr-o)@ax);u=n_(np.cross(ax,[0,0,1.]));v=np.cross(ax,u);ang=np.arctan2((q-ctr)@v,(q-ctr)@u);rad=np.linalg.norm((q-ctr)-((q-ctr)@ax)[:,None]*ax,axis=1)
    A_=np.linspace(0,2*np.pi,33);rr=np.array([rad[np.abs((ang-x_+np.pi)%(2*np.pi)-np.pi)<.5].max(initial=np.median(rad)) for x_ in A_]);rr=nd.gaussian_filter1d(rr[:-1],2,mode='wrap');rr=np.r_[rr,rr[0]]+.002
    V_=[];prof=[(-h,-.012),(-h,.004),(-h*.72,.010),(-h*.5,.004),(0,.0055),(h*.5,.004),(h*.72,.010),(h,.004),(h,-.012)]
    for y_,o_ in prof:
        for x_,r_ in zip(A_,rr):V_.append(ctr+ax*y_+(r_+o_+(.004*np.cos(8*x_) if abs(y_)<h*.3 else 0))*(np.cos(x_)*u+np.sin(x_)*v))
    F_=[]
    for i in range(8):
        for j in range(32):k_=i*33+j;F_+=[(k_,k_+33,k_+1),(k_+1,k_+33,k_+34)]
    V_=np.array(V_);F_=np.array(F_);cen=V_[F_].mean(1)-ctr;fn=np.cross(V_[F_[:,1]]-V_[F_[:,0]],V_[F_[:,2]]-V_[F_[:,0]]);
    if np.median(np.einsum('ij,ij->i',fn,cen))<0:F_=F_[:,::-1]
    put('metal|plain',V_,F_,None,bone(b,len(V_)),np.tile(met,(len(V_),1)))
for s_ in 'LR':
    armring(f'arm_{s_}_01',f'arm_{s_}_02',.80,0,.022);armring(f'arm_{s_}_02',f'hand_{s_}',.80,0,.058 if STAR>1 else .036)
b0=J['spine_01']+np.array([0,.02,-.17]);C_=bez([b0,b0+[0,.04,-.16],b0+[.02,-.18,-.26],b0+[.05,-.42,-.20],b0+[.06,-.55,-.24]],22);t=np.linspace(0,1,22);P_,F_,U_=tube(C_,.026*(1-.62*t),8);put('hide|hair',P_,F_,U_*[1,4],bone('drape',len(P_)),np.tile(np.array(LOOK['fur'])/255,(len(P_),1)))
e=C_[-1];k_=9;a=np.linspace(0,2*np.pi,k_,endpoint=False);nn=np.c_[np.cos(a),0*a,np.sin(a)];tress(np.tile(e,(k_,1))+nn*.012+[0,.03,0],nn,np.tile([.05,-1.,-.12],(k_,1)),np.full(k_,.135),np.full(k_,.034),2.6,1.,'drape')
if STAR==3:   # the sun of Shamash between his horns, carried on a stem
    c0=H(0,1.80,-.03);R0=.105
    def disc(r0,r1,z0,z1,m_,col_,star=False):
        a=np.linspace(0,2*np.pi,65);sh_=lambda x_:(.40+.60*abs(np.cos(4*x_))**1.6 if star else 1);V_=[c0+[0,0,z1]]+[c0+np.array([np.cos(x_)*r0*sh_(x_),np.sin(x_)*r0*sh_(x_),z1*.8]) for x_ in a]+[c0+np.array([np.cos(x_)*r1*sh_(x_),np.sin(x_)*r1*sh_(x_),z0]) for x_ in a]
        V_=np.array(V_);F_=[(0,1+i,2+i) for i in range(64)]+[f for i in range(64) for f in ((1+i,66+i,2+i),(2+i,66+i,67+i))];put(m_,V_,F_,None,bone('head',len(V_)),np.tile(col_,(len(V_),1)));V2=V_*1.;V2[:,2]=2*c0[2]-V_[:,2];put(m_,V2,np.array(F_)[:,::-1],None,bone('head',len(V_)),np.tile(col_,(len(V_),1)))
    disc(R0,R0*1.04,0,.012,'metal|plain',met);disc(R0*.86,R0*.87,.010,.014,'hide|plain',(.05,.13,.42));disc(R0*.80,R0*.82,.012,.022,'soul|plain',(1,1,1),True)
    P_,F_,U_=tube([H(0,1.64,-.03),H(0,1.70,-.03),c0-[0,R0*.9,0]],[.02,.012,.016],10);put('metal|plain',P_,F_,U_,bone('head',len(P_)),np.tile(met,(len(P_),1)))
# ---------- a strand picture for hair
m_=512;x_=np.arange(m_)/m_;st=sum(np.cos(2*np.pi*(f*x_[None]+p_+.02*np.sin(2*np.pi*x_[:,None]*q__)))/w__ for f,p_,q__,w__ in ((8,.1,1,1),(17,.6,2,1.4),(33,.3,1,1.8),(61,.8,3,2.6)));st=st/np.abs(st).max();Image.fromarray(np.repeat((190+60*st)[...,None],3,2).clip(0,255).astype('u1')).save('o-hair-c.png')
gx=np.gradient(st,axis=1)*18;nz=1/np.sqrt(1+gx**2);Image.fromarray(np.stack([127.5-gx*nz*127.5,np.full_like(gx,127.5),127.5+nz*127.5],2).clip(0,255).astype('u1')).save('o-hair-n.png')
# ---------- out
man=[]
for k_,L_ in parts.items():
    off=0;P_=[];F_=[];N_=[];U_=[];W_=[];C_=[]
    for p,f,n__,u,w,c_ in L_:P_.append(p);F_.append(f+off);N_.append(n__);U_.append(u);W_.append(w);C_.append(c_);off+=len(p)
    P_,F_,N_,U_,W_,C_=map(np.vstack,(P_,F_,N_,U_,W_,C_));use=np.unique(F_);mp=np.zeros(len(P_),int);mp[use]=range(len(use));F_=mp[F_];P_,N_,U_,W_,C_=[z_[use] for z_ in (P_,N_,U_,W_,C_)]
    o4=np.argsort(-W_,1)[:,:4];w4=np.take_along_axis(W_,o4,1);w4/=w4.sum(1,keepdims=True);o4[w4<=0]=0;f_=k_.replace('|','-')
    C_=np.clip(C_,0,1);C_=np.where(C_<=.04045,C_/12.92,((C_+.055)/1.055)**2.4)
    for a_,v_,t_ in (('P',P_,'f4'),('N',N_,'f4'),('U',U_,'f4'),('J',o4,'u2'),('W',w4,'f4'),('C',C_,'f4'),('F',F_,'u4')):v_.astype(t_).tofile(f'o{STAR}-{f_}.{a_}')
    man.append(dict(key=k_,file=f'o{STAR}-{f_}',verts=len(P_),tris=len(F_)))
json.dump(dict(parts=man,joints={b:J[b].tolist() for b in B},oldhip=1),open(f'o{STAR}.json','w'));print(man,sum(x['tris'] for x in man))
