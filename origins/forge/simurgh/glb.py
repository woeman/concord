# reads a plain glb, swaps meshes and clips, writes a plain glb. Only numpy.
import json,struct,sys,os,numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','bull'))
from dump import G,Q
KIND={'f4':5126,'u2':5123,'u4':5125,'u1':5121};NAME={1:'SCALAR',2:'VEC2',3:'VEC3',4:'VEC4',16:'MAT4'}
class Glb(G):
  def __init__(s,f):
    super().__init__(f);s.b=bytearray(s.b)
    s.skin=s.j['skins'][0];s.joints=[s.N[i]['name'] for i in s.skin['joints']];s.at={n:s.world(i)[:3,3].copy() for n,i in zip(s.joints,s.skin['joints'])}
    s.up={s.N[i]['name']:(s.N[s.par[i]]['name'] if s.par.get(i) in s.skin['joints'] else None) for i in s.skin['joints']}
  def blob(s,raw):
    while len(s.b)%4:s.b.append(0)
    s.j['bufferViews'].append(dict(buffer=0,byteOffset=len(s.b),byteLength=len(raw)));s.b+=raw;return len(s.j['bufferViews'])-1
  def put(s,a,t):
    a=np.ascontiguousarray(np.asarray(a,dtype={'f4':'<f4','u2':'<u2','u4':'<u4','u1':'u1'}[t]));a=a.reshape(len(a),-1);d=dict(bufferView=s.blob(a.tobytes()),componentType=KIND[t],count=len(a),type=NAME[a.shape[1]])
    if t=='f4':d.update(min=a.min(0).astype(float).tolist(),max=a.max(0).astype(float).tolist())
    s.j['accessors'].append(d);return len(s.j['accessors'])-1
  def mesh(s):return s.j['meshes'][next(n for n in s.N if 'mesh' in n)['mesh']]
  def prims(s,m=None):
    o=[]
    for p in (m or s.mesh())['primitives']:
      A=p['attributes'];g=lambda k:s.acc(A[k]).astype('f8') if k in A else None;J=s.acc(A['JOINTS_0']).astype(int);w=s.acc(A['WEIGHTS_0']).astype('f8');W=np.zeros((len(J),len(s.joints)))
      for k in range(4):np.add.at(W,(np.arange(len(J)),J[:,k]),w[:,k])
      o.append(dict(mat=p['material'],P=g('POSITION'),N=g('NORMAL'),UV=g('TEXCOORD_0'),C=g('COLOR_0'),W=W,F=s.acc(p['indices']).reshape(-1,3).astype(int)))
    return o
  def prim(s,d):
    W=d['W'];J=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,J,1);w/=w.sum(1,keepdims=True);J=np.where(w>0,J,0)
    A=dict(POSITION=s.put(d['P'],'f4'),NORMAL=s.put(d['N'],'f4'),JOINTS_0=s.put(J,'u2'),WEIGHTS_0=s.put(w,'f4'))
    if d.get('UV') is not None:A['TEXCOORD_0']=s.put(d['UV'],'f4')
    if d.get('C') is not None:A['COLOR_0']=s.put(d['C'],'f4')
    return dict(attributes=A,indices=s.put(d['F'].reshape(-1),'u4'),material=d['mat'])
  def image(s,path,kind):
    raw=open(path,'rb').read();s.j.setdefault('images',[]).append(dict(mimeType=kind,bufferView=s.blob(raw)));s.j.setdefault('textures',[]).append(dict(source=len(s.j['images'])-1,sampler=0));return len(s.j['textures'])-1
  def clip(s,name,times,rot,move=None):
    # rot: bone -> (n,4) local turns; move: bone -> (n,3) local places. Takes the place of a clip of the same name.
    ix={x['name']:i for i,x in enumerate(s.N) if 'name' in x};t=s.put(np.asarray(times)[:,None],'f4');S=[];C=[]
    for path,D in (('rotation',rot),('translation',move or {})):
      for b,v in D.items():
        v=np.asarray(v);same=np.abs(v-v[0]).max()<1e-5
        S.append(dict(input=s.put(np.array([[times[0]],[times[-1]]]),'f4') if same else t,output=s.put(v[[0,0]] if same else v,'f4'),interpolation='LINEAR'));C.append(dict(sampler=len(S)-1,target=dict(node=ix[b],path=path)))
    a=dict(name=name,samplers=S,channels=C);L=s.j['animations'];k=next((i for i,x in enumerate(L) if x['name']==name),None)
    if k is None:L.append(a)
    else:L[k]=a
  def tracks(s,name):
    a=next(x for x in s.j['animations'] if x['name']==name);o={}
    for c in a['channels']:
      m=a['samplers'][c['sampler']];o[(s.N[c['target']['node']]['name'],c['target']['path'])]=(s.acc(m['input'])[:,0].astype('f8'),s.acc(m['output']).astype('f8'))
    return o
  def bind(s):
    s.W={};M=np.stack([np.linalg.inv(s.world(i)).T.reshape(16) for i in s.skin['joints']]);s.skin['inverseBindMatrices']=s.put(M,'f4')
  def write(s,f):
    while len(s.b)%4:s.b.append(0)
    s.j['buffers']=[dict(byteLength=len(s.b))];h=json.dumps(s.j,separators=(',',':')).encode();h+=b' '*(-len(h)%4)
    open(f,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(h)+len(s.b))+struct.pack('<I4s',len(h),b'JSON')+h+struct.pack('<I4s',len(s.b),b'BIN\0')+s.b)
