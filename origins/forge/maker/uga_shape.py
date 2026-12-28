# Ugallu's measures, shared by his maker and his movements
import numpy as np,copy
import bird as bd
HEAD=1.16;KN=8;KA=np.arange(KN)/KN*2*np.pi;HK_={1:1.10,2:1.12,3:1.14}      # HK_: how large the lion's head is
#        y    half width  front  back: his own hips, for the skirt
TRUNK=[(1.25,.215,.186,-.126),(1.15,.176,.168,-.106),(1.10,.166,.160,-.092),(1.05,.168,.156,-.090),(1.,.176,.156,-.100),(.95,.186,.148,-.108),(.90,.202,.144,-.110),(.85,.218,.148,-.104),(.80,.230,.156,-.098),(.70,.236,.162,-.096),(.60,.236,.160,-.096)]
TOE={1:1.16,2:1.50,3:1.62}
def tailpath(STAR):      # to his right at one star, to his left after that, as painted
    m=-1 if STAR==1 else 1;return np.array([(0,.96,-.10),(m*.05,.84,-.25),(m*.14,.66,-.32),(m*.30,.52,-.29),(m*.45,.53,-.22),(m*.52,.68,-.18)])
class Shim:      # lets bird.py's foot maker work on a person
    def __init__(s,P,STAR):
        S=copy.deepcopy(bd.EAGLE);k,a=P.J['leg_L_02'],P.J['leg_L_03'];t=(.285-k[1])/(a[1]-k[1]);S['leg'].update(ankle=tuple(k+(a-k)*t+[0,0,-.030]),foot=(a[0]+.004,.056,a[2]+.010),shank=(.064,.055),toe=TOE[STAR]);S['leg'].pop('end',None);s.S=S;s.J=P.J
    foot=bd.Bird.foot;toes=bd.Bird.toes
def build_joints(P,STAR):
    J=P.J;c=lion(P,STAR);J['jaw']=c+np.array([0,-.050,.037])*HK_[STAR]
    for i,a in enumerate(KA):d=np.array([np.sin(a),0,np.cos(a)]);P.add(f'kilt_{i}','hips',d*[.19,0,.14]+[0,.93,0])
    for i,p in enumerate(tailpath(STAR)[:5]):P.add(f'tail_{i+1}','hips' if i==0 else f'tail_{i}',p)
    P.add('mane_1','head',c+[0,-.02,-.14]);P.add('mane_2','mane_1',c+[0,-.22,-.22])
    if STAR>1:P.add('stream_1','head',c+[.16,.02,-.06]);P.add('stream_2','stream_1',c+[.34,.04,-.10]);P.add('panel','hips',[0,1.0,.16])
    if STAR==3:
        for q,m in (('L',1),('R',-1)):P.add('ear_'+q,'head',c+np.array([m*.075,.10,-.01])*HK_[3])
        P.add('storm_1','spine_03',[.22,1.42,-.14]);P.add('storm_2','storm_1',[.42,1.63,-.24]);P.add('storm_3','storm_1',[.59,1.41,-.16]);P.add('storm_4','hips',[.35,1.10,-.12])
    print(len(P.B),'joints')
def lion(P,STAR):return P.J['head']+[0,.080,.000]      # the middle of the lion's head
