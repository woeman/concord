# The heads, from a man's skull in MakeHuman's own space `s`, then made plaster. Run by twins.py.
from person import Person
from body import man
FACE={1:{'nose/nose-scale-depth-decr':.4,'cheek/*-cheek-volume-decr':.7,'cheek/*-cheek-bones-incr':.6,'head/head-oval':.7},2:{'nose/nose-scale-horiz-decr':.3,'cheek/*-cheek-volume-incr':.3,'head/head-oval':.6},3:{'cheek/*-cheek-bones-incr':.6,'cheek/*-cheek-volume-decr':.6,'head/head-oval':.6,'nose/nose-scale-vert-incr':.3,'nose/nose-scale-depth-incr':.3,'eyebrows/eyebrows-trans-forward':.6}}[STAR]
Q=Person(man({1:.42,2:.32,3:.46}[STAR],.5,(.4,.3,.3),FACE,{}));S0=Q.S;tri=lambda q:np.array([(f[0],f[i],f[i+1]) for f in q for i in range(1,len(f)-1)])
SF=tri([[c[0] for c in q] for q in Q.F['body']]);X=S0[SF];SF=SF[(np.abs(X[:,:,0]).max(1)<.17)&(X[:,:,1].min(1)>.56)];EF=np.vstack([tri([[c[0] for c in q] for q in Q.F[f'helper-{s}-eye']]) for s in 'lr']);sk=flesh(S0,np.vstack([SF,EF]),None,n=200000,soft={1:.0042,2:.0042,3:.0020}[STAR])
EC=S0[np.unique(EF)];EC=EC[EC[:,0]>0];ec=(EC.min(0)+EC.max(0))/2;TOP=S0[np.unique(SF)][:,1].max();KX={1:1.24,2:1.22,3:1.15}[STAR];ab=lambda s:np.c_[np.abs(s[:,0]),s[:,1:]]
def almond(x,y,w,h):r=(w*w+h*h)/(2*h);return np.maximum(np.hypot(x,y+r-h),np.hypot(x,y-r+h))-r
EX,EY,EW,EH={1:(.0375,ec[1]+.001,.0210,.0190),2:(.0385,ec[1]+.001,.0238,.0192),3:(ec[0]+.0015,ec[1]+.001,.0180,.0082)}[STAR]
def zf(x,y,z0=.02,z1=.2):      # where the face lies at (x, y)
    z=np.linspace(z1,z0,400);d=sk(np.c_[np.full(400,x),np.full(400,y),z]);i=np.argmax(d<0);return z[i]
EZ=np.mean([zf(EX+a,EY+b) for a,b in (((.018,0),(-.016,0),(0,.020),(0,-.018)) if STAR<3 else ((.017,0),(-.014,0),(0,.012),(0,-.012)))])
KY=np.linspace(.82,.93,13);KR=np.r_[np.array([0,3,-2,1,5,2,6,1,4,-2,2,-3,0])*.0010];split=lambda y:.030+np.interp(y,KY,KR)
def headsdf(s):
    q=ab(s);d=sk(s);d=np.maximum(d,.585-s[:,1]);y=s[:,1];d=np.maximum(d,(q[:,0]-np.interp(y,[.58,.63,.66,.70,.74],[.074,.060,.057,.062,.2]))*.8);d=np.maximum(d,(.030-s[:,2]-np.interp(y,[.58,.63,.66,.72,.76],[.072,.058,.053,.058,.2]))*.8);d=np.maximum(d,(np.hypot(s[:,0],(s[:,2]-.030)*.92)-np.interp(y,[.58,.635,.660,.68],[.074,.060,.064,.25]))*.8)      # the neck alone, none of his shoulders
    if 1:
        d=join(d,ell(q,[EX,EY,EZ-.010],[EW+.004,EH+.004,.0165 if STAR<3 else .0135]),.0035)      # the socket filled, and a great flat eye laid in it
        r=np.abs(almond(q[:,0]-EX,q[:,1]-EY,EW,EH));d=d-.0024*np.exp(-(r/.0026)**2)*(q[:,2]>.05)
        b=np.abs(q[:,1]-(EY+EH+.0110-(q[:,0]-EX)**2*15));d=d-.0022*np.exp(-(b/.0040)**2)*smf(q[:,0],.010,.018)*smf(.066-q[:,0],0,.012)*(q[:,2]>.03)
    d=join(d,ell(q,[0,.7208,.1455],[.0185,.0060,.0080]),.0025);d=cut(d,np.maximum(np.abs(s[:,1]-.7208-.02*q[:,0])-.0007,.145-s[:,2]),.0010)      # lips just touching, one line between them
    if STAR==1:d=cut(d,ell(q,[0,.7560,.1700],[.024,.030,.0265]),.004);d=cut(d,np.maximum(np.maximum((q[:,0]-.0012-.36*np.clip(.7775-y,0,1))*.93,.7440+.35*(.0085-q[:,0]).clip(0)-y),np.maximum(.127-s[:,2],s[:,1]-.779)),.0014);d=cut(d,np.maximum(np.abs(s[:,0]-split(s[:,1]))-.0022*smf(s[:,1],.832,.870),.832-s[:,1])+0*d,.0015)
    return d
