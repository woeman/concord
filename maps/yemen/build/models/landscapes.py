"""Yemen landscape designs. All lengths, arrangements and reconstructed details
are art choices. Original sources and uncertainties are in the corresponding
yemen-3-*.md sheets at https://github.com/woeman/concord/pull/7 .
The front is south (-Y). Each subject spans about two units.
"""
from kit import *


def _oval(x, y, a, b, seed, n=25, wave=.07):
    pts = []
    for i in range(n):
        t = 2*pi*i/n
        k = 1 + wave*(.43*sin(3*t+seed)+.28*cos(7*t+seed)+.6*(rnd(i,seed)-.5))
        pts.append((x+a*k*cos(t), y+b*k*sin(t)))
    return pts


def _rock(m, x, y, z, rx, ry, h, seed, mat='crag', cap=None, n=9, lean=0, neck=.62):
    """Offset, fractured shoulders, with a lighter chipped lip."""
    p = _oval(0,0,rx,ry,seed,n,.22)
    low = [(a+x,b+y,z) for a,b in p]
    for j,(u,w) in enumerate(((.29,.91),(.74,neck+.12),(.91,neck+.07),(1,neck))):
        hi = []
        for i,(a,b) in enumerate(p):
            f = w*(.9+.18*rnd(i+seed,5+j))
            hi.append((x+a*f+u*lean,y+b*f+u*.07*ry,z+h*(u+(.12 if j<2 else .045)*(rnd(i+seed,j)-.5))))
        for i in range(n):
            p0,p1,q0,q1 = low[i-1],low[i],hi[i-1],hi[i]
            stone = (cap or mat) if j==3 else mat
            m.face([p0,p1,q1],stone,k=.49)
            m.face([q1,q0,p0],stone,k=.49)
        low=hi
    for i in range(n): m.face([low[i-1],low[i],(x+lean,y,z+h*1.02)],cap or mat,k=.44)


def _palm(m,x,y,z,h,seed,n=12):
    """Opaque folded leaf fans with drooping tips. Each has two top facets and a closed back."""
    with m.at(x,y,z,seed,h):
        m.tube([(0,0,0),(.015,.02,.32),(.065,.012,.66),(.08,0,.82)],.051,'wood',7,r1=.035,k=.17)
        for j in range(4):
            t=.24+.13*j
            m.lathe(.102*t-.014,.015,t,[(.046,0),(.048,.02),(.042,.031)],7,'#927044')
        for i in range(n):
            with m.at(.08,0,.80,i*2.4):
                length=.32+.064*(i%3)
                lift=.63-.26*(i%3)
                prev=None
                for t in [0,.27,.58,.83,1]:
                    w=.065*(.12+.88*sin(pi*t))
                    zt=length*(lift*t-.81*t*t)+.083*sin(pi*t)
                    cur=[(t*length,dy*w,zt+dz*w) for dy,dz in ((0,.32),(1,-.17),(0,-.38),(-1,-.17))]
                    if prev:
                        for k in range(4):
                            mat = ('leafdark','#315c2d','frond')[i%3] if k in (0,1) else '#3f602e'
                            m.face([prev[k-1],cur[k-1],cur[k],prev[k]],mat,k=.21)
                    prev=cur
        for i in range(3):
            a=2.1*i+.1
            m.bush(.08+.066*cos(a),.066*sin(a),.63,.047,'#c28a3c',i,seg=6,sq=1.42)


def _garden_palm(m,x,y,h,seed):
    """Four scales of detail: bent stem, stepped bark, folded fronds and date clusters."""
    with m.at(x,y,.046,seed,h):
        # Nested collars follow the trunk. The last one sits inside the crown.
        def axis(t):
            return .08*(t/.8)**1.47,.021*sin(1.25*pi*t)
        stem=[(*axis(i*.08),i*.08) for i in range(11)]
        m.tube(stem,.042,'wood',7,.134,r1=.027)
        for j in range(10):
            t=.033+.075*j
            r=.042-.014*t+.003*rnd(j,seed)
            m.lathe(*axis(t),t,[(r*.85,0),(r+.006,.023),(r+.002,.044)],7,'wood',
                    k=.11,mats=['#76502b','#a6824e' if j%3 else '#967143'],
                    plan=lambda a:1+.088*sin(3*a+.55*j))
        # The central fold forms a continuous solid spine from petiole to tip.
        # Each V-shaped notch separates two attached groups of leaflets.
        tones=(('#315c2d','#436c35','#557839'),('#4d7433','#527c3b','#63813c'),
               ('#728d43','#799949','#88a34e'))
        for i in range(15):
            tier=i//5
            with m.at(.08,0,.802+.012*tier,2.39996*i+.117*rnd(i,seed)):
                L=(.366,.336,.239)[tier]*(.925+.155*rnd(i+17,seed))
                rise=(.494,.54,.399)[tier]+.037*rnd(i+5,seed)
                fall=(.66,.508,.219)[tier]+.045*rnd(i+32,seed)
                sweep=.084*(rnd(i+71,seed)-.5)
                def blade(t,y=0,drop=0):
                    return (L*t,sweep*t*t+y,t*(rise-fall*t)-drop)
                steps=8 if tier<2 else 6
                for j in range(steps):
                    a,b=j/steps,(j+1)/steps
                    t=(a+b)*.5
                    ta,tb=blade(a),blade(b)
                    ba,bb=blade(a,0,.017-.013*a),blade(b,0,.017-.013*b)
                    for s in (-1,1):
                        q=rnd(67*i+j*3+s,seed)
                        # The tips sweep forward, then hang low under their own weight.
                        width=(.048+.021*q)*(.125+.875*sin(t*pi))*(1-.18*tier)
                        off=.104*sin(pi*t)
                        start=blade(a+off+.019,s*width,width*(.37+.29*q))
                        end=blade(b+off-.013,s*width*(1.12-.41*t),width*(.45+.30*q))
                        top=tones[tier][min(2,int(3*q))]
                        for face,col in (([ta,tb,end,start],top),
                                         ([ba,start,end,bb],'#426032' if tier else '#334f2c'),
                                         ([ta,start,ba],top),([tb,bb,end],top)):
                            m.face(face if s==1 else face[::-1],col)
        for i in range(3):
            a=2.1*i+.47
            dx,dy=.078*cos(a),.078*sin(a)
            m.tube([(.08,0,.8),(.08+dx,dy,.729)],.012,'wood',5)
            m.lathe(.08+dx,dy,.613,[(0,0),(.032,.035),(.044,.089),(.025,.13),(0,.14)],
                    6,'#c28a3c',mats=['#80411e','#b76927','#da993c','#b57a31'],
                    plan=lambda q:1+.15*sin(3*q+a))


