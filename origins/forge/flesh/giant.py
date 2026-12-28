# puts a human body on another skeleton, limb by limb: each bone keeps its place, the flesh is stretched and thickened to suit
from flesh import *
def giant(mods,glb,wide=1.,deep=1.,arm=(1,1),hand=1.,leg=(1,1),foot=1.,neck_to=None,curl=.3,twist=0.,sp=None):
    V,T,F=shape(mods);jn=lambda n:joint(V,n);O=G(glb);sk=O.j['skins'][0]['joints'];Bn=[O.N[i]['name'] for i in sk];J={O.N[i]['name']:O.world(i)[:3,3] for i in sk}
    mid=J['spine_01'];hp=(J['leg_L_01']+J['leg_R_01'])/2;p0=(jn('l-upper-leg')+jn('r-upper-leg'))/2;k0=jn('neck');nk=J['neck'] if neck_to is None else np.array(neck_to,float);ys=(nk[1]-hp[1])/(k0[1]-p0[1]);X={}
    z0=jn('spine-3')[2];S=np.diag([wide,ys,deep]);X['body']=(S,np.array([0,p0[1],z0]),np.array([mid[0],hp[1],mid[2]]))
    def seg(a,b,A,B,t):   # along the bone to its new length, across it by t
        d=n_v(b-a);D=n_v(B-A);R=rot(d,D);M=R@(np.eye(3)*t+np.outer(d,d)*(np.linalg.norm(B-A)/np.linalg.norm(b-a)-t));return (M,a,A),R
    n_v=lambda v:v/np.linalg.norm(v)
    for s,Q in (('l','L'),('r','R')):
        sh,el,wr=jn(s+'-shoulder'),jn(s+'-elbow'),jn(s+'-hand');A1,A2,A3=J[f'arm_{Q}_01'],J[f'arm_{Q}_02'],J[f'hand_{Q}'];X[s+'cl']=(S,sh,A1);X[s+'up'],R1=seg(sh,el,A1,A2,arm[0]);X[s+'lo'],R2=seg(el,wr,A2,A3,arm[1]);d=n_v(A3-A2);tw=twist if s=='l' else -twist;X[s+'lo2']=(axis(d,tw*.5)@X[s+'lo'][0],el,A2);R3=axis(d,tw)@R2;X[s+'ha']=(R3*hand,wr,A3)
        pal=np.cross(jn(s+'-finger-2-1')-wr,jn(s+'-finger-5-1')-wr);pal*=1 if s=='l' else -1
        for f in range(1,6):
            R,t0,t1=X[s+'ha']
            for k in range(1,4):a=jn(f'{s}-finger-{f}-{k}');b=jn(f'{s}-finger-{f}-{k+1}');org=R@(a-t0)+t1;am=curl*(.35 if f==1 else .75+.1*f)*(1 if k<3 else .7);R=R@axis(np.cross(b-a,pal),-am);X[f'{s}f{f}{k}']=(R,a,org);t0,t1=a,org
        h,k,a=jn(s+'-upper-leg'),jn(s+'-knee'),jn(s+'-ankle');X[s+'th'],_=seg(h,k,J[f'leg_{Q}_01'],J[f'leg_{Q}_02'],leg[0]);X[s+'sh'],_=seg(k,a,J[f'leg_{Q}_02'],J[f'foot_{Q}'],leg[1]);X[s+'ft']=(np.eye(3)*foot,a,J[f'foot_{Q}'])
    U={}
    for b in ('spine05','root','pelvis.L','pelvis.R','spine04'):U[b]=('body',{'spine_01':1})
    U['spine03']=('body',{'spine_01':.5,'spine_02':.5})
    for b in ('spine02','spine01','breast.L','breast.R'):U[b]=('body',{'spine_02':1})
    U['neck01']=('body',{'neck':.75,'spine_02':.25});U['neck02']=('body',{'neck':1});U['neck03']=('body',{'neck':.6,'head':.4})
    for s,Q in (('l','L'),('r','R')):
        U['clavicle.'+Q]=('body',{'spine_02':1});U['shoulder01.'+Q]=(s+'cl',{'spine_02':.75,f'arm_{Q}_01':.25})
        for b in ('upperarm01.','upperarm02.'):U[b+Q]=(s+'up',{f'arm_{Q}_01':1})
        U['lowerarm01.'+Q]=(s+'lo',{f'arm_{Q}_02':1});U['lowerarm02.'+Q]=(s+'lo2',{f'arm_{Q}_02':1});U['wrist.'+Q]=(s+'ha',{f'hand_{Q}':1})
        for m in range(1,5):U[f'metacarpal{m}.'+Q]=(s+'ha',{f'hand_{Q}':1})
        for f in range(1,6):
            for k in range(1,4):U[f'finger{f}-{k}.'+Q]=(f'{s}f{f}{k}',{f'hand_{Q}':1})
        for b in ('upperleg01.','upperleg02.'):U[b+Q]=(s+'th',{f'leg_{Q}_01':1})
        for b in ('lowerleg01.','lowerleg02.'):U[b+Q]=(s+'sh',{f'leg_{Q}_02':1})
        U['foot.'+Q]=(s+'ft',{f'foot_{Q}':1})
    N=len(V);acc=np.zeros((N,3));W=np.zeros((N,len(Bn)));tot=np.zeros(N)
    for b,l in weights().items():
        l=np.array(l)
        if not len(l):continue
        x,t=U.get(b) or ((('l' if b.endswith('L') else 'r')+'ft',{'foot_'+b[-1]:1}) if b.startswith('toe') else ('body',{'head':1}));i=l[:,0].astype(int);w=l[:,1];M,a,c=X[x];acc[i]+=w[:,None]*((V[i]-a)@M.T+c);tot[i]+=w
        for n,q in t.items():W[i,Bn.index(n)]+=w*q
    un=tot<1e-6;M,a,c=X['body'];acc[un]=(V[un]-a)@M.T+c;W[un,Bn.index('head')]=1;tot[un]=1
    return dict(P=acc/tot[:,None],S=V,W=W/W.sum(1,keepdims=True),T=np.array(T),F=F,J=J,B=Bn,X=X)
