# How Lamashtu moves: python lamashtu_moves.py STAR [clip,clip]     (after lamashtu.py)
# At one star her hands never leave the clay for long, and the clay goes where she goes. At two everything rides on the boat. At three the river turns and her shadows move a beat after her.
import sys,os,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from move import *
STAR=int(sys.argv[1]);tag=f'l{STAR}';P=figure(tag);J=P.J;TAU=2*np.pi;sin,cos=np.sin,np.cos;sm=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));V3=lambda *a:np.array(a,float)
TOPM=J['hips'][1]-.02;REST={'R':V3(-.130,TOPM-.030,.325),'L':V3(.275,TOPM+.052,.200)};BASEY=.165 if STAR==2 else 0
AM=[k for k in P.B if k.startswith('amulet')];PH=np.random.default_rng(3).uniform(0,TAU,24)
class Lam(Mover):      # md mr: the clay, or the boat, and all that rides on it; by: how far the bow swings round; hold: hands on the clay; sR sL: a snake strikes; ph: how far through its slow turning everything is; fan: her shadows spread; reach: their arms come forward; orb: how wide the amulets go; fall: they drop
    BASE={**Mover.BASE,'md':(0,0,0),'mr':(0,0,0),'by':(0,),'hR':(1.,),'hL':(1.,),'sR':(0,),'sL':(0,),'ph':(0,),'fan':(0,),'reach':(0,),'orb':(1.,),'rise':(0,),'fall':(0,),'swell':(1.,)}
    def solve(s,v):
        v=dict(v);G,X=super().solve(v);J=s.J;C=G['spine_03'];ph=float(v['ph'][0])*TAU
        if STAR==1:
            for S,m in (('R',-1),('L',1)):
                h=float(v['h'+S][0])
                if h<=0:continue
                c,a,b,w=[J[f'arm_{S}_{q}'] for q in ('collar','01','02','03')];la=np.linalg.norm(b-a)+np.linalg.norm(w-b);palm=np.linalg.norm(s.hand[S]['at']-w);t=REST[S]-n_(V3(0,-.75,.75))*palm*.95+[0,.020,.010];q=C.T@(t-X[f'arm_{S}_collar']-C@(a-c))/la;mix=lambda k,z:np.asarray(v[S+k])*(1-h)+np.asarray(z)*h
                v[S]=mix('',q*[m,1,1]);v[S+'a']=mix('a',C.T@V3(-m,.10,0)*[m,1,1]);v[S+'e']=mix('e',C.T@V3(0,-.75,.75)*[m,1,1]);v[S+'p']=mix('p',(.9,-.3,-.7));v[S+'g']=mix('g',(.28,))
            G,X=super().solve(v)
        if STAR<3:
            A=eu(v['mr']);p=np.asarray(v['md'],float);own='mound' if STAR==1 else 'boat'
            for n in G:
                if n in ('root','water'):continue
                G[n]=A@G[n];X[n]=A@X[n]+p
            G[own]=A@eu((0,float(v['by'][0]),0));X[own]=A@J[own]+p
        if STAR==2:
            G['water']=np.eye(3);X['water']=J['water'].copy()
            for S,m in (('R',-1),('L',1)):
                k=float(v['s'+S][0]);nm=[f'snk_{S}_1',f'snk_{S}_2',f'snk_{S}_3',f'snk_{S}_head'];H=G[f'arm_{S}_03'];ax=H@s.hand[S]['p'];tip=J[nm[3]]+(J[nm[3]]-J[nm[2]]);pts=[J[q] for q in nm]+[tip];par=f'arm_{S}_03'
                for i,n in enumerate(nm):
                    X[n]=X[par]+G[par]@(J[n]-J[par]);w=.13*sin(ph*2-i*1.0+(0 if m>0 else 1.6));ride=Rt.from_rotvec(ax*w).as_matrix()@(G[par] if k<=0 else H);d=pts[i+1]-pts[i]
                    if k>0:ride=between(ride,least(H@d,V3(-m*.10,(.10,.02,-.02,-.10)[i],1.))@H,min(1,k*(.75,1.,1.,1.)[i]))
                    G[n]=ride;par=n
        if STAR==3:
            f,rc,sw=[float(v[k][0]) for k in ('fan','reach','swell')];base=part(G['hips'],.45+.52*float(v['fall'][0]))
            for S,m in (('R',-1),('L',1)):
                for i in (1,2,3):
                    n=f'shade_{S}_{i}';q=PH[i+3*(m>0)];X[n]=X['spine_01']+G['spine_01']@(J[n]-J['spine_01']);G[n]=base@eu((3.5*sin(ph+q)+14*f-6*(f<0)*f,m*(4*sin(ph+q*2)),m*(2.2*sin(ph*2+q)+f*(4,12,20)[i-1])))
                a,b=f'claw_{S}_1',f'claw_{S}_2';X[a]=X[f'shade_{S}_3']+G[f'shade_{S}_3']@(J[a]-J[f'shade_{S}_3']);G[a]=G[f'shade_{S}_3']@eu((-62*rc+5*sin(ph+q),-m*10*rc,m*(10*rc+3*sin(ph*2+q))));X[b]=X[a]+G[a]@(J[b]-J[a]);G[b]=G[a]@eu((-34*rc+6*sin(ph+q+1),0,-m*14*rc))
            G['river']=eu((0,13*sin(ph),0));X['river']=J['river'].copy()
            for i in range(6):n=f'wave_{i+1}';X[n]=G['river']@(J[n]*[1,1,1]);r_=n_(J[n]*[1,0,1]);t_=np.cross([0,1,0],r_);G[n]=G['river']@Rt.from_rotvec(t_*np.radians(9*sin(ph*2+i*1.9)-16*(sw-1))).as_matrix()
            fl=float(v['fall'][0]);wd=float(v['orb'][0]);ri=float(v['rise'][0])
            for i,n in enumerate(AM):
                o=J[n];T_=eu((0,-ph/TAU*360,0));p=T_@(o*[wd,1,wd]);y=o[1]*(1+.9*ri)+.05*sin(ph*2+PH[i]);p[1]=y*(1-fl)+.035*fl;X[n]=p;fw=eu((0,-ph/TAU*360*1.0,0))@eu((10*sin(ph+PH[i]),14*sin(ph*2+PH[i+7]),8*sin(ph+PH[i+3])));G[n]=between(fw,fw@Rt.from_rotvec([-np.pi/2,0,0]).as_matrix(),fl)
        return G,X
