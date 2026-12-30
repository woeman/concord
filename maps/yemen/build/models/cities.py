"""Yemen's skyline and freestanding masonry. Geometry and proportions are design ideas.
The corresponding yemen-3-<name>.md sheets at
https://github.com/woeman/concord/tree/c0e13d5397bae70af7f308bec1e41681014f57f9/helpers/inbox/maps
record the sources, dates and liberties taken in each reconstruction.
Coordinates use two units for the long side. The south face looks down negative Y.
"""
from kit import *

_CREAM = '#E7C99C'
_SHADOW = '#392319'
_LIME = '#F8E5BE'


def _ground(m, ry, height, seed, top='tan', side='redcrag', power=.77, triangle=0, stones=28):
    """Weathered shelf with a skirt of soft talus. Keep a flat surface for the footings."""
    def edge(a):
        x, y = cos(a), sin(a)
        r = 1 - .035 * rnd(round(a*18), seed) - .012*sin(9*a) - .013*sin(15*a+seed)
        return (math.copysign(abs(x)**power, x)*r*(1-triangle*(y+.1)),
                ry*math.copysign(abs(y)**power, y)*r)
    ring = [edge(i*pi/24) for i in range(48)]
    m.prism(ring, -.002, height+.002, side, top, k=.62, taper=.93)
    for i in range(stones):
        x, y = edge(6.28*rnd(i,seed+22))
        r = .011 + .036 * rnd(i,seed+1)**2
        m.bush(x*.949, y*.949, height*.61, r, [side,'crag',top][i%3], i, sq=.67, seg=5)


def _roof(m, w, d, z, mat, t=.022, h=.035, corners=False):
    """Recessed roof, four mitred coping strips and slightly proud corner caps."""
    for i in range(4):
        a,b = (w/2,d/2) if i%2==0 else (d/2,w/2)
        with m.at(0,0,z,i*pi/2):
            m.prism([(-a,-b),(a,-b),(a-t,t-b),(t-a,t-b)], -.002, h+.002, mat, k=.21)
            if corners:
                m.box(t/2-a,t/2-b,h,t,t,.018,mat,k=.2,bev=.004)


