"""Everyday pieces, based on the approved shared-homes and shared-trade design ideas."""
from kit import *
def surfaces(out):
    import textures
    for key,col in [('adobe','#b47143'),('limestone','#e0bf93'),('basalt','#554236'),('ochre','#be8a58')]:
        f=os.path.join(out,key+'.png')
        if not os.path.isfile(f): textures.ashlar(512,col,{'basalt':'#322a23','limestone':'#ae825b'}.get(key,'#7e5135'),10,.22,121).save(f)
light='#f4e1be'
dark='#392720'
def ground(name,d,stone='tan',top='tan',z=.041):
    m=Model(name)
    outline=[]
    for i in range(22):
        a=i*2*pi/22
        u=lambda x: math.copysign(abs(x)**.72,x)
        outline.append((u(cos(a))*(.93+.08*rnd(i)),d*u(sin(a))*(.91+.12*rnd(i,5))))
    m.prism(outline,-.019,z+.019,stone,top,k=.64,taper=.93)
    return m
def lip(m,w,d,z,h=.044,c=light):
    for q in (-1,1):
        m.box(0,q*(d/2-.018),z,w,.038,h,c,k=.22,bev=.004)
        m.box(q*(w/2-.018),0,z,.038,d-.076,h+.001,c,k=.22,bev=.004)
def door(m,x,y,z,w,h):
    m.box(x,y,z,w,.025,h,'wood',k=.24)
    m.box(x,y-.011,z,.84*w,.014,h*.91,dark)
    m.box(x,y-.012,z+h,w*1.3,.052,.032,light,bev=.005)
def room(m,x,y,z,w,d,h,wall,turn=0):
    with m.at(x,y,z,turn):
        m.box(0,0,0,w,d,h,wall,'mud',k=.49,bev=.01)
        lip(m,w,d,h-.004,.033)
        door(m,-w*.16,-d/2,.001,w*.32,h*.58)
        for j in range(2):
            m.box(w*.14+j*w*.14,-d/2,h*.46,.045,.018,.076,dark)
            m.box(w*.14+j*w*.14,-d/2-.007,h*.46-.012,.061,.018,.014,light)
        for i in (-1,1):
            m.box(i*w/2,0,h*.64,.023,d*.28,.055,'wood')
def enclosure(m,w,d,h,t,base,wall,gap):
    for sign in (-1,1):
        m.box(sign*(w-t)/2,0,.04,t,d,h,wall,'mud',k=.46)
        m.box(sign*(w-t)/2,0,.04+h,t+.005,d,.021,light)
        for a,b,c in [(0,(d-t)/2,w-2*t),(sign*(w-2*t+gap)/4,-(d-t)/2,(w-2*t-gap)/2)]:
            if a==0 and sign==-1:continue
            m.box(a,b,.04,c,t,h+.002,wall,'mud',k=.46)
            m.box(a,b,.04+h+.002,c,t+.006,.021,light)
            m.box(a,b,.04,c,t+.017,h*.29,base,k=.38)
        m.box(sign*(w-t)/2,0,.04,t+.014,d+.018,h*.315,base,k=.38)
def house1():
    m=ground('house1',.76,'crag','soil')
    enclosure(m,1.42,1.04,.457,.075,'crag','adobe',.26)
    room(m,.309,.154,.04,.637,.568,1.023,'adobe')
    door(m,0,-.49,.043,.262,.394)
    m.box(0,-.48,.465,.277,.085,.052,'adobe',light)
    m.bush(-.39,.18,.14,.154,'leafdark',6,seg=9)
    for j in range(3): m.box(0,-.55-.065*j,.029,.36,.063,.048-j*.013,'stone')
    return m,640
