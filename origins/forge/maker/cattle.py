# Cattle: one parametric bull, carved from formulas, with its own four-legged skeleton (prowl.py moves it). Everything is made for one side and mirrored,
# so a picture of a given size shows twice the detail. A look is a dict: see LOOK. The head is part of the same solid as the neck, so nothing parts when it turns.
import os,sys,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[HERE,os.path.join(HERE,'../flesh')]
from sculpt import *;from kit import *;from kit import n_
import beast
f4=np.float32
G_=lambda r,g,b:np.array([r,g,b])/255.
LOOK=dict(girth=1.,hump=.05,ribs=1.,bone=1.,leg=1.12,head=(0,1.09,.80),tilt=50.,hk=1.42,brow=1.,lap=1.,seed=3)
class Cattle:
    def __init__(s,look={},pre='',x=0.):
        s.k=k={**LOOK,**look};s.pre=pre;H=np.array(k['head'],float);h=k['hump'];s.H=H;t=np.radians(k['tilt']);s.R=np.array([[1,0,0],[0,np.cos(t),-np.sin(t)],[0,np.sin(t),np.cos(t)]]);s.x=x
        L=[('root',None,(0,0,0)),('hips','root',(0,1.00,-.54)),('spine_01','hips',(0,1.02,-.26)),('spine_02','spine_01',(0,1.02,.02)),('chest','spine_02',(0,1.0,.28)),('neck','chest',(0,1.02,.48)),('head','neck',tuple(H+s.R@np.array([0,-.03,.0]))),('jaw','head',tuple(s.o((0,-.085,.06)))),
           *[(f'tail_{i+1}','hips' if i==0 else f'tail_{i}',p) for i,p in enumerate([(0,1.09,-.80),(0,.97,-.885),(0,.80,-.915),(0,.63,-.93),(0,.47,-.945)])]]
        for S,m in (('L',1),('R',-1)):
            L+=[(f'fore_{S}_0','chest',(m*.11,1.08,.28)),(f'fore_{S}_1',f'fore_{S}_0',(m*.205,.80,.45)),(f'fore_{S}_2',f'fore_{S}_1',(m*.205,.64,.30)),(f'fore_{S}_3',f'fore_{S}_2',(m*.195,.36,.35)),(f'fore_{S}_4',f'fore_{S}_3',(m*.195,.145,.355)),
                (f'hind_{S}_1','hips',(m*.15,.93,-.56)),(f'hind_{S}_2',f'hind_{S}_1',(m*.20,.655,-.42)),(f'hind_{S}_3',f'hind_{S}_2',(m*.185,.415,-.69)),(f'hind_{S}_4',f'hind_{S}_3',(m*.185,.145,-.605))]
        s.B=[j[0] for j in L];s.UP={j[0]:j[1] for j in L};s.J={j[0]:np.array(j[2],float) for j in L};s.tip=(0,.30,-.955)
    def add(s,n,up,at):s.B.append(n);s.UP[n]=up;s.J[n]=np.array(at,float)
    # the head's own frame: poll at nought, muzzle along z, brow up y
    def o(s,a):return s.H+s.R@(np.asarray(a,float)*s.k['hk'])
    def i(s,p):return ((p-s.H.astype(f4))@s.R.astype(f4))/f4(s.k['hk'])
    def body(s,q):
        k=s.k;g=k['girth'];h=k['hump'];b=k['bone'];l=k['leg'];c_=lambda a,b_,ra,rb:cap(q,a,b_,ra,rb);P=lambda *a:path(q,*a);E=lambda *a:ell(q,*a);J=join
        x,y,z=q[...,0],q[...,1],q[...,2];tuck=.05*(k['ribs']-.4)
        d=E((0,.88,.16),(.285*g,.355,.40));d=J(d,E((0,.87+tuck,-.24),(.235*g,.262-tuck*.6,.36)),.10);d=J(d,E((0,.95,-.56),(.205,.205,.27)),.10)
        d=J(d,P([(0,1.06,-.74),(0,1.085,-.42),(0,1.095,-.08),(0,1.13+h,.20),(0,1.11+h,.42)],[.062,.066,.080,.130,.150]),.11)
        d=J(d,E((0,1.06+h*.8,.29),(.175+h*.35,.18+h*.9,.33)),.12);d=J(d,P([(0,1.02+h*.8,.10),(0,1.00+h*.3,-.22)],[.12+h*.4,.09]),.14)
        H=s.H;d=J(d,P([(0,1.02,.38),k.get('nape',(0,1.03+h*.62,.58)),tuple(H+[0,-.02,-.05])],[.265,.235+h*.12,.160]),.10);d=J(d,P([(0,.84,.44),k.get('throat',(0,.86,.60)),tuple(H+[0,-.17,-.05])],[.225,.195,.120]),.09)      # neck, deep from crest to throat
        d=J(d,E((.10,.70,.50),(.115,.17,.13)),.05);d=J(d,E((0,.76,.62),(.040,.30*k['lap'],.15)),.075);d=J(d,P([(0,.60,.58),(0,.74,.72),tuple(H+[0,-.24,.02])],[.036,.036,.045]),.07)      # brisket and dewlap
        # hind leg
        d=J(d,P([(.12,.96,-.58),(.165,.82,-.55),(.20,.665,-.43)],[.175,.168*l,.112*l]),.05);so=k.get('haunch',1.);d=J(d,E((.155,.80,-.70),(.088*l,.21,.105)),.05/so**2)
        d=J(d,P([(.20,.65,-.42),(.192,.53,-.555),(.186,.425,-.675)],[.104*l,.082*l,.058*l]),.035/so**2);d=J(d,P([(.185,.62,-.64),(.186,.43,-.725)],[.040*l,.030*l]),.030/so**2);d=J(d,E((.186,.415,-.695),(.060*l,.070*l,.068*l)),.018)
        d=J(d,P([(.186,.38,-.68),(.186,.18,-.615)],[.050*l,.046*l]),.022);d=J(d,P([(.187,.37,-.715),(.186,.19,-.655)],[.021*l,.020*l]),.012)
        d=J(d,E((.186,.150,-.605),(.062*l,.052*l,.060*l)),.018);d=J(d,P([(.186,.135,-.60),(.186,.085,-.575)],[.052*l,.064*l]),.016)
        # foreleg
        d=J(d,P([(.11,1.11,.25),(.19,.95,.34),(.215,.80,.45)],[.085,.140,.125*l]),.05);d=J(d,E((.205,.81,.27),(.082,.175,.115)),.05);d=J(d,P([(.212,.79,.45),(.208,.64,.315)],[.124*l,.094*l]),.04);d=J(d,E((.207,.635,.262),(.040,.052,.042)),.028)
        d=J(d,P([(.208,.63,.325),(.203,.51,.345),(.196,.38,.35)],[.104*l,.088*l,.060*l]),.03);d=J(d,E((.196,.360,.362),(.067*l,.072*l,.062*l)),.016)
        d=J(d,P([(.196,.33,.355),(.196,.18,.355)],[.052*l,.048*l]),.022);d=J(d,P([(.197,.32,.318),(.196,.19,.312)],[.021*l,.020*l]),.012)
        d=J(d,E((.196,.150,.358),(.063*l,.052*l,.060*l)),.018);d=J(d,P([(.196,.135,.362),(.196,.085,.385)],[.053*l,.065*l]),.016)
        for X,Y,Z in ((.196,.125,.300),(.186,.125,-.660)):d=J(d,E((X+.026,Y,Z),(.017,.022,.019)),.008);d=J(d,E((X-.026,Y,Z),(.017,.022,.019)),.008)      # dew claws
        # long muscles, one at a time
        for a,e,ra,rb,kk in (((.225,1.00,.26),(.232,.80,.40),.062,.045,.035),((.19,1.05,.38),(.222,.84,.49),.066,.052,.035),((.243,.71,.40),(.236,.55,.355),.044,.032,.022),((.165,.66,.37),(.170,.50,.370),.036,.024,.02),((.242,.60,.32),(.222,.40,.345),.026,.014,.016),((.255,.90,.27),(.240,.69,.29),.052,.036,.030),
            ((.215,1.0,-.60),(.240,.74,-.55),.080,.058,.035),((.215,.94,-.44),(.235,.70,-.42),.066,.046,.035),((.195,.88,-.73),(.200,.62,-.62),.056,.036,.032),((.240,.62,-.46),(.220,.44,-.64),.032,.016,.022),((.14,.92,.56),(.10,1.02+h*.4,.72),.060,.044,.040),((.17,.82,.55),(.09,.92,.74),.050,.036,.036)):so=k.get('haunch',1.) if a[2]<-.3 else 1.;d=J(d,cap(q,a,e,ra*l*so,rb*l*so),kk/so**2)      # haunch under 1: a smoother thigh
        # bones under the skin
        d=J(d,E((.160,1.060,-.40),(.052,.048,.070)),.05/b);d=J(d,E((.090,1.02,-.80),(.040,.042,.045)),.04);d=J(d,c_((.155,1.065,-.42),(.08,1.04,-.78),.028,.022),.07)
        for i in range(9):zz=.02-.082*i;d=J(d,E((0,1.140-.002*i,zz),(.022,.020+.006*b,.026)),.026)
        d=cut(d,P([(.265,.72,-.29),(.255,.90,-.30),(.20,1.02,-.32)],[.040*b,.040*b,.02]),.07)      # hollow of the flank
        d=d+f4(.008)*np.maximum(0,1-np.abs(x)/.05)*np.sin(y*62+z*20)*(z>.52)*(y<.86)*np.clip((.86-y)*8,0,1)      # the ragged edge of the dewlap
        return d
    def fine(s,q):      # a narrower, shorter muzzle: `muz` 1 is as wide as it comes
        m=s.k.get('muz',1.)
        if m==1.:return q
        q=q.copy();t=np.clip((q[...,2]-.14)/.18,0,1);t=t*t*(3-2*t);q[...,0]/=f4(1)-f4(1-m)*t;q[...,2]=np.where(q[...,2]>.2,.2+(q[...,2]-.2)/f4(.5+.5*m),q[...,2]);return q
    def skull(s,p):
        q=s.fine(s.i(p));q[...,0]=np.abs(q[...,0]);E=lambda *a:ell(q,*a);C=lambda a,b,ra,rb:cap(q,a,b,ra,rb);P=lambda *a:path(q,*a);J=join;w=s.k['brow']
        d=E((0,-.025,.045),(.108,.098,.115));d=J(d,E((0,.022,.095),(.098,.050,.120)),.03);d=J(d,E((0,.050,-.005),(.080,.045,.055)),.03)      # skull, flat forehead, poll
        d=J(d,P([(0,.012,.15),(0,.000,.27),(0,-.014,.365)],[.078,.066,.060]),.035);d=J(d,E((.066,-.080,.085),(.052,.092,.105)),.035);d=J(d,P([(0,-.075,.08),(0,-.075,.24),(0,-.066,.34)],[.075,.052,.048]),.03);d=J(d,P([(.080,-.030,.17),(.058,-.050,.27),(.040,-.050,.36)],[.036,.034,.036]),.026)
        if s.k.get('muz',1.)<1:d=J(d,P([(.070,-.098,.085),(.060,-.114,.165),(.044,-.108,.232)],[.056,.045,.026]),.040)      # the cheek runs on over the root of the jaw
        # bridge, cheeks, the ridge under the eye
        d=J(d,E((0,-.034,.380),(.094,.064,.062)),.03);d=J(d,E((.050,-.012,.405),(.040,.034,.034)),.018);d=J(d,E((.040,-.070,.370),(.048,.036,.056)),.018)      # broad muzzle, upper lip
        d=J(d,P([(.034,.010,.415),(.066,.004,.405),(.076,-.022,.398)],[.018,.022,.020]),.018);d=cut(d,E((.054,-.012,.442),(.0240,.0170,.034)),.008);d=cut(d,C((.068,-.018,.430),(.084,-.034,.400),.006,.003),.008)      # nostrils
        d=cut(d,C((0,-.018,.452),(0,-.075,.440),.0025,.003),.008)
        d=J(d,P([(.030,.066,.110),(.066,.062,.142),(.102,.040,.132),(.116,.010,.105)],[.022*w,.031*w,.031*w,.022]),.024)      # brow
        d=cut(d,E((.092,.012,.158),(.027,.021,.030)),.010);d=J(d,P([(.066,-.008,.182),(.094,-.017,.168),(.114,-.004,.135)],[.0095,.0105,.009]),.007);d=cut(d,P([(.070,-.030,.190),(.094,-.040,.172),(.112,-.030,.13)],[.003,.0045,.003]),.010)
        d=J(d,C((.074,.040,.012),(.125,.050,.004),.052,.050),.022)      # where the horn grows
        # ear: a cupped leaf, out and a little down
        r=q.copy();a=np.array([.108,-.050,.000],f4);r=r-a;u=n_(np.array([.95,-.16,-.22]));v=n_(np.cross(u,[0,.35,1.]));n=np.cross(u,v);e=np.stack([r@u.astype(f4),r@v.astype(f4),(r@n.astype(f4))*2.6],-1)
        er=path(e,[(0,0,0),(.08,.004,0),(.145,.002,0),(.235,-.006,0)],[.030,.058,.054,.007])/1.6;er=cut(er,path(e,[(.050,0,-.062),(.135,0,-.058),(.205,-.004,-.034)],[.036,.042,.010])/1.6,.006);d=J(d,er,.012)
        d=cut(d,E((0,-.118,.345),(.050,.022,.105)),.010)
        return d*f4(s.k['hk'])
    def solid(s,p):
        q=p.copy();q[...,0]=np.abs(q[...,0]);return s.score(join(s.skull(q),s.body(q),.045),q)
    # fine lines pressed into the hide: each is laid on the surface, so it is never a hole. (points, width, depth) depth below nought stands up
    def score(s,d,q):
        if not hasattr(s,'_l'):return d
        near=np.abs(d)<.05
        if near.any():w=q[near];r,i=s._l[0].query(w,distance_upper_bound=.07);k=np.isfinite(r);a=np.zeros(len(w));j=i[k];a[k]=s._l[2][j]*np.exp(-(r[k]/s._l[1][j])**2);d=d.copy();d[near]+=a.astype(f4)
        return d
    def lines(s):
        k=s.k;g=k['girth'];h=k['hump'];rb=k['ribs'];o=[];O=lambda *a:[tuple(s.o(v)) for v in a]
        for i in range(8):zz=.115-.056*i;o.append(([(.18*g+.02,1.05,zz+.055),(.262*g+.012,.92,zz+.018),(.262*g+.006,.77,zz-.004),(.20*g,.64+.008*i,zz+.03)],.019,.0150*rb))
        for i in range(6):t=i/5;o.append(([(.10,1.12+h*.5,.50+.055*i),(.20-.02*t,1.0,.50+.055*i),(.19-.03*t,.88,.53+.045*i),(.08,.74,.60+.03*i)],.015,.0110))
        for i in range(4):o.append(([(.07,.90,.74-.02*i),(.05,.78,.74-.045*i),(.03,.66,.68-.04*i)],.011,.008))
        o+=[([(.25,.66,.18),(.28,.84,.13),(.22,1.04,.12)],.022,.014),([(.23,.96,-.34),(.25,.80,-.36),(.24,.68,-.33)],.022,.012),([(.10,1.02,-.70),(.19,.90,-.66),(.21,.72,-.60)],.014,.009),([(.24,.90,-.50),(.25,.78,-.50),(.23,.66,-.48)],.012,.007),
            ([(.22,1.0,.33),(.26,.86,.37),(.26,.74,.37)],.013,.009),([(.26,.76,.30),(.25,.66,.36),(.24,.56,.33)],.010,.007),([(.16,.62,.40),(.16,.50,.39),(.17,.42,.38)],.009,.005)]
        for y in (.385,.335):o.append(([(.14,y,.38),(.196,y-.006,.43),(.255,y,.38)],.006,.004))      # knees
        for y in (.195,.178):o+=[([(.14,y,.38),(.196,y-.006,.43),(.255,y,.38)],.006,.004),([(.13,y,-.58),(.186,y-.006,-.54),(.245,y,-.58)],.006,.004)]
        for pts in ([(.24,.60,.36),(.23,.50,.38),(.215,.40,.385)],[(.25,.70,-.02),(.24,.66,-.15),(.21,.66,-.26)],[(.24,.60,-.50),(.225,.50,-.60)]):o.append((pts,.006,-.004))      # veins
        for i in range(4):o.append((O((0,.075-.014*i,.215+.030*i),(.030,.060-.012*i,.225+.030*i),(.060,.022-.010*i,.245+.030*i)),.0065,.0055))
        o+=[(O((0,.085,.03),(0,.08,.12),(0,.07,.19)),.010,.0065),(O((.030,.07,.17),(.022,.075,.12),(.028,.08,.06)),.008,.005),(O((.062,-.02,.215),(.076,-.075,.20),(.082,-.13,.16)),.012,.008),(O((.075,-.045,.24),(.08,-.06,.30),(.085,-.055,.36)),.008,.005),
            (O((.03,.09,.13),(.07,.09,.14),(.105,.07,.13)),.007,.005),(O((.115,.02,.10),(.12,-.02,.09),(.115,-.06,.08)),.010,.005),(O((.075,-.045,.185),(.10,-.052,.165),(.115,-.04,.13)),.006,.005),(O((.05,.02,.40),(.075,.005,.385),(.088,-.03,.37)),.005,.003)]
        for i in range(3):o.append((O((.012,.075-.004*i,.120+.024*i),(.045,.070-.006*i,.150+.022*i),(.072,.050-.008*i,.165+.022*i)),.0065,.005))      # the frown
        for i in range(4):o.append((O((.098-.004*i,-.040-.012*i,.150+.022*i),(.094-.004*i,-.075-.008*i,.125+.024*i),(.080,-.115,.105+.026*i)),.008,.006))      # loose skin of the cheek
        for i in range(2):o.append((O((.066,-.028-.012*i,.205+.008*i),(.092,-.040-.014*i,.182+.004*i),(.114,-.034-.014*i,.150)),.0055,.0045))      # bags under the eye
        for i in range(3):o.append((O((0,.032-.004*i,.330+.020*i),(.030,.028-.004*i,.335+.020*i),(.055,.012,.345+.018*i)),.005,.003))
        return s.press(o)
    def press(s,o):      # lays each line on the surface and keeps it for score()
        k=s.k;P,Wd,D=[],[],[];fc=k.get('face',1.6);hx=lambda p:s.i(np.array(p,f4))[2]>.0 and s.i(np.array(p,f4))[1]>-.17;o=[(p,w,dp*fc if hx(p[1]) else dp) for p,w,dp in o]
        for pts,w,dp in o:
            c=curve(pts,max(12,int(np.linalg.norm(np.diff(np.array(pts),axis=0),axis=1).sum()/(w*.45))));f=lambda v:s.solid(v.astype(f4))
            for _ in range(5):e=f(c);g_=slope(s.solid,c,.006);c=c-g_*np.clip(e,-.05,.05)[:,None]*.8
            t=np.linspace(0,1,len(c));P.append(c);Wd.append(np.full(len(c),w));D.append(dp*np.sqrt(np.clip(np.sin(np.pi*np.clip(t,.0,1)),0,1)))
        s._l=(cKDTree(np.vstack(P)),np.concatenate(Wd),np.concatenate(D));return s
    def jaw(s,p):
        q=s.fine(s.i(p));q[...,0]=np.abs(q[...,0]);d=path(q,[(.058,-.120,.055),(.050,-.140,.15),(.030,-.122,.27),(.018,-.112,.355)],[.040,.040,.034,.031]);d=join(d,ell(q,(0,-.110,.345),(.060,.030,.046)),.016);return join(d,ell(q,(0,-.124,.18),(.052,.032,.13)),.02)*f4(s.k['hk'])
    def hoof(s,p,front=True):      # two toes, cut flat at the ground, thick wall and a rolled band where the hair ends
        c=(.196,0,.385) if front else (.186,0,-.575);l=s.k['leg'];q=(p-np.array(c,f4))/f4(l);d=None
        for m in (1,-1):
            x=(q[...,0]-m*.037)*m;z=q[...,2];y=q[...,1];t=np.clip(y/.10,0,1);w=.0365-.006*t;cz=.012-.026*t;lz=.074-.020*t;xx=x+.010*np.clip(z/.08,0,1);e=(np.sqrt((xx/w)**2+((z-cz)/lz)**2)-1)*.034;e=np.maximum(e,y-.098);e=np.maximum(e,-y);e=join(e,-(-e),.001)
            for yy in (.030,.052,.072):e=e+f4(.0011)*np.exp(-((y-yy)/.004)**2)
            r=np.sqrt((xx/(w+.004))**2+((z-cz-.001)/(lz+.004))**2)-1;b=np.maximum(np.abs(y-.094)-.007,r*.034);e=join(e,b,.006);d=e if d is None else np.minimum(d,e)
        return d*f4(l)
    # ------------------------------------------------------------ meshes
    def tailw(s,V):
        T=[s.J[f'tail_{i}'] for i in range(1,6)]+[np.array(s.tip)];C=curve(T,101);k=np.linspace(0,5,101);u=k[cKDTree(C).query(V)[1]]-.5;W=np.zeros((len(V),len(s.B)));lo=np.floor(u).astype(int);f=smooth(u-lo,0,1)
        for o,w in ((lo,1-f),(lo+1,f)):W[np.arange(len(V)),[s.B.index('hips') if i<0 else s.B.index(f'tail_{min(5,i+1)}') for i in o]]+=w
        return W
    def segs(s,_=None):
        J=s.J;a=lambda *v:np.array(v,float);o=dict(hips=(a(0,.95,-.78),a(0,1.0,-.42)),spine_01=(a(0,.92,-.32),a(0,.92,-.06)),spine_02=(a(0,.90,.0),a(0,.90,.20)),chest=(a(0,.86,.28),a(0,.94,.44)),neck=(a(0,.98,.52),J['neck']*.35+J['head']*.65+[0,-.03,0]),head=(s.o((0,-.02,.03)),s.o((0,-.04,.38))))
        for S in 'LR':
            f=[J[f'fore_{S}_{i}'] for i in range(5)];h=[J[f'hind_{S}_{i}'] for i in range(1,5)];o.update({f'fore_{S}_{i}':(f[i],f[i+1]) for i in range(4)});o[f'fore_{S}_4']=(f[4],f[4]+[0,-.10,.04]);o.update({f'hind_{S}_{i+1}':(h[i],h[i+1]) for i in range(3)});o[f'hind_{S}_4']=(h[3],h[3]+[0,-.10,.04])
        return o
    def follow(s,V,F=None,rounds=16):
        beast.segments=s.segs;beast.RAD.update(hips=.19,spine_01=.21,spine_02=.23,chest=.24,neck=.20,head=.15,fore_0=.11,fore_1=.10,fore_2=.075,fore_3=.055,fore_4=.055,hind_1=.15,hind_2=.085,hind_3=.055,hind_4=.055)
        return beast.follow(s,V,F,rounds)
    def proxy(s):      # weights are worked out once on a plain even skin and read off by every part, so neighbouring parts agree
        if not hasattr(s,'_x'):v,f=sparse(s.solid,(-.46,.0,-1.05),(.46,1.62,1.35),.019);W=s.follow(v,f);s._x=(cKDTree(v),W,v,f)
        return s._x
    def weights(s,V,k=6):T,W,_,_=s.proxy();d,i=T.query(V,k);w=1/(d+.004)**2;w/=w.sum(1,keepdims=True);return np.einsum('ij,ijk->ik',w,W[i])
    def mirror(s,W):M=W.copy();[M.__setitem__((slice(None),s.B.index(b)),W[:,s.B.index(b.replace('_L_','_R_') if '_L_' in b else b.replace('_R_','_L_'))]) for b in s.B if '_L_' in b or '_R_' in b];return M
