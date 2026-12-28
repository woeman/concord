# A finished picture of a figure in one moment of a clip: python portrait.py tag out.png clip t az el cz scale width height [clear]   (clear: no background)
import bpy,sys,json,numpy as np,math
from mathutils import Vector
from PIL import Image as I
import pickle
tag,out,clip=sys.argv[1:4];tt,az,el,cz,size=map(float,sys.argv[4:9]);RW,RH=int(sys.argv[9]),int(sys.argv[10]);clear=len(sys.argv)>11
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;M=json.load(open(tag+'.json'));
B=json.load(open(tag+'-bones.json'))['order'];J=np.array([M['joints'][b] for b in B]);fr=pickle.load(open(tag+'-frames.pkl','rb'))[clip];G_,X_=fr[int(round(tt*(len(fr)-1)))];G_=np.array([G_[b] for b in B]);X_=np.array([X_[b] for b in B])
for p in M['parts']:
  r=lambda k,t,c:np.fromfile(p['file']+'.'+k,t).reshape(-1,c);V=r('P','<f4',3);F=r('F','<u4',3);U=r('U','<f4',2);C=r('C','<f4',3);N=r('N','<f4',3);jn=r('J','<u2',4);wt=r('W','<f4',4);V0,N0=V.astype('f8'),N.astype('f8');V=sum(wt[:,k:k+1]*(np.einsum('ijk,ik->ij',G_[jn[:,k]],V0-J[jn[:,k]])+X_[jn[:,k]]) for k in range(4));N=sum(wt[:,k:k+1]*np.einsum('ijk,ik->ij',G_[jn[:,k]],N0) for k in range(4));N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
  m=bpy.data.meshes.new('m');m.from_pydata(np.c_[V[:,0],-V[:,2],V[:,1]].tolist(),[],F.tolist());o=bpy.data.objects.new('o',m);sc.collection.objects.link(o)
  for q in m.polygons:q.use_smooth=True
  uv=m.uv_layers.new();uv.data.foreach_set('uv',np.c_[U[F.ravel()][:,0],1-U[F.ravel()][:,1]].ravel().astype('f4'));ca=m.color_attributes.new('c','FLOAT_COLOR','POINT');ca.data.foreach_set('color',np.c_[C,np.ones(len(C))].ravel().astype('f4'))
  try:m.normals_split_custom_set_from_vertices(np.c_[N[:,0],-N[:,2],N[:,1]].tolist())
  except Exception as e:print(e)
  k=p['key'].split('|');x=M['tex'].get(k[1],{});t=bpy.data.materials.new(p['key']);t.use_nodes=True;n=t.node_tree;b=n.nodes['Principled BSDF'];L=n.links.new
  vc=n.nodes.new('ShaderNodeVertexColor');vc.layer_name='c';mix=n.nodes.new('ShaderNodeMix');mix.data_type='RGBA';mix.blend_type='MULTIPLY';mix.inputs[0].default_value=1;L(vc.outputs[0],mix.inputs[7]);mix.inputs[6].default_value=(1,1,1,1)
  def tex(f,cs='sRGB'):q=n.nodes.new('ShaderNodeTexImage');q.image=bpy.data.images.load(f if f[0]=='/' else __import__('os').getcwd()+'/'+f,check_existing=True);q.image.colorspace_settings.name=cs;return q
  if x.get('c'):
    q=tex(x['c']);L(q.outputs[0],mix.inputs[6])
    if x.get('mask'):g=n.nodes.new('ShaderNodeMath');g.operation='GREATER_THAN';g.inputs[1].default_value=x.get('cut',.38);L(q.outputs[1],g.inputs[0]);L(g.outputs[0],b.inputs['Alpha'])
  L(mix.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=x.get('rough',1);b.inputs['Metallic'].default_value=x.get('metal',0)
  if x.get('s'):q=tex(x['s'],'Non-Color');s=n.nodes.new('ShaderNodeSeparateColor');L(q.outputs[0],s.inputs[0]);L(s.outputs[1],b.inputs['Roughness']);L(s.outputs[2],b.inputs['Metallic'])
  if x.get('n'):q=tex(x['n'],'Non-Color');w=n.nodes.new('ShaderNodeNormalMap');w.inputs[0].default_value=x.get('bump',1);L(q.outputs[0],w.inputs[1]);L(w.outputs[0],b.inputs['Normal'])
  if x.get('glow') or x.get('e'):
    b.inputs['Emission Strength'].default_value=1.5
    if x.get('e'):L(tex(x['e']).outputs[0],b.inputs['Emission Color'])
    else:b.inputs['Emission Color'].default_value=(*x['glow'],1)
  if x.get('unlit'):      # its light is in its picture, and like the game we don't draw a wall seen from inside
    b.inputs['Base Color'].default_value=(0,0,0,1);[n.links.remove(l) for l in list(b.inputs['Base Color'].links)];b.inputs['Specular IOR Level'].default_value=0;L(mix.outputs[2],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=1.
    if not x.get('mask'):g=n.nodes.new('ShaderNodeNewGeometry');v=n.nodes.new('ShaderNodeMath');v.operation='SUBTRACT';v.inputs[0].default_value=1;L(g.outputs['Backfacing'],v.inputs[1]);L(v.outputs[0],b.inputs['Alpha'])
  m.materials.append(t)
sc.render.engine='CYCLES';sc.cycles.samples=24;sc.cycles.use_denoising=True;sc.view_settings.view_transform='AgX'
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(.30,.36,.50,1);b.inputs[1].default_value=.8
for e,r,c in ((4.2,(.85,0,.55),(1,.93,.82)),(2.6,(1.15,0,-2.5),(.7,.82,1)),(1.0,(1.2,0,-.9),(1,.9,.8))):
  l=bpy.data.lights.new('s','SUN');l.energy=e;l.angle=.15;l.color=c;o=bpy.data.objects.new('s',l);o.rotation_euler=r;sc.collection.objects.link(o)
c=bpy.data.cameras.new('c');c.type='ORTHO';co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co
c.type='PERSP';c.lens=85;c.sensor_width=36;sc.cycles.samples=48;sc.render.resolution_x,sc.render.resolution_y=RW,RH;sc.render.film_transparent=True
z,e=math.radians(az),math.radians(el);t=Vector((0,0,cz));far=size*85/36*(RW/max(RW,RH));co.location=t+Vector((math.sin(z)*math.cos(e),-math.cos(z)*math.cos(e),math.sin(e)))*far;co.rotation_euler=(t-co.location).to_track_quat('-Z','Y').to_euler();sc.render.filepath=out;sc.render.image_settings.color_mode='RGBA';bpy.ops.render.render(write_still=True)