def _orchard_tree(m,x,y,i):
    """Keep the lower canopies open beside the channel."""
    m.tube([(x,y,.042),(x+.018,y,.144),(x+.027,y-.01,.296)],.026,'wood',6,r1=.012)
    for j in range(7):
        a=2.4*j+i
        r=.104-.008*j
        u,v=x+r*cos(a),y+r*sin(a)
        z=.153+.023*j
        if j<3:
            m.tube([(x+.018,y,.119),(u,v,z+.05)],.013,'wood',5,r1=.009)
        m.bush(u,v,z,.092+.023*rnd(j,i),
               ('leafdark','leaf','leafdark','leaf','frond','leaf','rice')[j],
               j+9*i,k=.136,sq=.87,seg=7)
        if j<5:
            # Fruit is a patch within the canopy, not a separate loose object.
            m.lathe(u+.082*cos(a),v+.082*sin(a),z+.063,
                    [(0,0),(.023,.021),(.018,.045),(0,.053)],5,'#d8a248')


def _plant_rows(m,i):
    """An earthen bed and five short ridges with irregular, clustered foliage."""
    m.prism(_oval(0,0,.259,.166,i,21),-.026,.064,'soil','#775734',taper=.885)
    for j in range(5):
        length=.221-.016*(j-2)**2
        y=(j-2)*.052
        seed=i*19+j
        P=[]
        for u in range(9):
            t=u/8
            P.append((length*(2*t-1),y+.008*sin(u+j),.047+.024*sin(pi*t)+.009*rnd(u,seed)))
        mat=('grass','leaf','rice')[i]
        m.tube(P,.021,mat,5,k=.093)
        for u in range(1,8,2):
            x,y0,z=P[u]
            r=.028+.012*rnd(seed,u)
            # The ridge supports the crowns. Partition each plant into sun and shade.
            m.lathe(x,y0+.013*(-1)**u,z,
                    [(.69*r,0),(r,.72*r),(.53*r,1.13*r),(0,1.49*r)],5,mat,k=.09,
                    mats=[('leaf','leafdark','leaf')[i],mat,
                          ('#aeb75d','#8aaf49','#afc656')[i] if (u+j)%3 else mat],
                    plan=lambda a:1+.20*sin(3*a+u))


def garden():
    """Irrigated beds. Point the single inlet at the relevant sluice."""
    m=Model('garden')
    # Irregular sloping turf at the perimeter avoids a vertical disc of pale clay.
    rim=_oval(0,0,.995,.77,7,52,.12)
    core=[(.805*x,.8*y) for x,y in rim]
    m.water(core,.052,'soil')
    for i,(x,y) in enumerate(rim):
        a,b=rim[i-1]
        p,q=core[i-1],core[i]
        m.face([(a,b,.0015),(x,y,.0015),(*q,.052),(*p,.052)],
               ('#77733d','grass','leaf','grass','#858443','grass','leaf')[i%7],k=.174)
    for i,(x,y,w,d) in enumerate([(-.697,.023,.249,.291),(.708,.059,.226,.275),
                                (-.411,-.09,.214,.16),(.405,-.081,.20,.15),
                                (-.323,.464,.235,.185),(.258,.45,.253,.218),(-.022,.317,.176,.23)]):
        m.prism(_oval(x,y,w,d,i,16,.16),.012,.043+.0009*i,'soil',
                ('leafdark','#734f33','leaf')[i%3],k=.19,taper=.904)
    for i in range(49):
        a=2*pi*i/49+.04
        x=.868*cos(a)
        y=.647*sin(a)
        if abs(x)<.148 or (y<-.46 and x>0) or (x<-.62 and y<-.326): continue
        r=.041+.064*rnd(i,7)
        m.lathe(x+.035*rnd(i,3),y+.031*rnd(i,4),.013,
                [(.61*r,0),(r,.41*r),(.79*r,.73*r),(0,1.08*r)],6,
                ('leafdark','frond','grass','leaf')[i%4],k=.13,
                plan=lambda q:1+.19*sin(3*q+i))
    # One continuous surface avoids an overlapping seam at the Y.
    channel=[(-.049,-.754),(.049,-.754),(.049,-.18),(.564,.304),(.488,.386),
             (0,-.073),(-.488,.386),(-.564,.304),(-.049,-.18)]
    m.prism(channel,.004,.064,'soil','#43bec2')
    # Low ramp up to the raised inlet. Both models share the channel curve
    # in look.js and the same broad mouth eases into the narrow stone cut.
    m.face([(-.094,-.954,-.002),(.094,-.954,-.002),(.049,-.753,.068),(-.049,-.753,.068)],'#369da4')
    for k in (-1,1):
        m.tube([(k*.11,-.942,.001),(k*.073,-.747,.071)],.023,'rubble',5,r1=.017)
    # Each bank is one continuous stone lip with a mitred corner.
    for side in (-1,1):
        edge=[(.048,-.744),(.048,-.179),(.564,.305),(.584,.283),(.079,-.194),(.079,-.744)]
        m.prism([(side*x,y) for x,y in edge],.009,.076,'stone','mudpale',k=.14)
    m.prism([(-.489,.385),(0,-.074),(.489,.385),(.469,.408),(0,-.033),(-.469,.408)],
            .032,.052,'stone','mudpale',k=.14)
    for i,(dx,dy,angle,L) in enumerate([(0,-.747,pi/2,.551),(0,-.127,.741,.695),(0,-.127,pi-.741,.695)]):
        with m.at(dx,dy,0,angle):
            for j in range(13):
                x=(j+.56)*L/13
                y=(rnd(j+1,i)-.5)*.065
                w=.009+.025*rnd(j+6,i)
                m.water([(x-w,y),(x,y-.004),(x+w,y+.002),(x,y+.006)],.0695,
                        ('#87dbd3','#2f959e','#62cbc9')[j%3])
            for side in (-1,1):
                for j in range(7):
                    # A narrow joint between stones, with wear on each top corner.
                    m.box((j+.5)*L/7,side*.064,.08,L/7-.004,.031,.011+.006*rnd(j,side+i),
                          'stone','mudpale' if j%3 else '#cfb381',bev=.004,k=.114)
    m.water([(-.054,-.157),(.018,-.17),(.06,-.142),(-.01,-.133)],.071,'#b5ece0')
    for i,(x,y,h) in enumerate([(-.72,.03,.79),(-.32,.44,.87),(.255,.49,.80),(.698,.105,.84)]):
        _garden_palm(m,x,y,h,i*1.65)
    for i,(x,y) in enumerate([(-.475,-.072),(.463,-.092),(-.015,.249)]):
        _orchard_tree(m,x,y,i)
    for i,(x,y,a) in enumerate([(-.382,-.432,-.25),(.332,-.47,.21),(.734,-.233,.67)]):
        with m.at(x,y,.048,a,.77 if i==2 else 1):
            _plant_rows(m,i)
    return m,1280


