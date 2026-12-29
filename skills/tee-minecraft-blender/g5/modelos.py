"""Blender 4.5. Mallas en metros + UV del pack local. Exportación a Three.js."""
import bpy, json, math
from pathlib import Path
from mathutils import Vector, Matrix
import sys
if not bpy.app.background or '--' not in sys.argv:
 raise SystemExit('Usa Blender en segundo plano con -- y la ruta de packs')
P=Path(sys.argv[sys.argv.index('--')+1]).resolve(strict=True)
D=P.parent/'salida-g5'
(D/'assets').mkdir(parents=True,exist_ok=False)

read=lambda f:json.loads(f.read_text(encoding='utf8'))
idx=read(Path(__file__).with_name('referencias.json'))['fuentes']
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
S.render.engine='CYCLES'
S.cycles.samples=8
S.cycles.use_denoising=True
S.render.resolution_x=1260
S.render.resolution_y=488
S.render.resolution_percentage=100
S.world=bpy.data.worlds.new('Relleno frío')
S.world.color=(.32,.38,.46)
S.view_settings.view_transform='AgX'
S.render.fps=60
S.render.filepath=str(D/'assets/Blender_G5.png')
def xyz(v):return (v[0],-v[2],v[1])
def three(v):return (v[0],v[2],-v[1])
def surface(name,src=None,rough=.58):
 m=bpy.data.materials.new(name);m.use_nodes=True
 nodes=m.node_tree.nodes;link=m.node_tree.links.new
 bs=nodes.get('Principled BSDF');bs.inputs['Roughness'].default_value=rough
 if not src: return m
 img=bpy.data.images.load(str(P/src),check_existing=True)
 node=nodes.new('ShaderNodeTexImage');node.image=img;node.interpolation='Closest';node.location=(-430,260)
 link(node.outputs['Color'],bs.inputs['Base Color']);link(node.outputs['Alpha'],bs.inputs['Alpha'])
 if name=='Farol':
  link(node.outputs['Color'],bs.inputs['Emission Color']);bs.inputs['Emission Strength'].default_value=1.55
  coord=nodes.new('ShaderNodeTexCoord');coord.location=(-1070,220)
  offset=nodes.new('ShaderNodeVectorMath');offset.operation='ADD';offset.location=(-760,220)
  link(coord.outputs['UV'],offset.inputs[0]);link(offset.outputs[0],node.inputs['Vector'])
  for f,delta in [(1,0),(25,-1/3),(49,-2/3),(73,0)]:
   offset.inputs[1].default_value[1]=delta;offset.inputs[1].keyframe_insert('default_value',index=1,frame=f)
  for curve in m.node_tree.animation_data.action.fcurves:
   for k in curve.keyframe_points:k.interpolation='CONSTANT'
   curve.modifiers.new('CYCLES')
 return m
# Esquinas CCW vistas desde afuera. Primer vértice abajo a la izquierda.
faces={'south':(1,5,7,3),'north':(4,0,2,6),'east':(5,4,6,7),'west':(0,1,3,2),'up':(3,7,6,2),'down':(0,4,5,1)}
assets={}
def start():
 global vertices,polys,uvs
 vertices=[];polys=[];uvs=[]
def cuboid(a,b,rules,transform,H=16):
 corners=[transform(Vector([b[j] if i&(4>>j) else a[j] for j in range(3)])) for i in range(8)]
 for side,rule in rules.items():
  u,t,r,d=rule['uv'];uv=[(u/16,1-d/H),(r/16,1-d/H),(r/16,1-t/H),(u/16,1-t/H)]
  rot=rule.get('rotation',0)//90
  polys.append(tuple(range(len(vertices),len(vertices)+4)))
  vertices.extend([xyz(corners[i]) for i in faces[side]])
  uvs.extend(uv[rot:]+uv[:rot])
def build(name,mat,texture,at):
 me=bpy.data.meshes.new(name);me.from_pydata(vertices,[],polys);me.update()
 layer=me.uv_layers.new()
 for i,uv in enumerate(uvs):layer.data[i].uv=uv
 obj=bpy.data.objects.new(name,me);S.collection.objects.link(obj)
 me.materials.append(mat);obj.location=xyz(at)
 out={'png':texture,'xyz':[],'uv':[],'tri':[]}
 for i,poly in enumerate(me.polygons):
  assert poly.area>0
  for j in poly.loop_indices:
   out['xyz'].extend(round(v,7) for v in three(me.vertices[me.loops[j].vertex_index].co))
   out['uv'].extend(round(v,7) for v in layer.data[j].uv)
  out['tri'].extend(4*i+j for j in (0,1,2,0,2,3))
 assets[name]=out
 return obj
