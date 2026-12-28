# Her clips. On the ground: idle, watch, salute, display and taunt are new, and she stands in all of them.
# In the air: Agora's own flights and blows, timing untouched, with her breast lifted so she never lies flat.
import re,numpy as np
from stand import *
GROUND=dict(idle=5.6,watch=2.03,salute=1.77,display=3.87,taunt=1.83,walk=1.03)
REAR=dict(flight=34,healing_feather=30,cast=34,attack=24,attack2=24,attack3=24,attack4=24,hit=34,hit2=34)
ease=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
beat=lambda t,a,b,c,d:ease((t-a)/(b-a))*(1-ease((t-c)/(d-c)))
aim=lambda a,b:R.align_vectors([b],[a])[0]
# wings: for each star at rest, and spread
REST={1:([(50,34,-70),(-14,44,-80),(-66,40,-86),(-84,30,-90)],8,-3),2:([(54,32,-68),(2,40,-78),(-40,30,-84),(-58,24,-88)],14,-3),3:([(56,30,-66),(10,38,-76),(-30,28,-82),(-48,20,-86)],18,-3)}
WIDE=([(40,20,-62),(26,22,-68),(56,10,-72),(64,4,-76)],22,0)
def mix(a,b,k):return [tuple(np.array(x)*(1-k)+np.array(y)*k) for x,y in zip(a[0],b[0])],a[1]*(1-k)+b[1]*k,a[2]*(1-k)+b[2]*k
def standing(g,star,leg,name,u):
  # u: 0 to 1 through the clip
  w=2*np.pi*u;s=np.sin;o={};bow=spread=look=nod=puff=rise=step=0.
  breath=s(w*(2 if name=='idle' else 1))
  if name=='idle':look=16*beat(u,.12,.24,.40,.52)-13*beat(u,.60,.70,.84,.95);nod=3*s(w*2+1)
  if name=='watch':look=24*beat(u,.05,.25,.45,.62)-20*beat(u,.55,.72,.82,.98);nod=-4*beat(u,.05,.3,.7,.95);rise=.5*beat(u,.1,.4,.6,.95)
  if name=='salute':bow=beat(u,.04,.38,.58,.96);spread=.55*bow
  if name=='display':spread=beat(u,.04,.24,.72,.97);rise=spread;puff=spread;nod=-14*spread;look=10*s(w*2)*spread
  if name=='taunt':spread=.85*beat(u,.05,.30,.62,.96);rise=beat(u,.05,.25,.6,.95);nod=-20*beat(u,.05,.22,.4,.6)+16*beat(u,.4,.55,.66,.95);look=8*s(w*3)*spread
  if name=='walk':step=1.;nod=5*s(w*2)
  pitch=-54-7*rise+26*bow+1.2*breath+2.0*step*s(w*2)
  o['base']=turn();o['body']=turn(pitch,0,3.0*step*s(w));o['chest']=turn(pitch-8-2.0*breath-5*puff)
  o['neck']=turn(-46+58*bow-1.5*breath-6*rise+nod*.4,look*.35);o['head']=turn(6+34*bow+nod,look,look*-.12)
  for sd,e in (('L',1),('R',-1)):o['ear_'+sd]=o['head']*turn(4*beat(u,.3,.34,.36,.42)*(e>0),0,-3*e*s(w*2))
  sway=s(w*1+.6)
  for n in g.joints:
    if n.startswith('Windlock'):k=int(n[-1]);o[n]=turn(-40+8*(k-1)+30*bow+2.5*k*s(w*2-k*.7)*.6-3*k*rise,look*.5,(3*sway if '.L.' in n else 3*sway)*.3*k)
    if n.startswith('Throat'):k=int(n[-1]);o[n]=turn(-50+4*k+40*bow+1.6*k*s(w*2-k*.8),look*.3,1.2*k*sway)
  W=mix(REST[star],WIDE,spread);flex=2.2*breath
  W=([(a+flex*(1-.2*i)+2*step*s(w*2-i*.5),b,c) for i,(a,b,c) in enumerate(W[0])],W[1]+1.2*s(w*2+1),W[2]);wing(o,*W)
  # legs: feet stay where they are and the bones reach for them
  lift=.02*rise-.10*bow+.006*breath-.012*step*abs(s(w));D1={};hip={}
  L1,L2=[np.linalg.norm(g.at[b]-g.at[a]) for a,b in (('thigh_L','shank_L'),('shank_L','talon_L'))]
  full=.955*(L1+L2);Y=full+leg['foot']+lift*.6;off={s_:o['body'].apply(g.at['thigh_'+s_]-g.at['body']) for s_ in 'LR'}
  by=Y-off['L'][1]*.5-off['R'][1]*.5;bz=-off['L'][2]+.02;bp=np.array([.012*step*s(w),by,bz])
  for sd,e in (('L',1),('R',-1)):
    h=bp+off[sd];ph=u+(0 if e>0 else .5);ph%=1;st=step;foot=np.array([e*.135,leg['foot']+st*.13*beat(ph,.0,.2,.3,.5),.03+st*(.17*np.cos(2*np.pi*ph) if ph>.5 else -.17*np.cos(2*np.pi*ph)*-1)])
    v=foot-h;d=min(np.linalg.norm(v),(L1+L2)*.998);v=v/np.linalg.norm(v);a=np.arccos(np.clip((L1*L1+d*d-L2*L2)/(2*L1*d),-1,1))
    ax=np.cross(v,[0,0,1.]);ax/=np.linalg.norm(ax);k1=R.from_rotvec(-ax*a).apply(v);knee=h+k1*L1;k2=(h+v*d-knee)/L2
    m=np.array([e,1,1]);o['thigh_'+sd]=aim(leg['drum']*m,k1);o['shank_'+sd]=aim(leg['shank']*m,k2);tp=st*28*beat(ph,.0,.12,.3,.5);o['talon_'+sd]=turn(0,e*9)*turn(-leg['toe']+tp)
  # the train
  xs={n:(g.at0[n][0]/.099,(g.at0[n][1]-1.439)/.137) for n in g.joints if re.match(r'tail_\d\da$',n)};sweep={1:1.,2:1.75,3:2.45}[star];up={1:.45,2:.75,3:1.}[star]*(spread if name in('display','taunt') else 0)
  o['tail0']=turn(-46+8*bow-10*up)
  for n,(x,h) in xs.items():
    for k,c in enumerate('abc'):
      rs=(1.4+.9*k)*s(w*1+x*1.4-k*.7)
      low=R.from_euler('y',x*[13,20,26][k]*sweep,degrees=True)*turn([[-46,-17,5],[-34,-6,9],[-24,4,15]][star-1][k]+10*h+.5*rs,0,0)
      hi=R.from_euler('z',-x*(56 if star==3 else 46)*+rs*.6,degrees=True)*R.from_euler('x',[62,78,90][k]-7*h+rs*.5+16*bow,degrees=True)
      o[n[:-1]+c]=slerp(low,hi,up) if up>0 else low      # in her display the train is raised, its eyes facing the way she faces
  return o,bp
