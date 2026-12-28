# Ashmedai's measures, shared by his maker and his movements
import numpy as np,copy,sys
import bird as bd
HEAD=1.30;STAR_=int(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1] in '123' else 1
#        y    half width  front  back
TRUNK=[(1.50,.082,.078,-.060),(1.475,.098,.088,-.074),(1.44,.140,.100,-.092),(1.41,.172,.116,-.104),(1.37,.190,.136,-.112),(1.30,.188,.152,-.114),(1.22,.172,.154,-.106),(1.12,.160,.150,-.092),(1.02,.168,.154,-.086),(.92,.186,.142,-.100),(.80,.204,.140,-.098)]
KA=np.arange(8)/8*2*np.pi;KNEE=.50
GOWN={1:.155,2:.215,3:.215}[STAR_];TRAIN={1:(.05,.30),2:(.06,.36),3:(.08,.52)}[STAR_];FLARE={1:(.170,.02),2:(.215,.12),3:(.235,.06)}[STAR_];EDGE={1:(.62,.70),2:(.86,.84),3:(.70,.74)}[STAR_];FOLDS={1:17,2:19,3:21}[STAR_];PANEL={1:.60,2:.62,3:.64}[STAR_];BAG=(.40,.14) if STAR_!=2 else (.34,.24)
def wingspec(STAR):
    S=copy.deepcopy(bd.EAGLE);S['wing'].update(at=(.085,1.345,-.125),scale={1:1.,2:1.90,3:1.95}[STAR],arm=.62,root=.80,w=.150,out=(1,.10,-.30),up=(0,.95,.12));S['leg'].update(ankle=(.158,.400,.012),foot=(.186,.058,.030),shank=(.060,.050),toe=1.62);return S
class Shim:      # lets bird.py's wing makers work on a person: the breastbone is his 'chest'
    def __init__(s,P,S):s.S=S;s.lay=bd.wingplan(S['wing']);s.P=P;s.UP=P.UP;s.J=P.J;s.B=['chest' if b=='spine_03' else b for b in P.B]
    wframe=bd.Bird.wframe;foot=bd.Bird.foot;toes=bd.Bird.toes
def build_joints(P,STAR):
    J=P.J
    for i,a in enumerate(KA):d=np.array([np.sin(a),0,np.cos(a)]);P.add(f'robe_{i}_1','hips',d*[.19,0,.15]+[0,.99,0]);P.add(f'robe_{i}_2',f'robe_{i}_1',d*[.30,0,.27]+[0,KNEE,0])
    for S in 'LR':
        b=BAG[0 if S=='L' else 1];p=J[f'arm_{S}_twist']*.45+J[f'arm_{S}_03']*.55+[0,-.05,0];P.add(f'sleeve_{S}_1',f'arm_{S}_twist',p);P.add(f'sleeve_{S}_2',f'sleeve_{S}_1',p+[0,-.5*b,0])
    if STAR>1:P.add('hair_1','head',J['neck_01']+[0,.0,-.075]);P.add('hair_2','hair_1',J['hair_1']+[0,-.16,-.04])
    if STAR==2:
        p=J['arm_L_03']+[0,-.05,0]
        for i in range(3):P.add(f'chain_{i+1}','arm_L_03' if i==0 else f'chain_{i}',p+[0,-.30*i,0])
    if STAR==3:[P.add('ring_'+q,'root',[0,1.42,.30]) for q in 'abc']
    if STAR>1:
        S=wingspec(STAR);w=S['wing'];lay=bd.wingplan(w);T=Shim(P,S)
        for q,m in (('L',1),('R',-1)):
            R=T.wframe(m);at=np.array(w['at'])*[m,1,1.];Q=lambda uv,n=0:at+R@np.array([uv[0],uv[1],n]);E,W=[np.array(w[k])*w['scale'] for k in 'EW']
            P.add(f'wing_{q}_1','spine_03',at);P.add(f'wing_{q}_2',f'wing_{q}_1',Q(E));P.add(f'wing_{q}_3',f'wing_{q}_2',Q(W))
            for i,(r,d,L_) in enumerate(lay['fans']):P.add(f'fan_{q}_{i+1}',f'wing_{q}_{2 if i<2 else 3}',Q(r));P.add(f'flex_{q}_{i+1}',f'fan_{q}_{i+1}',Q(r+d*L_*.52,-.02))
    print(len(P.B),'joints')

import numpy as _n
HERALD=dict(arm=(8,64,-78),fan=(-98,-96,-93,-89,-84))      # his wings when half shut: the wrist stands high, the long feathers hang to the floor
