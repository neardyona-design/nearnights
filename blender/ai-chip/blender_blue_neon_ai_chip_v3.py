# Blue Neon AI Chip V3 | Blender 5.x (also supports 4.2+)
# Open this file in Text Editor and press Alt+P. Creates a NEW scene.
# F12 renders. Start at 25%; set resolution to 100% for 6000 x 4000.
# No external assets, no automatic saving, no deletion of existing objects.
import bpy
import math
import random
from mathutils import Vector

RENDER_PERCENT = 25
RENDER_ENGINE = 'CYCLES'  # Change to 'EEVEE' for faster preview if needed.
SAMPLES = 32 if RENDER_PERCENT < 100 else 96
rng = random.Random(117)
scene = bpy.data.scenes.new('AI Chip V3 | Midnight Silicon')
if bpy.context.window is not None:
    bpy.context.window.scene = scene


def collection(name):
    col = bpy.data.collections.new(name)
    scene.collection.children.link(col)
    return col

board_col = collection('01 | PCB and substrate')
chip_col = collection('02 | Processor package')
pin_col = collection('03 | Contacts and solder')
trace_col = collection('04 | Routed copper and data signals')
component_col = collection('05 | Surface mount electronics')
light_col = collection('06 | Studio lighting and camera')


def material(name, rgb, metal=0, rough=.4, emission=None, strength=0, grain=0, scale=160):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*rgb, 1)
    m.use_nodes = True
    nt = m.node_tree
    bs = nt.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value = (*rgb, 1)
    bs.inputs['Metallic'].default_value = metal
    bs.inputs['Roughness'].default_value = rough
    if emission:
        socket = bs.inputs.get('Emission Color')
        if socket is None:
            socket = bs.inputs.get('Emission')
        if socket is not None:
            socket.default_value = (*emission, 1)
        s = bs.inputs.get('Emission Strength')
        if s is not None:
            s.default_value = strength
    if grain:
        tex = nt.nodes.new('ShaderNodeTexNoise')
        tex.inputs['Scale'].default_value = scale
        tex.inputs['Detail'].default_value = 2.0
        coords = nt.nodes.new('ShaderNodeTexCoord')
        nt.links.new(coords.outputs['Object'], tex.inputs['Vector'])
        bump = nt.nodes.new('ShaderNodeBump')
        bump.inputs['Strength'].default_value = grain
        bump.inputs['Distance'].default_value = .012
        nt.links.new(tex.outputs['Fac'], bump.inputs['Height'])
        nt.links.new(bump.outputs['Normal'], bs.inputs['Normal'])
    return m

pcb = material('Midnight navy solder mask', (.008,.018,.032), .2,.43, grain=.13,scale=95)
substrate = material('Dark ceramic laminate',(.009,.014,.022),.15,.37,grain=.12)
black = material('Fine textured silicon package',(.017,.024,.035),.36,.37,grain=.17,scale=130)
metal = material('Brushed gunmetal frame',(.095,.135,.185),.86,.25,grain=.1,scale=230)
edge = material('Machined bright edge',(.26,.35,.43),.92,.23)
contact = material('Palladium contacts',(.31,.24,.13),.83,.3)
copper = material('Subtle blue copper traces',(.035,.085,.13),.73,.35)
muted = material('Deep etched traces',(.018,.04,.066),.65,.44)
cyan = material('Active cyan data',(.015,.16,.23),.32,.27,(.018,.48,1),2.3)
blue = material('Low intensity signal',(.012,.055,.12),.3,.32,(.008,.16,.6),.7)
die = material('Silicon die',(.021,.053,.09),.71,.23,grain=.13,scale=190)
die2 = material('Die lithography',(.045,.105,.17),.69,.26)
ceramic = material('SMT ceramic',(.15,.17,.19),.15,.48)
resin = material('SMT black resin',(.011,.017,.024),.12,.42)

# Explicit mesh coordinates; avoids Object Mode / operator context failures.
CUBE_FACES = [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]

def box(name, pos, dims, mat, col, bevel=0):
    x,y,z=(d/2 for d in dims)
    v=[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)]
    mesh=bpy.data.meshes.new(name+' mesh'); mesh.from_pydata(v,[],CUBE_FACES); mesh.update()
    ob=bpy.data.objects.new(name,mesh); col.objects.link(ob); ob.location=pos
    mesh.materials.append(mat)
    if bevel:
        mod=ob.modifiers.new('Precision bevel','BEVEL'); mod.width=bevel; mod.segments=3
        mod=ob.modifiers.new('Weighted normals','WEIGHTED_NORMAL')
    return ob


def lines(name, paths, mat, radius, col):
    if not paths: return
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; cu.resolution_u=1
    cu.bevel_depth=radius; cu.bevel_resolution=2; cu.use_fill_caps=True
    for path in paths:
        sp=cu.splines.new('POLY'); sp.points.add(len(path)-1)
        for p, xyz in zip(sp.points,path): p.co=(*xyz,1)
    ob=bpy.data.objects.new(name,cu); col.objects.link(ob); cu.materials.append(mat)
    return ob