def slerp(a,b,k):return a*R.from_rotvec((a.inv()*b).as_rotvec()*k)
def local(g,o):
  q={}
  for n in order(g):
    p=g.up[n];w=o.setdefault(n,o[p] if p else R.identity());q[n]=(o[p].inv()*w if p else w).as_quat()
  return q
def order(g):
  out=[]
  def go(n):
    if n in out:return
    if g.up[n]:go(g.up[n])
    out.append(n)
  for n in g.joints:go(n)
  return out
def smooth(q):
  q=np.array(q)
  for i in range(1,len(q)):
    if q[i]@q[i-1]<0:q[i]*=-1
  return q
def make(g,star,leg):
  for name,T in GROUND.items():
    n=int(round(T*(12 if name=='idle' else 20)))+1;t=np.linspace(0,T,n);Q={};X=[]
    for i in range(n):
      o,bp=standing(g,star,leg,name,(i/(n-1))%1 if name in('idle','walk') else i/(n-1));X.append(bp)
      for b,v in local(g,o).items():Q.setdefault(b,[]).append(v)
    g.clip(name,t,{b:smooth(v) for b,v in Q.items()},{'body':np.array(X)})
  # airborne: turn the body up, carry the legs under her, keep the head level and let the train stream
  for name,up in REAR.items():
    tr=g.tracks(name);T=max(v[0][-1] for v in tr.values());n=max(len(v[0]) for v in tr.values());t=np.linspace(0,T,min(n,int(T*24)+2));Q={}
    get=lambda b:(lambda v:R.from_quat(np.stack([np.interp(t,v[0],smooth(v[1])[:,k]) for k in range(4)],1)))(tr[(b,'rotation')]) if (b,'rotation') in tr else R.from_quat(np.tile([0,0,0,1.],(len(t),1)))
    for b in g.joints:
      r=get(b)
      if b=='body':r=turn(-up)*r
      elif b=='neck':r=turn(-up*.10)*r
      elif b=='head':r=turn(up*.92)*r
      elif b=='tail0':r=turn(up*.55)*r
      elif b.startswith('thigh'):r=turn(-14)*r
      elif b.startswith('shank'):r=turn(26)*r
      elif b.startswith('talon'):r=turn(-34)*r
      elif re.match(r'wing_[LR]_1',b):r=turn(up*.42)*r            # the wings keep beating close to level
      Q[b]=smooth(r.as_quat())
    v=tr[('body','translation')];g.clip(name,t,Q,{'body':np.stack([np.interp(t,v[0],v[1][:,k]) for k in range(3)],1)})
