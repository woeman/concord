"""Design interpretation of the front elevation on the Yemen sheet.
The stone courses, erosion, brief flood and foam are artistic choices.
"""
from kit import *
import textures


def surfaces(out):
    for key,make in {
        'sluice': lambda: textures.ashlar(512,'#efd4aa','#9a7152',6,.2,102),
        'ironrock': lambda: textures.rock(512,'#a55339','#d27e54','#663427',22,.14),
        'wadi': lambda: textures.rock(512,'#bb9065','#dec197','#805b3b',11,.13),
        'flood': lambda: textures.water(512,'#238d91','#8dd7cd',32),
        'spume': lambda: textures.water(512,'#5db8ae','#e5f9eb',34),
        'dam_pool': lambda: textures.water(512,'#21646d','#4aadc0',93),
        'bank': lambda: textures.plaster(512,'#a8794b',26,.55),
        'dam_lime': lambda: textures.rock(512,'#e6ca9c','#fff2d3','#b38e68',72,.07),
        'dam_dress': lambda: textures.rock(512,'#d0a979','#eed0a8','#9e7959',76,.10),
        'dam_lip': lambda: textures.rock(512,'#efd9b6','#ffefd8','#c79768',27,.04),
        'dam_wet': lambda: textures.rock(512,'#815844','#ad8559','#563c38',67,.12),
        'dam_rust': lambda: textures.rock(512,'#9b4931','#c57a51','#5c342d',29,.26),
        'dam_pour': lambda: textures.water(512,'#30a6a1','#c6f2e4',42),
    }.items():
        f=os.path.join(out,key+'.png')
        if not os.path.isfile(f): make().save(f)


def _stone(m,x,y,z,w,d,h,s,mat=None):
    # Slightly battered blocks, with chipped upper corners to catch the sun.
    if not mat:
        mat=('dam_lime','dam_dress','dam_lime','dam_lime','dam_lip')[int(5*rnd(s,27))]
    m.box(x,y,z,w,d,h,mat,k=.19+.10*rnd(s,28),turn=.031*(rnd(s,24)-.5),
          taper=.976+.023*rnd(s,25),bev=min(.14*h,.0027+.003*rnd(s,26)))


def _shoulder(m,x,y,w,d,h,s):
    # A leaning stack with a narrow undercut between the two main beds.
    n=7
    p=[]
    for i in range(n):
        a=2*pi*(i+.19*rnd(i,s))/n+.32*s
        p.append((cos(a)*(.72+.42*rnd(i,s+1)),sin(a)*(.72+.39*rnd(i,s+2))))
    layers=((0,1.10),(.43,.96),(.52,.81),(.55,.92),(.89,.71),(1,.48))
    old=None
    for j,(t,k) in enumerate(layers):
        ring=[]
        for i,(u,v) in enumerate(p):
            r=k*(.9+.18*rnd(i+j*5,s+3))
            ring.append((max(-1.012,min(1.012,x+w*(u*r-.15*t))), y+d*(v*r+.14*t),
                         .018+h*t*(1-.077*u+.068*v+.049*rnd(i,s+4))))
        if old:
            mat=('ironrock','dam_rust','dam_wet','ironrock','dam_rust')[j-1]
            for i in range(n):
                m.face([old[i-1],old[i],ring[i],ring[i-1]],mat,k=.33)
        old=ring
    m.face(ring,'ironrock',k=.28)


def _chip(m,x,y,z,r,s,mat):
    # Embedded scree. Only the exposed surfaces need a face.
    n=5
    p=[]
    for i in range(n):
        a=2*pi*i/n+s
        p.append((x+cos(a)*r*(.83+.52*rnd(i,s)),y+sin(a)*r*(.64+.44*rnd(i,s+7)),z))
    cap=[(x+(u-x)*.64+.15*r,y+(v-y)*.65,z+r*(.42+.28*rnd(i,s+2))) for i,(u,v,_) in enumerate(p)]
    for i in range(n):
        m.face([p[i-1],p[i],cap[i],cap[i-1]],mat,k=.16)
    m.face(cap,mat,k=.21)


