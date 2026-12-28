# Kusarikku, true to his card paintings: python3 bull.py STAR
import bpy,sys;sys.path[:0]=['.','../bull']
from flesh import *;from kit import *;from kit import tris as tri_
STAR=int(sys.argv[1]);G_=lambda *c:np.array(c,float)/255
L={1:dict(skin=G_(158,112,82),hair=G_(74,50,36),tip=G_(120,84,58),fur=G_(66,44,32),cloth=G_(116,84,56),trim=G_(74,44,30),metal=G_(150,98,52),horn=G_(120,100,78),end=G_(44,36,32),hs=.62,beard=.085,mane=.20,w=.05,age=.30),
   2:dict(skin=G_(160,104,72),hair=G_(104,48,30),tip=G_(164,84,48),fur=G_(76,36,24),cloth=G_(98,36,31),trim=G_(58,24,20),metal=G_(196,132,64),horn=G_(142,120,88),end=G_(48,40,34),hs=1.,beard=.17,mane=.23,w=.45,age=.5),
   3:dict(skin=G_(150,116,94),hair=G_(104,94,86),tip=G_(188,176,162),fur=G_(96,86,78),cloth=G_(30,44,92),trim=G_(150,106,46),metal=G_(228,170,78),horn=G_(158,138,102),end=G_(66,54,44),hs=1.22,beard=.34,mane=.27,w=.35,age=.95)}[STAR]
FACE=dict(BULL)
for k in list(FACE):
    if k.startswith('macro'):del FACE[k]
for k,v in {'eyebrows/eyebrows-angle-down':-.0,'eyebrows/eyebrows-trans-forward':.45,'head/head-rectangular':.2,'chin/chin-width-incr':.2,'mouth/mouth-scale-horiz-incr':.1,'eyes/*-eye-height2-decr':.1}.items():FACE[k]=v
FACE['head/head-age-incr']=.35+.5*L['age']
if STAR==1:
    for k in FACE:
        if k.startswith(('torso','arms','neck')):FACE[k]*=.45
D=pose(man(L['age'],L['w'],(.75,.25,0),FACE));J=D['J'];P0,S0,W0=D['P'],D['S'],D['W'];T0=np.array(D['T'])
base_=np.load('../bull/base.npz');Jb={b:base_['J'][i] for i,b in enumerate(base_['B'])};Bn=list(Bn)
for s in 'LR':
    for b in (f'leg_{s}_01',f'leg_{s}_02',f'foot_{s}'):J[b]=np.array(Jb[b],float)
J['drape']=J['spine_01'].copy()
for s,w in (('L',-1),('R',1)):
    for b,q in ((f'leg_{s}_01',.070),(f'leg_{s}_02',.052),(f'foot_{s}',.045)):J[b]=J[b]+[w*q,0,0]
# the weight of a bull: he leans from the waist under heavy shoulders, head carried forward, arms hanging clear
def hunch(P,W,J,lean,wide,thick):
    i=lambda *n:W[:,[Bn.index(k) for k in n]].sum(1)[:,None];pv=J['spine_01']+[0,.10,0];R=axis(np.array([1.,0,0]),lean);t=lambda p:pv+(p-pv)@R.T;Jn=dict(J)
    for b in ('spine_02','neck'):Jn[b]=t(J[b])
    up=smooth(P[:,1],pv[1]-.02,pv[1]+.26)[:,None];sh=np.clip((P[:,1]-pv[1]-.25)/.25,0,1)[:,None]*(wide-1);q=P.copy();q[:,0]=J['spine_01'][0]+(q[:,0]-J['spine_01'][0])*(1+sh[:,0]);ch=q*(1-up)+t(q)*up
    out=ch*i('spine_01','spine_02','neck','drape','leg_L_01','leg_R_01');Jn['head']=t(J['head'])+[0,-.012,.012];out+=(P-J['head']+Jn['head'])*i('head')
    for s in 'LR':
        a,b,c=[J[k] for k in (f'arm_{s}_01',f'arm_{s}_02',f'hand_{s}')];a2=a.copy();a2[0]=J['spine_01'][0]+(a[0]-J['spine_01'][0])*wide;a2=t(a2);mv=a2-a
        for k in (f'arm_{s}_01',f'arm_{s}_02',f'hand_{s}'):Jn[k]=J[k]+mv
        for (u,v),n,th in (((a,b),f'arm_{s}_01',thick),((b,c),f'arm_{s}_02',1+(thick-1)*.7),((c,c+(c-b)),f'hand_{s}',1+(thick-1)*.45)):
            d=n_(v-u);ax=u+((P-u)@d)[:,None]*d;out+=((P-ax)*(th if n[0]=='a' else 1)+(ax-c if n[0]=='h' else ax)+(0 if n[0]=='a' else c)+mv)*i(n) if n[0]=='a' else (c+(P-c)*th+mv)*i(n)
    return out,Jn
P0,J=hunch(P0,W0,J,*{1:(.13,1.04,1.06),2:(.24,1.13,1.17),3:(.26,1.12,1.14)}[STAR])
FG=Figure(f'k{STAR}',Bn,J);rng=np.random.default_rng(STAR);nz=Noise(5);nz2=Noise(9)
c0=J['spine_01'];X0=c0[0];hd=lambda s:(np.asarray(s,float)-joint(S0,'head'))*K+J['head']     # a place on the still head, in the game's space
# ------------------------------------------------------------------ the body: head and trunk each get their own skin map
Q=[q for q in D['F']['body']];q0=np.array([[S0[c[0]] for c in q][0] for q in Q]);F_all=np.array(tri_([[c[0] for c in q] for q in Q]));Ft_all=np.array(tri_([[c[1] for c in q] for q in Q]))
cen=S0[F_all].mean(1);armv=W0[:,[Bn.index(f'arm_{s}_0{i}') for s in 'LR' for i in (1,2)]+[Bn.index('hand_L'),Bn.index('hand_R')]].sum(1)
keep=(cen[:,1]>.045)|(armv[F_all].mean(1)>.5);F_all,Ft_all,cen=F_all[keep],Ft_all[keep],cen[keep]
headf=(cen[:,1]>.655)&(armv[F_all].mean(1)<.2)&(np.abs(cen[:,0])<.12)
Nall=normals(P0,np.array(tri_([[c[0] for c in q] for q in Q])));trees=[bvh(P0,F_all)]
import mathutils
used=np.unique(F_all);ao=np.ones(len(P0));ao[used]=ambient(P0[used],Nall[used],F_all,trees,40,.26);print('light and shade done',flush=True)
# how the surface bends, for creases and ridges
from collections import defaultdict
nb=defaultdict(set)
for a,b,c in F_all:nb[a]|={b,c};nb[b]|={a,c};nb[c]|={a,b}
bend=np.zeros(len(P0))
for i,v in nb.items():v=list(v);e=P0[v].mean(0)-P0[i];bend[i]=-(e@Nall[i])/np.linalg.norm(P0[v]-P0[i],axis=1).mean()
EYE=S0[np.unique([c[0] for q in D['F']['helper-l-eye'] for c in q])].mean(0);ey,ez=EYE[1],EYE[2];ex=EYE[0]
chin=S0[F_all[headf]].reshape(-1,3);chin=chin[(np.abs(chin[:,0])<.01)&(chin[:,2]>.1)][:,1].min();print('chin',chin,'eye',EYE)
def hair_at(s,n):    # 0..1 where hair grows, on the still body: scalp, mane, beard
    x,y,z=np.abs(s[...,0]),s[...,1],s[...,2];w=.006*nz(s,60,2)
    line=np.interp(x,[0,.025,.05,.066,.078],[ey+.070,ey+.074,ey+.062,ey+.030,ey-.01]);top=smooth(y+w-line,-.006,.010)*(y>ey-.01)
    back=smooth(-(z-np.interp(y,[.66,.74,ey,ey+.05,.95],[.015,.02,.045,.085,.2]))+w,-.006,.008)*smooth(y,.60,.64)
    ear=np.exp(-((y-.80)/.034)**4-((z-.047)/.026)**4)*(x>.06)*(1 if STAR==1 else 0)
    mane=smooth(-z-.0+.02*nz(s,9),-.005,.03)*smooth(y+.02*nz(s,12),np.interp(x,[0,.05,.12,.2],[.40,.50,.575,.63]),np.interp(x,[0,.05,.12,.2],[.44,.54,.605,.66]))*(y<.68)
    b0=np.interp(x,[0,.02,.03,.045,.06,.075,.09],[.727,.727,.742,.752,.766,.790,.80]);jaw=smooth(b0-y+w,-.004,.006)*smooth(y,chin-.045,chin-.02)*smooth(z,.02,.05)*(y>.6);side=smooth(x,.064,.071)*smooth(z,.03,.045)*smooth(.085-z,.0,.01)*(y>.76)*(y<ey+.03)
    mous=np.exp(-((y-(.7655-.12*np.maximum(x-.008,0)))/.0065)**4)*(x<.034)*(z>.12)*smooth(x,.0015,.006)
    return np.clip(np.maximum.reduce([top,back,mane])*(1-ear),0,1),np.clip(np.maximum.reduce([jaw,side*(1-ear)*.9,mous]),0,1),mous
