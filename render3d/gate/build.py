"""FIT gate hero: renders the moving vehicles (RGBA, shadows in alpha) for compositing over the still gate plate.
Usage: python3 build.py --layout layout.json --out frames --frames 480 --w 2752 --h 1536 --samples 24 --only 0,20,40
Poses come from poses.json (made by the traffic choreography script: keep-left paths, speeds, stops, collision-checked)."""
import argparse, json, math, os, sys
import bpy, bmesh
from mathutils import Matrix, Vector
ap = argparse.ArgumentParser()
ap.add_argument('--layout', default='layout.json'); ap.add_argument('--out', default='frames')
ap.add_argument('--frames', type=int, default=480); ap.add_argument('--w', type=int, default=2752); ap.add_argument('--h', type=int, default=1536)
ap.add_argument('--samples', type=int, default=24); ap.add_argument('--only', default=''); ap.add_argument('--start_deg', type=float, default=0.0)
A = ap.parse_args(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:])
L = json.load(open(A.layout)); POSES = json.load(open(L.get('poses', 'poses.json')))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

def hexc(h, a=1.0):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [a]
MATS = {}
def mat(name, col, rough=0.62):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = hexc(col); b.inputs['Roughness'].default_value = rough
    MATS[name] = m; return m
PAL = L['palette']
GLASS = mat('glass', PAL['glass'], 0.22); TYRE = mat('tyre', PAL['tyre'], 0.8); DARK = mat('dark', PAL['chassis'], 0.7); LAMP = mat('lamp', PAL['lamp'], 0.4)

class B:
    def __init__(s, body): s.bm = bmesh.new(); s.mats = [body, GLASS, TYRE, DARK, LAMP]
    def box(s, x0, x1, y0, y1, z0, z1, mi=0):
        v = [s.bm.verts.new(p) for p in ((x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1))]
        for q in ((0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)): s.bm.faces.new([v[i] for i in q]).material_index = mi
    def prism(s, prof, y0, y1, mi=0):   # side profile (x,z) counter-clockwise seen from -y, extruded across the width
        a = [s.bm.verts.new((x, y0, z)) for x, z in prof]; b = [s.bm.verts.new((x, y1, z)) for x, z in prof]; n = len(prof)
        s.bm.faces.new(a).material_index = mi; s.bm.faces.new(b[::-1]).material_index = mi
        for i in range(n): s.bm.faces.new([a[(i+1) % n], a[i], b[i], b[(i+1) % n]]).material_index = mi
    def wheel(s, x, y, r, w):
        m = Matrix.Translation((x, y, r)) @ Matrix.Rotation(math.pi / 2, 4, 'X')
        g = bmesh.ops.create_cone(s.bm, cap_ends=True, segments=20, radius1=r, radius2=r, depth=w, matrix=m)
        for f in {f for v in g['verts'] for f in v.link_faces}: f.material_index = 2
    def axle(s, x, W, r=0.5, w=0.32, dual=False):
        for sy in (-1, 1):
            s.wheel(x, sy * (W / 2 - w / 2 - 0.02), r, w)
            if dual: s.wheel(x, sy * (W / 2 - 1.5 * w - 0.06), r, w)
    def done(s, name, bevel=0.05):
        bmesh.ops.recalc_face_normals(s.bm, faces=s.bm.faces)
        me = bpy.data.meshes.new(name); s.bm.to_mesh(me); s.bm.free()
        o = bpy.data.objects.new(name, me); sc.collection.objects.link(o)
        for m in s.mats: me.materials.append(m)
        md = o.modifiers.new('bev', 'BEVEL'); md.width = bevel; md.segments = 2; md.limit_method = 'ANGLE'; md.angle_limit = math.radians(40)
        return o

def car(name, col):
    b = B(mat('c_' + col, PAL[col])); W = 1.8
    b.prism([(-0.9,0.28),(3.5,0.28),(3.5,0.72),(2.55,0.88),(-0.9,0.9)], -W/2, W/2)
    b.prism([(-0.75,0.88),(2.45,0.88),(1.7,1.4),(-0.2,1.4)], -W/2+0.1, W/2-0.1, 1)
    b.box(-0.22, 1.72, -W/2+0.14, W/2-0.14, 1.38, 1.46)
    b.box(3.44, 3.52, -W/2+0.12, -W/2+0.5, 0.52, 0.68, 4); b.box(3.44, 3.52, W/2-0.5, W/2-0.12, 0.52, 0.68, 4)
    b.axle(0, W, 0.32, 0.22); b.axle(2.6, W, 0.32, 0.22); return b.done(name, 0.06)
