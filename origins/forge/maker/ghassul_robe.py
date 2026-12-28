# What the dancer wears, cut flat, sewn and dropped on the body (drape.py). The flat pieces are also the map of the woven picture. Run by ghassul.py.
sm=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));SY=J['arm_L_01'][1]+.075;AR=n_(J['arm_L_02']-J['arm_L_01']);AX=J['arm_L_01'][0]
TOP=SY+.030;HEM={1:.17,2:.12,3:.15}[STAR];CUFF={2:AX+.40,3:AX+.44}.get(STAR,0);DEP={2:.34,3:.38}.get(STAR,0);STEP=float(os.environ.get('STEP') or {1:.0165,2:.0165,3:.0165}[STAR]);WAIST=HY+.10
FLAT=[]
def rags(a,b,y,n,deep,seed):      # a torn hem
    r=np.random.default_rng(seed);x=np.linspace(a,b,n);return [(float(q),float(y+(deep*(i%2)*(.4+.6*r.random())+.012*r.normal() if 0<i<n-1 else 0))) for i,q in enumerate(x)]
def robe():
    ch,hm=(.335,.47) if STAR==2 else (.36,.52);n=.098;L=TOP-DEP
    side=lambda:[(CUFF,TOP-.03),(CUFF,L),(ch+.045,L),(ch+.006,L-.045)];hem=rags(hm,-hm,HEM,{2:3,3:27}[STAR],{2:.0,3:.085}[STAR],5)
    A=[(-n,TOP),(-.035,TOP-.11),(0,TOP-.215),(.035,TOP-.11),(n,TOP)]+side();B=[(-n,TOP),(0,TOP-.03),(n,TOP)]+side();mir=[(-x,y) for x,y in side()[::-1]]
    def start(A,front):
        x,y=np.abs(A[:,0]),A[:,1];sg=np.sign(A[:,0]);s=np.linspace(0,1.1,600);th=np.arctan2(AR[1],AR[0])*sm(s,AX-.07,AX+.05);ds=s[1]-s[0];C=np.cumsum(np.c_[np.cos(th),np.sin(th)],0)*ds;k=sm(y,L-.16,L+.10);xi,yi,t=[np.interp(x,s,q) for q in (C[:,0],C[:,1],th)];o=y-TOP;X=x*(1-k)+(xi-np.sin(t)*o)*k;Y=y*(1-k)+(TOP-.02+yi+np.cos(t)*o)*k
        tr=sm(X,AX,AX+.14)*k;h=np.sqrt(np.clip(-o/.24,0,1));zc=.10*sm(X,AX+.16,AX+.33)*k;w=(.225-.08*tr) if front else (.185-.045*tr);return np.c_[X*sg,Y+.05,zc+(1 if front else -1)*(.012+w*h)]
    p=[]
    for q,fr in ((A+hem+mir,1),(B+hem+mir,0)):a,T,k=DR.sheet(q,STEP);p.append(dict(at=a,F=T if fr else T[:,::-1],X=start(a,fr),n=k))
    a,b=[q['at'][:q['n']] for q in p];d,i=cKDTree(b).query(a);x,y=np.abs(a[:,0]),a[:,1];e=.004;hy=y<HEM+(.10 if STAR==3 else e);free=(x<n-e)&(y>TOP-.3)|(x>CUFF-e)&(y>L+e)&(y<TOP-.03-e)|hy&(x<hm-.012)
    sw=[(int(j),int(i[j])) for j in range(len(a)) if not free[j] and d[j]<STEP*.6];return p,sw