def sparse(f,lo,hi,step,close=False,band=3.2):      # marching cubes, working out only the cells near the surface
    from skimage.measure import marching_cubes
    ax=[np.arange(a,b+step*5,step,dtype=f4) for a,b in zip(lo,hi)];ax=[a[:(len(a)-1)//4*4+1] for a in ax];co=[a[::4] for a in ax];g=np.stack(np.meshgrid(*co,indexing='ij'),-1).astype(f4);D=np.concatenate([f(g[i:i+6]) for i in range(0,len(g),6)]);near=np.abs(D)<step*4*band*.62;near=nd.binary_dilation(near,iterations=1);V=nd.zoom(D,[len(a)/len(c) for a,c in zip(ax,co)],order=1,grid_mode=False).astype(f4);m=np.zeros(V.shape,bool)
    for i,j,k in np.argwhere(near):m[max(0,i*4-2):i*4+3,max(0,j*4-2):j*4+3,max(0,k*4-2):k*4+3]=True
    I=np.argwhere(m)
    for a in range(0,len(I),400000):q=I[a:a+400000];V[q[:,0],q[:,1],q[:,2]]=f(np.stack([ax[n][q[:,n]] for n in range(3)],-1).astype(f4))
    v,t,_,_=marching_cubes(V,0,spacing=(step,)*3);return v+np.array(lo),t[:,::-1].astype(int)
def biggest(v,f):
    import scipy.sparse as sp;from scipy.sparse.csgraph import connected_components as cc
    n,l=cc(sp.coo_matrix((np.ones(len(f)*2),(np.r_[f[:,0],f[:,1]],np.r_[f[:,1],f[:,2]])),shape=(len(v),)*2),False);return f[l[f[:,0]]==np.bincount(l[f.ravel()]).argmax()]
def thin(v,f,n,agg=3):
    import fast_simplification as fs
    f=biggest(v,f);u=np.unique(f);k=np.zeros(len(v),int);k[u]=range(len(u));v,f=v[u],k[f]
    if len(f)>n:v,f=fs.simplify(v.astype(f4),f.astype(np.int32),target_count=n,agg=agg)
    return np.asarray(v,float),np.asarray(f,int)
def half(sdf,lo,hi,step,n,mid=True,keep=None):      # one side only: points, faces and true normals, its edge exactly on the middle line
    v,f=sparse(sdf,lo,hi,step)
    if keep is not None:f=f[keep(v[f].mean(1))]
    v,f=thin(v,f,n)
    if mid:v[:,0]=np.where(v[:,0]<step*.35,0,v[:,0])
    if mid:      # an open edge that thinning pulled off the middle line goes back to it, or a slit shows
        e=np.sort(np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),1);u,k=np.unique(e,axis=0,return_counts=True);o=np.unique(u[k==1]);o=o[v[o,0]<step*1.6];v[o,0]=0
    N=slope(sdf,v,.0035);
    if mid:N[v[:,0]==0,0]=0;N=n_(N)
    fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])
    if (fn*N[f[:,0]]).sum()<0:f=f[:,::-1]
    return v,f[np.linalg.norm(fn,axis=1)>1e-10],N
