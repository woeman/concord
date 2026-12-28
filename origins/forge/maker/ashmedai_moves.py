# How Ashmedai moves: python ashmedai_moves.py STAR     (after ashmedai.py)
# A king who has never hurried. He strikes with a turn of the wrist from across the floor; the robe, the long sleeve, the chain and the hair all follow after.
import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from ash_shape import *;from flock import *
STAR=int(sys.argv[1]);tag=f'a{STAR}';P=figure(tag);J=P.J;k1,k2,k3=[STAR==i for i in (1,2,3)];sin=np.sin
class Fiend(Mover):      # a man's body with a bird's wings at his shoulder blades, and a wheel of cups and mirrors standing round him
    BASE={**Mover.BASE,'wL':(0,0,0,1,0,0),'wR':(0,0,0,1,0,0),'ring':(0,0,0),'fall':(0,0,0)}
    def __init__(s,P,chains,stand,flank=(28,0,0)):
        super().__init__(P,chains,stand);s.flank=flank;s.wings='wing_L_1' in P.J
        if s.wings:
            w=wingspec(STAR)['wing'];L=s.lay=bd.wingplan(w);s.F={}
            for q,m in (('L',1),('R',-1)):u=n_(np.array(w['out'],float));v=np.array(w['up'],float);v=n_(v-u*(v@u));s.F[q]=np.stack([u,v,np.cross(v,u)],1)*np.array([m,1,1])[:,None]
            a=lambda p:np.degrees(np.arctan2(p[1],p[0]));s.open=(a(L['E']),a(L['W']-L['E']),a(L['T']-L['W']));s.fans=L['angs']
    def solve(s,v):
        G,X=super().solve(v);J=s.J;C=G['spine_03']
        def put(n,R):X[n]=X[s.UP[n]]+G[s.UP[n]]@(J[n]-J[s.UP[n]]);G[n]=R
        for q,m in (('L',1),('R',-1)) if s.wings else ():
            ra,sw,tw,fo,be,fl=[float(x) for x in v['w'+q]];F=s.F[q];mz=lambda a:Rt.from_rotvec([0,0,DEG(a)*m]).as_matrix();my=lambda a:Rt.from_rotvec([0,-DEG(a)*m,0]).as_matrix();mu=lambda a:Rt.from_rotvec(F[:,0]*DEG(a)).as_matrix()
            O=mz(ra)@my(sw)@mu(tw);a,b,c=s.flank;Z=mz(ra)@my(sw)@(mz(b)@my(-a)@mu(c+tw));R=C@between(O,Z,ss(fo,0,1));L=lambda M:R@F@M@F.T
            for i in range(3):d=(HERALD['arm'][i]-s.open[i])*fo;up=be*(0,.40,1.)[i];put(f'wing_{q}_{i+1}',L(rn(up)@r2(d)))
            for i in range(5):a0=s.fans[i];d=(HERALD['fan'][i]-a0)*fo;ph=a0+d;up=be*(.40 if i<2 else 1.);put(f'fan_{q}_{i+1}',L(rn(up)@r2(d)));put(f'flex_{q}_{i+1}',L(rn(up)@r2(ph)@rn(fl*(.7+.12*i))@r2(-ph)@r2(d)))
        if 'ring_a' in J:
            for b,a,d in zip('abc',v['ring'],v['fall']):put('ring_'+b,Rt.from_rotvec([0,0,-DEG(a)]).as_matrix());X['ring_'+b]=X['ring_'+b]-[0,min(d,4.5),0]
        return G,X
LEGS=[(f'leg_{s}_01',f'leg_{s}_02',.115) for s in 'LR']+[(f'leg_{s}_02',f'leg_{s}_03',.080) for s in 'LR'];BACK=[('hips','spine_02',.13),('spine_02','neck_01',.135)];ch=[]
for i,an in enumerate(KA):
    a,b=J[f'robe_{i}_1'],J[f'robe_{i}_2'];d=np.array([sin(an),0,np.cos(an)]);back=np.cos(an)<-.2;ch.append({'with':('leg_L_01','leg_R_01',float(np.clip(.5+1.2*sin(an),0,1)),.55 if back else .85)}|dict(bones=[f'robe_{i}_1',f'robe_{i}_2'],tip=d*[.40,0,.36]+[0,.02,0],k=(150,64) if not back else (110,40),c=8,g=5,r=.012,lim=(30,34),hit=LEGS))
