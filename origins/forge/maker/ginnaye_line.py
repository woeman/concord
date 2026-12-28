# Where each of the Ginnaye stands, how he holds himself, and what of a man's skeleton he keeps (used by ginnaye.py and ginnaye_moves.py)
import sys
STAR=int(sys.argv[1])
#        x     z    turn  face  cloth size  what he carries: 'round' a round shield, 'great' stands behind the great one, '' his spear alone
MEN={1:[(0,0,0,0,0,1.,'round')],
     2:[(0,.16,0,0,0,1.,'round'),(-.46,-.16,10,1,1,.97,'round'),(.46,-.16,-10,2,1,.98,'round')],
     3:[(0,.14,0,0,0,1.03,'great'),(-.34,-.06,7,1,1,1.,''),(.35,-.08,-7,2,1,.99,'lean'),(-.62,-.34,14,3,0,.96,''),(.64,-.36,-14,4,0,.95,'round')]}[STAR]
LINKS={1:0,2:2,3:1}[STAR]
FACES=[{'head/head-rectangular':.5,'nose/nose-scale-vert-incr':.4,'head/head-age-incr':.3} if STAR>1 else {'head/head-rectangular':.55,'cheek/*-cheek-volume-decr':.9,'cheek/*-cheek-inner-decr':.6,'head/head-age-incr':.6,'forehead/forehead-scale-vert-incr':.2},
       {'head/head-square':.7,'nose/nose-scale-horiz-incr':.6,'chin/chin-width-incr':.6,'nose/nose-volume-incr':.4},
       {'head/head-oval':.7,'cheek/*-cheek-volume-decr':.8,'nose/nose-hump-incr':.8,'nose/nose-scale-vert-incr':.6,'head/head-age-incr':.8},
       {'head/head-invertedtriangular':.7,'nose/nose-scale-horiz-incr':.3,'mouth/mouth-scale-horiz-incr':.5,'eyes/*-eye-scale-decr':.3},
       {'head/head-round':.5,'nose/nose-scale-horiz-incr':.7,'cheek/*-cheek-bones-incr':1.,'head/head-age-incr':.5,'chin/chin-height-decr':.3}]
W_=.10 if STAR==1 else .13
def STAND(i):
    k=MEN[i][6];s=dict(hips=(0,-.012,0),turn=(0,0,0),spine=(2,0,0),head=(3,0,0),R=(.44,-.26,.42),Ra=(0,1,.0),Rp=(1.,-.9,-.35),fL=(W_,.05,0,14,0),fR=(W_,-.04,0,22,0),
        L=(.22,-.44,.40),La=(0,1,0),Le=(.10,0,1.),Lp=(1.,-.5,-.5),Lg=(1,))
    if STAR==1:s.update(L=(.38,-.50,.26),Le=(.75,0,.8),spine=(4,0,0),head=(4,4,0),turn=(0,-4,0))
    if k=='great':s.update(R=(.46,-.18,.34),L=(.10,-.30,.465),La=(1,0,0),Le=(0,.3,1.))
    if k=='':s.update(L=(.12,-.74,.30),La=(.4,.2,1),Le=(0,0,0),Lp=(1,-.3,-.6))
    if k=='lean':s.update(L=(-.10,-.42,.50),La=(.8,.5,.2),Le=(0,0,0),Lp=(1,-.8,-.2))
    return s
KEEP_=['hips','spine_01','spine_03','head']+[f'{a}_{S}_0{k}' for S in 'LR' for a in ('arm','leg') for k in (1,2,3)]+[f'tail_{S}_{k+1}' for S in 'LR' for k in range(LINKS)]
INTO={'root':{'hips':1},'spine_02':{'spine_01':.4,'spine_03':.6},'neck_01':{'spine_03':.5,'head':.5},'jaw':{'head':1}}
for S in 'LR':
    INTO[f'arm_{S}_collar']={'spine_03':1};INTO[f'arm_{S}_twist']={f'arm_{S}_02':.5,f'arm_{S}_03':.5};INTO[f'toe_{S}']={f'leg_{S}_03':1}
    for f in ('thumb','index','fist'):
        for k in (1,2,3):INTO[f'{f}_{S}_{k}']={f'arm_{S}_03':1}
GREAT=(0,.735,.58)      # the middle of the great shield, from the ground where the first man stands
