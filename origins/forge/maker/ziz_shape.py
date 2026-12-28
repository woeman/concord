# The measures of the Ziz, shared by its maker and its movements. One and two stars: a heron. Three: the same bird grown until its legs are towers in the sea.
import copy,numpy as np,bird as bd
def spec(STAR):
    S=copy.deepcopy(bd.EAGLE);S.update(head=1.32,beak='wade',bill=.32,
        line=[('rump',(0,.905,-.330),.078),('hips',(0,.965,-.215),.128),('spine',(0,1.055,-.060),.172),('chest',(0,1.140,.090),.172),('neck_1',(0,1.245,.225),.108),('neck_2',(0,1.375,.292),.078),('neck_3',(0,1.515,.215),.064),('neck_4',(0,1.655,.130),.058),('head',(0,1.775,.175),.058)],
        keel=((0,1.075,.120),(.150,.170,.140)),shoulder=((.128,1.165,.020),(.072,.110,.130)),belly=((0,.985,-.050),(.148,.130,.210)),
        leg=dict(hip=(.078,.960,-.080),knee=(.100,.790,.045),ankle=(.104,.415,-.050),foot=(.112,.050,.015),thigh=(.104,.070),shin=(.064,.036),shank=(.0275,.0245),toe=1.18,end=(.102,.600,.0)),
        tail=dict(at=(0,.900,-.345),dir=(0,-.62,-.78),n=7,L=.34,w=.125,fan=20))
    S['wing'].update(at=(.122,1.195,-.010),scale={1:.92,2:1.12,3:1.44}[STAR],arm=.60,root=.82)
    if STAR==3:
        S.update(head=1.42,line=[('rump',(0,.945,-.350),.095),('hips',(0,1.015,-.225),.160),('spine',(0,1.130,-.075),.212),('chest',(0,1.250,.070),.222),('neck_1',(0,1.415,.165),.158),('neck_2',(0,1.560,.195),.122),('neck_3',(0,1.695,.175),.104),('neck_4',(0,1.815,.155),.092),('head',(0,1.930,.185),.080)],
            keel=((0,1.175,.125),(.195,.215,.170)),shoulder=((.165,1.290,.010),(.092,.140,.155)),belly=((0,1.030,-.040),(.205,.165,.240)),
            leg=dict(hip=(.125,1.010,-.050),knee=(.170,.880,.045),ankle=(.196,.700,.010),foot=(.232,.110,.030),thigh=(.150,.122),shin=(.118,.108),shank=(.10,.13),toe=1.,stiff=1,end=(.194,.715,.012)),
            tail=dict(at=(0,.940,-.370),dir=(0,-.66,-.75),n=9,L=.50,w=.165,fan=26))
        S['wing'].update(at=(.165,1.330,-.030),w=.150,root=.95)
    return S
# at three stars: where the ships start (degrees round him), how far out, how big
SHIPS=((38,.60,1.),(152,.64,.86),(268,.58,.72))