HV,HF=carve(headsdf,(-.135,.575,-.115),(.135,.93,.20),.0026,A.get('hfaces',{1:15000,2:13500,3:8200}[STAR]));HN=facing(headsdf,HV,.0014);now(f'head {len(HF)}')
k0=HD[main]['h']/.227;big=V3(k0*KX,k0,k0*.98);jw=lambda y:1-{1:.12,2:.10,3:.04}[STAR]*smf(.760-y,0,.065)
def headlook(p,n):
    s=p/big+[0,.66,.045];s[:,0]/=jw(s[:,1]);q=ab(s);x,y,z=q.T;c,h=plaster(p+7.,n);fr=smf(z,.03,.06);X=x*KX;rx=X-EX*KX;ry=y-EY;j=.0008*N2(p,24)
    def lay(m,col,k=1.):nonlocal c;m=np.clip(m*k,0,1)[:,None];c=c*(1-m)+np.array(col)/255.*m
    e=None
    if STAR<3:
        face=smf(fr*smf(y,.655,.685)*smf(.0815-x,-.004,.012),0,1);c=c*(1-.55*face[:,None])+np.array((222,206,176) if STAR==2 else (208,188,156))/255.*(1+.03*N1(p,16))[:,None]*.55*face[:,None]      # faces are smoothed and whitened
        a=almond(rx,ry,EW*KX,EH)+j*.6;w=.0046 if STAR==2 else .0024;ink=(26,20,16) if STAR==2 else (66,44,30);lay(smf(-a,-.0007,.0007)*fr,(232,222,198) if STAR==2 else (228,214,186));r=np.hypot(rx,ry+.0002)
        lay(np.exp(-((a+.0035)/.0035)**2)*(a<0)*fr,(120,92,66),.45);lay(smf(w*.62-np.abs(a-w*.25),-.0006,.0006)*fr,ink,.96 if STAR==2 else .85)
        if STAR==2:
            lay(smf(.0135-r,-.0006,.0006)*fr*(a<0),(58,38,26));lay(smf(.0085-r,-.0006,.0006)*fr*(a<0),(14,10,8));lay(smf(.0022-np.hypot(rx+.003,ry-.0035),-.0005,.0005)*fr,(225,215,195),.7)
            br=EY+EH+.0128-(X-EX*KX+.002)**2*13.;lay(smf(.0030*smf(X,.010,.024)*smf(.092-X,0,.03)+.0006-np.abs(y-br+j),-.0006,.0007)*smf(X,.011,.015)*smf(.086-X,0,.005)*fr,ink,.94)
            hl=.8635-.55*np.maximum(x-.045,0)-3.*np.maximum(x-.062,0)+.0016*N2(p,18)+.0014*N3(p,60);ear=smf(.014-np.hypot((y-.775)*.45,z-.045),0,.004)*(x>.066);bk=np.where(z<.045,.735+.06*smf(z,.0,.045),hl);hair=smf(y-np.where(z<.05,np.maximum(bk,np.where(z>.02,.80,0)),hl),-.0012,.0012)*(1-ear);t=.5+.5*N1(p*[1,.4,1],60);lay(hair,(126,96,64),.90);lay(hair*smf(N3(p*[1,.5,1],85)+.8*N2(p,150),.2,1.2),(84,64,46),.45);lay(hair*smf(N2(p,7)+.5*N3(p,20),.5,1.0),(66,50,38),.75);h=h+hair*(.0022+.0010*(t-.5))
        else:lay(np.exp(-((r-.0080)/.0016)**2)*fr,(120,80,50),.80);lay(smf(.0046-r,-.0008,.0008)*fr,(58,34,22),.95);lay(np.exp(-((y-(EY+EH+.0095-(X-EX*KX+.004)**2*9))/.0034)**2)*smf(X,.012,.020)*smf(.080-X,0,.010)*fr,(120,90,62),.55)
        lay(np.exp(-((y-.7225)/.0062)**2)*smf(.021-x,0,.009)*(z>.12),(166,112,84) if STAR==2 else (160,132,104),.75);lay(np.exp(-((y-.7208-.02*x)/.0012)**2)*smf(.0215-x,0,.004)*(z>.12),(60,36,26),.90)
        if STAR==2:lay(np.exp(-(((x-.0085)/.0045)**2+((y-.7440)/.0028)**2))*(z>.13),(60,38,26),.6);lay(np.exp(-((x-.0125)/.004)**2)*smf(y,.748,.756)*smf(.778-y,0,.02)*(z>.125),(120,86,60),.4)
        else:
            d=1+np.maximum((x-.0012-.36*np.clip(.7775-y,0,1))*.93,.7440+.35*(.0085-x).clip(0)-y)/.006+np.clip(y-.779,0,1)*900;lay(smf(1.05-d,0,.25)*smf(.150-z,-.002,.006)*(z>.10),(44,28,20),.92);lay(np.exp(-np.maximum(d-1,0)*4)*(z>.115)*(y<.79),(140,104,72),.5)
            f=np.abs(s[:,0]-split(s[:,1]));lay(np.exp(-(f/.0016)**2)*smf(y,.832,.842),(26,16,10),.95);g=np.abs(s[:,1]-.872-.8*(s[:,0]-.031));lay(np.exp(-(g/.0009)**2)*smf(.013-np.abs(s[:,0]-.040),0,.006)*fr,(40,26,18),.8)
    else:
        c=c*.45+np.array((206,180,138))/255.*(1+.05*N1(p,12)+.03*N2(p,40))[:,None]*.55;al=almond(rx,ry,EW*KX,EH)+j*.4;g=smf(-al,-.0004,.0010)*fr;lay(smf(.0016-np.abs(al-.0010),-.0006,.0006)*fr,(70,42,22),.85);r=np.hypot((x-ec[0]),(y-ec[1]));lay(np.exp(-((y-(ec[1]+.0195-(x-ec[0]+.003)**2*10))/.0036)**2)*smf(x,.010,.016)*smf(.052-x,0,.008)*fr,(64,40,22),.85)
        lay(np.exp(-((r-.0135)/.0045)**2)*fr*(1-g),(96,62,34),.45);lay(np.exp(-((y-.7225)/.0060)**2)*smf(.022-x,0,.009)*(z>.12),(150,104,70),.5);lay(np.exp(-((y-.7208-.02*x)/.0012)**2)*smf(.0220-x,0,.004)*(z>.12),(54,32,20),.85);lay(np.exp(-(((x-.0085)/.0045)**2+((y-.7440)/.0028)**2))*(z>.13),(60,38,24),.6)
        lay(g,(226,140,44));halo=np.exp(-np.maximum(r-.010,0)/.0085)*fr*(1-g);e=np.clip(V3(1.,.56,.12)*(g*(1-.35*np.exp(-((r-.0052)/.0012)**2)))[:,None]+V3(1.,.50,.10)*(.30*halo)[:,None],0,1)
    low=smf(.665-y,0,.05);c=c*(1-.18*low)[:,None];return np.clip(c*{1:1.20,2:1.10,3:1.03}[STAR],0,1),h*.55,e
