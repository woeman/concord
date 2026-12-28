# The laughing face of the Grinning Mask, in MakeHuman's own space `s` (eyes at y .7925, chin .675): a man's skull pulled into a grin by MakeHuman's
# expression controls, then the mouth cut open, two rows of teeth set in it, and every fold laid on by hand. Traced from the painting. Run by grinmask.py.
from person import Person
from body import man
smf=smooth;ab=lambda s:np.c_[np.abs(s[:,0]),s[:,1:]];XP='expression/units/caucasian/'
def line2(x,y,P,W=None):      # distance in the picture's plane to a line of points, and how thick it is there
    d=np.full(len(x),9.);w=np.ones(len(x));P=np.asarray(P,float);W=np.ones(len(P)) if W is None else np.asarray(W,float)
    for a,b,u,v in zip(P[:-1],P[1:],W[:-1],W[1:]):
        e=b-a;t=np.clip(((x-a[0])*e[0]+(y-a[1])*e[1])/(e@e),0,1);q=np.hypot(x-a[0]-t*e[0],y-a[1]-t*e[1]);m=q<d;d[m]=q[m];w[m]=(u+(v-u)*t)[m]
    return d,w
def soft(P,n=24):return curve(P,n)
class Grin:
    """star 1, 2 or 3; .sdf(s) the solid, .look(s, n) its paint, .jaw(s) how much goes with the jaw"""
    def __init__(g,star,small=False):
        g.star=star;g.small=small;g.cracks=[];g.nz=Noise(300+star);f=star==3 and not small;g.f=f
        X={f'{XP}mouth-corner-puller':.9,f'{XP}mouth-retraction':.7,f'{XP}mouth-upward-retraction':.5,f'{XP}nose-left-dilatation':.8,f'{XP}nose-right-dilatation':.8}
        FC={'nose/nose-volume-incr':.45,'nose/nose-flaring-incr':.5,'nose/nose-scale-depth-incr':.25,'cheek/*-cheek-bones-incr':.6,'cheek/*-cheek-volume-incr':.3,'chin/chin-prominent-incr':.5,'nose/nose-trans-up':.55,'nose/nose-scale-vert-decr':.25,'head/head-oval':.5,'forehead/forehead-trans-backward':-.0}
        if f:FC.update({'nose/nose-hump-incr':.5,'nose/nose-scale-horiz-incr':.5,'chin/chin-width-incr':.5,'head/head-age-incr':.6})
        Q=Person(man({1:.42,2:.5,3:.6}[star],.4,(.6,.3,.1),FC,X));S=Q.S;tri=lambda q:np.array([(c[0],c[i],c[i+1]) for c in q for i in range(1,len(c)-1)]);SF=tri([[c[0] for c in q] for q in Q.F['body']]);x=S[SF];SF=SF[(np.abs(x[:,:,0]).max(1)<.17)&(x[:,:,1].min(1)>.60)];g.EF=EF=np.vstack([tri([[c[0] for c in q] for q in Q.F[f'helper-{k}-eye']]) for k in 'lr'])
        e=S[np.unique(EF)];e=e[e[:,0]>0];g.ec=(e.min(0)+e.max(0))/2;g.dy=g.ec[1]-.7925;g.sk=flesh(S-[0,g.dy,0],np.vstack([SF,EF]),None,n=160000,soft=.0045)
        g.EX,g.EY=.0320,.7920;g.EW,g.UP,g.DN=(.0160,.0088,.0008) if not f else (.0165,.0078,.0026)
        # the open mouth: half its width, where its two lips run
        g.MW=.0425 if not f else .0440;g.cy=.7490 if not f else .7530
        g.lt=lambda x:np.interp(x,[0,.012,.025,.036,g.MW],[.7345,.7360,.7402,.7452,g.cy] if not f else [.7400,.7415,.7450,.7490,g.cy]);g.lb=lambda x:np.interp(x,[0,.010,.020,.030,.038,g.MW],[.7090,.7100,.7145,.7235,.7350,g.cy-.003] if not f else [.6990,.7003,.7055,.7155,.7310,g.cy-.003])
        t=np.linspace(0,1,13);g.up=np.c_[t*g.MW,nd.gaussian_filter1d(g.lt(t*g.MW),.8)];g.lo=np.c_[t*g.MW,nd.gaussian_filter1d(g.lb(t*g.MW),.8)]
        g.W=np.array([[.6735,-.004],[.6770,.012],[.6846,.0255],[.7057,.0435],[.7316,.0570],[.7540,.0640],[.7785,.0665],[.793,.0655],[.822,.0628],[.840,.0575],[.8547,.0470],[.8630,.0330],[.8680,.0180],[.8710,-.004]]).T if star==1 or small else np.array([[.6735,-.004],[.6770,.012],[.6846,.0260],[.7057,.0440],[.7316,.0580],[.7600,.0660],[.7900,.0670],[.8200,.0650],[.8400,.0595],[.8600,.0470],[.8720,.0320],[.8790,.0170],[.8825,-.004]]).T
        if f:g.W[1]*=1.12
        t=np.linspace(0,1,120);y=np.interp(t,np.linspace(0,1,g.W.shape[1]),g.W[0]);g.W=np.array([y,nd.gaussian_filter1d(np.interp(y,*g.W),2.5)])
        g.zb,g.zd={1:(.105,.100),2:(.105,.105),3:(.075,.055)}[star] if not small else (.105,.075)
        g.mid=(lambda x:.7215+.0085*(x/.04)**2) if not f else None
        # how far forward the face stands at any place, smoothed: teeth, lips and eyes are set by it
        X,Y=np.meshgrid(np.linspace(-.09,.09,73),np.linspace(.62,.92,121),indexing='ij');Z=np.full(X.shape,-.05);z=np.linspace(-.05,.2,126)
        d=g.sk(np.stack(np.broadcast_arrays(X[...,None],Y[...,None],z),-1).reshape(-1,3)).reshape(*X.shape,-1);i=(d<0)[...,::-1].argmax(-1);ok=(d<0).any(-1);Z[ok]=z[::-1][i[ok]];g.Z=nd.gaussian_filter(Z,(2.5,2.5));g.ax=(X[:,0],Y[0])
    def zf(g,x,y):x,y=np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float));r=nd.map_coordinates(g.Z,[(np.atleast_1d(x)+.09)/.0025,(np.atleast_1d(y)-.62)/.0025],order=1,mode='nearest');return r if x.ndim else float(r[0])
    def eye(g,x,y):      # a laughing eye: the lower lid pushed up flat, the upper one an arch
        u=(x-g.EX)/g.EW;y=y-g.EY-.10*(x-g.EX);k=np.clip(1-u*u,0,1)**.8;t=g.UP*k-y;b=y+g.DN*k-.0016*u*u;return -np.minimum(np.minimum(t,b),(1-np.abs(u))*g.EW*.7)
    def mouth(g,x,y):      # under zero inside the open mouth
        return -np.minimum(np.minimum(np.interp(x,*g.up.T)-y,y-np.interp(x,*g.lo.T)),(g.MW-x)*.8)
    def lift(g,x,y,fr):      # every fold of the grin, in metres outward
        G=lambda P,w,W=None:(lambda d,k:np.exp(-(d/(w*k))**2)*k)(*line2(x,y,P,W));f=g.f;h=0
        br=soft([[.0075,.8005],[.016,.8090],[.034,.8180],[.052,.8090],[.0600,.7950]]) if not f else soft([[.0060,.7985],[.0110,.8060],[.028,.8190],[.046,.8170],[.0600,.8010]])
        h=h+.0038*G(br,.0058,np.interp(np.linspace(0,1,24),[0,.3,.8,1],[1.2,1.15,.9,.6]))-.0020*G(br-[0,.0085],.0042)                        # brows, and the hollow under them
        h=h+.0030*G([[g.EX-.016,g.EY+.003],[g.EX-.007,g.EY+.0115],[g.EX+.004,g.EY+.0125],[g.EX+.015,g.EY+.005]],.0036)              # the upper lid
        h=h+.0026*G([[g.EX-.014,g.EY-.0045],[g.EX,g.EY-.0060],[g.EX+.015,g.EY-.0030]],.0032)-.0022*G([[g.EX-.018,g.EY-.0070],[g.EX-.002,g.EY-.0135],[g.EX+.020,g.EY-.0090]],.0024)      # the pushed up lower one, and its crease
        fo=soft([[.0175,.7560],[.0290,.7590],[.0430,.7600],[.0530,.7520],[.0555,.7370],[.0505,.7190],[.0425,.7040],[.0310,.6930]]);wd=np.interp(np.linspace(0,1,24),[0,.15,.5,.75,1],[.6,1.,1.1,.75,.2])
        h=h-(.0050 if f else .0040)*G(fo,.0044,wd)                                                            # the great fold from the nose round the mouth
        h=h+(.0075 if f else .0060)*np.exp(-(((x-.0430)/.0170)**2+((y-.7720)/.0105)**2))                         # cheeks bunched over it
        h=h+.0042*G(fo+np.c_[np.interp(np.linspace(0,1,24),[0,.35,1],[0.,.008,.010]),np.interp(np.linspace(0,1,24),[0,.35,1],[.007,.002,-.002])],.0060,wd)
        lp=np.vstack([g.up+[0,.0030],[[g.MW+.0040,g.cy]]]);h=h+.0036*G(lp,.0034,np.linspace(1.05,.7,len(lp)));lo=np.vstack([g.lo-[0,.0040],[[g.MW+.0040,g.cy-.003]]]);h=h+.0050*G(lo,.0042,np.linspace(1.15,.6,len(lo)));h=h-.0042*G([[0,g.lo[0,1]-.0140],[.014,g.lo[0,1]-.0125],[.028,g.lo[7,1]-.0125]],.0044,[1,.9,.5])      # lips, and the dip above the chin
        h=h+.0036*np.exp(-((x/.017)**2+((y-.6840)/.0085)**2))
        if f:      # he frowns while he laughs
            for a,b,k in ((.0042,.0120,1.),(.0090,.0200,.7)):h=h-.0034*k*G([[a,.8000],[a+.0010,.8110],[a-.0005,.8210]],.0019)
            h=h+.0050*np.exp(-(((x-.0120)/.0070)**2+((y-.8080)/.0085)**2))
            for i,yy in enumerate((.8360,.8480,.8600)):h=h-.0009*G([[0,yy-.003],[.016,yy],[.034,yy+.0035],[.052,yy-.003]],.0022)
            for k in range(3):h=h-.0016*G([[.0500+.001*k,.7930-.0045*k],[.0610,.7960-.0075*k],[.0690,.7950-.0120*k]],.0016)
            h=h-.0020*G([[.0060,.7900],[.0050,.7830]],.0016)
        else:
            for k in range(2):h=h-.0012*G([[.0500,.7900-.005*k],[.0580,.7915-.008*k],[.0640,.7900-.0110*k]],.0015)
        return h*fr
    def teeth(g,q):      # both rows: each tooth a rounded block on the arch of the jaw. Gives (upper, lower) distances
        x,y,z=q.T;f=g.f;za=g.zf(0,.728)-(.0075 if not f else .0065)-7.5*x*x;w0=.0122 if not f else .0128;u=x/w0*(1+1.6*x/.04*.18);k=np.floor(u+.0);fr=u-k;bow=1-np.abs(2*fr-1)**3.2;d=[]
        for up in (1,0):
            sh=0. if up else .5;v=u+sh if not up else u;ff=v-np.floor(v);bw=1-np.abs(2*ff-1)**3.4;gap=(.5-np.abs(ff-.5))*w0*.8
            if up:lo_=(g.mid(x)+.0006 if not f else g.up[0,1]-.0125+.0060*(x/.04)**2)+.0012*(1-bw);hi_=np.interp(x,*g.up.T)+.0045
            else:hi_=(g.mid(x)-.0006 if not f else g.lo[0,1]+.0105+.0100*(x/.04)**2)-.0010*(1-bw);lo_=np.interp(x,*g.lo.T)-.0045
            m=(lo_+hi_)/2;hh=(hi_-lo_)/2;fc=z-(za+.0028*bw-.0014*np.abs((y-m)/hh)**3-(0 if up else .0014));e=np.maximum(np.maximum(fc,za-.0085-z),np.abs(y-m)-hh);e=np.maximum(e,.0004-gap) if not g.small else e;d.append(np.maximum(e,x-g.MW-.001))
        return d
    def sdf(g,s):
        q=ab(s);x,y,z=q.T;b=np.exp(-((x/.020)**2+((y-.7500)/.015)**2))*smf(z,.128,.142);d=g.sk(s-np.c_[0*x,.0060*b,0*x]);      z0=g.zf(s[:,0],y);fr=smf(z,.045,.085)*np.clip(1-np.maximum(z0-z-.02,0)/.02,0,1);c=np.array([g.EX,g.EY-.001,g.zf(g.EX,g.EY)-.0175]);d=join(d,ell(q,c,[.0200,.0165,.0185]),.006);d=d-g.lift(x,y,fr);k=np.sqrt(np.clip(1-np.clip((g.zb-z)/g.zd,0,1)**2,1e-3,1));w=np.interp(.775+(y-.775)/k,*g.W)*k;d=cut(d,-(x-w)*.8,.006)
        g_=g.gaps(s,d) if g.cracks else None
        if g.star==1 and not g.small:d=np.maximum(np.maximum(d,-(d+.0105)),.052+.006*np.sin(y*70+s[:,0]*30)-z)      # a mask: a shell, open behind
        near=(x<.07)&(y>.68)&(y<.82)&(z>.05)
        if near.any():
            t=q[near];e=d[near];Zm=z0[near];m=g.mouth(t[:,0],t[:,1]);e=cut(e,np.maximum(m,Zm-.0300-t[:,2]),.0016);a,b=g.teeth(t);e=np.minimum(e,np.minimum(a,b))
            if not g.f:za=g.zf(0,.728)-.0135-7.5*t[:,0]**2;e=np.minimum(e,np.maximum(np.maximum(np.maximum(t[:,2]-za,za-.0050-t[:,2]),m-.0020),t[:,0]-g.MW-.004))      # gums: what is behind the teeth is dark
            E=g.eye(t[:,0],t[:,1]);e=cut(e,np.maximum(E,Zm-(.05 if g.star==1 and not g.small else .013)-t[:,2]),.0010)
            if g.star>1 and not g.small:c=np.array([g.EX,g.EY-.0015,g.zf(g.EX,g.EY)-.0175]);e=np.minimum(e,ell(t,c,[.0190,.0170,.0160]))      # the glazed eye behind the lids
            d[near]=e
        if g_ is not None:d=np.maximum(d,g_)
        return d
    def gaps(g,s,d):      # what the cracks take away: over zero inside them
        o=np.full(len(s),-9.)
        for P,w,deep in g.cracks:
            m=s[:,2]>.02;q=s[m];j=.0011*g.nz(q,140.,2);a,k=line2(q[:,0]+j,q[:,1]+j*.7,P,w);v=k-a if deep is None else np.minimum(k-a,d[m]+deep*np.clip(k/.0014,.4,1.6));o[m]=np.maximum(o[m],v)
        return o
    def jaw(g,s):      # the lower lip, the chin and the lower teeth
        x,y=np.abs(s[:,0]),s[:,1];ym=(g.mid(x) if not g.f else np.full(len(x),g.lo[0,1]+.016+.010*0));l=np.where(x<g.MW,smf(ym-y,-.0003,.0003),0);o=smf((g.cy-.006-y)-np.maximum(x-g.MW,0)*1.2,-.006,.018)*smf(.075-x,0,.02);return np.where((x<g.MW-.002)&(y>np.interp(x,*g.lo.T)-.001),l,np.minimum(1,o))*smf(s[:,2],.0,.05)
