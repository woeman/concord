# The four of them under one cloak of black feathers, with the gate-posts of the underworld on their backs (run by gallu.py)
SK=bw[m_];PV,PN=bv[m_],bn[m_];y_=PV[:,1];ar_=ARM[m_];HD=(y_[bi_].min(1)>.9)&(ar_[bi_].max(1)<.06);LG=y_[bi_].max(1)<.70;AR=ar_[bi_].min(1)>.7
FG.put('hide|clay',PV,bi_,buv,SK,np.ones(3),PN);bix=P.B.index
def swap(W,names):      # the same weights on another figure's bones
    O=np.zeros_like(W);left=1-sum(W[:,bix(a)] for a,b in names);
    for a,b in names:O[:,bix(b)]+=W[:,bix(a)]
    O[:,bix('spine_03' if 'neck_01' in dict(names) else 'hips')]+=np.maximum(left,0);return O
for k in range(3):
    hw=swap(SK,[('neck_01',f'neck_{k+2}'),('head',f'head_{k+2}'),('jaw',f'head_{k+2}')]) if False else None
    H_=SK.copy();O=np.zeros_like(H_);O[:,bix(f'neck_{k+2}')]=H_[:,bix('neck_01')];O[:,bix(f'head_{k+2}')]=H_[:,bix('head')]+H_[:,bix('jaw')];O[:,bix('spine_03')]=np.maximum(1-O.sum(1),0)
    rot=moved(k,PN)-moved(k,np.zeros(3));FG.put('hide|clay',upper(k,PV),bi_[HD],buv,O,np.ones(3)*(.93+.05*k),rot)
    O=np.zeros_like(H_)
    for S in 'LR':
        for i in (1,2):O[:,bix(f'leg{k+2}_{S}_{i}')]=H_[:,bix(f'leg_{S}_0{i}')]
        O[:,bix(f'leg{k+2}_{S}_3')]=H_[:,bix(f'leg_{S}_03')]+H_[:,bix(f'toe_{S}')]
    O[:,bix('hips')]=np.maximum(1-O.sum(1),0);FG.put('hide|clay',moved(k,PV),bi_[LG],buv,O,np.ones(3)*(.86+.05*k),rot)
# coals in the sockets, and claws on every toe and finger
FG.tex['coal']=dict(rough=.5,metal=0,glow=[1.,.30,.05]);cv,cf=boss(.0125*P.head,60,1.)
for k in range(-1,3):
    for e in EYE:c=e+[0,.001,-.004];FG.put('silk|coal',(upper(k,cv+c) if k>=0 else cv+c),cf,None,'head' if k<0 else f'head_{k+2}',np.ones(3))
CLAW=G_(120,98,74)
for S,m in (('L',1),('R',-1)):
    f=(y_<.055)&(PV[:,0]*m>0);Q=PV[f];fr=Q[Q[:,2]>Q[:,2].max()-.085];xs=np.linspace(fr[:,0].min()+.014,fr[:,0].max()-.014,5)
    for x in xs:
        q=fr[np.abs(fr[:,0]-x)<.013]
        if not len(q):continue
        t=q[q[:,2].argmax()];a=np.array([x,.030,t[2]-.014]);C=bez([a,a+[0,.014,.030],a+[0,-.004,.058],a+[0,-.026,.068]],6);R=np.array([.0135,.0130,.0108,.0078,.0045,.0008])
        for k in range(-1,3):X,F,U,N=tube(C if k<0 else moved(k,C),R,7);FG.put('silk|horn',X,F,U,f'leg_{S}_03' if k<0 else f'leg{k+2}_{S}_3',CLAW,N)
    for f_n in ('index','fist'):
        a,b=J[f'{f_n}_{S}_2'],J[f'{f_n}_{S}_3'];d=n_(b-a)
        for o in ((0,) if f_n=='index' else (-.030,0,.030)):
            g=M0.hand[S]['g'];q=b+d*.045+g*o;X,F,U,N=tube(bez([q,q+d*.03+M0.hand[S]['p']*-.004,q+d*.05+M0.hand[S]['p']*.010],5),np.array([.0095,.009,.0068,.004,.0006]),6);FG.put('silk|horn',X,F,U,f'{f_n}_{S}_3',CLAW,N)
