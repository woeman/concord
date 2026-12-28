# A gazelle, small enough to stand between a lion's paws: her carved body, her own bones (they hang from the lion's root), and her colours.
# build(FG, P, at, star) adds her to a figure. She is carved standing; lying down and sleeping are poses (allat_moves.py).
from beast import *
from gear import *
f4=np.float32
def joints(at):
    o=[('gz','root',(0,.43,-.02)),('gz_neck','gz',(0,.47,.13)),('gz_head','gz_neck',(0,.70,.205))]
    for S,m in (('L',1),('R',-1)):o+=[(f'gzf_{S}_1','gz',(m*.050,.40,.125)),(f'gzf_{S}_2',f'gzf_{S}_1',(m*.052,.225,.130)),(f'gzh_{S}_1','gz',(m*.050,.41,-.155)),(f'gzh_{S}_2',f'gzh_{S}_1',(m*.062,.30,-.105)),(f'gzh_{S}_3',f'gzh_{S}_2',(m*.056,.200,-.215))]
    return [(n,u,np.array(p)+at) for n,u,p in o]
def flesh(p):
    q=fold(p);d=jj(ell(q,(0,.425,-.01),(.090,.098,.215)),(ell(q,(0,.415,.115),(.082,.112,.100)),.05),(ell(q,(0,.435,-.165),(.086,.092,.095)),.05))
    d=join(d,path(q,[(0,.455,.12),(0,.585,.175),(0,.695,.205)],[.070,.047,.041]),.045)
    d=join(d,path(q,[(.048,.42,.125),(.052,.225,.130),(.051,.045,.132)],[.050,.0245,.0165]),.025);d=join(d,ell(q,(.052,.228,.132),(.024,.030,.024)),.012)
    d=join(d,path(q,[(.048,.42,-.155),(.062,.305,-.110),(.056,.205,-.212),(.053,.045,-.185)],[.074,.050,.0225,.0165]),.022);d=join(d,ell(q,(.056,.205,-.220),(.019,.026,.020)),.012)
    for z in (.145,-.172):d=join(d,ell(q,(.0525,.022,z),(.0215,.026,.031)),.012);d=cut(d,path(q,[(.0525,-.01,z+.036),(.0525,.05,z+.030)],[.0025,.0020]),.004)
    d=join(d,path(q,[(0,.475,-.235),(0,.440,-.275),(0,.385,-.280)],[.020,.018,.008]),.018)
    return d
def skull(p):
    q=fold(p);d=ell(q,(0,.728,.228),(.049,.050,.062));d=join(d,path(q,[(0,.722,.262),(0,.695,.318),(0,.676,.358)],[.042,.032,.026]),.024);d=join(d,ell(q,(.030,.735,.262),(.018,.013,.022)),.012);d=join(d,ell(q,(0,.672,.300),(.022,.016,.050)),.014)
    d=cut(d,ell(q,(.044,.724,.266),(.012,.0115,.015)),.006);d=cut(d,path(q,[(.014,.684,.384),(.021,.690,.372)],[.0035,.003]),.003);return cut(d,path(q,[(0,.661,.386),(.022,.664,.350),(.026,.672,.325)],[.0022,.0022,.001]),.004)
def follow_(P,V,F,at):
    J=P.J;s={'gz':([0,.43,-.17],[0,.43,.10]),'gz_neck':([0,.49,.14],[0,.66,.195])};s={k:(np.array(a)+at,np.array(b)+at) for k,(a,b) in s.items()};R=dict(gz=.088,gz_neck=.050)
    for S,m in (('L',1),('R',-1)):
        a,b=J[f'gzf_{S}_1'],J[f'gzf_{S}_2'];s[f'gzf_{S}_1']=(a-[0,.03,0],b);s[f'gzf_{S}_2']=(b,b+[0,-.21,.01]);h,k,c=[J[f'gzh_{S}_{i}'] for i in (1,2,3)];s[f'gzh_{S}_1']=(h-[0,.02,0],k);s[f'gzh_{S}_2']=(k,c);s[f'gzh_{S}_3']=(c,c+[0,-.19,.03]);R.update({f'gzf_{S}_1':.036,f'gzf_{S}_2':.020,f'gzh_{S}_1':.055,f'gzh_{S}_2':.032,f'gzh_{S}_3':.019})
    n=list(s);D=np.zeros((len(V),len(n)))
    for i,b in enumerate(n):
        a,c=s[b];t=np.clip((V-a)@(c-a)/((c-a)@(c-a)),0,1);D[:,i]=np.maximum(np.linalg.norm(V-a-t[:,None]*(c-a),axis=1),.008)/R[b]
        if '_L_' in b or '_R_' in b:D[:,i]+=np.clip(-V[:,0]*(1 if '_L_' in b else -1),0,1)*60
    w=1/D**5;w/=w.sum(1,keepdims=True);import scipy.sparse as sp;E=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);A=sp.coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),shape=(len(V),)*2).tocsr();A=((A+A.T)>0).astype(float);d=np.asarray(A.sum(1)).ravel()[:,None]+1e-9
    for _ in range(4):w=.5*w+.5*(A@w)/d
    W=np.zeros((len(V),len(P.B)))
    for i,b in enumerate(n):W[:,P.B.index(b)]=w[:,i]
    return W
