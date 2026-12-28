# The Simurgh's new body on Agora's skeleton: python3 body.py STAR p.glb out.glb   (p.glb: Agora's figure, unpacked by ../bull/plain.mjs)
# Kept from Agora: every feather of the back, wings and train, the ruff, the hound's face and ears. New: legs she can stand on,
# fine hair in place of the thick locks, eyes, crest, diadem, feathers under the wings. Two bones are added, one shank a leg.
import re,scipy.sparse as sp
from scipy.sparse.csgraph import connected_components
from glb import *;from stand import *
import clips
from PIL import Image,ImageDraw,ImageFilter
STAR=int(sys.argv[1]);g=Glb(sys.argv[2]);rng=np.random.default_rng(11)
n_=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-12)
LOOK={1:dict(breast=(.52,.72,.74),hair=((.93,.87,.76),(.74,.66,.54)),plume=(.42,.70,.72),leg=(.62,.45,.26),drum=((.80,.74,.62),(.30,.50,.52)),under=(.62,.78,.80),crest=3,metal=(.80,.62,.36),locks=.80,eye=(.92,.55,.12)),
      2:dict(breast=(.62,.86,.62),hair=((.97,.92,.82),(.80,.72,.58)),plume=(.60,.86,.66),leg=(.78,.56,.27),drum=((.86,.80,.66),(.36,.62,.46)),under=(.74,.92,.76),crest=5,metal=(.95,.72,.36),locks=1.,eye=(.30,.85,.62)),
      3:dict(breast=(1.,.82,.44),hair=((1.,.96,.88),(.92,.80,.58)),plume=(1.,.84,.46),leg=(.98,.72,.32),drum=((.92,.86,.72),(.86,.68,.34)),under=(1.,.90,.62),crest=9,metal=(1.,.76,.36),locks=1.15,eye=(1.,.70,.20))}[STAR]
MAT={m['name']:i for i,m in enumerate(g.j['materials'])};D={g.j['materials'][d['mat']]['name']:d for d in g.prims()}

# ---------- bones: two shanks, longer legs, and wings and train drawn in so her body counts for more
WS,TS=.80,.76
at={k:v.copy() for k,v in g.at.items()}
for n in g.joints:
  m=re.match(r'(wing|primary)_([LR])',n)
  if m:o=g.at[f'wing_{m[2]}_1'];at[n]=o+(g.at[n]-o)*WS
  if re.match(r'tail_\d',n):o=g.at['tail0'];at[n]=o+(g.at[n]-o)*TS
HIP=at['thigh_L'].copy();LEG=dict(drum=.37,shank=.33);DRUM=n_(np.array([.05,-.50,-.86]));SHANK=n_(np.array([.0,-.24,-.97]));TOE=143.
at['shank_L']=HIP+DRUM*LEG['drum'];at['talon_L']=at['shank_L']+SHANK*LEG['shank']
for a in ('shank','talon'):at[a+'_R']=at[a+'_L']*[-1,1,1]
ix={x['name']:i for i,x in enumerate(g.N) if 'name' in x}
for s in 'LR':
  k=len(g.N);t,h=ix['talon_'+s],ix['thigh_'+s];g.N.append(dict(name='shank_'+s,children=[t],translation=[0,0,0]));g.N[h]['children']=[k if c==t else c for c in g.N[h]['children']]
  g.skin['joints'].append(k);g.joints.append('shank_'+s);g.up['shank_'+s]='thigh_'+s;g.up['talon_'+s]='shank_'+s;ix['shank_'+s]=k
g.par={c:i for i,x in enumerate(g.N) for c in x.get('children',[])};g.at0,g.at=g.at,at
for n in g.joints:p=g.up[n];g.N[ix[n]]['translation']=(at[n]-(at[p] if p else 0)).tolist()
g.bind();B={n:i for i,n in enumerate(g.joints)};NB=len(B)
for d in D.values():d['W']=np.hstack([d['W'],np.zeros((len(d['W']),NB-d['W'].shape[1]))])

def comps(d):
  _,inv=np.unique(np.round(d['P'],5),axis=0,return_inverse=True);inv=inv.ravel();F=d['F'];E=np.vstack([inv[F[:,[0,1]]],inv[F[:,[1,2]]]]);k,c=connected_components(sp.coo_matrix((np.ones(len(E)),E.T),shape=(inv.max()+1,)*2));return k,c[inv]