def _bank(m):
    # End this core inside the inner piers so that the dark mouths stay open.
    with m.at(.565,0,0,pi/2):
        m.slab([(-.163,.03),(.238,.03),(.177,.318),(.048,.318)],[],1.13,'bank',k=.39)
    m.box(0,-.12,.029,1.079,.081,.13,'dam_wet',k=.33,taper=.74)
    for j in range(4):
        count=12+(j%2)
        ends=[-.534]+[-.534+1.068*(i+.41*(rnd(i,j)-.5))/count for i in range(1,count)]+[.534]
        for i,(a,b) in enumerate(zip(ends,ends[1:])):
            mat=('dam_wet','redcrag','dam_dress','tan','wadi')[min(4,j+int(rnd(i,j+2)*2))]
            _stone(m,(a+b)/2,-.165+j*.009+.007*rnd(i,j+5),.031+.034*j,b-a-.001,
                   .059,.0344,i+42*j,mat)
    # Break the long earth slope into shallow erosion gullies.
    def slope(u,v):
        x=(u-.5)*1.063
        y=-.100+.148*v
        relief=.009+.004*sin(57*x+.8*v)+.004*sin(131*x+.4*v)+.003*sin(22*x+5*v)
        return (x,y-relief*(1-.56*v),.121+.197*v)
    m.mesh(slope,41,5,'bank',k=.36)
    for j in range(16):
        _stone(m,-.526+(j+.5)*.06575,.052,.309,.064,.052,.023+rnd(j)*.004,j)
    # A few offsets in the upper facing suggest a separate repair campaign.
    for j in range(11):
        _stone(m,-.478+.0956*j,.014,.249,.094,.038,.034+.01*rnd(j,7),j+57,
               'dam_dress' if j in (2,3,4,9) else 'tan')


def _outlet(m,s):
    # The first four lips follow the existing glint positions in look.js.
    # Positive d is downstream. At each drop a broken sheet curls over the
    # lip and flares at the foot, exposing the deeper green between the jets.
    m.box(0,-.018,.029,.141,.301,.182,'flood',k=.30)
    rows=[]
    for j in range(4):
        d=.166+.073*j
        z=.212-.039*j
        for a,b,mat in ((0,0,'flood'),(.033,.0005,'flood'),(.046,.001,'dam_pour'),
                        (.057,-.003,'dam_pour'),(.064,-.012,'dam_pour'),
                        (.068,-.025,'spume'),(.071,-.035,'spume')):
            rows.append((d+a,z+b,mat))
    rows.extend([(.458,.056,'spume'),(.472,.060,'spume'),(.49,.056,'dam_pour'),
                 (.515,.054,'flood'),(.556,.049,'flood'),(.598,.043,'flood'),(.645,.038,'dam_pool'),
                 (.672,.033,'dam_pool'),(.688,.029,'dam_pool'),(.701,.018,'spume'),
                 (.719,.013,'dam_pool'),(.758,.008,'dam_pool'),(.798,.004,'dam_pool'),
                 (.842,.002,'dam_pool'),(.879,-.005,'dam_pool')])
    def point(u,r):
        d,z,mat=rows[r]
        flow=sin(31*u+4*d+s)+.7*sin(45*u-7*d+s)
        half=.07+.019*min(1,(d-.166)/.39)
        wave=(.0009 if mat=='flood' else .00155)*flow
        tail=max(0.,(d-.615)/.264)
        half+=tail*.009
        wave+=.0025*tail*sin(51*u+12*d)
        return ((2*u-1)*half, -d+(.002+.031*tail*tail)*flow, z+wave)
    for j in range(len(rows)-1):
        a,z,mat=rows[j]
        for i in range(13):
            u,v=i/13,(i+1)/13
            c=mat
            if mat=='spume' and rnd(i+j,s)<.33:c='dam_pour'
            if mat=='dam_pour' and rnd(i+3*j,s)<.18:c='flood'
            m.face([point(u,j+1),point(v,j+1),point(v,j),point(u,j)],c,
                   uv=[(u,rows[j+1][0]*2.7),(v,rows[j+1][0]*2.7),(v,a*2.7),(u,a*2.7)])
        for u in (0,1):
            p,q=point(u,j),point(u,j+1)
            f=[p,q,(q[0],q[1],-.012),(p[0],p[1],-.012)]
            m.face(f if u else f[::-1],'flood',k=.25)
    a,b=point(0,-1),point(1,-1)
    m.face([(a[0],a[1],-.013),(b[0],b[1],-.013),b,a],'flood',k=.31)
    for j in range(4):
        for i in range(7):
            seed=41*i+91*j+s
            u=(i+.27+.44*rnd(seed))/7
            width=.008+.029*rnd(seed,2)
            start=j*7+1+int(4*rnd(seed,3))
            end=j*7+7+int(2*rnd(seed,4))
            last=None
            for r in range(start,end+1):
                x,y,z=point(u,r)
                half=width*.15*(.29+.85*sin(pi*(r-start)/(end-start)))
                x+=.0015*sin(2*r+s)
                # Keep a broken highlight just in front of the moving sheet.
                p=(x-half,y-.0029,z+.0028)
                q=(x+half,y-.0029,z+.0028)
                if last:
                    m.face([p,q,last[1],last[0]],'#e0f7ed' if i%3==0 else '#99dfd6')
                last=(p,q)
        for i in range(10):
            x=.135*(rnd(i+12*j,s+5)-.5)
            d=.238+.073*j+.018*rnd(i+4*j,s+6)
            _chip(m,x,-d,.171-.039*j,.006+.008*rnd(i+5*j,s),27*i+s,
                  'spume' if i%3 else '#e1f4e3')
    for i in range(37):
        u=.10+.80*rnd(i,s)
        j=28+int(11*rnd(i,s+8))
        x,y,z=point(u,j)
        a,b,c=point(u+.02,j+1)
        m.face([(a-.0013,b,c+.003),(a+.001,b,c+.003),(x+.003,y,z+.004),(x-.003,y,z+.004)],'#9bdbcd')


