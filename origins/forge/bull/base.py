# joins two of our own sculpts on Agora's bull-man skeleton; writes base.npz (glTF space: y up, z front, x his left)
import numpy as np
from dump import *
def load(f):
  g=G(f);sk=g.j['skins'][0];nm=[g.N[i]['name'] for i in sk['joints']];I=g.acc(sk['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1).astype('f8');J={n:np.linalg.inv(I[k])[:3,3] for k,n in enumerate(nm)}
  p=next(n for n in g.N if 'mesh' in n and 'skin' in n);p=g.j['meshes'][p['mesh']]['primitives'][0];A=p['attributes']
  return dict(P=g.acc(A['POSITION']).astype('f8'),N=g.acc(A['NORMAL']).astype('f8'),UV=g.acc(A['TEXCOORD_0']).astype('f8'),Jn=g.acc(A['JOINTS_0']).astype(int),W=g.acc(A['WEIGHTS_0']).astype('f8'),F=g.acc(p['indices']).reshape(-1,3).astype(int),nm=nm,J=J)
def rot(a,b):
  a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);v=np.cross(a,b);c=a@b;K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K+K@K/(1+c)
O=G('p1.glb');Bn=[O.N[i]['name'] for i in O.j['skins'][0]['joints']];OJ={O.N[i]['name']:O.world(i)[:3,3] for i in O.j['skins'][0]['joints']}
U,K=load('r-ullikummi.glb'),load('r-karakoncolos.glb')
S=1.08;ARM=1.03
# new resting joints
J=dict(OJ);u=U['J'];base=OJ['spine_01']+[0,.045,0]
at=lambda p:base+(p-u['spine_01'])*S
hang=lambda:0
J['spine_01']=base;J['drape']=base
for k,n in (('spine_02','spine_03'),('neck','neck_01'),('head','head'),('arm_L_01','arm_L_01'),('arm_R_01','arm_R_01')):J[k]=at(u[n])
LEN={'thigh':.35,'shank':.37,'foot':.24}
for s in 'LR':
  d=lambda a,b:(OJ[b]-OJ[a])/np.linalg.norm(OJ[b]-OJ[a])
  J[f'arm_{s}_02']=J[f'arm_{s}_01']+d(f'arm_{s}_01',f'arm_{s}_02')*np.linalg.norm(u[f'arm_{s}_02']-u[f'arm_{s}_01'])*ARM
  J[f'hand_{s}']=J[f'arm_{s}_02']+d(f'arm_{s}_02',f'hand_{s}')*np.linalg.norm(u[f'arm_{s}_03']-u[f'arm_{s}_02'])*ARM
  h=OJ[f'leg_{s}_01']+[0,.045,0];J[f'leg_{s}_01']=h;J[f'leg_{s}_02']=h+d(f'leg_{s}_01',f'leg_{s}_02')*LEN['thigh'];J[f'foot_{s}']=J[f'leg_{s}_02']+d(f'leg_{s}_02',f'foot_{s}')*LEN['shank']
if __name__=='__main__':
  print({k:np.round(v,3).tolist() for k,v in J.items()})
  def pose(M,T,keep):
    # T: bone -> (target bone, 3x3, source joint, target joint)
    X=np.zeros_like(M['P']);Nn=np.zeros_like(X);W=np.zeros((len(X),len(Bn)))
    for k in range(4):
      for b,n in enumerate(M['nm']):
        q=(M['Jn'][:,k]==b)&(M['W'][:,k]>0)
        if not q.any():continue
        t,R,a,c=T[n];w=M['W'][q,k][:,None];X[q]+=w*((M['P'][q]-a)@R.T+c);Nn[q]+=w*(M['N'][q]@np.linalg.inv(R));W[q,Bn.index(t)]+=w[:,0]
    f=keep[M['F']].all(1);F=M['F'][f];use=np.unique(F);m=-np.ones(len(X),int);m[use]=np.arange(len(use));Nn/=np.linalg.norm(Nn,axis=1)[:,None]+1e-9
    return dict(P=X[use],N=Nn[use],UV=M['UV'][use],W=W[use],F=m[F],S=M['P'][use])
  def keepidx(F,k):return np.unique(F[k[F].all(1)])
  I=np.eye(3);T={}
  for n in ('root','spine_01','spine_02'):T[n]=('spine_01',I*S,u['spine_01'],J['spine_01'])
  for n in ('spine_03','arm_L_collar','arm_R_collar'):T[n]=('spine_02',I*S,u['spine_01'],J['spine_01'])
  T['neck_01']=('neck',I*S,u['neck_01'],J['neck']);T['head']=('head',I*S*1.06,u['head'],J['head'])
  for s in 'LR':
    R=rot(u[f'arm_{s}_02']-u[f'arm_{s}_01'],J[f'arm_{s}_02']-J[f'arm_{s}_01'])*ARM;T[f'arm_{s}_01']=(f'arm_{s}_01',R,u[f'arm_{s}_01'],J[f'arm_{s}_01'])
    R=rot(u[f'arm_{s}_03']-u[f'arm_{s}_02'],J[f'hand_{s}']-J[f'arm_{s}_02'])*ARM;T[f'arm_{s}_02']=(f'arm_{s}_02',R,u[f'arm_{s}_02'],J[f'arm_{s}_02'])
    for q in '34':T[f'arm_{s}_0{q}']=(f'hand_{s}',R,u[f'arm_{s}_03'],J[f'hand_{s}'])
    for q in '123':T[f'leg_{s}_0{q}']=(f'leg_{s}_01' if q=='1' else 'spine_01',I*S,u['spine_01'],J['spine_01'])
  P=U['P'];x=np.abs(P[:,0]);y,z=P[:,1],P[:,2]
  keep=(y>-.475)|(x>.42)
  for s in (1,-1):   # his stone legs, inside the kilt
    keep&=~((np.hypot(P[:,0]-s*.17,z+.06)<.135)&(y<-.385))
  hd=np.array([U['nm'][j] in('head','neck_01') for j in U['Jn'][np.arange(len(P)),U['W'].argmax(1)]])
  keep&=~((x>.165)&(y>.455-(x-.165)*.45)&(~hd|(x>.2)))      # the basalt columns
  keep&=~((y>.69)|((y>.60)&(z<.10)))                           # the cap
  # the kilt flares over his haunches
  fl=np.clip((-.13-y)/.30,0,1)*(x<.42);U['P']=P.copy();U['P'][:,0]*=1+.40*fl;U['P'][:,2]=(z+.03)*(1+.42*fl)-.03+.02*fl
  keep&=~(hd&(x>.118)&(y<.565))
  A=pose(U,T,keep);A['S']=P[keepidx(U['F'],keep)]
  k=K['J'];T={}
  for n in K['nm']:T[n]=('spine_01',I,k['root'],J['spine_01']+[0,.0,0])
  for s in 'LR':
    def lim(a,b,c,d,L):
      v=k[b]-k[a] if b else np.array([0,-1-k[a][1],0.]);e=v/np.linalg.norm(v);st=L/np.linalg.norm(v);w=1.0;D=I*w+(st-w)*np.outer(e,e);return rot(v,J[d]-J[c] if d else np.array([0,-1.,0]))@D
    T[f'leg_{s}_01']=(f'leg_{s}_01',lim(f'leg_{s}_01',f'leg_{s}_02',f'leg_{s}_01',f'leg_{s}_02',LEN['thigh']),k[f'leg_{s}_01'],J[f'leg_{s}_01'])
    T[f'leg_{s}_02']=(f'leg_{s}_02',lim(f'leg_{s}_02',f'leg_{s}_03',f'leg_{s}_02',f'foot_{s}',LEN['shank']),k[f'leg_{s}_02'],J[f'leg_{s}_02'])
    T[f'leg_{s}_03']=(f'foot_{s}',lim(f'leg_{s}_03',None,f'foot_{s}',None,LEN['foot']),k[f'leg_{s}_03'],J[f'foot_{s}'])
  P=K['P'];lg=np.array([n.startswith('leg') for n in K['nm']]);w=(lg[K['Jn']]*K['W']).sum(1)
  keep=(w>.55)&(P[:,1]<-.27)&(P[:,2]>-.42)&(np.abs(P[:,0])<.45)
  L=pose(K,T,keep)
  # drop loose scraps (cloak, bells)
  import scipy.sparse as sp;from scipy.sparse.csgraph import connected_components as cc
  q=np.round(L['P'],5);_,inv=np.unique(q,axis=0,return_inverse=True);inv=inv.ravel();E=np.vstack([inv[L['F'][:,[0,1]]],inv[L['F'][:,[1,2]]]]);n,c=cc(sp.coo_matrix((np.ones(len(E)),E.T),shape=(inv.max()+1,)*2));sz=np.bincount(c[inv[L['F'][:,0]]]);print('scraps',sorted(sz)[-8:],n)
  print(L['P'].min(0),L['P'].max(0),A['P'].min(0),A['P'].max(0),len(A['F']),len(L['F']))
  np.savez('base.npz',**{'a'+k:v for k,v in A.items()},**{'l'+k:v for k,v in L.items()},J=np.array([J[b] for b in Bn]),B=Bn)