def paint(name,mask,size,box):
    f=F_all[mask];ft=Ft_all[mask];lo,hi=np.array(box[0]),np.array(box[1]);uv=(T0-lo)/(hi-lo);uv=np.c_[uv[:,0],1-uv[:,1]];cor=np.arange(len(f)*3).reshape(-1,3);v=f.ravel();U=uv[ft.ravel()]
    R=raster(U,cor,np.c_[S0[v],P0[v],Nall[v],ao[v],bend[v]].astype('f4'),size);R,ok=spread(R);s,p,n,a,bd=R[...,:3],R[...,3:6],R[...,6:9],R[...,9],R[...,10]
    x,y,z=np.abs(s[...,0]),s[...,1],s[...,2];hd_=name=='head'
    # --- height: pores, creases, veins, and the muscles beneath
    h=.00022*nz(s,95,2)+.00015*nz(s,260)+.0012*nz(s,16,2)*(.6 if hd_ else 1);age=L['age']
    pore=nz2(s,420);h-=.00022*np.clip(pore-.4,0,2)*(1.4 if hd_ else 1)
    def ridge(f,w,fn=nz,q=s):return np.exp(-(fn(q,f,2)/w)**2)
    crease=np.zeros_like(x)
    if hd_:
        wob=.0022*nz(s,30);fore=np.zeros_like(x)
        for k,yy in enumerate((ey+.034,ey+.044,ey+.054,ey+.0635)):fore+=np.exp(-((y+wob+.10*(x-.0)**1.5*(1 if k%2 else .6)-yy)/.0011)**2)*smooth(.055-x,0,.02)*(.8+.35*nz(s,50))
        crease+=fore*(.35+.8*age)*(z>.08)
        for k,xx in enumerate((.0055,.0105)):crease+=.8*np.exp(-((x+wob*.6-xx-.12*(y-ey))/.0010)**2)*np.exp(-((y-ey-.018)/.013)**2)*(z>.1)      # between the brows
        for k in range(5):
            a_=(k-2)*.33+.12;dx=x-(ex+.0165);dy=y-ey+.001;u_=dx*np.cos(a_)+dy*np.sin(a_);v_=-dx*np.sin(a_)+dy*np.cos(a_);crease+=.75*(.4+age)*np.exp(-((v_+wob*.4)/.0009)**2)*smooth(u_,.001,.006)*smooth(.024-u_,0,.012)*(z>.06)
        for k,(r_,q_) in enumerate(((.0185,.9),(.0235,.6))):crease+=q_*(.4+age)*np.exp(-((np.hypot(x-ex,(y-ey)*1.25)-r_+wob*.4)/.0010)**2)*(y<ey-.004)*np.exp(-((x-ex+.004)/.016)**2)
        nl=np.interp(y,[.735,.75,.765,.78],[.040,.036,.029,.021]);crease+=1.1*np.exp(-((x-nl+wob*.5)/.0016)**2)*smooth(y,.735,.75)*smooth(.785-y,0,.01)*(z>.09)
        h-=.0016*np.clip(crease,0,1.6)
    else:
        ab=(z>.03)*smooth(.13-x,0,.03);g=np.zeros_like(x);wob=.004*nz(s,18)
        g+=.8*np.exp(-((x+wob*.9)/.0085)**2)*smooth(y,.20,.27)*smooth(.455-y,0,.06)
        for yy,q_ in ((.415,1.),(.362,1.),(.310,.9)):g+=q_*np.exp(-((y+wob-yy-.10*x)/.0082)**2)*smooth(.082-x,0,.012)
        g+=1.0*np.exp(-((x-.082-.10*(y-.3)+wob)/.0095)**2)*smooth(y,.17,.24)*smooth(.43-y,0,.02)
        for k in range(5):yy=.40-k*.028;g+=.7*np.exp(-((y+wob-yy-.75*(x-.13))/.0075)**2)*smooth(x,.105,.12)*smooth(.175-x,0,.02)
        ab*=(1-.45*L['w']/.45*(STAR==2));h-=.0034*np.clip(g,0,1.3)*ab
        pec=np.exp(-((y+wob*.6-.428-.35*np.maximum(x-.10,0))/.006)**2)*(z>.05)*smooth(.16-x,0,.03);h-=.0030*pec;g=np.clip(g*ab+pec,0,1.3);crease+=g
        stri=np.sin((y*.8+x*1.3+.01*nz(s,14))*300)*np.exp(-((y-.50)/.05)**2)*(z>.04)*(x<.18);h+=.0004*stri*(STAR!=2)
        fore_=smooth(x,.20,.36);vein=np.exp(-(nz2(s*[1,1.,1],11,1)/.055)**2)*(.35+.65*fore_)*smooth(nz(s,5),-.5,.6)*(1-smooth(-n[...,1],.5,.9));h+=.0019*vein*(1 if STAR!=2 else .7)
        kn=np.zeros_like(x);kn+=np.exp(-(np.abs(nz2(s,130)))**2/.02)*smooth(x,.50,.54);h-=.0005*kn
    scar=np.zeros_like(x)
    for (a_,b_) in ([((.06,.50,.17),(.13,.40,.17)),((-.02,.30,.15),(-.075,.255,.14)),((-.28,.50,.05),(-.33,.45,.05))] if not hd_ else [((.052,.800,.13),(.063,.768,.12))]):
        a_,b_=np.array(a_),np.array(b_);t=np.clip(((s-a_)@(b_-a_))/((b_-a_)@(b_-a_)),0,1);dd=np.linalg.norm((s-(a_+t[...,None]*(b_-a_)))*[1,1,.4],axis=-1);scar+=np.exp(-(dd/(.0016 if hd_ else .0030))**2)
    h+=.0008*scar
    Hs,Hb,mo=hair_at(s,n);H=np.maximum(Hs,Hb)
    # --- colour, in layers
    sk=L['skin'];col=np.ones(s.shape)*sk;m1=nz(s,7,3);m2=nz2(s,34,2);col*=(1+.055*m1+.045*m2)[...,None]
    red=np.clip(.22*nz2(s,15,2)-.05,0,1)
    if hd_:red=np.clip(red+.75*np.exp(-((x-.0)/.016)**2-((y-.785)/.018)**2)*(z>.14)+.5*np.exp(-((x-.05)/.02)**2-((y-.79)/.016)**2)+.7*np.exp(-((y-.80)/.03)**2)*(x>.076),0,1);sun=smooth(y,ey+.02,ey+.06)*.16
    else:red=np.clip(red+.6*smooth(x,.50,.54)*(.5+.5*np.sin(x*180))+.45*smooth(y,.5,.6)*smooth(n[...,1],.2,.8)+.4*np.exp(-((np.abs(s[...,0])-.37)/.03)**2)*(n[...,2]<0),0,1);sun=.16*smooth(n[...,1],.0,.8)
    col*=1-red[...,None]*[.02,.20,.26];col*=1-np.asarray(sun)[...,None]*[.6,.9,1.0]
    col*=1-np.clip(crease,0,1.2)[...,None]*np.array([.24,.34,.38])*(1 if hd_ else .36);col*=(1-np.clip(-bd*2.4,0,.40)[...,None]*[.8,1.,1.05]);col*=1+np.clip(bd*1.1,0,.14)[...,None]
    fre=(1 if hd_ else .4)*smooth(nz2(s,190),1.45,1.9)*(.5+.5*smooth(m1,-.5,1));col*=1-fre[...,None]*[.22,.30,.34]
    if not hd_:
        col=col*(1-(.20*vein*smooth(x,.15,.3))[...,None]*[1.,.62,.45])
        ar=np.exp(-(((x-.0905)/.0145)**2+((y-.4565)/.0125)**2)**2)*(z>.1);col*=1-ar[...,None]*[.30,.46,.48];h+=.0012*np.exp(-(((x-.0905)/.0045)**2+((y-.4565)/.0045)**2)**2)*(z>.1)
        nail=np.asarray(Image.open('mh/textures/mpfb_fingernails.jpg').convert('L')).astype('f4')/255;uu=lo+np.stack(np.meshgrid((np.arange(size)+.5)/size,1-(np.arange(size)+.5)/size),-1)*(hi-lo);k_=nail.shape[0]-1;nl_=nd.map_coordinates(nail,[(1-uu[...,1])*k_,uu[...,0]*k_],order=1);col=col*(1-nl_[...,None])+G_(150,122,96)*nl_[...,None]*(.8+.1*m2[...,None]);dirt=smooth(x,.40,.54);col*=1-.22*dirt[...,None]*np.clip(.6+.6*nz(s,40,2),0,1)[...,None]
        fuzz=.30*smooth(nz(s*[1,.25,1],120),.2,1.4)*(np.exp(-((x)/.05)**2)*smooth(y,.40,.46)*(z>.05)+.8*smooth(x,.36,.42)*(x<.50)*(n[...,2]<.3));col*=1-fuzz[...,None]
    else:
        lt=np.asarray(Image.open('mh/textures/mpfb_lips.jpg').convert('L')).astype('f4')/255;uu=lo+np.stack(np.meshgrid((np.arange(size)+.5)/size,1-(np.arange(size)+.5)/size),-1)*(hi-lo);k_=lt.shape[0]-1;lp=nd.gaussian_filter(nd.map_coordinates(lt,[(1-uu[...,1])*k_,uu[...,0]*k_],order=1),2);col=col*(1-lp[...,None]*.8)+sk*[.80,.56,.52]*lp[...,None]*.8*(1+.06*m2[...,None]);h-=.0005*lp*np.clip(np.sin(x*2200+3*nz(s,60)),0,1);mid=np.exp(-((y-.7475-.0*x)/.0012)**2)*lp;col*=1-.55*mid[...,None]
        re=np.hypot((x-ex)/1.18,(y-ey)*1.25);sock=np.exp(-(np.maximum(re-.010,0)/.012)**2)*(z>.06);col*=1-sock[...,None]*np.array([.24,.34,.33])*(.7+.5*age);rim=np.exp(-((re-.0125)/.0022)**2)*(z>.06);col*=1-.42*rim[...,None]
        stub=np.clip(1-np.abs(Hb-.5)*2,0,1)*.35;col=col*(1-stub[...,None])+L['hair']*.7*stub[...,None]
        by=np.interp(x,[.010,.028,.042,.052],[ey+.018,ey+.0235,ey+.0245,ey+.018]);bro=np.exp(-((y-by)/.0045)**4)*(x>.009)*(x<.053)*(z>.08);col=col*(1-.6*bro[...,None])+L['hair']*.55*.6*bro[...,None]
    col=col*(1-scar[...,None]*.4)+np.minimum(sk*[1.12,.98,.98],1)*scar[...,None]*.4
    st=nz(s*[1,.22,1],170,2)*.5+.5;hc=L['hair']*(.38+.30*np.clip(st,0,1))[...,None];col=col*(1-H[...,None])+hc*H[...,None];h+=H*.0012*nz(s*[1,.25,1],150)
    col*=(.34+.66*np.clip(a*1.12,0,1)**.95)[...,None]**np.array([.92,1.05,1.10])
    rough=np.clip(.60+.07*m2-.10*red+.2*H-(.10*smooth(z,.13,.17) if hd_ else 0)+.1*np.clip(crease,0,1),.38,.95);sv=np.stack([np.ones_like(rough),rough,np.zeros_like(rough)],-1)
    save(col,f'k{STAR}-{name}-c.png');save(height_normal(h*K,p),f'k{STAR}-{name}-n.png');save(sv,f'k{STAR}-{name}-s.png',256)
    key=np.c_[v,ft.ravel()];uq,inv=np.unique(key,axis=0,return_inverse=True);FG.put('hide|'+name,P0[uq[:,0]],inv.ravel().reshape(-1,3),uv[uq[:,1]],W0[uq[:,0]],None,Nall[uq[:,0]]);FG.tex[name]=dict(c=f'k{STAR}-{name}-c.png',n=f'k{STAR}-{name}-n.png',s=f'k{STAR}-{name}-s.png',size=768 if hd_ else 1024,bumps=512 if hd_ else 768)
