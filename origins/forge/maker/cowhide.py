# Dressing a bull from cattle.py: skin pictures made for one side and mirrored, hooves, locks of hair, horns, curled beards and engraved bands.
from cattle import *
from gear import *
N1,N2,N3=Noise(3),Noise(11),Noise(23)
mixc=lambda c,d,m:c*(1-np.asarray(m)[...,None])+np.asarray(d)*np.asarray(m)[...,None]
class Hide:      # one animal in a figure. It speaks in the animal's own bones and place, and writes to the figure's, so two can stand in one figure
    def __init__(s,FG,C):s.FG=FG;s.C=C;s.i=[FG.B.index(C.pre+b if b!='root' else b) for b in C.B];s.sh=np.array([C.x,0,0.])
    def bone(s,n,k):W=np.zeros((k,len(s.C.B)));W[:,s.C.B.index(n)]=1;return W
    def put(s,mat,P,F,UV=None,W=None,C=None,N=None):
        P=np.asarray(P,float);W=s.bone(W,len(P)) if isinstance(W,str) else np.atleast_2d(np.asarray(W,float));W=np.repeat(W,len(P),0) if len(W)==1 else W;A=np.zeros((len(P),len(s.FG.B)));A[:,s.i]=W;s.FG.put(mat,P+s.sh,F,UV,A,C,N)
    def skin(s,name,parts,paint,n=1024,**tex):
        """parts: (points, faces, normals, weights, kind) of one side. paint(p, normal, kind) gives colour 0..1, height in metres, roughness. Written twice, the second time mirrored"""
        V=np.vstack([q[0] for q in parts]);o=np.r_[0,np.cumsum([len(q[0]) for q in parts])];F=np.vstack([q[1]+k for q,k in zip(parts,o)]);N=np.vstack([q[2] for q in parts]);W=np.vstack([q[3] for q in parts]);K=np.concatenate([np.full(len(q[0]),q[4],float) for q in parts])
        m,i,uv=unwrap(V,F,n);Q,ok=spread(raster(uv,i,np.c_[V[m],N[m],K[m]],n));p=Q[...,:3].reshape(-1,3);nr=n_(Q[...,3:6].reshape(-1,3));k=np.round(Q[...,6].reshape(-1));c,h=paint(p,nr,k);h=h.reshape(n,n);c=c.reshape(n,n,3);cv=nd.gaussian_filter(h,n/220)-h;c=c*(1-np.clip(cv*tex.pop('cavity',70),-.12,.45))[...,None];f=f'{s.FG.tag}-{name}';save(np.clip(c,0,1),f+'-c.png');save(height_normal(h,Q[...,:3],tex.pop('relief',1.)),f+'-n.png');s.FG.tex[name]=dict(c=f+'-c.png',n=f+'-n.png',metal=0,**tex)
        a=lambda P:1+.10*N1(P,1.7)+.06*N2(P,4.);one=np.ones(3);s.put('hide|'+name,V[m],i,uv,W[m],a(V[m])[:,None]*one,N[m]);R=V[m]*[-1,1,1];s.put('hide|'+name,R,i[:,::-1],uv,s.C.mirror(W[m]),a(R)[:,None]*one,N[m]*[-1,1,1])
        s.all=getattr(s,'all',[])+[(V,F),(V*[-1,1,1],F[:,::-1])]
    def tree(s):v=np.vstack([a for a,b in s.all]);o=np.cumsum([0]+[len(a) for a,b in s.all]);return bvh(v,np.vstack([b+k for (a,b),k in zip(s.all,o)]))
    def lock(s,root,nor,flow,L,w,W,tone,tree,seed,rows=7,sides=6,lift=.3,fall=.3,curl=.10,thick=.45,mat='silk|hair',tip=1.,ribs=3):      # one fat lock of hair, lying on the body
        r=np.random.default_rng(seed);d=n_(flow+nor*lift);p=root-nor*.010;pts=[p.copy()];nn=nor.copy();ns=[nn];st=L/(rows-1);ph=r.uniform(0,6.28)
        for k in range(rows-1):
            d=n_(d+np.array([0,-1,0])*fall/rows*1.6);p=p+d*st;h=tree.find_nearest(tuple(p)) if tree else (None,)
            if h[0] is not None:
                q=np.array(h[0]);m=np.array(h[1]);g=(p-q)@m
                if g<w*.20 and np.linalg.norm(p-q)<.10:p=p+m*(w*.20-g);nn=n_(nn*.5+m*.5)
            pts.append(p.copy());ns.append(nn)
        pts=np.array(pts);t=np.linspace(0,1,rows);T=n_(np.gradient(pts,axis=0));lat=n_(np.cross(T,np.array(ns)));pts=pts+lat*(curl*L*np.sin(t*4.6+ph)*t)[:,None];R=w*.5*np.where(t<.35,.60+.40*np.sin(t/.35*np.pi/2),np.cos((t-.35)/.65*np.pi/2)**.75)+.0012;X,F,U,N=tube(pts,R,sides,lambda v,a:.15*np.cos(ribs*a+ph)*(1-v*.4),thick,u0=lat[0]);sh=.50+.50*smooth(U[:,1],0,.45);tc=np.asarray(tone)*(1+(tip-1)*smooth(U[:,1],.4,1))[:,None] if np.ndim(tip)==0 else mixc(np.repeat(np.asarray(tone)[None],len(X),0),tip,smooth(U[:,1],.35,1.))
        s.put(mat,X,F,U*[1,L*3.2]+r.random(2),W,tc*sh[:,None],N)
    def coat(s,v,f,nv,wv,mask,gap,flow,Lr,wr,tone,tree,seed,tip=1.,**kw):      # locks set evenly where mask is, back rows first
        pt,fi,b=scatter(v,f,mask,gap,seed);r=np.random.default_rng(seed)
        for i in np.argsort(-pt[:,1]*0+pt[:,2]*0-pt[:,1]):
            n=n_(b[i]@nv[f[fi[i]]]);fl=flow(pt[i]);fl=n_(fl-n*(fl@n)*.9)+r.normal(size=3)*.12;s.lock(pt[i],n,fl,r.uniform(*Lr),r.uniform(*wr),b[i]@wv[f[fi[i]]],np.asarray(tone(pt[i]) if callable(tone) else tone)*r.uniform(.84,1.12),tree,int(r.integers(1e9)),tip=tip,**kw)
        return len(pt)
    def horn(s,pts,rad,mat,tone,sides=16,n=30,uv=(1,1),W='head',flute=0.):
        for m in (1,-1):C=curve(np.array(pts,float)*[m,1,1],n);t=np.linspace(0,1,n);R=np.interp(t,np.linspace(0,1,len(rad)),rad);X,F,U,N=tube(C,R,sides,(lambda v,a:flute*np.cos(a*2+v*7)) if flute else None);s.put(mat,X,F,U*uv,W,tone(U[:,1],X) if callable(tone) else tone,N)
    def ball(s,c,r,out,W,mat,tone,n=52,up=(0,1,0)):      # a snail curl of a beard: its picture faces out
        b,f=boss(r,n,.86);z=n_(np.asarray(out,float));x=n_(np.cross(up,z));y=np.cross(z,x);U=.5+b[:,:2]/r*.485;U=np.c_[U[:,0],1-U[:,1]];sh=.42+.58*smooth(b[:,2]/r,-.75,.35);P=c+b@np.stack([x,y,z]);s.put(mat,P,f,U,W,np.asarray(tone)*sh[:,None],n_(b/[1,1,.8])@np.stack([x,y,z]))
    def settle(s):pass
