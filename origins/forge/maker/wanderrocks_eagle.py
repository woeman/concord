# The eagle: a small golden eagle from bird.py. Its feathers are laid with it open, it is folded or half spread by the birds' own mover, and then it hangs on six bones.
import bird as bd,copy,flock
from types import SimpleNamespace
SP=copy.deepcopy(bd.EAGLE);SP['wing']['scale']=.92 if STAR==2 else 1.12;SP['head']=1.26
bk=bd.Bird(SP);EF=Figure(FG.tag+'e',bk.B,bk.J);BR,DK,TAN=G_(138,92,56),G_(82,54,38),G_(206,158,102)
h=bk.L['head'][0];bv,bf=mesh(bk.body,(-.50,.10,-.66),(.50,1.55,.62),.014,2400);hv,hf=mesh(bk.headsolid,(-.24,h[1]-.24,h[2]-.27),(.24,h[1]+.26,h[2]+.31),.009,1300);kv,kf=mesh(bk.beak,(-.12,h[1]-.20,h[2]+.07),(.12,h[1]+.14,h[2]+.42),.006,420);lv,lf=mesh(bk.lower,(-.10,h[1]-.12,h[2]+.07),(.10,h[1]+.04,h[2]+.38),.007,140);fv,ff=mesh(bk.foot,(.0,-.01,-.22),(.42,.36,.34),.009,700)
bw=bk.follow(bv,bf);hw=bk.follow(hv,hf,4,['neck_2','head']);fw=bk.footw(fv);mv,mf,_=bd.mirror(fv,ff);bN=normals(bv,bf)
def seeds(V,F,N,size,fl):p,f,b=bd.sow(V,F,size,.46,5,7);n=n_(np.einsum('ij,ijk->ik',b,N[F[f]]));d=fl(p);d=n_(d-n*(d*n).sum(1,keepdims=True));return p,d,n,np.einsum('ij,ij->i',b,size[F[f]])
SB=seeds(bv,bf,bN,np.interp(bv[:,1],[.2,.5,.9,1.3],[.06,.08,.09,.085]),bd.flow_body);SH_=seeds(hv,hf,normals(hv,hf),np.full(len(hv),.060),lambda p:(lambda q:np.stack([q[:,0]*2.2,.25-1.1*smooth(-q[:,2],-.10,.06),-1+.6*smooth(-q[:,2],-.02,.10)],1))((p-bk.J['head'])/SP['head']))
def epaint(p,n,b,g):
    c=np.zeros((len(p),3));hh=np.zeros(len(p));ro=np.full(len(p),.78)
    k=g==0;H,E,Q=bd.shingle(p[k],*SB);c[k]=(BR*(1-smooth(p[k,1],.95,1.35)[:,None]*.5)+TAN*smooth(p[k,1],.95,1.35)[:,None]*.5)*(.62+.55*H+.18*(Q-.5))[:,None];hh[k]=.008*H
    k=g==1;H,E,Q=bd.shingle(p[k],*SH_);q=(p[k]-bk.J['head'])/SP['head'];w=smooth(-q[:,2],-.10,.05)[:,None];c[k]=(BR*1.1*(1-w)+TAN*w)*(.62+.52*H)[:,None];hh[k]=.005*H
    k=(g==2)|(g==3);q=(p[k]-bk.J['head'])/SP['head'];ce=smooth(-q[:,2],-.150,-.138)[:,None];c[k]=G_(66,60,58)*(1-ce)+G_(224,176,62)*ce;ro[k]=.35
    k=g==4;c[k]=G_(216,168,64)*(1+.16*N2(p[k],40.))[:,None];ro[k]=.5
    return np.clip(c*1.12,0,1),hh,ro,0*ro
bd.skin(EF,[(bv,bf,bw,0),(hv,hf,hw,1),(kv,kf,EF.bone('head',len(kv)),2),(lv,lf,EF.bone('jaw',len(lv)),3),(fv,ff,fw,4),(mv,mf,bd.swapw(bk,fw),4)],'eagle',768,320,256,epaint);EF.tex['eagle']['shine']=128
bd.feathersheet(EF.tag+'-feather',1024,5);FG.tex['eagle']=EF.tex['eagle'];FG.tex['feather']=dict(c=EF.tag+'-feather-c.png',n=EF.tag+'-feather-n.png',rough=.76,metal=0,size=320,bumps=256,two=1)
class Few(bd.Blades):      # half the faces: one sheet, seen from both sides
    def add(s,*a,**k):k['both']=False;k['cols']=3;super().add(*a,**k)
BL={}
def ecol(kind,c,i):
    r=np.random.default_rng(int(1000+i*7+abs(c)*31));j=r.uniform(.86,1.12);b=DK*1.15 if kind=='great' else BR*1.12
    def f(t,x):bar=.10*np.sin(t*34+i) if kind=='great' else 0*t;return b*((.72+.42*smooth(t,0,.5)+bar)*j)[:,None]*(1-.25*smooth(t,.7,1.)*(kind=='great'))[:,None]+TAN*(.10*np.abs(x))[:,None]
    return f
