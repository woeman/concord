# Heavy robes cut to a pattern: every piece is a sheet of rows and columns, so its weave runs true and a woven border can follow any edge of it.
#   cut = Cut(FG,B,J)            the tailor; cut.at(theta,y,off) is a place on the wearer's own smoothed trunk, theta 0 in front
#   cut.sheet(G,W,mat,tone,...)  sews a sheet (G rows by columns by 3, W its bone weights) with a lining and a thickness
#   cut.border(G,W,side,width)   lays a band of gold embroidery along its 'left', 'right', 'top' or 'bottom' edge
from kit import *
G_=lambda *c:np.array(c,float)/255
def grid(nv,nu):i,j=np.meshgrid(np.arange(nv-1),np.arange(nu-1),indexing='ij');a=(i*nu+j).ravel();return np.stack([np.c_[a,a+1,a+nu],np.c_[a+1,a+nu+1,a+nu]],1).reshape(-1,3)
def run(L):return np.concatenate([np.zeros((1,)+L.shape[1:-1]),np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=-1),0)])
def gnormal(G):     # normals of a sheet, seen from the side its columns and rows turn to
    a=np.gradient(G,axis=1);b=np.gradient(G,axis=0);return n_(np.cross(b,a).reshape(-1,3)).reshape(G.shape)
class Cut:
    def __init__(s,FG,B,trunk):
        """trunk: rows (y, half width, front, back) of the trunk, top first"""
        s.FG=FG;s.B=B;t=np.array(trunk,float)[::-1];s.y=t[:,0];s.t=t[:,1:]
    def at(s,th,y,off=0.,flat=.88):
        th,y,off=np.broadcast_arrays(np.asarray(th,float),y,off);a,f,b=[np.interp(y,s.y,s.t[:,i]) for i in range(3)];a=a+off;f=f+off;b=b-off
        c,q=np.cos(th),np.sin(th);sg=lambda v:np.sign(v)*np.abs(v)**flat;return np.stack([a*sg(q),y,np.where(c>0,f,-b)*sg(c)],-1)
    def sheet(s,G,W,mat,tone,uv=2.2,th=.007,lining=None,out=None,coarse=1):
        nv,nu=G.shape[:2];N=gnormal(G)
        if out is not None and (N*out).sum()<0:flip=True;N=-N
        else:flip=False
        U=np.stack([run(G.transpose(1,0,2)).T,run(G)],-1);U=np.stack([np.broadcast_to(U[nv//2:nv//2+1,:,0],(nv,nu)),U[...,1]],-1)*uv;F=grid(nv,nu);C=np.broadcast_to(np.asarray(tone,float),(nv,nu,3)).reshape(-1,3);f=lambda A:A.reshape(-1,A.shape[-1]);P=f(G)
        fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);F=F[:,::-1] if (fn*f(N)[F[:,0]]).sum()<0 else F;s.FG.put(mat,P,F,f(U),f(W),C,f(N))
        if lining is not None:
            i=np.unique(np.r_[np.arange(0,nv,coarse),nv-1]);j=np.unique(np.r_[np.arange(0,nu,coarse),nu-1]);g=(G-N*th)[np.ix_(i,j)];n=N[np.ix_(i,j)];F=grid(len(i),len(j));P=f(g);fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);F=F[:,::-1] if (fn*f(-n)[F[:,0]]).sum()<0 else F;s.FG.put(mat,P,F,f(U[np.ix_(i,j)]),f(W[np.ix_(i,j)]),np.broadcast_to(lining,(len(P),3)),f(-n))
        return N
    def border(s,G,W,N,side,width,mat='silk|trim',tone=1.,rows=4,lift=.006,rep=4.,bead=None,bmat=None,btone=None,step=1,inset=0.):
        g,w,n=G,W,N
        if side in('left','right'):g,w,n=[A.transpose(1,0,2) for A in (g,w,n)]
        if side in('right','bottom'):g,w,n=g[::-1],w[::-1],n[::-1]
        j=np.unique(np.r_[np.arange(0,g.shape[1],step),g.shape[1]-1]);g,w,n=g[:,j],w[:,j],n[:,j];k=run(g);q=inset+np.linspace(0,1,rows)*width;m=g.shape[1];L=lambda A:np.stack([np.stack([np.interp(q,k[:,c],A[:,c,i]) for i in range(A.shape[2])],-1) for c in range(m)],1);P,ww,nn=L(g),L(w),n_(L(n).reshape(-1,3)).reshape(rows,m,3)
        up=lift*np.interp(np.linspace(0,1,rows),[0,.2,.8,1],[.8,1.1,1.1,.5])[:,None,None];P=P+nn*up;U=np.stack([np.broadcast_to(run(P[0])/(width*rep),(rows,m)),np.broadcast_to(np.linspace(.01,.99,rows)[:,None],(rows,m))],-1);F=grid(rows,m);f=lambda A:A.reshape(-1,A.shape[-1]);X=f(P);fn=np.cross(X[F[:,1]]-X[F[:,0]],X[F[:,2]]-X[F[:,0]]);F=F[:,::-1] if (fn*f(nn)[F[:,0]]).sum()<0 else F
        s.FG.put(mat,X,F,f(U),f(ww),np.broadcast_to(np.asarray(tone,float)*np.ones(3),(len(X),3)),f(nn))
        if bead:s.cord(P[0]-nn[0]*lift*.6,bead,bmat or mat,btone if btone is not None else tone,ww[0])
    def cord(s,C,r,mat,tone,W,sides=6):
        C=np.asarray(C,float);P,F,U,N=tube(C,np.full(len(C),r),sides,cap=False);U=U*[.08,1]+[0,0];U=np.c_[U[:,1]*run(C)[-1]*3,.04+U[:,0]*.5];w=np.repeat(W,sides+1,0) if not isinstance(W,str) else W;s.FG.put(mat,P,F,U,w,tone,N)
# ---------------------------------------------------------------- woven pictures
def relief(file,c,h,k,tex=None,name=None,**o):
    gx,gy=(np.roll(h,-1,1)-np.roll(h,1,1))*.5*k,(np.roll(h,-1,0)-np.roll(h,1,0))*.5*k;z=1/np.sqrt(1+gx**2+gy**2);save(np.clip(c,0,1),file+'-c.png');save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),file+'-n.png')
    if tex is not None:tex[name]=dict(c=file+'-c.png',n=file+'-n.png',**o)
