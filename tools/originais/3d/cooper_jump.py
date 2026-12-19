"""Cena 3D (Blender/Cycles, grátis): o 727 de noite sobre as nuvens, escada traseira em baixo, o homem salta.
Uso: blender -b --python cooper_jump.py -- OUT_DIR [FRAMES] [SAMPLES] [RES_X]"""
import bpy, math, random, sys
from mathutils import Vector
argv = sys.argv[sys.argv.index('--') + 1:]
OUT = argv[0]; NF = int(argv[1]) if len(argv) > 1 else 240
SAMPLES = int(argv[2]) if len(argv) > 2 else 16; RX = int(argv[3]) if len(argv) > 3 else 540
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.render.engine = 'CYCLES'; S.cycles.device = 'CPU'; S.cycles.samples = SAMPLES
S.cycles.use_denoising = True; S.cycles.max_bounces = 4
S.render.resolution_x = RX; S.render.resolution_y = int(RX * 16 / 9)
S.render.fps = 30; S.frame_start = 1; S.frame_end = NF
S.render.image_settings.file_format = 'PNG'; S.render.filepath = OUT + '/f_'
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'

def mat(name, col, rough=0.5, metal=0.0, emit=None, es=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if emit:
        b.inputs['Emission Color'].default_value = (*emit, 1); b.inputs['Emission Strength'].default_value = es
    return m

def obj(o, m, parent=None, smooth=True):
    o.data.materials.append(m)
    if smooth:
        for p in o.data.polygons: p.use_smooth = True
    if parent: o.parent = parent
    return o

# --- céu ---
W = bpy.data.worlds.new('w'); S.world = W; W.use_nodes = True
nt = W.node_tree; bg = nt.nodes['Background']
grad = nt.nodes.new('ShaderNodeTexGradient'); grad.gradient_type = 'LINEAR'
tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping')
mp.inputs['Rotation'].default_value = (0, math.radians(90), 0)
ramp = nt.nodes.new('ShaderNodeValToRGB')
ramp.color_ramp.elements[0].color = (0.004, 0.008, 0.025, 1)
ramp.color_ramp.elements[1].color = (0.03, 0.06, 0.13, 1)
nt.links.new(tc.outputs['Generated'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], grad.inputs['Vector'])
nt.links.new(grad.outputs['Fac'], ramp.inputs['Fac']); nt.links.new(ramp.outputs['Color'], bg.inputs['Color'])
bg.inputs['Strength'].default_value = 1.0

# estrelas
star_m = mat('star', (1, 1, 1), emit=(1, 0.97, 0.9), es=6)
for i in range(160):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=random.uniform(0.04, 0.10),
        location=(random.uniform(-60, 60), random.uniform(60, 90), random.uniform(4, 40)))
    obj(bpy.context.object, star_m, smooth=False)

# lua
bpy.ops.mesh.primitive_uv_sphere_add(radius=6, location=(-6, 75, 14))
obj(bpy.context.object, mat('moon', (1, 0.95, 0.85), emit=(1, 0.95, 0.82), es=4))
bpy.ops.object.light_add(type='SUN', location=(0, 0, 10))
sun = bpy.context.object; sun.data.energy = 1.6; sun.data.color = (0.7, 0.8, 1.0)
sun.rotation_euler = (math.radians(60), 0, math.radians(160)); sun.data.angle = math.radians(2)
bpy.ops.object.light_add(type='SUN', location=(0, 0, 10))
fill = bpy.context.object; fill.data.energy = 0.25; fill.data.color = (0.5, 0.6, 1.0)
fill.rotation_euler = (math.radians(-40), 0, math.radians(20))

# --- nuvens (mar de nuvens estilizado) ---
cloud_m = mat('cloud', (0.32, 0.38, 0.52), rough=1.0)
bpy.ops.mesh.primitive_plane_add(size=260, location=(0, 40, -24))
sea = bpy.context.object
bpy.ops.object.modifier_add(type='SUBSURF'); sea.modifiers[-1].levels = 6; sea.modifiers[-1].subdivision_type = 'SIMPLE'
tex = bpy.data.textures.new('cl', 'CLOUDS'); tex.noise_scale = 6; tex.noise_depth = 2
d = sea.modifiers.new('d', 'DISPLACE'); d.texture = tex; d.strength = 4.5
obj(sea, cloud_m)
puff_m = mat('puff', (0.42, 0.48, 0.62), rough=1.0)
for i in range(70):
    x = random.uniform(-70, 70); y = random.uniform(-6, 80); r = random.uniform(1.5, 4.5)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=r, location=(x, y, -22 + random.uniform(0, 2)))
    p = bpy.context.object; p.scale = (random.uniform(1.2, 2.2), random.uniform(0.9, 1.4), 0.6)
    obj(p, puff_m)