if STAR>1:   # a bull's ears take the place of his own: a man's are folded flat beneath the hair
    e=(np.abs(S0[:,0])>.0725)&(S0[:,1]>.768)&(S0[:,1]<.838)&(S0[:,2]>.018)&(S0[:,2]<.075);c=hd((0,.80,.045));q=P0[e]-c;P0[e]=c+q*np.c_[np.minimum(1,(.0735*K)/np.maximum(np.abs(q[:,0]),1e-6)),np.ones(e.sum()),np.ones(e.sum())]
ub=lambda m:(T0[Ft_all[m].ravel()].min(0)-.004,T0[Ft_all[m].ravel()].max(0)+.004)
paint('head',headf,1536,ub(headf));paint('trunk',~headf,2048,ub(~headf));print('skin painted',flush=True)
# ------------------------------------------------------------------ eyes: a wet ball with a painted iris
n=256;g=np.stack(np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n)),-1);r=np.hypot(g[...,0],g[...,1]);a=np.arctan2(g[...,1],g[...,0]);fib=np.interp(a%6.283,np.linspace(0,6.283,240),rng.random(240));ir=.44
iris=(G_(150,92,34) if STAR>1 else G_(116,74,38))*(.55+.75*fib[...,None])*(1.25-.6*smooth(r,.18,ir))[...,None];iris*=(1-.75*smooth(r,ir-.09,ir))[...,None];white=G_(206,192,176)*(1-.25*smooth(r,.5,1.))[...,None]*(1-np.array([.0,.25,.25])*(np.exp(-(np.sin(a*9+4*r+fib)*.9/.09)**2)*smooth(r,.5,.9)*.5)[...,None]);k=smooth(r,ir-.02,ir+.03)[...,None];ec=iris*(1-k)+white*k;ec*=smooth(r,.155,.185)[...,None]*.97+.03;ec*=(1-.35*smooth(-g[...,1],.25,.9))[...,None];save(ec,f'k{STAR}-eye-c.png');FG.tex['eye']=dict(c=f'k{STAR}-eye-c.png',rough=.10,metal=0,size=256)
for s,w in (('l',1),('r',-1)):
    c=S0[np.unique([k[0] for q in D['F'][f'helper-{s}-eye'] for k in q])].mean(0);v,f=boss(.01475,420,1.);v=v[:,[0,2,1]];f=f[:,::-1];z=v[:,2]/.01475;v=v*(1+.05*np.exp(-((1-z)/.05)))[:,None];aim=axis(np.array([0,1.,0]),-.035*w)@axis(np.array([1.,0,0]),.03);uv=np.c_[v[:,0],-v[:,1]]/.0160*.5+.5;uv[z<0]=(.98,.5);FG.put('silk|eye',(v@aim.T+c+[0,0,.0004])@np.eye(3)*1.0*K+(J['head']-joint(S0,'head')*K),orient(v,f),uv,'head')