def vine(w,h,seed=3,turns=3):      # rolling scrolls packed with leaves and berries, height 0..1; repeats from side to side
    y,x=np.mgrid[0:h,0:w];asp=w/h/turns*2;X=x/w*turns*asp;Y=(y+.5)/h*2-1;u=lambda d,r:np.clip(1-(d/r)**2,0,1)**.5;H=np.zeros((h,w));r_=np.random.default_rng(seed);Lx=turns*asp
    def leaf(cx,cy,a,l,wd,k=1.):
        nonlocal H
        dx=(X-cx+Lx/2)%Lx-Lx/2;dy=Y-cy;p=dx*np.cos(a)+dy*np.sin(a);q=-dx*np.sin(a)+dy*np.cos(a);t=np.clip(p/l,0,1);W=wd*np.sin(np.pi*t**.7)+1e-4;m=(p>0)&(p<l);H=np.maximum(H,m*u(q,W)*(.72+.28*smooth(np.abs(q)/W,.0,.3))*k)
    H=np.maximum(H,u(np.abs(Y-.42*np.sin(X/asp*2*np.pi)),.10)*.75)
    for k in range(turns*2):
        cx=(k+.5)*asp/2;sg=-1 if k%2 else 1;cy=-sg*.10;dx=(X-cx+Lx/2)%Lx-Lx/2;dy=Y-cy;r=np.hypot(dx,dy);a=np.arctan2(dy*sg,dx);sp=np.abs(((r/.26-a/(2*np.pi))+.5)%1-.5)*.26;H=np.maximum(H,u(sp,.065)*(r<.56)*(r>.10)*.92);H=np.maximum(H,u(r,.13))
        for q in range(7):b=q*2*np.pi/7+.3*sg;leaf(cx+np.cos(b)*.50,cy+np.sin(b)*.50,b+.9*sg,.34,.085)
        for q in range(4):b=r_.uniform(-.9,.9);H=np.maximum(H,u(np.hypot(((X-(cx+asp/4+r_.uniform(-.12,.12))+Lx/2)%Lx-Lx/2),Y-b*.7),.05)*.8)
    H*=np.abs(Y)<.80
    for yy,r in ((.83,.04),(-.83,.04),(.95,.07),(-.95,.07)):H=np.maximum(H,u(np.abs(Y-yy),r))
    return H
def threads(h,w,seed=1,a=1.6,b=1.9):y,x=np.mgrid[0:h,0:w];return np.sin(x*np.pi/a)*np.where(np.floor(y/b)%2,1,-1)