def furpicture(FG,name='fur',n=512,seed=4):      # two tufts of coarse hair side by side, roots at the top, cut out strand by strand
    from PIL import Image,ImageDraw
    r=np.random.default_rng(seed);q=4;N=n*q;im=Image.new('RGBA',(N,N),(150,140,132,0));D=ImageDraw.Draw(im)
    for t in range(2):
        for i in range(190):
            u=r.uniform(-1,1);L=(1-.45*abs(u)**1.6)*r.uniform(.50,.99);k=i/190;x0=N*(.25+.5*t+.225*u);bend=r.uniform(-.05,.05)-.10*u;w=N*r.uniform(.006,.011);v=np.linspace(0,1,14);X=x0+N*.5*bend*v**1.7+N*.006*np.sin(v*7+r.uniform(0,6));Y=v*L*N;g=r.uniform(.50,1.0)*(.55+.45*k)
            for a in range(13):c=int(255*np.clip(g*(.62+.42*v[a]),0,1));D.line([X[a],Y[a],X[a+1],Y[a+1]],fill=(c,c,c,255),width=max(2,int(w*(1-.80*v[a]**1.5))))
    a=np.asarray(im).astype(float);al=a[...,3:]/255;b=nd.gaussian_filter(a[...,:3]*al,(9,9,0))/np.maximum(nd.gaussian_filter(al,(9,9,0)),1e-3);a[...,:3]=np.where(al>.5,a[...,:3],b);im=Image.fromarray(a.clip(0,255).astype(np.uint8)).resize((n,n),Image.LANCZOS);f=FG.tag+'-'+name+'-c.png';im.save(f);FG.tex[name]=dict(c=f,unlit=1,mask=1,cut=.42,two=1,size=n)      # unlit, or a court's rim turns every hair to silver; the light is painted in below
