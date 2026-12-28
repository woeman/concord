# python peek.py tag out.jpg views : render a Figure's parts straight away, rest pose
import bpy,sys,json,numpy as np,math
from mathutils import Vector
from PIL import Image as I
tag,out,views=sys.argv[1:4];res=int(sys.argv[4]) if len(sys.argv)>4 else 700
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;M=json.load(open(tag+'.json'));
for p in M['parts']:
  r=lambda k,t,c:np.fromfile(p['file']+'.'+k,t).reshape(-1,c);V=r('P','<f4',3);F=r('F','<u4',3);U=r('U','<f4',2);C=r('C','<f4',3);N=r('N','<f4',3)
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
  m.materials.append(t)
MODE='RGBA' if __import__('os').environ.get('CLEAR') else 'RGB';sc.render.film_transparent=MODE=='RGBA'      # CLEAR=1: no background, for a cut-out (.png)
sc.render.engine='CYCLES';sc.cycles.samples=24;sc.cycles.use_denoising=True;sc.view_settings.view_transform='AgX'
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(.30,.36,.50,1);b.inputs[1].default_value=.8
for e,r,c in ((4.2,(.85,0,.55),(1,.93,.82)),(2.6,(1.15,0,-2.5),(.7,.82,1)),(1.0,(1.2,0,-.9),(1,.9,.8))):
  l=bpy.data.lights.new('s','SUN');l.energy=e;l.angle=.15;l.color=c;o=bpy.data.objects.new('s',l);o.rotation_euler=r;sc.collection.objects.link(o)
c=bpy.data.cameras.new('c');c.type='ORTHO';co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co
Vw=[list(map(float,v.split(','))) for v in views.split(';')];sc.render.resolution_x=sc.render.resolution_y=res;R=[]
for az,el,cx,cz,s,*fz in Vw:   # and how far forward the middle of the picture is
  z,e=math.radians(az),math.radians(el);t=Vector((cx,-(fz or [0])[0],cz));co.location=t+Vector((math.sin(z)*math.cos(e),-math.cos(z)*math.cos(e),math.sin(e)))*6;co.rotation_euler=(t-co.location).to_track_quat('-Z','Y').to_euler();c.ortho_scale=s;sc.render.filepath=f'/tmp/v-{tag}.png';bpy.ops.render.render(write_still=True);R.append(I.open(f'/tmp/v-{tag}.png').convert(MODE))
n=min(3,len(R));o=I.new(MODE,(res*n,res*((len(R)+n-1)//n)))
for i,m in enumerate(R):o.paste(m,(i%n*res,i//n*res))
o.save(out,**({} if MODE=='RGBA' else dict(quality=90)))