now('four')
# ------------------------------------------------------------------ feathers: four on one sheet, black with a brown edge
def plume_sheet(n=768):
    r=np.random.default_rng(6);w=n//4;A=np.zeros((n,n));C=np.zeros((n,n));HH=np.zeros((n,n));v=np.linspace(0,1,n)[:,None]
    for k in range(4):
        x=np.linspace(-1,1,w)[None];half=(.86*smooth(v,-.05,.16)*(1-smooth(v,.62,1.03)**1.5))+.02;ph=v*46+np.abs(x)*(-9.);g=nd.gaussian_filter1d(r.normal(size=(n,1)),3,axis=0);g/=g.std();edge=half*(1-.05*np.abs(g));a=(np.abs(x)<edge)*1.
        for _ in range(5):      # splits, where the barbs have parted
            s=r.choice([-1,1]);v0=r.uniform(.25,.9);d=(v-v0)-(-.17)*(np.abs(x))*-1*.9;a=np.where((np.abs(d)<.010*np.abs(x)/np.maximum(half,.05))&(x*s>.12),0,a)
        b=.5+.5*np.sin(ph*6.283*.62+1.3*np.sin(v*19+k));q=np.exp(-(x/.055)**2);fade=smooth(np.abs(x)/np.maximum(half,.03),.55,1.05);c=.46+.13*b+.30*fade+.55*q+.22*smooth(v,.55,1.);A[:,k*w:(k+1)*w]=a;C[:,k*w:(k+1)*w]=c;HH[:,k*w:(k+1)*w]=1.6*b+5*q-3*(x/np.maximum(half,.05))**2*half
    gx,gy=np.gradient(HH,axis=1)*.42,np.gradient(HH,axis=0)*.42;z=1/np.sqrt(1+gx**2+gy**2);C=np.clip(C,0,1)[...,None];save(np.dstack([np.clip(C*np.array([1,.97,.93]),0,1),A]),'plume-c.png');save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),'plume-n.png');FG.tex['plume']=dict(c='plume-c.png',n='plume-n.png',rough=.66,metal=0,mask=1,size=768,bumps=512)
plume_sheet()
def feathers(pt,dn,nr,L,w,W,tone,seed,rows=5,lift=.0,curl=.16):
    r=np.random.default_rng(seed);n=len(pt);L=np.broadcast_to(L,(n,))*r.uniform(.86,1.14,n);w=np.broadcast_to(w,(n,))*r.uniform(.88,1.12,n);dn=n_(dn+.10*r.normal(size=(n,3)));lat=n_(np.cross(dn,nr)+0*dn);nr=n_(np.cross(lat,dn));lat=n_(lat+nr*(.22*r.normal(size=(n,1))));ts=np.linspace(0,1,rows);P_=[];N_=[];U=[];C=[];T=np.broadcast_to(np.asarray(tone,float),(n,3))*(1+.13*r.normal(size=(n,1)));k=r.integers(0,4,n)
    for t in ts:
        for x in (-1,0,1):P_.append(pt+dn*(L*t)[:,None]+lat*(x*w*.5)[:,None]+nr*((lift*t+curl*t*t-.05*t)*L+(.10*(1-abs(x)))*w)[:,None]);N_.append(n_(nr+lat*x*.42-dn*(curl*t*.8)));U.append(np.c_[(k+.5+x*.48)/4,np.full(n,.004+t*.992)]);C.append(T*(.34+.66*smooth(t,.05,.62)))
    m=rows*3;S=lambda A:np.array(A).transpose(1,0,2).reshape(n*m,-1);F=np.array([q for i in range(rows-1) for j in (0,1) for q in ((i*3+j,i*3+j+1,i*3+3+j),(i*3+j+1,i*3+4+j,i*3+3+j))]);P_,N_=S(P_),S(N_);F=(F[None]+np.arange(n)[:,None,None]*m).reshape(-1,3);fn=np.cross(P_[F[:,1]]-P_[F[:,0]],P_[F[:,2]]-P_[F[:,0]])
    if (fn*N_[F[:,0]]).sum()<0:F=F[:,::-1]
    FG.put('silk|plume',P_,F,S(U),np.repeat(W,m,0),np.clip(S(C),0,1),N_)