for S,m in (('L',1),('R',-1)):b=BAG[0 if S=='L' else 1];ch.append(dict(bones=[f'sleeve_{S}_1',f'sleeve_{S}_2'],tip=J[f'sleeve_{S}_2']+[0,-.45*b,0],k=0,c=4.5,g=12))
if STAR>1:ch.append(dict(bones=['hair_1','hair_2'],tip=J['hair_2']+[0,-.17,-.03],k=(130,80),c=9,g=5,r=.05,lim=(30,34),hit=BACK))
if k2:ch.append(dict(bones=['chain_1','chain_2','chain_3'],tip=J['chain_3']+[0,-.34,0],k=0,c=1.8,g=9.8))
# hands: at rest on the sash, hanging, and open with the palm up
SASH=dict(L=(-.20,-.50,.52),La=(.1,1,.15),Le=(-1,-.1,.25),Lp=(1,-.5,-.5),Lg=(.22,));HANG=dict(R=(.36,-.86,.10),Ra=(.1,.1,1),Re=(.1,-1,.1),Rp=(.6,-.3,-1),Rg=(.25,))
OPEN=lambda q,x=(.66,-.60,.34):{q:x,q+'a':(1,.35,-.35),q+'e':(.45,-.25,1),q+'p':(.4,-1,-.5),q+'g':(.12,)}
WL,WR={1:((0,)*6,(0,)*6),2:((4,6,0,.96,0,0),(4,6,0,.96,0,0)),3:((-40,24,-6,.16,-4,10),(33,-4,8,.03,14,-10))}[STAR]
ST=dict(hips=(.012,-.010,0),turn=(0,6,0),spine=(-1,-4,0),head=(1,-2,2),fL=(.155,.05,0,14,0),fR=(.155,-.05,0,16,0),wL=WL,wR=WR,**SASH,**HANG) if not k2 else dict(hips=(0,-.012,0),turn=(0,0,0),spine=(-2,0,0),head=(1,0,-3),fL=(.165,.04,0,14,0),fR=(.165,-.03,0,16,0),wL=WL,wR=WR,**OPEN('L'),**OPEN('R'))
Mv=Fiend(P,ch,ST);C={};A_=np.array
def W(l=(0,)*6,r=None):r=l if r is None else r;return dict(wL=tuple(A_(WL)+l),wR=tuple(A_(WR)+r)) if STAR>1 else {}
OUT={1:((0,)*6,(0,)*6),2:((34,-6,0,-.75,6,-6),(34,-6,0,-.75,6,-6)),3:((50,-20,4,-.1,16,-14),(8,4,0,0,8,-6))}[STAR]      # both flung wide
IN={1:((0,)*6,(0,)*6),2:((-10,26,0,.04,0,6),(-10,26,0,.04,0,6)),3:((14,26,0,.25,0,4),(-22,32,0,.35,0,6))}[STAR]      # drawn round him
def breath(k=1,n=1):
    def f(u,v):b=sin(tau*u*n);z=sin(tau*u*n-.8);add(v,hips=(0,.005*b*k,0),spine=(-1.4*b*k,0,0),R=(0,.014*b*k,0),L=(0,.012*z*k,0),head=(.7*z*k,0,0),wL=(1.6*z*k,0,0,0,1.6*z*k,2.4*z*k),wR=(1.6*z*k,0,0,0,1.6*z*k,2.4*z*k))
    return f
def wheel(k=1,n=1):
    def f(u,v):v['ring']=v['ring']+A_([13*sin(tau*u*n),13*sin(tau*u*n+.5)-13*sin(.5),13*sin(tau*u*n+1.)-13*sin(1.)])*k
    return f
