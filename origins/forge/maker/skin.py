# Living skin for a person: pores, creases, veins, blood under the surface, nails, brows and eyes, painted from the body's own shape.
from kit import *;from kit import tris as tri_
import os
MH=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','flesh','mh','textures/');G_=lambda *c:np.array(c,float)/255
def lin(uv,img):k=img.shape[0]-1;return nd.map_coordinates(img,[(1-uv[...,1])*k,uv[...,0]*k],order=1)
def pic(n):
    from PIL import Image;return np.asarray(Image.open(MH+n).convert('L')).astype('f4')/255
def skin(P,FG,tag,L,hide=None,sizes=(1024,2048),out=(768,1024),seed=1):
    """L: skin, hair (colours 0..1), age 0..1, dust 0..1 (stone dust lying on him), dusty (its colour), stubble. clean 0..1: fewer blotches, softer sockets. trim: a close, even beard instead of stubble (how dark it is). hide: true for body corners nobody will see"""
    cl=1-L.get('clean',0)
    S,V,W=P.S,P.V,P.W;T=P.T;Q=P.F['body'];F=np.array(tri_([[c[0] for c in q] for q in Q]));Ft=np.array(tri_([[c[1] for c in q] for q in Q]));N=normals(V,F);nz=Noise(seed*4+1);nz2=Noise(seed*4+5)
    used=np.unique(F);tree=[bvh(V,F)];ao=np.ones(len(V));ao[used]=ambient(V[used],N[used],F,tree,40,.22)
    from collections import defaultdict
    nb=defaultdict(set)
    for a,b,c in F:nb[a]|={b,c};nb[b]|={a,c};nb[c]|={a,b}
    bend=np.zeros(len(V))
    for i,v in nb.items():v=list(v);bend[i]=-((V[v].mean(0)-V[i])@N[i])/np.linalg.norm(V[v]-V[i],axis=1).mean()
    arm=W[:,[P.B.index(b) for b in P.B if b.startswith(('arm','fist','index','thumb'))]].sum(1);cen=S[F].mean(1);head=(cen[:,1]>.655)&(arm[F].mean(1)<.2)&(np.abs(cen[:,0])<.12)
    E=S[np.unique([c[0] for q in P.F['helper-l-eye'] for c in q])];c=(E.max(0)+E.min(0))/2;ex,ey,ez=c;P.eye=c;age=L.get('age',.4)
    def paint(name,m,size,big):
        f,ft=F[m],Ft[m]
        if L.get('snug') and name=='head':q_=~hide[f].all(1);f,ft=f[q_],ft[q_]      # only what will be seen shares the picture
        lo,hi=T[ft.ravel()].min(0)-.004,T[ft.ravel()].max(0)+.004;uv=(T-lo)/(hi-lo);uv=np.c_[uv[:,0],1-uv[:,1]];v=f.ravel();U=uv[ft.ravel()]
        R,ok=spread(raster(U,np.arange(len(v)).reshape(-1,3),np.c_[S[v],V[v],N[v],ao[v],bend[v]].astype('f4'),size));s,p,n,a,bd=R[...,:3],R[...,3:6],R[...,6:9],R[...,9],R[...,10];x,y,z=np.abs(s[...,0]),s[...,1],s[...,2];H=name=='head'
        full=lo+np.stack(np.meshgrid((np.arange(size)+.5)/size,1-(np.arange(size)+.5)/size),-1)*(hi-lo)
        h=.00020*nz(s,95,2)+.00014*nz(s,260)+.0010*nz(s,16,2)*(.5 if H else 1);h-=.00022*np.clip(nz2(s,420)-.4,0,2)*(1.3 if H else 1);crease=np.zeros_like(x);vein=np.zeros_like(x);wob=.0022*nz(s,30)
        if H:
            for k,yy in enumerate((ey+.036,ey+.047,ey+.057)):crease+=(.12+.6*age)*np.exp(-((y+wob+.10*x**1.5-yy)/.0011)**2)*smooth(.052-x,0,.02)*(z>.08)*(.8+.35*nz(s,50))
            crease+=.75*np.exp(-((x+wob*.6-.0065-.12*(y-ey))/.0011)**2)*np.exp(-((y-ey-.017)/.011)**2)*(z>.1)
            for k in range(4):a_=(k-1.5)*.33+.12;dx=x-(ex+.0165);dy=y-ey+.001;u_=dx*np.cos(a_)+dy*np.sin(a_);v_=-dx*np.sin(a_)+dy*np.cos(a_);crease+=(.2+.7*age)*np.exp(-((v_+wob*.4)/.0009)**2)*smooth(u_,.001,.006)*smooth(.020-u_,0,.012)*(z>.06)
            crease+=(.35+.5*age)*np.exp(-((np.hypot(x-ex,(y-ey)*1.25)-.0195+wob*.4)/.0011)**2)*(y<ey-.004)*np.exp(-((x-ex+.004)/.016)**2);nl=np.interp(y,[.735,.75,.765,.78],[.040,.036,.029,.021]);crease+=(.45+.5*age)*np.exp(-((x-nl+wob*.5)/.0017)**2)*smooth(y,.735,.75)*smooth(.785-y,0,.01)*(z>.09);crease*=.45+.55*cl;h=h*(.5+.5*cl)-.0014*np.clip(crease,0,1.5)
        else:
            ab=(z>.03)*smooth(.13-x,0,.03);g=np.zeros_like(x);w4=.004*nz(s,18);g+=.42*np.exp(-((x+w4*1.6)/.012)**2)*smooth(y,.20,.27)*smooth(.455-y,0,.06)
            for yy,q_ in ((.415,1.),(.362,1.),(.310,.9)):g+=q_*np.exp(-((y+w4-yy-.10*x)/.0082)**2)*smooth(.082-x,0,.012)
            g+=np.exp(-((x-.082-.10*(y-.3)+w4)/.0095)**2)*smooth(y,.17,.24)*smooth(.43-y,0,.02)
            for k in range(5):yy=.40-k*.028;g+=.7*np.exp(-((y+w4-yy-.75*(x-.13))/.0075)**2)*smooth(x,.105,.12)*smooth(.175-x,0,.02)
            pec=np.exp(-((y+w4*.6-.428-.35*np.maximum(x-.10,0))/.006)**2)*(z>.05)*smooth(.16-x,0,.03);h-=.0032*np.clip(g,0,1.3)*ab+.0026*pec;crease=np.clip(g*ab+pec,0,1.3);limb=smooth(x,.20,.36)
            vein=np.exp(-(nz2(s,11)/.055)**2)*(.30+.7*limb)*smooth(nz(s,5),-.5,.6)*(1-smooth(-n[...,1],.5,.9))*(arm_:=smooth(y,-.25,.1)+.6*smooth(-y,.55,.7)*0+.45);h+=.0017*vein
            shin=np.exp(-((y+.52)/.16)**2)*smooth(n[...,2],.6,.95);h+=.0006*shin
        red=np.clip((.10 if H else .16)*nz2(s,15,2)-.03,0,1);col=np.ones(s.shape)*L['skin'];col*=(1+(.03 if H else .05)*nz(s,7,3)+(.025 if H else .04)*nz2(s,34,2))[...,None]
        if H:red=np.clip(red+.70*np.exp(-(x/.016)**2-((y-.785)/.018)**2)*(z>.14)+.45*np.exp(-((x-.05)/.02)**2-((y-.79)/.016)**2)+.7*np.exp(-((y-.80)/.03)**2)*(x>.076),0,1);sun=.10*cl*smooth(y,ey+.02,ey+.06);red=red*(.35+.65*cl)
        else:
            kn=np.exp(-((y+.355)/.05)**2)*smooth(n[...,2],.2,.8);foot=smooth(-y,.74,.80);red=np.clip(red+.6*smooth(x,.50,.54)*(y>0)*(.5+.5*np.sin(x*180))+.35*smooth(y,.5,.6)*smooth(n[...,1],.2,.8)+.45*kn+.35*foot+.4*np.exp(-((x-.37)/.03)**2)*(n[...,2]<0)*(y>0),0,1);sun=.14*smooth(n[...,1],0,.8)
        col*=1-red[...,None]*[.02,.20,.26];col*=1-np.asarray(sun)[...,None]*[.6,.9,1.];col*=1-np.clip(crease,0,1.2)[...,None]*np.array([.24,.34,.38])*(1 if H else .36);col*=1-np.clip(-bd*2.4*(.35+.65*cl),0,.40)[...,None]*[.8,1.,1.05];col*=1+np.clip(bd*1.1,0,.14)[...,None];fre=(.35*cl if H else .3)*smooth(nz2(s,190),1.45,1.9);col*=1-fre[...,None]*[.16,.22,.26]
        if H:
            lp=nd.gaussian_filter(lin(full,pic('mpfb_lips.jpg')),2)*(size/size);lm=L.get('lips',.7);col=col*(1-lp[...,None]*lm)+L['skin']*[.84,.60,.56]*(1.35-.5*lm)*lp[...,None]*lm;col*=1-.5*(np.exp(-((y-.7475)/.0012)**2)*lp)[...,None]
            re=np.hypot((x-ex)/1.18,(y-ey)*1.25);sock=np.exp(-(np.maximum(re-.010,0)/.012)**2)*(z>.06);col*=1-sock[...,None]*np.array([.22,.32,.31])*(.7+.4*age)*(.35+.65*cl);rim=np.exp(-((re-.0125)/.0024)**2)*(z>.06);col*=1-(.40+.22*cl)*rim[...,None]
            by=np.interp(x,[.008,.022,.040,.054],[ey+.0165,ey+.0215,ey+.0245,ey+.0165]);bw=np.interp(x,[.008,.02,.054],[.0040,.0050,.0022]);bro=np.exp(-((y-by)/bw)**4)*smooth(x,.006,.010)*smooth(.056-x,0,.006)*(z>.08);st=np.clip(.62+.5*nz(np.stack([x*.55+y*.9,y*.2-x*.1,z],-1),330),.25,1);bro=np.clip(bro*st*1.15,0,1)*(0 if 'trim' in L else 1);col=col*(1-bro[...,None])+L['hair']*.8*bro[...,None];h+=.0009*bro
            jaw=smooth(np.interp(x,[0,.03,.045,.075,.09],[.742,.744,.752,.785,.80])-y,-.004,.012)*smooth(y,.655,.69)*smooth(z,.0,.04);mous=np.exp(-((y-.7655)/.007)**4)*(x<.034)*(z>.12);sb=np.clip(np.maximum(jaw,mous),0,1)*L.get('stubble',.35)*(.75+.35*nz2(s,380));thick=.42+.38*L.get('beard',0);col=col*(1-np.clip(sb,0,1)[...,None]*thick)+L['hair']*np.clip(sb,0,1)[...,None]*thick
            if 'trim' in L:      # close along the jaw, thinning up the cheek, full round the mouth and on the chin
                e=.0012*nz(s,70)+.0008*nz(s,170);j=smooth(.7385+.0*x+e-y,-.002,.005)*smooth(y,.660,.700)*smooth(.0335-.25*np.maximum(.7385-y,0)+e-x,-.003,.006)*(z>.05);mst=smooth(.0055-np.abs(y+e*.5-(.7622-1.6*np.maximum(x-.014,0)**1.3)),-.0018,.0022)*smooth(.0385-x,0,.005)*(z>.10)*(.6+.4*smooth(x,.001,.005));c_=np.exp(-((x-.0360+e)/.0048)**2)*smooth(.760-y,0,.006)*smooth(y,.715,.73)*(z>.08)
                fur=np.clip(np.maximum(np.maximum(j,mst),c_*.95),0,1)*L['trim'];gr_=1+.07*nz2(np.stack([x*1.0,y*.16,z*.5],-1),620);fur=np.clip(fur*gr_,0,.96)[...,None];col=col*(1-fur)+L['hair']*(.86+.10*nz2(np.stack([x,y*.15,z*.5],-1),420))[...,None]*fur
            scalp=smooth(y+.004*nz(s,60)-np.interp(x,[0,.05,.066,.078],[ey+.074,ey+.062,ey+.030,ey-.01]),-.006,.010)*(y>ey-.01);back=smooth(-(z-np.interp(y,[.66,.74,ey,ey+.05,.95],[.0,.005,.03,.085,.2])),-.006,.008)*smooth(y,*L.get('nape',(.62,.66)));hr=np.maximum(scalp,back)*(1-L.get('bare',0)*smooth(x,.0755,.0785)*(y>ey-.06)*(z>-.03));col=col*(1-hr[...,None])+L.get('scalp',L['hair']*.7)*hr[...,None]      # scalp: a shaved head's own colour
        else:
            col*=1-(.18*vein*smooth(x,.15,.3)*(y>0))[...,None]*[1.,.62,.45];ar=np.exp(-(((x-.0905)/.0125)**2+((y-.4565)/.0110)**2)**2)*(z>.1);col*=1-ar[...,None]*[.22,.36,.38];h+=.0010*np.exp(-(((x-.0905)/.0045)**2+((y-.4565)/.0045)**2)**2)*(z>.1)
            for t_ in ('mpfb_fingernails.jpg','mpfb_toenails.jpg'):nl=lin(full,pic(t_));col=col*(1-nl[...,None])+L['skin']*[1.04,.95,.92]*nl[...,None];h+=.0006*nl
        if L.get('beast'):      # short fur over sinew: strokes along the limb, and the light and dark of what moves under them
            q=np.stack([(x-y)*.7,(x+y)*.7,z],-1);fur=nz2(q*[22,150,150],1.);sin_=nz(q*[4,30,30],1.,2);col=col*(1+.10*fur+.15*np.clip(sin_,-1.2,.7)+.07*nz(s,9,2))[...,None]**np.array([.85,1.05,1.25]);h+=.00035*fur+.0011*sin_
        d=L.get('dust',0)*(.4 if H else 1);dust=np.clip(d*(1.1*smooth(n[...,1]+.35*nz(s,9,3),.05,.95)+.55*smooth(nz(s,13,3),.35,1.5))+d*.5*smooth(-y,.60,.80)*(not H)+d*.25*np.clip(crease,0,1),0,.88);dust*=.80+.20*nz2(s,240);dust=np.clip(dust,0,.9);col=col*(1-dust[...,None])+L.get('dusty',G_(214,204,184))*(1+.06*nz(s,60,2))[...,None]*dust[...,None];h+=dust*.0007*nz2(s,150,2)
        if 'crust' in L:      # stone that has not let go of him yet: grey, cracked, thickest where crust says so
            cr=np.clip(L['crust'](s)*1.5+.45*nz(s,12,3)-.45,0,1);pl=nz2(s,26,2);ck=np.exp(-(pl/.09)**2)*cr;gr=np.array(L.get('stone',G_(168,162,152)))*(1+.10*nz(s,40,3)+.06*nz2(s,200))[...,None]*(1-.55*ck)[...,None];col=col*(1-cr[...,None]*.93)+gr*cr[...,None]*.93;h+=cr*(.0022+.0016*nz2(s,60,3))-.0035*ck;dust=np.maximum(dust,cr)
        if 'more' in L:col,h=L['more'](name,p,n,col,h)      # scales, paint or anything else that lies on this one's skin: more(which picture, places on him, which way they face, colour, height)
        col*=(.36+.64*np.clip(a*1.12,0,1)**.95)[...,None]**np.array([.90,1.05,1.10]);rough=np.clip(.55+.07*nz2(s,34)-.10*red-(.08*smooth(z,.13,.17) if H else 0)+.1*np.clip(crease,0,1)+.35*dust,.36,.97)
        save(np.clip(col,0,1),f'{tag}-{name}-c.png');save(height_normal(h,p),f'{tag}-{name}-n.png');save(np.stack([np.ones_like(rough),rough,np.zeros_like(rough)],-1),f'{tag}-{name}-s.png',512)
        seen=np.ones(len(f),bool) if hide is None else ~hide[f].all(1);f,ft=f[seen],ft[seen];uq,inv=np.unique(np.c_[f.ravel(),ft.ravel()],axis=0,return_inverse=True);FG.put('hide|'+name,V[uq[:,0]],inv.reshape(-1,3),uv[uq[:,1]],W[uq[:,0]],None,N[uq[:,0]]);FG.tex[name]=dict(c=f'{tag}-{name}-c.png',n=f'{tag}-{name}-n.png',s=f'{tag}-{name}-s.png',size=big,bumps=big*2//3,shine=256)
    if L.get('beast'):paint('trunk',~head,sizes[1],out[1]);return head,F      # an animal's head goes on instead
    paint('head',head,sizes[0],out[0]);paint('trunk',~head,sizes[1],out[1])
    # eyes: a wet ball with a painted iris, set behind the lids the body already has
    rng=np.random.default_rng(seed);n=256;g=np.stack(np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n)),-1);r=np.hypot(g[...,0],g[...,1]);a=np.arctan2(g[...,1],g[...,0]);fib=np.interp(a%6.283,np.linspace(0,6.283,240),rng.random(240));ir=.47;I=L.get('iris',G_(112,70,34))*(.55+.75*fib[...,None])*(1.25-.6*smooth(r,.18,ir))[...,None]*(1-.8*smooth(r,ir-.09,ir))[...,None];w=G_(214,204,192)*(1-.25*smooth(r,.5,1.))[...,None];k=smooth(r,ir-.02,ir+.03)[...,None];e=(I*(1-k)+w*k)*(smooth(r,.17,.20)[...,None]*.97+.03)*(1-.45*smooth(-g[...,1],.15,.8))[...,None];gl=np.exp(-(((g[...,0]+.14)/.075)**2+((g[...,1]+.17)/.075)**2)**2)[...,None];save(e*(1-gl)+gl,f'{tag}-eye-c.png');FG.tex['eye']=dict(c=f'{tag}-eye-c.png',rough=.08,metal=0,size=256)
    for s_ in 'lr':
        E=S[np.unique([c[0] for q in P.F[f'helper-{s_}-eye'] for c in q])];c=(E.max(0)+E.min(0))/2;rad=(E.max(0)-E.min(0)).max()/2;v,f=boss(rad,500,1.);v=v[:,[0,2,1]];z=v[:,2]/rad;v=v*(1+.04*np.exp(-((1-z)/.05)))[:,None];uv=np.c_[v[:,0],-v[:,1]]/(rad*1.05)*.5+.5;uv[z<0]=(.98,.5);FG.put('silk|eye',P.hd(v+c),orient(v,f),uv,FG.bone('head',len(v)))
    return head,F
