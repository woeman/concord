# The measures of the Scorpion Bird-man, shared by his maker and his movements: a bird that stands as upright as a gatepost, with room on his shoulders for a man's head.
import copy,numpy as np,bird as bd
def spec(STAR):
    S=copy.deepcopy(bd.EAGLE);S.update(head=1.,beak='man',
        line=[('rump',(0,.625,-.310),.100),('hips',(0,.705,-.205),.172),('spine',(0,.880,-.070),.218),('chest',(0,1.075,.030),.222),('neck_1',(0,1.250,.050),.150),('head',(0,1.390,.060),.120)],
        keel=((0,1.000,.115),(.235,.255,.185)),shoulder=((.215,1.120,-.010),(.125,.175,.175)),belly=((0,.740,-.040),(.195,.160,.225)),
        leg=dict(hip=(.105,.720,-.070),knee=(.132,.480,.060),ankle=(.136,.225,-.015),foot=(.146,.058,.030),thigh=(.140,.108),shin=(.098,.074),shank=(.058,.052),toe=1.52,hem=.10),
        tail=dict(at=(0,.660,-.330),dir=(0,-.79,-.61),n=7,L=.62,w=.150,fan=17))
    if STAR<3:      # carved from one block: he leans, slender in the leg, and his shut wings make the width of him
        S.update(line=[('rump',(0,.560,-.380),.082),('hips',(0,.680,-.255),.140),('spine',(0,.870,-.115),.158),('chest',(0,1.070,.020),.168),('neck_1',(0,1.245,.055),.150),('head',(0,1.390,.060),.120)],
            keel=((0,1.010,.105),(.158,.235,.180)),shoulder=((.105,1.140,-.020),(.085,.130,.150)),belly=((0,.715,-.060),(.150,.185,.205)));S['leg'].update(hip=(.104,.660,-.070),knee=(.126,.455,.045),thigh=(.104,.080),shin=(.074,.062),shank=(.050,.046),hem=.0)
        S['tail'].update(at=(0,.600,-.400),L=.60,w=.135,fan=10)
    S['wing'].update(at=(.205,1.185,-.045),scale={1:1.14,2:1.22,3:1.42}[STAR],arm=.72,root=1.0,w=.150)
    return S
# how each scorpion's tail is held at rest: the middle of every joint from the root up, how thick, then the bulb and the point of the sting
def stings(STAR):
    if STAR==1:return [([(.02,.690,-.330),(.10,.650,-.500),(.22,.720,-.640),(.32,.860,-.715),(.39,1.030,-.720),(.42,1.175,-.650),(.42,1.255,-.525)],[.098,.093,.087,.081,.075,.068,.059],(.42,1.255,-.410),(.41,1.100,-.330))]
    if STAR==2:return [([(.02,.690,-.330),(.11,.680,-.530),(.23,.820,-.690),(.34,1.030,-.770),(.42,1.270,-.775),(.45,1.500,-.700),(.44,1.650,-.570)],[.104,.098,.092,.086,.079,.072,.062],(.43,1.685,-.445),(.41,1.510,-.340))]
    P=[(.085,.700,-.330),(.170,.700,-.560),(.235,.880,-.760),(.285,1.130,-.860),(.320,1.420,-.880),(.345,1.700,-.820),(.355,1.940,-.690),(.350,2.085,-.510)]
    return [([(m*x,y,z) for x,y,z in P],[.108,.102,.097,.092,.086,.080,.073,.064],(m*.340,2.120,-.375),(m*.320,1.935,-.260)) for m in (1,-1)]
HEADK=1.86;HEADC=(0,.715,.030)      # how much larger than life the head is, and the place in a man's head that sits on the top joint of the neck

# his shut wing, seen from the side (z, y), from the shoulder round by the breast to the point and back along the spine
WING=[(-.030,1.275),(.085,1.240),(.175,1.130),(.180,.960),(.135,.800),(.010,.665),(-.190,.550),(-.420,.450),(-.590,.405),(-.640,.410),(-.590,.540),(-.470,.750),(-.350,.960),(-.230,1.140),(-.130,1.240)]
WA,WB=np.array([.055,1.235]),np.array([-.610,.420])      # its shoulder and its point: feathers lie along this line
