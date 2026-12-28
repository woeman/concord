# A finished four-legged figure made taller in the leg and shorter in the back, clothes, joints and all, without carving it again.
#   S=Stature(y0,y1,k,z0,z1,kz)   between heights y0 and y1 everything is k times as tall; between z0 and z1 it is kz times as long.   S(points)   S.fit(figure)
import numpy as np
class Stature:
    def __init__(s,y0,y1,k,z0,z1,kz):s.a=(y0,y1,k,z0,z1,kz)
    def __call__(s,p):
        y0,y1,k,z0,z1,kz=s.a;p=np.array(p,float);y,z=p[...,1].copy(),p[...,2].copy();r=.04
        soft=lambda x,a:r*np.logaddexp(0,(x-a)/r)      # a ramp with its corner rounded
        p[...,1]=y+(k-1)*(soft(y,y0)-soft(y,y1));p[...,2]=z+(1-kz)*(soft(-z,-z1)-soft(-z,-z0));return p
    def fit(s,FG):
        h=1e-4
        for L in FG.p.values():
            for i,(X,F,N,*r) in enumerate(L):
                X=np.asarray(X,float);Y=s(X);gy=(s(X+[0,h,0])-Y)[:,1:2]/h;gz=(s(X+[0,0,h])-Y)[:,2:3]/h;M=np.asarray(N)/np.hstack([np.ones_like(gy),gy,gz]);L[i]=(Y,F,M/(np.linalg.norm(M,axis=1,keepdims=True)+1e-12),*r)
        for b in FG.J:FG.J[b]=s(FG.J[b])