def _finish(w,d,h,rows,cap,seed):
    """Four fitted elevations on one texture. All finishes are artistic choices.
    Tie lifted plaster, run-off and lintels to the actual openings, including
    the fewer windows on the side walls. Small colour changes cost no extra faces.
    """
    import textures
    name=('valley' if cap else 'citadel')+'WallR3_'+str(seed)
    file=os.path.join(TEX,name+'.png')
    if os.path.isfile(file):
        return name
    W,H=192,640 if cap else 192
    y,x=np.mgrid[0:H,0:4*W]
    f=x//W
    u=((x%W+.5)/W-.5)/.99
    z=((H-y-.5)/H-.005)*h/.99
    rng=np.random.default_rng(690+seed)
    def grain(a,b):
        raw=rng.integers(0,256,(b,a),dtype=np.uint8)
        return np.asarray(Image.fromarray(raw).resize((4*W,H),Image.BICUBIC),dtype='f')/255-.5
    marks=grain(34,23 if cap else 8)
    streak=grain(122,11 if cap else 4)
    sand=grain(360,H)
    g=.21*marks+.17*streak+.18*sand+.12*grain(97,H//6)
    # Scuffed edges, quiet courses where the plaster wears thin.
    course=(z+marks*.004)/(.041 if cap else .026)
    joint=(course%1<.09)|((u*4+np.floor(course)*.49+marks*.06)%1<.039)
    g-=joint*(.11 if cap else .19)*np.clip(.55-marks*2,0,1)
    g+=np.clip((abs(u)-.47+marks*.04)*27,0,1)*.16
    g-=.17*np.clip(1-z/.092,0,1)
    colour=('#BA784E','#B97958','#AB6242','#CC915C','#AC6A41') if cap else (
        '#C18153','#B26843','#AD6541','#C2855A','#AC623D')
    a=np.zeros((H,4*W,3),dtype='f')+textures._rgb(colour[seed%len(colour)])
    if cap:
        a[z>cap[0]+.015*marks+.007*streak]=textures._rgb(_LIME)
        a[(z<cap[0]-.012)&(z>cap[0]-.027)]=textures._rgb('#DDAC7D')
        g-=.27*((z>cap[0]-.043)&(z<cap[0]-.027))
    for k,(base,high,n,width) in enumerate(rows):
        # Timber headers, warm reveals and a few rain marks below each sill.
        for face in (0,1,3):
            count=n if face==0 else max(1,n-1)
            axis=w if face==0 else d
            for j in range(count):
                dx=abs(u-(j+.5-count/2)*.78/count)*axis
                box=(f==face)&(dx<width*.5+.007+marks*.002)
                g+=.24*(box&(z>base-.009)&(z<base+high+.008))
                g-=.21*(box&(z<base))*np.clip(1+(z-base)/(.037+high),0,1)
                lintel=(f==face)&(dx<width*.5+.011)&(z>base+high)&(z<base+high+.009)
                a[lintel]=textures._rgb('#7B4D31')
                if cap and k and high>.06:
                    a[(f==face)&(dx<.006)&(z>base+high+.025)&(z<base+high+.039)]=textures._rgb('#503026')
    Image.fromarray(np.clip(a*(1+g[:,:,None]),0,255).astype('uint8')).save(file)
    return name


def _skin(m,w,d,h,mat,rows,shrink=.96,cap=None,top='mud',side=True,finish=None):
    """Tapered shell. Each row (base, opening height, count, width) is recessed into each facade."""
    paint=_finish(w,d,h,rows,cap,finish) if finish is not None else None
    for f in range(4):
        a,b=(w,d) if f%2==0 else (d,w)
        with m.at(0,0,0,f*pi/2):
            def point(u,z,depth=0):
                slope=1-(1-shrink)*z/h
                return (u*a*slope,-b*.5*slope+depth,z)
            def face(u0,z0,u1,z1,material):
                if z1>z0+.0001:
                    uv=[((f+.5+x*.99)/4,.005+.99*y/h) for x,y in rect(u0,z0,u1,z1)] if paint else None
                    m.face([point(u0,z0), point(u1,z0), point(u1,z1), point(u0,z1)],paint or material,uv=uv,k=.34)
            last=0
            for z,high,count,width in rows:
                if cap and last<cap[0]<=z:
                    face(-.5,last,.5,cap[0],mat)
                    last=cap[0]
                colour=cap[1] if cap and last>=cap[0] else mat
                face(-.5,last,.5,z,colour)
                last=z+high
                count=count if f==0 else max(1,count-1) if side and f!=2 else 0
                left=-.5
                for j in range(count):
                    ctr=(j+.5-count/2)*.78/count
                    u,v=ctr-width/(2*a),ctr+width/(2*a)
                    face(left,z,u,last,colour)
                    left=v
                    # Four real reveals before the dark interior. No coincident decals.
                    front=[point(u,z),point(v,z),point(v,last),point(u,last)]
                    back=[(x,y+.019,t) for x,y,t in front]
                    for i in range(4):
                        k=(i+1)%4
                        m.face([front[i],front[k],back[k],back[i]], colour if i==0 else '#75462F')
                    shutter=paint and high>.046 and rnd(j+f*5+int(z*43),finish)>.74
                    m.face(back,'wood' if shutter else _SHADOW,k=.098)
                    if paint and f==0 and high>.041:
                        x,y,_=point(ctr,z)
                        m.box(x,y-.003,z-.010,width+.019,.021,.011,
                              'yemShell' if cap and z>cap[0] else 'yemCoping',k=.18)
                face(left,z,.5,last,colour)
            face(-.5,last,.5,h,cap[1] if cap else mat)
    m.face([(x*shrink,y*shrink,h) for x,y in rect(-w/2,-d/2,w/2,d/2)],top,k=.26)


def _door(m,x,y,z,w,h,light,closed=False):
    m.box(x,y-.004,z,w,.014,h,'wood' if closed else _SHADOW,k=.17)
    for sign in (-1,1):
        m.box(x+sign*.56*w,y-.007,z,w*.12,.022,h,light,k=.18)
    m.box(x,y-.008,z+h,w*1.36,.026,w*.135,light,k=.22,bev=.002)


def _city_base(m,ry,seed,side,power,triangle=0):
    """Loose stone at the foot of an eroded bank. Preserve a level building pad."""
    def edge(a):
        x,y=cos(a),sin(a)
        return (math.copysign(abs(x)**power,x)*(1-triangle*(y+.1)),
                ry*math.copysign(abs(y)**power,y))
    rings=[]
    for j in range(72):
        x,y=edge(j*pi/36)
        r=.989-.026*rnd(j,seed)+.009*sin(7*j)
        b=.915+.010*sin(j*.96)
        m1=b+(r-b)*(.41+.52*rnd(j,seed+1))
        rings.append([(x*r,y*r,-.004),(x*m1,y*m1,.022+.039*rnd(j,seed+2)),
                      (x*b,y*b,.094),(0,0,.094)])
    for j,b in enumerate(rings):
        a=rings[j-1]
        for i in range(2):
            clay='tan' if (i and j%5) or j%7==0 else side
            m.face([a[i],b[i],b[i+1]],clay,k=.43)
            m.face([a[i],b[i+1],a[i+1]],clay,k=.43)
        m.face([a[2],b[2],b[3]],'tan',k=.49)
    for j in range(120):
        a=rnd(j//4,seed+17)*2*pi+.15*rnd(j,seed+4)
        x,y=edge(a)
        if abs(x)<.15 and y<0:
            continue
        r=.948+.047*rnd(j,seed+7)
        w=.009+.029*rnd(j,seed+9)**2
        with m.at(x*r,y*r,-.004,a+.68*rnd(j,seed)):
            m.prism([(-w,-w*.54),(w*.6,-w*.83),(w,.33*w),(.16*w,w*.7),(-w,.44*w)],
                    0,(.995-r)*1.05+w*(.59+rnd(j,seed+50)),('crag',side,'tan','rubble')[j%4],
                    k=.26,taper=.64)


def _terrace_roof(m,w,d,h,seed,light):
    """Vary access hatches and small shaded roof landings without hiding the parapet."""
    sign=1 if seed%2 else -1
    x=sign*w*.146
    y=d*.146 if seed%3 else -.09*d
    if seed%5!=4:
        w1,d1=w*.29,d*.24
        m.box(x,y,h-.001,w1,d1,.013,'wood',k=.12)
        m.box(x,y,h+.012,w1*.79,d1*.75,.004,_SHADOW)
        if seed%3:
            m.box(x+.22*w1,y+.10*d1,h+.016,.7*w1,d1,.009,'wood',k=.094,turn=.12*sign)
    if seed%3==2:
        m.box(-x,-d*.146,h-.002,w*.29,d*.26,.012,'soil','goldthatch',k=.07,turn=-.063)
    if seed%4 in (0,3):
        m.box(-x,d*.21,h-.001,w*.24,d*.185,.038,'mudred',light,k=.17,taper=.94)
    # A short projecting spout to catch the low light.
    m.box(-sign*w*.235,-d*.50,h+.004,.018,.078,.013,'wood',k=.095)


def _home(m,x,y,z,w,d,h,angle=0,tall=False,seed=8):
    """Two steps of earth above a battered stone plinth."""
    with m.at(x,y,z,angle):
        pl=h*.21
        m.box(0,0,0,w*1.08,d*1.08,pl,'rubble',k=.49,taper=.94)
        low,high=(h-pl)*.54,(h-pl)*.46
        for level,sz in enumerate((low,high)):
            bottom=pl+level*low
            a,b=w*(1-.13*level),d*(1-.13*level)
            with m.at(0,0,bottom):
                _skin(m,a,b,sz,'yemAdobe' if tall else 'brickred',
                      [(sz*.34,sz*.35,4 if tall else 3,.031 if tall else .021)],top='mud',
                      finish=seed*2+level)
                _roof(m,a*.96,b*.96,sz,_CREAM,t=.021 if tall else .015,h=.022 if tall else .014)
                if not level:
                    m.box(0,0,sz,a*.91,b*.91,.006,'mudred')
        _door(m,0,-d*.53,0,w*.21,pl+.014,'#956544',True)
        _terrace_roof(m,w*.835,d*.835,h,seed,_CREAM)
        if tall:
            # A stone surround for the upper house, with a strip of shade under each sill.
            for j in (-1,1):
                m.box(j*.055,-d*.54,.023,.020,.037,pl-.012,'yemSandstone',k=.21)
            m.box(0,-d*.54,pl+.011,.144,.047,.024,'yemCoping',k=.25,bev=.004)
            for z,a,b in ((pl+low*.12,w,d),(pl+low+high*.10,w*.87,d*.87)):
                m.box(0,0,z,1.041*a,1.041*b,.018,'yemSandstone','yemCoping',k=.24,bev=.003)
            for i in range(5):
                m.box(0,-d*.51-.024*i,0,w*.45,.025,.067-.012*i,'stone',k=.36)


def _circuit(m,points,z,h,t,mat,top,flare=.015,lip=.021):
    """Open, counterclockwise loop of connected stone faces. One run of coping follows the curve."""
    def offset(i,s,k):
        x,y=points[i]
        dx,dy=points[min(i+1,len(points)-1)]
        ax,ay=points[max(i-1,0)]
        l=math.hypot(dx-ax,dy-ay)
        return (x+(dy-ay)*s/l,y-(dx-ax)*s/l,z+k)
    sections=[]
    for i in range(len(points)):
        sections.append([offset(i,s,k) for s,k in
                         [(t/2+flare,0),(t/2,h-lip),(t/2,h),(-t/2,h),(-t/2,h-lip),(-t/2-flare,0)]])
    for a,b in zip(sections,sections[1:]):
        for j in range(5):
            m.face([a[j],b[j],b[j+1],a[j+1]],mat if j in (0,4) else top,k=.48)
    m.face(sections[0],mat)
    m.face(sections[-1][::-1],mat)


def _marib_courses(m,path):
    """Independent facing stones bedded into the sloping core, using its own normals."""
    def edge(i):
        x,y=path[i]
        a,b=path[max(0,i-1)]
        c,d=path[min(i+1,len(path)-1)]
        length=math.hypot(c-a,d-b)
        return x,y,(d-b)/length,(a-c)/length
    stone=('#CF9E63','#D5A768','#BF8A50','#D0A062','#BB8C59','#C69554')
    for i in range(len(path)-1):
        a,b=edge(i),edge(i+1)
        def pos(t,z,extra):
            x,y,dx,dy=[p+(q-p)*t for p,q in zip(a,b)]
            off=.045+.029*max(0,1-z/.299)+extra
            return x+dx*off,y+dy*off,.086+z
        for j in range(5):
            n=2+int((j+i)%3==1)
            cuts=[0]+[(k+.5*(rnd(k+i,j)-.5))/n for k in range(1,n)]+[1]
            for k,(left,right) in enumerate(zip(cuts,cuts[1:])):
                key=100*i+10*j+k
                lo=j*.07475+.002
                hi=lo+.070-.004*rnd(key,43)
                outward=.004+.008*rnd(key,31)
                if j==4:
                    lo=.301
                    hi=.327+.007*rnd(key,47)
                    outward=.009+.008*rnd(key,32)
                q=[(left+.009,lo),(right-.011,lo),(right-.016,hi),(left+.015,hi)]
                face=[pos(t,z,outward) for t,z in q]
                back=[pos(t,z,-.089 if j==4 else -.005) for t,z in q]
                mat='yemCoping' if j==4 else stone[int(rnd(key,57)*len(stone))]
                m.face(face,mat,k=.49)
                for h in (1,2,3):
                    v=(h+1)%4
                    m.face([face[v],face[h],back[h],back[v]],mat,k=.46)
                if j==4:
                    m.face(back[::-1],mat,k=.42)


def marib():
    """Marib. The entry, the stair and the tall stepped roof lie on a single sightline."""
    m=Model('marib')
    _city_base(m,.84,7,'redcrag',.76,.105)
    # The central terrace stands higher than the walk behind the gate.
    m.prism([(-.65,-.36),(.61,-.36),(.67,.04),(.43,.39),(0,.61),(-.54,.31)],
            .093,.091,'rubble','tan',k=.45,taper=.95)
    m.box(0,.103,.18,.57,.54,.034,'stone','mud',k=.36,bev=.008)
    _home(m,0,.114,.214,.44,.40,.722,tall=True)
    for i,(x,y,w,d,h,r) in enumerate([
        (-.255,-.406,.259,.221,.359,.025),(.236,-.407,.22,.226,.318,-.066),
        (-.574,-.196,.26,.225,.394,.15),(.575,-.182,.244,.237,.358,-.113),
        (-.509,.103,.27,.236,.445,.052),(.484,.14,.237,.247,.43,-.121),
        (-.282,.362,.225,.191,.423,.077),(.115,.447,.258,.181,.44,-.052)]):
        _home(m,x,y,.092 if i<4 else .159,w,d,h,r,seed=i)
    p=[(.13,-.621),(.415,-.595),(.617,-.515),(.77,-.353),(.821,-.143),
       (.806,.062),(.723,.237),(.529,.422),(.294,.601),(.15,.665),(0,.69)]
    loop=p+[(-x,y) for x,y in p[-2::-1]]
    _circuit(m,loop,.086,.324,.090,'yemMarib','yemCoping',.029,.025)
    _marib_courses(m,loop)
    for s in (-1,1):
        m.box(.23*s,-.633,.089,.249,.278,.369,'yemMarib',k=.53,taper=.776)
        with m.at(.23*s,-.633,0):
            _roof(m,.198,.218,.458,'yemCoping',t=.027,h=.023)
            for j in range(6):
                f=1-.224*j/6
                m.box(0,0,.090+.0615*j,.249*f+.009,.278*f+.007,.059,
                      'yemMarib' if j<5 else 'yemCoping',k=.49,bev=.004,taper=1-.036/f)
            for u in (-.046,.046):
                m.box(u,-.118,.351,.019,.012,.031,'#583724')
            m.box(0,-.123,.385,.163,.018,.014,'yemCoping',k=.31)
        m.box(.119*s,-.645,.095,.041,.128,.236,'brickpale',k=.40)
    m.box(0,-.64,.331,.291,.129,.076,'brickpale',k=.5,bev=.007)
    m.box(0,-.636,.407,.292,.14,.021,_CREAM)
    m.box(0,-.395,.095,.175,.524,.012,'yemPaver',k=.43)
    m.box(0,-.615,.104,.19,.106,.050,'yemSandstone',k=.48,bev=.004)
    for i in range(3):
        m.box(0,-.543+i*.031,.105,.182,.031,.036-.012*i,'yemPaver',k=.39,bev=.003)
    for i in range(5):
        m.box(0,-.688-.039*i,.001,.213+i*.009,.039,.142-.012*i,'yemPaver',k=.381,bev=.004)
        m.box(0,-.142-.021*i,.107,.162,.022,.106-.019*i,'stone',k=.34)
    m.box(0,-.885,.001,.261,.045,.062,'yemPaver',k=.38,bev=.004)
    m.box(0,-.930,.001,.271,.045,.031,'yemPaver',k=.38,bev=.004)
    for i,(x,y,h) in enumerate([(-.702,-.543,.402),(-.606,-.651,.350),(-.465,-.699,.293)]):
        m.palm(x,y,.068,h,4+i,n=14)
        m.bush(x,y,.081,.068,'leafdark',i,sq=.47,seg=7)
    return m,1536


def shibam():
    """Shibam. Five adjoining houses behind four, across a single shaded lane."""
    m=Model('shibam')
    _city_base(m,.68,12,'crag',.54)
    houses=[(-.753,.156,.302,.39,1.074),(-.438,.181,.34,.377,1.403),
            (-.082,.14,.377,.382,1.65),(.245,.206,.286,.335,1.23),(.553,.182,.355,.364,1.484),
            (-.172,-.182,.263,.281,.902),(.251,-.143,.279,.316,1.174),
            (.569,-.204,.333,.352,.74),(.824,.098,.253,.321,1.14)]
    for i,(x,y,w,d,h) in enumerate(houses):
        with m.at(x,y,.089,(rnd(i,3)-.5)*.08):
            m.box(0,0,0,w*1.02,d*1.02,.098,'rubble',k=.38,taper=.972)
            cap=h-.096-(.17+.02*(i%3))
            n=max(2,round((cap-.12)/.208))
            rows=[(.138+(cap-.15)*(j+.16)/n,.034 if j==0 else .067+.016*rnd(j,i),
                   2 if j==0 else (4 if i==2 else 3),.024 if j==0 else .034) for j in range(n)]
            rows.append((cap+.049,.069,3,.033))
            with m.at(0,0,.096):
                _skin(m,w,d,h-.096,['#B6744A','mudred','#AF6943'][i%3],rows,.871,
                      (cap,_LIME),top='yemPaver' if i%3==2 else 'mud',finish=i)
                shoulder=1-.129*(cap-.003)/(h-.096)
                m.box(0,0,cap-.012,w*shoulder+.012,d*shoulder+.012,.013,
                      'yemShell',k=.24,taper=.978)
            _roof(m,w*.871,d*.871,h,_LIME,t=.022,h=.036,corners=True)
            _terrace_roof(m,w*.871,d*.871,h,i,_LIME)
            _door(m,0,-d/2,0,.067,.144,'yemSandstone' if i%2 else 'wood',closed=(i%3==0))
            if i>=5:
                for k in (0,1):
                    m.box(0,-d*.5-.016-.021*k,0,.097+.011*k,.022,.025-.011*k,'yemPaver',k=.18)
    _circuit(m,[(-.81,.029),(-.771,-.404),(-.665,-.5),(-.48,-.545),(-.043,-.512),(.005,-.489),(.005,-.361)],
             .092,.141,.049,'mudred','mud',.009,.013)
    _circuit(m,[(.139,-.343),(.139,-.489),(.567,-.505),(.787,-.451),(.88,-.348),(.88,.108)],
             .091,.149,.049,'mudred','mud',.009,.014)
    m.box(.071,-.159,.092,.095,.62,.005,'soil')
    for j in range(13):
        m.box(.071,-.548+.051*j,.095,.111+.011*rnd(j,66),.048,.006+.002*rnd(j,61),
              'yemPaver',k=.25,turn=.052*(rnd(j,41)-.5))
    for x in (-.714,-.362,-.182,.23,.45,.656):
        # Small patches of weathered, lighter plaster at the court footing.
        y=-.487 if x>0 else -.505
        m.box(x,y,.091,.077,.079,.048+.04*rnd(x,18),'yemOcher','yemSandstone',k=.28,taper=.86)
    for i,(x,y,h) in enumerate([(-.648,-.244,.452),(-.515,-.14,.585),(-.386,-.332,.425),(-.581,-.381,.367)]):
        m.palm(x,y,.092,h,i+14,n=11)
    return m,1536


def surfaces(out):
    """Map-specific colourways of the kit's masonry and plaster."""
    import textures
    palette = {
        'yemAdobe': lambda: textures.brick(512,'#B46A44','#9E5734',5,10,.17,23),
        'yemMarib': lambda: textures.ashlar(512,'#C79658','#88623B',9,.25,51),
        'yemBurnt': lambda: textures.brick(512,'#A85239','#653826',7,17,.3,73),
        'yemBasalt': lambda: textures.ashlar(512,'#65564B','#3A312C',8,.44,36),
        'yemPier': lambda: textures.plaster(512,'#F1D8A3',25,.22,110),
        'yemSandstone': lambda: textures.ashlar(512,'#D6B581','#906541',7,.23,34),
        'yemOcher': lambda: textures.ashlar(512,'#BE8952','#6D4F37',10,.28,59),
        'yemShell': lambda: textures.plaster(512,'#F2E1BF',68,.22,370),
        'yemPaver': lambda: textures.ashlar(512,'#C8AB85','#8C7255',6,.28,47),
        'yemCoping': lambda: textures.ashlar(512,'#ECCD99','#B28A61',5,.15,55),
    }
    for key,make in palette.items():
        file=os.path.join(out,key+'.png')
        if not os.path.isfile(file):
            make().save(file)


def barran():
    """Six equal uprights, unconnected above the open spaces. Background masonry only."""
    m=Model('barran')
    _ground(m,.47,.04,3,'tan','redcrag',.485,stones=26)
    for i in range(3):
        # Stagger the joins between the three long runs of stone.
        n=9+i%2
        for j in range(n):
            x=(j+.5-n/2)*1.6/n
            m.box(x,.034*i-.084,.04+i*.06,1.6/n-.0006,.60-i*.068,.06,
                  ['#C89B65','yemSandstone','#D2A775'][(i+j)%3],k=.53,bev=.004)
    for j in range(6):
        x=(j-2.5)*.26
        outline=[(-.05,-.052),(.05,-.052),(.055,-.047),(.055,.047),
                 (.05,.052),(-.05,.052),(-.055,.047),(-.055,-.047)]
        with m.at(x,.014,.22):
            m.prism(outline,0,.655,'yemPier',k=.31)
            m.prism(outline,.655,.005,'yemPier',_LIME,taper=.925)
    return m,1024


def awam():
    """A broad clearing framed by an oval and a projecting northern apron. Background only."""
    m=Model('awam')
    _ground(m,.78,.032,2,'redcrag','soil',.94,stones=32)
    half_arc=pi-math.asin(.35/.88)
    ring=[]
    for j in range(57):
        a=-pi/2+half_arc*(j/28-1)
        ring.append((.88*cos(a),.531*sin(a)-.085))
    _circuit(m,ring,.032,.211,.079,'yemSandstone','yemCoping',.006,.041)
    m.box(0,.531,.031,.84,.329,.052,'yemPaver',k=.46,bev=.006)
    for sign in (-1,1):
        m.box(sign*.388,.554,.081,.064,.301,.118,'yemSandstone','yemCoping',k=.41,bev=.005)
    for j in range(8):
        x=(j-3.5)*.088
        m.box(x,.431,.082,.052,.052,.193,'#D6B581',k=.3)
        m.box(x,.431,.275,.059,.059,.019,'yemPier',k=.24,bev=.002)
    return m,1024


def sirwah():
    """A west-facing opening, with the closed curve to the east. Background masonry only."""
    m=Model('sirwah')
    _ground(m,1,.056,6,'redcrag','soil',.675,stones=27)
    points=[(-.712,-.524),(.255,-.524)]
    for j in range(1,29):
        a=pi*(j/28-.5)
        points.append((.255+.524*cos(a),.524*sin(a)))
    points.append((-.712,.524))
    _circuit(m,points,.055,.126,.158,'yemOcher','yemSandstone',.046,.024)
    _circuit(m,points,.181,.399,.148,'yemCoping','yemPier',.004,.037)
    for j,(x,y,r) in enumerate([(-.37,-.735,.082),(-.193,-.754,.16),(.011,-.687,.104)]):
        m.bush(x,y,.053,r,'crag' if j!=1 else 'redcrag',j,sq=.72,seg=7)
    return m,1024


def baraqish():
    """A broken semi-oval with twelve buttresses and the entrance on the west."""
    m=Model('baraqish')
    _ground(m,.889,.08,35,'tan','redcrag',.89,stones=45)
    points=[]
    for j in range(34):
        a=pi+(j/33)*(2*pi-.532)+.266
        points.append((max(-.739,.79*cos(a)),.652*sin(a)))
    _circuit(m,points,.079,.451,.105,'yemOcher','yemSandstone',.023,.035)
    for j in range(12):
        x,y=points[3*j]
        angle=pi if j in (0,11) else math.atan2(y/.652**2,x/.79**2)
        with m.at(x*1.044,y*1.044,.072,angle):
            m.box(0,0,0,.24,.208,.536,'yemOcher',k=.524,taper=.808)
            m.box(0,0,.536,.203,.177,.031,'yemOcher','yemSandstone',k=.41,bev=.006)
    m.box(-.743,0,.371,.146,.317,.154,'yemOcher','yemSandstone',k=.56,bev=.005)
    for i,(x,y,w,d,h,r) in enumerate([
        (-.353,.275,.242,.2,.211,.16),(.032,.333,.422,.2,.256,-.035),
        (.453,.061,.231,.244,.271,.204),(-.38,-.087,.306,.21,.257,-.061),
        (.023,-.041,.212,.173,.202,.019),(.029,-.351,.402,.219,.243,.107)]):
        with m.at(x,y,.079,r):
            m.box(0,0,0,w,d,h,'mud',k=.36,taper=.948)
            _roof(m,w*.948,d*.948,h,'mud',t=.014,h=.017)
            _door(m,w*.12,-d/2,.002,.052,.101,'mudred')
            if w>.25:
                m.box(-w*.251,-d*.49,.083,.024,.021,.038,_SHADOW)
    for i,(x,y) in enumerate([(-.785,.416),(-.731,.527)]):
        m.palm(x,y,.023,.361-i*.052,i+2)
    return m,1024


def _pot(m,x,y,z,r,h,clay,grain=None):
    # A rolled lip and a separate dark inside.
    prof=[(.57,0),(.86,.18),(1,.5),(.93,.72),(.59,.87),
          (.58,.92),(.655,.94),(.645,1),(.44,1),(.46,.89)]
    m.lathe(x,y,z,[(a*r,b*h) for a,b in prof],12,clay,k=.12)
    m.lathe(x,y,z,[(.47*r,.887*h),(0,.896*h)],12,grain or _SHADOW)


def _zig(m,width,depth,z,s):
    """Raked white plaster edging, turned around both corners."""
    for i in range(4):
        w,d=(width,depth) if i%2==0 else (depth,width)
        n=round(w/.076)
        with m.at(0,0,z,i*pi/2):
            y=-d/2-.002
            for j in range(n*2):
                l=-w/2+w*j/(n*2)
                r=l+w/(n*2)
                a,b=(.005,.042) if j%2==0 else (.042,.005)
                m.face([(l,y,a*s),(r,y,b*s),(r,y,(b+.017)*s),(l,y,(a+.017)*s)],'#FFF0CF')
            m.box(0,y,0,w,.009,.011,'#FFF0CF')


def _double(m,w,h):
    """A double window with grilles behind deep plaster arches."""
    cream='#FFF0CF'
    with m.at(0,0,0,0,w/.34):
        spring=h*.34/w-.085
        for s in (-1,1):
            with m.at(s*.082,0):
                rr=.081
                arc=[(rr*cos(i*pi/12),spring+rr*sin(i*pi/12)) for i in range(13)]
                m.slab([(-rr,0),(rr,0)]+arc,[],.009,_SHADOW,k=.1)
                for n in range(5):
                    x=(n-2)*.023
                    hgt=(.06**2-x*x)**.5
                    m.box(x,-.004,spring,.006,.009,hgt,'wood',k=.15)
                m.box(0,-.006,spring+.023,.11,.011,.006,'wood',k=.12)
                m.box(0,-.01,.005,.117,.027,spring-.008,'wood',k=.14)
                m.box(0,-.025,.003,.009,.006,spring,'#523223')
                m.box(0,-.024,spring*.43,.12,.006,.009,'#523223')
                for side in (-1,1):
                    m.box(side*.071,-.016,0,.022,.035,spring,cream)
                strip=arc+[(x*.72,spring+(z-spring)*.72) for x,z in arc[::-1]]
                with m.at(0,-.036,0):
                    m.slab(strip,[],.034,cream)
                m.box(0,-.019,spring-.013,.166,.039,.012,cream)
        m.box(0,-.019,0,.359,.041,.011,cream)


def sanaa():
    """Three staggered red facades. Four pairs of white arches, with the centre raised."""
    m=Model('sanaa')
    _ground(m,.57,.052,63,'yemPaver','crag',.515,stones=19)
    for i,(x,y,w,d,h,levels) in enumerate([
        (-.56,.094,.52,.60,.62,1),(0,.052,.60,.68,1.06,2),(.541,.1,.48,.56,.40,1)]):
        with m.at(x,y,.049):
            m.box(0,0,0,w+.002,d+.01,.399,'yemBasalt',k=.512)
            m.box(0,0,.399,w,d,h,'yemBurnt',top='mud',k=.468)
            _roof(m,w,d,h+.399,'yemShell',t=.029,h=.033,corners=True)
            for j in range(levels+1):
                z=.402+(h-.069)*j/levels
                _zig(m,w,d,z,.83 if i==2 else 1)
                if j<levels:
                    with m.at(0,-d/2-.01,z+.076):
                        _double(m,w*.635,min(.3,h/levels-.165))
            # A lintel and deep jambs around the recessed door.
            with m.at(0,-d/2-.006,.003):
                m.box(0,-.009,0,.22,.019,.301,_SHADOW)
                for s in (-1,1):
                    m.box(.123*s,-.019,0,.044,.049,.308,'yemBasalt',k=.365)
                m.box(0,-.024,.305,.342,.058,.052,'yemBasalt',k=.393,bev=.006)
                if i==1:
                    for s in (-1,1):
                        m.box(.05*s,-.017,0,.096,.023,.301,'wood',k=.228)
                    for zz in (.109,.226):
                        m.box(0,-.03,zz,.198,.011,.022,'#41281A')
                        for n in range(6):
                            m.box((n-2.5)*.032,-.037,zz+.007,.009,.005,.009,'#B8844C')
                    for j in range(3):
                        m.box(0,-.047-j*.042,0,.307,.044,.081-.024*j,'yemPaver',k=.344)
                else:
                    m.box(0,-.026,0,.241,.07,.018,'yemPaver',k=.33)
    _pot(m,.352,-.334,.05,.071,.157,'#A56141')
    return m,1024


def shabwa():
    """A north gate below a timbered red tower and three low rooms across its court."""
    m=Model('shabwa')
    _ground(m,1,.05,17,'tan','redcrag',.435)
    # The entrance faces north. Its two flanking walls turn down to the rooms.
    m.box(0,-.702,.049,1.48,.082,.202,'yemSandstone',k=.433)
    for s in (-1,1):
        m.box(.703*s,-.033,.049,.081,1.272,.208,'yemSandstone',k=.438)
        m.box(.491*s,.593,.049,.405,.083,.189,'yemSandstone',k=.431)
        for y in (-.70,.577):
            m.box(.70*s,y,.05,.103,.119,.244,'yemOcher','yemSandstone',k=.46,bev=.009)
    for i in (-1,0,1):
        with m.at(.371*i,-.475,.049,pi):
            m.box(0,0,0,.363,.338,.278,'mud',k=.457)
            m.box(0,0,.272,.368,.343,.019,'wood','mudpale',k=.195)
            _roof(m,.368,.343,.291,'yemSandstone',t=.019,h=.019)
            _door(m,0,-.169,0,.125,.154,'mudred')
            for j in range(5):
                m.box((j-2)*.067,-.178,.253,.016,.042,.019,'wood',k=.092)
    with m.at(-.106,.332,.049,pi):
        # Separate cheeks and a bridge course preserve the gateway through the base.
        for j in range(5):
            w=.73-j*.036
            d=.684-j*.032
            for s in (-1,1):
                m.box(s*(w+.226)/4,0,j*.081,(w-.226)/2,d,.081,'yemSandstone',k=.551,bev=.004)
        m.box(0,0,.359,.239,.556,.046,'yemSandstone',k=.533)
        m.box(0,0,0,.228,.672,.094,'yemPaver',k=.44)
        for s in (-1,1):
            with m.at(0,s*.33,0):
                for k in (-1,1):
                    m.box(.142*k,0,.085,.061,.095,.286,'yemSandstone',k=.426)
                m.box(0,0,.369,.355,.099,.061,'yemSandstone',k=.467,bev=.005)
                for j in range(5):
                    m.box(0,s*(.045+j*.044),0,.312,.044,.095-.018*j,'yemPaver',k=.391)
        for j in (0,1):
            with m.at(0,0,.405+j*.379):
                _skin(m,.556,.514,.375,'#AC4E32',[(.106,.115,3,.053)],shrink=1)
                m.box(0,0,.352,.63,.594,.046,'wood',k=.263,bev=.003)
                for k in range(4):
                    with m.at(0,0,0,k*pi/2):
                        edge=.297 if k%2==0 else .315
                        for i in range(5):
                            m.box((i-2)*.127,-edge-.016,.345,.032,.093,.037,'wood',k=.134,bev=.004)
        for x in (-.264,.264):
            for y in (-.242,.242):
                m.box(x,y,.397,.054,.054,.754,'wood',k=.293)
        m.box(0,0,1.185,.639,.601,.046,'yemCoping','mudpale',k=.371,bev=.007)
        _roof(m,.639,.601,1.231,'yemCoping',t=.037,h=.03)
    with m.at(.469,-.093,.05,lean=-.26):
        m.palm(0,0,0,.482,8,n=13)
    return m,1024


def timna():
    """Two cloth roofs flank a blank, recessed market stone."""
    m=Model('timna')
    _ground(m,.60,.051,18,'yemPaver','tan',.492,stones=21)
    m.box(0,.394,.048,1.747,.117,.391,'yemSandstone',k=.551,bev=.009)
    m.box(0,.394,.439,1.749,.121,.022,'yemCoping',k=.362,bev=.004)
    for sign in (-1,1):
        m.box(.816*sign,.244,.049,.115,.27,.356,'yemSandstone',k=.55,bev=.007)
    with m.at(0,-.054,.05):
        m.box(0,0,0,.527,.281,.132,'yemSandstone','yemCoping',k=.528,bev=.011)
        m.box(0,0,.132,.429,.161,.801,'#E7C18A',k=.34,bev=.012)
        for sign in (-1,1):
            # Narrow raised rails surround a plain face. No lettering or glyphs.
            m.box(.188*sign,-.085,.143,.044,.023,.758,'yemPier',k=.342,bev=.005)
            m.box(.153*sign,-.084,.168,.009,.016,.707,'#A97749')
        for h in (.147,.863):
            m.box(0,-.087,h,.332,.024,.039,'yemPier',k=.27,bev=.004)
    for side in (-1,1):
        with m.at(.568*side,-.063*side,.051,side*.065):
            for x in (-.206,.206):
                for y in (-.157,.157):
                    m.box(x,y,0,.034,.034,.399+y*.32,'wood',k=.206,bev=.004)
            for y in (-.157,.157):
                m.box(0,y,.371+y*.32,.471,.033,.036,'wood',k=.16)
            def cloth(u,v):
                return ((u-.5)*.495,(v-.5)*.395,.339+.126*v-.022*sin(u*pi)+.005*cos(u*10*pi))
            # Sew the top and the shaded underside together at both ends.
            for i in range(20):
                a,b=i/20,(i+1)/20
                q=[cloth(a,0),cloth(b,0),cloth(b,1),cloth(a,1)]
                p=[(x,y,z-.019) for x,y,z in q]
                c='#A13C31' if i%5 not in (0,4) else '#B24936'
                m.face(q,c)
                m.face(p[::-1],'#813025')
                for j in (0,2):
                    m.face([p[j],p[j+1],q[j+1],q[j]],'#A13C31')
                if i==0:
                    m.face([p[3],p[0],q[0],q[3]],'#A13C31')
                if i==19:
                    m.face([p[1],p[2],q[2],q[1]],'#A13C31')
            for i in range(5):
                x=(i-2)*.099
                z=cloth((i+.5)/5,0)[2]
                m.box(x,-.196,z-.049,.098,.016,.043,'#A13C31',k=.121,taper=1.014)
                m.box(x,-.204,z-.045,.094,.005,.008,'#D09A60')
            m.box(0,-.062,0,.352,.181,.061,'wood',k=.23,bev=.006)
            for i in range(3):
                _pot(m,(i-1)*.115,-.067+.021*(i%2),.06,.055,.096+.042*(i%2),
                     ['#BC8450','#A3653F','#CA9650'][i],['#F0B948','#DDD297','#7D3926'][i])
    return m,1024


def zabid():
    """Five pale courtyard houses, a screen between the courts and a single arched gate."""
    m=Model('zabid')
    _ground(m,.91,.041,28,'tan','soil',.947,stones=28)
    angles=[2*pi*(j/52-.5)-pi/2+.219*(1-2*j/52) for j in range(53)]
    # Leave the gap on the south face, framing the deep wooden doorway.
    loop=[(.869*cos(a+pi),.774*sin(a+pi)) for a in angles]
    _circuit(m,loop,.037,.072,.062,'brick','brick',.008,.013)
    _circuit(m,loop,.109,.227,.063,'yemShell','#FFEAC6',.005,.012)
    with m.at(0,-.832,.041):
        edge=[(-.201,0),(.201,0),(.201,.313),(.165,.313),(.143,.377),(-.144,.377),(-.165,.313),(-.201,.313)]
        m.slab(edge,[arch(.212,.237,.338,n=7,base=.003)],.139,'yemShell',back='wood',k=.331)
        for s in (-1,1):
            m.box(.131*s,.038,0,.034,.101,.264,'yemShell',k=.26)
        m.box(0,.069,.376,.292,.141,.012,'#F5E6CC',bev=.005)
    for i,(x,y,h,a) in enumerate([
            (-.466,-.278,.498,-.15),(.468,-.268,.476,.116),
            (-.52,.183,.505,.303),(-.098,.473,.605,-.052),(.481,.26,.478,-.316)]):
        with m.at(x,y,.039,a):
            m.box(0,0,0,.383,.363,.084,'brick',k=.441)
            with m.at(0,0,.084):
                _skin(m,.382,.361,h-.084,'yemShell',[(h-.308,.12,2,.062)],1,top='mudpale')
            _door(m,0,-.183,0,.097,.162,'yemShell',True)
            _roof(m,.382,.361,h,'yemShell',t=.027,h=.032)
            m.box(0,-.183,h-.267,.345,.008,.024,'brick',k=.19)
            for sign in (-1,1):
                with m.at(sign*.0745,-.185,h-.178):
                    m.slab(arch(.08,.012,.061,n=4),[],.007,'brick',k=.175)
    m.box(-.064,-.109,.039,.49,.052,.212,'yemShell',k=.31)
    m.box(.289,-.109,.042,.05,.052,.207,'yemShell',k=.34)
    m.box(.218,-.109,.223,.117,.052,.028,'yemShell',k=.247)
    for j,(x,y,h) in enumerate([(.213,.267,.776),(.183,.065,.662)]):
        m.palm(x,y,.04,h,j+2,n=12)
    return m,1024