def rect(cx,cy,z,hx,hy):
    return [(cx-hx,cy-hy,z),(cx+hx,cy-hy,z),(cx+hx,cy+hy,z),(cx-hx,cy+hy,z),(cx-hx,cy-hy,z)]

# Chip positioned a little right of center, not against the edge.
CX,CY=1.65,.65
box('PCB base',(0,0,-.16),(30,25,.32),pcb,board_col,.045)
box('Processor interposer',(CX,CY,.11),(3.9,3.9,.22),substrate,chip_col,.055)
box('Lower package',(CX,CY,.27),(3.58,3.58,.22),black,chip_col,.065)
box('Metal heat spreader',(CX,CY,.46),(3.34,3.34,.24),metal,chip_col,.07)
box('Inset silicon carrier',(CX,CY,.60),(2.87,2.87,.095),black,chip_col,.035)
box('Silicon die face',(CX,CY,.666),(2.49,2.49,.057),die,chip_col,.025)
lines('Machined perimeter highlights',[rect(CX,CY,.589,1.56,1.56)],edge,.013,chip_col)
lines('Cyan perimeter signal',[rect(CX,CY,.655,1.31,1.31)],cyan,.014,chip_col)
lines('Inner lithography border',[rect(CX,CY,.700,1.12,1.12)],die2,.013,chip_col)
# 16 segmented blocks on the die, with fine internal metal tracks.
for ix in range(4):
    for iy in range(4):
        x=CX+(ix-1.5)*.53; y=CY+(iy-1.5)*.53
        box('Die tile %d-%d'%(ix,iy),(x,y,.705),(.485,.485,.018),die2 if (ix+iy)%3==0 else die,chip_col,.009)
        ps=[]
        for j in range(8):
            off=-.185+j*.052
            if (ix+iy)%2: ps.append([(x-.185,y+off,.719),(x+.185,y+off,.719)])
            else: ps.append([(x+off,y-.185,.719),(x+off,y+.185,.719)])
        lines('Die fine tracks %d-%d'%(ix,iy),ps,copper,.006,chip_col)
# Thin cross-lanes, not a large glowing square.
lines('Die active data lanes', [[(CX-1.1,CY,.72),(CX+1.1,CY,.72)],[(CX,CY-1.1,.72),(CX,CY+1.1,.72)]],blue,.01,chip_col)

# 88 board routes (22 per side), aligned with physical pad positions.
# Local side coordinates: s is outward, t is tangential.
sides=[((1,0),(0,1)),((-1,0),(0,-1)),((0,1),(-1,0)),((0,-1),(1,0))]
bright_paths=[]; quiet_paths=[]; deep_paths=[]; active_paths=[]; faint_paths=[]
for side,(n,t) in enumerate(sides):
    def pt(s,u,z): return (CX+n[0]*s+t[0]*u,CY+n[1]*s+t[1]*u,z)
    for i in range(22):
        u=(i-10.5)*.151
        pos=pt(1.99,u,.045)
        dims=(.32,.087,.07) if n[0] else (.087,.32,.07)
        box('Contact %d-%02d'%(side,i),pos,dims,contact,pin_col,.014)
        # Outward fanout: parallel angled tracks with layered staggered lengths.
        d=(i-10.5)*.105
        s1=2.36+abs(i-10.5)*.038
        s2=s1+abs(d)
        end=4.2+(i%5)*.29+rng.uniform(.05,.8)
        a=pt(2.12,u,.013); b=pt(s1,u,.013); c=pt(s2,u+d,.013); e=pt(end,u+d,.013)
        path=[a,b,c,e]
        # Keep left copy space darker, but avoid completely blank background.
        quiet=(side==1 or side==2)
        (deep_paths if quiet and i%3 else quiet_paths).append(path)
        if i%4==0 and (not quiet or i%8==0):
            active_paths.append([a,b,c,pt(min(end,s2+1.25),u+d,.023)])
        elif i%3==0:
            faint_paths.append([pt(s2+.05,u+d,.021),pt(min(end,s2+.7),u+d,.021)])
        # Small circular solder vias as rings, not floating spheres.
        if i%2==0:
            vx,vy,_=e
            ring=[(vx+.055*math.cos(k*math.tau/20),vy+.055*math.sin(k*math.tau/20),.025) for k in range(21)]
            bright_paths.append(ring)
lines('Etched background routes',deep_paths,muted,.011,trace_col)
lines('Copper signal routes',quiet_paths,copper,.012,trace_col)
lines('Cyan active route segments',active_paths,cyan,.011,trace_col)
lines('Faint signal segments',faint_paths,blue,.01,trace_col)
lines('Solder vias',bright_paths,contact,.012,trace_col)