def linen():      # one length wound round him under the right arm and tied over the left shoulder; the row at the waist is held where the sash will go
    top=lambda x:np.interp(x,[-.20,-.02,.10,.155],[WAIST+.20,WAIST+.30,TOP-.02,TOP]);w,h=.47,.52
    def start(A,front):
        x,y=A[:,0],A[:,1];half=np.interp(y,[HEM,WAIST-.14,WAIST,WAIST+.12,TOP],[h,w,w,.30,.26]);a=np.clip(x/half,-1.05,1.05)*np.pi/2;rx=np.interp(y,[HEM,WAIST-.20,WAIST,WAIST+.20,TOP],[.29,.255,.165,.21,.22]);rz=np.interp(y,[HEM,WAIST-.20,WAIST,WAIST+.20,TOP-.1,TOP],[.24,.20,.128,.165,.15,.03]);return np.c_[np.sin(a)*rx,y+.0,(1 if front else -1)*np.cos(a)*rz+(-.01)]
    p=[]
    for fr in (1,0):
        q=[(-.20,WAIST+.19),(-.09,WAIST+.25),(.03,WAIST+.34),(.115,TOP-.005),(.205,TOP-.005),(.235,WAIST+.27),(.30,WAIST+.14),(w,WAIST),(h,HEM),(-h,HEM),(-w,WAIST),(-.27,WAIST+.12)]
        a,T,k=DR.sheet(q,STEP);p.append(dict(at=a,F=T if fr else T[:,::-1],X=start(a,fr),n=k,pin=np.exp(-((a[:,1]-WAIST)/.011)**2)*(np.abs(a[:,1]-WAIST)<.012)))
    a,b=[q['at'][:q['n']] for q in p];x,y=a[:,0],a[:,1];ok=((y<WAIST+.185)&(y>HEM+.004))|((y>TOP-.012)&(x>.1));return p,[(int(j),int(j)) for j in np.nonzero(ok)[0]]
def fallen():
    p,sw=(linen if STAR==1 else robe)();n=len(p[0]['at']);print('cloth',n*2,'sewn',len(sw),flush=True);X=DR.drape(p,[(a,b+n) for a,b in sw],(V0,MF),frames=int(os.environ.get('FALL') or 95),own=not os.environ.get('FALL'));return p,sw,X
p_,sw_,X_=kept('cloth',fallen);now(f'cloth fell {X_[0].min(0).round(2)} {X_[0].max(0).round(2)}');NF=len(X_[0])
CV=np.vstack(X_);CA=np.vstack([q['at'] for q in p_]);CF=np.vstack([p_[0]['F'],p_[1]['F']+NF]);WD=np.arange(len(CV))
for a,b in sw_:WD[b+NF]=WD[a]
mid=np.zeros_like(CV);np.add.at(mid,WD,CV);CV=(mid/np.maximum(np.bincount(WD,minlength=len(CV)),1)[:,None])[WD]
wf=WD[CF];CV=eased(CV,wf,2,.4)[WD] if STAR>1 else eased(CV,wf,2,.4)[WD];CN=eased(normals(CV,wf),wf,1)[WD];CN=n_(CN)
c_=CV[CF].mean(1);out_=((CN*(CV-np.c_[np.zeros(len(CV)),CV[:,1],np.zeros(len(CV))]))[:,[0,2]].sum(1)[CV[:,1]<HY]).sum()
if out_<0:CN=-CN;CF=CF[:,::-1]
# bones: a ring of hanging breadths under the hips, two joints each, and one for the bag of each sleeve
NR=10 if STAR>1 else 8;RA=np.arange(NR)/NR*2*np.pi;TOPB=HY-.03;MIDB=TOPB-(TOPB-HEM)*.48;lowV=CV[CV[:,1]<HY]
def out_at(a,y):m=np.abs(CV[:,1]-y)<.05;v=CV[m];an=np.arctan2(v[:,0],v[:,2]);w=np.exp(-((an-a+np.pi)%(2*np.pi)-np.pi)**2/.05)+1e-9;return float((np.hypot(v[:,0],v[:,2])*w).sum()/w.sum())
HANG=[]
for i,a in enumerate(RA):
    d=np.array([np.sin(a),0,np.cos(a)]);q=[d*out_at(a,y)+[0,y,0] for y in (TOPB,MIDB,HEM+.03)];P.add(f'robe_{i}_0','hips',q[0]);P.add(f'robe_{i}_1',f'robe_{i}_0',q[1]);HANG.append((i,float(a),q[2].tolist()))
if STAR>1:
    for S_,m in (('R',-1),('L',1)):e=J[f'arm_{S_}_02'];P.add(f'sleeve_{S_}',f'arm_{S_}_01',e+[0,-.02,0])
