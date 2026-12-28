# The masks and horns, in MakeHuman's own head space `s`. Run by ghassul.py.
AB=lambda s:np.c_[np.abs(s[:,0]),s[:,1:]]
def almond(x,y,w,h,k=0.):      # an eye's outline: under zero inside. w half its length, h half its height, k: outer corner up
    y=y-k*x;r=(w*w+h*h)/(2*h);return np.maximum(np.hypot(x,y+r-h),np.hypot(x,y-r+h))-r
if STAR<3:
    EX,EY,EW,EHt={1:(.0315,.8230,.0160,.0062),2:(.0320,.8260,.0175,.0078)}[STAR]
    def mask(s):
        q=AB(s);x,y,z=q.T;o=.0 if STAR==1 else .010
        d=join(ell(q,[0,.845,.034],[.081+o,.119+o,.117+o*.8]),ell(q,[0,.757,.082],[.053+o*.6,.058+o,.066+o]),.030)
        if STAR==2:d=join(d,ell(q,[.056,.790,.108],[.026,.020,.028]),.018)      # cheeks that stand out like a skull's
        d=cut(d,ell(q,[EX+.001,EY-.001,.160+o],[.0255,.0150,.0215]),.014)                       # the hollow each eye sits in
        d=join(d,path(q,[[.010,EY+.019,.149+o],[.030,EY+.0245,.146+o],[.052,EY+.017,.126+o]],[.0050,.0060,.0040]),.010)
        d=join(d,path(q,[[0,EY+.018,.150+o],[0,EY-.006,.158+o],[0,.789,.1700+o]],[.0070,.0068,.0092]),.007);d=join(d,ell(q,[.0085,.7850,.160+o],[.0075,.0065,.0100]),.005)
        d=join(d,ell(q,[0,.7560,.1455+o],[.0200,.0052,.0090]),.004);d=join(d,ell(q,[0,.7470,.1440+o],[.0165,.0058,.0090]),.004);d=cut(d,np.maximum(np.abs(y-.7515-.10*x*x/.02)-(.0009 if STAR==1 else .0036)*np.sqrt(np.clip(1-(x/.0175)**2,0,1)),.135-z),.0014);d=join(d,ell(q,[0,.7130+.008,.1290+o],[.017,.012,.012]),.010)
        d=cut(d,np.maximum(almond(x-EX,y-EY,EW,EHt,.10),.108-z),.0016)      # and the eyes are holes: nobody is seen behind them
        if STAR==2:
            edge=np.interp(y,[.690,.715,.750,.790,.850,.900,.945,.975],[.012,.034,.058,.084,.086,.082,.060,.020]);d=np.maximum(d,(x-edge)*.8);d=np.maximum(d,.022+.25*x-z);d=join(d,path(q,[[.0,.905,.150],[.0,.875,.158]],[.012,.006]),.012)
            for k in range(3):d=d+.0016*np.exp(-((x-.030-.013*k-.22*(EY-y)*(1-.3*k))/.0016)**2)*smooth(EY-.012-y,0,.01)*smooth(y,.735+.012*k,.755+.012*k)
        return d
    BX=[[-.12,.66,-.10],[.12,.99,.20]];EYES=[]