# Discrete electronics. Deliberate rows leave the left copy area quiet.
def smd(name,x,y,rot,size,body):
    length,width,height=size
    # Dimensions/offset along selected mounting orientation.
    dims=(length,width,height) if rot==0 else (width,length,height)
    box(name+' body',(x,y,height/2+.018),dims,body,component_col,.012)
    for sign in [-1,1]:
        off=sign*length*.43
        dx,dy=(off,0) if rot==0 else (0,off)
        dims2=(length*.19,width*1.08,height*.8) if rot==0 else (width*1.08,length*.19,height*.8)
        box(name+' terminal',(x+dx,y+dy,height*.4+.016),dims2,edge,component_col,.008)

for row in range(4):
    for j in range(10):
        x=CX-2.45+j*.53; y=CY+(2.9+row*.36)*(1 if row%2==0 else -1)
        # Use fewer components near the central fanout: place in the outer corners.
        if abs(x-CX)<1.7 and row<2: continue
        smd('SMT %d-%d'%(row,j),x,y,0,(.25,.13,.10),ceramic if j%3==0 else resin)
for j in range(8):
    smd('East SMT %d'%j,CX+3.7+(j%2)*.55,CY+(j//2-1.5)*.8,1,(.32,.15,.12),resin)
# Sparse etched board marks, especially in the negative-space half.
for j in range(11):
    x=-7.8+j*.72; y=-3.9+(j%3)*.24
    lines('Subtle PCB registration %d'%j,[[(x,y,.01),(x+.33,y,.01),(x+.48,y+.15,.01)]],muted,.009,board_col)

# Controlled studio light, rather than lighting the whole ground bright blue.
world=bpy.data.worlds.new('Midnight studio'); world.use_nodes=True
world.node_tree.nodes.get('Background').inputs['Color'].default_value=(.04,.07,.12,1)
world.node_tree.nodes.get('Background').inputs['Strength'].default_value=.22
scene.world=world

def aim(obj,target): obj.rotation_euler=(Vector(target)-obj.location).to_track_quat('-Z','Y').to_euler()

def area(name,loc,target,power,color,size,size_y):
    data=bpy.data.lights.new(name,'AREA'); data.energy=power; data.color=color; data.shape='RECTANGLE'; data.size=size; data.size_y=size_y
    ob=bpy.data.objects.new(name,data); light_col.objects.link(ob); ob.location=loc; aim(ob,target)
    return ob
area('Large soft key',(-2,-4,7),(CX,CY,0),700,(.66,.8,1),5,3)
area('Cold rim strip',(5,4,4),(CX,CY,.3),1050,(.22,.55,1),4,1.1)
area('Neutral edge reflection',(5,-5,2.7),(CX,CY,.3),420,(.8,.9,1),2.5,.7)
area('Subtle left gradient',(-5,3,5),(-4,0,0),220,(.25,.43,.8),5,4)
camdata=bpy.data.cameras.new('Product camera'); cam=bpy.data.objects.new('Product camera',camdata); light_col.objects.link(cam)
cam.location=(4,-9,12); aim(cam,(0,0,.05)); camdata.type='ORTHO'; camdata.ortho_scale=10.9; scene.camera=cam
# Keep all critical PCB detail crisp, without excessive depth of field.
camdata.dof.use_dof=False

scene.render.engine='CYCLES' if RENDER_ENGINE=='CYCLES' else 'BLENDER_EEVEE'
if scene.render.engine=='CYCLES':
    scene.cycles.device='CPU'; scene.cycles.samples=SAMPLES; scene.cycles.use_denoising=True
scene.render.resolution_x=6000; scene.render.resolution_y=4000; scene.render.resolution_percentage=RENDER_PERCENT
scene.render.image_settings.file_format='PNG'; scene.render.image_settings.color_mode='RGB'; scene.render.film_transparent=False
scene.render.filepath='//midnight_silicon_v3.png'
try:
    scene.view_settings.view_transform='AgX'
except Exception: pass
# Blender 5.x compositor node group; failure here does not prevent rendering.
try:
    if bpy.app.version >= (5,0,0):
        tree=bpy.data.node_groups.new('Midnight Silicon | Soft glow','CompositorNodeTree')
        tree.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
        scene.compositing_node_group=tree
        output=tree.nodes.new('NodeGroupOutput')
    else:
        scene.use_nodes=True; tree=scene.node_tree; tree.nodes.clear(); output=tree.nodes.new('CompositorNodeComposite')
    source=tree.nodes.new('CompositorNodeRLayers'); source.scene=scene
    glare=tree.nodes.new('CompositorNodeGlare'); glare.glare_type='FOG_GLOW'; glare.quality='HIGH'
    for key,value in [('Threshold',1.15),('Strength',.28)]:
        s=glare.inputs.get(key)
        if s is not None: s.default_value=value
    source.location=(-320,0); glare.location=(-80,0); output.location=(180,0)
    tree.links.new(source.outputs['Image'],glare.inputs['Image']); tree.links.new(glare.outputs['Image'],output.inputs['Image'])
    scene.render.use_compositing=True
except Exception as exc:
    scene.render.use_compositing=False
    print('Optional glow skipped:',exc)
print('V3 ready. New scene created. F12 = render. Set resolution to 100% for 6000 x 4000.')