def fur(s,v,f,nv,wv,mask,gap,flow,Lr,wr,tone,tree,seed,tip=1.,lift=.16,fall=.35,rows=5,mat='silk|fur',root=.74,light=1.,lie=None):      # long hair as rows of cut-out tufts, each lit with the skin it grows from
    pt,fi,b=scatter(v,f,mask,gap,seed);r=np.random.default_rng(seed);P=[];F=[];U=[];N=[];K=[];W=[];tone=tone if callable(tone) else (lambda p,t=np.asarray(tone):t)
    for i in range(len(pt)):
        nn=n_(b[i]@nv[f[fi[i]]]);n0=nn;w0=b[i]@wv[f[fi[i]]];d=flow(pt[i]);d=n_(n_(d-nn*(d@nn)*.92)+r.normal(size=3)*.13+nn*lift*(q:=1. if lie is None else float(lie(pt[i]))));L=r.uniform(*Lr)*(.55+.45*q);w=r.uniform(*wr);st=L/(rows-1);p=pt[i]+nn*(.014*q-.006);o=len(P);u0=.5*r.integers(2);tn=np.asarray(tone(pt[i]))*r.uniform(.90,1.10)*(.52+.42*smooth(n0[1:2],-.5,.9)[0]+.14*max(0,n0[2]))*light;fl=r.random()<.5
        for k in range(rows):
            t=k/(rows-1);sd=n_(np.cross(d,nn));hw=w*(.80+.25*np.sin(np.pi*min(1,t*1.3)))
            for m in (-1,1):P.append(p+sd*m*hw-nn*.10*hw);U.append((u0+.25+(m if fl else -m)*.245,.003+t*.99));N.append(n_(n0+sd*m*.38+np.array([0,.10,0])));K.append(tn*((root+(1-root)*t)*(1-t*t)+np.asarray(tip)*t*t));W.append(w0)
            if k<rows-1:
                F+=[(o+2*k,o+2*k+1,o+2*k+2),(o+2*k+1,o+2*k+3,o+2*k+2)];d=n_(d+np.array([0,-1.,0])*fall/rows*1.6);p=p+d*st;h=tree.find_nearest(tuple(p)) if tree else (None,)
                if h[0] is not None:
                    a=np.array(h[0]);e=np.array(h[1]);e=e if e@n0>0 else n0;g=(p-a)@e;nn=n_(nn*.4+e*.6)
                    if g<(.024+.010*t)*q:p=p+e*((.024+.010*t)*q-g)
    if P:s.put(mat,np.array(P),np.array(F),np.array(U),np.array(W),np.array(K),np.array(N))
    return len(pt)
Hide.fur=fur
def ringed(C,cc,axis,out,V,F,n=72,far=.9,ease=1.6):      # a loop laid round the body at cc, square to axis
    ax=n_(np.array(axis,float));e1=np.array([1.,0,0]);e2=np.cross(ax,e1);T=bvh(V,F);L=[];D=[]
    for a in np.linspace(0,2*np.pi,n+1):
        d=np.cos(a)*e1+np.sin(a)*e2;h=T.ray_cast(tuple(cc+d*far),tuple(-d),far);x=np.array(h[0]) if h[0] is not None else cc+d*.25;L.append((x-cc)@d);D.append(d)
    r=np.array(L[:-1]);r=np.maximum(nd.gaussian_filter1d(r,ease,mode='wrap'),r);r=nd.gaussian_filter1d(r,1,mode='wrap');r=np.r_[r,r[0]]+out;D=np.array(D);return cc+D*r[:,None],D,ax
def strap(s,C,cc,axis,hw,out,V,F,mat,tone,wof,rep,puff=.014,n=84):      # a strap whose two edges each lie on the body, so it never stands off
    A=[ringed(C,np.asarray(cc)+n_(np.array(axis,float))*v*hw,axis,out,V,F,n) for v in (-1,0,1)];R=[a[0] for a in A];D=A[1][1];ax=A[1][2];q=np.linspace(-1,1,5);X=[(R[1]*(1-abs(v))+R[0 if v<0 else 2]*abs(v))+D*(puff*(1-v*v)) for v in q];W=wof(R[1]);m=len(D);X=np.vstack(X);G=np.array([z for i in range(4) for j in range(m-1) for z in ((i*m+j,i*m+j+1,i*m+m+j),(i*m+j+1,i*m+m+j+1,i*m+m+j))]);N=normals(X,G)
    if (N*np.tile(D,(5,1))).sum()<0:G=G[:,::-1];N=-N
    k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(R[1],axis=0),axis=1))];s.put(mat,X,G,np.c_[np.tile(k/k[-1]*rep,5),np.repeat((q+1)/2,m)],np.tile(W,(5,1)),tone,N);return R,D,ax,W