def main(d,q):return g.joints[d['W'][q].sum(0).argmax()]
parts={}
def put(mat,P,F,UV=None,W=None,C=None,N=None):
  P=np.asarray(P,float);F=np.asarray(F,int)
  if N is None:
    fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);N=np.zeros_like(P)
    for k in range(3):np.add.at(N,F[:,k],fn)
    N=n_(N)
  C=np.ones((len(P),4)) if C is None else np.c_[np.broadcast_to(np.asarray(C)[...,:3],(len(P),3)),np.ones(len(P))]
  parts.setdefault(mat,[]).append((P,F,N,np.zeros((len(P),2)) if UV is None else UV,W,C))
def bone(n,k):W=np.zeros((k,NB));W[:,B[n]]=1;return W
def cell(uv,c,r,m=.012):return (np.array([c,r])+m+np.clip(uv,0,1)*(1-2*m))/3        # a square of Agora's nine-part texture
def tube(C,R,sides=10,flat=1.,ridge=None,ref=(0,1,.03)):
  C=np.asarray(C,float);T=n_(np.gradient(C,axis=0));u=np.cross(T[0],ref);u=n_(u if np.linalg.norm(u)>.05 else np.cross(T[0],[1,0,0]));P=[];UV=[];m=len(C)
  for i,t in enumerate(T):
    u=n_(u-t*(u@t));v=np.cross(t,u)
    for j in range(sides+1):
      a=2*np.pi*j/sides;r=R[i]*(1+(ridge(i,a) if ridge else 0));P.append(C[i]+r*(np.cos(a)*u+flat*np.sin(a)*v));UV.append((j/sides,i/(m-1)))
  F=[];q=sides+1
  for i in range(m-1):
    for j in range(sides):a=i*q+j;F+=[(a,a+1,a+q),(a+1,a+q+1,a+q)]
  return np.array(P),np.array(F),np.array(UV)
def both(mat,P,F,UV,W,C=None,N=None):   # the left side and its mirror
  put(mat,P,F,UV,W,C,N);M=W.copy()
  for n,i in B.items():
    m=re.sub(r'(_|\.)L(?=(_|\.|$))',r'\1R',n)
    if m!=n:M[:,B[m]],M[:,i]=W[:,i],W[:,B[m]]
  put(mat,np.asarray(P)*[-1,1,1],np.asarray(F)[:,::-1],UV,M,C,None if N is None else N*[-1,1,1])

# ---------- what stays
sea=D['Simurgh sea'];k,c=comps(sea);far=lambda d,q:None
under=[];gone=np.zeros(len(sea['P']),bool);feather=None
for i in range(k):
  q=c==i;b=main(sea,q);P=sea['P'][q]
  m=re.match(r'(wing|primary)_([LR])',b)
  if m and STAR==1:sea['C'][q,:3]=np.clip(sea['C'][q,:3]*[1.45,1.6,1.55],0,1)
  if m and q.sum()==425 and m[2]=='L':arm=q.copy()
  if b=='body' and q.sum()==200:                                # her trunk: pale down, so no dark skin shows between feathers
    trunk=q.copy();sea['UV'][q]=(sea['UV'][q]%(1/3))+[1/3,0];sea['C'][q,:3]=np.array(LOOK['hair'][0])*.80
  if b=='body' and q.sum()==35 and sea['UV'][q,1].mean()<.667:gone[q]=True
  if m and q.sum()==425:                                        # the wing's own skin: near black before, now the down under it
    y=P[:,1]-np.median(P[:,1]);sea['C'][q,:3]=np.array(LOOK['breast'])*.62
  if b=='neck' or (b in('chest','body') and P[:,1].mean()<1.52 and q.sum()<120):
    v=sea['C'][q,:3];z=P[:,2].mean();u=np.clip((z-.05)/.45,0,1);l=v.mean(1,keepdims=True);l=.62+.38*l/max(l.max(),.01);sea['C'][q,:3]=np.clip(l*(np.array(LOOK['hair'][0])*u+np.array(LOOK['breast'])*(1-u))*rng.uniform(.9,1.05),0,1)
  if m and m[2]=='L' and q.sum() in(40,45):under.append(np.flatnonzero(q))
  if b=='body' and q.sum()<120 and feather is None and abs(P[:,0].mean())<.08 and P[:,1].mean()>1.6:feather=np.flatnonzero(q)