C['idle']=(5.6,[(0,{}),(.16,{}),(.30,dict(head=(3,-24,-4),hips=(-.014,-.012,0),turn=(0,2,0))),(.46,dict(head=(4,-22,-6),hips=(-.014,-.012,0),turn=(0,2,0))),(.60,dict(head=(-2,16,5),hips=(.016,-.011,0),turn=(0,8,0))),(.80,dict(head=(-1,14,5),hips=(.016,-.011,0),turn=(0,8,0))),(1,{})],both(breath(1,2),wheel()),True)
def glide(u,v):
    st,duty=.46,.60
    for q,p in (('L',0.),('R',.5)):
        x=(u-p)%1
        if x<duty:k=x/duty;v['f'+q]=A_([.115,st*(.5-k)+.02,0,9,-14*max(0,1-k/.18)+30*max(0,(k-.62)/.38)**1.5])
        else:k=(x-duty)/(1-duty);e=k*k*(3-2*k);v['f'+q]=A_([.115,st*(e-.5)+.02,.085*sin(np.pi*k)+.010*(1-k),9,30*(1-k)**1.5-14*max(0,(k-.6)/.4)])
    w=tau*u;c=np.cos(w);add(v,hips=(.016*np.cos(w-1.8),-.024-.011*np.cos(2*w),.015),turn=(2,-5*c,-2.2*np.cos(w-1.8)),spine=(3+sin(2*w),8*c,1.5*np.cos(w-1.8)),R=(0,0,.22*c),L=(0,0,-.05*c),head=(0,0,0),wL=(3*sin(2*w-.6),0,0,0,2*sin(2*w-1),4*sin(2*w-1.3)),wR=(3*sin(2*w-.6),0,0,0,2*sin(2*w-1),4*sin(2*w-1.3)));v['turn'][1]-=0
WK=dict(turn=(0,0,0),spine=(0,0,0),head=(0,0,0),hips=(0,0,0),**W(tuple(A_(IN[0])*.35),tuple(A_(IN[1])*.35)));WK.update(OPEN('L',(.52,-.66,.30))) if k2 else 0
C['walk']=(1.10,[(0,WK),(1,WK)],both(glide,wheel(.45)),True)
PT=lambda q,x,p=(.6,-.7,-.4):{q:x,q+'p':p}
# a flick of the right hand, as if he were tossing away a crumb
C['attack']=(1.05,[(0,{}),(.30,dict(hips=(-.02,-.03,-.05),turn=(-1,-26,-2),spine=(-4,-22,-3),head=(-2,0,4),R=(-.10,.02,.52),Rp=(1,-.2,.1),Ra=(.2,1,-.2),Re=(-1,.2,-.3),Rg=(.7,),**W((-6,-8,0,0,0,0),(8,-10,0,0,0,0)))),
 (.37,dict(R=(-.12,.03,.50))),(.45,dict(hips=(.02,-.05,.07),turn=(4,14,2),spine=(7,20,2),head=(3,0,-2),R=(.34,.10,.94),Rp=(.7,-.8,0),Ra=(1,.4,0),Re=(.15,.05,1),Rg=(0,),fR=(.15,-.05,0,16,16),fL=(.155,.12,0,12,0),**W(tuple(A_(OUT[0])*.35),tuple(A_(OUT[1])*.4)))),
 (.56,dict(turn=(4,16,2),spine=(7,24,2),R=(.42,.06,.92),Rg=(.05,),hips=(.02,-.048,.065))),(.76,dict(hips=(.01,-.02,.02),R=(.44,-.55,.45),Rg=(.2,),fR=(.155,-.05,0,16,2),fL=(.155,.07,0,14,0))),(1,{})],wheel(.6),False)
# the long left sleeve swept across like a curtain
C['attack2']=(1.10,[(0,{}),(.30,dict(hips=(.03,-.03,-.04),turn=(0,-30,2),spine=(2,-34,2),head=(0,0,-3),L=(-.42,-.02,.60),Lp=(.8,.3,.3),La=(0,1,.3),Le=(-1,.1,.1),Lg=(.3,),**W((0,16,0,.05,0,0),(0,0,0,0,0,0)))),
 (.46,dict(hips=(-.01,-.05,.06),turn=(3,20,-2),spine=(6,24,-2),head=(2,0,2),L=(.55,.18,.80),Lp=(.5,-.9,-.1),La=(-.4,1,.2),Le=(.8,.1,.7),Lg=(0,),fL=(.155,.13,0,14,0),fR=(.15,-.05,0,16,14),**W(tuple(A_(OUT[0])*.55),tuple(A_(OUT[1])*.2)))),
 (.56,dict(turn=(3,28,-2),spine=(6,34,-2),L=(.90,.08,.42),Le=(1,.1,.2),Lg=(0,))),(.76,dict(L=(.50,-.50,.45),Lg=(.15,),hips=(0,-.02,.02),fL=(.155,.07,0,14,0),fR=(.155,-.05,0,16,2))),(1,{})],wheel(.6),False)