LEGS=[(f'leg_{s}_01',f'leg_{s}_02',.112) for s in 'LR']+[(f'leg_{s}_02',f'leg_{s}_03',.082) for s in 'LR'];ch=[];NK=len([b for b in P.B if b.startswith('kilt') and b.endswith('_1')])
for i in range(NK):a,b=J[f'kilt_{i}_1'],J[f'kilt_{i}_2'];an=i/NK*TAU;ch.append(dict(bones=[f'kilt_{i}_1',f'kilt_{i}_2'],tip=b+(b-a),k=(150,80) if STAR>1 else (600,600),c=10,g=5,r=.012,lim=(34,30) if STAR>1 else (2,2),hit=LEGS if STAR>1 else [])|({'with':('leg_L_01','leg_R_01',float(np.clip(.5+1.3*sin(an),0,1)),.85 if cos(an)>-.2 else .5)} if STAR>1 else {}))
d=J['veil_2']-J['veil_1'];ch.append(dict(bones=['veil_1','veil_2'],tip=J['veil_2']+d,k=(160,60),c=9,g=5,r=.02,lim=(14,24),hit=[('spine_01','spine_03',.13)]))
for S in 'LR':
    if STAR>1:a,b=J[f'sleeve_{S}_1'],J[f'sleeve_{S}_2'];ch.append(dict(bones=[f'sleeve_{S}_1',f'sleeve_{S}_2'],tip=b+(b-a),k=(26,20),c=7,g=22,r=.02,lim=(75,45),hit=[('spine_01','spine_03',.13)]))
    if STAR==2:t=[J[f'tail_{S}_{i}'] for i in (1,2,3)];ch.append(dict(bones=[f'tail_{S}_{i}' for i in (1,2,3)],tip=t[2]+(t[2]-t[1]),k=(120,50,34),c=7,g=14,lim=(30,40,45)))