bl=lambda kind:BL.setdefault(kind,Few())
bd.tail(bk,ecol,bl,th=.012)
for m in (1,-1):bd.wing(bk,m,ecol,bl,th=.012,seed=3+m);bd.armcoat(EF,bk,m,lambda p,t:(BR*1.05)*(.75+.40*smooth(t,.05,.8))[:,None]+TAN*.18*smooth(t,.6,1.)[:,None],size=.28,under=BR*.7)
for q in BL.values():q.put(EF,'hide|feather')
bd.plumage(EF,bk,(bv,bf,bw,bN),lambda p:(BR*(1-.45*smooth(p[:,1],1.0,1.35))[:,None]+TAN*.45*smooth(p[:,1],1.0,1.35)[:,None])*1.05,shoulder=lambda p,u:np.repeat((BR*1.05)[None],len(p),0),gap=1.9,size=1.6)
bd.claws(EF,bk,'hide|feather',G_(34,28,26))
C_,er,_=bk.eyes()
for m,c in zip((1,-1),C_):b,bq=boss(er*1.02,70,1.);out=n_(A_([m*.86,.02,.50]));w=(b@out)/er;EF.put('silk|eye',b+c,bq,None,'head',np.where((w>.72)[:,None],G_(20,14,10),G_(228,150,40)))
bd.brows(EF,bk,'hide|feather',BR*.9)
# the way it sits
STAND=dict(body=(-14,0,0),chest=(-6,0,0),neck=(-6,-4,0),head=(4,26,0),wL=(-4,0,0,1.,0,0),wR=(-4,0,0,1.,0,0),tail=(-34,0,0),curl=(34,)) if STAR==2 else dict(body=(12,0,0),chest=(-6,0,0),neck=(-4,-8,0),head=(8,-34,0),wL=(46,-26,6,.05,10,6),wR=(48,-26,6,.05,10,6),tail=(-10,0,0),fan=(12,),curl=(34,))
FW=flock.Fowl(SimpleNamespace(B=bk.B,J=bk.J,UP=bk.UP),SP,STAND);FW.td=n_(np.array(SP['tail']['dir'],float));Ge,Xe=FW.solve({k:A_(v,float) for k,v in FW.stand.items()})
PERCH=A_([.80,1.115,.24]) if STAR==2 else A_(next(h for h in (ROCK.ray_cast((x,3.,z),(0,-1,0))[0] for x,z in ((1.10,.34),(1.06,.30),(1.02,.26),(1.02,.20))) if h is not None and h[1]>1.2))-[0,.012,0];ES=.40 if STAR==2 else .52;EY=eu((0,-18 if STAR==2 else 42,0));f0=(Xe['leg_L_4']+Xe['leg_R_4'])/2-[0,.055,0];TOW=lambda p:PERCH+ES*(p-f0)@EY.T
SIX=['bird','bhead','bwing_L','bwing_R','btip_L','btip_R'];bone('bird',TOW(Xe['hips']));bone('bhead',TOW(Xe['neck_1']),'bird')
for q in 'LR':bone(f'bwing_{q}',TOW(Xe[f'wing_{q}_1']),'bird');bone(f'btip_{q}',TOW(Xe[f'wing_{q}_2']),f'bwing_{q}')
def six(n):
    if n in('neck_2','head','jaw'):return {'bhead':1.}
    if n=='neck_1':return {'bhead':.5,'bird':.5}
    if n[:4]in('wing','fan_','flex'):q=n.split('_')[1];return {f'bwing_{q}':1.} if n.endswith('_1') and n[:4]=='wing' else {f'btip_{q}':1.}
    return {'bird':1.}
MP=np.zeros((len(bk.B),len(B)))
for i,n in enumerate(bk.B):
    for k,v in six(n).items():MP[i,B.index(k)]=v
FG.B=B
for k,l in FG.p.items():FG.p[k]=[(X,F,N,U,np.pad(W,((0,0),(0,len(B)-W.shape[1]))),C) for X,F,N,U,W,C in l]
GA,XA,JA=(A_([D[b] for b in bk.B]) for D in (Ge,Xe,bk.J));nb_=0
for k,l in EF.p.items():
    for X,F,N,U,W,C in l:W=W/W.sum(1,keepdims=True);P=np.einsum('vb,vbi->vi',W,XA[None]+np.einsum('bij,vbj->vbi',GA,X[:,None]-JA[None]));Nn=n_(np.einsum('vb,bij,vj->vi',W,GA,N));FG.put(k,TOW(P),F,U,W@MP,C,Nn@EY.T);nb_+=len(F)
print('eagle faces',nb_)
if STAR==2:      # the dead branch it sits on
    e0=A_([.10,1.12,.06]);C=curve([e0,[.34,1.07,.20],[.60,1.07,.25],[.86,1.09,.23],[1.12,1.17,.18],[1.24,1.26,.16]],20);W=np.repeat(pad0(W1('tree_1'))[None],20,0) if 'pad0' in globals() else np.repeat(FG.bone('tree_1',1),20,0);limb(C,np.interp(np.linspace(0,1,20),[0,.4,.8,1],[.055,.036,.022,.006]),W,8,2)
    for a,b,r in (((.92,1.10,.22),(1.10,1.06,.32),.014),((1.06,1.15,.19),(1.12,1.28,.10),.012),((.42,1.07,.22),(.52,1.19,.34),.014)):limb(bez([a,(A_(a)+b)/2+[0,.02,0],b],6),r*np.linspace(1,.25,6),W[:6],6,1)