# both palms, pushed out from the chest
C['attack3']=(1.10,[(0,{}),(.32,dict(hips=(0,-.05,-.07),turn=(-3,0,0),spine=(-9,0,0),head=(-3,0,0),R=(.05,-.12,.46),L=(.05,-.12,.46),Rp=(1,-.3,-.4),Lp=(1,-.3,-.4),Ra=(-1,.3,0),La=(-1,.3,0),Re=(0,1,.15),Le=(0,1,.15),Rg=(.3,),Lg=(.3,),**W(tuple(A_(IN[0])*.6),tuple(A_(IN[1])*.6)))),
 (.45,dict(hips=(0,-.07,.10),turn=(5,0,0),spine=(12,0,0),head=(4,0,0),R=(.12,.02,.98),L=(.12,.02,.98),Re=(0,1,.5),Le=(0,1,.5),Rg=(0,),Lg=(0,),fL=(.16,.17,0,10,0),fR=(.155,-.07,0,16,20),**W(tuple(A_(OUT[0])*.8),tuple(A_(OUT[1])*.8)))),(.58,dict(hips=(0,-.066,.095),spine=(11,0,0),R=(.18,.0,.95),L=(.18,.0,.95))),(.78,dict(hips=(0,-.03,.03),fL=(.155,.09,0,14,0),fR=(.155,-.05,0,16,3),R=(.38,-.5,.5),L=(.30,-.45,.52))),(1,{})],wheel(.6),False)
# a snap of the fingers above his head; when he has wings, they beat
C['attack4']=(1.15,[(0,{}),(.30,dict(hips=(.01,.0,-.03),turn=(-2,-8,-2),spine=(-10,-8,-4),head=(-9,0,3),R=(.30,.80,.20),Rp=(1,.1,.0),Ra=(-.3,.2,1),Re=(0,1,.1),Rg=(.75,),**W(tuple(A_(OUT[0])*1.05),tuple(A_(OUT[1])*1.15+[0,-14,0,0,0,0])))),(.40,dict(R=(.30,.84,.16),Rg=(.8,))),
 (.47,dict(hips=(.01,-.06,.06),turn=(5,8,0),spine=(12,10,2),head=(6,0,0),R=(.24,.20,.92),Re=(0,.2,1),Ra=(-1,.3,0),Rg=(.1,),fR=(.155,-.05,0,16,16),**W(*({2:((6,40,0,-.6,-16,18),)*2,3:((8,20,0,.1,-8,14),(-34,42,0,.05,-22,24))}.get(STAR,((0,)*6,)*2))))),(.60,dict(hips=(.01,-.055,.055),spine=(11,9,2),R=(.26,.10,.93))),(.80,dict(R=(.42,-.5,.5),hips=(.01,-.02,.01),fR=(.155,-.05,0,16,2))),(1,{})],wheel(.6),False)
