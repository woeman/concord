# Movement on four legs. As move.py, but the paws are what is placed: each leg is three bones, solved from the paw up.
#   hips (x,y,z)   turn  the hindquarters (nod, turn, lean)   spine  the shoulders against them   head  its own way (nod, turn, lean)   jaw degrees open
#   FR FL HR HL  a paw from where it stands: (out, forward, lift, heel up)     grip  0: the paws ride with the body
#   wing (raise, sweep back, bend)     tail (up, side)  what the tail tries to do before its springs take over
from move import *
def rx(a):return Rt.from_rotvec([np.radians(a),0,0]).as_matrix()
class Prowler(Mover):
    BASE=dict(hips=(0,0,0),turn=(0,0,0),spine=(0,0,0),head=(0,0,0),jaw=(0,),FR=(0,0,0,0),FL=(0,0,0,0),HR=(0,0,0,0),HL=(0,0,0,0),grip=(1,),wing=(0,0,0),tail=(0,0))
    def __init__(s,P,chains=(),stand={}):
        s.P=P;s.J=P.J;s.UP=P.UP;s.chains=list(chains);s.stand={**s.BASE,**stand};s.kids=[b for b in P.B if b not in {q for c in s.chains for q in c['bones']}]
    def solve(s,v):
        J=s.J;G={'root':np.eye(3)};X={'root':np.zeros(3)};at=lambda n:X[s.UP[n]]+G[s.UP[n]]@(J[n]-J[s.UP[n]])
        def put(n,R):X[n]=at(n);G[n]=R
        H=eu(v['turn']);G['hips']=H;X['hips']=J['hips']+v['hips'];sp=eu(v['spine'])
        for n,k in (('spine_01',.3),('spine_02',.65),('chest',1.)):put(n,H@part(sp,k))
        C=G['chest'];hd=eu(v['head']);put('neck',between(C,hd,.5));put('head',hd);put('jaw',hd@rx(float(v['jaw'][0])));k=float(v['grip'][0])
        for S,m in (('R',-1),('L',1)):
            for leg in 'FH':
                fore=leg=='F';B=[f'fore_{S}_{i}' for i in range(5)] if fore else [None]+[f'hind_{S}_{i}' for i in (1,2,3,4)];a,b,c,d=[J[q] for q in B[1:]];f=v[leg+S];up='chest' if fore else 'hips';R0=C if fore else H
                aim=d+np.array([f[0]*m,f[2],f[1]]);ride=X[up]+R0@(d-J[up])+R0@np.array([f[0]*m,f[2],f[1]]);T=aim*k+ride*(1-k);base=between(R0,np.eye(3),k)
                if fore:X[B[0]]=at(B[0]);q=C@(a-J[B[0]]);w=T-X[B[0]];G[B[0]]=part(least(q,w),.22)@C;A=X[B[0]]+G[B[0]]@(a-J[B[0]])
                else:A=X['hips']+H@(a-J['hips'])
                sw=np.clip((T-A)[2]-(d-a)[2],-.6,.6);heel=f[3]+(np.clip(-sw,0,1)*62 if not fore else np.clip(-sw-.10,0,1)*70)*k;Rm=base@rx(heel)
                u0,f0=b-a,c-b;la,lb=np.linalg.norm(u0),np.linalg.norm(f0)
                for _ in range(3):      # when the leg won't reach, the heel comes up before the paw slides
                    W=T-Rm@(d-c)-A;l=np.linalg.norm(W)
                    if l<=(la+lb)*.992 or k<.5:break
                    heel+=min(26,(l-(la+lb)*.99)*260);Rm=base@rx(heel)
                r=np.clip(l,abs(la-lb)+.04,(la+lb)*.995);n=n_(W);W=n*r;n0=n_(c-a);q0=n_(u0-n0*(u0@n0));qw=R0@q0;q=n_(qw-n*(qw@n));x=(r*r+la*la-lb*lb)/(2*r);y=np.sqrt(max(0,la*la-x*x));e=n*x+q*y;h0,h1=np.cross(q0,n0),np.cross(q,n)
                G[B[1]]=carry(u0,h0,e,h1);G[B[2]]=carry(f0,h0,W-e,h1);X[B[1]]=A;X[B[2]]=A+e;X[B[3]]=A+W;G[B[3]]=Rm;X[B[4]]=A+W+Rm@(d-c);G[B[4]]=between(base,Rm,np.clip(f[2]*4,0,.85)*k)
            if f'wing_{S}_1' in s.J:
                ra,sw_,bd=v['wing'];w=lambda a_,b_:Rt.from_euler('YZ',[b_*m,a_*m],degrees=True).as_matrix();put(f'wing_{S}_1',C@w(ra,sw_));put(f'wing_{S}_2',G[f'wing_{S}_1']@w(bd*.6,sw_*.25));put(f'wing_{S}_3',G[f'wing_{S}_2']@w(bd,sw_*.25))
        for n in s.kids:
            if n not in G:put(n,G[s.UP[n]])
        s.want=v['tail'];return G,X