def band(s,ring,D,ax,hw,mat,tone,W,rep,puff=.014,rows=5):      # a flat engraved strap along a loop
    m=len(ring);q=np.linspace(-1,1,rows);X=np.vstack([ring+ax*(v*hw)+D*(puff*(1-v*v)) for v in q]);F=np.array([z for i in range(rows-1) for j in range(m-1) for z in ((i*m+j,i*m+j+1,i*m+m+j),(i*m+j+1,i*m+m+j+1,i*m+m+j))]);N=normals(X,F)
    if (N*np.tile(D,(rows,1))).sum()<0:F=F[:,::-1];N=-N
    k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(ring,axis=0),axis=1))];s.put(mat,X,F,np.c_[np.tile(k/k[-1]*rep,rows),np.repeat((q+1)/2,m)],np.tile(W,(rows,1)),tone,N)
# ---------------------------------------------------------------- pictures shared by the cattle
def bumpmap(h,k,wrap=(True,True)):
    m=lambda ax:'wrap' if wrap[ax] else 'nearest';gx=nd.correlate1d(h,[-.5,0,.5],axis=1,mode=m(1))*k;gy=nd.correlate1d(h,[-.5,0,.5],axis=0,mode=m(0))*k;z=1/np.sqrt(1+gx**2+gy**2);return np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1)
def rosette(x,y,petals=8):      # height of a rosette in the unit circle
    r=np.hypot(x,y);a=np.arctan2(y,x);p=np.abs(np.cos(a*petals/2))**.55;h=np.where(r<.17,1.,0)*np.sqrt(np.clip(1-(r/.17)**2,0,1));h=np.maximum(h,(r>.20)*(r<.20+.52*p)*(.35+.55*np.sin(np.pi*np.clip((r-.2)/(.52*p+1e-6),0,1))));return np.maximum(h,np.exp(-((r-.86)/.055)**2))
