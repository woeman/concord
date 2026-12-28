from human import *
def man(age=.45,weight=.35,ethnic=(.75,.25,0),face={},extra={}):
    m={}
    for n,w in zip(('caucasian','african','asian'),ethnic):
        m[f'macrodetails/{n}-male-old']=w*age;m[f'macrodetails/{n}-male-young']=w*(1-age)
    for a,w in (('old',age),('young',1-age)):
        m[f'macrodetails/universal-male-{a}-maxmuscle-maxweight']=w*weight;m[f'macrodetails/universal-male-{a}-maxmuscle-averageweight']=w*(1-weight)
    m.update(face);m.update(extra);return {k:v for k,v in m.items() if v}
BULL=man(face={'nose/nose-hump-incr':.55,'nose/nose-scale-vert-incr':.45,'nose/nose-scale-depth-incr':.35,'nose/nose-width1-incr':.35,'nose/nose-flaring-incr':.5,'nose/nose-volume-incr':.3,
  'eyebrows/eyebrows-trans-down':.35,'eyebrows/eyebrows-trans-forward':.75,'eyebrows/eyebrows-angle-down':.45,'forehead/forehead-trans-backward':.3,'cheek/*-cheek-bones-incr':.7,'cheek/*-cheek-inner-decr':.45,'cheek/*-cheek-volume-decr':.4,
  'chin/chin-width-incr':.5,'chin/chin-prominent-incr':.3,'head/head-rectangular':.45,'head/head-age-incr':.55,'head/head-scale-depth-incr':.2,'eyes/*-eye-bag-incr':.6,'eyes/*-eye-push1-in':.4,'eyes/*-eye-height2-decr':.35,'eyes/*-eye-eyefold-down':.4,'mouth/mouth-laugh-lines-in':.7,'mouth/mouth-angles-down':.3,'mouth/mouth-scale-horiz-incr':.3},
 extra={'neck/neck-scale-horiz-incr':1.,'neck/neck-scale-depth-incr':.8,'neck/neck-back-scale-depth-incr':.6,'torso/torso-vshape-incr':.8,'torso/torso-muscle-dorsi-incr':.9,'torso/torso-muscle-pectoral-incr':.8,'torso/torso-scale-depth-incr':.5,'arms/*-upperarm-shoulder-muscle-incr':.9,'arms/*-upperarm-muscle-incr':.6,'arms/*-lowerarm-muscle-incr':.8,'hands/*-hand-scale-incr':.7,'hands/*-hand-fingers-diameter-incr':.5,'stomach/stomach-tone-incr':.8})
def tris(q):
    o=[]
    for f in q:
        for i in range(1,len(f)-1):o.append((f[0],f[i],f[i+1]))
    return np.array(o)
def woman(age=.4,lean=.6,muscle=.6,ethnic=(.75,.25,0),extra={}):      # lean: 0 of common weight, 1 as thin as she can be; muscle: 0 common, 1 all of it
    m={}
    for n,w in zip(('caucasian','african','asian'),ethnic):m[f'macrodetails/{n}-female-old']=w*age;m[f'macrodetails/{n}-female-young']=w*(1-age)
    for a,w in (('old',age),('young',1-age)):
        for u,k in (('maxmuscle',muscle),('averagemuscle',1-muscle)):
            for z,q in (('minweight',lean),('averageweight',1-lean)):m[f'macrodetails/universal-female-{a}-{u}-{z}']=w*k*q
    m.update(extra);return {k:v for k,v in m.items() if v}