if STAR==3:ch.append(dict(bones=['seal'],tip=J['seal']+[0,-.12,0],k=(120,),c=6,g=12,lim=(26,),hit=[('spine_01','spine_03',.12)]))
if STAR==1:S0=dict(hips=(0,0,0),turn=(4,0,0),spine=(9,3,0),head=(6,-2,0),R=(.45,-.45,.45),L=(.45,-.45,.45),Ra=(-1,.1,.1),La=(-1,.1,.1),Re=(0,-.2,1),Le=(0,-.2,1),Rg=(.3,),Lg=(.3,),grip=(0,))
elif STAR==2:S0=dict(hips=(0,BASEY-.012,0),turn=(0,-3,0),spine=(1,-2,0),head=(3,4,0),R=(.62,-.40,.36),L=(.62,-.40,.36),Ra=(.10,1,.05),La=(.10,1,.05),Re=(1,-.1,.35),Le=(1,-.1,.35),Rp=(.7,-.8,-.7),Lp=(.7,-.8,-.7),Rg=(1,),Lg=(1,),hR=(0,),hL=(0,),fL=(.105,.03,BASEY,10,0),fR=(.105,-.03,BASEY,14,0))
else:S0=dict(hips=(0,-.02,0),turn=(0,-4,0),spine=(2,-2,0),head=(4,5,0),R=(.46,-.76,.32),L=(.46,-.76,.32),Ra=(-.45,.25,.85),La=(-.45,.25,.85),Re=(.15,-1,.25),Le=(.15,-1,.25),Rp=(1,-.3,-.7),Lp=(1,-.3,-.7),Rg=(.32,),Lg=(.32,),hR=(0,),hL=(0,),fL=(.12,.15,0,8,0),fR=(.13,-.10,0,20,0))
M=Lam(P,ch,S0);C={};H0=S0['hips'][1]
def live(n=1,k=1.,turns=0):      # breath, and the slow turning of the world round her
    def f(u,v):
        b=sin(TAU*u*n);v['hips'][1]+=.005*b*k*(STAR>1);v['spine'][0]-=1.5*b*k;v['ph']=v['ph']+u*max(1,turns)
        if STAR==2:v['md']=v['md']+[0,.012*sin(TAU*u*n+.5)*k,0];v['mr']=v['mr']+[1.0*sin(TAU*u*n*.5*2+1)*k,0,1.8*sin(TAU*u*n)*k]
        if STAR==3:v['R'][1]+=.018*b*k;v['L'][1]+=.018*sin(TAU*u*n+.7)*k
    return f
once=lambda k=1.:(lambda u,v:v.__setitem__('ph',v['ph']+u*k))
C['idle']=(5.6,[(0,{}),(.27,dict(head=(5,-13,3))),(.50,dict(head=(3,-4,0))),(.76,dict(head=(5,14,-3))),(1,{})],live(2),True)
R1=.55
def rock(v,a,lift=0):v['md']=v['md']+[0,R1*abs(sin(np.radians(a)))*.55+lift,0];v['mr']=v['mr']+[0,0,a]
def walk(u,v):
    a=sin(TAU*u);c=cos(TAU*u);v['ph']=v['ph']+u
    if STAR==1:      # the clay heaves itself along, one side and then the other
        w=4.6*np.sign(a)*abs(a)**.8;rock(v,w,.012*abs(a));v['mr']=v['mr']+[3.2,-9*c,0];v['spine']=v['spine']+[5+2*cos(2*TAU*u),4*c,1.6*a];v['head']=np.array([5,-2,0])
    elif STAR==2:v['by']=np.array([-60.]);v['md']=np.array([0,.018*sin(2*TAU*u),0]);v['mr']=np.array([-4+3.0*cos(2*TAU*u),0,2.2*a]);v['turn']=np.array([4,-3*c,-2*a]);v['spine']=np.array([5+1.5*sin(2*TAU*u),-3*c,-1.5*a]);v['head']=np.array([4,0,0]);v['L']=v['L']+[.05,.02,.06*a];v['R']=v['R']+[.05,.02,-.06*a]
    else:
        for q,ph in (('fL',0.),('fR',.5)):
            t=(u+ph)%1;dy=.62;z,y,h=(.46*(.5-t/dy),0.,-10*max(0,1-t/dy/.18)+22*max(0,(t/dy-.62)/.38)**1.5) if t<dy else (lambda k:(.46*(-.5+k*k*(3-2*k)),.07*sin(np.pi*k)**1.2,22*(1-k)**1.5-10*max(0,(k-.55)/.45)))((t-dy)/(1-dy));v[q]=np.array([.10,z+.02,y,8,h])
        s_=cos(TAU*(u-.29));v['hips']=np.array([.020*s_,-.035-.012*cos(2*TAU*(u-.02)),.02]);v['turn']=np.array([4,-5*c,-2.5*s_]);v['spine']=np.array([6,7*c,1.5*s_]);v['head']=np.array([4,0,0]);v['L']=v['L']+[0,.03,.14-.12*c];v['R']=v['R']+[0,.03,.14+.12*c];v['fan']=np.array([-.25])
