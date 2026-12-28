# close pictures of a still figure: python3 shot.py -- file.glb out.jpg "az,el,cx,cy(z up),scale;..." [clay]
import bpy,sys,math
from mathutils import Vector
from PIL import Image as I
a=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
(bpy.ops.import_scene.gltf if a[0].endswith('glb') else bpy.ops.wm.open_mainfile)(filepath=a[0]);s=bpy.context.scene
for o in bpy.data.objects:
  if o.name.startswith('Icosphere'):o.hide_render=True
  if o.type=='ARMATURE':
    if o.animation_data:
      o.animation_data.action=None
      for t in o.animation_data.nla_tracks:t.mute=True
    for b in o.pose.bones:b.matrix_basis.identity()
if len(a)>3 and a[3]=='clay':
  m=bpy.data.materials.new('c');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.45,.42,.4,1)
  s.view_layers[0].material_override=m
s.render.engine='CYCLES';s.cycles.samples=20;s.cycles.use_denoising=True
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(.35,.38,.45,1);b.inputs[1].default_value=.7
for e,r in ((3.5,(.9,0,.5)),(1.5,(1.1,0,-2.4))):
  l=bpy.data.lights.new('s','SUN');l.energy=e;l.angle=.2;o=bpy.data.objects.new('s',l);o.rotation_euler=r;s.collection.objects.link(o)
c=bpy.data.cameras.new('c');c.type='ORTHO';co=bpy.data.objects.new('c',c);s.collection.objects.link(co);s.camera=co
V=[list(map(float,v.split(','))) for v in a[2].split(';')];s.render.resolution_x=s.render.resolution_y=700;F=[]
for i,(az,el,cx,cz,sc) in enumerate(V):
  z,e=math.radians(az),math.radians(el);t=Vector((cx,0,cz));co.location=t+Vector((math.sin(z)*math.cos(e),-math.cos(z)*math.cos(e),math.sin(e)))*5;co.rotation_euler=(t-co.location).to_track_quat('-Z','Y').to_euler();c.ortho_scale=sc;s.render.filepath='/tmp/v.png';bpy.ops.render.render(write_still=True);F.append(I.open('/tmp/v.png').convert('RGB'))
n=min(3,len(F));o=I.new('RGB',(700*n,700*((len(F)+n-1)//n)))
for i,m in enumerate(F):o.paste(m,(i%n*700,i//n*700))
o.save(a[1],quality=90)