# ------------------------------------------------------------------ a bull's legs
prof=[(0,.108,.128,0),(.18,.112,.142,.0),(.40,.094,.124,-.004),(.50,.076,.090,.004),(.58,.074,.092,-.008),(.72,.052,.064,-.010),(.80,.042,.060,-.012),(.84,.036,.046,-.004),(.90,.033,.038,0),(.945,.040,.046,0),(.975,.046,.054,.006),(1.,.046,.058,.010)]
legs=[];CUT=[];GY=-1.0;HEM=c0[1]+(.205-.133)*K-{1:.50,2:.54,3:.60}[STAR]
for s,w in (('L',1),('R',-1)):
    h,k,f=J[f'leg_{s}_01'],J[f'leg_{s}_02'],J[f'foot_{s}'];fet=np.array([f[0]+.004*w,GY+.105,f[2]+.030]);toe=fet+[0,-.040,.028]
    kp=np.array([h+[0,.03,.02],h*.55+k*.45+[0,0,.012],k+[0,.0,.018],k*.5+f*.5+[0,0,-.006],f+[0,0,.0],fet,toe]);kt=np.array([0,.27,.50,.66,.80,.945,1.]);from scipy.interpolate import PchipInterpolator as PI
    t=np.linspace(0,1,44);C=PI(kt,kp)(t);pr=np.array(prof);rx,rz,oz=[PI(pr[:,0],pr[:,i])(t) for i in (1,2,3)];nA=22;A=np.arange(nA+1)/nA*2*np.pi;Pn=[];tn=n_(np.gradient(C,axis=0))
    for i in range(len(t)):
        u=n_(np.cross([0,0,1.],tn[i]) if abs(tn[i][2])<.98 else np.array([1.,0,0]));v=np.cross(tn[i],u);hock=np.exp(-((t[i]-.79)/.035)**2)*.022;musc=1+.05*np.cos(2*A+1.1*w)*np.exp(-((t[i]-.25)/.2)**2)
        Pn.append(C[i]+rx[i]*(np.cos(A)*musc)[:,None]*u+(rz[i]*np.sin(A)*musc+hock*np.clip(np.sin(A)*np.sign(v[2])*-1,0,1)**3*np.sign(-v[2]))[:,None]*v+oz[i]*np.array([0,0,1.]))
    Pn=np.array(Pn).reshape(-1,3);Fn=[];m=nA+1
    for i in range(len(t)-1):
        for j in range(nA):a_=i*m+j;Fn+=[(a_,a_+1,a_+m),(a_+1,a_+m+1,a_+m)]
    Fn=np.array(Fn);cc=np.repeat(C,m,0);fc=Pn[Fn].mean(1);sg=np.einsum('ij,ij->i',np.cross(Pn[Fn[:,1]]-Pn[Fn[:,0]],Pn[Fn[:,2]]-Pn[Fn[:,0]]),fc-cc[Fn].mean(1));Fn=Fn if sg.mean()>0 else Fn[:,::-1]
    Nn=normals(Pn,Fn);
    for i in range(len(t)):Nn[i*m]=Nn[i*m+nA]=n_(Nn[i*m]+Nn[i*m+nA])
    tt=np.repeat(t,m);Wn=np.zeros((len(Pn),len(Bn)));ak=smooth(tt,.43,.57);af=smooth(tt,.76,.84);ah=1-smooth(tt,-.02,.16);Wn[:,Bn.index('spine_01')]=ah*.5;Wn[:,Bn.index(f'leg_{s}_01')]=(1-ak)*(1-ah*.5);Wn[:,Bn.index(f'leg_{s}_02')]=ak*(1-af);Wn[:,Bn.index(f'foot_{s}')]=af
    uvn=np.c_[np.tile(np.arange(m)/nA,len(t))*2,tt*4];dk=smooth(tt,.55,.9)*(.35 if STAR<3 else .25);CUT.append(len(legs));FG.put('hide|fur',Pn+(cc-Pn)*(smooth(Pn[:,1],HEM+.02,HEM+.11)*.30)[:,None],Fn[Pn[Fn][:,:,1].max(1)<HEM+.17],uvn,Wn,(L['fur']*.62)[None]*(1-dk)[:,None],Nn);legs.append((s,w,Pn,Fn,Nn,Wn,tt,dk,toe,fet))
    # cloven hoof: two horny toes and the pair of small ones behind
    for e in (1,-1):
        a_=np.linspace(0,2*np.pi,19)[:-1];Hv=[];lv=[(0.,.030,.040,.0),(.18,.033,.045,.004),(.55,.036,.052,.012),(.9,.038,.058,.020),(1.,.0375,.057,.020)]
        for q_,ra,rb,of in lv:
            y=toe[1]+.012-(toe[1]+.012-GY)*q_;ca,sa=np.cos(a_),np.sin(a_);xx=ca*ra*.92;xx=np.where(ca*e<0,xx*.42,xx);zz=np.where(sa>0,sa*rb*1.30*(1-.22*np.abs(ca)),sa*rb*.8);Hv.append(np.c_[toe[0]+e*.0175+xx+e*.006*q_,np.full(18,y),toe[2]+of+zz])
        Hv=np.array(Hv).reshape(-1,3);Hf=[]
        for i in range(4):
            for j in range(18):b_=i*18+j;c_=i*18+(j+1)%18;Hf+=[(b_,c_,b_+18),(c_,c_+18,b_+18)]
        k_=len(Hv);Hv=np.vstack([Hv,Hv[-18:].mean(0),Hv[:18].mean(0)]);Hf+=[(72+(j+1)%18,72+j,k_) for j in range(18)]+[(j,(j+1)%18,k_+1) for j in range(18)];Hf=orient(Hv,Hf);an=np.r_[np.tile(a_/6.283*2,5),0,0];lv_=np.r_[np.repeat([0,.18,.55,.9,1.],18),1,0];hc=np.array([.20,.165,.145]) if STAR<3 else np.array([.30,.26,.21]);FG.put('silk|horn',Hv,Hf,np.c_[an,lv_*.5+.3],f'foot_{s}',hc[None]*(1.5-.7*lv_)[:,None]*2.0)
        v,f=boss(.016,60,1.);FG.put('silk|horn',v*[.8,1.3,.9]+fet+[e*.022,-.010,-.044],f,v[:,:2]*8,f'foot_{s}',hc*1.6)