# --- 727 ---
body_m = mat('body', (0.78, 0.80, 0.83), rough=0.35, metal=0.6)
stripe_m = mat('stripe', (0.55, 0.06, 0.05), rough=0.4)
dark_m = mat('dark', (0.05, 0.05, 0.06), rough=0.6)
win_m = mat('win', (1, 0.75, 0.4), emit=(1, 0.72, 0.38), es=8)
red_m = mat('beacon', (1, 0.05, 0.02), emit=(1, 0.05, 0.02), es=0)
PL = bpy.data.objects.new('plane', None); bpy.context.collection.objects.link(PL)
L = 12.0  # comprimento da fuselagem
bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=0.62, depth=L, rotation=(0, math.radians(90), 0))
obj(bpy.context.object, body_m, PL)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.62, location=(L / 2, 0, 0)); n = bpy.context.object
n.scale = (2.0, 1, 0.92); obj(n, body_m, PL)
bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=0.62, radius2=0.18, depth=3.2,
    location=(-L / 2 - 1.6, 0, 0.18), rotation=(0, math.radians(-90), 0))
obj(bpy.context.object, body_m, PL)
bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=0.635, depth=L, rotation=(0, math.radians(90), 0))
st = bpy.context.object; st.scale = (1, 1, 0.12); st.location.z = -0.05; obj(st, stripe_m, PL)
for i in range(22):  # janelas
    bpy.ops.mesh.primitive_cube_add(size=1, location=(L / 2 - 1.6 - i * 0.42, -0.6, 0.22))
    w = bpy.context.object; w.scale = (0.13, 0.05, 0.1); obj(w, win_m, PL, smooth=False)
bpy.ops.mesh.primitive_cube_add(size=1, location=(L / 2 + 0.8, -0.38, 0.28))  # cockpit
c = bpy.context.object; c.scale = (0.5, 0.3, 0.12); obj(c, dark_m, PL, smooth=False)

def wing(span, chord, x, z, sweep, dihed=0, thick=0.12, side=1):
    bpy.ops.mesh.primitive_cube_add(size=1)
    w = bpy.context.object
    for v in w.data.vertices:
        t = (v.co.y + 0.5)  # 0 raiz, 1 ponta
        v.co.y = side * t * span
        c = chord * (1 - 0.55 * t)
        v.co.x = x - sweep * t * span + (v.co.x * c)
        v.co.z = z + v.co.z * thick * (1 - 0.5 * t) + dihed * t * span
    return obj(w, body_m, PL, smooth=False)
for s in (1, -1):
    wing(7.0, 2.6, 0.2, -0.35, 0.55, dihed=0.05, side=s)
    wing(2.4, 1.1, -L / 2 - 2.4, 2.15, 0.5, thick=0.08, side=s)  # estabilizador em T
# deriva vertical
bpy.ops.mesh.primitive_cube_add(size=1); f = bpy.context.object
for v in f.data.vertices:
    t = v.co.z + 0.5
    v.co.z = 0.4 + t * 1.8; c = 2.6 * (1 - 0.5 * t)
    v.co.x = -L / 2 - 0.9 - t * 1.4 + v.co.x * c; v.co.y *= 0.12
obj(f, body_m, PL, smooth=False)
# 3 motores traseiros
for (y, z) in ((0.95, 0.25), (-0.95, 0.25), (0, 1.0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.34, depth=1.9,
        location=(-L / 2 + 0.6, y, z), rotation=(0, math.radians(90), 0))
    obj(bpy.context.object, body_m, PL)
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.26, depth=0.05,
        location=(-L / 2 + 1.56, y, z), rotation=(0, math.radians(90), 0))
    obj(bpy.context.object, dark_m, PL)
# escada traseira (airstair) em baixo da cauda
bpy.ops.mesh.primitive_cube_add(size=1); stair = bpy.context.object
stair.scale = (2.3, 0.55, 0.06); stair.location = (-L / 2 - 2.0, 0, -0.95)
stair.rotation_euler = (0, math.radians(-28), 0); obj(stair, dark_m, PL, smooth=False)
# luzes de navegação/beacon
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.12, location=(0, 0, -0.66)); bea = bpy.context.object; obj(bea, red_m, PL)
bpy.ops.object.light_add(type='POINT', location=(0, 0, -0.9)); bl = bpy.context.object; bl.parent = PL
bl.data.color = (1, 0.1, 0.05); bl.data.shadow_soft_size = 0.2
bpy.ops.object.light_add(type='POINT', location=(-L / 2 - 2.6, 0, -1.4)); sl = bpy.context.object; sl.parent = PL
sl.data.color = (1, 0.8, 0.55); sl.data.energy = 60; sl.data.shadow_soft_size = 0.3
for s, col in ((1, (0.1, 1, 0.2)), (-1, (1, 0.05, 0.05))):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.1, location=(0.2 - 0.55 * 7 * 1, -s * 7.0, -0.15))
    obj(bpy.context.object, mat('nav%d' % s, col, emit=col, es=30), PL); bpy.context.object.scale = (0.5, 0.5, 0.5)