def house2():
    m=ground('house2',.938,'basalt','crag',.089)
    m.box(0,0,.077,1.4,1.35,2.29,'basalt','soil',k=.68,taper=.86)
    for j in range(3):
        z=.78+j*.72; w=1.4*(1-.14*(z-.077)/2.29)
        m.box(0,0,z,w+.023,w*.965+.023,.03,'stone',light,bev=.004)
    lip(m,1.236,1.196,2.355,.105)
    for j in range(4):
        with m.at(0,0,0,pi*j/2):
            d=.675 if j%2==0 else .7
            if j==0:door(m,0,-d,.087,.494,.641)
            for row,n in enumerate((2,3)):
                for i in range(n if j==0 else 2):
                    x=(i-(n-1)*.5)*.368 if j==0 else (i-.5)*.38
                    z=.921+.705*row
                    with m.at(x,-d*(1-.14*(z-.077)/2.29)-.035,z,tilt=-.042):
                        m.slab(arch(.243,.22,.346,4),[],.053,light,k=.26)
                        with m.at(0,-.009,.028):m.slab(arch(.172,.18,.275,3),[],.022,dark,k=.2)
                        m.box(0,-.02,.17,.185,.02,.017,light)
                        if j==0 and row==1 and i==2:m.box(.12,-.043,.02,.087,.03,.15,'wood',turn=-.57)
    return m,768
def town():
    m=ground('town',.73)
    for i in range(21):
        a=-pi/2+pi*2*(i+.5)/21
        if abs(cos(a))<.23 and sin(a)<0:continue
        with m.at(.837*cos(a),.607*sin(a),.038,math.atan2(.607*cos(a),-.837*sin(a))):
            m.box(0,0,0,.32*math.hypot(.85*sin(a),.62*cos(a)),.074,.335+i*.00024,'adobe','mud',k=.37,taper=.949)
    m.box(0,-.59,.039,.335,.15,.37,'ochre','mud',k=.32)
    door(m,0,-.673,.04,.18,.24)
    for i,(x,y,h) in enumerate([(-.215,.21,.71),(.238,.217,.46),(-.34,-.15,.38),(.198,-.14,.47)]):
        room(m,x,y,.04,.38,.30,h,['adobe','ochre','mud','adobe'][i],(i-1)*.05)
    for q in (-1,1):m.bush(q*.514,.026,.1,.086,'leafdark',seg=6)
    return m,768
def village():
    m=ground('village',.68,'redcrag','soil')
    for i,(x,y,h) in enumerate([(-.43,-.174,.34),(.41,-.19,.375),(.054,.287,.46)]):
        room(m,x,y,.04,.4,.36,h,'adobe',[.23,-.18,.06][i])
    m.palm(-.28,.184,.041,.84,7,10)
    return m,640
def farm():
    m=ground('farm',.58,'rubble','soil')
    room(m,-.581,.131,.042,.44,.36,.411,'ochre')
    def strip(x0,x1,y,d,h,c,bend=.112,z=.042):
        at=lambda i: (x0+(x1-x0)*i/10,y+bend*(i/5-1)**2)
        pts=[(at(i)[0],at(i)[1]+q*d/2) for q in [-1,1] for i in (range(11) if q<0 else range(10,-1,-1))]
        m.prism(pts,z,h,c,k=.29)
    for i in (-1,1):
        strip(-.31,.824,i*.234-.059,.313,.072,'rubble')
        for j in range(4):strip(-.307,.81,i*.234-.17+.074*j,.067,.049+(.018 if j%2 else 0),'leaf' if j%2 else '#63853e',z=.11)
    strip(-.48,.838,-.059,.15,.064,'water')
    strip(-.78,-.459,-.26,.10,.052,'water',.019)
    m.box(-.426,-.154,.041,.104,.277,.062,'water',turn=-.36)
    return m,640
def castle1():
    m=ground('castle1',.78)
    enclosure(m,1.6,1.23,.42,.09,'crag','ochre',.38)
    room(m,.44,.31,.04,.36,.28,.389,'adobe')
    for q in (-1,1):
        with m.at(q*.406,-.553,.037):
            m.box(0,0,0,.49,.462,.189,'crag',k=.46,taper=.95)
            m.box(0,0,.187,.466,.44,.599,'ochre',k=.55,taper=.88)
            lip(m,.421,.397,.78,.05,'mud')
            for j in (-1,1):
                m.box(.088*j,-.199,.607,.038,.027,.091,dark)
                m.box(.078*j,-.209,.4,.049,.027,.074,'wood')
                m.box(.206*q,.078*j,.576,.028,.046,.093,dark)
            for x in (-.18,.18):
                for y in (-.17,.17):m.box(x,y,.819,.057,.061,.058,'ochre',light)
    m.box(0,-.561,.042,.371,.072,.48,'wood',k=.35)
    for j in range(6):m.box(-.15+.06*j,-.603,.046,.053,.013,.47,'#583c2c',k=.23)
    m.box(0,-.568,.522,.48,.192,.092,'wood',light,bev=.005)
    for i in range(4):m.box(0,-.633-i*.037,.02,.343,.037,.073-.013*i,'rubble')
    return m,768