print('legs',flush=True)
# ------------------------------------------------------------------ the kilt: a long cloth wrapped once and a bit, hung by the simulation
bz=P0[used];wy=c0[1]+(.205-.133)*K;ring=bz[(np.abs(bz[:,1]-wy)<.035)&(armv[used]<.05)];ce=np.array([X0,0,ring[:,2].mean()]);ra=np.arctan2(ring[:,0]-ce[0],ring[:,2]-ce[2]);rr=np.hypot(ring[:,0]-ce[0],ring[:,2]-ce[2]);o=np.argsort(ra);ra,rr=ra[o],rr[o]
waist=lambda a:np.interp((a+np.pi)%(2*np.pi)-np.pi,np.r_[ra-2*np.pi,ra,ra+2*np.pi],nd.gaussian_filter1d(np.r_[rr,rr,rr],3))
nU,nV=150,34;TH=np.linspace(-.55,2*np.pi+.35,nU);hem={1:.50,2:.54,3:.60}[STAR];VV=np.linspace(0,1,nV);fold=np.cumsum(rng.uniform(.5,1.5,nU));fold=fold/fold[-1]*2*np.pi*17
Pc=[]
for v in VV:
    r=waist(TH)+.010+.012*(TH>2*np.pi-.55)+.022*(np.sin(fold)*.5+.5)*(.35+.65*smooth(v,0,.25))+v*(.05+.03*np.abs(np.sin(TH)));y=wy+.012-v*hem*(1+.05*np.sin(TH*1+.7)+.03*np.sin(3*TH));Pc.append(np.c_[ce[0]+np.sin(TH)*r,np.broadcast_to(y,nU),ce[2]+np.cos(TH)*r])
Pc=np.array(Pc);sup=np.vstack([l[2] for l in legs]+[P0[np.unique(F_all[(cen[:,1]<.25)&(armv[F_all].mean(1)<.1)])]]);dirs=np.c_[np.sin(TH),0*TH,np.cos(TH)]
for i in range(1,nV):    # start clear of the thighs, so it falls onto them and not between them
    near=sup[np.abs(sup[:,1]-Pc[i,:,1].mean())<.05]
    if len(near):r0=((near-ce*[1,0,1])@dirs.T).max(0)+.008+.010*(TH>2*np.pi-.55)+.016*(np.sin(fold)*.5+.5);rn=np.maximum(np.linalg.norm((Pc[i]-ce)[:,[0,2]],axis=1),r0*smooth(VV[i],-.1,.25)+waist(TH)*(1-smooth(VV[i],-.1,.25)));Pc[i][:,[0,2]]=ce[[0,2]]+dirs[:,[0,2]]*rn[:,None]
Pc=Pc.reshape(-1,3);Fc=[]
for i in range(nV-1):
    for j in range(nU-1):a_=i*nU+j;Fc+=[(a_,a_+nU,a_+1),(a_+1,a_+nU,a_+nU+1)]
Fc=np.array(Fc);vc=np.repeat(VV,nU);uc=np.tile(np.linspace(0,1,nU),nV)
hipf=F_all[(cen[:,1]<.30)&(armv[F_all].mean(1)<.1)];cols=[(P0,hipf)]+[(l[2]+l[4]*.006,l[3]) for l in legs]
Pc=drape(Pc,Fc,(vc<.05).astype(float),cols,frames=34,thick=.007);Nc=normals(Pc,Fc);Pc0=Pc
sw=smooth(np.clip((wy-Pc[:,1])/hem,0,1),.02,1.)**.8*.95;sd=smooth((Pc[:,0]-X0)/.36+.5,0,1);mid=np.exp(-((Pc[:,0]-X0)/.08)**2)*.12;bk=np.where(Pc[:,2]<c0[2],.25,0);lg=sw*(1-mid)*(1-bk);Wc=np.zeros((len(Pc),len(Bn)));Wc[:,Bn.index('leg_L_01')]=lg*sd;Wc[:,Bn.index('leg_R_01')]=lg*(1-sd);Wc[:,Bn.index('drape')]=sw*mid*.8;Wc[:,Bn.index('spine_01')]=1-Wc.sum(1)
# woven cloth: threads, worn places, a border, a torn hem
n=1536;m_=n//2;U,V=np.meshgrid((np.arange(n)+.5)/n,(np.arange(m_)+.5)/m_);thr=np.sin(U*n*np.pi/2.5)*np.where(np.floor(V*m_/2.5)%2,1,-1);warp=np.repeat(rng.normal(size=(m_//4+1,n//4+1)),4,0).repeat(4,1)[:m_,:n];sl1=nd.gaussian_filter(rng.normal(size=(m_,n)),(1,26),mode='wrap')*8;sl2=nd.gaussian_filter(rng.normal(size=(m_,n)),(26,1),mode='wrap')*8;big=nd.gaussian_filter(rng.normal(size=(m_//4,n//4)),14,mode='wrap')*48;big=nd.zoom(big,4,order=1)
cc=np.ones((m_,n,3))*L['cloth'];cc*=(1+.10*thr+.13*sl1+.13*sl2+.16*big+.03*warp)[...,None];metal=np.zeros((m_,n))
def band(a,b):return smooth(V,a-.003,a)*smooth(b-V,0,.003)
if STAR==1:
    for a,b in ((.80,.815),(.83,.836)):cc=cc*(1-band(a,b)[...,None]*.8)+L['trim']*(1+.1*thr[...,None])*band(a,b)[...,None]*.8
else:
    bb=band(.80,.93);cc=cc*(1-bb[...,None])+L['trim']*(.55 if STAR==3 else 1.)*(1+.12*thr+.15*sl1)[...,None]*bb[...,None]
    u_=(U*(30 if STAR==2 else 26))%1;v_=(V-.80)/.13;e1=band(.800,.810)+band(.920,.930)
    if STAR==2:pt=(np.abs(np.abs(u_-.5)*2-(1-np.abs(v_*2-1)))<.13)*(v_>.1)*(v_<.9)                      # lozenges
    else:rr_=np.hypot((u_-.5)*1.0,(v_-.5)*1.05);an_=np.arctan2(v_-.5,u_-.5);pt=((rr_<.36)&(rr_>.10)&(np.abs(np.cos(4*an_))>.42))|(rr_<.065)|((rr_>.40)&(rr_<.44))  # rosettes
    gd=np.clip(e1+pt,0,1);gd=nd.gaussian_filter(gd.astype(float),.8);gc=L['metal']*(1. if STAR==3 else .9);cc=cc*(1-gd[...,None])+gc*(.85+.22*np.sin((U*n+V*m_)*.9))[...,None]*gd[...,None];metal=gd*.55