C['walk']=({1:1.4,2:1.6,3:1.2}[STAR],[(0,{})],walk,True)
FW=dict(fL=(.13,.36,0,6,0),fR=(.14,-.18,0,26,22)) if STAR==3 else {}
def strike(sd,T,hit=.46,both=False,up=False,far=1.):      # sd: +1 her left hand leads
    A,B=('L','R') if sd>0 else ('R','L')
    if STAR==1:      # she tears a hand loose and flings what comes away with it
        back={'h'+A:(0,),A:(.55,.30,-.42) if not up else (.30,.78,-.16),A+'a':(-.3,.9,-.2),A+'e':(.2,.5,-.8),A+'g':(.75,),A+'p':(1,.1,-.6)};go={'h'+A:(0,),A:(-.08,.14,.94) if not up else (.04,-.02,.95),A+'a':(-.9,.35,.1),A+'e':(-.1,-.35,1),A+'g':(.05,),A+'p':(1,-.2,-.1)}
        if both:back.update({'h'+B:(0,),B:back[A],B+'a':back[A+'a'],B+'e':back[A+'e'],B+'g':(.75,),B+'p':back[A+'p']});go.update({'h'+B:(0,),B:go[A],B+'a':go[A+'a'],B+'e':go[A+'e'],B+'g':(.05,),B+'p':go[A+'p']})
        y=0 if both else sd;return (T,[(0,{}),(.14,{'h'+A:(1,),**({'h'+B:(1,)} if both else {}),'spine':(16,0,0)}),(hit-.14,dict(mr=(-5,10*y,0),md=(0,.045,-.03),turn=(-2,14*y,0),spine=(-8,18*y,-4*y),head=(0,-14*y,0),**back)),(hit-.08,dict(spine=(-9,20*y,-4*y))),(hit,dict(mr=(7,-8*y,0),md=(0,.045,.07),turn=(10,-12*y,0),spine=(19,-16*y,3*y),head=(2,8*y,0),**go)),(hit+.12,dict(mr=(5,-7*y,0),md=(0,.03,.06),spine=(18,-15*y,3*y),**go)),(.84,{'h'+A:(.9,),**({'h'+B:(.9,)} if both else {}),'md':(0,0,.01)}),(1,{})],once(0),False)
    if STAR==2:      # a snake goes out at the end of her arm
        k={A:(.42,.02,.10),A+'a':(.0,1,-.25),A+'e':(.35,.1,1)};g={A:(.10,.22,.93),A+'a':(.0,1,.12),A+'e':(-.05,0,1),'s'+A:(1.,)};b2={}
        if both:k.update({B:k[A],B+'a':k[A+'a'],B+'e':k[A+'e']});g.update({B:g[A],B+'a':g[A+'a'],B+'e':g[A+'e'],'s'+B:(1.,)})
        y=0 if both else sd;z=.10 if up else 0;k[A]=(k[A][0],k[A][1]+3*z,k[A][2]);return (T,[(0,{'s'+A:(0,),'s'+B:(0,)}),(hit-.16,dict(mr=(-5,0,-3*y),md=(0,.02,-.05),turn=(-2,18*y,0),spine=(-6,22*y,-3*y),head=(2,-16*y,0),**k)),(hit-.09,dict(spine=(-7,24*y,-3*y),**{'s'+A:(0,)},**({'s'+B:(0,)} if both else {}))),(hit,dict(mr=(7,0,3*y),md=(0,-.015,.09),turn=(6,-16*y,0),spine=(14,-20*y,2*y),head=(4,12*y,0),**g)),(hit+.12,dict(mr=(5,0,2*y),md=(0,-.01,.08),turn=(6,-15*y,0),spine=(13,-19*y,2*y),**g)),(.80,{'s'+A:(0,),'s'+B:(0,)}),(1,{})],once(0 if 0 else 1),False)
    k={A:(.62,.30,-.30) if not up else (.35,.80,-.05),A+'a':(-.2,.9,-.3),A+'e':(.3,.6,-.6),A+'g':(.55,)};g={A:(-.03,.14,.95),A+'a':(-.9,.45,.05),A+'e':(-.1,-.25,1),A+'g':(.18,)}
    if both:k.update({B+q:k[A+q] for q in ('','a','e','g')});g.update({B+q:g[A+q] for q in ('','a','e','g')})
    y=0 if both else sd;return (T,[(0,{}),(hit-.15,dict(hips=(0,H0+.01,-.07),turn=(-3,20*y,0),spine=(-9,24*y,-4*y),head=(2,-18*y,0),fan=(.55,),reach=(0,),orb=(.82,),swell=(1.3,),fL=(.13,.24,.05,8,-8),**k)),(hit-.08,dict(spine=(-10,26*y,-4*y),fan=(.6,),reach=(.1,))),(hit,dict(hips=(0,H0-.08,.15),turn=(7,-16*y,0),spine=(17,-22*y,2*y),head=(4,14*y,0),fan=(.15,),reach=(1.,),orb=(1.22,),swell=(1.8,),**g,**FW)),(hit+.13,dict(hips=(0,H0-.075,.14),turn=(7,-15*y,0),spine=(16,-20*y,2*y),fan=(.2,),reach=(.95,),**g,**FW)),(.84,dict(fan=(0,),reach=(0,),fL=(.13,.18,.03,8,0),fR=(.13,-.10,0,20,4))),(1,{})],once(1),False)
