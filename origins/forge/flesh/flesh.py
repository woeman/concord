# poses a human onto Agora's bull-man skeleton. flesh.npz: P posed, S rest, UV, F tris, W weights in Agora's bones, J joints
import numpy as np,sys;sys.path[:0]=['.','../bull'];from human import *;from body import *
from dump import *
O=G('../bull/p1.glb');sk=O.j['skins'][0]['joints'];Bn=[O.N[i]['name'] for i in sk];OJ={O.N[i]['name']:O.world(i)[:3,3] for i in sk}
K=1.30;I=np.eye(3)
def rot(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);v=np.cross(a,b);c=a@b;Q=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return I+Q+Q@Q/(1+c)
def axis(v,a):v=v/np.linalg.norm(v);Q=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return I+np.sin(a)*Q+(1-np.cos(a))*Q@Q
def pose(mods,K=K,hip=.165,curl=.30,twist={'l':.0,'r':.0}):
    V,T,F=shape(mods);jn=lambda n:joint(V,n);c0=np.array([-.03,-.085,-.115]);p0=jn('pelvis');at=lambda p:c0+(p-p0)*K
    J=dict(OJ);J['spine_01']=J['drape']=c0;J['spine_02']=at(jn('spine-2'));J['neck']=at(jn('neck'));J['head']=at(jn('head'))
    d=lambda a,b:(OJ[b]-OJ[a])/np.linalg.norm(OJ[b]-OJ[a]);X={}
    X['body']=(I*K,p0,c0)
    for s,S in (('l','L'),('r','R')):
        sh,el,wr=jn(s+'-shoulder'),jn(s+'-elbow'),jn(s+'-hand');J[f'arm_{S}_01']=at(sh)
        R1=rot(el-sh,d(f'arm_{S}_01',f'arm_{S}_02'));J[f'arm_{S}_02']=J[f'arm_{S}_01']+R1@(el-sh)*K
        R2=rot(R1@(wr-el),d(f'arm_{S}_02',f'hand_{S}'))@R1;J[f'hand_{S}']=J[f'arm_{S}_02']+R2@(wr-el)*K
        fd=R2@(wr-el);TW=axis(fd,twist[s]);R3=TW@R2
        X[s+'cl']=(I*K,sh,at(sh));X[s+'up']=(R1*K,sh,J[f'arm_{S}_01']);X[s+'lo']=(R2*K,el,J[f'arm_{S}_02']);X[s+'lo2']=(axis(fd,twist[s]*.5)@R2*K,el,J[f'arm_{S}_02']);X[s+'ha']=(R3*K,wr,J[f'hand_{S}'])
        # fingers close a little, each joint on the one before
        pal=np.cross(jn(s+'-finger-2-1')-wr,jn(s+'-finger-5-1')-wr);pal*=1 if s=='l' else -1   # out of the back of the hand
        for f in range(1,6):
            R,t0,t1=X[s+'ha'];
            for k in range(1,4):
                a=jn(f'{s}-finger-{f}-{k}');b=jn(f'{s}-finger-{f}-{k+1}');ax=np.cross(b-a,pal)*(1 if s=='l' else 1);org=R@(a-t0)+t1;am=curl*(.35 if f==1 else (.75+.10*f))*(1 if k<3 else .7)
                R=R@axis(ax,-am if s=='l' else -am);X[f'{s}f{f}{k}']=(R,a,org);t0,t1=a,org
        h=OJ[f'leg_{S}_01'];h=np.array([-.03+(hip if s=='l' else -hip),c0[1]-.02,h[2]]);J[f'leg_{S}_01']=h
    U={}
    def put(b,x,t):U[b]=(x,t)
    for b in ('spine05','spine04','root','pelvis.L','pelvis.R'):put(b,'body',{'spine_01':1})
    put('spine03','body',{'spine_01':.5,'spine_02':.5})
    for b in ('spine02','spine01','breast.L','breast.R'):put(b,'body',{'spine_02':1})
    for b in ('neck01','neck02'):put(b,'body',{'neck':.75,'spine_02':.25} if b=='neck01' else {'neck':1})
    put('neck03','body',{'neck':.6,'head':.4})
    for s,S in (('l','L'),('r','R')):
        put('clavicle.'+S,'body',{'spine_02':1});put('shoulder01.'+S,s+'cl',{'spine_02':.75,f'arm_{S}_01':.25})
        for b in ('upperarm01.','upperarm02.'):put(b+S,s+'up',{f'arm_{S}_01':1})
        put('lowerarm01.'+S,s+'lo',{f'arm_{S}_02':1});put('lowerarm02.'+S,s+'lo2',{f'arm_{S}_02':1});put('wrist.'+S,s+'ha',{f'hand_{S}':1})
        for m in range(1,5):put(f'metacarpal{m}.'+S,s+'ha',{f'hand_{S}':1})
        for f in range(1,6):
            for k in range(1,4):put(f'finger{f}-{k}.'+S,f'{s}f{f}{k}',{f'hand_{S}':1})
        for b in ('upperleg01.','upperleg02.','lowerleg01.','lowerleg02.','foot.'):put(b+S,'body',{'spine_01':.4,f'leg_{S}_01':.6})
    N=len(V);acc=np.zeros((N,3));W=np.zeros((N,len(Bn)));tot=np.zeros(N)
    for b,l in weights().items():
        x,t=U.get(b,('body',{'head':1}) if not b.startswith('toe') else ('body',{'spine_01':1}));l=np.array(l)
        if not len(l):continue
        i=l[:,0].astype(int);w=l[:,1];R,a,c=X[x];acc[i]+=w[:,None]*((V[i]-a)@R.T+c);tot[i]+=w
        for n,q in t.items():W[i,Bn.index(n)]+=w*q
    un=tot<1e-6;R,a,c=X['body'];acc[un]=(V[un]-a)@R.T+c;W[un]=0;W[un,Bn.index('head')]=1;tot[un]=1
    return dict(P=acc/tot[:,None],S=V,W=W/W.sum(1,keepdims=True),T=T,F=F,J=J)
if __name__=='__main__':
    import bpy
    D=pose(BULL,twist={'l':float(sys.argv[1]) if len(sys.argv)>1 else 0,'r':float(sys.argv[2]) if len(sys.argv)>2 else 0});print({k:v.round(2).tolist() for k,v in D['J'].items()})
    bpy.ops.wm.read_factory_settings(use_empty=True)
    for n,g in (('b',['body']),('e',['helper-l-eye','helper-r-eye'])):
      f=[[c[0] for c in q] for k in g for q in D['F'][k]];m=bpy.data.meshes.new(n);m.from_pydata([(x,-z,y) for x,y,z in D['P']],[],f);o=bpy.data.objects.new(n,m);bpy.context.scene.collection.objects.link(o)
      for p in m.polygons:p.use_smooth=True
    bpy.ops.wm.save_as_mainfile(filepath='/tmp/peek.blend')