dirt=smooth(V+.10*big,.55,1.05);cc*=1-dirt[...,None]*np.array([.30,.32,.34])*(1.2 if STAR==1 else .8);wear=smooth(big+.4*sl2,.9,1.7)*(.6 if STAR==1 else .3);cc=cc*(1-wear[...,None]*.3)+wear[...,None]*.3*cc.mean((0,1))*1.35
edge=.955-(.030+.05*(STAR==1))*np.clip(nd.gaussian_filter1d(rng.normal(size=n),9,mode='wrap')*3.6,-.2,2.2)-.010*np.abs(rng.normal(size=n));al=(V<edge[None]).astype(float)
fr_=(rng.random(n//3+1)>.40).repeat(3)[:n]*(edge+.03+.035*np.repeat(rng.random(n//3+1),3)[:n]);al=np.maximum(al,(V<fr_[None]).astype(float));side=(U<.003)|(U>.997);al[side]=0
ch=.00030*thr+.0003*sl1+.0003*sl2+.0005*metal;gx=np.gradient(ch,axis=1)*n/2.6;gy=np.gradient(ch,axis=0)*m_/hem;zz=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*zz*.5+.5,gy*zz*.5+.5,zz*.5+.5],-1),f'k{STAR}-cloth-n.png');save(np.dstack([cc,al]),f'k{STAR}-cloth-c.png');save(np.stack([np.ones_like(metal),.86-.40*metal,metal],-1),f'k{STAR}-cloth-s.png');FG.tex['cloth']=dict(c=f'k{STAR}-cloth-c.png',n=f'k{STAR}-cloth-n.png',s=f'k{STAR}-cloth-s.png',mask=1,size=1024,bumps=768)
ct=bvh(Pc,Fc);cao=ambient(Pc,Nc,Fc,[ct],18,.10);cao2=ambient(Pc,-Nc,Fc,[ct],10,.10);FG.put('silk|cloth',Pc,Fc,np.c_[uc,vc],Wc,(.42+.58*np.minimum(cao*1.15,1))[:,None],Nc);print('cloth',flush=True)
# ------------------------------------------------------------------ belt, bands and rings
def hoop(pts,hw,th,mat,W,tone,wide=5,uvs=6.):   # a band round a closed ring of points: pts (n,3), hw half height along up, outwards given by the ring itself
    m=len(pts);c=pts.mean(0);t=n_(np.roll(pts,-1,0)-np.roll(pts,1,0));up=np.array(hoop.up,float) if hoop.up is not None else np.array([0,1.,0]);out=n_(np.cross(t,up));out*=np.sign(np.einsum('ij,ij->i',out,pts-c).mean());P=[];U=[]
    sh=[(-1,0),(-1.,.55),(-.82,1.),(-.4,1.12),(0,1.15),(.4,1.12),(.82,1.),(1.,.55),(1,0)]
    for i in range(m+1):
        for a_,b_ in sh:P.append(pts[i%m]+up*a_*hw+out[i%m]*b_*th);U.append((i/m*uvs,a_*.2+.5))
    P=np.array(P);F=[];k=len(sh)
    for i in range(m):
        for j in range(k-1):q=i*k+j;F+=[(q,q+1,q+k),(q+1,q+k+1,q+k)]
    F=np.array(F);nn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);
    if np.einsum('ij,ij->',nn,P[F].mean(1)-c)<0:F=F[:,::-1]
    N=normals(P,F);N[:k]=N[-k:]=n_(N[:k]+N[-k:]);FG.put(mat,P,F,np.array(U),W,tone,N)
hoop.up=None
a_=np.linspace(0,2*np.pi,64,endpoint=False);ringp=lambda y,o:np.c_[ce[0]+np.sin(a_)*(np.maximum(waist(a_),0)+o),np.full(64,y),ce[2]+np.cos(a_)*(waist(a_)+o)]
hoop(ringp(wy-.012,.026),.030,.010,'silk|leather','spine_01',G_(92,58,38) if STAR<3 else G_(70,42,30));
if STAR>1:
    for y in (.021,-.021):hoop(ringp(wy-.012+y,.0345),.0032,.0035,'metal|gold','spine_01',L['metal'])
def disc(c,nr,r,rays,mat='metal|gold'):   # a round plate with raised rays
    R=np.linspace(0,1,14);A=np.linspace(0,2*np.pi,65);P=[];
    for q in R:
        for b in A:hgt=.10*(1-q**2)+.055*np.exp(-((q-.93)/.06)**2)+(.05*(.5+.5*np.cos(rays*b))*smooth(q,.22,.35)*smooth(.86-q,0,.12) if rays else 0)+.10*np.exp(-(q/.16)**2);P.append((np.cos(b)*q,np.sin(b)*q,hgt))
    P=np.array(P)*r;F=[]
    for i in range(13):
        for j in range(64):k=i*65+j;F+=[(k,k+65,k+1),(k+1,k+65,k+66)]
    z=n_(np.array(nr,float));x=n_(np.cross([0,1,0],z));y=np.cross(z,x);V=c+P@np.array([x,y,z]);N=normals(V,np.array(F));FG.put(mat,V,F,P[:,:2]/r*.8+.5,'spine_01',L['metal'],N)
fr0=np.array([X0,wy-.012,ce[2]+waist(np.zeros(1))[0]+.036]);disc(fr0,(0,-.05,1),{1:.034,2:.046,3:.062}[STAR],{1:0,2:8,3:16}[STAR])
def limb(bone_a,bone_b,t,hw,th,mat,W,tone,off=.004):   # a band round an arm, fitted to its flesh
    A,B=J[bone_a],J[bone_b];d=n_(B-A);c=A+(B-A)*t;ii=used[(np.abs((P0[used]-c)@d)<.028)&(np.linalg.norm(P0[used]-c,axis=1)<.13)&(W0[used][:,Bn.index(bone_a)]>.3)];q=P0[ii]-c;u=n_(np.cross(d,[0,0,1.]));v=np.cross(d,u);an=np.arctan2(q@v,q@u);ra_=np.hypot(q@v,q@u);aa=np.linspace(-np.pi,np.pi,41)[:-1];o=np.argsort(an);rr=np.interp(aa,np.r_[an[o]-6.283,an[o],an[o]+6.283],np.r_[ra_[o]]*0+0 if 0 else np.r_[ra_[o],ra_[o],ra_[o]]);rr=np.maximum(nd.gaussian_filter1d(rr,2,mode='wrap'),nd.maximum_filter1d(rr,5,mode='wrap')*.97)
    hoop.up=d;hoop(c+(np.cos(aa)*(rr+off))[:,None]*u+(np.sin(aa)*(rr+off))[:,None]*v,hw,th,mat,W,tone,uvs=3.);hoop.up=None
for s in 'LR':
    lo,ha=f'arm_{s}_02',f'hand_{s}'
    limb(lo,ha,.80,.055,.007,'silk|leather',lo,G_(88,56,36) if STAR<3 else G_(66,40,30))
    if STAR>1:limb(lo,ha,.66,.008,.011,'metal|gold',lo,L['metal']);limb(lo,ha,.94,.008,.011,'metal|gold',lo,L['metal'])
    if STAR>2:limb(f'arm_{s}_01',lo,.50,.018,.008,'metal|gold',f'arm_{s}_01',L['metal']);limb(f'arm_{s}_01',lo,.58,.005,.008,'metal|gold',f'arm_{s}_01',L['metal'])