def relaxed(sdf,v,f,n=2,e=.0007):      # evens out what marching leaves jagged, and keeps it on the surface
    A=rings(v,f)
    for _ in range(n):v=eased(v,f,3,.6,A);v=v-facing(sdf,v,e)*np.clip(sdf(v),-e,e)[:,None]
    return v
def cracked(P,k,w,deep=None):return np.array(P,float),np.asarray(w,float)*k,deep
def traced(cx,cy,sx,sy):return lambda *P:np.array([((a-cx)*sx,.7925-(b-cy)*sy) for a,b in P])      # places in a blown-up piece of the painting to places on the face
if STAR==1:
    pm=traced(565,292,.000311,.000324);CRK=[cracked(pm((708,40),(690,110),(668,170),(665,230),(662,275)),.0013,[2.6,1.9,1.1,.9,1.]),cracked(pm((672,300),(690,325),(712,375),(722,410),(745,470),(800,505)),.0013,[1,.9,1.3,.8,.9,1.2]),cracked(pm((420,30),(444,100),(458,132),(472,150)),.0013,[4.2,2.4,1.1,.5]),cracked(pm((472,150),(470,200),(468,262)),.0007,[.8,.6,.5]),cracked(pm((517,540),(505,570),(485,600),(474,660)),.0012,[.7,1.,1.2,1.9]),cracked(pm((633,518),(650,555),(665,580),(690,625)),.0010,[.7,.9,.9,1.5]),cracked(pm((556,626),(580,634),(585,680)),.0010,[.4,1.2,1.6]),cracked(pm((700,303),(735,298),(790,288)),.0009,[.5,.8,1.4])]
    HAIR=[pm((470,150),(522,166),(552,202)),pm((398,374),(388,392),(382,408)),pm((474,360),(462,370),(456,372)),pm((712,385),(735,398)),pm((620,460),(640,435)),pm((385,335),(376,352)),pm((700,190),(728,186)),pm((560,170),(580,120))];SPL=[]
