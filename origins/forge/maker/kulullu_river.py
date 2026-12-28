# How Kulullu's water moves. Run by kulullu_moves.py. At two stars each length of the stream is put where the jar's mouth was when that drop left it;
# at three the river turns round him with a wave running through it, and the fish go with it.
if STAR==2:
    MOU=np.array([0,.172*1.18,0]);FL=[b for b in P.B if b.startswith('fall_')];VEL,GV=.50,9.8;ax0=REST@np.array([0,1.,0]);m0=J['jar']+REST@MOU;tE=(ax0[1]*VEL+np.sqrt((ax0[1]*VEL)**2+2*GV*(m0[1]-.02)))/GV;TF=np.r_[-.13,np.linspace(0,1,len(FL)-1)**.8*tE];tan=lambda a,t:n_(a*VEL+np.array([0,-GV,0])*max(t,0))
    class Pour:
        log=[]
        def place(s,v,G,X):
            for b in FL+['splash']:G[b]=np.eye(3);X[b]=J[b]
            s.log.append(float(v['flow'][0]))
        def trail(s,M_,fr,dt,loop):
            n=len(fr);mo=np.array([X['jar']+G['jar']@MOU for G,X in fr]);ax=np.array([G['jar']@np.array([0,1.,0]) for G,X in fr])
            for i,(G,X) in enumerate(fr):
                gone=(1-s.log[i])*1.6;y=1.;last=None
                for k,b in enumerate(FL):
                    t=TF[k];q=i-.38*max(t,0)/dt;q=q%(n-1) if loop else max(0,q);a=int(q);f=q-a;c=min(n-1,a+1);m=mo[a]*(1-f)+mo[c]*f;d=n_(ax[a]*(1-f)+ax[c]*f);up=max(0,d[1])      # the more the jar is tipped the harder it pours
                    te=(d[1]*VEL+np.sqrt((d[1]*VEL)**2+2*GV*max(.02,m[1]-.02)))/GV;t2=(t if t<0 else t/tE*te)+gone*te;p=m+d*VEL*t2+np.array([0,-GV/2,0])*max(t2,0)**2;now_=mo[i];o=p-now_;p=p if gone<.02 else p;p[1]=max(p[1],-.55 if gone>.02 else -.03);X[b]=p;G[b]=least(tan(ax0,t),tan(d,t2));last=p
                Q=np.array([X[b] for b in FL]);Q0=np.array([J[b] for b in FL]);tq,t0=np.gradient(Q,axis=0),np.gradient(Q0,axis=0)      # each length lies along the stream as it really runs
                for k,b in enumerate(FL):G[b]=least(t0[k],tq[k])
                X['splash']=np.array([last[0],-.30*sm(gone,.35,.9),last[2]]);G['splash']=np.eye(3)
    WATER=Pour()
if STAR==3:
    RC=np.array([0,.70,-.02]);RX,RZ=.74,.62;NR=10;MEET=.95
    base=lambda f:np.array([RX*sin(f),-.27*cos(f-.35)+.05*sin(2*f+1.),RZ*cos(f)]);BR=[f'river_{k+1}' for k in range(NR)];FI=[b for b in P.B if b.startswith('fish_')];LASTB=[b for b in P.B if b.startswith('beard_')][-1]
    class River:
        log=[]
        def at(s,f,v,G,X):      # a place on the ring: turned, lifted, tipped and widened, with a wave going round it
            tr,li,ti,wi=v['ring'];ph=TAU*float(v['phase'][0]);p=base(f)*[1+wi,1,1+wi];p=p+[0,.040*sin(2*f-ph*1.)+.022*sin(3*f-2*ph+1),0];r=1+.030*sin(2*f-ph+2);p=p*[r,1,r];Q=eu((float(ti),float(tr),0))@part(G['hips'],.45);return X['hips']+[0,.0,0]+Q@(p+RC-J['hips']+[0,float(li),0])
        def fr_(s,f,v,G,X):a,b=s.at(f-.05,v,G,X),s.at(f+.05,v,G,X);t=n_(b-a);c=s.at(f,v,G,X);return c,t
        def place(s,v,G,X):
            run=float(v['flow'][0]);ph=float(v['phase'][0])
            def put(b,f,o=0.):c,t=s.fr_(f,v,G,X);t0=n_(base(f0[b]+.05)-base(f0[b]-.05));G[b]=frame(t,[0,1,0])@frame(t0,[0,1,0]).T;X[b]=c-[0,(1-run)*1.0,0]
            f0={}
            for k,b in enumerate(BR):f=k/NR*TAU+.10*sin(k/NR*TAU*2-TAU*ph);f0[b]=k/NR*TAU;put(b,f)
            for k,b in enumerate(FI):f0[b]=k/len(FI)*TAU;put(b,(k+ph)/len(FI)*TAU+.05*sin(TAU*ph+k*2)*0)
            s.log.append(run)
        def trail(s,M_,fr,dt,loop):      # the fall hangs between the end of his beard and the ring
            for G,X in fr:
                a=X[LASTB]+G[LASTB]@(J['pour_1']-J[LASTB]);e=X['river_2']+G['river_2']@(J['pour_2']-J['river_2'])
                X['pour_1']=a*.55+e*.45-(J['pour_1']-0)*0 if False else a*.62+(e+J['pour_1']-J['pour_2'])*.38;G['pour_1']=between(G[LASTB],G['river_2'],.4);X['pour_2']=e*.72+(X['pour_1']+J['pour_2']-J['pour_1'])*.28;G['pour_2']=between(G[LASTB],G['river_2'],.75)
    WATER=River()
