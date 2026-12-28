# A person with a skeleton of their own. The body is MakeHuman's public domain mesh (see ../flesh/human.py); the joints are read
# from that body, and MakeHuman's own skin weights are gathered onto them, so elbows, knees and shoulders bend as they should.
# Every joint rests unturned, in metres, y up, facing +z, feet on the floor.
import sys,os,numpy as np
H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H,os.path.join(H,'..','flesh')]
from human import shape,joint,weights
from body import man
class Person:
    def __init__(s,mods,head=1.,hand=1.,height=None,foot=1.,thick=None):
        V,T,F=shape(mods);g=joint(V,'ground')[1];s.S=V.copy();s.g=g;V=V-[0,g,0];s.V=V;s.T=np.array(T);s.F=F
        if height:V*=height/V[[c[0] for q in F['body'] for c in q]][:,1].max()
        jn=lambda n:joint(V,n);s.jn=jn;J={};UP={}
        def j(n,p,at):J[n]=np.array(at,float);UP[n]=p
        hip=(jn('l-upper-leg')+jn('r-upper-leg'))/2;pel=jn('pelvis')
        j('root',None,[0,0,0]);j('hips','root',pel);j('spine_01','hips',jn('spine-3'));j('spine_02','spine_01',jn('spine-2'));j('spine_03','spine_02',jn('spine-1'));j('neck_01','spine_03',jn('neck'));j('head','neck_01',jn('head'));j('jaw','head',jn('jaw'))
        for q,S in (('l','L'),('r','R')):
            j(f'arm_{S}_collar','spine_03',jn(q+'-clavicle'));j(f'arm_{S}_01',f'arm_{S}_collar',jn(q+'-shoulder'));el,wr=jn(q+'-elbow'),jn(q+'-hand');j(f'arm_{S}_02',f'arm_{S}_01',el);j(f'arm_{S}_twist',f'arm_{S}_02',el*.45+wr*.55);j(f'arm_{S}_03',f'arm_{S}_02',wr)
            for f,n in ((1,'thumb'),(2,'index'),(3,'fist')):
                fs=(f,) if f<3 else (3,4,5)
                for k in (1,2,3):j(f'{n}_{S}_{k}',f'arm_{S}_03' if k==1 else f'{n}_{S}_{k-1}',np.mean([jn(f'{q}-finger-{a}-{k}') for a in fs],0))
            j(f'leg_{S}_01','hips',jn(q+'-upper-leg'));j(f'leg_{S}_02',f'leg_{S}_01',jn(q+'-knee'));j(f'leg_{S}_03',f'leg_{S}_02',jn(q+'-ankle'));j(f'toe_{S}',f'leg_{S}_03',jn(q+'-foot-1'))
        s.J=J;s.head=head;s.UP=UP;s.B=list(J);U={}
        for b in ('root','pelvis.L','pelvis.R','spine05'):U[b]={'hips':1}
        U['spine04']={'spine_01':1};U['spine03']={'spine_02':1}
        for b in ('spine02','spine01','breast.L','breast.R'):U[b]={'spine_03':1}
        U['neck01']={'neck_01':.8,'spine_03':.2};U['neck02']={'neck_01':1};U['neck03']={'neck_01':.55,'head':.45}
        for b in ('jaw','oris01','oris06','oris06.L','oris06.R','oris07.L','oris07.R','special04','tongue00','tongue01','tongue02','tongue03','tongue04'):U[b]={'jaw':1}
        for S in 'LR':
            U['clavicle.'+S]={f'arm_{S}_collar':.8,'spine_03':.2};U['shoulder01.'+S]={f'arm_{S}_collar':.7,f'arm_{S}_01':.3}
            for b in ('upperarm01.','upperarm02.'):U[b+S]={f'arm_{S}_01':1}
            U['lowerarm01.'+S]={f'arm_{S}_02':1};U['lowerarm02.'+S]={f'arm_{S}_twist':1};U['wrist.'+S]={f'arm_{S}_03':1}
            for m in range(1,5):U[f'metacarpal{m}.'+S]={f'arm_{S}_03':1}
            for f in range(1,6):
                for k in (1,2,3):U[f'finger{f}-{k}.'+S]={f'{["thumb","index","fist","fist","fist"][f-1]}_{S}_{k}':1}
            for b in ('upperleg01.','upperleg02.'):U[b+S]={f'leg_{S}_01':1}
            for b in ('lowerleg01.','lowerleg02.'):U[b+S]={f'leg_{S}_02':1}
            U['foot.'+S]={f'leg_{S}_03':1}
        W=np.zeros((len(V),len(s.B)))
        for b,l in weights().items():
            l=np.array(l)
            if len(l):
                t=U.get(b) or ({'toe_'+b[-1]:1} if b.startswith('toe') else {'head':1})
                for n,q in t.items():np.add.at(W[:,s.B.index(n)],l[:,0].astype(int),l[:,1]*q)
        W[W.sum(1)<1e-6,s.B.index('head')]=1;s.W=W/W.sum(1,keepdims=True)
        # a larger head and hands read better from the board's height; they grow about their own joints and blend into neck and wrist
        for n,k in (('head',head),*((f'arm_{S}_03',hand) for S in 'LR')):
            if k==1:continue
            kids=[b for b in s.B if s.under(b,n)];w=s.W[:,[s.B.index(b) for b in kids]].sum(1)[:,None];V[:]=V+(V-J[n])*(k-1)*w
            for b in kids:J[b]=J[n]+(J[b]-J[n])*k
        for S in 'LR' if foot!=1 else ():      # broader, longer feet, still flat on the floor
            w=s.W[:,[s.B.index(f'leg_{S}_03'),s.B.index(f'toe_{S}')]].sum(1)[:,None];V[:]=V+(V-J[f'leg_{S}_03'])*[1,.0,1]*(foot-1)*w;J[f'toe_{S}']=J[f'leg_{S}_03']+(J[f'toe_{S}']-J[f'leg_{S}_03'])*[foot,1,foot]
        if thick:      # flesh laid on, bone by bone, in metres: a figure read from a board's height wants weight in its limbs
            from kit import tris,normals;f=tris([[c[0] for c in q] for q in F['body']]);n=normals(V,np.array(f));d=np.zeros(len(V))
            for b,q in thick.items():
                for k in ([b.replace('*',S) for S in 'LR'] if '*' in b else [b]):d+=s.W[:,s.B.index(k)]*q
            import scipy.sparse as sp;f=np.array(f);E=np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]);A=sp.coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(len(V),)*2).tocsr();A.data[:]=1;m=np.maximum(np.asarray(A.sum(1)).ravel(),1);d0=d.copy()
            for _ in range(8):d=.5*d+.5*(A@d)/m
            for _ in range(3):n=n+(A@n)/m[:,None];n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
            u=np.unique(f);V[u]+=n[u]*d[u,None]
        s.V=V
    def hd(s,p):p=np.asarray(p,float)-[0,s.g,0];return (p-s.J['head'])*s.head+s.J['head']     # a place on the still head (MakeHuman's own numbers) in the figure's space
    def under(s,b,n):
        while b:
            if b==n:return True
            b=s.UP[b]
        return False
    def add(s,n,up,at):s.J[n]=np.array(at,float);s.UP[n]=up;s.B.append(n);s.W=np.c_[s.W,np.zeros(len(s.W))]
    def faces(s,*g):return [q for k in g for q in s.F[k]]