elif STAR==2:
    pm=traced(606,315,.000312,.000326);CRK=[cracked(pm((370,170),(395,190),(420,215),(436,245)),.0016,[2.,1.4,1.,.4],.006),cracked(pm((470,20),(492,70),(525,100),(556,137)),.0016,[2.,1.5,1.1,.3],.006),cracked(pm((587,178),(570,215),(550,250)),.0013,[.4,1.3,.6],.0045),cracked(pm((513,334),(504,365),(494,398)),.0011,[.5,1.2,.5],.004),cracked(pm((722,343),(735,370),(752,386),(762,412)),.0010,[.6,1.2,1.,.5],.004),cracked(pm((442,363),(418,400),(411,432)),.0009,[.4,1.,.5],.0035),cracked(pm((500,632),(515,612),(535,597)),.0011,[1.2,1.,.4],.004),cracked(pm((703,566),(714,590),(710,612)),.0009,[.4,1.,.5],.0035)]
    HAIR=[pm((530,172),(552,188),(566,196)),pm((560,262),(585,278)),pm((715,236),(728,252)),pm((632,335),(637,372)),pm((640,268),(660,250)),pm((775,405),(790,440))];SPL=[(.0310,.8405,.0180,1),(.0040,.6905,.0125,1)]
else:
    pm=traced(617,440,.000267,.000249);CRK=[cracked(pm((770,250),(760,290),(752,340),(746,398)),.0011,[1.4,1.2,1.,.6],.006),cracked(pm((752,455),(766,470),(776,492),(804,506)),.0009,[.6,1.1,.9,.4],.004),cracked(pm((462,785),(480,802),(503,822),(511,872)),.0010,[.5,1.,1.2,.5],.005),cracked(pm((448,518),(428,535),(418,556)),.0008,[.4,1.,.5],.003)]
    HAIR=[pm((790,560),(815,585)),pm((742,300),(700,330)),pm((560,880),(610,890)),pm((430,600),(415,640))];SPL=[]