def cw(a,t):      # which strands of the cloak carry a place on it
    a=np.asarray(a)%(2*np.pi);f=a/(2*np.pi)*NC;i=np.floor(f).astype(int);u=f-i;u=u*u*(3-2*u);t=np.broadcast_to(t,a.shape);top=1-smooth(t,.10,.26);lo=smooth(t,.46,.70);W=np.zeros((len(a),len(P.B)))
    for c,w in ((i%NC,1-u),((i+1)%NC,u)):
        for n,q in ((1,1-lo),(2,lo)):np.add.at(W,(np.arange(len(a)),[bix(f'cloak_{z}_{n}') for z in c]),w*q*(1-top))
    W[:,bix('spine_03')]+=top;return W
def around(a,t,e=.01):p=cloak(a,t);dn=n_(cloak(a,t+e)-cloak(a,t-e));da=n_(cloak(a+e,t)-cloak(a-e,t));nr=n_(np.cross(dn,da));nr*=np.sign((nr*(p-[0,0,CZ])*[1,.0,1]).sum(-1,keepdims=True)+1e-9);return p,dn,nr
GAP=lambda t:np.interp(t,[0,.12,.3,1],[.34,.22,.24,.36])      # how far the cloak stands open in front, in radians
FEA=G_(27,26,30);FEB=G_(66,56,49)
SET=[(.075,.20,.082,.0),(.15,.23,.090,.0),(.235,.27,.098,.0),(.32,.32,.108,.0),(.41,.37,.116,.0),(.50,.42,.124,.02),(.59,.46,.130,.03),(.68,.50,.136,.05),(.77,.52,.140,.07),(.86,.50,.142,.09)]
for i,(t,L,w,lf) in enumerate(SET):
    q=np.linspace(0,2*np.pi,400);p=cloak(q,t);k=tidy(p);n=int(k[-1]/(w*.50));a=np.interp((np.arange(n)+.5*(i%2))/n*k[-1],k,q);a=a[(np.minimum(a,2*np.pi-a)>GAP(t))];r=np.random.default_rng(i);t_=t+r.normal(size=len(a))*.014;p,dn,nr=around(a,t_);out=np.minimum(np.abs(np.sin(a)),1);edge=np.exp(-((np.minimum(a,2*np.pi-a)-GAP(t))/.10)**2);dn=n_(dn+nr*(.05+.10*t*out)[:,None]);feathers(p+nr*(.012+.004*(i%2)),dn,nr,L*(1+.10*out+.06*edge),w,cw(a,np.minimum(t_+.12,1)),FEA*(1.+.05*i)*.9+FEB*.10*i/9,i,5 if i<4 else 6,.04+lf)
