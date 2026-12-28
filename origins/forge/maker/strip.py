# pictures of a figure moving: python strip.py tag out.jpg "clip:t,t,t;clip:..." az el [size] [scale]   (t from 0 to 1; needs tag.json, tag-frames.pkl)
import bpy,sys,os,json,pickle,math,numpy as np
from mathutils import Vector
from PIL import Image as I,ImageDraw as D
tag,out,what,az,el=sys.argv[1:6];res=int(sys.argv[6]) if len(sys.argv)>6 else 300;scale=float(sys.argv[7]) if len(sys.argv)>7 else 2.7
M=json.load(open(tag+'.json'));B=json.load(open(tag+'-bones.json'))['order'];J=np.array([M['joints'][b] for b in B]);fr=pickle.load(open(tag+'-frames.pkl','rb'));bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;O=[];TONE={'hide':(.62,.36,.25),'metal':(.62,.40,.16),'silk':(.5,.42,.36)}
for p in M['parts']:
  r=lambda k,t,c:np.fromfile(p['file']+'.'+k,t).reshape(-1,c);V=r('P','<f4',3);F=r('F','<u4',3);C=r('C','<f4',3);jn=r('J','<u2',4);w=r('W','<f4',4);U=r('U','<f4',2);m=bpy.data.meshes.new('m');m.from_pydata(V.tolist(),[],F.tolist());o=bpy.data.objects.new('o',m);sc.collection.objects.link(o)
  for q in m.polygons:q.use_smooth=True
  k=p['key'].split('|');x=M['tex'].get(k[1],{});t=bpy.data.materials.new('t');t.use_nodes=True;n=t.node_tree;b=n.nodes['Principled BSDF'];ln=n.links.new;ca=m.color_attributes.new('c','FLOAT_COLOR','POINT');ca.data.foreach_set('color',np.c_[C,np.ones(len(C))].ravel().astype('f4'));uv=m.uv_layers.new();uv.data.foreach_set('uv',np.c_[U[F.ravel()][:,0],1-U[F.ravel()][:,1]].ravel().astype('f4'))
  vc=n.nodes.new('ShaderNodeVertexColor');vc.layer_name='c';mix=n.nodes.new('ShaderNodeMix');mix.data_type='RGBA';mix.blend_type='MULTIPLY';mix.inputs[0].default_value=1;ln(vc.outputs[0],mix.inputs[7]);mix.inputs[6].default_value=(1,1,1,1)
  if x.get('c'):q=n.nodes.new('ShaderNodeTexImage');q.image=bpy.data.images.load(os.path.abspath(x['c']),check_existing=True);ln(q.outputs[0],mix.inputs[6])
  if x.get('c') and x.get('mask'):g=n.nodes.new('ShaderNodeMath');g.operation='GREATER_THAN';g.inputs[1].default_value=.45;ln(q.outputs[1],g.inputs[0]);ln(g.outputs[0],b.inputs['Alpha'])
  ln(mix.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.4 if k[0]=='metal' else .7;b.inputs['Metallic'].default_value=.8 if k[0]=='metal' else 0
  if x.get('glow') and not x.get('e'):b.inputs['Emission Strength'].default_value=1.5;b.inputs['Emission Color'].default_value=(*x['glow'],1)
  m.materials.append(t);O.append((m,V,jn,w))
m=bpy.data.meshes.new('g');m.from_pydata([(-3,-3,0),(3,-3,0),(3,3,0),(-3,3,0)],[],[(0,1,2,3)]);g=bpy.data.objects.new('g',m);sc.collection.objects.link(g);t=bpy.data.materials.new('g');t.use_nodes=True;t.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.03,.05,.11,1);m.materials.append(t)
sc.render.engine='CYCLES';sc.cycles.samples=6;sc.cycles.use_denoising=True;sc.cycles.max_bounces=3;sc.render.use_persistent_data=True;w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(.4,.45,.55,1);b.inputs[1].default_value=.9
for e,r in ((4,(.8,0,.5)),(2,(1.1,0,-2.4))):l=bpy.data.lights.new('s','SUN');l.energy=e;l.angle=.1;o=bpy.data.objects.new('s',l);o.rotation_euler=r;sc.collection.objects.link(o)
c=bpy.data.cameras.new('c');c.type='ORTHO';co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co;c.ortho_scale=scale;sc.render.resolution_x=sc.render.resolution_y=res;rows=[]
for part in what.split(';'):
  name,ts=part.split(':');az_=float(az)
  if '@' in name:name,a=name.split('@');az_=float(a)
  z,e=math.radians(az_),math.radians(float(el));tg=Vector((0,0,.95));co.location=tg+Vector((math.sin(z)*math.cos(e),-math.cos(z)*math.cos(e),math.sin(e)))*6;co.rotation_euler=(tg-co.location).to_track_quat('-Z','Y').to_euler();ims=[]
  for t in ts.split(','):
    f=fr[name];G,X=f[int(round(float(t)*(len(f)-1)))];g=np.array([G[b] for b in B]);x=np.array([X[b] for b in B])
    for m,V,jn,w in O:
      P=np.zeros_like(V,dtype='f8')
      for k in range(4):j=jn[:,k];P+=w[:,k:k+1]*(np.einsum('ijk,ik->ij',g[j],V-J[j])+x[j])
      m.vertices.foreach_set('co',np.c_[P[:,0],-P[:,2],P[:,1]].ravel().astype('f4'));m.update()
    sc.render.filepath=f'/tmp/s{os.getpid()}.png';bpy.ops.render.render(write_still=True);im=I.open(sc.render.filepath).convert('RGB');D.Draw(im).text((6,4),f'{name} {t}',fill=(255,255,255));ims.append(im)
  rows.append(ims)
o=I.new('RGB',(res*max(map(len,rows)),res*len(rows)))
for j,q in enumerate(rows):
  for i,m in enumerate(q):o.paste(m,(i*res,j*res))
o.save(out,quality=88)