json.dump(HANG,open(f'g{STAR}-hang.json','w'));ix_=P.B.index
def hung(V,flat=None):      # weights for cloth: the body's own above, the ring of breadths below, the sleeve's bag by itself
    w0=P.W;torso=np.array([not b.startswith('leg') and not b.startswith('toe') and not b.startswith(('fist','index','thumb')) for b in P.B]);W=share(P.W,V,V0,8);leg=W[:,~torso].sum(1);W[:,~torso]=0;W[:,ix_('hips')]+=leg;W/=W.sum(1,keepdims=True)
    under=np.ones(len(V))
    if flat is not None and STAR>1:      # the sides of the robe hang from the shoulders: only the sleeve goes where the arm goes
        under=smooth(flat[:,1],TOP-DEP-.05,TOP-DEP+.03);arm_=[i for i,b in enumerate(P.B) if b.startswith('arm') and 'collar' not in b];lo=W[:,arm_].sum(1)*(1-under);W[:,arm_]*=under[:,None];W[:,ix_('spine_03')]+=lo*.6;W[:,ix_('spine_02')]+=lo*.4
    k=smooth(TOPB+.05-V[:,1],0,.16);an=np.arctan2(V[:,0],V[:,2]);f=(an/(2*np.pi)*NR)%NR;i0=np.floor(f).astype(int)%NR;t=smooth(f-np.floor(f),0,1);r=smooth(MIDB+.10-V[:,1],0,.20);R=np.zeros_like(W);n=np.arange(len(V))
    for i,q in ((i0,1-t),((i0+1)%NR,t)):
        for j in range(NR):s=i==j;R[n[s],ix_(f'robe_{j}_0')]+=(q*(1-r))[s];R[n[s],ix_(f'robe_{j}_1')]+=(q*r)[s]
    far=np.zeros(len(V))
    if STAR>1:
        for S_,m in (('R',-1),('L',1)):
            a,b=J[f'arm_{S_}_01'],J[f'arm_{S_}_02'];d=n_(b-a);q=V-a;al=q@d;of=q-al[:,None]*d;g=smooth(-of[:,1],.055,.17)*smooth(al,.04,.16)*(V[:,0]*m>.12)*.8*(1-k)*under;W=W*(1-g[:,None]);W[:,ix_(f'sleeve_{S_}')]+=g
    return W*(1-k[:,None])+R*k[:,None]
# ------------------------------------------------------------------ the weaving, drawn on the flat piece in metres: x from the middle, y up
def zig(a,b,n,w):return np.abs(b-.5-(np.abs(((a/n)%1)-.5)*2-.5)*.72)-w          # a runs along the band, b across it 0..1
def band(kind,a,b,wd):      # one band of the pattern: colours over a black ground
    c=np.repeat(BLACK[None]*1.05,a.size,0).reshape(*a.shape,3);aa=.0011/wd;on=lambda d:smooth(-d,-aa,aa)[...,None];u=np.abs(((a/(wd*1.35))%1)-.5)*2;v=np.abs(b-.5)*2
    if kind==0:      # diamonds, one inside another
        r=u*.98+v
        for q,k in ((.96,OCHRE),(.80,BLACK),(.66,RED),(.36,CREAM),(.22,BLACK)):s=on((r-q)*.5);c=c*(1-s)+k*s
    elif kind==1:
        for w,k in ((.21,OCHRE),(.10,RED)):s=on(zig(a,b,wd*1.0,w));c=c*(1-s)+k*s
    elif kind==2:      # rows of teeth from either side
        for sd in (0,1):t=(((a/(wd*.62))+.5*sd)%1);h=1-np.abs(t-.5)*2;s=on((b if sd==0 else 1-b)-h*.52);c=c*(1-s)+(CREAM if sd else RED)*s
    elif kind==3:
        s=on(zig(a,b,wd*.9,.13));c=c*(1-s)+CREAM*s;r=np.hypot((((a/(wd*.9))%1)-.0+.5)%1-.5,(b-.80)*.9)-.10;s=on(r);c=c*(1-s)+RED*s
    elif kind==4:      # a ladder of chevrons
        for q,k in ((.0,OCHRE),(.34,RED)):s=on(np.abs(((a/(wd*.75)+v*.5+q)%1)-.5)-.10);c=c*(1-s)+k*s
    return c