def van(name, col):
    b = B(mat('c_' + col, PAL[col])); W = 2.0
    b.prism([(-1.0,0.32),(4.6,0.32),(4.6,1.0),(4.05,1.25),(3.5,2.4),(-1.0,2.4)], -W/2, W/2)
    b.prism([(3.42,1.3),(4.12,1.28),(3.6,2.26),(3.42,2.26)], -W/2-0.015, W/2+0.015, 1)
    b.prism([(4.06,1.28),(4.11,1.27),(3.57,2.3),(3.52,2.3)], -W/2+0.1, W/2-0.1, 1)
    b.axle(0, W, 0.36, 0.24); b.axle(3.4, W, 0.36, 0.24); return b.done(name, 0.07)
def pickup(name, col):
    b = B(mat('c_' + col, PAL[col])); W = 1.9
    b.prism([(-1.1,0.4),(4.2,0.4),(4.2,0.95),(3.2,1.08),(-1.1,1.08)], -W/2, W/2)
    b.prism([(0.75,1.08),(3.1,1.08),(2.45,1.74),(0.85,1.74)], -W/2+0.08, W/2-0.08, 1)
    b.box(0.82, 2.48, -W/2+0.12, W/2-0.12, 1.72, 1.8)
    b.box(-1.0, 0.62, -W/2+0.12, W/2-0.12, 1.02, 1.1, 3)
    b.axle(0, W, 0.4, 0.26); b.axle(3.2, W, 0.4, 0.26); return b.done(name, 0.06)
def cab(b, x0, x1, W, H, z0=0.95):
    b.prism([(x0,z0),(x1,z0),(x1,z0+0.95),(x1-0.12,H),(x0,H)], -W/2, W/2)
    b.prism([(x1-0.02,z0+1.0),(x1+0.03,z0+1.0),(x1-0.1,H-0.28),(x1-0.15,H-0.28)], -W/2+0.14, W/2-0.14, 1)   # windscreen
    b.box(x1-1.25, x1-0.3, -W/2-0.015, W/2+0.015, z0+1.0, H-0.3, 1)                                           # side windows
    b.box(x1, x1+0.06, -W/2+0.1, -W/2+0.55, z0+0.2, z0+0.42, 4); b.box(x1, x1+0.06, W/2-0.55, W/2-0.1, z0+0.2, z0+0.42, 4)
    b.box(x1-0.15, x1+0.08, -W/2, W/2, z0-0.45, z0-0.05, 3)                                                   # bumper
def tractor(name, col):
    b = B(mat('c_' + col, PAL[col])); W = 2.5
    b.box(-0.8, 3.0, -0.45, 0.45, 0.62, 0.98, 3); cab(b, 2.9, 5.1, W, 3.2)
    b.box(-0.2, 1.0, -0.6, 0.6, 0.98, 1.12, 3)
    b.axle(3.7, W, 0.52, 0.3); b.axle(0, W, 0.52, 0.3, True); b.axle(-0.0 + 1.3, W, 0.52, 0.3, True) if False else None
    return b.done(name, 0.07)
def trailer(name, col):
    b = B(mat('c_' + col, PAL[col])); W = 2.5; x0, x1 = -2.2, 8.4
    b.box(x0, x1, -W/2, W/2, 1.25, 3.9)
    for k in range(17):                                             # corrugation ribs on both sides and the roof
        x = x0 + 0.35 + k * (x1 - x0 - 0.7) / 16
        b.box(x-0.07, x+0.07, -W/2-0.035, W/2+0.035, 1.33, 3.82); b.box(x-0.07, x+0.07, -W/2+0.1, W/2-0.1, 3.9, 3.935)
    b.box(x0-0.04, x0, -W/2+0.12, -0.03, 1.35, 3.8); b.box(x0-0.04, x0, 0.03, W/2-0.12, 1.35, 3.8)   # rear doors
    b.box(x0+0.1, x1-0.3, -0.5, 0.5, 0.95, 1.25, 3)
    b.box(5.2, 5.35, -0.8, -0.65, 0.2, 0.95, 3); b.box(5.2, 5.35, 0.65, 0.8, 0.2, 0.95, 3)           # landing legs
    b.axle(0.65, W, 0.5, 0.3, True); b.axle(-0.65, W, 0.5, 0.3, True); return b.done(name, 0.05)