# a ruff where the cloak lies on their shoulders
a=np.linspace(.42,2*np.pi-.42,58);p,dn,nr=around(a,.02);feathers(p+nr*.01,n_(dn+nr*.75),n_(nr-dn*.4),.17,.070,cw(a,.0),FEA*1.1,31,5,.1,.30)
# what the cloak hides: a dark lining with coals glowing through it
def coals(r,g):n=512;d,k=crazed(r,n,60);return np.clip(.10+.05*g(8),0,1)[...,None]*np.array([1,.8,.7]),4*np.minimum(d/6,1)
tile('coals',FG.tex,coals,512,128,.95,.3,two=1);rr=np.random.default_rng(3);d_,_k=crazed(rr,512,60);gm=nd.gaussian_filter(rr.normal(size=(512,512)),34,mode='wrap');gm/=gm.std();e_=np.exp(-(d_/3.2)**2)*smooth(gm,-.2,1.1)+.12*smooth(gm,.2,1.6);save(np.stack([e_,e_**1.6*.50,e_**3*.15],-1),'coals-e.png');FG.tex['coals'].update(e='coals-e.png',es=256);FG.tex['coals'].pop('n')
A_=np.linspace(0,2*np.pi,49);T_=np.linspace(.02,.93,12);g_a,g_t=np.meshgrid(A_,T_);p,dn,nr=around(g_a.ravel(),g_t.ravel());m=49;F=np.array([q for i in range(11) for j in range(48) for q in ((i*m+j,i*m+j+1,i*m+m+j),(i*m+j+1,i*m+m+1+j,i*m+m+j))]);mid=np.minimum(g_a.ravel(),2*np.pi-g_a.ravel());F=F[(mid[F].min(1)>.16)|(g_t.ravel()[F].min(1)<.0)]
X=p-nr*.012;N=normals(X,F);F=F if (N*nr).sum()>0 else F[:,::-1];FG.put('silk|coals',X,F,np.c_[g_a.ravel()*1.1,g_t.ravel()*2.2],cw(g_a.ravel(),g_t.ravel()),np.ones(3),nr)
# and under that a trunk for all four, so that no light shows between them when the cloak swings wide
A_=np.linspace(0,2*np.pi,25);Y_=np.array([.60,.62,.80,1.0,1.2,1.32,1.40,1.43]);RX=np.array([0,.26,.33,.36,.42,.40,.24,0]);p=np.array([[np.sin(a)*r_,y,-.10+np.cos(a)*r_*.78] for y,r_ in zip(Y_,RX) for a in A_]);F=np.array([q for i in range(7) for j in range(24) for q in ((i*25+j,i*25+j+1,i*25+25+j),(i*25+j+1,i*25+26+j,i*25+25+j))]);N=n_(p-[0,1.03,-.10]);F=F if (normals(p,F)*N).sum()>0 else F[:,::-1];k=smooth(p[:,1],.98,1.22)[:,None];FG.put('silk|coals',p,F,np.c_[np.tile(A_,8)*1.1,p[:,1]*2.6],W1('spine_03')*k+W1('hips')*(1-k),np.ones(3)*.8,N)
# the front: smaller feathers over the first one's body, under a long strap of gold
def fz(y):return np.interp(y,[.50,.75,.95,1.1,1.25,1.40,1.52],[.33,.30,.265,.25,.265,.265,.20])
def frontw(y):
    y=np.asarray(y);W=np.zeros((len(y),len(P.B)));up=smooth(y,1.10,1.28);lo=smooth(-y,-1.02,-.80);W[:,bix('spine_03')]=up;W[:,bix('hips')]=(1-up)*(1-lo);W[:,bix('cloak_0_1')]=0;W[:,bix('hips')]+=lo*.25;W[:,bix('cloak_0_2')]+=lo*.75;return W
for i,y in enumerate(np.arange(.80,1.40,.082)):
    wd=np.interp(y,[.8,1.1,1.46],[.31,.27,.20]);n=max(3,int(2*wd/.058));x=np.linspace(-wd,wd,n)+(.029 if i%2 else 0);z=fz(np.full(n,y))-.28*x**2*3.2;nr=n_(np.c_[x*2.1,np.full(n,.1),np.ones(n)]);feathers(np.c_[x,np.full(n,y),z],np.tile([0,-1.,.05],(n,1)),nr,np.interp(y,[.8,1.4],[.34,.20]),.088,frontw(np.full(n,y-.08)),FEA*1.02,50+i,5,.03,.05)
GD=G_(150,104,52);ys=np.linspace(1.43,.36,40);wd=np.interp(ys,[.36,.48,1.2,1.36,1.43],[.030,.046,.052,.066,.100]);X=[];u=np.linspace(-1,1,7)
for y,w_ in zip(ys,wd):
    for x in u:X.append([x*w_,y,fz(y)+.050+(.012*(1-x*x))+.010*(abs(x)>.9)])