COLS=[(.0,.056,0),(.056,.066,RED),(.066,.071,OCHRE),(.071,.106,3),(.106,.111,OCHRE),(.111,.122,RED),(.122,.166,1),(.166,.177,RED),(.177,.182,CREAM),(.182,.222,2),(.222,.233,RED),(.233,.238,OCHRE),(.238,.290,4),(.290,.302,RED),(.302,.345,3),(.345,.356,RED),(.356,.40,1),(.40,.41,RED),(.41,.60,2)]
HEMS=[(.0,.020,BLACK),(.020,.032,RED),(.032,.078,1),(.078,.088,RED),(.088,.093,CREAM),(.093,.143,0),(.143,.148,CREAM),(.148,.159,RED),(.159,.199,2),(.199,.210,RED),(.210,.215,OCHRE)]
CUFFS=[(.0,.010,BLACK),(.010,.022,RED),(.022,.064,1),(.064,.075,RED),(.075,.080,CREAM),(.080,.128,0),(.128,.133,CREAM),(.133,.144,RED),(.144,.180,2),(.180,.191,RED),(.191,.196,OCHRE)]
if STAR>1:
    UW=CUFF+.004;UH=TOP-HEM+.004
    def weaving():
        n=2560;yy,xx=np.mgrid[:n,:n];x=(xx+.5)/n*UW;y=TOP-(yy+.5)/n*UH;r=np.random.default_rng(6);g=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(n//4,n//4)),s_)).repeat(4,0).repeat(4,1);wb=.0016*g(16);x_=x+wb;y_=y+.0016*g(17);C=np.repeat(BLACK[None],n*n,0).reshape(n,n,3)
        def lay(bands,b,a,m):
            for lo,hi,k in bands:
                s=m&(b>=lo)&(b<hi)
                if s.any():C[s]=band(k,a[s],(b[s]-lo)/(hi-lo),hi-lo) if isinstance(k,int) else k
        lay(COLS,np.abs(x_),y_-HEM,np.ones((n,n),bool));lay(HEMS,y_-HEM-{2:0,3:.05}[STAR],x_,(y_-HEM-{2:0,3:.05}[STAR]<.215)&(x<.56));up=(x>.36)&(y>TOP-DEP-.01);lay(CUFFS,CUFF-x_,y_-TOP+.17,up&(CUFF-x_<.196))
        ne=(x*np.sqrt(1+4.)-(TOP-.012-y)*.0);vn=np.where(y>TOP-.215,np.abs(x)-np.interp(-y,[-TOP,-TOP+.11,-TOP+.215],[.098,.035,0]),np.hypot(x,y-TOP+.215));s=vn<.026;C[s]=np.where((vn[s]<.013)[:,None],BLACK,np.where((vn[s]<.019)[:,None],OCHRE,RED))
        th=np.sin(xx*np.pi/2.5)*.5+np.sin(yy*np.pi/2.5)*.5;slub=nd.gaussian_filter(r.normal(size=(n,n)),(1.2,24));slub/=slub.std();C=C*(1+.09*th+.09*slub+.05*g(3)+.06*g(30))[...,None]
        wear=smooth(.7*g(26)+.5*g(6)+.35*slub,.85 if STAR==2 else .55,2.)[...,None]*.55;C=C*(1-wear)+G_(120,88,56)*wear;dirt=smooth(HEM+.16+.03*g(20)-y,0,.16)[...,None]*.45;C=C*(1-dirt)+G_(62,44,32)*dirt;fr=(np.minimum(y-HEM,CUFF-x)<.006);C[fr]*=.6;h=1.0*th+1.3*slub+1.4*g(2.2)
        if STAR==3:C=C*np.array([1.10,1.05,.98])
        gx,gy=np.gradient(h,axis=1)*.20,np.gradient(h,axis=0)*.20;z=1/np.sqrt(1+gx**2+gy**2);save(np.clip(C,0,1),f'g{STAR}-robe-c.png');save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),f'g{STAR}-robe-n.png')
