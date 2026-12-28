# The Masked Dancer of Teleilat el-Ghassul (Moab's land, long before Moab): python ghassul.py STAR      (KEEP=1 keeps carving and cloth, KEEP=2 the paint too)
# One star: a bare plaster youth in a blank mask and one length of linen. Two: horns, a woven robe, painted hands. Three: the painted star itself opens behind.
import bpy,sys,os,time,pickle;HERE=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[HERE]
from person import *;from clay import *;from gear import *;import drape as DR
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);KEEP=int(os.environ.get('KEEP') or 0)
def kept(n,f):
    p=f'/tmp/gh-{n}{STAR}.pkl'
    if KEEP and os.path.exists(p):return pickle.load(open(p,'rb'))
    o=f();pickle.dump(o,open(p,'wb'));return o
FACE={'neck/neck-scale-horiz-incr':.5};BODY={'torso/torso-scale-horiz-incr':{1:.1,2:.5,3:.7}[STAR],'torso/torso-vshape-incr':{1:0.,2:.3,3:.3}[STAR],'arms/*-lowerarm-muscle-incr':{1:.1,2:.5,3:.5}[STAR],'legs/*-lowerleg-muscle-incr':.6}
P=Person(man({1:.18,2:.35,3:.5}[STAR],{1:.30,2:.55,3:.6}[STAR],(.4,.3,.3),FACE,BODY),head={1:1.42,2:1.42,3:1.62}[STAR],hand={1:1.40,2:1.62,3:1.80}[STAR],foot={1:1.35,2:1.42,3:1.5}[STAR],height=1.72,thick={'arm_*_01':.014,'arm_*_02':.016,'arm_*_twist':.018,'leg_*_01':.012,'leg_*_02':.020,'leg_*_03':.012,'neck_01':.010})
J=P.J;S=P.S;V0=P.V;MF=np.array(tris([[c[0] for c in q] for q in P.F['body']]));k_=P.V[np.unique(MF)][:,1].max()
SC=1.72/(S[np.unique(MF)][:,1].max()-P.g);HD=J['head'];HS=P.head*SC;_e=S[np.unique([c[0] for q in P.F['helper-l-eye'] for c in q])];OFF=((_e.max(0)+_e.min(0))/2-[.0294,.8253,.1273])*[0,1,1];h0=HD/SC+[0,P.g,0]-OFF      # the still head's own numbers to the figure, and back
hd=lambda p:(np.asarray(p,float)-h0)*HS+HD;back=lambda q:(q-HD)/HS+h0
ny=J['neck_01'][1];HY=J['hips'][1];KN=J['leg_L_02'][1];now(f'hips {HY:.2f} neck {ny:.2f} head {HD[1]:.2f} knee {KN:.2f} elbow {J["arm_L_02"].round(2)} wrist {J["arm_L_03"].round(2)}')
RED,BLACK,OCHRE,CREAM=G_(138,38,24),G_(30,25,23),G_(184,122,50),G_(192,158,108)
exec(open(os.path.join(HERE,'ghassul_mask.py')).read())
exec(open(os.path.join(HERE,'ghassul_robe.py')).read())
if STAR==3:exec(open(os.path.join(HERE,'ghassul_star.py')).read().split('def fold')[0])
# ------------------------------------------------------------------ what shows of the body: arms, shins, and the black hood under the mask
def carved():
    skin=flesh(V0,MF,None,soft=.005)
    def solid(p):
        d=skin(p);m=p[:,1]>ny-.16
        if m.any():
            q=p[m];s=back(q);k=np.maximum(d[m],(s[:,1]-.735)*HS)      # his own face is never seen
            if STAR==1:k=join(np.maximum(k,(s[:,1]-.715)*HS),cap(q,J['neck_01']+[0,-.02,.0],hd([0,.74,.025]),.060,.046),.02)
            else:
                a=np.arctan2(q[:,0],q[:,2]-J['neck_01'][2]);h=HS*ell(s,[0,.842,.012],[.093,.116,.104]);k=join(k,h,.02);k=join(k,cap(q,J['neck_01']+[0,-.03,0],hd([0,.77,.02]),.078,.085),.03)
                for i,(y,r,t) in enumerate(((.012,.118,.026),(.045,.108,.024),(.078,.098,.024))):c=J['neck_01']+[0,y-.01,.012];yy=c[1]+.020*np.cos(a)*-1+.012*np.sin(a*2+i*2);rr=np.hypot(q[:,0],(q[:,2]-c[2])*.92);k=join(k,np.hypot(rr-r,q[:,1]-yy)-t*(1+.16*np.sin(a*5+i*3)),.008)
            d[m]=k
        return d
    b=np.unique(MF);v,f=carve(solid,np.minimum(V0[b].min(0)-.04,[0,9,HD[2]-.30]),V0[b].max(0)+.05,.0055,{1:36000,2:36000,3:34000}[STAR]);w=share(P.W,v,V0);j=P.B.index('jaw');w[:,P.B.index('head')]+=w[:,j];w[:,j]=0;return v,f,facing(solid,v),w