def castle2():
    m=ground('castle2',.46,'basalt','crag',.112)
    for j in range(9):
        x=(j-4)*.19
        m.prism([(x+.2*cos(k*pi/4),.29*sin(k*pi/4)+.06*sin(j*3)) for k in range(8)],.07,.11+.107*rnd(j,12),'basalt','crag',k=.33,taper=.72)
    m.box(.31,.03,.148,.87,.155,.302,'basalt','crag')
    for i in range(5):m.box(.005+i*.143,.03,.45,.082,.149,.069,'basalt','stone')
    with m.at(-.298,0,.247):
        m.box(0,0,0,.573,.514,.837,'basalt','crag',k=.45,taper=.875)
        for i in range(2):m.box(0,0,.495+i*.217,.547-.014*i,.496-.016*i,.036,light,bev=.004)
        lip(m,.513,.457,.836,.043,'basalt')
        door(m,0,-.25,.018,.141,.249)
        for i in (-1,1):
            for j in (-1,1):
                m.box(i*.207,j*.19,.875,.091,.081,.041,'basalt',light)
                m.box(i*.1,j*.238,.57,.051,.025,.101,dark)
                m.box(i*.262,j*.09,.567,.028,.046,.115,dark)
    return m,768
def market():
    m=ground('market',.67)
    for x in (-.68,.68):
        for y in (-.391,.391):m.box(x,y,.036,.079,.079,.875+.125*y,'wood',k=.4)
    m.box(0,.08,.043,1.182,.476,.243,'wood','mud')
    for i in range(7):m.box((i-3)*.165,.08,.28,.16,.49,.044,'wood','goldthatch')
    for j,x in enumerate((-.307,.333)):
        r=.147-j*.022
        m.lathe(x,-.284,.043,[(r*.78,0),(r,.129),(r*.92,.19),(r*.74,.19),(r*.76,.11),(0,.09)],14,'goldthatch',k=.29)
        m.ring(x,-.284,.193,r*.916,.012,.023,14,'#86522b')
        if not j:
            for k in range(6):m.bush(x+.074*cos(k*1.047),-.284+.074*sin(k*1.047),.207,.045,'#bb6025',k,seg=5)
    for j in range(12):
        a=-.728+j*.1214;b=a+.1216
        h=lambda x,y:.836+.12*y+.123*(x/.728)**2
        for y1,y2 in [(-.46,.458)]:
            mat='#dc964e' if j in (1,10) else '#a13c31'
            p=[(x,y,h(x,y)) for x,y in [(a,y1),(b,y1),(b,y2),(a,y2)]]
            m.face(p,mat)
            m.face([(x,y,z-.033) for x,y,z in p[::-1]],mat)
            for i in range(4):
                if (i==1 and j!=11) or (i==3 and j!=0):continue
                A=p[i];B=p[(i+1)%4];drop=.119 if i==0 else .035
                m.face([(*A[:2],A[2]-drop),(*B[:2],B[2]-drop),B,A],mat)
    return m,640
def mine():
    m=ground('mine',.65,'crag','tan')
    for i in range(10):
        a=i*pi/9; x=.77*cos(a); y=.33*sin(a)+.054
        m.prism([(x+.19*cos(k*.898),y+.194*sin(k*.898)) for k in range(7)],.02,.169+.47*sin(a)+.086*rnd(i),'crag','tan',k=.41,taper=.81)
    for j in range(3):
        m.box(.014*j,-.226+.208*j,.042,1.145,.218,.204*(j+1),'limestone','mud',k=.83,bev=.006)
        for i in range(5):m.box(-.483+i*.229,-.336+j*.208,.053+.204*j,.006,.014,.173,'#896e52')
    for q in (-1,1):m.box(.205*q,-.477,.042,.259,.206,.185,'limestone','mudpale',turn=q*.073,bev=.011)
    return m,640
