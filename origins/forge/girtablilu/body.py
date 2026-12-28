# Girtablilu as his cards paint him, on Agora's skeleton and clips: python3 body.py STAR p.glb out.glb   (p.glb: Agora's figure, unpacked by ../bull/plain.mjs)
# Kept from Agora: the man himself (face, arms, coat) and the scorpion under him with its plates, tail, legs and claws, in new colours.
# New: the crown, horns, hair, braided beard, breastplate and shoulder plates. His upper body is drawn larger, as the cards show it.
# Everything new is placed in the first star's space, then carried to the other two, which are the same figure a little larger.
import re,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','simurgh'))
from glb import *
import trimesh,scipy.sparse as sp
from scipy.sparse.csgraph import connected_components
from PIL import Image,ImageDraw,ImageFilter
STAR=int(sys.argv[1]);g=Glb(sys.argv[2]);base=Glb(os.path.join(os.path.dirname(sys.argv[2]),'p1.glb'));rng=np.random.default_rng(7)
n_=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-12);UP=np.array([0,1.,0]);V=np.array
# colours are linear light
LOOK={1:dict(plate=(.115,.15,.25),trim=(.78,.42,.17),hot=None,hair=((.035,.034,.045),(.15,.085,.06)),horn=(.42,.32,.034),beard=(.18,11),courses=(180,180,74,46,18),skin=(1.35,1.2,1.05),pauld=3,cuff=1),
      2:dict(plate=(.075,.10,.25),trim=(.90,.46,.13),hot=(.40,.085,.018),hair=((.034,.032,.046),(.20,.075,.05)),horn=(.52,.40,.044),beard=(.26,13),courses=(180,180,86,62,38,18),skin=(1.2,1.,.72),pauld=4,cuff=2),
      3:dict(plate=(.075,.048,.125),trim=(1.,.60,.17),hot=(.44,.070,.014),hair=((.034,.026,.040),(.24,.06,.045)),horn=(.62,.50,.056),beard=(.42,15),courses=(180,180),skin=(1.45,1.02,.52),pauld=4,cuff=4)}[STAR]
MAT={m['name']:i for i,m in enumerate(g.j['materials'])}
def space(q):I=q.acc(q.skin['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1);return q.world(q.skin['joints'][0])@I[0]
def meshes(q):
  M=space(q);o=[]
  for n in q.N:
    if 'mesh' in n:
      for d in q.prims(q.j['meshes'][n['mesh']]):d['P']=d['P']*M[0,0]+M[:3,3];d['of']=n['name'];d['name']=q.j['materials'][d['mat']]['name'];o.append(d)
  return o
L=meshes(g);man=next(d for d in L if d['of']=='Girtablilu');B={n:i for i,n in enumerate(g.joints)};NB=len(B)
nn=[k for k in base.joints if k in g.at];A_=V([base.at[k] for k in nn if 'gate' not in k]);B_=V([g.at[k] for k in nn if 'gate' not in k]);KS=((A_-A_.mean(0))*(B_-B_.mean(0))).sum()/((A_-A_.mean(0))**2).sum();TS=B_.mean(0)-KS*A_.mean(0)
to=lambda P:P*KS+TS;back=lambda P:(P-TS)/KS
for d in L:d['P']=back(d['P'])
print('fit',KS,TS)

# ---------- small tools
parts={}
def put(mat,P,F,W,C,UV=None,N=None):
  P=np.asarray(P,float);F=np.asarray(F,int)
  if N is None:
    fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);N=np.zeros_like(P);_,inv=np.unique(np.round(P,6),axis=0,return_inverse=True);inv=inv.ravel()
    A=np.zeros((inv.max()+1,3))
    for k in range(3):np.add.at(A,inv[F[:,k]],fn)
    N=n_(A[inv])
  parts.setdefault(mat,[]).append((P,F,N,np.zeros((len(P),2)) if UV is None else np.asarray(UV,float),W,np.c_[np.broadcast_to(np.asarray(C,float)[...,:3],(len(P),3)),np.ones(len(P))]))
def bone(n,k):W=np.zeros((k,NB));W[:,B[n]]=1;return W
def gold(P,F,W,C,UV=None,N=None):
  P=np.asarray(P,float);UV=P[:,[0,1]]*3.1+P[:,2:]*V([2.3,1.7]) if UV is None else np.asarray(UV)*V([.25,.12]);put('Plate',P,F,W,C,UV,N)
def flat(P,F):P=np.asarray(P,float)[np.asarray(F)].reshape(-1,3);return P,np.arange(len(P)).reshape(-1,3)      # hard edges, for cut stone and beaten metal
def tube(C,R,sides=10,wide=1.,ref=UP,shape=None,cap=True):
  C=np.asarray(C,float);T=n_(np.gradient(C,axis=0));u=np.cross(T[0],ref);u=n_(u if np.linalg.norm(u)>.05 else np.cross(T[0],[1,0,.2]));P=[];UV=[];m=len(C);R=np.broadcast_to(R,(m,));s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]
  for i,t in enumerate(T):
    u=n_(u-t*(u@t));v=np.cross(t,u)
    for j in range(sides+1):
      a=2*np.pi*j/sides;r=R[i]*(shape(i/(m-1),a) if shape else 1);P.append(C[i]+r*(np.cos(a)*u+wide*np.sin(a)*v));UV.append((j/sides,s[i]*6))
  F=[];q=sides+1
  for i in range(m-1):
    for j in range(sides):a=i*q+j;F+=[(a,a+1,a+q),(a+1,a+q+1,a+q)]
  if cap:
    for i,fl in ((0,1),(m-1,0)):
      P.append(C[i]);UV.append((.5,.5));k=len(P)-1
      for j in range(sides):a=i*q+j;F.append((a+1,a,k) if fl else (a,a+1,k))
  return V(P),V(F),V(UV)