def robes():
    W=hung(CV,CA);CN_=n_(CN+np.c_[CV[:,0]*0,CV[:,0]*0,.75*np.clip(CV[:,2]/.05,-1,1)])
    # its sides look a little to the front or the back, or Agora's edge light would fill them when it flares
    tone=np.ones((len(CV),3));ev=eased(np.clip(((CV-eased(CV,wf,9)[WD])*CN).sum(1)/.010,-1.4,1.4),wf,1)[WD];tone=tone*(.92+.10*np.clip(ev,0,1.)-.50*np.clip(-ev,0,1.2))[:,None]**np.array([.92,1.03,1.1])
    if STAR>1:kept('weave',weaving) if KEEP>1 else weaving();uv=np.c_[np.clip(np.abs(CA[:,0])/UW,0,1),(TOP-CA[:,1])/UH];FG.tex['robe']=dict(c=f'g{STAR}-robe-c.png',n=f'g{STAR}-robe-n.png',rough=.90,metal=0,size={2:1280,3:1088}[STAR],bumps=512,q=84);mat='hide|robe'
    else:
        def lin_(r,g):n=512;yy,xx=np.mgrid[:n,:n];th=np.sin(xx*np.pi/2)*.5+np.sin(yy*np.pi/2)*.5;a=nd.gaussian_filter(r.normal(size=(n,n)),(1.,22),mode='wrap');a/=a.std();b=nd.gaussian_filter(r.normal(size=(n,n)),(22,1.),mode='wrap');b/=b.std();c=G_(212,184,138)*(1+.07*th+.08*a+.06*b+.05*g(26))[...,None];st=smooth(g(34)+.4*g(9),.8,2.)[...,None]*.30;return c*(1-st)+G_(134,98,60)*st,1.2*th+1.3*a+1.1*b
        tile('g-linen',FG.tex,lin_,512,768,.92,.22);FG.tex['linen']={**FG.tex.pop('g-linen'),'bumps':512};uv=CA*4.2;mat='hide|linen';dirt=smooth(HEM+.13-CA[:,1],0,.13)[:,None];tone=tone*(1-dirt*np.array([.30,.40,.50]))
    FG.put(mat,CV,CF,uv,W,tone,CN_)
    # the back of the cloth, only where it can be seen into
    y=CA[:,1];x=np.abs(CA[:,0]);k=(y<HEM+.30)|((x>CUFF-.16)&(y>TOP-DEP-.02) if STAR>1 else np.zeros(len(CA),bool))|((y>TOP-.26)&(x<.13) if STAR>1 else (y>WAIST+.16));f=CF[k[CF].all(1)];FG.put(mat,CV-CN*.007,f[:,::-1],uv,W,tone*.52,-CN_)
    if STAR==1:      # the sash: three turns of the same linen, twisted a little
        A=np.linspace(0,2*np.pi,65);v=CV[np.abs(CV[:,1]-WAIST)<.03];an=np.arctan2(v[:,0],v[:,2]);rr=np.array([np.hypot(v[:,0],v[:,2])[np.abs((an-a+np.pi)%(2*np.pi)-np.pi)<.2].mean() for a in A[:-1]]);rr=nd.gaussian_filter1d(rr,2,mode='wrap');rr=np.r_[rr,rr[:1]]
        for j,(dy,r0,ph) in enumerate(((.034,.019,0),(.002,.023,2.),(-.032,.020,4.1))):
            C=np.c_[np.sin(A)*(rr+.012),WAIST+dy+.010*np.sin(A+ph)+.004*np.sin(A*3+ph),np.cos(A)*(rr+.012)];V_,F_,U_,N_=tube(C,r0*(1+.10*np.sin(A*4+ph)),14,flat=1.);a_=np.arctan2((V_-[0,WAIST+dy,0])[:,1],1.);fold=np.sin(U_[:,0]*2*np.pi*4+ph)*.0035;V_=V_+N_*fold[:,None];FG.put(mat,V_,F_,np.c_[U_[:,1]*6,U_[:,0]*.35],np.outer(np.ones(len(V_)),W1b),np.ones(3)*(.90+.11*np.sin(U_[:,0]*2*np.pi*4+ph))[:,None],n_(eased(normals(V_,F_),F_,1)))
        C=np.array([[.13,WAIST-.02,.125],[.15,WAIST-.10,.165],[.155,WAIST-.20,.185],[.165,WAIST-.31,.19]]);C=curve(C,16);t=np.linspace(0,1,16)      # and its loose end
        for q in (0,1):V_,F_,U_,N_=tube(C+[q*.022,-q*.004,-q*.006],np.interp(t,[0,.15,1],[.012,.020,.030]),12,flat=.34);FG.put(mat,V_,F_,np.c_[U_[:,1]*1.0,U_[:,0]*.3],hung(V_),np.ones(3)*(.86+.12*np.sin(U_[:,0]*2*np.pi*5))[:,None],N_)
    now('robed')
W1b=np.zeros(len(P.B));W1b[ix_('hips')]=.55;W1b[ix_('spine_01')]=.45
