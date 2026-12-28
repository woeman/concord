# a plain surface over a distance field: one quad a crossed cell face, points at the mean crossing
import numpy as np
def shell(f,lo,hi,h):
    ax=[np.arange(lo[i],hi[i],h) for i in range(3)];X=np.stack(np.meshgrid(*ax,indexing='ij'),-1);V=f(X.reshape(-1,3)).reshape(X.shape[:3]);n=V.shape;ins=V<0
    c=np.zeros([k-1 for k in n]+[3]);w=np.zeros([k-1 for k in n]);E=[]
    for a in range(3):
        s0=[slice(None)]*3;s1=[slice(None)]*3;s0[a]=slice(0,-1);s1[a]=slice(1,None);x=ins[tuple(s0)]!=ins[tuple(s1)];t=np.where(x,V[tuple(s0)]/(V[tuple(s0)]-V[tuple(s1)]+1e-12),0);p=X[tuple(s0)].copy();p[...,a]+=t*h;I=np.argwhere(x);b,d=[k for k in range(3) if k!=a]
        for i in I:
            q=[]
            for u,v in ((0,0),(-1,0),(-1,-1),(0,-1)):
                j=i.copy();j[b]+=u;j[d]+=v
                if (j<0).any() or (j>=np.array(n)-1).any():q=None;break
                c[tuple(j)]+=p[tuple(i)];w[tuple(j)]+=1;q.append(tuple(j))
            if q:E.append(q if ins[tuple(i)]==(a!=1) else q[::-1])
    id=-np.ones(w.shape,int);k=np.argwhere(w>0);id[tuple(k.T)]=range(len(k));P=c[tuple(k.T)]/w[tuple(k.T)][:,None];F=[]
    for q in E:a,b,d,e=[id[j] for j in q];F+=[(a,b,d),(a,d,e)]
    return P,np.array(F)