def grid(P,nu,nv,flip=False):   # P laid out nv rows of nu
  F=[]
  for i in range(nv-1):
    for j in range(nu-1):a=i*nu+j;F+=[(a,a+1,a+nu),(a+1,a+nu+1,a+nu)]
  F=V(F);return F[:,::-1] if flip else F
def ball(p,r,n=12,m=8,X=np.eye(3)):
  P=V([[np.sin(np.pi*i/m)*np.cos(2*np.pi*j/n),np.cos(np.pi*i/m),np.sin(np.pi*i/m)*np.sin(2*np.pi*j/n)] for i in range(m+1) for j in range(n+1)]);F=grid(P,n+1,m+1);return P*r@X+p,F,n_(P/np.asarray(r))@X
dom=man['W'].argmax(1);HEADS=[B[b] for b in('head','neck')];Vm,Wm=man['P'],man['W'].copy()
ch=np.isin(dom,[B['chest']]);TREE=None
def near(P,keep=None,k=8):
  q=np.flatnonzero(ch) if keep is None else np.flatnonzero(keep);from scipy.spatial import cKDTree;t=cKDTree(Vm[q]);d,i=t.query(P,k=k);w=1/(d+.012)**2;w/=w.sum(1,keepdims=True);return (Wm[q][i]*w[:,:,None]).sum(1)