else:
    # a tall shield of a face, wider than his own, its foot hanging in rags; every eye on it is open
    FZ=lambda x,y:.158-6.2*x*x-1.3*np.maximum(y-.90,0)**2*9-.55*np.maximum(.76-y,0)**1.5
    HX,HYm=.0345,.8330;EYES=[(0.,.9080,.0215),(.0370,.9400,.0165),(.0490,.8930,.0170),(.0710,.8640,.0120),(.0720,.8020,.0135),(.0560,.7650,.0150),(.0350,.7180,.0150),(0.,.6880,.0165),(.0640,.7240,.0115)]
    EY3=[(m*x,y,w) for x,y,w in EYES for m in ((1,-1) if x else (1,))]
    def foot(x):return .640+.55*np.abs(x)+.020*np.sin(x*150+1)+.018*np.sin(x*333+.4)+.5*np.maximum(np.abs(x)-.06,0)
    def mask(s):
        q=AB(s);x,y,z=q.T;f=FZ(x,y);wd=np.interp(y,[.60,.70,.76,.84,.90,.95,.975,.990,1.000,1.006,1.02],[.060,.082,.090,.096,.094,.083,.068,.050,.030,.0,-.03]);d=np.maximum((z-f)*.86,(x-wd)*.8);d=np.maximum(d,f-.030-z);d=join(d,np.maximum(ell(q,[0,.872,.045],[.092,.118,.100]),.035-z),.010);d=np.maximum(d,(foot(s[:,0])-y)*.7)
        d=join(d,path(q,[[0,.868,f_(0,.868)],[0,.830,f_(0,.83)+.012],[0,.782,f_(0,.782)+.022]],[.0085,.0095,.0125]),.009);d=join(d,ell(q,[.0115,.7785,f_(0,.778)+.010],[.0095,.0080,.0130]),.005)
        d=join(d,path(q,[[.008,.861,f_(.01,.86)+.004],[.034,.866,f_(.034,.866)+.004],[.060,.852,f_(.06,.852)]],[.0060,.0072,.0045]),.008);d=cut(d,np.maximum(almond(x-HX,y-HYm,.0225,.0100,.06),f-.022-z),.003);d=join(d,np.maximum(np.maximum(np.abs(almond(x-HX,y-HYm,.0225,.0100,.06)-.003)-.0024,np.abs(z-f)-.0050),-1),.003)
        d=cut(d,np.maximum(almond(x,y-.7450,.0270,.0085),f-.020-z),.003);d=join(d,np.maximum(np.abs(almond(x,y-.7450,.0270,.0085)-.0040)-.0040,np.abs(z-f)-.0060),.004)
        for a,b,w in EYES:
            u,v=x-a,y-b;zz=z-FZ(np.full(1,a),np.full(1,b))[0]+6.2*2*a*u;al=almond(u,v,w,w*.52);m=np.abs(u)+np.abs(v)<w*2.6
            if m.any():
                e=np.maximum(al,-zz-.012);t=cut(d[m],e[m],.0012);t=join(t,ell(np.c_[u,v,zz][m],[0,0,-w*.52],[w*.92,w*.70,w*.66]),.0006);t=join(t,np.maximum(np.abs(al[m]-.0016)-.0021,np.abs(zz[m])-.0044),.0018);t=join(t,np.where(v[m]>0,np.maximum(np.abs(al[m]-w*.34)-.0016,np.abs(zz[m])-.0030),9),.003);d[m]=t
        return d
    f_=lambda x,y:float(FZ(np.array(x),np.array(y)));BX=[[-.13,.58,-.08],[.13,1.02,.22]]
def masked():
    st=.0030/HS;v,f=carve(mask,*BX,st,{1:12000,2:14000,3:24000}[STAR]);return v,f,facing(mask,v,.0015)
def horn(C,R,n=70,ring=9,deep=.10):
    C=curve(C,n);t=np.linspace(0,1,n);R=np.interp(t,np.linspace(0,1,len(R)),R);w=(t*ring*(1+.5*t))%1;return C,R*(1-deep*np.exp(-((w-.5)/.16)**2)+deep*.5*np.cos(w*2*np.pi)**2)