def _home(m,x,y,z,w,d,h,a,wall,floors):
    with m.at(x,y,z,a):
        m.box(0,0,0,w,d,h,wall,'mud',k=.36,taper=.91,bev=.009)
        lime='#f2d9ae'
        for i in range(4):
            W,D=(w,d) if i%2==0 else (d,w)
            with m.at(turn=i*pi/2):
                m.box(0,-.43*D,h-.014,W*.914-(.035 if i%2 else 0),.023,.046+.001*i,
                      lime,bev=.004)
                for j in range(1,floors):
                    y0=-.5*D*(1-.09*j/floors)
                    z0=h*j/floors
                    m.box(0,y0,z0,W*(1-.09*j/floors),.014,.014,lime)
                    for q in (-1,1):
                        m.box(q*W*.18,y0-.004,z0+.058*h,.109*W,.015,.156*h,'#38241c')
                        m.box(q*W*.18,y0-.006,z0+.204*h,.14*W,.016,.012,lime)
        m.box(0,-d*.50,0,w*.33,.023,.344*h,'#51321d')
        m.box(0,-d*.505,.34*h,w*.48,.033,.033,lime)
        for side in (-1,1): m.box(w*.19*side,-d*.51,0,.022,.025,.341*h,'stone')


def terraces():
    """Six crescent fields wrap a spine of fractured dark stone."""
    m=Model('terraces')
    for i,(x,y,r,d,h) in enumerate([(-.55,.265,.436,.49,.668),(-.18,.37,.53,.41,.92),
                                  (.38,.415,.469,.388,1.02),(.711,.096,.258,.366,.79),
                                  (.72,-.23,.24,.292,.48),(-.812,-.053,.185,.32,.37)]):
        _rock(m,x,y,0,r,d,h,40+i,'#54473c','crag',n=13,lean=.019)
    for i in range(12):
        q=(-1,1)[i%2]
        _rock(m,q*(.79+.106*rnd(i)),.472-i*.081,0,.102,.171,.21+.374*rnd(i,2),
              i+20,'crag','#655141',lean=-q*.039,n=7)
    # The lower edges undulate rather than forming concentric circles.
    path=[]
    for i in range(6):
        u=i/5
        rx=(.956,.823,.741,.652,.487,.339)[i]
        ry=.53-u*.22
        cx=-.046+.205*u+.053*sin(i*2.51)
        cy=-.285+.658*u+.028*sin(i*1.22)
        z=.015+i*.167
        def point(a,k):
            r=k*(1+.082*sin(3*a+.33*i)+.049*cos(5*a+.35*i)+.038*sin(8*a+.1*i))
            return cx+rx*cos(a)*r,cy+ry*sin(a)*r+.033*sin(a*4+.35*i)
        edge=[point(2*pi*j/42,1) for j in range(42)]
        m.prism(edge,max(0,z-.045),z+.171-max(0,z-.045),'rubble','#85694b',k=.337,taper=.975)
        m.prism([point(2*pi*j/42,.956) for j in range(42)],z+.168,.022,'soil',
                ('leaf','grass','leaf','leafdark','grass','leaf')[i],k=.242,taper=.983)
        # Overlapping boulder faces, rough retaining blocks, planted bands,
        # and an opening where the stone steps come up on the west.
        for j in range(18):
            a=-2.558+2.53*j/18
            b=a+.125+.012*rnd(i,j)
            left,right=point(a,1.004),point(b,1.004)
            outer=point(a,.973),point(b,.973)
            H=.158+.026*rnd(j,i)
            mat=['rubble','greystone','#886d4f','stone','rubble'][int(rnd(j+52,i+9)*4.999)]
            m.face([(*left,z+.069),(*right,z+.069),(*outer[1],z+H),(*outer[0],z+H-.009)],mat,k=.136)
            m.face([(*outer[0],z+H-.009),(*outer[1],z+H),(*point(b,.936),z+.185),(*point(a,.936),z+.184)],
                   'tan' if j%4==0 else 'rubble',k=.123)
        for j in range(20):
            a=-2.4+2.19*(j+.3*rnd(i,j))/20
            if i==5 and j%3==1:continue
            x,y=point(a,.834+.072*sin(j*1.93+i))
            r=.030+.037*rnd(i,j+43)
            mat=('leafdark','leaf','grass','#50752b','#778638')[(3*i+j//3)%5]
            m.lathe(x,y,z+.181,[(r*.76,0),(r,.029),(.67*r,.033+.48*r),(0,.043+.55*r)],
                    5,mat,k=.083,plan=lambda t:1+.18*sin(3*t+j))
        for j in range(4):
            a=-2.79+.58*j+.68*rnd(i,j)
            x,y=point(a,1.004)
            _rock(m,x,y,z-.046,.045+.049*rnd(j+2,i),.054,.108+.067*rnd(j,i+8),32+j+i,mat='greystone',n=4)
        path.append((*point(-2.698,.87),z+.211))
    path.insert(0,(-.977,-.56,.031))
    for j,(p,q) in enumerate(zip(path,path[1:])):
        a,b,c=p
        dx,dy,dz=[q[i]-p[i] for i in range(3)]
        with m.at(a,b,c,math.atan2(dy,dx)):
            length=math.hypot(dx,dy)
            for k in range(5):
                m.box((k+.5)*length/5,0,-.12,length/5+.004,.104,.12+dz*(k+1)/5,'rubble','mudpale',k=.24)
    _home(m,.176,.407,1.052,.398,.36,.56,-.106,'greystone',3)
    with m.at(.176,.407,1.613,-.106):
        m.box(.054,.087,0,.169,.095,.068,'greystone','tan',bev=.006,k=.13)
        m.box(.05,.033,.003,.072,.02,.047,'wood')
        m.box(-.071,-.070,0,.113,.058,.018,'wood')
    return m,1280


def shaharah():
    """A single limestone arch and a path doubling back over two dark shoulders."""
    m=Model('shaharah')
    for side in (-1,1):
        for j,(x,y,w,d,h) in enumerate([(.681,.034,.313,.392,1.072),(.739,.265,.203,.176,1.237),
                                      (.57,.281,.214,.19,1.361),(.551,-.093,.154,.221,.857),
                                      (.831,-.222,.162,.189,.81),(.467,-.027,.126,.159,.674)]):
            _rock(m,x*side,y,0,w,d,h+(side*.019),43*side+j,'#423d3b','crag',n=14,lean=-side*.041)
        for j in range(12):
            x=.48+.43*rnd(j,side)
            y=-.32+.491*rnd(j+8,6*side)
            z=.178+.573*rnd(j+12,side)
            _rock(m,x*side,y,0,.104,.121,z,j+6*side,'crag' if j%4 else '#73604d',
                  '#768139' if j%3==0 else '#665344',n=9,lean=-side*.088)
        # Path returns to the high rock behind the springing.
        for j in range(12):
            a=pi*j/15
            x=.614+.174*sin(a)
            y=.063-.129*cos(a)
            m.box(side*x,y,.791,.074,.192,.234+j*.0185,'rubble','stone',turn=side*a,k=.34)
    radius=.32
    spring=.619
    profile=[(-.575,.454),(-.36,.479),(-.32,spring)]
    profile.extend([(-radius*cos(pi*i/24),spring+radius*sin(pi*i/24)) for i in range(1,25)])
    profile.extend([(.36,.479),(.575,.454),(.584,1.036),(-.584,.988)])
    with m.at(0,-.165,0): m.slab(profile,[],.21,'stone',k=.292)
    # Segmented voussoirs follow the arch, each with its own front bevel.
    for side in (-1,1):
        for j in range(17):
            a=j*pi/17+.006
            b=(j+1)*pi/17-.006
            f=lambda t,r:(-r*cos(t),spring+r*sin(t))
            with m.at(0,-.178 if side<0 else .044,0):
                m.slab([f(a,.318),f(b,.318),f(b,.38),f(a,.38)],[],.015,
                       '#d3ab74' if j%3 else 'mudpale',k=.22)
    with m.at(0,-.06,1.011,lean=-.041):
        m.box(0,0,-.011,1.233,.213,.016,'stone','mud',k=.187)
        for q in (-1,1):
            m.box(0,q*.094,0,1.236,.032,.032,'#d3ab74','#f1d299',bev=.004)
    return m,1024


def _jar(m,x,y,z,r,mat='#a45934'):
    with m.at(x,y,z,k=r):
        m.lathe(0,0,0,[(.6,0),(.94,.65),(1,1.2),(.82,1.63),(.44,1.83),(.51,2.054),(.29,2.054),(.29,1.83),(0,1.805)],11,mat)
        m.ring(0,0,1.39,.86,.101,.109,11,'#d3a564')
        for s in (-1,1):
            m.tube([(s*.42,0,1.89),(s*.958,0,1.86),(s*1.05,0,1.48),(s*.9,0,1.384)],.086,mat,5)


def _coastal_rock(m,x,y,w,d,h,seed):
    """Radial scars run through interrupted ledges. Keep the seaward faces dark."""
    n=18
    t=seed*.71
    planes=[.81+.27*rnd(a,seed) for a in range(n)]
    ledge=[.12*sin(2*pi*a/n+t)+.08*(rnd(a,seed+11)-.5) for a in range(n)]
    cap=('#554542','#564849','#6d564d','#64504a')
    strata=('#28282f','#413739','#534542','#342e32','#3e373c','#64534b')
    last=None
    for j,(height,r) in enumerate([(-.065,1),(.25,.95),(.38,.806),(.414,.831),(.69,.757),(.92,.67),(1.,.51)]):
        ring=[]
        for a in range(n):
            u=t+2*pi*a/n
            q=r*planes[a]+.044*rnd(a+19,seed+j)
            z=height+ledge[a]*(1 if 0<j<5 else .45)
            ring.append((x+cos(u)*w*q+.07*w*z,y+sin(u)*d*q-.076*d*z,h*z))
        if last:
            for a in range(n):
                mat=strata[j-1] if j<6 else cap[(a+seed)%4]
                m.face([last[a-1],last[a],ring[a]],mat)
                m.face([last[a-1],ring[a],ring[a-1]],mat if (a+j)%5 else '#443a39')
        last=ring
    for a in range(n):
        m.face([last[a-1],last[a],(x+.087*w,y-.062*d,1.047*h)],cap[(a//3+seed)%4])


def qana():
    """A crescent quay around open sea. Moored cargo hull supplied by boat()."""
    m=Model('qana')
    for j,(x,y,w,d,h) in enumerate([(-.616,.491,.32,.228,.367),(-.186,.476,.363,.282,.508),
                                  (.247,.459,.317,.217,.645),(.611,.351,.357,.341,.884),
                                  (.736,.019,.243,.293,.554),(.728,-.291,.196,.25,.366),
                                  (.583,-.521,.219,.258,.194)]):
        _coastal_rock(m,x,y,w,d,h,60+j)
        for i in range(5):
            a=2*pi*i/5+.29*j
            _rock(m,x+w*cos(a)*.74,y+d*sin(a)*.71,0,w*.421,d*.456,h*(.31+.42*rnd(i,j)),
                  i+j*5,('#443836','#514446','#39363b')[i%3],'#705a50',n=9)
    quay=[(-.905,-.488),(-.721,-.488),(-.721,-.281),(.201,-.281),(.201,.205),
          (-.62,.303),(-.905,.156)]
    m.prism(quay,-.261,.358,'stone','mudpale',k=.253,taper=.977)
    # Dark broken footing below the jetty, carried below the waterline.
    for j,(x,y,w,d) in enumerate([(.66,-.06,.212,.32),(.59,-.47,.163,.21),(.655,.178,.22,.25)]):
        m.prism(_oval(x,y,w,d,167+j,14,.145),-.268,.299+j*.004,'#443836','crag',taper=.89)
    # The quay face sits partly in the water. Break the wet edge with larger,
    # darker footings and offset the lighter edge stones by half a course.
    for row in range(4):
        for i in range(10 if row%2 else 11):
            x=-.67+i*.081+.0405*(row%2)
            q=rnd(i+9,row)
            y=-.268-.009*q
            m.box(x,y,-.235+.079*row,.078,.049,.076,
                  ('#504543','greystone','rubble','stone')[row],
                  k=.32,bev=.005,taper=.98)
    for i in range(11):
        m.box(-.67+i*.081,-.262,.074,.079,.067,.035+.004*rnd(i,4),
              'stone','mudpale',k=.25,bev=.006)
    # A narrow stair at the return, kept clear of the moving boat.
    for i in range(5):
        m.box(-.796,-.485-.043*i,-.243,.163,.051,.337-.059*i,
              'greystone','stone',k=.29,bev=.006)
    for i in range(11):
        a=.31*i+.11
        u,v=.535+.171*cos(a),-.419-.198*sin(a)
        w=.032+.041*rnd(i,13)
        _rock(m,u,v,-.098,w,w*.85,.129+.115*rnd(i,23),i+317,
              '#302d32','#524443',n=6,lean=.026)
    with m.at(-.383,.052,.095):
        m.box(0,0,0,.731,.317,.296,'brick','mud',k=.243,taper=.969)
        m.box(0,0,.286,.762,.337,.041,'#bf884d','mudpale',bev=.008)
        for q in (-1,1):
            m.box(0,.144*q,.319,.73,.033,.041,'mudred','mudpale',bev=.004)
            m.box(q*.349,0,.321,.032,.26,.037,'mudred','mudpale',bev=.004)
            for j in range(5):
                m.box(q*.337,-.136,j*.053,.067-.014*(j%2),.053,
                      .051,'stone','mudpale',bev=.004,k=.34)
            x=q*.171
            m.box(x,-.159,0,.147,.021,.226,'#332018')
            m.box(x,-.174,.222,.211,.037,.034,'wood')
            with m.at(x+q*.044,-.19,0,q*.56):
                for j in range(3):
                    m.box((j-1)*.020,0,0,.019,.022,.213,'wood',k=.117)
                for pos in (.034,.154):
                    m.box(0,-.011,pos,.066,.009,.016,'#42291d')
            for u in (-1,1): m.box(x+u*.081,-.167,0,.019,.021,.218,'#563825')
        for i in range(10): m.box(-.327+.073*i,-.164,.27,.01,.037,.013,'wood')
    for i,(x,y,r) in enumerate([(-.466,-.191,.044),(-.361,-.17,.053),(-.253,-.185,.039),(-.02,-.164,.053)]):
        _jar(m,x,y,.096,r,'#d6a347' if i==1 else '#a45934')
    m.box(.098,-.123,.097,.114,.155,.093,'goldthatch','#d6a347',bev=.015)
    for y in (-.165,-.08):
        m.box(.098,y,.096,.121,.014,.098,'#734428',bev=.005)
    return m,1024


def _hull(m,sailing):
    """Planked shell built on cross sections, with a cutwater and a rolled load."""
    def station(u,t,inner=False):
        e=abs(u)
        y=(1-e**2.22)*(.123+.168*t**.63)+.011
        if inner: y*=.82
        z=.242*t+e**3*(.052 if u<0 else .122)+.02*(1-t)+(.033*(1-t) if inner else 0)
        return (.91+.087*t)*u,y,z
    for i in range(20):
        a,b=i/10-1,(i+1)/10-1
        def p(t,side,inner=False):
            x,y,z=station(t[0],t[1],inner)
            return (x,y*side,z)
        for s in (-1,1):
            def strip(v0,v1,mat,inner=False):
                pts=[p(t,s,inner) for t in [(a,v0),(b,v0),(b,v1),(a,v1)]]
                m.face(pts if (s<0)!=inner else pts[::-1],mat,k=.42)
            for j,mat in enumerate(('#463022','wood','#63412c','#b58a57','#503325')):
                strip(j/5,(j+1)/5,mat)
            strip(0,1,'wood',True)
            pts=[p((a,1),s),p((b,1),s),p((b,1),s,True),p((a,1),s,True)]
            m.face(pts if s<0 else pts[::-1],'#d2ab74')
        for inner in (False,True):
            pts=[p((u,0),s,inner) for u,s in ((a,-1),(b,-1),(b,1),(a,1))]
            m.face(pts if inner else pts[::-1],'#906242' if inner else '#47301f')
    for s in (-1,1):
        m.tube([(s*.906,0,.075+(s>0)*.068),(s*.993,0,.35+(s>0)*.08)],.025,'wood',6)
        m.box(s*.691,0,.191,.228,.228,.036,'wood',k=.23,bev=.008)
    for x in (-.44,0,.44): m.box(x,0,.146,.063,.456,.037,'#855938')
    if sailing:
        m.tube([(.068,0,.067),(.024,0,1.23)],.031,'wood',7,r1=.019)
        def cloth(t,v):
            return (.45-.998*t,.122*sin(pi*t)*sin(pi*v),.353+.068*t+.755*(1-t)*v)
        for side in (-1,1):
            m.mesh(lambda u,v:(lambda x,y,z:(x,y+side*.006,z))(*cloth(u*.997 if side>0 else (1-u)*.997,v)),10,6,'#efdcb8')
    else:
        # Roll the cloth over the load. Two reeded bands follow the crown.
        with m.at(-.145,0,.248,lean=pi/2):
            def profile(t):
                return 1+.037*sin(5*t)+.039*sin(3*t+1)
            m.lathe(0,0,-.453,[(0,0),(.122,0),(.153,.032),(.161,.118),
                    (.149,.211),(.167,.408),(.153,.696),(.162,.805),(.126,.895),(0,.895)],
                    13,'goldthatch',k=.52,plan=profile)
            for z in (-.246,.232):
                m.lathe(0,0,z,[(.139,-.029),(.165,-.024),(.17,-.015),(.17,.015),
                        (.165,.024),(.139,.029)],13,'wood',k=.22,plan=profile,
                        mats=['#693e29','#bc875c','#6a412d','#b98057','#693e29'])
        for side in (-1,1):
            for u in (-.721,-.54,.54,.721):
                x,y,z=station(u,1,True)
                m.tube([(x*.938,0,.064),(x*.966,side*y*.84,.109),
                        (x,side*y,z+.005)],.014,'wood',5,k=.21)


def boat():
    """Moored Qana cargo hull, with the sail stowed."""
    m=Model('boat')
    _hull(m,False)
    return m,1024


def tihama():
    """Three sizes of reed roof around an open clay yard."""
    m=Model('tihama')
    m.prism(_oval(0,0,1,.83,25,36),0,.037,'soil','mudpale',taper=.941)
    def rim(t,r,z):
        a=-pi/2+.202+t*(2*pi-.404)
        return (.941*r*cos(a),.745*r*sin(a),z+.013*sin(5*a))
    for j in range(38):
        a,b=j/38,(j+1)/38
        for r0,z0,r1,z1 in [(1,.031,.987,.219),(.987,.219,.945,.224),(.945,.224,.933,.03)]:
            m.face([rim(a,r0,z0),rim(b,r0,z0),rim(b,r1,z1),rim(a,r1,z1)],'mud',k=.22)
    for s in (-1,1): m.box(.186*s,-.713,.037,.062,.06,.223,'mudred','mudpale',taper=.89)
    _palm(m,.084,.443,.033,.805,12,9)
    for i,(x,y,r,a) in enumerate([(-.334,.161,.36,.342),(.401,.104,.273,-.304),(.315,-.401,.184,-1.02)]):
        with m.at(x,y,.031,a,r):
            m.lathe(0,0,0,[(1,0),(.987,.103),(.94,1.02),(.91,1.118)],22,'#be9263',k=.341)
            m.ring(0,0,.931,.95,.132,.125,22,'#52351f')
            m.box(0,-.96,.011,.591,.103,.752,'#3a2115',taper=.791)
            m.box(0,-.967,.744,.688,.096,.088,'wood')
            for q in (-1,1): m.tube([(.303*q,-.96,0),(.258*q,-.959,.75)],.043,'wood',6)
            profile=[(1.2,.971),(1.23,1.061),(.888,1.55),(.962,1.49),(.613,1.965),(.678,1.931),
                     (.305,2.35),(.354,2.302),(.129,2.598),(0,2.643)]
            m.lathe(0,0,0,profile,24,'goldthatch',k=.313,
                    mats=['#976632','goldthatch','#7a4d24','#ce963f','#815627','goldthatch',
                          '#815627','#ce963f','goldthatch'],plan=lambda t:1+.016*sin(11*t+i))
            m.ring(0,0,2.49,.144,.068,.064,12,'#8e5726')
    _jar(m,-.017,-.281,.034,.054)
    _jar(m,.064,-.216,.034,.045)
    return m,1024


def aden():
    """Three circular still pools descend to the open eastern lip."""
    m=Model('aden')
    m.prism(_oval(0,0,.968,.812,29,42),0,.072,'#34333a','crag',taper=.93)
    for i in range(17):
        a=.525+5.22*i/16
        x=.806*cos(a)
        y=.799*sin(a)
        h=.244+.272*(1+sin(a-.704))+.124*rnd(i,30)
        _rock(m,x,y,0,.216,.231,h,12+i,'#34333a','#5f514a',13,lean=-x*.041)
        for j in (-1,1):
            _rock(m,x*.88+.069*j,y*.836,.031,.129,.147,h*(.241+.402*rnd(i,j)),17+i+4*j,
                  '#59473d','crag',7)
    basins=[(-.526,.20,.209,.285),(-.032,.031,.261,.169),(.577,-.131,.337,.059)]
    for j,(x,y,r,z) in enumerate(basins):
        m.prism(_oval(x,y,r+.095,r+.074,21+j,18),.056,z-.027,'crag','tan',taper=.877)
        # Each wall runs up from the shelf, over the lip and down to the water.
        m.lathe(x,y,z,[(r+.012,0),(r,.155),(r+.005,.163),(r,.177),(r-.044,.177),(r-.044,.116)],
                32,'stone',k=.284,mats=['stone','#ba925a','mud','#e8c895','#936746'])
        m.water(_oval(x,y,r-.043,r-.043,0,32,0),z+.149,'#258e90')
        for k in range(7):
            m.box(x,y-r-.018-.034*k,z-.044,.125,.036,.217-k*.022,'stone','mudpale',k=.187)
        if j:
            a,b,R,Z=basins[j-1]
            with m.at(a,b,Z+.134,math.atan2(y-b,x-a)):
                L=math.hypot(y-b,x-a)-R-r+.081
                with m.at(R-.04,0,0,lean=math.atan2(Z-z,L)):
                    m.box(math.hypot(Z-z,L)/2,0,-.011,math.hypot(Z-z,L),.084,.041,'stone',k=.193)
    return m,1024


def doan():
    """Five pale houses in front of a banded escarpment with three recesses."""
    m=Model('doan')
    m.prism(_oval(0,-.188,.992,.446,7,36),0,.093,'redcrag','tan',k=.332,taper=.898)
    # A single sinuous wall has a common plan at all heights.
    plan=[]
    for i in range(41):
        u=i/40
        indent=.121*(.5-.5*cos(6*pi*u))**2
        plan.append((-.925+1.85*u,-.067+indent+.038*rnd(i,2)+.111*abs(2*u-1)**8))
    plan.extend([(.944,.325),(.853,.549),(.335,.6),(-.24,.617),(-.842,.542),(-.952,.228)])
    lo=None
    for j,(level,offset,mat) in enumerate([(0,-.047,'redcrag'),(.207,-.006,'redcrag'),(.33,.024,'#973e2a'),
            (.389,.012,'#b55431'),(.432,.039,'#7b3929'),(.672,.062,'#b65437'),(.734,.043,'redcrag'),
            (.812,.052,'#99472f'),(.919,.042,'#bb5934'),(.94,.008,'#7b3929'),(1.056,.012,'#c7673e')]):
        hi=[]
        for i,(x,y) in enumerate(plan):
            f=math.exp(-((x+.23)/.115)**2)
            z=level*(1-.06*f)+(.011 if j>8 else .02)*sin(6*x+j*.15)+.013*rnd(i,j) if j else 0
            hi.append((x*(1-.028*level),y+offset+.01*rnd(i,j+7),z))
        if lo:
            for i in range(len(plan)):
                stone='#7b3929' if (hi[i][1]>.081 and 2<i<39 and j in (3,5,8)) else mat
                m.face([lo[i-1],lo[i],hi[i],hi[i-1]],stone,k=.56)
        lo=hi
    # The three deep recesses rule out a radial fan. Triangulate the plan,
    # then restore the individual heights so the lip and cap share vertices.
    for i,j,k in tessellate_polygon([[Vector((a,b,0)) for a,b,c in lo]]):
        a,b,c=lo[i],lo[j],lo[k]
        if (b[0]-a[0])*(c[1]-a[1]) < (b[1]-a[1])*(c[0]-a[0]): b,c=c,b
        m.face([a,b,c],'redcrag',k=.487)
    for j in range(13):
        _rock(m,-.825+j*.143,-.048,.074,.128,.106,.122+.254*rnd(j,7),j+21,'#96422c','redcrag',n=9)
    for i,(x,y,h) in enumerate([(-.617,-.224,.23),(-.361,-.167,.263),(-.107,-.26,.20),(.144,-.21,.275),(.403,-.17,.236)]):
        _home(m,x,y,.085,.186,.167,h,.056*sin(i*3),('mudpale','#e5bc8b','mud')[i%3],2)
    for i,(x,y) in enumerate([(-.716,-.323),(.025,-.354),(.576,-.293)]):
        _palm(m,x,y,.083,.306,i+5,n=8)
    for i,x in enumerate((-.339,.324)):
        for j in range(9):
            m.bush(x-.23+.057*j,-.451+.038*sin(j*.65+i),.09,.069,'leafdark' if j%3 else 'leaf',j,seg=6,sq=.673)
    return m,1024


def _egg(m,x,y,z,rx,ry,rz,mat,rot=0,tilt=0,n=10):
    """Tapered volumes for animal anatomy and resin drops."""
    with m.at(x,y,z,rot,lean=tilt):
        m.lathe(0,0,0,[(0,-rz),(.575,-.814*rz),(.917,-.399*rz),(1,0),(.908,.438*rz),(.57,.834*rz),(0,rz)],
                n,mat,k=.281,plan=lambda a: 1/math.hypot(cos(a)/rx,sin(a)/ry))


def incense():
    """A low fork, a fresh cut and a bowl of amber resin in the foreground."""
    m=Model('incense')
    m.prism(_oval(0,0,.974,.633,15,37),0,.061,'tan','soil',k=.522,taper=.94)
    for i,(x,y,w) in enumerate([(-.681,-.28,.105),(-.518,.396,.086),(.687,-.147,.11),(.034,-.466,.076)]):
        _rock(m,x,y,.033,w,.871*w,1.17*w,i,'#957151','tan')
    for x,y,s,count in [(-.358,.074,1,5),(.438,.202,.565,3)]:
        with m.at(x,y,.05,k=s):
            wood='#ac8b65'
            for j in range(5):
                a=2*pi*j/5
                m.tube([(0,0,.127),(.103*cos(a),.103*sin(a),.036),(.222*cos(a),.222*sin(a),.017)],
                        .069,wood,7,r1=.019)
            m.tube([(0,0,0),(.036,.025,.164),(.067,0,.319),(-.007,.04,.477)],.132,wood,10,r1=.083)
            for j in range(count):
                a=2*pi*j/count+.243
                length=.472-.167*(j%2)
                X,Y=length*cos(a),length*sin(a)
                Z=.744+.192*sin(1.12*j)**2
                m.tube([(.046,.013,.349),(.029+X*.455,Y*.34,.476),(.053+X*.766,Y*.824,.515+.102*(j%2)),
                        (X*.99,Y*.94,Z-.128),(X,Y,Z)],.077,wood,7,r1=.033)
                for t in (-1,1):
                    xx=X+cos(a+t*1.49)*.095
                    yy=Y+sin(a+t*1.49)*.095
                    m.tube([(X*.99,Y*.94,Z-.137),(xx,yy,Z-.018)],.03,wood,6,r1=.016)
                    m.bush(xx,yy,Z-.048,.114,'#74773c' if t==1 else 'leafdark',j*4+t,seg=8,sq=.799)
                m.bush(X,Y,Z,.151,'leaf' if j%3 else '#74773c',j+2,seg=10,sq=.697)
                for k in range(3):
                    m.bush(X+.096*cos(2.1*k),Y+.096*sin(2.1*k),Z+.074,.071,
                           '#74773c' if k%2 else 'leaf',j+k,seg=6,sq=.77)
            if count==5:
                _egg(m,.051,-.083,.247,.081,.021,.088,'#713923',tilt=.19)
                _egg(m,.056,-.093,.255,.069,.022,.065,'#dfaa68',tilt=.19)
                for i in range(3):
                    _egg(m,.015+.038*i,-.116,.232-.029*(i%2),.019,.019,.036,'#f6b638',n=7)
    with m.at(.294,-.306,.054):
        m.lathe(0,0,0,[(.106,0),(.149,.044),(.182,.108),(.183,.127),(.159,.127),
                       (.144,.086),(.103,.061),(0,.061)],20,'#a65b37')
        m.ring(0,0,.095,.171,.014,.017,20,'#e3b67b')
        m.bush(0,0,.084,.148,'#f6b638',seg=12,sq=.412)
        for j in range(13):
            a=2.398*j
            r=.033*math.sqrt(j)
            m.bush(cos(a)*r,sin(a)*r,.158-.031*j/13,.021+.012*rnd(j),
                   ('#ffdc7c','#e19121','#f6b638')[j%3],j,seg=5,sq=.83)
        m.tube([(.069,-.014,.174),(.35,-.061,.108)],.016,'wood',7,r1=.024)
        _egg(m,.065,-.014,.175,.059,.046,.019,'#91653b')
    return m,1024


def _camel(m,x,y,angle,low):
    """Folded forelegs, tucked hind fetlocks and a raised neck in profile."""
    coat='#bb8351' if not low else '#d5a161'
    shadow='#8d5836'
    bridle='#6f462e'
    with m.at(x,y,.05,angle):
        _egg(m,0,0,.213,.321,.151,.167,coat,n=15)
        _egg(m,-.119,0,.337,.142,.132,.154,coat,n=11)
        _egg(m,.186,0,.214,.132,.141,.146,coat)
        _egg(m,-.219,0,.19,.114,.114,.155,coat)
        for s in (-1,1):
            with m.at(0,s*.095,.002):
                # Lower arms and knees curve forwards, folded feet return beneath the body.
                m.tube([(.182,0,.237),(.155,.007*s,.116),(.292,.024*s,.051)],.061,coat,8,r1=.039)
                _egg(m,.29,.024*s,.048,.054,.041,.046,shadow,n=8)
                _egg(m,.174,.032*s,.039,.12,.034,.033,coat,n=8)
                _egg(m,.054,.029*s,.034,.047,.036,.031,shadow,n=8)
                m.tube([(-.197,0,.232),(-.098,.018*s,.111),(-.286,.028*s,.049)],.071,coat,8,r1=.042)
                _egg(m,-.28,.021*s,.042,.049,.033,.04,shadow,n=8)
                _egg(m,-.183,.028*s,.038,.104,.032,.032,coat,tilt=-.021,n=8)
                _egg(m,-.069,.024*s,.027,.047,.033,.025,shadow,n=8)
        m.tube([(-.274,0,.286),(-.339,.037,.232),(-.343,.066,.10),(-.391,.069,.043)],
               .017,shadow,6,r1=.011)
        _egg(m,-.381,.067,.055,.029,.016,.042,'#513427',tilt=.739,n=7)
        H=.52 if low else .67
        X=.52 if low else .427
        m.tube([(.194,0,.186),(.285,0,.237),(.358,-.005,.329),(.38,-.009,.459),
                (X-.043,-.01,H-.088),(X,-.019,H)],.091,coat,10,r1=.045)
        # Soft chin, projecting cleft muzzle, upright ears, cheek straps.
        with m.at(X,-.017,H,-.115,lean=.285 if low else .045):
            _egg(m,.037,0,.005,.089,.062,.07,coat,n=12)
            _egg(m,.106,0,-.013,.082,.048,.04,coat)
            _egg(m,.16,0,-.015,.045,.047,.034,shadow)
            _egg(m,.112,0,-.041,.075,.041,.019,'#9d6a3e')
            for s in (-1,1):
                _egg(m,-.011,s*.038,.061,.018,.016,.042,coat,tilt=-.44,n=7)
                _egg(m,.063,.058*s,.016,.013,.009,.011,'#241814',n=7)
                _egg(m,.179,.038*s,-.006,.01,.006,.007,'#392219',n=6)
                m.tube([(.146,.045*s,-.034),(.116,.05*s,-.026),(.017,.062*s,-.019),
                        (-.026,.047*s,.046)],.007,bridle,5)
            m.tube([(.142,-.046,-.022),(.137,-.034,.015),(.137,.034,.015),(.142,.046,-.022)],.008,bridle,5)
        # Saddlecloth sits over the hump with a visible pale selvedge on both sides.
        with m.at(-.041,0,0):
            def cover(u,v):
                a=(v-.5)*pi
                return ((u-.5)*.459,.181*sin(a),.24+cos(a)*(.187+.087*sin(pi*u)**2))
            m.mesh(cover,10,12,'#a7402f',k=.24)
            for q in (-1,1):
                m.box(0,q*.179,.205,.455,.02,.057,'#a7402f',bev=.005)
                m.box(0,q*.186,.216,.448,.016,.011,'#e0bd7a')
                m.box(0,q*.209,.234,.343,.133,.161,'goldthatch','mudpale',bev=.029)
                for side in (-1,1):
                    m.box(.103*side,q*.207,.229,.028,.15,.171,bridle,bev=.009)
            for t in (.19,.81):
                m.tube([(a,b,c+.005) for a,b,c in (cover(t,k/10) for k in range(11))],
                       .012,bridle,5)


def caravan():
    """Rest stop. Leave space between two necks and the ring of the well."""
    m=Model('caravan')
    m.prism(_oval(0,0,.99,.727,22,35),0,.054,'tan','mud',k=.52,taper=.956)
    _camel(m,-.492,-.222,-.286,False)
    _camel(m,.464,.194,pi-.294,True)
    with m.at(-.352,.36,.051):
        m.lathe(0,0,0,[(.272,0),(.257,.213),(.275,.219),(.27,.25),(.188,.25),
                      (.184,.214),(.19,0)],28,'stone',k=.38,
                mats=['stone','mudpale','#d0af87','mudpale','mud','greystone'])
        m.water(_oval(0,0,.191,.191,1,28,0),.014,'#1f494c')
        for i in range(14):
            a=2*pi*i/14
            m.lathe(0,0,.248,[(.269,0),(.266,.016),(.191,.016),(.189,0)],3,
                    'mudpale' if i%3 else '#d0af87',a0=a+.009,a1=a+2*pi/14-.009)
    with m.at(.331,-.341,.051):
        m.lathe(0,0,0,[(.061,0),(.078,.146),(.062,.146),(.053,.04),(0,.04)],14,'wood')
        for z in (.032,.125): m.ring(0,0,z,.066+.062*z,.007,.015,14,'#59351d')
        m.tube([(.075*cos(i*pi/8),0,.129+.09*sin(i*pi/8)) for i in range(9)],.007,'#815533',5)
    m.lathe(.546,-.297,.05,[(.103,0),(.1,.016),(.081,.022),(.068,.016),(.055,.023),
                            (.042,.017),(.038,0)],19,'goldthatch',k=.147)
    return m,1024
