# A viper's head and hide for any snake that needs them: carved once, painted once, set down as many times as there are snakes.
#   V=Viper(FG,(5200,2100),colour)       colour(p, n, d) lays the paint: p the point, n its facing, d a dict of what the painter knows (below); None leaves it near white, to be tinted
#   V.place(at, R, size, 'headbone', 'jawbone', tint, eye=(..))      at: the head's joint; R: which way it faces
# Its shape is Illuyanka's, slimmer (squash). First used, in another form, by incense.py; written out for timna.py, litan.py and belserpent.py.
from laid import *
from gear import tube
class Viper:
    def __init__(s,FG,faces=(5200,2100),colour=None,squash=(.86,.90,1.02),name='head',mat='hide|head',n=768,size=512,rough=(.30,.30),cell=(.036,.040),seed=4,grid=.0095,seam=1.,carve=None,label='',pack=.024):      # carve(skull, under): shapes the bare head further, under a label of its own
        s.FG=FG;s.mat=mat;s.SQ=A_(squash);src=open(os.path.join(HERE,'illuyanka.py')).read();ns=dict(np=np,smooth=smooth,ell=ell,join=join,cut=cut,path=path,f4=f4,STAR=1);exec(src[src.index('def fold(p)'):src.index("_c=f'/tmp/")],ns);s.lip=ns['lip'];sk=ns['skull'];skull=lambda p:join(sk(p),ell(p,(0,.088,.185),(.075,.058,.120)),.035)      # Illuyanka has a pit between the brows; here it is filled
        s.lip=ns['lip'];under=ns['under']
        if carve:skull,under=carve(skull,under)
        key=f'/tmp/viper-{label}-{faces[0]}-{faces[1]}-{grid}.pkl';import pickle
        if os.path.exists(key):hv,hf,jv,jf=pickle.load(open(key,'rb'))
        else:hv,hf=mesh(skull,(-.36,-.30,-.42),(.36,.30,.74),grid,faces[0]);jv,jf=mesh(under,(-.30,-.36,-.26),(.30,-.02,.68),grid,faces[1]);pickle.dump((hv,hf,jv,jf),open(key,'wb'))
        s.pack=pack;s.paint(hv,hf,jv,jf,colour,name,n,size,rough,cell,seed,seam,carve);s.bosses={}
    def paint(s,hv,hf,jv,jf,colour,name,n,size,rough,cell,seed,seam=1.,carve=None):
        N1,N2=Noise(5+seed),Noise(13+seed);lip=s.lip;Vs=np.vstack([hv,jv]);Fs=np.vstack([hf,jf+len(hv)]);Nn=np.vstack([normals(hv,hf),normals(jv,jf)]);m,i,uv=unwrap(Vs,Fs,n);isj=(np.arange(len(Vs))>=len(hv))*1.;Q,ok=spread(raster(uv,i,np.c_[Vs[m],Nn[m],isj[m]],n));p=Q[...,:3].reshape(-1,3);nr=n_(Q[...,3:6].reshape(-1,3));jw=Q[...,6].ravel()>.5;ax=np.abs(p[:,0]);z=p[:,2];y=p[:,1];lp=lip(ax,z)
        c_=np.stack([0*z,np.full_like(z,-.105),np.clip(z,-.05,.50)],1);inn=((nr*(c_-p)).sum(1)>.015)&(np.where(jw,y>-.19,y<(.06 if not carve else .0)))&(ax<np.interp(z,[-.1,.3,.55,.62],[.115,.108,.080,.02]))&(z<.60)&(jw|(nr[:,1]<.25)|(z<.06));inn=nd.gaussian_filter(inn.reshape(n,n).astype('f4'),1.).ravel();A=[];r=np.random.default_rng(seed)
        for V_,F_,jj in ((hv,hf,0),(jv,jf,1)):
            q=scatter(V_,F_,np.ones(len(V_)),s.pack,5+jj)[0];q=q[~((abs(q[:,1]-lip(abs(q[:,0]),q[:,2]))<.056)&(q[:,2]>-.14))];gap=cell[0]+cell[1]*smooth(q[:,1],.02,.14)*smooth(q[:,2],-.22,.05)+.66*s.pack*jj;T=cKDTree(q);dead=np.zeros(len(q),bool)
            for k in range(len(q)):
                if not dead[k]:A.append(np.r_[q[k],jj]);l=T.query_ball_point(q[k],gap[k]);dead[l]=True
            t=cKDTree(V_)
            for sg in (1,-1):
                for zz in np.linspace(-.12,.61,11):g=A_([sg*np.interp(zz,[-.14,0,.2,.45,.6,.64],[.29,.28,.215,.165,.135,.09]),lip(.15,zz)+(.028 if not jj else -.030),zz]);A.append(np.r_[V_[t.query(g)[1]],jj])
        A=A_(A);id_,e,_=plates(np.c_[p,jw*.35],A*[1,1,1,.35],None,.13);rr=r.normal(size=(len(A),4))[id_];h=.013*seam*e+.0012*rr[:,3]+.0008*N2(p,28);h=h*(1-inn);belly=1-smooth(y+.02*rr[:,0],-.05,.09);mouth=np.clip((1-smooth(np.abs(y-lp),.03,.075))*(z>-.20)*.7+smooth(-y,.15,.24)*jw,0,1)
        stripe=np.exp(-((y-np.interp(z,[-.35,-.05,.24,.45],[.03,.045,.075,.05]))/.034)**2)*smooth(ax,.09,.14)*smooth(-z,-.44,-.30);d=dict(edge=e,rand=rr,belly=belly,mouth=mouth,stripe=stripe,jaw=jw,ax=ax,n1=N1,n2=N2);gl=None
        if colour:
            c=colour(p,nr,d)
            if isinstance(c,tuple):c,gl=c
        else:
            t=(1-belly)[:,None];c=A_([.46,.44,.41])*(1-t)+A_([.80,.77,.72])*t;t=mouth[:,None];c=c*(1-t)+A_([1.,.95,.86])*t
        c=c*(1.04-(.62-.62*e**.8)*seam)[:,None]*(1+.09*rr[:,2]+.07*N1(p,5))[:,None];mo=d.get('inside',A_([.95,.42,.36]));c=c*(1-inn[:,None])+mo*(.5+.5*smooth(z,-.05,.35))[:,None]*inn[:,None]
        X=Q[...,:3]*.45;f=s.FG.tag+'-'+name;save(np.clip(c,0,1).reshape(n,n,3),f+'-c.png');save(height_normal(h.reshape(n,n)*.45,X,1.15),f+'-n.png');save(np.stack([np.ones(n*n),np.clip(rough[0]+rough[1]*(1-e)-.10*inn,.12,.9),1-inn],-1).reshape(n,n,3),f+'-s.png');t=dict(c=f+'-c.png',n=f+'-n.png',s=f+'-s.png',rough=1,metal=0,size=size,bumps=size,shine=256,q=90)
        if gl is not None:gl=gl*(1-inn[:,None])+d.get('throat',A_([0,0,0]))*inn[:,None]*smooth(-z,-.60,-.05)[:,None];save(np.clip(gl,0,1).reshape(n,n,3),f+'-e.png');t['e']=f+'-e.png'
        s.FG.tex[name]=t;s.V,s.F,s.U,s.N,s.J=Vs[m],i,uv,Nn[m],isj[m]>.5
    def place(s,O,R,hs,hb,jb,tint=(np.ones(3),np.ones(3)),eye=(.94,.63,.16),fangs=(.84,.75,.55),tongue=(.47,.12,.13),slit=(.035,.024,.02),fine=220,big=1.,open_=None):
        FG=s.FG;SQ=s.SQ;O=A_(O,float);X=lambda p:O+(np.asarray(p,float)*SQ*hs)@R.T;s.X=X;bk,be=map(np.asarray,tint);t=np.clip(smooth(-s.V[:,1],.0,.14)+s.J*.5,0,1)[:,None];W=np.where(s.J[:,None],FG.bone(jb,1),FG.bone(hb,1));FG.put(s.mat,X(s.V),s.F,s.U,W,np.clip(bk*(1-t)+be*t,0,1.4),n_((s.N/SQ)@R.T))
        if fine not in s.bosses:s.bosses[fine]=boss(1.,fine,1.)
        bb,bq=s.bosses[fine];eye=A_(eye)
        for m in (1,-1):
            c=X([m*.146,.066,.238]);r=.060*hs*big;z=n_(R@A_([m*.72,.10,.60]));xx=n_(np.cross(R@UP,z));yy=np.cross(z,xx);q=bb;u,v,w=q@xx,q@yy,q@z;t=np.hypot(u,v);g=np.where((w<.60)[:,None],eye*.12,np.where((t>.72)[:,None],eye*.45,eye));FG.put('silk|eye',bb*r+c,bq,None,hb,g,q)
            k=7;g=np.linspace(-.62,.62,k);P_=np.vstack([(xx*(e*.20*np.sqrt(max(0,1-(h/.625)**2)))+yy*h+z*np.sqrt(max(0,1-h*h-(e*.2)**2)))*r*1.015+c for h in g for e in (-1,0,1)]).reshape(-1,3);f=A_([t for i in range(k-1) for j in (0,1) for t in ((i*3+j,i*3+j+1,i*3+j+3),(i*3+j+1,i*3+j+4,i*3+j+3))]);FG.put('silk|bone',P_,f,None,hb,A_(slit),n_(P_-c))
            for a_,b_,rr,bn in (([m*.108,-.070,.505],[m*.110,-.165,.490],.021,hb),([m*.070,-.130,.520],[m*.072,-.070,.530],.015,jb)):P_,f,uu,nn=tube(bez([X(a_),X((A_(a_)+b_)/2+[0,0,.02]),X(b_)],5),hs*rr*A_([1.,.95,.75,.45,.05]),6);FG.put('silk|bone',P_,f,None,bn,A_(fangs),nn)
        if tongue is not None:
            q=bez([X([0,-.120,.42]),X([0,-.115,.66]),X([0,-.15,.80])],7);P_,f,uu,nn=tube(q,hs*np.linspace(.030,.018,7),6,None,.45,u0=R@A_([1.,0,0]));FG.put('silk|bone',P_,f,None,jb,A_(tongue),nn)
            for m in (1,-1):P_,f,uu,nn=tube(bez([X([0,-.147,.79]),X([m*.02,-.16,.86]),X([m*.085,-.15,.97])],5),hs*np.linspace(.017,.004,5),5);FG.put('silk|bone',P_,f,None,jb,A_(tongue)*.8,nn)