def faced(V):s=V/big+[0,.66,.045];return V*(.60+.55*smf(s[:,2],.03,.09)*smf(s[:,1],.66,.70))[:,None]
HX=(HV*np.c_[jw(HV[:,1]),HV[:,1]*0+1,HV[:,1]*0+1]-[0,.66,.045])*big;HM_=n_(HN/big);m,i,uv=coat(FG,'head',HX,HF,np.zeros((len(HX),1)),HM_,headlook,RES,*{1:(640,640),2:(768,640),3:(896,640)}[STAR],rough=.80 if STAR<3 else .52,cav=40,q=86,boost=faced,es=512)
if STAR==3:FG.tex['head']['glow']=[1.9,1.9,1.9]
for n,j in zip(HB,order):
    d=HD[j];k=d['h']/.227/k0;o=at(d['neck']);cy=xy((0,(d['top']+d['chin'])/2))[1];y0=cy-(( (TOP+.675)/2-.66)*k0*k);r=np.random.default_rng(j+2);sx=1+.03*r.normal()*(STAR==3)
    V=HX[m]*[k*sx,k,k]+[o[0],y0,.035 if STAR<3 else .05];W=np.zeros((len(V),len(P.B)));up=n.replace('head','neck') if n!='head' else 'neck_01';t=smf(HV[m][:,1],.625,.672);b=smf(HV[m][:,1],.585,.63);W[:,BI[n]]=t;W[:,BI[up]]=(1-t)*b;W[:,BI['spine_03']]=(1-t)*(1-b)
    FG.put('hide|head',V,i,uv,W,np.array(d['tint'],float),HM_[m])