# leather and beaten metal
n=512;b1=nd.gaussian_filter(rng.normal(size=(n,n)),2,mode='wrap');b1/=b1.std();b2=nd.gaussian_filter(rng.normal(size=(n,n)),14,mode='wrap');b2/=b2.std();b3=nd.gaussian_filter(rng.normal(size=(n,n)),.8,mode='wrap');b3/=b3.std()
save(np.clip(.80+.05*b1+.10*b2+.03*b3,0,1)[...,None]*np.ones(3),'leather-c.png');h=.8*b1+.4*b3+2*b2;gx,gy=np.gradient(h,axis=1)*.22,np.gradient(h,axis=0)*.22;z=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),'leather-n.png')
from scipy.spatial import cKDTree as KD
pt=rng.random((420,2))*n;pt=np.vstack([pt+[i*n,j*n] for i in (-1,0,1) for j in (-1,0,1)]);dd=KD(pt).query(np.stack(np.meshgrid(np.arange(n),np.arange(n)),-1).reshape(-1,2))[0].reshape(n,n);h=np.minimum(dd,16)**2/16*.16;gx,gy=np.gradient(h,axis=1),np.gradient(h,axis=0);z=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),'beaten-n.png');tar=smooth(b2,.2,1.8);save(np.stack([.95-.35*tar+.03*b3,.93-.38*tar+.03*b3,.90-.36*tar+.03*b3],-1),'beaten-c.png')
FG.tex['leather']=dict(c='leather-c.png',n='leather-n.png',rough=.62,metal=0,size=256);FG.tex['gold']=dict(c='beaten-c.png',n='beaten-n.png',rough=.36,metal=1,size=256)
# ------------------------------------------------------------------ horns: ringed at the root, worn smooth at the point
n=512;V,U=np.mgrid[0:n,0:n]/n;y=V*1.;ph=y*26+.35*np.sin(U*6.283)+.18*np.sin(U*12.566+1);saw=(ph%1);ringy=smooth(saw,0,.75)*smooth(1-saw,0,.12)*(1-smooth(y,.45,.80));st=nd.gaussian_filter(rng.normal(size=(n,n)),(30,.8),mode='wrap');st/=st.std();mt=nd.gaussian_filter(rng.normal(size=(n,n)),10,mode='wrap');mt/=mt.std()
hc=(.66+.30*ringy+.07*st+.09*mt)[...,None]*np.array([1.,.97,.92]);hc*=(1-.40*np.exp(-((saw-.02)/.06)**2)*(1-smooth(y,.45,.85)))[...,None];save(hc,'horn-c.png');h=3.2*ringy+.22*st+.4*mt;gx,gy=np.gradient(h,axis=1)*.55,np.gradient(h,axis=0)*.75;z=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),'horn-n.png');FG.tex['horn']=dict(c='horn-c.png',n='horn-n.png',rough=.46,metal=0,size=256)
hs=L['hs'];cards_=[];horns=[]
for w in (1,-1):
    b=hd((w*.060,ey+.050,.075));sc_=hs*K
    pts=[b]+[b+np.array([w*x,y,z])*sc_ for x,y,z in ([(.06,.0,-.01),(.13,-.02,-.015),(.20,-.015,.0),(.245,.05,.03),(.235,.13,.06),(.165,.185,.085)] if STAR>1 else [(.03,.02,-.01),(.075,.03,-.01),(.105,.07,.005),(.10,.13,.03),(.06,.165,.05)])]
    from scipy.interpolate import CubicSpline as CS
    kn=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))];C=CS(kn/kn[-1],pts)(np.linspace(0,1,54));C=nd.gaussian_filter1d(C,1.5,axis=0,mode='nearest');t=np.linspace(0,1,54);R=(.042 if STAR>1 else .034)*K*(.82+.18*hs)*(1-t)**.62*(1-.12*t)+.0022;R[0]*=1.06
    P_,F_,U_,N_=tube(C,R,24,lambda v,a:.05*(1-smooth(v,.4,.75))*np.sin(v*26*6.283)*.5,flat=.90);v=U_[:,1:];col=(L['horn']*(1-smooth(v,.55,.95))+L['end']*smooth(v,.55,.95))*(.62+.55*smooth(v,0,.16))*1.18;FG.put('silk|horn',P_,F_,U_,'head',col,N_);horns.append((P_,F_))
    for v0 in {1:(),2:(.10,),3:(.10,.36,.44)}[STAR]:
        i=int(v0*53);Tn=n_(C[i+1]-C[i-1]);u=n_(np.cross(Tn,[0,1,.1]));vv=np.cross(Tn,u);aa=np.linspace(0,2*np.pi,33)[:-1];hoop.up=Tn;hoop(C[i]+(R[i]*1.03)*(np.cos(aa)[:,None]*u+.9*np.sin(aa)[:,None]*vv),.011 if v0<.4 else .005,.006,'metal|gold','head',L['metal'],uvs=2.);hoop.up=None
    if STAR==3:i=46;P_,F_,U_,N_=tube(np.vstack([C[i:],C[-1]+(C[-1]-C[-4])*.5]),np.r_[R[i]*1.0+.004,R[i:]*1.10+.0018],20);FG.put('metal|gold',P_,F_,U_*[1,2],'head',L['metal'],N_)
# ------------------------------------------------------------------ hair
atlas('hair');FG.tex['hair']=dict(c='hair-c.png',n='hair-n.png',rough=.58,metal=0,mask=1,size=768,bumps=384)
fur_n=512;fx=rng.random((9000,2))*fur_n;im=Image.new('L',(fur_n*2,fur_n*2),90);dr=ImageDraw.Draw(im)
for i,(x,y) in enumerate(fx):
    ln=rng.uniform(26,60);x*=2;y*=2;dx=rng.normal()*9;c=int(np.clip(70+130*i/9000+rng.normal()*25,20,250))
    for ox in (-1024,0,1024):
        for oy in (-1024,0):dr.line([(x+ox,y+oy),(x+ox+dx*.4,y+oy+ln*.5),(x+ox+dx,y+oy+ln)],fill=c,width=2)
fa=np.asarray(im.resize((fur_n,fur_n),Image.LANCZOS)).astype(float)/255;save((.35+.75*fa)[...,None]*np.ones(3),'fur-c.png');gx=np.gradient(fa,axis=1)*3;gy=np.gradient(fa,axis=0)*1.5;z=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),'fur-n.png');FG.tex['fur']=dict(c='fur-c.png',n='fur-n.png',rough=.75,metal=0,size=256)
tree=bvh(P0,F_all);HP=[]
def grow(mask_fn,every,flow_fn,len_fn,wid,W=None,hard=0,**k):
    m=mask_fn;p,f,b=scatter(P0,F_all,m,every,seed=rng.integers(1e6));s=np.einsum('ij,ijk->ik',b,S0[F_all[f]]);nr=n_(np.einsum('ij,ijk->ik',b,Nall[F_all[f]]));w=np.einsum('ij,ijk->ik',b,W0[F_all[f]]);fl=flow_fn(s,nr);le=len_fn(s);le=np.broadcast_to(le,len(s)).astype(float)
    mix=np.clip(rng.beta(1.3,2.6,len(s)),0,1)[:,None];tone=L['hair']*(1-mix)+L['tip']*mix;P,F,N,U,C,r=cards(p,nr,fl,le,np.full(len(s),wid),tone*1.55,tree,seed=int(rng.integers(1e6)),**k)
    if W is not None:w=np.repeat(FG.bone(W,1),len(s),0)
    FG.put('hide|hair',P,F,U,w[r],C,N);print(len(s),'locks',flush=True)
Hs,Hb,mo=hair_at(S0,Nall);only=np.zeros(len(P0));only[used]=1;Hs=Hs*only;Hb=Hb*only
xs=np.abs(S0[:,0])
def combed(s,n):    # back from the brow, away from a rough parting, then down
    x=s[:,0];top=smooth(s[:,1],ey+.05,.92);fr=smooth(s[:,2],.02,.12);f=np.c_[np.sign(x+1e-4)*(.35+.9*fr)*(.4+3*np.minimum(np.abs(x),.1)/.1*.5),-.55-.5*(1-top)+.35*fr*top,-.9*top-.25-.2*(s[:,1]<ey)];f+=.55*np.c_[nz(s,22),nz2(s,22)*.5,nz(s+3,22)*.5];f-=n*np.einsum('ij,ij->i',f,n)[:,None]*.9;return n_(f)
