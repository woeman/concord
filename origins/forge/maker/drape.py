# Cloth that hangs as cloth does: flat pieces are cut, laid before and behind a body, sewn up the sides and dropped on it with Blender's own cloth.
#   sheet(poly, step)            points and faces of a flat piece (x across, y up), its edge smooth
#   drape(pieces, seams, body)   pieces: dict(at=flat corners (n,2), F=faces, X=where each corner starts, pin=weights 0..1 or None)
#   Gives back every corner's place after the fall. The flat corners are the cloth's own measure, and serve as its picture's too.
import bpy,numpy as np
from scipy.spatial import cKDTree,Delaunay
def inside(P,poly):
    x,y=P.T;c=np.zeros(len(P),bool);n=len(poly)
    for i in range(n):
        (x0,y0),(x1,y1)=poly[i],poly[(i+1)%n];m=(y0>y)!=(y1>y);c^=m&(x<(x1-x0)*(y-y0)/(y1-y0+1e-12)+x0)
    return c
def rim(poly,step):      # the edge as evenly spaced points; its corners are kept
    o=[]
    for a,b in zip(poly,np.roll(poly,-1,0)):n=max(1,int(round(np.linalg.norm(b-a)/step)));o.append(a+(b-a)*(np.arange(n)/n)[:,None])
    return np.vstack(o)
def sheet(poly,step):
    poly=np.asarray(poly,float);E=rim(poly,step);lo,hi=poly.min(0),poly.max(0);h=step*.866;ys=np.arange(lo[1],hi[1]+h,h);G=np.vstack([np.c_[np.arange(lo[0]-step,hi[0]+step,step)+(i%2)*step*.5,np.full(len(np.arange(lo[0]-step,hi[0]+step,step)),y)] for i,y in enumerate(ys)])
    G=G[inside(G,poly)];G=G[cKDTree(E).query(G)[0]>step*.62];P=np.vstack([E,G]);T=Delaunay(P).simplices;c=P[T].mean(1);T=T[inside(c,poly)];a=P[T];u,w=a[:,1]-a[:,0],a[:,2]-a[:,0];s=u[:,0]*w[:,1]-u[:,1]*w[:,0];k=np.abs(s)>step*step*.02;T,s=T[k],s[k];T[s<0]=T[s<0][:,::-1];return P,T,len(E)
def drape(pieces,seams,body,frames=90,steps=8,mass=.35,bend=.5,stiff=18.,shrink=0.,gap=.006,thick=.004,own=True,air=1.5,wind=None,keep=None,sew=22):      # sew: frames in which it only sews itself up, before it has any weight
    bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
    V,F=body;m=bpy.data.meshes.new('body');z=lambda p:np.c_[p[:,0],-p[:,2],p[:,1]];m.from_pydata(z(V).tolist(),[],F.tolist());b=bpy.data.objects.new('body',m);sc.collection.objects.link(b);b.modifiers.new('c','COLLISION');b.collision.thickness_outer=thick;b.collision.thickness_inner=.02;b.collision.cloth_friction=12;b.collision.damping=.6
    o=np.r_[0,np.cumsum([len(p['at']) for p in pieces])];X=np.vstack([p['X'] for p in pieces]);A=np.vstack([p['at'] for p in pieces]);T=np.vstack([p['F']+k for p,k in zip(pieces,o)]);S=[(int(a),int(c)) for a,c in seams]
    m=bpy.data.meshes.new('cloth');m.from_pydata(z(X).tolist(),S,T.tolist());c=bpy.data.objects.new('cloth',m);sc.collection.objects.link(c)
    c.shape_key_add(name='Basis');k=c.shape_key_add(name='flat');off=np.repeat(np.arange(len(pieces)),np.diff(o))*4.
    k.data.foreach_set('co',np.c_[A[:,0]+off,np.zeros(len(A)),A[:,1]].ravel());k.value=0
    q=c.modifiers.new('cloth','CLOTH');s=q.settings;s.quality=steps;s.mass=mass;s.tension_stiffness=stiff;s.compression_stiffness=stiff;s.shear_stiffness=stiff*.3;s.bending_stiffness=bend;s.tension_damping=s.compression_damping=6;s.shear_damping=4;s.bending_damping=.6;s.air_damping=air;s.use_sewing_springs=True;s.sewing_force_max=12;s.shrink_min=shrink;s.rest_shape_key=k
    if any(p.get('pin') is not None for p in pieces):
        g=c.vertex_groups.new(name='pin')
        for p,k_ in zip(pieces,o):
            if p.get('pin') is not None:
                for i in np.nonzero(p['pin'])[0]:g.add([int(i+k_)],float(p['pin'][i]),'REPLACE')
        s.vertex_group_mass='pin';s.pin_stiffness=2.
    K=q.collision_settings;K.collision_quality=4;K.distance_min=gap;K.use_self_collision=own;K.self_distance_min=gap;K.self_friction=6
    if wind is not None:
        w=bpy.data.objects.new('w',None);sc.collection.objects.link(w);bpy.context.view_layer.objects.active=w;w.select_set(True);bpy.ops.object.forcefield_toggle();w.field.type='WIND';w.field.strength=wind[0];w.field.noise=wind[2];w.rotation_euler=wind[1]
    q.point_cache.frame_start=1;q.point_cache.frame_end=frames;sc.frame_end=frames;out=[]
    for f in range(1,frames+1):
        sc.gravity=(0,0,-9.81*min(1,max(0,(f-sew)/10)));sc.frame_set(f)
        if f==frames or (keep and f in keep):e=c.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();a=np.zeros(len(X)*3);e.vertices.foreach_get('co',a);a=a.reshape(-1,3);out.append(np.c_[a[:,0],a[:,2],-a[:,1]])
    return [out[-1][i:j] for i,j in zip(o,o[1:])] if not keep else out