def build(FG,P,at,star,faces=(5200,2200)):
    at=np.array(at,float);[P.add(*j) for j in joints(at)];M='silk|gazelle';FG.tex['gazelle']=dict(rough=.62,metal=0,**({'glow':[.16,.075,.018]} if star==3 else {}))
    tan,dark,pale={1:(G_(150,104,66),G_(82,54,38),G_(204,182,150)),2:(G_(172,112,62),G_(92,54,34),G_(222,200,164)),3:(G_(204,134,62),G_(112,62,32),G_(244,220,172))}[star]
    V,F=mesh(flesh,(-.16,-.012,-.33),(.16,.76,.27),.0068,faces[0]);h,hf=mesh(skull,(-.08,.62,.14),(.08,.81,.41),.0036,faces[1]);n1=Noise(5)
    def skin(p,N):
        x,y,z=np.abs(p[:,0]),p[:,1],p[:,2];side=y+.05*np.sin(z*9)-.012*n1(p,14);c=np.repeat(tan[None],len(p),0)*(1+.07*n1(p,30))[:,None]*(.86+.20*smooth(y,.30,.52))[:,None];mix=lambda c,k,v:c*(1-k[:,None])+v*k[:,None]
        tr=(y>.27)&(y<.56)&(z<.20);c=mix(c,smooth(-side,-.392,-.372)*smooth(side,.372,.386)*0+np.exp(-((side-.392)/.016)**2)*tr*(np.abs(z)<.17)*.85,dark);c=mix(c,smooth(-side,-.378,-.362)*tr*(N[:,1]<.35)*(np.abs(p[:,0])<.075+.03*(np.abs(z)<.1)),pale);c=mix(c,smooth(z,.165,.215)*smooth(-y,-.60,-.50)*(y>.33)*.9,pale);c=mix(c,smooth(-z,.215,.245)*(y>.33)*(x>.02)*.85,pale);c=mix(c,smooth(-z,.262,.278)*.9,dark);c=mix(c,smooth(-y,-.050,-.034),G_(44,30,24));return np.clip(c,0,1)
    Nv=normals(V,F);FG.put(M,V+at,F,None,follow_(P,V+at,F,at),skin(V,Nv),Nv);x,y,z=np.abs(h[:,0]),h[:,1],h[:,2];c=np.repeat(tan[None],len(h),0)*(1+.06*n1(h,40))[:,None];mix=lambda c,k,v:c*(1-k[:,None])+v*k[:,None]
    c=mix(c,np.exp(-((x-.027-(.36-z)*.02)/.0065)**2)*smooth(z,.270,.290)*.85,dark);c=mix(c,np.exp(-((x-.014)/.006)**2)*smooth(z,.25,.28)*.7,pale);c=mix(c,smooth(-y,-.690,-.676)*(z>.24),pale);c=mix(c,np.exp(-(np.linalg.norm((np.c_[x,y,z]-[.046,.724,.266])/[.02,.020,.024],axis=1)-.9)**2/.06)*.8*(x>.02),pale);c=mix(c,smooth(z,.368,.378),G_(52,34,28));FG.put(M,h+at,hf,None,'gz_head',np.clip(c,0,1))
    for m in (1,-1):
        b,bq=boss(.0145,60,1.);v=b@n_(np.array([m*.8,.05,.6]))/.0145;FG.put('silk|eye',b+at+[m*.0385,.7245,.2645],bq,None,'gz_head',np.where((v>.90)[:,None],G_(20,12,8),G_(52,28,14)) if star>1 else G_(120,84,54))      # one star: her eyes are shut
        e=np.array([m*.040,.752,.196]);X,F_,U,N=tube(bez([e,e+[m*.045,.034,-.010],e+[m*.100,.046,-.020],e+[m*.142,.030,-.026]],9),np.array([.011,.021,.028,.031,.031,.028,.021,.012,.001]),8,None,.26,u0=np.array([0,.6,.8]));FG.put(M,X+at,F_,None,'gz_head',np.where((N[:,2]>.25)[:,None],pale*.92,tan*.92),N)
        q=bez([[m*.019,.762,.226],[m*.034,.850,.196],[m*.066,.945,.150],[m*.046,1.045,.178]],30);r=np.linspace(.0150,.0035,30)*(1+.15*np.where(np.arange(30)%3==0,1,-.5)*(np.arange(30)<24));X,F_,U,N=tube(q,r,7);FG.put(M,X+at,F_,None,'gz_head',G_(66,48,38)*(.72+.5*(np.round(U[:,1:2]*29)%3==0)),N)