# shrink wings and train about their roots, with the bones
def draw_in(d):
  for s in 'LR':
    w=d['W'][:,[i for n,i in B.items() if re.match(rf'(wing|primary)_{s}',n)]].sum(1)[:,None];o=g.at0[f'wing_{s}_1'];d['P']=d['P']+w*(o+(d['P']-o)*WS-d['P'])
  w=d['W'][:,[i for n,i in B.items() if re.match(r'tail_\d',n)]].sum(1)[:,None];o=g.at0['tail0'];d['P']=d['P']+w*(o+(d['P']-o)*TS-d['P'])
for d in D.values():draw_in(d)
put('Simurgh sea',sea['P'],sea['F'][~gone[sea['F']].any(1)],sea['UV'],sea['W'],sea['C'],sea['N'])
# rows of feathers under each wing: the upper rows turned over and hung below
wmask=np.zeros(len(sea['P']),bool);wmask[np.concatenate(under)]=True
f=sea['F'][wmask[sea['F']].all(1)];use=np.unique(f);re_=-np.ones(len(sea['P']),int);re_[use]=range(len(use));P=sea['P'][use].copy()
ids=c[use]
for i in np.unique(ids):
  q=ids==i;y0=P[q,1].mean();P[q,1]=y0-(P[q,1]-y0)*.8-.075-.02*rng.random()
tone=np.clip(sea['C'][use,:3]*1.25+.12,0,1)*np.array(LOOK['under'])*rng.uniform(.85,1.05,(k,1))[ids]
both('Simurgh sea',P,re_[f][:,::-1],sea['UV'][use],sea['W'][use],tone)
sk=D['Simurgh skin'];k,c=comps(sk);drop=np.zeros(len(sk['P']),bool)
for i in range(k):
  q=c==i;b=main(sk,q)
  if b[:5] in('thigh','talon') or (b=='head' and q.sum()==96 and sk['P'][q,2].min()<.7 and np.abs(sk['P'][q,0]).min()>.05):drop[q]=True
  lo,hi=sk['P'][q].min(0),sk['P'][q].max(0)
  if q.sum()==60 and abs(hi[2]-1.216)<.003 and hi[1]>1.863:sk['C'][q,:3]=(.16,.07,.03)      # the white of the eye is dark, as a saluki's is
f=sk['F'][~drop[sk['F']].any(1)];put('Simurgh skin',sk['P'],f,sk['UV'],sk['W'],sk['C'],sk['N'])
aq=D['Simurgh aqua'];k,c=comps(aq)                                                  # larger irises
for i in range(k):
  q=c==i;m=aq['P'][q].mean(0);aq['P'][q]=m+(aq['P'][q]-m)*[1.02,1.22,1.42]
aq['C'][:,:3]=np.array(LOOK['eye']);put('Simurgh aqua',aq['P'],aq['F'],aq['UV'],aq['W'],aq['C'],aq['N'])
br=D['Simurgh bronze'];hd=br['W'][:,B['head']]>.5;f=br['F'][~hd[br['F']].any(1)];put('Simurgh bronze',br['P'],f,br['UV'],br['W'],br['C'],br['N'])

# ---------- legs
def leaf(root,along,out,L,w,bend=.18,rows=5):       # one contour feather
  along=n_(along);out=n_(out-along*(out@along));side=np.cross(along,out);P=[];UV=[]
  for i in range(rows):
    t=i/(rows-1);ww=w*np.interp(t,[0,.25,.6,.85,1],[.45,.95,1.,.62,.04]);c_=root+along*L*t+out*(bend*L*np.sin(t*2.2)*.45+.004)
    for s in (-1,0,1):P.append(c_+side*s*ww/2-out*abs(s)*ww*.14);UV.append((s*.5*ww/w+.5,t))
  F=[]
  for i in range(rows-1):
    for j in (0,1):a=3*i+j;F+=[(a,a+1,a+3),(a+1,a+4,a+3)]
  return np.array(P),np.array(F),np.array(UV)
