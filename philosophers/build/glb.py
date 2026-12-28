import json,struct,numpy as np
C={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32};N={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
def load(f):
    b=open(f,'rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n]);B=b[28+n:]
    return j,B
def acc(j,B,i):
    a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];t=C[a['componentType']];k=N[a['type']];o=v.get('byteOffset',0)+a.get('byteOffset',0)
    st=v.get('byteStride') or k*np.dtype(t).itemsize
    raw=np.frombuffer(B,np.uint8,count=st*(a['count']-1)+k*np.dtype(t).itemsize,offset=o)
    return np.lib.stride_tricks.as_strided(raw,(a['count'],k*np.dtype(t).itemsize),(st,1)).copy().view(t).reshape(a['count'],k)