def _gate(m,s):
    m.box(0,.157,.031,.30,.065,.373,'sluice',k=.34)
    m.box(0,.119,.055,.154,.032,.30,'#352820')
    for sign in (-1,1):
        m.box(sign*.117,.003,.031,.089,.29,.365,'dam_dress',k=.32)
        for j in range(7):
            # Running bond, with the shorter end alternating between courses.
            split=.057 if j%2 else -.069
            for a,b in ((-.157,split),(split,.155)):
                _stone(m,sign*.119,(a+b)/2,.035+.05*j,.099,b-a-.001,.0506,21*j+sign+s)
        for j in range(3):
            _stone(m,sign*(.145-.011*j),-.129+.012*j,.033+.083*j,.108-j*.014,.161,.084,
                   14*j+s,'dam_dress' if not j else 'dam_lime')
        for i,h in enumerate([.309,.231,.172,.135,.099,.072,.047,.026]):
            x=sign*(.089+.003*i)
            y=-.18-.059*i
            m.box(x,y,.026,.046,.061,h,'dam_wet' if i>4 else 'sluice',k=.24)
            _stone(m,x,y,.023+h,.049,.058,.016,i+sign+s)
        for i in range(9):
            _chip(m,sign*(.128+.034*rnd(i,s)),-.48-.133*rnd(i,s+3),.024,
                  .016+.019*rnd(i,s+7),i+17*s,'dam_wet' if i%2 else 'redcrag')
    # A deep lintel and broken cap courses give the mouths a light upper edge.
    m.box(0,-.013,.354,.317,.265,.076,'sluice',k=.28,bev=.004)
    _stone(m,0,-.153,.34,.247,.046,.055,s,'dam_lip')
    for j in range(3):
        for i in range(3):
            _stone(m,(i-1)*.114,-.098+j*.098,.428,.112,.096,.035+.003*rnd(i,j+s),i+7*j+s)
    for i in range(3):
        _stone(m,(i-1)*.086,.009,.459,.0845,.203,.027,i+s,'dam_lip')
    for q in (-1,1):
        _stone(m,q*.099,.068,.483,.06,.069,.016,s+q)
    _outlet(m,s)


def dam():
    m=Model('dam')
    p=[]
    for j in range(64):
        a=j*2*pi/64
        p.append((math.copysign(abs(cos(a))**.55,cos(a))*(.96+.055*rnd(j,7)),
                  math.copysign(abs(sin(a))**.55,sin(a))*(.66+.043*rnd(j,8))))
    m.prism(p,-.016,.052,'redcrag','wadi',k=.43,taper=.924)
    # The upper pool keeps its quiet edge behind both gates.
    p=[(-.79,.05),(.79,.05),(.75,.35),(.59,.51),(.38,.535),(.15,.49),(-.12,.57),(-.39,.54),(-.69,.48),(-.78,.42)]
    m.prism([(a*1.1,b*1.21) for a,b in p],.032,.218,'ironrock','wadi',taper=.83)
    m.prism([(a*.96,b) for a,b in p],.248,.007,'flood',k=.68)
    _bank(m)
    for side in (-1,1):
        for i in range(9):
            y=-.255+.091*i
            _shoulder(m,side*(.858+.031*sin(i*3)),y,.125,.153,
                      .12+.271*sin(.37*i)+.036*rnd(i,side),i+11*side)
        for i in range(6):
            _shoulder(m,side*.935,-.182+.115*i,.066,.102,.071+.113*rnd(i),20+i+side)
        with m.at(.64*side,0,0):
            _gate(m,26+side)
            # Bridge the short drop from the model apron to its painted tailwater.
            for j in range(16):
                d=.665+rnd(j,side)*.065
                h=.006+.008*rnd(j,side+9)
                _chip(m,.18*(rnd(33+j,4*side)-.5),-d,.032-(d-.665)*.24,h,j+29,
                      '#bfefdc' if j%3==0 else 'dam_pour')
            for k in (-1,1):
                m.tube([(k*.107,-.781,-.004),(k*.087,-.607,.044)],.021,'dam_wet',5,r1=.029)
    # Most gravel collects against stonework. Keep the central cut light and dry.
    for i in range(186):
        x=(rnd(i,19)-.5)*1.81
        y=-.176-.425*rnd(i,14)**1.72
        r=.011+.038*rnd(i,16)**3
        if abs(abs(x)-.64)<.15 or (y<-.32 and abs(x)<.095): continue
        _chip(m,x,y,.032,r,i+80,('tan','redcrag','stone','wadi','dam_wet')[i%5])
    return m,1536