# Throws your power away: he beckons it out of you, closes his fist on it, looks at it, and tosses it over his shoulder
C['cast']=(1.95,[(0,{}),(.16,dict(hips=(-.01,-.02,.06),turn=(3,14,0),spine=(6,14,2),head=(2,0,-3),R=(.10,.06,.98),Rp=(.7,-.8,0),Ra=(1,.1,-.1),Re=(.05,.15,1),Rg=(0,),**W(tuple(A_(OUT[0])*.45),tuple(A_(OUT[1])*.45)))),(.27,dict(R=(.08,.08,.97),Rg=(.12,))),
 (.36,dict(hips=(-.01,-.03,-.03),turn=(-2,-14,-1),spine=(-5,-14,-2),head=(6,-12,-8),R=(.02,.02,.46),Rp=(1,-.4,0),Ra=(-.4,.6,.6),Re=(-.4,.8,.3),Rg=(1,),**W(tuple(A_(IN[0])*.7),tuple(A_(IN[1])*.7)))),(.50,dict(R=(.02,.06,.46),Rg=(1,),head=(9,-13,-10),hips=(-.01,-.03,-.03))),
 (.61,dict(hips=(.01,-.0,-.04),turn=(-4,-26,-2),spine=(-13,-24,-5),head=(-10,6,4),R=(.34,.66,-.30),Rp=(1,.4,.3),Ra=(.2,.2,-1),Re=(.1,1,-.6),Rg=(0,),L=(.62,-.20,.50),La=(1,.3,-.3),Le=(.5,.2,1),Lg=(.05,),**W(tuple(A_(OUT[0])*1.1),tuple(A_(OUT[1])*1.25)))),
 (.74,dict(hips=(.01,-.0,-.035),spine=(-12,-20,-5),head=(-9,8,5),R=(.40,.60,-.26),L=(.66,-.24,.46))),(.88,dict(R=(.42,-.5,.35),Re=(.1,-.6,.7),Rg=(.2,))),(1,{})],lambda u,v:add(v,ring=np.full(3,360*ss(u,.22,.98))),False)