def spiral(u,v,r,turns=2.3):      # a coil scratched in wet clay: distance to its line
    q=np.hypot(u,v);a=np.arctan2(v,u)/(2*np.pi);p=r/turns;k=np.round(q/p-a);k=np.clip(k,0,turns-.5);return np.where(q<r*1.12,np.abs(q-(k+a)*p),9.)
import clay as _clay
_unwrap=_clay.unwrap
def laid_front(V,F,ax=(0,.03),wide=.72,mid=1.):
    """a map for a face: all that can be seen from outside lies in one piece, unrolled from ear to ear; the rest (sides of teeth, cracks, the hollow) is
    packed small beside it. Gives an unwrap() for coat()"""
    def go(X,F_,n):
        T=V[F];c=T.mean(1);fnm=n_(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]));z0=ax[1];out=lambda p:n_(np.c_[p[:,0],.45*(p[:,1]-.775),np.maximum(p[:,2]-z0,.02)]);d=out(c);ok=((fnm*d).sum(1)>.12)&((fnm*n_(np.c_[c[:,0],0*c[:,0],np.maximum(c[:,2]-z0,.02)])).sum(1)>.13)&(c[:,2]>z0-.02);tr=bvh(V,F)
        for i in np.nonzero(ok)[0]:
            if tr.ray_cast(tuple(c[i]+d[i]*.0012),tuple(d[i]),.12)[0] is not None:ok[i]=False
        th=np.arctan2(V[:,0],np.maximum(V[:,2]-z0,.004));t=np.abs(th)/1.75;u=np.sign(th)*(t*1.18-.18*t**2.2);ok&=(np.ptp(u[F],axis=1)<.12)&(c[:,2]>z0+.012);y=V[:,1];lo,hi=y.min(),y.max();m=[];I=[];uv=[];o=0
        def add(q,f_,w):nonlocal o;m.append(q);I.append(f_+o);uv.append(w);o+=len(q)
        q=np.unique(F[ok]);k=np.zeros(len(V),int);k[q]=range(len(q));um=np.abs(u[q]).max();add(q,k[F[ok]],np.c_[(u[q]/um*.5+.5)*(wide-.012)+.006,.996-(y[q]-lo)/(hi-lo)*.992])
        r=F[~ok];cr=c[~ok];g=np.where((cr[:,2]<.062),0,np.where((cr[:,1]<.755)&(np.abs(cr[:,0])<.05),1,2));s=1-wide-.01
        for j in range(3):
            f_=r[g==j]
            if len(f_):q=np.unique(f_);k[q]=range(len(q));a,b,w=_unwrap(V[q]*8,k[f_],512);add(q[a],b,np.c_[wide+.005+w[:,0]*s,.004+j*(s+.01)+w[:,1]*s])
        return np.concatenate(m),np.vstack(I),np.vstack(uv)
    return go