import trimesh
def piece(q):re_=-np.ones(len(q),int);re_[q]=range(q.sum());f=sea['F'][q[sea['F']].all(1)];return trimesh.Trimesh(sea['P'][q],re_[f],process=False),sea['W'][q]
def near(W,V,P):w=1/(((P[:,None]-V[None])**2).sum(2)+1e-4)**2;w/=w.sum(1,keepdims=True);return w@W
# breast: overlapping feathers from under the ruff to the thighs, ivory running into her colour, each tipped with it
Tm,Tw=piece(trunk);h0,b0=np.array(LOOK['hair'][0]),np.array(LOOK['breast'])
for i,z in enumerate(np.linspace(.52,-.34,15)):
  for a in np.linspace(-1.55,1.55,15 if i%2 else 14):
    d=np.array([np.sin(a),-np.cos(a),0.]);o=np.array([0,1.53,z]);hit=Tm.ray.intersects_location([o+d*2],[-d],multiple_hits=False)[0]
    if not len(hit):continue
    P,F,U=leaf(hit[0]+d*.006,np.array([d[0]*.10,d[1]*.10,-1.])+d*.10,d,.155*rng.uniform(.92,1.1),.098,.20);u=np.clip(i/14*1.15-.1+rng.normal(0,.05)+.25*(abs(a)/1.55)**3,0,1);t=U[:,1:2]
    C=(h0*(1-u)+b0*u)*(1-.35*t**3)+np.array(LOOK['metal'])*.35*t**3;put('Simurgh skin',P,F,cell(U,1,1),near(Tw,Tm.vertices,P),C*rng.uniform(.92,1.05))
# the arm of the wing: small down in rows from the leading edge back
Am,Aw=piece(arm);rr=np.random.default_rng(5);pts,fi=trimesh.sample.sample_surface_even(Am,420,seed=4);nn=n_(sea['N'][arm][Am.faces[fi]].mean(1))
for p,q in zip(pts,nn):
  if q[1]>.35:continue
  al=np.array([.30,0,-1.])-q*(np.array([.30,0,-1.])@q)
  if np.linalg.norm(al)<.35:al=np.array([.35,-.9,-.2])
  P,F,U=leaf(p-n_(al)*.03,n_(al)+q*.10,q,.125*rr.uniform(.85,1.15),.080,.2,4);u=np.clip((p[0]-.45)/.75+.7*max(q[1],0)+rr.normal(0,.08),0,1);t=U[:,1:2]**3;C=(h0*(1-u)+b0*np.array([.62,.72,.72])*u)*(1-.4*t)+np.array(LOOK['metal'])*.4*t
  both('Simurgh skin',P,F,cell(U,1,1),near(Aw,Am.vertices,P),C*rr.uniform(.85,1.05))
K=at['shank_L'];A=at['talon_L'];wt=lambda P,a,b,o,d,r:(lambda t:np.array(bone(a,len(P))*(1-t)[:,None]+bone(b,len(P))*t[:,None]))(np.clip(((P-o)@d)/r+.5,0,1))
ax=np.linspace(-.10,1.06,13);R=np.interp(ax,[-.10,.10,.35,.65,.9,1.06],[.095,.135,.132,.090,.055,.040]);C=HIP+DRUM*LEG['drum']*ax[:,None]
P,F,U=tube(C,R,14,1.12);both('Simurgh skin',P,F,cell(U*[1,1],1,0),wt(P,'thigh_L','shank_L',K,DRUM,.10),np.array(LOOK['drum'][0])*.62)
up,sd=n_(np.cross(DRUM,[1,0,0])),np.array([1.,0,0]);sd=n_(sd-DRUM*(sd@DRUM));up=np.cross(DRUM,sd)
rows=11
for i in range(rows):                                # drumstick feathers, small at the hip, long over the shank
  t=.0+.92*i/(rows-1);r=np.interp(t,ax,R);m=11 if i%2 else 10
  for j in range(m):
    a=2*np.pi*(j+.5*(i%2))/m+rng.normal(0,.05);o=np.cos(a)*sd+1.12*np.sin(a)*up;L=np.interp(t,[0,.6,1],[.12,.15,.17])*rng.uniform(.9,1.1)
    P,F,U=leaf(HIP+DRUM*LEG['drum']*t+o*r*1.0,DRUM+o*np.interp(t,[0,.5,1],[.18,-.02,.10]),o,L,.085*np.interp(t,[0,1],[1.05,.72]))
    q=np.clip(t*1.1+rng.normal(0,.10),0,1);C_=np.array(LOOK['drum'][0])*(1-q)+np.array(LOOK['drum'][1])*q
    both('Simurgh sea' if t>.45 and STAR>1 else 'Simurgh skin',P,F,cell(U,*((1,1) if not(t>.45 and STAR>1) else (0,2))),wt(P,'thigh_L','shank_L',K,DRUM,.16),C_*rng.uniform(.88,1.06) if not(t>.45 and STAR>1) else (1,1,1))
