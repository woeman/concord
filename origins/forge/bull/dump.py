# reads a plain glb with numpy: positions, uv, joints, weights, joint names, bind matrices, node rest world
import json,struct,sys,numpy as np
CT={5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4',5126:'<f4'};NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
class G:
  def __init__(s,f):
    d=open(f,'rb').read();n=struct.unpack('<I',d[12:16])[0];s.j=json.loads(d[20:20+n]);s.b=d[28+n:]
    s.N=s.j['nodes'];s.par={c:i for i,x in enumerate(s.N) for c in x.get('children',[])};s.W={}
  def acc(s,i):
    a=s.j['accessors'][i];v=s.j['bufferViews'][a['bufferView']];t=np.dtype(CT[a['componentType']]);c=NC[a['type']];o=v.get('byteOffset',0)+a.get('byteOffset',0);st=v.get('byteStride') or t.itemsize*c
    r=np.ndarray((a['count'],c),t,s.b,o,(st,t.itemsize)).copy()
    if a.get('normalized'):r=np.maximum(r.astype('f4')/np.iinfo(t).max,-1)
    return r
  def local(s,i):
    x=s.N[i]
    if 'matrix' in x:return np.array(x['matrix']).reshape(4,4).T
    M=np.eye(4);q=x.get('rotation',[0,0,0,1]);M[:3,:3]=Q(q)*np.array(x.get('scale',[1,1,1]));M[:3,3]=x.get('translation',[0,0,0]);return M
  def world(s,i):
    if i not in s.W:s.W[i]=(s.world(s.par[i]) if i in s.par else np.eye(4))@s.local(i)
    return s.W[i]
def Q(q):
  x,y,z,w=q;return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
if __name__=='__main__':
  g=G(sys.argv[1]);sk=g.j['skins'][0]
  for i in sk['joints']:print(g.N[i]['name'],'<-',g.N[g.par[i]].get('name') if i in g.par else None,np.round(g.world(i)[:3,3],3))
  for i,n in enumerate(g.N):
    if 'mesh' in n:print(n.get('name'),'mesh',n['mesh'],'world',np.round(g.world(i),3).tolist(),[ (p['attributes'].keys(),g.j['accessors'][p['attributes']['POSITION']]['count'],p.get('material')) for p in g.j['meshes'][n['mesh']]['primitives']])
