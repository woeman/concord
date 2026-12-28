# The Grinning Mask, of the clay masks laid in Punic graves (San Sperate, Sardinia, 300s BC): python grinmask.py STAR      (KEEP=1 keeps what was carved, KEEP=2 the paint too)
# One star: a cracked mask over a sheet of shroud, with nobody between them. Two: glazed eyes, scars and spirals, a torn shroud and hands of smoke.
# Three: a great laughing face in a crown of small ones, fire behind its teeth, wound up in purple.
import bpy,sys,os,time,pickle;HERE=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[HERE]
from grown import *;from clay import *;import drape as DR
from grown import G_,now,Bones
STAR=int(sys.argv[1]);KEEP=int(os.environ.get('KEEP') or 0);QUICK=os.environ.get('QUICK');PX=1024 if QUICK else 1792
def kept(n,f):
    p=f'/tmp/gm-{n}{STAR}.pkl'
    if KEEP and os.path.exists(p):return pickle.load(open(p,'rb'))
    o=f();pickle.dump(o,open(p,'wb'));return o
exec(open(os.path.join(HERE,'grin_face.py')).read())
NZ=[Noise(400+i) for i in range(6)];V3=lambda *a:np.array(a,float)
FK={1:4.25,2:5.0,3:8.1}[STAR];FC=V3(*{1:(0,1.27,-.30),2:(0,1.71,-.18),3:(0,1.92,-.57)}[STAR]);S0=V3(0,.7925,0)      # how large the face is, and where its eyes stand
fig=lambda s:(np.asarray(s,float)-S0)*FK+FC;still=lambda p:(p-FC)/FK+S0
def clayed(g,V,F,N,cr,hair,spl):      # the paint of any of the faces; s is MakeHuman's own space
    T=cKDTree(V);A_=rings(V,F);b_=eased(V,F,8,A=A_);ev=eased(np.clip(((b_-eased(b_,F,60,A=A_))*N).sum(1)/.0021,-1.6,1.6),F,3,A=A_);CZ=Craze(V,.030,3,.5);f=g.f
    def look(s,n):
        x,y,z=np.abs(s[:,0]),s[:,1],s[:,2];g1,g2,g3,g4=NZ[0](s,70.,3),NZ[1](s,260.,2),NZ[2](s,22.,2),NZ[3](s,9.,2);form=ev[T.query(s,k=3,workers=-1)[1]].mean(1);front=smf(z,.05,.08);Zm=g.zf(s[:,0],y)
        base={1:G_(182,142,112),2:G_(172,132,106),3:G_(180,138,106)}[g.star];c=base*(1+.05*g1+.03*g2+.06*g3)[:,None];h=.00007*g1+.00005*g2+.00010*g3;e=None
        def lay(m,col,k=1.):nonlocal c;m=np.clip(m*k,0,1)[:,None];c=c*(1-m)+np.asarray(col)*m
        lay(smf(g3+.5*g1,.5,1.6),G_(212,180,150),.50);lay(smf(-g3+.6*g4+.4*g1,.7,1.8),G_(140,98,76),.38);lay(smf(g4+.5*g2,.9,1.8),G_(118,84,66),.28)
        c=c*(1+.24*np.clip(form,0,1.3)-.56*np.clip(-form,0,1.25))[:,None]**np.array([.93,1.03,1.10]);lay(smf(form+.25*g1,.35,1.3),G_(216,188,160),.42)      # dust where it stands out
        G=lambda P,w:np.exp(-(line2(x,y,P)[0]/w)**2)*front
        lay(G(soft([[.0100,.7975],[.016,.8045],[.034,.8130],[.052,.8050],[.0590,.7930]]),.0048),G_(112,66,48),.62 if not f else .35)      # brows, dark in the hollow
        lay(G([[.0185,.7540],[.0290,.7580],[.0430,.7590],[.0525,.7510],[.0550,.7370],[.0510,.7190],[.0430,.7040]],.0030),G_(88,46,34),.62)
        E=g.eye(x,y);inm=front*(z>.09);lay(np.exp(-(np.maximum(E,0)/.0026)**2)*(E>-.001)*inm,G_(70,36,28),.62)
        # inside the mouth: dark, but for the teeth
        m=g.mouth(x,y);q=ab(s);a,b=g.teeth(q);tn=smf(.0011-np.minimum(a,b),0,.0008)*(z>.06) if not g.small else smf(-m,-.0002,.0010)*(z>.06);ins=smf(-m,-.0006,.0008)*(z>.05)*(1 if g.small else z<Zm-.0008);bk=smf(np.minimum(a,b),.0004,.0014)*ins*(0 if g.small else 1);lay(bk,G_(22,12,10),.97);lay(np.exp(-(np.abs(m)/.0020)**2)*inm*(1-tn),G_(120,56,44),.55)
        th=np.maximum(tn*ins,0);w0=.0122 if not f else .0128;lay(th,G_(228,208,178) if not f else G_(222,200,168),.92)
        for k_,sh in ((0,0),(1,.5)):
            row=(b<a) if k_ else (a<=b);u=x/w0*(1+1.6*x/.04*.18)+sh;gp=.5-np.abs((u-np.floor(u))-.5);lay(np.exp(-(gp*w0/(.0008 if g.small else .0011))**2)*th*row,G_(84,56,42) if g.small else G_(48,24,18),.80 if g.small else .88)
        if not f:lay(np.exp(-((y-g.mid(x))/.0012)**2)*th,G_(40,20,16),.92)
        lay(np.exp(-(np.abs(m)/.0024)**2)*th,G_(66,34,26),.72)
        lay(np.exp(-(((x-.0100)/.0052)**2+((y-.7505)/.0026)**2))*(z>.10)*(n[:,1]<.1),G_(40,20,16),.9)      # nostrils
        # cracks and hairlines, darker than anything
        d_,_=CZ(s);hl=np.exp(-(d_/(.00022+.00016*smf(g1,0,1)))**2)*smf(NZ[4](s,16.,2)+.4*g1,.6,1.4);lay(hl,G_(70,38,30),.55);h=h-.0004*hl
        for P in hair:a_,_=line2(s[:,0]+.0009*g1,s[:,1]+.0009*g2,P);k=np.exp(-(a_/.00085)**2)*front;lay(k,G_(44,22,18),.9);h=h-.0010*k
        for P,w,deep in cr:
            a_,k_=line2(s[:,0]+.0011*g.nz(s,140.,2),s[:,1]+.0007*g.nz(s,140.,2),P,w);k=smf(k_*1.25-a_,-.0004,.0005)*front;rim=np.exp(-(np.maximum(a_-k_,0)/.0028)**2)*front
            if g.star==2:lay(rim,G_(150,58,42),.55)
            else:lay(rim,G_(120,66,48),.40)
            lay(k,G_(28,14,12),.97)
        for cx,cy,r,_o in spl:
            a_=spiral((s[:,0]-cx),(s[:,1]-cy)*(-1),r);k=np.exp(-(a_/.0010)**2)*front;ed=np.exp(-((a_-.0021)/.0009)**2)*front;lay(k,G_(84,44,34),.80);lay(ed,G_(232,176,140),.42);h=h-.0013*k+.0003*ed
        iE=smf(-E,-.0004,.0008)*inm
        if g.small:lay(iE,G_(20,11,10),.98)
        elif g.star==1:
            inside=smf(-(n[:,2]),.0,.3)*(z>.03);lay(inside,G_(92,58,44),.7)
        elif g.star==2:      # glazed: pale green glass with a light deep in it
            u,v=x-g.EX,y-g.EY;q_=G_(204,208,186)*(1+.05*g1)[:,None];r=np.hypot(u,v-.001);q_=q_*(1-.30*smf(np.abs(u),.006,.015)[:,None]);q_=q_*(1-.25*np.exp(-((r-.0056)/.0012)**2)[:,None]);c=c*(1-iE[:,None])+q_*iE[:,None];lay(np.exp(-(np.abs(E)/.0011)**2)*inm,G_(40,20,16),.85);h=h*(1-iE)
            gl=np.exp(-(r/.0060)**2)*iE;e=np.outer(iE*.20+gl*.55,[.94,1.,.80])
        if f:      # lit from inside
            fl=np.clip(.5+.32*NZ[1](s*[1,.5,1],60.,3)+.25*NZ[2](s*[1,.35,1],110.,2),0,1);hot=np.stack([np.clip(.55+fl*.7,0,1),np.clip(fl*1.15-.12,0,1),np.clip(fl*1.3-.95,0,1)],1);mi=bk*smf(Zm-.012-z,0,.006);r=np.hypot((x-g.EX)/1.5,y-g.EY);ey=np.stack([np.ones(len(x)),.72-.55*smf(r,.002,.0085),.22-.22*smf(r,.0,.005)],1)
            c=c*(1-mi[:,None])+hot*mi[:,None];c=c*(1-iE[:,None])+ey*iE[:,None];near=np.exp(-np.maximum(m,0)/.0050)*(1-mi)*front*smf(.0+Zm-z+.004,0,.003);nr=np.exp(-np.maximum(E,0)/.0040)*(1-iE)*inm;e=hot*mi[:,None]+ey*iE[:,None]+np.outer(near*(.10+.30*th)+nr*.16,[1.,.42,.10]);h=h*(1-iE)*(1-mi)
        return np.clip(c,0,1),h*(FK if not g.small else 2.),None if e is None else np.clip(e,0,1)
    return look
g=Grin(STAR);g.cracks=CRK;ST={1:.00125,2:.00125,3:.00110}[STAR]
def faced():
    import fast_simplification as fs
    v,f=carve(g.sdf,(-.090,.660,-.075),(.090,.892,.195),ST*(1.5 if QUICK else 1),10**8,keep='all');v=relaxed(g.sdf,v,f);v,f=fs.simplify(v.astype(f4),f.astype(np.int32),target_count={1:24000,2:27000,3:30000}[STAR],agg=5);v=v.astype(float);f=f.astype(int);return v,f,facing(g.sdf,v,.0007)
fv,ff,fn=kept('face',faced);now(f'face {len(ff)}')
exec(open(os.path.join(HERE,f'grin_{STAR}.py')).read())
if not QUICK:settle(FG,n=16,far=.20,dark=.36)
FG.out();json.dump(dict(up=P.UP,order=P.B,**globals().get('MORE',{})),open(FG.tag+'-bones.json','w'));now('done')