def pictures(FG,seed=4,kinds=('hornband','rose','curl','plate'),blue=(26,52,140),gold=(196,136,58)):
    r=np.random.default_rng(seed);T=FG.tag+'-';B_=G_(*blue);GD=G_(*gold)
    def gn(n,s):b=nd.gaussian_filter(r.normal(size=(n,n)),s,mode='wrap');return b/b.std()
    def metal(name,h,w,k,blueat=None,size=512,sheen=.34):
        n=h.shape;g=gn(max(n),2)[:n[0],:n[1]];big=gn(max(n),24)[:n[0],:n[1]];low=nd.gaussian_filter(h,max(n)/70)-h;c=np.ones(n+(3,))*GD*(1+.05*g+.07*big)[...,None];dk=np.clip(low*1.9+.12*np.clip(big,0,2),0,.80);c=mixc(c,GD*np.array([.24,.17,.14]),dk);sp=np.stack([np.ones(n),np.clip(sheen+.35*dk+.04*g,.2,.9),1-.6*dk],-1)
        if blueat is not None:c=mixc(c,B_,blueat*(1-dk*.4));sp[...,2]*=1-blueat;sp[...,1]=sp[...,1]*(1-blueat)+.34*blueat
        save(np.clip(c,0,1),T+name+'-c.png');save(bumpmap(h,k),T+name+'-n.png');save(sp,T+name+'-s.png');FG.tex[name]=dict(c=T+name+'-c.png',n=T+name+'-n.png',s=T+name+'-s.png',size=size,bumps=size,shine=192)
    if 'hornband' in kinds:      # bands of cut signs up the horn, then bare polished gold with slow grooves
        n=512;U,V=np.meshgrid(np.arange(n)/n,np.arange(n)/n);h=np.zeros((n,n));bl=np.zeros((n,n));edge=[0,.05,.115,.18,.245,.30,.365,.42,.475,.525,.57]
        for i in range(len(edge)-1):
            a,b=edge[i],edge[i+1];y=(V-a)/(b-a);on=(y>=0)&(y<1);h+=np.exp(-((V-a)/.0055)**2)*1.;q=[12,16,10,14][i%4];x=(U*q)%1*2-1;yy=y*2-1
            m={0:rosette(x*1.05,yy*1.15),1:((np.abs(x)<1-(yy+1)/2)&(np.abs(yy)<.75))*.7,2:np.exp(-((np.hypot(x,yy)-.55)/.13)**2)*.8+(np.hypot(x,yy)<.2)*.8,3:((np.abs(np.abs(x)-.45*(1+.6*yy))<.17)&(np.abs(yy)<.72))*.7}[i%4];h+=on*nd.gaussian_filter(m.astype(float),.7);bl=np.maximum(bl,on*(i%3==1)*(m<.2)*(np.abs(yy)<.8))
        h+=(V>.57)*(.14*np.sin((V*34+U*2)*6.283))*smooth(V,.57,.62)*(1-smooth(V,.80,.95));metal('hornband',nd.gaussian_filter(h,.8),n,1.6,nd.gaussian_filter(bl,1)*.85,size=400)
    if 'rose' in kinds:      # a strap of rosettes between corded edges
        n=256;U,V=np.meshgrid(np.arange(n)/n*2-1,np.arange(n)/n*2-1);h=rosette(U*1.18,V*1.32,12)*(np.hypot(U*1.18,V*1.32)<1.05);e=np.abs(V);h=np.maximum(h,(e>.86)*(e<.98)*(.5+.5*np.sin((U*8+V*2)*6.283)));h=np.maximum(h,np.exp(-((e-.82)/.03)**2)*.8);c=(np.abs(U)>.62)*(e<.8);h=np.maximum(h,c*np.exp(-((np.abs(np.abs(U)-1)+np.abs(V)*.6-.30)/.06)**2)*.7);metal('rose',nd.gaussian_filter(h,.7),n,2.2,nd.gaussian_filter(((np.hypot(U*1.18,V*1.32)>.95)&(e<.78)&(h<.3))*1.,1)*.8,size=256)
    if 'curl' in kinds:      # one snail curl of lapis with gold let into the groove
        n=256;U,V=np.meshgrid(np.arange(n)/n*2-1,np.arange(n)/n*2-1);R=np.hypot(U,V);A=np.arctan2(V,U);f=(R*2.7-A/6.283)%1;h=np.sqrt(np.clip(1-(2*f-1)**2,0,1))*(R<1.1);h=np.where(R<.16,np.sqrt(np.clip(1-(R/.19)**2,0,1)),h);st=.10*np.sin((R*2.7-A/6.283)*6.283*4);g=smooth(np.minimum(f,1-f),.13,.05)*(R>.15);g=np.maximum(g,smooth(R,.12,.07));fl=gn(n,3);bg=gn(n,18);c=np.ones((n,n,3))*B_*(.62+.55*h+.08*fl+.12*bg)[...,None];c=mixc(c,G_(150,150,170)*.6,np.clip(fl-1.9,0,1)*.6);c=mixc(c,GD*(.80+.2*fl.clip(-1,1)*.3)[...,None],g*.86);save(np.clip(c,0,1),T+'curl-c.png');save(bumpmap(nd.gaussian_filter(h+st,1.2)*(1-g)+g*.35,5.),T+'curl-n.png');FG.tex['curl']=dict(c=T+'curl-c.png',n=T+'curl-n.png',rough=.38,metal=0,size=256,bumps=256)
    if 'plate' in kinds:      # lapis cells held in gold wire: rows of scales
        n=256;U,V=np.meshgrid(np.arange(n)/n*4,np.arange(n)/n*5);row=np.floor(V);x=((U+.5*(row%2))%1)*2-1;y=V-row;d=np.maximum(np.abs(x)*.92,0)**2+(y*.96)**2;ln=np.exp(-((d-.86)/.10)**2)+np.exp(-(x/.05)**2)*(y<.55)*.5;h=np.clip(ln,0,1)+.25*(1-d).clip(0,1);metal('plate',nd.gaussian_filter(h,.8),n,2.,nd.gaussian_filter((ln<.35)*1.,.8)*.95,size=256)
def settle(FG,n=20,far=.16,low=.30,skip=('moon','crackle')):      # soft shade where parts meet, kept in the corners' colours
    al=[(k,q) for k,l in FG.p.items() if not any(z in k for z in skip) for q in l];tr=bvh(np.vstack([q[0] for k,q in al]),np.vstack([q[1]+o for (k,q),o in zip(al,np.r_[0,np.cumsum([len(q[0]) for k,q in al])[:-1]])]))
    for k,l in FG.p.items():
        if any(z in k for z in skip):continue
        for i,(X,F,N,U,W,C) in enumerate(l):a=ambient(X,N,F,[tr],n,far);l[i]=(X,F,N,U,W,np.asarray(C)*(low+(1-low)*np.clip(a*1.22,0,1))[:,None]**np.array([.92,1.03,1.08]))