C['hit']=(.47,[(0,{}),(.28,dict(hips=(0,-.05,-.08),turn=(-5,-22,-4),spine=(-14,-14,-7),head=(-12,-10,-6),R=(.5,-.5,.4),Rg=(.1,),**W((14,-10,0,0,8,-8)))),(.55,dict(hips=(0,-.04,-.05),spine=(-6,-8,-3),head=(-4,-4,-2))),(1,{})],None,False)
C['hit2']=(.53,[(0,{}),(.28,dict(hips=(.02,-.08,-.05),turn=(7,14,5),spine=(20,16,8),head=(16,12,8),R=(.12,-.45,.5),Rg=(.5,),**W((-6,18,0,0,-6,8)))),(.55,dict(hips=(.01,-.05,-.03),spine=(10,6,3),head=(6,4,3))),(1,{})],None,False)
# a bow, with the hand on the heart and the smile never leaving
BO=dict(R=(-.42,-.18,.52),Rp=(1,-.4,-.2),Ra=(0,1,.2),Re=(-1,.2,.1),Rg=(.05,))
C['salute']=(2.2,[(0,{}),(.22,dict(BO,spine=(-4,0,0),head=(-4,0,0),turn=(0,0,0),L=(.80,-.45,.25),Lp=(.4,-1,-.5),La=(1,.3,-.4),Le=(1,-.1,.5),Lg=(.08,),**W(tuple(A_(OUT[0])*.5),tuple(A_(OUT[1])*.5)))),(.44,dict(BO,spine=(27,-4,0),head=(12,0,-5),turn=(5,0,0),hips=(0,-.03,-.06),fR=(.15,-.16,0,20,8),L=(.88,-.30,.10),**W(tuple(A_(OUT[0])*.9),tuple(A_(OUT[1])*.9)))),(.62,dict(BO,spine=(26,-4,0),head=(8,0,-6),turn=(5,0,0),hips=(0,-.03,-.06),fR=(.15,-.16,0,20,8),L=(.88,-.30,.10))),(.82,dict(spine=(-3,0,0),head=(-2,0,2),turn=(0,2,0),fR=(.155,-.05,0,16,0))),(1,{})],wheel(1),False)
C['display']=(2.8,[(0,{}),(.24,dict(OPEN('L',(.80,.10,.42)),**OPEN('R',(.80,.10,.42)),hips=(0,.0,.0),turn=(-2,0,0),spine=(-12,0,0),head=(-10,0,0),**W(*OUT))),(.46,dict(OPEN('L',(.84,.22,.34)),**OPEN('R',(.84,.22,.34)),spine=(-14,-10,0),head=(-13,-12,-5),**W(tuple(A_(OUT[0])*1.15),tuple(A_(OUT[1])*1.15)))),(.66,dict(OPEN('L',(.84,.20,.34)),**OPEN('R',(.84,.20,.34)),spine=(-14,10,0),head=(-13,12,5),**W(tuple(A_(OUT[0])*1.1),tuple(A_(OUT[1])*1.1)))),(.84,dict(spine=(-3,0,0),head=(-2,0,0))),(1,{})],both(breath(.8,2),lambda u,v:add(v,ring=np.full(3,360*ss(u,.12,.95)))),False)
# he laughs at you behind a finger
C['taunt']=(2.1,[(0,{}),(.18,dict(R=(-.34,.36,.40),Rp=(1,-.7,.3),Ra=(.1,.6,1),Re=(-.3,1,-.1),Rg=(.55,),head=(6,-14,-8),spine=(4,-10,0),turn=(0,-6,0),**W((0,8,0,.0,0,3)))),(.30,dict(spine=(-3,-10,0),head=(-3,-12,-9))),(.38,dict(spine=(4,-10,0),head=(6,-13,-8))),(.46,dict(spine=(-3,-10,0),head=(-3,-12,-9))),(.54,dict(spine=(4,-10,0),head=(6,-13,-8),R=(-.34,.36,.40),Re=(-.3,1,-.1))),(.70,dict(OPEN('R',(.62,-.10,.62)),spine=(-6,8,0),turn=(0,6,0),head=(-6,6,8))),(.84,dict(OPEN('R',(.66,-.12,.60)),spine=(-6,8,0),head=(-6,6,8))),(1,{})],wheel(.7),False)
C['watch']=(3.2,[(0,{}),(.20,dict(hips=(-.02,-.012,0),turn=(0,-14,0),spine=(1,-12,0),head=(-2,-38,-5))),(.38,dict(hips=(-.02,-.012,0),turn=(0,-14,0),spine=(1,-12,0),head=(0,-40,-6))),(.58,dict(hips=(.02,-.012,0),turn=(0,12,0),spine=(1,12,0),head=(-2,38,5))),(.78,dict(hips=(.02,-.012,0),turn=(0,12,0),spine=(1,12,0),head=(0,40,6))),(1,{})],both(breath(.8,1),wheel(.8)),False)
# he sinks inside his own robe, and goes down on his side with the wings over him
D3={2:((-34,40,0,-.45,-12,20),(-34,40,0,-.45,-12,20)),3:((4,10,0,.25,-6,10),(-66,46,0,.12,-18,18))}.get(STAR,((0,)*6,)*2)
END=dict(hips=(.0,-.60,-.04),turn=(24,-4,3),spine=(66,2,6),head=(88,10,10),R=(.30,-.52,.74),Ra=(.3,.1,1),Re=(.4,1,.2),Rg=(.12,),L=(.36,-.44,.76),La=(-.3,.1,1),Le=(.3,1,.2),Lg=(.12,),fL=(.17,-.26,0,12,66),fR=(.17,-.29,0,14,66),**W(*D3))
def dropped(u,v):v['ring']=v['ring']+A_([14,-10,20])*ss(u,.06,.5);v['fall']=A_([2.7*max(0,(u-t)*2.0)**2*2.2 for t in (.16,.24,.31)])      # his cups and mirrors come down one after another
C['death']=(2.0,[(0,{}),(.12,dict(hips=(0,-.05,-.08),turn=(-5,-10,-3),spine=(-16,-8,-6),head=(-16,-6,-6),R=(.62,-.25,.42),L=(.52,-.30,.42),Rg=(.05,),Lg=(.05,),**W(tuple(A_(OUT[0])*.6),tuple(A_(OUT[1])*.5)))),
 (.34,dict(hips=(.0,-.46,-.02),turn=(6,-6,0),spine=(18,2,2),head=(16,0,4),R=(.30,-.62,.55),L=(-.10,-.42,.55),fL=(.15,-.20,0,10,60),fR=(.15,-.22,0,12,60),**W(tuple(A_(D3[0])*.4),tuple(A_(D3[1])*.4)))),(.50,dict(hips=(.0,-.47,.0),turn=(6,-4,0),spine=(10,2,0),head=(-6,0,4),R=(.34,-.60,.56),fL=(.15,-.20,0,10,60),fR=(.15,-.22,0,12,60))),
 (.72,END),(.80,{**END,'spine':(63,2,6),'head':(84,10,10)}),(1,{**END,'hips':(.0,-.61,-.04),'spine':(68,2,6),'head':(92,12,12)})],dropped,False)
if __name__=='__main__':run(tag,Mv,C,sys.argv[2].split(',') if len(sys.argv)>2 else None,slide=('ring_a','ring_b','ring_c') if k3 else ())