# --- o homem (fato escuro, gabardina, pasta) ---
suit_m = mat('suit', (0.13, 0.11, 0.09), rough=0.7); skin_m = mat('skin', (0.75, 0.55, 0.42), rough=0.6)
case_m = mat('case', (0.2, 0.11, 0.05), rough=0.5)
MAN = bpy.data.objects.new('man', None); bpy.context.collection.objects.link(MAN); MAN.scale = (1.4, 1.4, 1.4)
bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.17, depth=0.75, location=(0, 0, 0.38)); obj(bpy.context.object, suit_m, MAN)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.13, location=(0, 0, 0.88)); obj(bpy.context.object, skin_m, MAN)
bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.15, depth=0.05, location=(0, 0, 0.98)); obj(bpy.context.object, suit_m, MAN)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0.0, -0.24, 0.3)); cs = bpy.context.object
cs.scale = (0.3, 0.08, 0.22); obj(cs, case_m, MAN, smooth=False)
bpy.ops.mesh.primitive_cube_add(size=1, location=(-0.17, 0, 0.5)); pk = bpy.context.object  # mochila paraquedas
pk.scale = (0.12, 0.26, 0.32)
for sgn in (1, -1):
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.055, depth=0.55, location=(0, sgn * 0.09, -0.22)); obj(bpy.context.object, mat('pants%d' % sgn, (0.04, 0.04, 0.05), rough=0.7), MAN)
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.05, depth=0.5, location=(0, sgn * 0.3, 0.55), rotation=(math.radians(sgn * 65), 0, 0)); obj(bpy.context.object, suit_m, MAN)
obj(pk, mat('pack', (0.25, 0.27, 0.18)), MAN, smooth=False)

# --- animação ---
def key(o, f, loc=None, rot=None):
    if loc is not None: o.location = loc; o.keyframe_insert('location', frame=f)
    if rot is not None: o.rotation_euler = rot; o.keyframe_insert('rotation_euler', frame=f)
# avião voa na direção +X devagar (a câmara acompanha)
key(PL, 1, loc=(-4, 0, 0), rot=(math.radians(-3), 0, 0)); key(PL, NF, loc=(10, 0, 0.6), rot=(math.radians(2), 0, 0))
for fc in PL.animation_data.action.fcurves:
    for k in fc.keyframe_points: k.interpolation = 'LINEAR'
# beacon a piscar
for f in range(1, NF + 1, 1):
    on = (f % 30) < 5
    red_m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 60 if on else 0
    red_m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].keyframe_insert('default_value', frame=f)
    bl.data.energy = 120 if on else 0; bl.data.keyframe_insert('energy', frame=f)
# o homem: no fundo da escada, salta a ~45% e cai
J = int(NF * 0.45)
def plane_pos(f): return Vector((-4 + 14 * (f - 1) / (NF - 1), 0, 0.6 * (f - 1) / (NF - 1)))
stair_end = Vector((-L / 2 - 3.0, 0, -1.5))
for f in range(1, J + 1, 4):
    key(MAN, f, loc=plane_pos(f) + stair_end + Vector((0, 0, -0.05)), rot=(0, 0, 0))
key(MAN, J, loc=plane_pos(J) + stair_end, rot=(0, 0, 0))
p0 = plane_pos(J) + stair_end
P = J + 72  # paraquedas abre
def fall(f):
    if f <= J: return plane_pos(f) + stair_end
    if f <= P:
        t = (f - J) / 30
        return p0 + Vector((0.5 * t, 0, -1.2 * t - 1.8 * t * t))
    t = (f - P) / 30; base = fall(P)
    return base + Vector((0.25 * t, 0, -0.9 * t))
for f in range(J + 1, NF + 1, 2):
    t = (f - J) / 30
    tumble = min(f, P) - J
    key(MAN, f, loc=fall(f), rot=(math.radians(0.6 * tumble), math.radians(-1.3 * tumble) if f < P else 0, 0))