X=np.array(X);F=np.array([q for i in range(39) for j in range(6) for q in ((i*7+j,i*7+7+j,i*7+j+1),(i*7+j+1,i*7+7+j,i*7+8+j))]);N=normals(X,F);W_=frontw(X[:,1]);FG.put('metal|engraved',X,F,np.c_[np.tile(u*.10,40),np.repeat(ys,7)*2.],W_,GD,N)
for e in (0,6):SM.bead(X[e::7],.0068,'metal|metal',GD*1.1,W_[e::7],7,False)
for i,y in enumerate(np.linspace(.50,1.33,12)):v_,f_b=boss(.0135,40,.8);FG.put('metal|metal',v_[:,[0,2,1]]+[0,y,fz(y)+.066],orient(v_[:,[0,2,1]],f_b),v_[:,:2]*9,frontw(np.array([y]))[0],GD*1.15)
# the belt with its great ring, and the collar with chains of rings at either side
RG=lambda c,ax,rad,r_,W,tone,sq=1.:(lambda A,u,v:SM.bead(np.asarray(c)+np.cos(A)[:,None]*u*rad+np.sin(A)[:,None]*v*rad*sq,r_,'metal|metal',tone,np.repeat(W[None],25,0),8,True,step=.016))(np.linspace(0,2*np.pi,25),n_(np.cross(ax,[0,1,.01])),n_(np.cross(n_(np.cross(ax,[0,1,.01])),ax)))
yb=1.06;hw_=frontw(np.array([yb]))[0]
for dy in (-.026,.026):x=np.linspace(-.30,.30,21);SM.bead(np.c_[x,np.full(21,yb+dy),fz(yb)+.055-.9*x**2],.0125,'metal|metal',GD*.9,np.repeat(hw_[None],21,0),8,False)
RG([0,yb,fz(yb)+.082],[0,0,1.],.060,.0135,hw_,GD*1.15)
for m in (-1,1):
    RG([m*.105,yb,fz(yb)+.066],[m*.25,0,1.],.040,.0105,hw_,GD);w3=W1('spine_03')
    C=curve([[m*.085,1.40,.290],[m*.16,1.325,.315],[m*.26,1.33,.27],[m*.36,1.42,.12]],60);k=tidy(C);n=6
    for i in range(n):s=(i+.5)/n*k[-1];p=np.array([np.interp(s,k,C[:,j]) for j in range(3)]);q=np.array([np.interp(min(s+.02,k[-1]),k,C[:,j]) for j in range(3)]);d=n_(q-p+1e-6);o=n_(np.cross(d,[0,0,1] if i%2 else [0,1,.4]));A=np.linspace(0,2*np.pi,15);SM.bead(p+np.cos(A)[:,None]*d*.042+np.sin(A)[:,None]*o*.030+[0,0,.02],.0105,'metal|metal',GD*(1.05 if i%2 else .9),np.repeat(w3[None],15,0),7,True,step=.017)
SM.bead(np.array([cloak(q,.035)+[0,.0,.02*np.cos(q)] for q in np.linspace(-.50,.50,15)]),.020,'metal|metal',GD,np.repeat(W1('spine_03')[None],15,0),8,False)
now('cloaked')
# ------------------------------------------------------------------ the gate-posts: a carved face on each side, a battlement on top
def post_sheet(w=256,h=1024):
    r=np.random.default_rng(9);y,x=np.mgrid[:h,:w];u=(x+.5)/w*2-1;v=(y+.5)/h;H=np.zeros((h,w));fr=np.maximum(smooth(np.abs(u),.70,.78),0);H=fr*1.
    for a in (.0,.115,.30,.50,.70,.90,.985):H=np.maximum(H,np.exp(-((v-a)/.013)**4))
    def star(cx,cy,R):a=np.arctan2((v-cy)*h/w*2,u-cx);q=np.hypot(u-cx,(v-cy)*h/w*2);return ((q<R*(.62+.38*np.cos(8*a)))&(q>R*.18)|(q<R*.10))*1.
    H=np.maximum(H,star(0,.208,.62));H=np.maximum(H,star(0,.60,.62));q=np.random.default_rng(4)
    for c0,c1 in ((.325,.485),(.725,.885)):      # rows of wedge marks: a pattern, not writing that says anything
        for row in np.linspace(c0+.015,c1-.015,5):
            for cx in np.linspace(-.52,.52,5):
                an=q.choice([0,np.pi/2,.8]);L=q.uniform(.16,.24);dx,dy=u-cx,(v-row)*h/w*2;s=dx*np.cos(an)+dy*np.sin(an);t=-dx*np.sin(an)+dy*np.cos(an);H-=.75*((np.abs(t)<.085*(1-np.clip((s+L*.6)/(1.6*L),0,1))+.012)&(s>-L*.6)&(s<L))*1.
    H=nd.gaussian_filter(np.maximum(H,.0-.8),1.3);g=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(h,w)),s_));H+=.05*g(3)-.35*smooth(g(9),1.4,2.4);gx,gy=np.gradient(H,axis=1)*3.6,np.gradient(H,axis=0)*3.6;z=1/np.sqrt(1+gx**2+gy**2);lo=np.clip(nd.gaussian_filter(H,9)-H,-.5,.8)[...,None];c=np.array([.78,.52,.28])*(.80+.28*np.clip(H,-.4,1))[...,None]*(1-.75*np.clip(lo,0,1)*[.9,1.,1.05])*(1+.06*g(5)+.07*g(26))[...,None];save(np.clip(c,0,1),'post-c.png');save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),'post-n.png');FG.tex['post']=dict(c='post-c.png',n='post-n.png',rough=.60,metal=.7,size=768,bumps=640)