sc=Hs*(S0[:,1]>.655);mn=Hs*(S0[:,1]<=.675)
ln=L['mane'];kinds=lambda k:dict(kind=k)
grow(sc,.0165,combed,lambda s:ln*(.42+.75*smooth(-s[:,2],-.06,.03))*(1-.35*smooth(s[:,1],.86,.93)),.031,seg=6,lift=.16,grav=.55,gap=.016,wave=.5,kind=0)
grow(sc*(1-smooth(S0[:,1],.885,.905)),.028,combed,lambda s:ln*(.46+.8*smooth(-s[:,2],-.06,.03))*(1-.3*smooth(s[:,1],.86,.93)),.026,seg=6,lift=.4,grav=.55,gap=.028,wave=.8,kind=1)
down=lambda s,n:n_(np.c_[.5*s[:,0]*4+.35*nz(s,16),-1+.25*nz2(s,16),-.25*np.ones(len(s))])
grow(mn,.0215,down,lambda s:ln*(.75+.25*smooth(s[:,1],.45,.6)),.038,seg=5,lift=.4,grav=.45,gap=.014,wave=.5,kind=0)
grow(mn,.040,down,lambda s:ln*(.8+.3*smooth(s[:,1],.45,.6)),.030,seg=5,lift=.7,grav=.5,gap=.03,wave=.8,kind=1)
bl=L['beard'];jw=Hb*(S0[:,1]<.80)*(1-np.clip(mo*2,0,1))
def beard(s,n):f=np.c_[s[:,0]*(3 if STAR<3 else 1.5),-1.1*np.ones(len(s)),.55*smooth(s[:,2],.06,.13)-.15];f+=.30*np.c_[nz(s,30),nz2(s,30)*.4,nz(s+2,30)*.6];return n_(f)
fall=lambda s:bl*(.42+.58*smooth(s[:,2],.055,.135)*smooth(.775-s[:,1],0,.045))+.022
grow(jw,.0112,beard,fall,.022 if STAR<3 else .027,W='head',seg=6 if STAR>1 else 5,lift=.50,grav=.55,gap=.010,wave=.5,kind=0)
grow(jw,.0165,beard,lambda s:fall(s)*1.02,.022 if STAR<3 else .028,W='head',seg=6 if STAR>1 else 5,lift=.85,grav=.55,gap=.022,wave=.9,kind=1 if STAR==1 else 2)
grow(np.clip(mo*1.6,0,1)*only,.0060,lambda s,n:n_(np.c_[np.sign(s[:,0])*.75,-.9*np.ones(len(s)),.30*np.ones(len(s))]),lambda s:(.030+.6*np.abs(s[:,0]))*1,.012,W='head',seg=4,lift=.12,grav=.8,gap=.006,kind=3)
bx=np.interp(xs,[.010,.028,.042,.052],[ey+.0175,ey+.0235,ey+.0245,ey+.018]);bw=np.exp(-((S0[:,1]-bx)/.0055)**4)*(xs>.009)*(xs<.054)*(S0[:,2]>.08)*only
grow(bw,.0034,lambda s,n:n_(np.c_[np.sign(s[:,0])*1.,.30-14*np.maximum(np.abs(s[:,0])-.028,0),.1*np.ones(len(s))]),lambda s:.020*(1 if STAR<3 else 1.5),.011,W='head',seg=3,lift=.35,grav=.15,gap=.003,kind=3)
# legs: a coat that lies down the limb and feathers over the hoof
for s,w,Pn,Fn,Nn,Wn,tt,dk,toe,fet in legs:
    lt=bvh(Pn,Fn);p,f,b=scatter(Pn,Fn,((Pn[:,1]<HEM+.05)&(tt<.999)).astype(float)*(tt>.12),.0195,seed=int(rng.integers(1e6)));u=np.einsum('ij,ij->i',b,tt[Fn[f]]);nr=n_(np.einsum('ij,ijk->ik',b,Nn[Fn[f]]));ww=np.einsum('ij,ijk->ik',b,Wn[Fn[f]]);fea=smooth(u,.86,.95);le=.075*(1-.35*smooth(u,.6,.8))+.045*fea;fl=n_(np.c_[.25*nz(p,14),-1*np.ones(len(p)),-.25+.55*fea+.2*nz2(p,14)])
    mix=np.clip(rng.beta(1.2,3.,len(p)),0,1)[:,None];tn=(L['fur']*(1-mix)+L['tip']*mix*.8)*(1-smooth(u,.55,.9)*(.35 if STAR<3 else .2))[:,None];P,F,N,U,C,r=cards(p,nr,fl,le,np.full(len(p),.034),tn*1.5,lt,seed=int(rng.integers(1e6)),seg=3,lift=.32,grav=.35,gap=.007,kind=3,vary=.2);FG.put('hide|hair',P,F,U,ww[r],C,N);print(len(p),'leg locks',flush=True)
# tail
tb=np.array([X0,wy-.03,ce[2]-waist(np.array([np.pi]))[0]-.03]);tp=bez([tb,tb+[.01,-.10,-.14],tb+[.05,-.42,-.10],tb+[.09,-.62,-.17]],30);tR=np.linspace(.024,.012,30);P,F,U,N=tube(tp,tR,12);FG.put('hide|fur',P,F,U*[1,6],'drape',L['fur']*.8,N)
p=np.repeat(tp[20:],7,0)+rng.normal(size=(70,3))*.006;nr=n_(rng.normal(size=(70,3))*[1,.2,1]);P,F,N,U,C,r=cards(p,nr,np.tile([0,-1.,-.1],(70,1)),np.full(70,.17),np.full(70,.040),np.tile(L['hair']*1.4,(70,1)),None,seed=3,seg=5,lift=.30,grav=.4,wave=.5,kind=0);FG.put('hide|hair',P,F,U,'drape',C,N)
# a bull's ears: a soft cup, furred outside
if STAR>1:
    for w in (1,-1):
        e0=hd((w*.068,ey+.004,.040));dr_=n_(np.array([w*1.,-.28,.06]));ln_=.150*K*.8;up=n_(np.array([w*.25,1.,.10]));up=n_(up-dr_*(up@dr_));fw=np.cross(dr_,up)*w;fw*=np.sign(fw[2]);P=[];nu,nv=22,15
        for i in range(nu):
            t=i/(nu-1);hw=.048*K*.8*np.sin(np.pi*np.clip(t*.86+.10,0,1))**.75*(1-t**6*.9);cen_=e0+dr_*ln_*t+up*(-.030*t*t)
            for j in range(nv):q=j/(nv-1)*2-1;P.append(cen_+up*hw*q*(1-.0*q)+fw*(-.026*(1-q*q)*(1-.45*t)+.006*np.sin(q*9+t*7)*t))
        P=np.array(P);F=[]
        for i in range(nu-1):
            for j in range(nv-1):k=i*nv+j;F+=[(k,k+1,k+nv),(k+1,k+nv+1,k+nv)]
        F=np.array(F);N=normals(P,F);
        if (N@fw).mean()<0:F=F[:,::-1];N=-N
        q=np.tile(np.linspace(-1,1,nv),nu);t=np.repeat(np.linspace(0,1,nu),nv);inn=L['skin']*[.92,.68,.62];ci=inn*(.50+.5*np.abs(q)+.12*np.sin(q*14))[:,None]*(.6+.5*t)[:,None];FG.put('hide|fur',P+N*.0012,F,np.c_[t*1.2,q*.5],'head',np.clip(ci*1.05,0,1),N);FG.put('hide|fur',P-N*.0012,F[:,::-1],np.c_[t*2,q],'head',L['fur']*1.1,-N)
        et=bvh(P,F);ii=rng.integers(0,len(P),46);nn=-N[ii];fl=np.tile(dr_,(46,1))+[0,-.15,0];P2,F2,N2,U2,C2,r=cards(P[ii],nn,fl,np.full(46,.050),np.full(46,.018),np.tile((L['fur']*.6+L['tip']*.4)*1.4,(46,1)),None,seed=5,seg=3,lift=.22,grav=.12,kind=3);FG.put('hide|hair',P2,F2,U2,'head',C2,N2)
FG.out()