# ---------- pictures: plate metal with its dents, seams and chased lines, and hair (shared with the Simurgh)
def noise(n,cells,r):
  a=r.random((cells,cells)).astype('f4');a=np.pad(a,((0,1),(0,1)),mode='wrap');return np.asarray(Image.fromarray(a).resize((n+n//cells,)*2,Image.BICUBIC))[:n,:n]
def plate(n=512):
  r=np.random.default_rng(2);h=.45*noise(n,6,r)+.28*noise(n,18,r)+.17*noise(n,60,r)+.10*noise(n,160,r);h=(h-h.min())/np.ptp(h);im=Image.new('L',(n,n),0);d=ImageDraw.Draw(im)
  for _ in range(150):x,y=r.integers(0,n,2);a=r.uniform(-.5,.5)+(np.pi/2 if r.random()<.3 else 0);l=r.uniform(12,80);d.line([x,y,x+l*np.cos(a),y+l*np.sin(a)],fill=int(r.uniform(50,170)),width=1)
  x,y=float(r.integers(n)),0.
  for _ in range(9):                                                          # a few real cracks
    x,y=r.uniform(0,n,2);a=r.uniform(0,6.3)
    for _ in range(26):q=a+r.normal(0,.6);nx,ny=x+9*np.cos(q),y+9*np.sin(q);d.line([x,y,nx,ny],fill=215,width=2);x,y=nx,ny
  s=np.asarray(im.filter(ImageFilter.GaussianBlur(.7))).astype('f4')/255;H=h-.55*s;c=np.clip(.80+.42*(h-.5)-.62*s,0.1,1);worn=np.clip((h-.70)*5,0,1)[...,None]
  rgb=c[...,None]*(1-worn)+worn*V([1.,.86,.70])*c[...,None]*1.25;Image.fromarray((np.clip(rgb,0,1)*255).astype('u1')).save('/tmp/plate-c.jpg',quality=92)
  gx=(np.roll(H,-1,1)-np.roll(H,1,1))*5;gy=(np.roll(H,-1,0)-np.roll(H,1,0))*5;N=n_(np.dstack([-gx,-gy,np.ones_like(gx)]));Image.fromarray(((N*.5+.5)*255).astype('u1')).save('/tmp/plate-n.jpg',quality=93)
  ro=np.clip(.50-.20*(h-.5)+.35*s-.12*worn[...,0],.2,1);Image.fromarray((np.dstack([np.ones_like(ro),ro,np.clip(1-.6*s,0,1)])*255).astype('u1')).save('/tmp/plate-s.jpg',quality=90)
if not os.path.exists('/tmp/plate-s.jpg'):plate()
if not os.path.exists('/tmp/hair.png'):sys.exit('run ../simurgh/body.py first: it draws the hair')

def ropes(n=512):              # the hair picture on the left, and on the right unbroken strands for the plaits
  h=Image.open('/tmp/hair.png').convert('RGBA');r=np.random.default_rng(4);a=np.tile(noise(n,128,r)[:1]*.6+noise(n,40,r)[:1]*.4,(n,1));a=a*.75+.25*noise(n,24,r);a=(a-a.min())/np.ptp(a);a=(70+175*a).astype('u1');o=Image.new('RGBA',(2*n,n));o.paste(h,(0,0));o.paste(Image.merge('RGBA',[Image.fromarray(a)]*3+[Image.new('L',(n,n),255)]),(n,0));o.save('/tmp/hair2.png')
if not os.path.exists('/tmp/hair2.png'):ropes()

# ---------- what stays of Agora's figure
HOT=.82
HALO=back(g.at['chest']+V([-.15149,.69246,-.14737]))
def comps(P,F):
  _,inv=np.unique(np.round(P,5),axis=0,return_inverse=True);inv=inv.ravel();E=np.vstack([inv[F[:,[0,1]]],inv[F[:,[1,2]]]]);k,c=connected_components(sp.coo_matrix((np.ones(len(E)),E.T),shape=(inv.max()+1,)*2));return k,c[inv]
lum=lambda C:C[:,:3]@V([.3,.5,.2])
for d in L:
  if d is man:continue
  P,F,W=d['P'],d['F'],d['W'];k,c=comps(P,F);dd=W.argmax(1);keep=np.ones(len(P),bool)
  for i in range(k):
    q=c==i;b=g.joints[np.bincount(dd[q],minlength=NB).argmax()];m=P[q].mean(0);v=m-HALO
    halo=STAR==3 and abs(v@n_(V([1.,0,1])))<.075 and (.30<np.linalg.norm(v)<.66 or np.ptp(P[q],0)[1]>.45) and m[1]>-.05 or b=='sun_dial'
    if (b in('chest','head','neck','chin_lock') or b.startswith('tress')) and not halo and m[1]>-.20:keep[q]=False
  f=F[keep[F].all(1)];C=d['C'].copy();l=lum(C)[:,None];nm=d['name']
  if nm in('Shell','Glass'):
    C[:,:3]=V(LOOK['plate'])*np.clip(.55+l/.085*.45,.45,1.9)
    if LOOK['hot']:                                                                      # claws and sting are lit from below by the fire, as painted
      tip=W[:,[i for n,i in B.items() if re.match('pincer|gate|digit|sting5',n)]].sum(1)[:,None]*(.35+.65*W[:,[i for n,i in B.items() if re.match('gate|digit',n)]].sum(1)[:,None]);C[:,:3]=C[:,:3]*(1-HOT*tip)+HOT*tip*V(LOOK['hot'])*np.clip(.3+l/.10*.5,.25,1.6)
  if nm in('Bronze','Chased'):C[:,:3]=V(LOOK['trim'])*np.clip(l/.32,.35,1.5)
  put('Plate' if nm in('Shell','Bronze','Chased') else nm,P,f,W,C[:,:3],d['UV'],d['N'])
im=np.asarray(Image.open(__import__('io').BytesIO(bytes((lambda v:g.b[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']])(g.j['bufferViews'][next(i for i in g.j['images'] if i['name']=='Image_0')['bufferView']])))).convert('RGB')).astype('f4')/255
mx,mn=im.max(2),im.min(2);r_,g_,b_=im[...,0],im[...,1],im[...,2];red=np.clip((r_-g_-.02)*9,0,1)*np.clip((.42-mx)*7,0,1)*np.clip((b_-.45*r_)*12,0,1);red=red[...,None]
v=(im.mean(2)[...,None]*1.15+.02)*V([.80,.94,1.30] if STAR<3 else [.95,.80,1.25]);im2=im*(1-red)+v*red;Image.fromarray((np.clip(im2,0,1)*255).astype('u1')).save(f'/tmp/man{STAR}.jpg',quality=92)
uv=man['UV'];col=im[(uv[:,1]%1*1023).astype(int),(uv[:,0]%1*1023).astype(int)];C=np.ones((len(Vm),3));hq=np.isin(dom,HEADS)
hairy=hq&(col.max(1)<.36);skin=hq&(col[:,0]>.40)&(col[:,0]>col[:,2]*1.35)&(Vm[:,1]<.555);C[hairy]=(.42,.42,.50);C[skin]=LOOK['skin']
_,inv=np.unique(np.round(Vm,5),axis=0,return_inverse=True);inv=inv.ravel();E=np.vstack([man['F'][:,[0,1]],man['F'][:,[1,2]],man['F'][:,[2,0]]]);E=inv[E];nv=inv.max()+1;A=sp.coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(nv,nv)).tocsr()+sp.eye(nv);A=sp.diags(1/np.asarray(A.sum(1)).ravel())@A;c_=np.zeros((nv,3));c_[inv]=C   # no hard edge between skin and beard
for _ in range(5):c_=A@c_
C=c_[inv];put('Material_0',Vm,man['F'],man['W'],C,man['UV'],man['N'])

# ---------- his head's own frame, and his chest's
HC=V([.302,.56,.390]);RX,RZ=.106,.123;FH=np.radians(-4.)
def hp(a,y,r=0,rx=RX,rz=RZ):   # a point round the head: a from the brow, + to his left
  s,c=np.sin(a),np.cos(a);x=(rx+r)*s;z=(rz+r)*c;return V([HC[0]+x*np.cos(FH)+z*np.sin(FH),y,HC[2]-x*np.sin(FH)+z*np.cos(FH)])
def ho(a):return n_(hp(a,0,1.)-hp(a,0,0))
TH=trimesh.Trimesh(Vm,man['F'][hq[man['F']].all(1)],process=False)
def skinr(a,y,dflt=.09):       # how far his face or hair reaches at that angle and height
  k=ho(a);o=V([HC[0],y,HC[2]]);h=TH.ray.intersects_location([o+k*.6],[-k],multiple_hits=False)[0];r=float((h[0]-o)@k) if len(h) else dflt;return r if r>.03 else dflt
TC=V([.283,0,.274]);TF=np.radians(40.)
def tp(a,y,r):return V([TC[0]+r*np.sin(a+TF),y,TC[2]+r*np.cos(a+TF)])
def girth(a,y):                # the breastplate's own round: broad at the breast, drawn in at the waist
  k=np.interp(y,[-.26,-.16,-.04,.06,.14,.20],[.90,.93,1.,1.06,1.0,.78]);s,c=np.sin(a),np.cos(a);f=.170 if c>0 else .150
  return k/np.sqrt((s/np.interp(y,[-.20,.08],[.190,.232]))**2+(c/f)**2)+.012*np.exp(-((abs(np.degrees(a))-26)/20)**2)*np.exp(-((y-.075)/.06)**2)
hairW=lambda P,lo=.12,hi=.42,m=.85:(lambda k:bone('head',len(P))*(1-k)[:,None]+bone('chest',len(P))*k[:,None])(np.clip((hi-P[:,1])/(hi-lo),0,1)*m)
TRIM=V(LOOK['trim']);PL=V(LOOK['plate'])

# ---------- breastplate: bands that lap downward, each with two arches meeting in a point, and a bronze lip
def lip(C,r,W=None,col=1.,sides=7):P,F,U=tube(C,r,sides,1.);gold(P,F,near(P) if W is None else W(P),TRIM*col,U)
arch=lambda s,d:-d*np.clip(1-s,0,1)**2.6+.80*d*np.sin(np.pi*np.clip(s,0,1))**1.0-.25*d*np.clip(s-1,0,1)
BANDS=[(.195,.020,.055),(.045,-.075,.052),(-.055,-.155,.048),(-.140,-.232,.040)]
for i,(y0,y1,dip) in enumerate(BANDS):
  hw=np.radians(118 if i<3 else 104);nu,nv=61,9;aa=np.linspace(-hw,hw,nu);P=[];UV=[]
  for v in np.linspace(0,1,nv):
    for a in aa:
      s=abs(a)/np.radians(74);yb=y1+arch(s,dip);top=y0-(.030*np.clip(1-abs(a)/.9,0,1)**1.5 if i==0 else 0);y=top*(1-v)+yb*v;r=girth(a,y)+.003+.021*v**2.2+(.004 if i==0 else -.004*(1-v))
      P.append(tp(a,y,r));UV.append((a*.9,y*4.5+i*.37))
  P=V(P);F=grid(P,nu,nv,True);sh=.72+.5*np.linspace(0,1,nv).repeat(nu)[:,None];put('Plate',P,F,near(P),PL*sh,UV);E=P[-nu:];lip(E,.0078-.0010*i);
  k=V([tp(a,0,1.)-TC for a in aa]);inner=P[-nu:]-k*V([.022,0,.022]);Q=np.vstack([E,inner]);put('Plate',Q,grid(Q,nu,2,True),near(Q),PL*.35)
  if i==0:lip(P[:nu]+[0,.002,0],.0075)
  if i in(0,1):                                                                        # a chased line that follows the lip
    e=P[(nv-3)*nu:(nv-2)*nu]+k*.003;lip(e[4:-4],.0026,col=.75,sides=5)
P=[];nu=49
for v in np.linspace(0,1,5):                                                            # the collar, all the way round
  for a in np.linspace(-np.pi,np.pi,nu):P.append(tp(a,.235-.075*v-.022*v*np.cos(a),.098+.070*v**1.3))
P=V(P);put('Plate',P,grid(P,nu,5,True),near(P),PL*1.05,[(j*.12,i*.1) for i in range(5) for j in range(nu)]);lip(P[:nu],.0085);lip(P[-nu:],.0085)

# ---------- shoulders: great lapping plates
def spike(p,d,L,w,C=None,W=None,x=None):
  d=n_(d);x=n_(np.cross(d,UP)) if x is None else n_(x-d*(x@d));y=np.cross(x,d);Q=V([p+x*w,p+y*w*.6,p-x*w,p-y*w*.6,p+d*L]);F=V([(0,1,4),(1,2,4),(2,3,4),(3,0,4)]);P,F=flat(Q,F);gold(P,F,near(P) if W is None else W(P),TRIM if C is None else C)
nl=LOOK['pauld']
for s in (-1,1):
  r=V([np.cos(TF),0,-np.sin(TF)])*s;f=V([np.sin(TF),0,np.cos(TF)]);Sh=tp(np.pi/2*s,.075,.222);tilt=.10*f
  for i in reversed(range(nl)):
    e0,e1=np.radians(98-i*(84/nl)),np.radians(98-i*(84/nl)-(84/nl)-20);big=1.10+.045*i+(.08 if STAR>1 else 0);nu,nv=33,8;P=[];UV=[]
    for v in np.linspace(0,1,nv):
      for u in np.linspace(-1,1,nu):
        w=u*np.radians(88);jag=0
        if STAR==3:jag=.13*abs(((u*3.5)%1)-.5)*2*v**2                                     # torn, wing-like edges
        e=e0+(e1-jag-e0)*v+.10*abs(u)**2;R=big*(1+.085*v**2);P.append(Sh+r*(.150*R*np.cos(e)*np.cos(w*.8))+UP*(.168*R*np.sin(e)*(.42+.58*np.cos(w)))+f*(.180*R*np.sin(w))+tilt*.1);UV.append((u*.5+i*.3,v*.35+i*.21))
    P=V(P);sh=(.70+.55*np.linspace(0,1,nv).repeat(nu))[:,None];put('Plate',P,grid(P,nu,nv,s<0),near(P),PL*sh*(1.05 if STAR>1 else 1.1),UV);E=V([P[(nv-1)*nu+j] for j in range(nu)]);lip(E,.0092 if STAR<3 else .0076)
    if i==0:lip(P[:nu],.0085)
    if STAR<3 and i<2:
      for j in (8,16,24):lip(V([P[v*nu+j]*1. for v in range(1,nv)])+(P[(nv//2)*nu+j]-Sh)*.02,.0030,col=.7,sides=5)
    if STAR==3:
      for j in range(2,nu,5):q=P[(nv-1)*nu+min(j,nu-1)];o=n_(q-Sh);spike(q-o*.004,o*.7-UP*.5,.040,.009)
  if STAR>1:                                                                            # a horned boss on top of each shoulder
    o=n_(UP+r*.55);c=Sh+UP*.168*1.20+r*.02;m=3 if STAR==2 else 5
    for j in range(m):x=(j-(m-1)/2);spike(c+f*x*.05-UP*.006*x*x,UP+r*.45+f*x*.22,(.075 if STAR==2 else .115)*(1-.10*x*x*.5),.014)

# ---------- crown
def brick(a0,a1,y0,y1,r0,r1,out,c):                                                      # one dressed block, its face cut proud with a bevel
  b=.0028;Q=[hp(a0,y0,r0),hp(a1,y0,r0),hp(a1,y1,r1),hp(a0,y1,r1)];da=(a1-a0)*.10;m=(a0+a1)/2;Q+=[hp(a0+da,y0+b,r0+out),hp(a1-da,y0+b,r0+out),hp(a1-da,y1-b,r1+out),hp(a0+da,y1-b,r1+out),hp(a0,y1,r1-.022),hp(a1,y1,r1-.022),hp(a0,y0,r0-.022),hp(a1,y0,r0-.022)]
  P,F=flat(Q,V([(4,5,6),(4,6,7),(0,1,5),(0,5,4),(1,2,6),(1,6,5),(2,3,7),(2,7,6),(3,0,4),(3,4,7),(3,2,9),(3,9,8),(0,3,8),(0,8,10),(2,1,11),(2,11,9),(9,11,10),(9,10,8)]));gold(P,F,bone('head',len(P)),TRIM*c)
CR=.029;bands=LOOK['courses'];nb=20
yb=lambda a:.010*np.cos(a)                                                                # the brow band sits a little higher in front
t=np.linspace(-np.pi,np.pi,65)
for yy,rr in ((.528,.0105),(.528+CR*len([b for b in bands if b==180])+.004,.0065)):
  P,F,U=tube([hp(a,yy+yb(a)*.6,.010+(yy-.528)*.22) for a in t],rr,8,1.);gold(P,F,bone('head',len(P)),TRIM*1.1,U)
for j,lim in enumerate(bands):
  y0=.532+CR*j;y1=y0+CR*.97;off=(j%2)*.5
  if lim==180:ed=[(i+off)*2*np.pi/nb-np.pi for i in range(nb+1)]
  else:m=max(2,int(round(2*lim/360*nb)));ed=list(np.radians(np.linspace(-lim,lim,m+1)))
  for a0,a1 in zip(ed[:-1],ed[1:]):
    m=(a0+a1)/2;h=yb(m)*.6;brick(a0+.006,a1-.006,y0+h,y1+h,.004+(y0-.53)*.20,.004+(y1-.53)*.20,.006,rng.uniform(.72,1.05))
top=.532+CR*len([b for b in bands if b==180]);P=[];nu=33                                  # a closed cap inside: from above he is never hollow
for v in np.linspace(0,1,7):
  for a in np.linspace(-np.pi,np.pi,nu):P.append(hp(a,top-.004+.052*np.sin(v*np.pi/2),0,(RX+.004)*np.cos(v*np.pi/2)+1e-4,(RZ+.004)*np.cos(v*np.pi/2)+1e-4))
P=V(P);put('Plate',P,grid(P,nu,7),bone('head',len(P)),PL*1.2,[(j*.1,i*.1) for i in range(7) for j in range(nu)])
for k in range(8):P,F,U=tube([hp(k*np.pi/4+.39,top-.002+.052*np.sin(v*np.pi/2),.002,(RX+.004)*np.cos(v*np.pi/2),(RZ+.004)*np.cos(v*np.pi/2)) for v in np.linspace(0,.96,9)],.0040,6);gold(P,F,bone('head',len(P)),TRIM*.9,U)
hw=lambda P:bone('head',len(P))
gy,gr={1:(.572,(.0165,.023,.010)),2:(.580,(.022,.030,.013)),3:(.578,(.024,.034,.015))}[STAR];X=np.stack([ho(np.pi/2),UP,ho(0)]);p=hp(0,gy,.020+(gy-.53)*.20)
P,F,N=ball(p,gr,18,12,X);put('Ruby',P,F,hw(P),(1,1,1),None,N);q=np.linspace(0,2*np.pi,29);P,F,U=tube([p+X[0]*np.cos(a)*(gr[0]+.004)+UP*np.sin(a)*(gr[1]+.004)-X[2]*.003 for a in q],.0058,8,ref=X[2],cap=False);gold(P,F,hw(P),TRIM*1.15,U)
if STAR==3:                                                                               # the sun on his brow, and wings over his eyes
  for i in range(-4,5):
    a=np.radians(i*21.);L_=.215-.030*abs(i)-.0*i*i;t=np.radians(i*17.);spike(hp(a,top+.000,.004),UP*np.cos(t)+ho(np.pi/2)*np.sin(t)+ho(a)*.10,L_,.030-.0022*abs(i),W=hw,x=ho(a+np.pi/2),C=TRIM*rng.uniform(.95,1.15))
  for i in range(-7,8):
    if i%2:a=np.radians(i*10.5);t=np.radians(i*8.5);spike(hp(a,top+.000,.010),UP*np.cos(t)+ho(np.pi/2)*np.sin(t)+ho(a)*.12,.075,.016,W=hw,x=ho(a+np.pi/2),C=TRIM*.75)
  for s in (-1,1):
    for i in range(6):
      v=np.linspace(0,1,12);a=s*np.radians(9+i*1.5+(50+i*3.5)*v);y=.552-.0125*i-.014*np.sin(v*np.pi*.8)+.034*v**3*(1-.12*i);r=.013+.034*v**2.4-.0012*i
      P,F,U=tube([hp(a_,y_,r_) for a_,y_,r_ in zip(a,y,r)],.0105*np.interp(v,[0,.3,.8,1],[.8,1.,.85,.10]),7,.34,ref=ho(0));gold(P,F,hw(P),TRIM*(1.2-.11*i)*(1-.35*(i%2)),U)
  spike(hp(0,.545,.012),-UP+ho(0)*.10,.062,.013,W=hw,x=ho(np.pi/2))
# horns: out from the temples, then up, ringed at the root and bronze at the tip
Lh,_,Rh=LOOK['horn'];Lh*=.72
for s in (-1,1):
  m=34;t=np.linspace(0,1,m);an=np.radians(-14+128*t**1.05);side=ho(np.pi/2)*s;st=np.stack([np.cos(an),np.sin(an)],1)*Lh/m;C=hp(np.radians(84)*s,.552,-.012)+np.cumsum(st[:,:1]*side+st[:,1:]*UP+.10*Lh/m*np.sin(t*3)[:,None]*ho(0),0)
  P,F,U=tube(C,Rh*(1-t)**.62*(1-.12*t)+.0012,16,1.,shape=lambda q,a:1+.055*np.sin(q*70)*(1-q)**.6*(q<.72));q=np.clip((t.repeat(17)-.50)/.38,0,1)[:,None];q=np.vstack([q,[[0],[1]]]);put('Plate',P,F,hw(P),V([.060,.045,.050])*(1-q)+TRIM*.95*q,U*[1,.5])
  for k,(w,z) in enumerate(((1,1.16),(4,1.10))):P,F,U=tube(C[w:w+3],Rh*z*(1-t[w])**.62,16);gold(P,F,hw(P),TRIM,U)
if STAR>1:                                                                               # a coal behind each eye
  for s in (-1,1):
    a=np.radians(21.5)*s;r=skinr(a,.474);P,F,N=ball(V([HC[0],.474,HC[2]])+ho(a)*(r-.0015),(.0095,.0042,.0040),10,6,X);put('Fire',P,F,hw(P),(1.,.36,.06) if STAR==2 else (1.,.55,.14),None,N)

# ---------- hair
def lock(root,flow,out,L,w,lift,sag,wave,seg=8,drop=0.):
  t=np.linspace(0,1,seg);flow=n_(flow);out=n_(out-flow*(out@flow));side=np.cross(flow,out);ph=rng.uniform(0,6)
  C=root+flow*(L*t)[:,None]+out*(L*(lift*np.sin(t*np.pi*.72)-sag*t**2))[:,None]+side*(L*wave*np.sin(t*5.5+ph)*t)[:,None]-UP*(L*drop*t**2)[:,None];T=n_(np.gradient(C,axis=0));P=[];UV=[];k=rng.integers(0,4)
  for i in range(seg):
    s=n_(np.cross(T[i],out));nn=np.cross(s,T[i]);ww=w*np.interp(t[i],[0,.15,.6,1],[.75,1.,.95,.6])
    for a in (-1,0,1):P.append(C[i]+s*a*ww/2-nn*abs(a)*ww*.20);UV.append(((k+.5+a*.47)/8,t[i]*.98+.01))
  P=V(P);F=grid(P,3,seg);fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);N=np.zeros_like(P)
  for q in range(3):np.add.at(N,F[:,q],fn)
  N=n_(N);N*=np.sign((N@out)+1e-9)[:,None];return P,F,V(UV),n_(N*.6+out*.55+[0,.12,0]),t.repeat(3)
h0,h1=map(V,LOOK['hair'])
def strand(a,y,L,w,lift,wave=.05,drop=.2,shade=1.,out=0.):
  r=skinr(a,y,.13);r2=skinr(a,max(y-.10,.20),r);o=ho(a);root=V([HC[0],y,HC[2]])+o*(r-.004);slope=np.clip((r2-r)/.10,-.2,.85)+out;P,F,U,N,t=lock(root,-UP+o*slope,o+UP*.4,L,w,lift,0.,wave,drop=drop)
  q=np.clip(t*1.15-.35+rng.normal(0,.10),0,1)[:,None];put('Hair',P,F,hairW(P),(h0*(1-q)+h1*q)*shade*rng.uniform(.8,1.25),U,N)
for y,m,L in ((.535,30,.17),(.49,28,.20),(.44,26,.24),(.385,24,.28),(.33,22,.30)):
  for j in range(m):
    a=np.radians(rng.uniform(-3,3)+44+(360-88)*(j+.5)/m);strand(a,y+rng.uniform(-.012,.012),L*rng.uniform(.85,1.2),.075,.09+rng.normal(0,.02))
for i in range({1:26,2:34,3:44}[STAR]):                                                   # loose waves lifted by the wind of the gate
  a=np.radians(rng.uniform(52,308));strand(a,rng.uniform(.36,.53),rng.uniform(.30,.44),.045,.20+rng.normal(0,.04),.11,.25,1.25,.25)

# ---------- beard: Assyrian ropes in bronze cuffs
Lb,nbd=LOOK['beard']
def rope(C,r,n,col,cuffs=(),end=True):
  P,F,U=tube(C,r,7,1.,ref=ho(0));m=len(C);t=np.linspace(0,1,m)
  P=[];TT=n_(np.gradient(C,axis=0));u=n_(np.cross(TT[0],ho(0)))
  for i in range(m):
    u=n_(u-TT[i]*(u@TT[i]));v=np.cross(TT[i],u)
    for j in range(8):a=2*np.pi*j/7;P.append(C[i]+r[i]*(1+.20*np.cos(2*a-2*np.pi*n*t[i]))*(.93+.10*abs(np.sin(np.pi*n*2*t[i])))*(np.cos(a)*u+np.sin(a)*v))
  P=V(P+[C[0],C[-1]]);put('Hair',P,F,beardW(P),col*(.70+.6*abs(np.sin(np.pi*n*2*np.r_[t.repeat(8),0,1])))[:,None],V([.52+.46*U[:,0],U[:,1]*.4]).T)
  for c in cuffs:
    i=int(c*(m-1));i=min(max(i,1),m-3);q=C[i-1:i+2];ax=n_(q[-1]-q[0]);h=.0150*(1+.25*(STAR==3));e=np.array([-1,-.72,-.70,.70,.72,1])*h;P,F,U=tube(C[i]+ax*e[:,None],r[i]*V([1.42,1.42,1.26,1.26,1.42,1.42]),12,ref=ho(0),cap=False);gold(P,F,beardW(P),TRIM*rng.uniform(.9,1.15),U)
  if end:P,F,U=tube([C[-1]+n_(C[-1]-C[-2])*x for x in np.linspace(-.004,.034,7)],r[-1]*V([1.0,1.35,1.45,1.3,1.0,.6,.12]),9);put('Hair',P,F,beardW(P),col*.9,V([.52+.46*U[:,0],U[:,1]*.4]).T)
def beardW(P):
  y=P[:,1];k=np.clip((.33-y)/.14,0,1);c=np.clip((.20-y)/.30,0,1)*.65;return bone('head',len(P))*((1-k*.55)*(1-c))[:,None]+bone('chin_lock',len(P))*(k*.55*(1-c))[:,None]+bone('chest',len(P))*c[:,None]
BC=h0*1.15+V([.010,.004,.002])
def hang(a,y,L,r0,layer,n):
  r=skinr(a,y,.085);m=int(16+L*62);t=np.linspace(0,1,m);o=ho(a);C=[]
  for q in t:
    yy=y-L*q;rad=r-.006+.020*np.sin(min(q*3,np.pi/2))*(1 if layer==0 else .55)+.012*q;p=V([HC[0],yy,HC[2]])+o*rad+ho(np.pi/2)*np.sin(a)*(.02+.05*Lb)*q**1.4
    d=p-V([TC[0],yy,TC[2]]);R=np.linalg.norm(d[[0,2]]);an=np.arctan2(d[0],d[2])-TF;need=girth(an,yy)+.040 if yy<.17 else 0;p=p+n_(d*[1,0,1])*max(0,need-R)*min(1,(.20-yy)/.06);C.append(p)
  C=V(C);return C,r0*np.interp(t,[0,.12,.8,1],[.80,1.05,.92,.80])
for j in range(nbd):                                                                    # front row
  x=(j-(nbd-1)/2)/((nbd-1)/2);a=np.radians(60)*x;y=.318+.055*abs(x)**1.7;L_=Lb*(1-.42*abs(x)**1.6)*rng.uniform(.95,1.04);C,r=hang(a,y,L_,.0118 if STAR<3 else .0125,0,1);cu={1:(.93,),2:(.95,) if j%2 else (.78,.95),3:(.52,.95) if j%2==0 else (.74,)}[STAR];rope(C,r,max(4,L_*34),BC*rng.uniform(.85,1.2),cu)
for j in range(nbd-1):                                                                  # a shorter row over it hides the roots
  x=(j-(nbd-2)/2)/((nbd-1)/2);a=np.radians(60)*x;y=.350+.050*abs(x)**1.7;C,r=hang(a,y,Lb*.62*(1-.3*abs(x))*rng.uniform(.8,1.1),.0115,0,1);C=C+ho(a)*.009;rope(C,r*np.linspace(1,.30,len(r)),max(3,Lb*20),BC*rng.uniform(1.0,1.35),end=False)
for s in (-1,1):                                                                        # moustache
  v=np.linspace(0,1,16);C=V([V([HC[0],.408-.012*q-.055*q**2.2,HC[2]])+ho(s*np.radians(3+34*q))*(skinr(s*np.radians(3+34*q),.405-.03*q)+.004+.006*np.sin(q*3)) for q in v]);rope(C,.0105*np.interp(v,[0,.3,1],[.8,1.,.35]),3,BC*1.1,end=False)
for i in range(34):                                                                     # soft hair on the cheeks, under the ropes
  a=np.radians(rng.uniform(22,66))*rng.choice([-1,1]);y=rng.uniform(.33,.425)-.0*a;r=skinr(a,y);P,F,U,N,t=lock(V([HC[0],y,HC[2]])+ho(a)*(r-.002),-UP+ho(a)*.12,ho(a),.10*rng.uniform(.8,1.2),.036,.10,0,.05,6);put('Hair',P,F,beardW(P),BC*rng.uniform(.7,1.1),U,N)

# ---------- drawn larger from the waist up, with the bones; every clip keeps its turns
K1,K2=1.24,1.26;C1=V([.28,-.27,.25]);sub={}
for n in g.joints:
  q=n;up=[]
  while q:up.append(q);q=g.up[q]
  sub[n]=('head' in up)+('chest' in up)
at0={n:back(g.at[n]) for n in g.joints};C2=C1+(at0['neck']-C1)*K1
big=lambda P,k:(lambda Q:Q if k==1 else C2+(Q-C2)*K2)(C1+(P-C1)*K1) if k else P
at={n:to(big(at0[n],sub[n])) for n in g.joints}
def grow(P,W):
  o=np.zeros_like(P)
  for k in (0,1,2):o+=W[:,[i for n,i in B.items() if sub[n]==k]].sum(1)[:,None]*big(P,k)
  return to(o/W.sum(1)[:,None])
ix={x['name']:i for i,x in enumerate(g.N) if 'name' in x};old={n:np.asarray(g.N[ix[n]].get('translation',[0,0,0]),float) for n in g.joints};new={n:at[n]-(at[g.up[n]] if g.up[n] else 0) for n in g.joints}
assert all('rotation' not in g.N[ix[n]] for n in g.joints)
for a in g.j['animations']:
  for c in a['channels']:
    if c['target']['path']!='translation':continue
    n=g.N[c['target']['node']]['name'];S=a['samplers'][c['sampler']];v=g.acc(S['output']).astype('f8');k=(K1*(K2 if sub[n]>1 else 1)) if sub.get(g.up.get(n),0) else 1.
    if n in new:S['output']=g.put(new[n]+(v-old[n])*k,'f4')
for n in g.joints:g.N[ix[n]]['translation']=new[n].tolist()
g.at=at;g.bind()
print('corona',(at['chest']*0+to(big(HALO,1))-at['chest']).round(5).tolist(),K1)

# ---------- together
def mat(name,**k):g.j['materials'].append(dict(name=name,**k));MAT[name]=len(g.j['materials'])-1
T_=lambda f,k='image/jpeg':dict(index=g.image(f,k));pc,pn,ps=T_('/tmp/plate-c.jpg'),T_('/tmp/plate-n.jpg'),T_('/tmp/plate-s.jpg')
mat('Plate',doubleSided=True,normalTexture=dict(pn,scale=.9),pbrMetallicRoughness=dict(baseColorTexture=pc,metallicRoughnessTexture=ps,metallicFactor=.80,roughnessFactor=.92))
mat('Hair',doubleSided=True,alphaMode='MASK',alphaCutoff=.38,pbrMetallicRoughness=dict(baseColorTexture=T_('/tmp/hair2.png','image/png'),metallicFactor=0,roughnessFactor=.86))
mat('Ruby',emissiveFactor=[.05,.0,.002] if STAR<3 else [.12,.0,.003],pbrMetallicRoughness=dict(baseColorFactor=[.30,.003,.010,1],metallicFactor=.1,roughnessFactor=.10))
m=g.j['materials'][MAT['Material_0']];m['pbrMetallicRoughness']['baseColorTexture']=T_(f'/tmp/man{STAR}.jpg');m['emissiveFactor']=[.05,.042,.035]
if 'Glass' in MAT:g.j['materials'][MAT['Glass']]['emissiveFactor']=[1,.165,.017]
M=[];tot=0
for nm,Q in parts.items():
  o=0;Fs=[]
  for p in Q:Fs.append(p[1]+o);o+=len(p[0])
  F=np.vstack(Fs)
  if not len(F):continue
  W=np.vstack([p[4] for p in Q]);P=np.vstack([p[0] for p in Q]);M.append(g.prim(dict(mat=MAT[nm],P=grow(P,W),F=F,N=np.vstack([p[2] for p in Q]),UV=np.vstack([p[3] for p in Q]),W=W,C=np.vstack([p[5] for p in Q]))));tot+=len(F);print(nm,o,len(F))
print('triangles',tot);ns=[n for n in g.N if 'mesh' in n];g.j['meshes'][ns[0]['mesh']]['primitives']=M;ns[1].pop('mesh');ns[1].pop('skin')
g.write(sys.argv[3])