# paraquedas
chute_m = mat('chute', (0.9, 0.86, 0.74), rough=0.8, emit=(0.5, 0.55, 0.7), es=0.15)
bpy.ops.mesh.primitive_uv_sphere_add(radius=1.3, segments=32, ring_count=16)
ch = bpy.context.object
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='DESELECT'); bpy.ops.object.mode_set(mode='OBJECT')
for v in ch.data.vertices: v.select = v.co.z < -0.05
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.delete(type='VERT'); bpy.ops.object.mode_set(mode='OBJECT')
obj(ch, chute_m); ch.data.materials[0].use_backface_culling = False
for f in range(1, NF + 1, 2):
    m = fall(f); k = 0 if f < P else min(1, (f - P) / 10)
    ch.scale = (max(k, 0.001),) * 3; ch.keyframe_insert('scale', frame=f)
    ch.location = m + Vector((0, 0, 2.3 * max(k, 0.3))); ch.keyframe_insert('location', frame=f)
line_m = mat('line', (0.8, 0.8, 0.8), rough=0.8)
LINES = []
for a in range(6):
    ang = a * math.pi / 3
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.012, depth=1.0)
    ln = bpy.context.object; obj(ln, line_m, smooth=False); LINES.append((ln, ang))
for f in range(1, NF + 1, 2):
    m = fall(f) + Vector((0, 0, 1.1)); k = 0 if f < P else min(1, (f - P) / 10)
    top0 = fall(f) + Vector((0, 0, 2.3 * max(k, 0.3)))
    for ln, ang in LINES:
        top = top0 + Vector((1.25 * k * math.cos(ang), 1.25 * k * math.sin(ang), 0))
        d = top - m; ln.location = (m + top) / 2
        ln.scale = (1, 1, max(d.length, 0.001) if k > 0 else 0.001)
        ln.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
        ln.keyframe_insert('location', frame=f); ln.keyframe_insert('scale', frame=f); ln.keyframe_insert('rotation_euler', frame=f)
# luz de recorte que acompanha o homem
bpy.ops.object.light_add(type='POINT'); rim = bpy.context.object
rim.data.energy = 25; rim.data.color = (0.6, 0.7, 1.0); rim.data.shadow_soft_size = 1
for f in range(1, NF + 1, 3):
    rim.location = fall(f) + Vector((1.5, 2.5, 1.5)); rim.keyframe_insert('location', frame=f)

# --- câmara ---
bpy.ops.object.camera_add(); cam = bpy.context.object; S.camera = cam
cam.data.lens = 28
tgt = bpy.data.objects.new('tgt', None); bpy.context.collection.objects.link(tgt)
tr = cam.constraints.new('TRACK_TO'); tr.target = tgt; tr.track_axis = 'TRACK_NEGATIVE_Z'; tr.up_axis = 'UP_Y'
def man_at(f):
    return fall(f)
for f in range(1, NF + 1, 3):
    u = f / NF
    if f <= J:   # perto do avião, a câmara desliza para a cauda/escada
        k = f / J
        key(tgt, f, loc=plane_pos(f).lerp(man_at(f) + Vector((1.0, 0, 0.6)), 0.25 + 0.55 * k))
        key(cam, f, loc=plane_pos(f) + Vector((-2 - 4 * k, -15 + 5 * k, -1.2 - 1.0 * k)))
    else:        # segue o homem a cair, o avião afasta-se em cima
        m = man_at(f)
        k = min(1, (f - J) / 40)
        key(tgt, f, loc=m + Vector((0, 0, 0.8 + 1.5 * (f > P))))
        key(cam, f, loc=m + Vector((-1.5, -9.5 - 2 * (f > P), 1.0 + 1.5 * k)))
# brilho (lua, janelas) no compositor
S.use_nodes = True; ct = S.node_tree
bpy.context.view_layer.use_pass_mist = True
W.mist_settings.start = 30; W.mist_settings.depth = 160; W.mist_settings.falloff = 'QUADRATIC'
rl = ct.nodes['Render Layers']; comp = ct.nodes['Composite']
mix = ct.nodes.new('CompositorNodeMixRGB'); mix.inputs[2].default_value = (0.02, 0.04, 0.09, 1)
ct.links.new(rl.outputs['Mist'], mix.inputs['Fac']); ct.links.new(rl.outputs['Image'], mix.inputs[1])
g = ct.nodes.new('CompositorNodeGlare'); g.glare_type = 'FOG_GLOW'; g.quality = 'HIGH'; g.threshold = 0.8; g.size = 8
ct.links.new(mix.outputs['Image'], g.inputs['Image']); ct.links.new(g.outputs['Image'], comp.inputs['Image'])
if len(argv) > 4:
    for f in [int(x) for x in argv[4].split(',')]:
        S.frame_set(f); S.render.filepath = OUT + '/f_%04d.png' % f
        bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