def horns():
    o=[]
    for m in (1,-1):
        M=np.array([m,1,1])
        if STAR==2:
            a=np.radians(np.linspace(158,-262,12));r=np.linspace(.070,.026,12);C=np.c_[.150+r*np.cos(a)*1.05,.892+r*np.sin(a),np.linspace(.062,.128,12)];o.append(horn(np.vstack([[.050,.905,.055],C])*M,[.022,.030,.030,.028,.023,.016,.007],96,15));o.append(horn(np.array([[.074,.868,.050],[.120,.862,.055],[.175,.874,.066],[.222,.862,.082],[.246,.826,.094],[.243,.792,.100]])*M,[.016,.020,.018,.013,.004],60,9))
        else:o.append(horn(np.array([[.050,.920,.050],[.100,.935,.052],[.155,.955,.058],[.196,1.010,.066],[.206,1.085,.074],[.186,1.155,.078],[.158,1.215,.078]])*M,[.030,.036,.034,.029,.022,.014,.003],100,17,.08));o.append(horn(np.array([[.070,.880,.045],[.110,.884,.050],[.150,.890,.062],[.180,.876,.076],[.190,.848,.086]])*M,[.018,.021,.018,.012,.003],50,8))
    return o
def masks():
    v,f,n=kept('mask',masked);TM=cKDTree(v);ev=eased(np.clip(((v-eased(v,f,14))*n).sum(1)/.0016,-1.5,1.5),f,1)
    def look(p,nn):
        s=back(p);x,y,z=np.abs(s[:,0]),s[:,1],s[:,2];g1,g2=NZ[0](s,90.,3),NZ[1](s,320.,2);g3=NZ[2](s,26.,2);form=ev[TM.query(s,k=3,workers=-1)[1]].mean(1);ck=np.exp(-(NZ[3](s,38.,3)/.026)**2)*smooth(NZ[4](s,22.),.1,.7);h=(.0005*g1+.0003*g2)*(.4 if STAR==1 else 1.2)
        base={1:G_(204,190,160),2:G_(190,160,114),3:G_(186,152,104)}[STAR];c=base*(1+(.02 if STAR==1 else .05)*g1+.02*g2+.03*g3)[:,None];ck=ck*{1:.35,2:.7,3:1.}[STAR];st=smooth(.7*g3+.5*g1,.5,1.5)[:,None]*{1:.18,2:.45,3:.55}[STAR];c=c*(1-st)+G_(126,84,48)*st;h=h-.0040*ck
        if STAR<3:
            al=almond(x-EX,y-EY,EW,EHt,.10);hole=smooth(-al,-.0012,.0006)*(z>.095)*(nn[:,2]>-.5);c=c*(1-.97*hole)[:,None];rim=np.exp(-(np.maximum(al,0)/.0040)**2)*(1-hole)*(z>.10);c=c*(1-(.25 if STAR==1 else .55)*rim)[:,None];mt=np.exp(-((y-.7515)/(.0016 if STAR==1 else .0034))**2)*smooth(.019-x,0,.003)*(z>.13);c=c*(1-.8*mt)[:,None]
            if STAR==2:      # brown lines drawn down from the eyes, a mark on the brow, dark lips
                ln=0
                for k in range(3):ln=np.maximum(ln,np.exp(-((x-.030-.013*k-.22*(EY-y)*(1-.3*k))/.0021)**2)*smooth(EY-.012-y,0,.01)*smooth(y,.735+.012*k,.755+.012*k)*(z>.05))
                ln=np.maximum(ln,np.exp(-((np.abs(x-.0085-.10*(y-.87)))/.0018)**2)*smooth(y,.866,.872)*smooth(.925-y,0,.006)*(z>.1));ln=np.maximum(ln,np.exp(-((np.abs(y-.888-.5*x))/.0018)**2)*smooth(x,.014,.018)*smooth(.055-x,0,.006)*(z>.08));lp=np.exp(-((y-.7515)/.0075)**4)*smooth(.021-x,0,.003)*(z>.14);ln=np.maximum(ln,.75*lp)*(1-.6*smooth(g1,.6,1.4));c=c*(1-.88*ln[:,None])+G_(70,30,20)*.88*ln[:,None]
        else:
            f=FZ(x,y);on=np.abs(z-f)<.030;dk=np.maximum(smooth(-almond(x-HX,y-HYm,.0225,.0100,.06),-.0008,.0012),smooth(-almond(x,y-.7450,.0270,.0085),-.0008,.0012))*(z<f-.001)*(z>f-.03);c=c*(1-.96*dk)[:,None];al2=np.minimum(almond(x-HX,y-HYm,.0225,.0100,.06),almond(x,y-.7450,.0270,.0085));lip=np.exp(-((al2-.004)/.004)**2)*on*(1-dk);c=c*(1-.55*lip[:,None])+G_(96,44,28)*.55*lip[:,None]
            low=smooth(foot(s[:,0])+.045+.012*g1-y,-.012,.03)[:,None]*.75;c=c*(1-low)+G_(130,70,34)*(1+.15*g1)[:,None]*low
            for a,b,w in EY3:
                u,vv=s[:,0]-a,s[:,1]-b;m=(np.abs(u)<w*1.7)&(np.abs(vv)<w*1.7)&on
                if not m.any():continue
                u,vv=u[m],vv[m];al=almond(u,vv,w,w*.52);i_=smooth(-al,-.0006,.0008)[:,None];r=np.hypot(u,vv);q=G_(206,186,148)*(1-.35*smooth(np.abs(u)/w,.4,1.))[:,None];ir=smooth(w*.50-r,-.0006,.0006)[:,None];q=q*(1-ir)+G_(112,52,22)*(1+.5*np.sin(np.arctan2(vv,u)*17)*.4)[:,None]*ir;pu=smooth(w*.25-r,-.0006,.0006)[:,None];q=q*(1-pu)+G_(12,9,8)*pu;rg=np.exp(-((r-w*.50)/.0011)**2)[:,None];q=q*(1-.75*rg);gl=smooth(w*.11-np.hypot(u+w*.16,vv-w*.18),-.0004,.0006)[:,None];q=q*(1-gl)+G_(236,226,206)*gl;t=c[m]*(1-i_)+q*i_;k=np.exp(-((al-.0014)/.0021)**2)[:,None];t=t*(1-.78*k)+G_(58,24,16)*.78*k;c[m]=t;h[m]*=(1-i_[:,0]);ck[m]*=(1-i_[:,0])
        c=c*(1+.22*np.clip(form,0,1.2)-.50*np.clip(-form,0,1.2))[:,None]**np.array([.9,1.05,1.15])*(1-.75*ck)[:,None];return c,h,None
    V=hd(v);front=lambda X:X+(X-hd([[0,.83,-.1]])*1.)*(.9*smooth(back(X)[:,2],.05,.11))[:,None]
    m,i,uv=coat(FG,'mask',V,f,np.zeros((len(V),1)),n,look,2048,*{1:(512,512),2:(640,512),3:(896,768)}[STAR],rough=.62 if STAR==1 else .74,cav=60,q=84,boost=front);FG.tex['mask']['nq']=78;FG.put('hide|mask',V[m],i,uv,'head',np.ones(3),n[m]);now(f'mask {len(f)}')
    if STAR>1:
        def bone_(r,g):n=256;y=np.mgrid[:n,:n][0]/n;s=nd.gaussian_filter(r.normal(size=(n,n)),(14,1.4),mode='wrap');s/=s.std();return G_(172,134,86)*(1+.13*s+.06*g(3)+.10*g(22))[...,None]*(1-.30*smooth(g(9),.8,1.8))[...,None],1.4*s+.8*g(3)
        tile('g-horn',FG.tex,bone_,256,256,.62,.35);FG.tex['horn']=FG.tex.pop('g-horn')
        for C,R in horns():
            C=hd(C);t=np.linspace(0,1,len(C));sm_=nd.gaussian_filter1d(R,6);tn=lambda v_:np.clip((np.interp(v_,t,R/(sm_+1e-6))-.94)*4.2+.60,.28,1.12)[:,None]*np.interp(v_,[0,.12,.8,1],[.62,.95,1.0,.62])[:,None]*np.array([1.,.97,.92])
            Smith(FG,P.B).tube(C,R*HS,'hide|horn','head',tn,16,uv=(2,5))
        now('horns')