def tipper(name, col):
    b = B(mat('c_' + col, PAL[col])); W = 2.5
    b.box(-1.7, 4.3, -0.5, 0.5, 0.62, 1.0, 3); cab(b, 4.2, 6.3, W, 2.95)
    b.prism([(-1.7,1.05),(3.95,1.05),(3.95,2.75),(4.7,3.1),(3.8,3.1),(3.8,2.6),(-1.55,2.6),(-1.55,2.45),(-1.7,2.45)], -W/2, W/2)   # dump body with cab guard
    b.box(-1.5, 3.75, -W/2+0.12, W/2-0.12, 2.3, 2.52, 3)                                                                              # load
    for k in range(5):
        x = -1.2 + k * 1.15; b.box(x-0.06, x+0.06, -W/2-0.04, W/2+0.04, 1.1, 2.55)
    b.axle(4.6, W, 0.52, 0.3); b.axle(0.65, W, 0.52, 0.3, True); b.axle(-0.65, W, 0.52, 0.3, True); return b.done(name, 0.06)
MAKE = dict(car=car, van=van, pickup=pickup, tractor=tractor, tipper=tipper)
OBJ = []
for i in POSES:
    o = MAKE[i['kind']](i['name'], i['colour']); t = trailer(i['name'] + '_tr', L.get('trailer_colour', 'white')) if i.get('trailer') else None
    OBJ.append((i, o, t))

# ground: shadow catcher only
me = bpy.data.meshes.new('ground'); bm = bmesh.new(); g = L.get('ground', [-260, 140, -90, 330])
bm.faces.new([bm.verts.new(p) for p in ((g[0], g[2], 0), (g[1], g[2], 0), (g[1], g[3], 0), (g[0], g[3], 0))]); bm.to_mesh(me); bm.free()
go = bpy.data.objects.new('ground', me); sc.collection.objects.link(go); go.is_shadow_catcher = True
# camera, matched to the plate
cam = bpy.data.cameras.new('cam'); co = bpy.data.objects.new('cam', cam); sc.collection.objects.link(co); sc.camera = co
R = Matrix(L['R']); M = (R.transposed() @ Matrix(((1, 0, 0), (0, -1, 0), (0, 0, -1)))).to_4x4(); M.translation = Vector(L['C']); co.matrix_world = M
cam.sensor_fit = 'HORIZONTAL'; cam.sensor_width = 36.0; cam.lens = 36.0 * L['f'] / L['W']; cam.clip_start = 5; cam.clip_end = 2000
# light
sd = bpy.data.lights.new('sun', 'SUN'); so = bpy.data.objects.new('sun', sd); sc.collection.objects.link(so)
az, el = math.radians(L['sun_az']), math.radians(L['sun_el'])   # az: direction the light comes FROM, degrees from +x towards +y
d = Vector((-math.cos(el) * math.cos(az), -math.cos(el) * math.sin(az), -math.sin(el)))
so.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); sd.energy = L.get('sun_energy', 3.2); sd.angle = math.radians(L.get('sun_soft', 5.0)); sd.color = hexc(L.get('sun_col', '#FFE9CF'))[:3]
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = hexc(L.get('sky_col', '#E9E6F2')); bg.inputs[1].default_value = L.get('sky_energy', 1.1)
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = A.samples; sc.cycles.use_denoising = True
try: sc.cycles.denoiser = 'OPENIMAGEDENOISE'
except Exception: pass
sc.cycles.max_bounces = 3; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 2
sc.render.film_transparent = True; sc.render.resolution_x = A.w; sc.render.resolution_y = A.h; sc.render.resolution_percentage = 100
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.image_settings.compression = 60
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'; sc.render.threads_mode = 'AUTO'
os.makedirs(A.out, exist_ok=True)
NF = len(POSES[0]['poses'])
todo = [int(x) for x in A.only.split(',') if x != ''] if A.only else range(A.frames)
def place(o, p, show):
    o.hide_render = not show; o.location = (p[0], p[1], 0.0); o.rotation_euler = (0, 0, p[2])
for f in todo:
    k = f % NF
    for i, o, t in OBJ:
        place(o, i['poses'][k], i['ok'][k])
        if t: place(t, i['trailer'][k], i['ok'][k])
    sc.render.filepath = os.path.join(A.out, f'f{f:04d}.png'); bpy.ops.render.render(write_still=True); print('rendered', f, flush=True)
