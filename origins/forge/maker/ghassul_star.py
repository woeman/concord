# The star of Ghassul, eight points, as it was painted on the wall: standing open behind him, its plaster chipped. And his own paint, lifting off him in flakes.
SC_=np.array([0,1.30,-.36]);SR,SI,SWD=1.12,.62,.085
if 'star' not in P.B:P.add('star','root',SC_)
for i in range(3 if 'flake_0' not in P.B else 0):P.add(f'flake_{i}','root',[0,[.75,1.25,1.7][i],0])
def fold(x,y):a=np.arctan2(x,y);k=np.round(a/(np.pi/4));b=np.abs(a-k*np.pi/4);r=np.hypot(x,y);return r*np.sin(b),r*np.cos(b),k      # every point laid over the first
A0,A1=np.array([0,SR]),SR*SI*np.array([np.sin(np.pi/8),np.cos(np.pi/8)])
def edge(x,y):      # distance to the star's outline, under zero inside
    u,v,k=fold(x,y);d=A1-A0;t=np.clip(((u-A0[0])*d[0]+(v-A0[1])*d[1])/(d@d),0,1);e=np.hypot(u-A0[0]-t*d[0],v-A0[1]-t*d[1]);s=(u-A0[0])*d[1]-(v-A0[1])*d[0];return np.where(s>0,-e,e)*1.,k
_s=np.sign(edge(np.array([0.]),np.array([.1]))[0][0]);NS=Noise(91);RG=SR*.555
def star3(p):
    x,y,z=(p-SC_).T;e,k=edge(x,y);e=-_s*e;chip=.020*NS(np.c_[x,y,z*0],9.,2)+.012*NS(np.c_[x,y,z*0],26.,2);bar=np.abs(e+SWD*.5)-SWD*.5-.004+np.maximum(chip-.022,0)*1.2;ring=np.abs(np.hypot(x,y)-RG)-.030+np.maximum(chip-.022,0);d=np.minimum(bar,ring);th=.030+.004*NS(p,14.);return cut(d,th-np.abs(z),.010)
def starred():v,f=carve(star3,[-SR-.05,SC_[1]-SR-.05,SC_[2]-.06],[SR+.05,SC_[1]+SR+.05,SC_[2]+.06],.0105,8000);return v,f,facing(star3,v,.006)
sv,sf,sn=kept('star',starred);CS=Craze(sv,.10,7,.5)
def star_look(p,n):
    x,y,z=(p-SC_).T;e,k=edge(x,y);e=-_s*e;t=np.clip(-e/SWD,-.2,1.3);r=np.hypot(x,y);u,v,_=fold(x,y);al=np.hypot(u,SR-v);g1,g2,g3=NZ[0](p,24.,3),NZ[1](p,90.,2),NZ[2](p,7.,2);ck=np.exp(-(CS(p)[0]/.0022)**2);fr=np.abs(n[:,2])>.6;ln=lambda a,w:smooth(w-np.abs(t-a),-.03,.03)[:,None]
    on=(t>-.05)&(t<1.06);c=G_(196,164,116)*(1+.06*g1+.04*g2+.06*g3)[:,None];q=c.copy();zz=np.abs(((al/.075)%1)-.5)*2;w=smooth(.10-np.abs(t-.5-(zz-.5)*.42),-.03,.03)[:,None]
    for a,b,k_ in ((.5,.30,RED),(.12,.055,BLACK),(.88,.055,BLACK)):s=ln(a,b);q=q*(1-s)+k_*(1+.10*g1)[:,None]*s
    q=q*(1-w)+CREAM*w;rr=(r-RG)/.030;s=smooth(.62-np.abs(rr),-.05,.05)[:,None];dots=smooth(.30-np.hypot(((np.arctan2(x,y)/(2*np.pi)*40)%1-.5)*2,rr),-.05,.05)[:,None];q2=c*(1-s)+BLACK*s;q2=q2*(1-dots)+OCHRE*dots;q=np.where((on&fr)[:,None],q,np.where(((np.abs(rr)<1.1)&fr)[:,None],q2,c))
    wear=smooth(.7*g3+.5*g1+.25*g2,.25,.95)[:,None];c=q*(1-wear)+c*wear;return c*(1-.7*ck)[:,None],.0018*g1+.0008*g2-.005*ck-.0015*wear[:,0],None
m,i,uv=coat(FG,'star',sv,sf,np.zeros((len(sv),1)),sn,star_look,2048,768,512,rough=.9,cav=30,q=82);FG.tex['star']['lift']=.10;FG.put('hide|star',sv[m],i,uv,'star',np.ones(3),sn[m]);now(f'star {len(sf)}')
def flakes():
    r=np.random.default_rng(12);t=dict(size=64);save(np.full((64,64,3),.9)*(1-.12*r.random((64,64,1))),'g3-flake-c.png');FG.tex['flake']=dict(c='g3-flake-c.png',rough=.8,metal=0,size=64,two=False)
    for b,(y0,n,R0) in enumerate(((.75,17,.62),(1.25,20,.66),(1.70,17,.60))):
        for j in range(n):
            a=(j+.7*r.random())/n*2*np.pi;a=a if b<1 else np.pi*.36+a*.64;R_=R0*(1+.35*r.random());c=np.array([np.sin(a)*R_,y0+r.normal()*.17,np.cos(a)*R_*.86]);L=.030+.035*r.random();w=L*(.35+.3*r.random());B=np.linalg.qr(r.normal(size=(3,3)))[0];s=np.linspace(-1,1,5);curl=.5+r.random();X=[]
            for q in s:
                hw=w*(1-abs(q)**2.2)*(1+.25*r.normal());hw=max(hw,.002)
                for e_ in (-1,0,1):X.append([q*L,e_*hw,L*.35*curl*q*q+.25*w*e_*e_])
            X=np.array(X)@B.T+c;F=np.array([k for i in range(4) for g in range(2) for k in ((i*3+g,i*3+g+3,i*3+g+1),(i*3+g+1,i*3+g+3,i*3+g+4))]);col=[RED*1.25,RED,OCHRE,BLACK*1.5,CREAM][r.choice(5,p=[.3,.25,.2,.1,.15])];N=normals(X,F);FG.put('hide|flake',X+N*.0012,F,None,f'flake_{b}',col*1.1,N);FG.put('hide|flake',X-N*.0012,F[:,::-1],None,f'flake_{b}',G_(170,140,100)*.9,-N)
flakes()