ax=np.linspace(-.06,1.03,18);R=np.interp(ax,[-.06,.08,.3,.75,.92,1.03],[.046,.050,.036,.032,.040,.044]);C=K+SHANK*LEG['shank']*ax[:,None]
P,F,U=tube(C,R,12,1.15,lambda i,a:.05*np.cos(np.pi*i));lc=np.array(LOOK['leg']);both('Simurgh bronze',P,F,cell(U*[1,.98],2,1),wt(P,'shank_L','talon_L',A,SHANK,.05),lc*np.where(np.arange(len(P))//13%2,1.05,.80)[:,None])
FT=turn(TOE).as_matrix();foot=lambda p:A+np.asarray(p)@FT.T                          # drawn standing: toes forward, sole down, then laid back to rest
H=.052                                                                               # the ankle's height over the ground
for yaw,L,back in ((-26,.21,0),(2,.25,0),(30,.20,0),(178,.12,1)):
  a=yaw*np.pi/180;d=np.array([np.sin(a),0,np.cos(a)]);t=np.linspace(0,1,13);C=d*(L*t)[:,None];C[:,1]=np.interp(t,[0,.2,.5,.8,1],[.004,.006,-.020,-.026,-.024])+.007*np.sin(t*np.pi*3)
  P,F,U=tube(C,.030*np.interp(t,[0,.12,.3,.45,.62,.78,.9,1],[1.1,1.05,.84,.98,.78,.90,.80,.42]),9,.92);both('Simurgh bronze',foot(P),F,cell(U,2,1),bone('talon_L',len(P)),lc*(.86+.16*np.cos(t*np.pi*8))[:,None].repeat(10,1).reshape(-1,1))
  t=np.linspace(0,1,9);e=C[-1];q=e+d*(.098*np.sin(t*1.25))[:,None]*[1,0,1]+np.array([0,1,0])*(.028*np.sin(t*2.4)-.052*t**2)[:,None]
  P,F,U=tube(q,.0215*(1-t)**.7+.0006,8,1.15);both('Simurgh claw',foot(P),F,cell(U,0,0),bone('talon_L',len(P)),(.09,.065,.05) if STAR<3 else (.30,.20,.09))
P,F,U=tube(np.array([[0,.045,-.02],[0,.02,-.008],[0,-.012,.006],[0,-.03,.012]]),[.036,.050,.050,.030],10);both('Simurgh bronze',foot(P),F,cell(U,2,1),bone('talon_L',len(P)),lc*.9)

# ---------- hair: fine strands on soft curved cards, cut out by their own picture
def strands(f,n=512):
  a=np.zeros((n*2,n*2,2),'f4');im=Image.new('LA',(n*2,n*2),(120,0));d=ImageDraw.Draw(im);r=np.random.default_rng(3)
  for lay,(cnt,lo,hi) in enumerate(((230,95,150),(270,140,215),(170,190,255))):
    for _ in range(cnt):
      b=r.integers(0,4);x0=(b+r.uniform(.04,.96))*.25;mid=(b+.5)*.25;L=r.uniform(.55,1.0)*(1-.35*abs(x0-mid)/.125);y=np.linspace(0,L,26);wob=r.normal(0,.008);ph=r.uniform(0,6);conv=(mid-x0)*.75
      x=x0+conv*(y/max(L,.01))**2.2+wob*np.sin(y*7+ph);v=int(r.uniform(lo,hi));w=r.uniform(2.2,5.)
      for i in range(25):
        ww=max(1,int(round(w*(1-(y[i]/L)**3*.8))));d.line([(x[i]*n*2,y[i]*n*2),(x[i+1]*n*2,y[i+1]*n*2)],fill=(int(v*(.80+.20*min(1,y[i]*3))),255),width=ww)
  im=im.resize((n,n),Image.LANCZOS);L_,A_=im.split();l=np.asarray(L_).astype('f4');al=np.asarray(A_).astype('f4')/255
  s=np.asarray(Image.fromarray((l*al).astype('u1')).filter(ImageFilter.GaussianBlur(6))).astype('f4');w=np.asarray(Image.fromarray((al*255).astype('u1')).filter(ImageFilter.GaussianBlur(6))).astype('f4')/255;fillc=np.where(al>.5,l,s/np.maximum(w,.02)).clip(60,255)
  Image.merge('RGBA',[Image.fromarray(fillc.astype('u1'))]*3+[Image.fromarray((al*255).astype('u1'))]).save(f)
if not os.path.exists('/tmp/hair.png'):strands('/tmp/hair.png')
def lock(root,flow,out,L,w,lift,sag,wave,seg=8,outw=None):
  t=np.linspace(0,1,seg);flow=n_(flow);out=n_(out-flow*(out@flow));side=np.cross(flow,out);ph=rng.uniform(0,6)
  C=root+flow*(L*t)[:,None]+out*(L*(lift*np.sin(t*np.pi*.72)-sag*t**2))[:,None]+side*(L*wave*np.sin(t*4.2+ph)*t)[:,None]
  T=n_(np.gradient(C,axis=0));P=[];UV=[];k=rng.integers(0,4)
  for i in range(seg):
    s=n_(np.cross(T[i],out));nn=np.cross(s,T[i]);ww=w*np.interp(t[i],[0,.15,.6,1],[.7,1.,.95,.6])
    for a in (-1,0,1):P.append(C[i]+s*a*ww/2-nn*abs(a)*ww*.20);UV.append(((k+.5+a*.47)/4,t[i]*.98+.01))
  F=[]
  for i in range(seg-1):
    for j in (0,1):a=3*i+j;F+=[(a,a+1,a+3),(a+1,a+4,a+3)]
  # soft light: normals lean outward, so a tuft reads as one mass and not as flat strips
  P=np.array(P);F=np.array(F);fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);N=np.zeros_like(P)
  for q in range(3):np.add.at(N,F[:,q],fn)
  N=n_(N);N*=np.sign((N@out)+1e-9)[:,None];N=n_(N*.55+out*.6+[0,.12,0]);return P,F,np.array(UV),N,t.repeat(3)
HEAD=np.array([0,1.80,.93]);CH=np.array([0,1.555,.36]);AX=n_(CH-HEAD);UPV=n_(np.cross(AX,[1,0,0]));UPV*=np.sign(UPV[1])
hair0,hair1=[np.array(h) for h in LOOK['hair']]
def soft(P,t,ang):   # near the root the neck or head carries it, then the loose bones of the mane
  z=P[:,2];hd=np.clip((z-.74)/.18,0,1);W=bone('head',len(P))*hd[:,None]+bone('neck',len(P))*(1-hd)[:,None];lo=np.clip((-np.sin(ang)-.25)/.5,0,1);s='L' if np.cos(ang)>0 else 'R'
  k=np.clip((.70-z)/.30,0,1)[:,None];loose=(np.clip(t*1.35-.25,0,1)*.80)[:,None]
  X=lo*(bone('Throat.02',len(P))*(1-k)+bone('Throat.03',len(P))*k)+(1-lo)*(bone(f'Windlock.{s}.02',len(P))*(1-k)+bone(f'Windlock.{s}.03',len(P))*k);return W*(1-loose)+X*loose
def tuft(s,ang,L,w,lift=.16,sag=.05,shade=1.):
  r=np.interp(s,[0,.25,.6,1],[.128,.150,.185,.225]);o=np.cos(ang)*np.array([1.,0,0])+np.sin(ang)*UPV;root=HEAD+AX*s*np.linalg.norm(CH-HEAD)+o*r
  P,F,U,N,t=lock(root,AX+o*.10,o,L,w,lift,sag,.085*rng.uniform(.6,1.5));q=np.clip(t*1.1-.2+rng.normal(0,.12),0,1)[:,None];C=(hair0*(1-q)+hair1*q)*shade*rng.uniform(.90,1.06)
  put('Wind-combed ivory',P,F,U,soft(P,t,ang),C,N)
S=LOOK['locks'];nr=8
for i in range(nr):
  s=1-i/(nr-1);m=[17,17,16,16,15,14,13,11][i]
  for j in range(m):
    a=2*np.pi*(j+.5*(i%2))/m+rng.normal(0,.08);top=np.sin(a)
    if i==nr-1 and top<-.35:continue                  # not over the jaw
    L=np.interp(s,[0,.3,1],[.44,.60,.58])*(1+.25*max(0,top)+.20*max(0,-top))*S*rng.uniform(.8,1.2);tuft(s,a,L,.100*rng.uniform(.8,1.2),lift=.17+.06*(1-s)+rng.normal(0,.03),sag=.0+.06*max(0,-top),shade=.86+.14*(1-s)*.6+.08*top)
for i in range({1:20,2:30,3:44}[STAR]):                 # long loose locks from the crown and behind the ears
  a=np.pi*rng.uniform(-.15,1.15);tuft(rng.uniform(.0,.6),a,rng.uniform(.70,1.0)*S,.055,lift=.27+rng.normal(0,.05),sag=.02,shade=1.05)
for s in (1,-1):                                      # fringe on the ears, as a saluki has
  for i in range(6):
    p=np.array([s*(.125+.010*i),1.900+.022*i,.93-.030*i]);P,F,U,N,t=lock(p,np.array([s*.35,-.55,-.75]),np.array([s*1.,.1,.1]),.21*rng.uniform(.8,1.1),.062,.12,-.02,.05,6);put('Wind-combed ivory',P,F,U,bone('ear_L' if s>0 else 'ear_R',len(P)),hair0*(1-.12*t[:,None]),N)

# ---------- crest and diadem
def plume(root,flow,up,L,eye,w0=.007,col=None):       # a crown feather: bare quill, then a small fan with an eye
  t=np.linspace(0,1,9);side=n_(np.cross(flow,up));C=root+n_(flow)*(L*t)[:,None]+up*(L*.34*np.sin(t*1.9))[:,None];P,F,U=tube(C,w0*(1-.6*t),5);W=bone('head',len(P));put('Simurgh bronze',P,F,cell(U,0,0),W,LOOK['metal'])
  T=n_(C[-1]-C[-3]);nn=n_(np.cross(side,T));nn*=np.sign(nn@up+1e-9);P=[];UV=[];ts=np.linspace(0,1,7)
  for u in ts:
    ww=eye*np.interp(u,[0,.2,.5,.75,.92,1],[.10,.50,1.,.92,.45,.04])
    for a in (-1,0,1):P.append(C[-3]+T*u*eye*1.75+side*a*ww/2-nn*abs(a)*ww*.10+nn*.02*eye*np.sin(u*3));UV.append((.5+a*.5*ww/eye,.12+.80*u))
  F=[]
  for i in range(6):
    for j in (0,1):a=3*i+j;F+=[(a,a+1,a+3),(a+1,a+4,a+3)]
  put('Simurgh sea',np.array(P),F,cell(np.array(UV),2,2),bone('head',len(P)),(1,1,1))
m=LOOK['crest'];L0={1:.20,2:.27,3:.36}[STAR]
for i in range(m):
  x=(i-(m-1)/2)/max(1,(m-1)/2);plume(np.array([.050*x,1.952-.010*x*x,1.02-.02*abs(x)]),np.array([.62*x,.62,-.62-.0*abs(x)]),n_(np.array([.05*x,.80,-.10])),L0*(1-.20*x*x),{1:.060,2:.074,3:.092}[STAR])
# the band sits on the skull itself: a ring of rays cast in at the head's own skin
q=np.concatenate([np.flatnonzero(c_==i) for c_ in [comps(sk)[1]] for i in np.unique(c_) if (c_==i).sum()==722]);S_=sk['P'][q]
def skull(d,o):
  d=n_(np.asarray(d,float));v=S_-o;t=v@d;r=np.linalg.norm(v-t[:,None]*d,axis=1);w=np.exp(-(r/.018)**2)*(t>0);return o+d*(w@t/w.sum())
o=np.array([0,1.80,1.07]);ring=[]
for a in np.linspace(-1.22,1.22,25):
  d=np.array([np.sin(a),np.cos(a),0]);d=d+np.array([0,0,.34*np.cos(a)**2-.20]);ring.append(skull(d,o)+n_(d)*.004)
ring=np.array(ring);ring[1:-1]=(ring[:-2]+2*ring[1:-1]+ring[2:])/4
if STAR>1:
  P,F,U=tube(ring,np.full(25,.0085 if STAR==2 else .010),7,1.5);put('Simurgh bronze',P,F,cell(U,0,0),bone('head',len(P)),LOOK['metal'])
def bead(p,r,col,mat,sq=(1,1,1),n=8):
  P=[];F=[]
  for i in range(n//2+1):
    for j in range(n+1):a=np.pi*i/(n//2);b=2*np.pi*j/n;P.append(np.array([np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)])*r*sq+p)
  for i in range(n//2):
    for j in range(n):a=i*(n+1)+j;F+=[(a,a+n+1,a+1),(a+1,a+n+1,a+n+2)]
  P=np.array(P);put(mat,P,F,cell(np.full((len(P),2),.5),0,0),bone('head',len(P)),col,n_((P-p)/np.asarray(sq)))
if STAR>1:
  mid=ring[12]+[0,.006,.010]
  bead(mid,.019 if STAR==2 else .024,(.05,.62,.60) if STAR==2 else (.70,.03,.05),'Simurgh claw',(.85,1.15,.7),12)
  for i in range(2,23,2 if STAR==3 else 4):
    if abs(i-12)>1:bead(ring[i]+n_(ring[i]-o)*.009,.0085,(1.,.97,.90),'Simurgh claw',n=6)

# ---------- together, then her clips
M=[]
for mat,L in parts.items():
  o=0;Fs=[]
  for p in L:Fs.append(p[1]+o);o+=len(p[0])
  M.append(g.prim(dict(mat=MAT[mat],P=np.vstack([p[0] for p in L]),F=np.vstack(Fs),N=np.vstack([p[2] for p in L]),UV=np.vstack([p[3] for p in L]),W=np.vstack([p[4] for p in L]),C=np.vstack([p[5] for p in L]))));print(mat,o,len(np.vstack(Fs)))
g.mesh()['primitives']=M
def brighten(i,f):   # her blues and golds, lifted out of the dark; the plain grey squares are left alone
  im=g.j['images'][i];v=g.j['bufferViews'][im['bufferView']];o=v.get('byteOffset',0);open('/tmp/a.jpg','wb').write(bytes(g.b[o:o+v['byteLength']]));a=np.asarray(Image.open('/tmp/a.jpg').convert('RGB')).astype('f4')/255;h=len(a)*2//3
  b=a[h:];l=b.max(2,keepdims=True);b=b*(np.power(l,.44 if STAR==1 else .60)/np.maximum(l,.02));m_=b.mean(2,keepdims=True);b=np.clip(m_+(b-m_)*1.18,0,1);a=a.copy();a[h:]=b;t=h//2;a[:t]=np.clip(.90+(a[:t]-a[:t].mean())*.50,0,1);a[t:h]=np.clip(.86+(a[t:h]-a[t:h].mean())*.70,0,1);Image.fromarray((a*255).astype('u1')).save(f,quality=93)
brighten(0,'/tmp/sea.jpg');sea_t=g.image('/tmp/sea.jpg','image/jpeg')
mt=g.j['materials']
for m_ in mt:
  if m_['name']!='Wind-combed ivory':m_['pbrMetallicRoughness']['baseColorTexture']=dict(index=sea_t)
mt[MAT['Simurgh sea']]['pbrMetallicRoughness'].update(baseColorTexture=dict(index=sea_t),metallicFactor=.12,roughnessFactor=.46);iv=mt[MAT['Wind-combed ivory']];iv['pbrMetallicRoughness'].update(baseColorTexture=dict(index=g.image('/tmp/hair.png','image/png')),roughnessFactor=.62,metallicFactor=0);iv.update(alphaMode='MASK',alphaCutoff=.38)
mt[MAT['Simurgh aqua']]['emissiveFactor']=[v*.42 for v in LOOK['eye']];mt[MAT['Simurgh claw']]['pbrMetallicRoughness'].update(roughnessFactor=.24,metallicFactor=.05);mt[MAT['Simurgh bronze']]['pbrMetallicRoughness'].update(roughnessFactor=.40,metallicFactor=.62)
clips.make(g,STAR,dict(drum=DRUM,shank=SHANK,toe=TOE,foot=H));g.write(sys.argv[3])