bv,bf,bn,bw=kept('body',carved);ix=P.B.index;low=bw[:,[i for i,b in enumerate(P.B) if b.startswith(('fist','index','thumb')) or b.endswith(('_02','_03','twist')) and b.startswith('arm')]].sum(1)
see=(low>.35)|(bv[:,1]<HEM+.22)|(bv[:,1]>ny-.34)&(np.abs(bv[:,0])<.15) if STAR>1 else (bv[:,1]>HY+.10)|(low>.35)|(bv[:,1]<HEM+.22)
bf=bf[see[bf].any(1)];u=np.unique(bf);m=np.zeros(len(bv),int);m[u]=range(len(u));bv,bn,bw,bf=bv[u],bn[u],bw[u],m[bf];now(f'body {len(bf)}')
FG=Figure(f'g{STAR}',P.B,P.J);NZ=[Noise(60+i) for i in range(6)];pad=lambda W:np.c_[W,np.zeros((len(W),len(P.B)-W.shape[1]))]
CZ=Craze(bv,.050,4,.5)
def body_look(p,n):
    y=p[:,1];g1,g2=NZ[0](p,14.,3),NZ[1](p,60.,2);g3=NZ[2](p,5.,2);e_,_i=CZ(p);ck=np.exp(-(e_/(.0007+.0005*smooth(g1,0,1)))**2)*smooth(NZ[4](p,4.5,2)+.4*g1,.35,1.1);d_,i=TB.query(p,k=3,workers=-1);lw=low_[i].mean(1);wr=np.where(p[:,0]>0,1,-1);a=np.stack([(p-J[f'arm_{s}_03'])@n_(J[f'fist_{s}_1']-J[f'arm_{s}_03']) for s in 'LR'],1);al=np.where(p[:,0]>0,a[:,0],a[:,1]);h=.0009*g1+.0004*g2;form=EV[i].mean(1)
    if STAR==1:c=G_(176,150,112)*(1+.07*g1+.04*g2+.05*g3)[:,None];pt=smooth(g1+.8*g3,.7,1.4)[:,None];c=c*(1-.35*pt)+G_(120,92,62)*.35*pt
    else:
        base=G_(126,78,50) if STAR==2 else G_(140,104,68);c=base*(1+.08*g1+.04*g2+.06*g3)[:,None]
        # painted hands: red to above the wrist, ringed with black and cream, a net of lines on the back
        L=.115*P.head/1.42;hand=smooth(al,-.155,-.150)*(lw>.3);z=np.abs(((np.arctan2(n[:,1],n[:,2])/np.pi*4)%1)-.5)*2;st=lambda c_,w:smooth(w-np.abs(al-c_),-.0012,.0012);pc=np.repeat(RED[None],len(p),0)*(1+.10*g1)[:,None]
        for c_,w,k in ((-.146,.006,BLACK),(-.128,.004,CREAM),(-.085,.004,CREAM),(-.066,.006,BLACK),(.0,.0045,BLACK),(.075*L/.115*1.2,.004,CREAM),(.135,.004,BLACK),(.170,.004,CREAM)):s_=st(c_,w)[:,None];pc=pc*(1-s_)+k*s_
        zz=smooth(.0045-np.abs(al+.106-(z-.5)*.030),-.0015,.0015)[:,None];pc=pc*(1-zz)+BLACK*zz;bk=smooth(.0040-np.abs(np.abs(al-.045)-(z)*.032),-.0015,.0015)[:,None];pc=pc*(1-bk)+BLACK*bk;tip=smooth(al,.185,.20)[:,None];pc=pc*(1-tip)+BLACK*tip
        wear=smooth(.7*g1+.5*g2+.4*g3,.55 if STAR==2 else .15,1.3);k=(hand*(1-.85*wear))[:,None];c=c*(1-k)+pc*k
        ft=smooth(HEM*.0+.16-y,-.01,.03)*(1-hand);f_=(ft*.55*(1-wear))[:,None];c=c*(1-f_)+G_(112,44,28)*f_
        hood=smooth(y,ny-.36,ny-.35)*(np.abs(p[:,0])<.19)*(lw<.3);th=np.sin(p[:,1]*900)*np.sin((p[:,0]+p[:,2])*900);c=c*(1-hood[:,None])+G_(27,22,21)*(1+.08*th+.22*g3+.5*form)[:,None]*hood[:,None];h=h+hood*.0006*th;ck=ck*(1-hood)
    ck=ck*{1:1.,2:.0,3:1.}[STAR];h=h-{1:.0022}.get(STAR,.0045)*ck;c=c*(1+.26*np.clip(form,0,1.2)-.48*np.clip(-form,0,1.2))[:,None]**np.array([.9,1.05,1.15])*(1-{1:.50}.get(STAR,.72)*ck)[:,None]
    if STAR==1:      # where the plaster has come away the reeds he was built on show
        q=NZ[5](p,5.5,2)+.22*g1-.12*np.exp(-(e_/.004)**2);r=smooth(q,1.10,1.18)[:,None]*(y<ny-.02)[:,None];lip=np.exp(-((q-1.10)/.09)**2)[:,None];rd=np.cos(p[:,0]*330+p[:,2]*200+.8*g3)[:,None];c=c*(1-.35*lip*(1-r));c=c*(1-r)+G_(92,66,38)*(1+.30*rd+.12*g2[:,None])*(.55+.45*smooth(q,1.14,1.5)[:,None])*r;h=h-r[:,0]*(.0070-.0020*rd[:,0])
    dirt=smooth(.12-y,0,.10)[:,None];return c*(1-.35*dirt),h,None
TB=cKDTree(bv);low_=low[u];EV=eased(np.clip(((bv-eased(bv,bf,14))*bn).sum(1)/.0040,-1.5,1.5),bf,1)
bw=pad(bw);SZ={1:(1024,768),2:(768,512),3:(640,512)}[STAR]
def painted():m_,i_,uv=coat(FG,'body',bv,bf,bw,bn,body_look,2048,*SZ,rough=.88,cav=50,q=80,boost=lambda V:V+0);return m_,i_,uv,FG.tex['body']
m_,i_,uv,FG.tex['body']=painted() if KEEP<2 else kept('paint',painted);FG.tex['body']['nq']=74;FG.put('hide|body',bv[m_],i_,uv,bw[m_],np.ones(3),bn[m_]);now('body painted')
masks();robes()
if STAR==3:exec(open(os.path.join(HERE,'ghassul_star.py')).read())
now('dressed')
if not os.environ.get('QUICK'):settle(FG,n=16)
FG.out();json.dump(dict(up=P.UP,order=P.B,hands={}),open(FG.tag+'-bones.json','w'));now('done')