pick=idx['texturas_classique']['item/diamond_pickaxe']['png']
m=surface('Pico',pick,.42)
im=bpy.data.images.get('diamond_pickaxe.png');pix=list(im.pixels)
mask={(x,y) for x in range(16) for y in range(16) if pix[4*(y*16+x)+3]>.5}
start()
rot=Matrix.Rotation(math.pi/4,3,'Z')
for x,y in sorted(mask):
 def tr(v):return rot@((v-Vector((4.5,3.5,0)))*.070)
 rules={'south':{'uv':[x,15-y,x+1,16-y]},'north':{'uv':[x+1,15-y,x,16-y]}}
 for side,dx,dy in [('west',-1,0),('east',1,0),('down',0,-1),('up',0,1)]:
  if (x+dx,y+dy) not in mask:rules[side]={'uv':[x+.12,15.12-y,x+.88,15.88-y]}
 cuboid((x,y,-.83),(x+1,y+1,.83),rules,tr)
a=build('Pico',m,pick,(-1.32,0.28,0))
a.rotation_euler.z=.14
base=idx['modelos_en_mano']
def mdl(id):return read(P/base[id]['modelo'])['elements']
def part(e,origin,unit,H=16):
 r=e['rotation'];p=Vector(r['origin'])
 R=Matrix.Rotation(math.radians(r['angle']),3,r['axis'].upper())
 cuboid(e['from'],e['to'],e['faces'],lambda q:(p+R@(q-p)-Vector(origin))*unit,H)
bucket=base['bucket']['png']
assert mdl('bucket')==mdl('water_bucket')[:5]
for id,els in [('Cubo',mdl('bucket')),('Agua',mdl('water_bucket')[5:])]:
 start()
 for e in els:part(e,(8,5.5,8),.069)
 build(id,surface(id,bucket,.18 if id=='Agua' else .39),bucket,(-.28,.38,0))
lamp=idx['farol_colocado']['hanging=true']['png']
start()
for e in mdl('lantern'):part(e,(8,4.5,8),.093,48)
build('Farol',surface('Farol',lamp,.46),lamp,(.91,.94,0))
start()
# Eslabones alternados entre la anilla y el alero.
for n in range(3):
 for j in [-1,1]:
  for x,y,w,h in [(j*.072,0,.034,.194),(0,j*.101,.168,.034)]:
   R=Matrix.Rotation(math.radians(38+90*n),3,'Y')
   cuboid((x-w/2,y-h/2,-.019),(x+w/2,y+h/2,.019),{k:{'uv':[.1,2.1,.9,2.9]} for k in faces},lambda v:R@v+Vector((0,.763+n*.172,0)),48)
build('Cadena',surface('Cadena',lamp,.35),lamp,(.91,.94,0))
(D/'assets/utileria.json').write_text(json.dumps(assets,separators=(',',':')),encoding='utf8')
# Muestras de los dos bloques que usa el motor con BoxGeometry y UV 0–1.
for name,png,x in [('Vidrio','glass',2.10),('Obsidiana','obsidian',-2.52)]:
 start()
 src='classique/assets/minecraft/textures/block/'+png+'.png'
 cuboid((-.5,-.5,-.5),(.5,.5,.5),{k:{'uv':[0,0,16,16]} for k in faces},lambda q:q)
 obj=build(name,surface(name,src,.16 if name=='Vidrio' else .54),src,(x,.50,0))
 obj.rotation_euler.z=math.radians(26 if x>0 else -9)
bpy.ops.mesh.primitive_plane_add(size=30)
ground=bpy.context.object;ground.name='Suelo de prueba';ground.location.z=-.001
ground.data.materials.append(surface('Pizarra'));ground.data.materials[0].node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=(.13,.17,.22,1)
def point(o,target):o.rotation_euler=(Vector(xyz(target))-o.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.light_add(type='AREA',location=(-3,-3,4))
key=bpy.context.object;key.data.energy=440;key.data.size=2.2;point(key,(0,.6,0))
bpy.ops.object.light_add(type='POINT',location=xyz((.91,.58,0)))
bpy.context.object.data.energy=18;bpy.context.object.data.color=(1,.38,.065)
bpy.ops.object.camera_add(location=(1.08,-6.8,3.05))
S.camera=bpy.context.object;S.camera.data.type='ORTHO';S.camera.data.ortho_scale=6.65
point(S.camera,(-.20,.82,0));S.frame_set(1)
bpy.ops.file.pack_all()
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(D/'Utileria_G5.blend'))
if '--render' in sys.argv: bpy.ops.render.render(write_still=True)