post_sheet()
def slab(o,ax,u,v,prof,uvb,W,tone,mat='metal|post'):      # a square post by its half-widths along the axis: (along, half width)
    P_=[];U=[];F=[];N=[]
    for (ca,sa) in ((1,0),(0,1),(-1,0),(0,-1)):
        n1=u*ca+v*sa;t1=np.cross(ax,n1);i0=len(P_)
        for a,hw in prof:
            for x in (-1,1):P_.append(o+ax*a+n1*hw+t1*x*hw);U.append(((x*.5+.5),1-(a-uvb[0])/(uvb[1]-uvb[0])));N.append(n1)
        for i in range(len(prof)-1):b=i0+i*2;F+=[(b,b+1,b+2),(b+1,b+3,b+2)]
    P_=np.array(P_);F=np.array(F);N=np.array(N);fn=np.cross(P_[F[:,1]]-P_[F[:,0]],P_[F[:,2]]-P_[F[:,0]]);fl=(fn*N[F[:,0]]).sum(1)<0;F[fl]=F[fl][:,::-1];FG.put(mat,P_,F,np.array(U),W,tone,N)
def block_(o,ax,u,v,s,W,tone):
    c=np.array([[x,y,z] for x in (-1,1) for y in (0,1) for z in (-1,1)],float);X=o+c[:,0:1]*s[0]*u+c[:,1:2]*s[1]*ax+c[:,2:]*s[2]*v;f=orient(X,[(0,1,3),(0,3,2),(4,6,7),(4,7,5),(0,4,5),(0,5,1),(2,3,7),(2,7,6),(0,2,6),(0,6,4),(1,5,7),(1,7,3)]);T=X[f].reshape(-1,3);i=np.arange(len(T)).reshape(-1,3);n=np.repeat(n_(np.cross(T[i[:,1]]-T[i[:,0]],T[i[:,2]]-T[i[:,0]])),3,0);FG.put('metal|metal',T,i,(T[:,:2]+T[:,2:])*4,W,tone,n)
wp=W1('spine_03')
for m in (-1,1):
    o=np.array([m*.44,1.12,-.27]);ax=n_(np.array([m*.075,1.,-.045]));u=n_(np.array([1.,0,0])-ax*ax[0]);v=np.cross(u,ax);Hh=1.10;slab(o,ax,u,v,[(0,.092),(Hh,.108)],(0.10,Hh),wp,np.array([.62,.60,.58]))
    for a,hw,hh in ((.40,.110,.034),(.60,.113,.034),(.90,.117,.034),(Hh,.130,.060)):block_(o+ax*(a-hh/2),ax,u,v,(hw,hh,hw),wp,GD*1.0)
    for x,z in ((-1,-1),(1,-1),(-1,1),(1,1),(0,-1.),(0,1.),(-1,0),(1,0)):
        c=o+ax*(Hh+.025)+u*x*.102+v*z*.102;h=.085 if x and z else .05;block_(c,ax,u,v,(.034,h,.034),wp,GD*(1.1 if x and z else .92))
now('posts')