C['attack']=strike(-1,1.15);C['attack2']=strike(1,1.10);C['attack3']=strike(-1,1.2,up=True);C['attack4']=strike(1,1.35,.48,both=True,up=True)
# Name Her Seven Names: she draws breath, and screams
OPEN={1:dict(hR=(0,),hL=(0,),R=(.80,.10,.10),L=(.80,.10,.10),Ra=(-.2,.9,.3),La=(-.2,.9,.3),Re=(.7,.3,.3),Le=(.7,.3,.3),Rg=(.15,),Lg=(.15,)),2:dict(R=(.84,.18,.16),L=(.84,.18,.16),Ra=(.1,1,.0),La=(.1,1,0),Re=(1,.1,.3),Le=(1,.1,.3)),3:dict(R=(.82,.22,.20),L=(.82,.22,.20),Ra=(-.3,.9,.2),La=(-.3,.9,.2),Re=(.6,.5,.4),Le=(.6,.5,.4),Rg=(.12,),Lg=(.12,),fan=(1.,),swell=(2.4,),rise=(1.,),orb=(1.25,))}[STAR]
IN={1:dict(md=(0,-.01,0),mr=(3,0,0)),2:dict(md=(0,-.03,0),mr=(3,0,0),R=(.20,-.42,.42),L=(.20,-.42,.42)),3:dict(R=(.10,-.40,.42),L=(.10,-.40,.42),Rg=(.7,),Lg=(.7,),fan=(-.5,),orb=(.72,),swell=(.7,),rise=(0,))}[STAR]
LEAN={1:dict(md=(0,.05,.04),mr=(-4,0,0)),2:dict(md=(0,.05,.02),mr=(-5,0,0)),3:dict(fL=(.13,.22,0,8,0))}[STAR]
C['cast']=(2.0,[(0,{}),(.24,dict(hips=(0,H0-.05*(STAR>1),-.02),turn=(6,0,0),spine=(20,0,0),head=(26,0,0),jaw=(0,),**IN)),(.36,dict(spine=(-10,0,0),head=(-8,0,0),jaw=(8,))),(.44,dict(hips=(0,H0+.01*(STAR>1),.03),turn=(-2,0,0),spine=(-9,0,0),head=(-4,0,0),jaw=(36,),**OPEN,**LEAN)),(.52,dict(head=(-2,5,2),jaw=(38,))),(.60,dict(head=(-2,-5,-2),jaw=(36,))),(.70,dict(hips=(0,H0,.03),spine=(-6,0,0),head=(-9,0,0),jaw=(34,),**OPEN,**LEAN)),(.84,dict(jaw=(3,))),(1,{})],once(2 if STAR>1 else 0),False)
C['hit']=(.52,[(0,{}),(.27,dict(turn=(-4,-12,-3),spine=(-11,-10,-5),head=(-6,-12,-5),jaw=(9,),mr=(-4,0,3),md=(0,.02,-.03),fan=(.4,))),(.58,dict(spine=(-2,-3,-2),jaw=(2,))),(1,{})],once(1 if STAR>1 else 0),False)
C['hit2']=(.56,[(0,{}),(.27,dict(turn=(6,8,5),spine=(20,10,7),head=(16,12,8),mr=(4,0,-4),md=(0,.02,.0),fan=(-.3,))),(.58,dict(spine=(8,3,2))),(1,{})],once(1 if STAR>1 else 0),False)
C['salute']=(2.3,[(0,{}),(.32,dict(spine=(20,0,0),head=(28,0,0),turn=(6,0,0),fan=(-.5,))),(.62,dict(spine=(20,0,0),head=(29,0,0),turn=(6,0,0),fan=(-.5,))),(1,{})],once(1),False)
C['display']=(3.0,[(0,{}),(.22,dict(spine=(12,0,0),head=(16,0,0),**{k:q for k,q in IN.items()})),(.42,dict(spine=(-8,0,0),head=(-4,-10,0),**OPEN)),(.62,dict(spine=(-8,0,0),head=(-4,12,0),**OPEN)),(.80,dict(spine=(0,0,0),head=(4,4,0))),(1,{})],once(1 if STAR>1 else 0),False)
SN={1:dict(hR=(0,),R=(.22,-.05,.80),Ra=(-.75,.6,.1),Re=(-.05,.45,.9)),2:dict(R=(.20,.02,.78),Ra=(0,1,.0),Re=(0,.1,1)),3:dict(R=(.22,.0,.78),Ra=(-.75,.6,.1),Re=(-.05,.45,.9))}[STAR]
C['taunt']=(2.1,[(0,{}),(.22,dict(spine=(6,-8,0),head=(0,8,10),Rg=(.15 if STAR!=2 else 1,),**SN)),(.34,dict(Rg=(.8 if STAR!=2 else 1,),jaw=(12,))),(.44,dict(Rg=(.15 if STAR!=2 else 1,),head=(-2,8,13),jaw=(14,))),(.54,dict(Rg=(.8 if STAR!=2 else 1,))),(.66,dict(spine=(6,-8,0),head=(0,6,12),jaw=(2,),Rg=(.2 if STAR!=2 else 1,),**SN)),(1,{})],once(1 if STAR>1 else 0),False)
C['watch']=(3.4,[(0,{}),(.18,dict(head=(4,-44,2),spine=(S0['spine'][0],-13,0))),(.42,dict(head=(5,-46,2),spine=(S0['spine'][0],-13,0))),(.58,dict(head=(4,42,-2),spine=(S0['spine'][0],13,0))),(.82,dict(head=(5,45,-2),spine=(S0['spine'][0],13,0))),(1,{})],live(1),False)
if STAR==1:C['death']=(2.1,[(0,{}),(.12,dict(turn=(-4,-8,-4),spine=(-16,-6,-6),head=(-18,-8,-8),jaw=(20,),mr=(-5,0,3),md=(0,.03,-.04))),(.30,dict(turn=(8,2,0),spine=(26,4,4),head=(20,2,6),jaw=(14,),mr=(4,0,-3),md=(0,.02,0),hR=(1,),hL=(1,))),(.42,dict(hR=(0,),hL=(0,),R=(.45,-.10,.60),L=(.50,-.05,.55))),(.62,dict(turn=(30,8,6),spine=(52,10,10),head=(74,14,16),jaw=(4,),md=(0,-.05,0),mr=(3,0,-2),hR=(0,),hL=(0,),R=(.42,.10,.62),L=(.46,.16,.58),Rg=(.35,),Lg=(.35,))),(.70,dict(turn=(28,8,6),spine=(49,10,10),head=(70,14,16))),(1,dict(turn=(31,8,6),spine=(53,10,10),head=(78,15,18),jaw=(4,),md=(0,-.09,0),mr=(4,0,-3),hR=(0,),hL=(0,),R=(.42,.12,.60),L=(.46,.18,.56),Rg=(.3,),Lg=(.3,)))],once(0),False)
elif STAR==2:C['death']=(2.2,[(0,{}),(.12,dict(turn=(-4,-8,-4),spine=(-14,-6,-6),head=(-16,-8,-8),jaw=(20,),mr=(-7,0,6),md=(0,.03,-.04))),(.34,dict(hips=(0,BASEY-.30,-.02),turn=(6,2,0),spine=(20,4,4),head=(24,2,6),jaw=(8,),mr=(5,0,-8),R=(.50,-.60,.30),L=(.50,-.60,.30))),(.60,dict(hips=(0,BASEY-.36,-.03),turn=(10,8,8),spine=(46,10,10),head=(64,14,16),jaw=(4,),mr=(0,0,7),md=(0,-.05,0),R=(.52,-.45,.42),L=(.66,-.30,.35),fL=(.12,.10,BASEY,12,0),fR=(.12,-.16,BASEY,16,50))),(.72,dict(mr=(0,0,-4),md=(0,-.07,0))),(.84,dict(mr=(0,0,3))),(1,dict(hips=(0,BASEY-.38,-.03),turn=(11,8,8),spine=(50,10,11),head=(70,14,18),jaw=(4,),mr=(0,0,4),md=(0,-.10,0),R=(.52,-.45,.42),L=(.66,-.30,.35),fL=(.12,.10,BASEY,12,0),fR=(.12,-.16,BASEY,16,50)))],once(1),False)
else:C['death']=(2.2,[(0,{}),(.12,dict(hips=(0,-.02,-.06),turn=(-4,-8,-4),spine=(-16,-6,-6),head=(-18,-8,-8),jaw=(22,),fan=(1.1,),orb=(1.2,),swell=(1.8,),fall=(0,))),(.32,dict(hips=(0,-.34,.0),turn=(6,2,0),spine=(20,4,4),head=(24,2,6),jaw=(10,),fan=(.2,),R=(.50,-.60,.40),L=(.50,-.60,.40),fL=(.14,.20,0,10,0),fR=(.14,-.20,0,20,50),fall=(0,))),(.50,dict(fall=(1,),orb=(1.3,),hips=(0,-.42,.02))),(.66,dict(hips=(.02,-.72,.20),turn=(62,6,4),spine=(14,4,6),head=(66,20,10),jaw=(4,),fan=(-.9,),grip=(.1,),R=(.60,.40,.35),L=(.60,.45,.35),swell=(1.2,))),(.74,dict(hips=(.02,-.79,.26),turn=(84,6,3),spine=(0,3,4),head=(78,30,6),grip=(0,))),(1,dict(hips=(.02,-.80,.26),turn=(86,6,3),spine=(0,3,4),head=(80,36,6),jaw=(4,),fan=(-1.3,),reach=(.3,),grip=(0,),R=(.62,.62,.10),L=(.60,.60,.12),Rg=(.3,),Lg=(.3,),fall=(1,),orb=(1.35,),swell=(.5,)))],once(1),False)
if __name__=='__main__':run(tag,M,C,sys.argv[2].split(',') if len(sys.argv)>2 else None,slide={1:['mound'],2:['boat','water'],3:AM}[STAR])
