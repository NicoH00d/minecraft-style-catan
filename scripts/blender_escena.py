"""Construye la escena en Blender y renderiza. Uso: python blender_escena.py <vista> <salida> [ancho alto muestras]
vistas: tablero | cerca | arriba | piezas | figuras | casas | ladron | imanes | loseta:<nombre> | giro | blend"""
import bpy, sys, os, math, random
import numpy as np
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from generar import hexbase, mesh_arrays, lados
import ladron as LAD
from piezas import CAPAS, UNO, IMAN_D, IMAN_H, IMAN_X, IMAN_Z, HUECO_H, PAL, O, AP, R, BASE, JUG, CATALOGO
OUT = os.path.dirname(HERE)
view, salida = sys.argv[1], sys.argv[2]
W, H, S = [int(x) for x in (sys.argv[3:6] or (960, 640, 24))]
PASO = 79.0
MODO = os.environ.get('MODO', 'capas')     # capas = cambio de filamento por altura; uno = un color por pieza

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.unit_settings.system = 'METRIC'; sc.unit_settings.scale_length = .001; sc.unit_settings.length_unit = 'MILLIMETERS'


def lin(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c] + [1]


MAT = {}
def mat(name):
    if name in MAT: return MAT[name]
    m = bpy.data.materials.new('PLA_' + name); m.use_nodes = True; MAT[name] = m
    m.diffuse_color = lin(PAL[name])
    nt = m.node_tree; b = nt.nodes.get('Principled BSDF')
    b.inputs['Base Color'].default_value = lin(PAL[name]); b.inputs['Roughness'].default_value = .48
    bv = nt.nodes.new('ShaderNodeBevel'); bv.samples = 4; bv.inputs['Radius'].default_value = .22
    nt.links.new(bv.outputs['Normal'], b.inputs['Normal'])
    return m


def mesh_from(nombre, recolor=None):
    key = nombre + (('_' + recolor) if recolor else '')
    if key in bpy.data.meshes: return bpy.data.meshes[key]
    d = np.load(f'{OUT}/.voxels/{nombre}.npz'); g = d['g']; cols = [str(c) for c in d['colors']]
    fam = nombre if nombre in CAPAS else nombre.split('_')[0]
    bandas = CAPAS[fam] if MODO == 'capas' else [(0, UNO[fam])]
    if nombre in ('ficha_6', 'ficha_8') and MODO == 'capas': bandas = [(0, 'crema'), (3, 'rojo')]
    cols = [(recolor or JUG['rojo']) if c == 'jugador' else c for _, c in bandas]
    p = np.pad(g, 1); quads, mi = [], []; corte = [z / float(d['esc']) - 1e-6 for z, _ in bandas]
    zmin = 2 * BASE if bool(d['hexbase']) else 0
    for ax in range(3):
        for s in (1, -1):
            nb = np.roll(p, -s, ax); f = (p > 0) & (nb == 0)
            if zmin and ax == 2 and s == -1: f[:, :, zmin + 1] = False
            c = np.argwhere(f)
            if not len(c): continue
            base = c - 1; base = base.copy(); base[:, ax] += (s == 1)
            u, v = [(1, 2), (2, 0), (0, 1)][ax]
            eu = np.eye(3, dtype=int)[u]; ev = np.eye(3, dtype=int)[v]
            q = np.stack([base, base + eu, base + eu + ev, base + ev], 1)
            quads.append(q if s == 1 else q[:, ::-1]); mi.append(np.searchsorted(corte, c[:, 2] - 1, side='right') - 1)
    q = np.concatenate(quads); mi = np.concatenate(mi)
    vv, inv = np.unique(q.reshape(-1, 3), axis=0, return_inverse=True)
    esc = float(d['esc']); vv = vv * esc; vv[:, :2] -= 2 * O * esc; faces = inv.reshape(-1, 4)
    V = vv.tolist(); F = faces.tolist(); M = mi.tolist()
    if zmin:
        bv, bt = mesh_arrays(hexbase(bool(d['flat']))); n = len(V)
        V += bv.tolist(); F += (bt + n).tolist(); M += [0] * len(bt)
    me = bpy.data.meshes.new(key); me.from_pydata(V, [], F)
    for c in cols: me.materials.append(mat(c))
    me.polygons.foreach_set('material_index', M); me.update()
    if view == 'blend':
        import bmesh
        bm = bmesh.new(); bm.from_mesh(me)
        bmesh.ops.dissolve_limit(bm, angle_limit=.01, verts=bm.verts, edges=bm.edges, delimit={'MATERIAL'})
        bm.to_mesh(me); bm.free()
    return me


def col(name):
    c = bpy.data.collections.new(name); sc.collection.children.link(c); return c


def put(c, nombre, x, y, z=0, rot=0, recolor=None):
    if nombre == 'ladron':                                   # 4 partes: cuerpo, cabeza, hacha y base
        for p, m in LAD.partes().items():
            key = 'ladron_' + p
            if key not in bpy.data.meshes:
                v, t = mesh_arrays(m); me = bpy.data.meshes.new(key); me.from_pydata(v.tolist(), [], t.tolist()); me.materials.append(mat('capa')); me.update()
            o = bpy.data.objects.new(key, bpy.data.meshes[key]); o.location = (x, y, z); o.rotation_euler[2] = math.radians(rot); c.objects.link(o)
        return o
    o = bpy.data.objects.new(nombre, mesh_from(nombre, recolor)); o.location = (x, y, z); o.rotation_euler[2] = math.radians(rot)
    c.objects.link(o); return o


# ---------- tablero ----------
def axial(q, r): return PASO * (q + r / 2), -PASO * r * 3 ** .5 / 2
def ring(n):
    if n == 0: return [(0, 0)]
    D = [(1, 0), (1, -1), (0, -1), (-1, 0), (-1, 1), (0, 1)]; q, r = -n, n; out = []
    for d in D:
        for _ in range(n): out.append((q, r)); q += d[0]; r += d[1]
    return out


def tablero(c):
    T = {}
    filas = {-2: ['montana', 'bosque', 'pradera'], -1: ['campo', 'colinas', 'montana', 'bosque'], 0: ['bosque', 'pradera', 'desierto', 'campo', 'colinas'],
             1: ['colinas', 'campo', 'bosque', 'montana'], 2: ['pradera', 'campo', 'pradera']}
    giro = {-2: [0, 0, -60], -1: [0, 0, 0, 60], 0: [60, 0, 0, 0, 0], 1: [0, -60, 0, 0], 2: [0, 0, 60]}
    nums = {-2: [10, 2, 9], -1: [12, 6, 4, 10], 0: [9, 11, None, 3, 8], 1: [8, 3, 4, 5], 2: [5, 6, 11]}
    for r, fila in filas.items():
        q0 = max(-2, -2 - r)
        for k, t in enumerate(fila):
            q = q0 + k; x, y = axial(q, r); a = giro[r][k]; put(c, t, x, y, 0, a); T[q, r] = t
            ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a)); sx, sy = 14 * sa, -14 * ca
            n = nums[r][k]
            put(c, f'ficha_{n}', x + sx, y + sy, BASE, 0) if n else put(c, 'ladron', x + sx, y + sy, BASE, -35)
    ports = ['general', 'trigo', 'mineral', 'general', 'lana', 'general', 'general', 'ladrillo', 'madera']
    used = set(); pi = 0; sea = 0
    dirs = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]
    for i, (q, r) in enumerate(ring(3)):
        x, y = axial(q, r)
        if i % 2 == 0:
            for dq, dr in dirs:
                if (q + dq, r + dr) in T:
                    dx, dy = axial(q + dq, r + dr); a = math.degrees(math.atan2(dy - y, dx - x))
                    t = math.radians(a); vs = [(round(x + R * math.cos(t + s * math.pi / 6)), round(y + R * math.sin(t + s * math.pi / 6))) for s in (-1, 1)]
                    if any(v in used for v in vs): continue
                    used.update(vs); put(c, 'puerto_' + ports[pi], x, y, 0, a - 90); pi += 1; break
            else: raise SystemExit('puerto sin lado libre')
        else:
            put(c, 'mar_ballena' if sea % 3 == 1 else 'mar', x, y, 0, 30 + 60 * [0, 3, 1, 5, 2, 0, 4, 3, 1][sea % 9]); sea += 1
    assert pi == 9 and sea == 9
    def V(q, r, k):
        x, y = axial(q, r); a = math.radians(30 + 60 * k); s = PASO / 3 ** .5
        return x + s * math.cos(a), y + s * math.sin(a)
    def E(q, r, k, j):
        (x0, y0), (x1, y1) = V(q, r, k), V(q, r, k + 1)
        put(c, 'camino', (x0 + x1) / 2, (y0 + y1) / 2, BASE, math.degrees(math.atan2(y1 - y0, x1 - x0)), JUG[j])
    def B(t, q, r, k, j, a=0): put(c, t, *V(q, r, k), BASE, a, JUG[j])
    # rojo
    B('ciudad', -1, 1, 4, 'rojo'); E(-1, 1, 4, 'rojo'); E(-1, 1, 5, 'rojo'); E(-1, 1, 3, 'rojo'); B('poblado', -1, 1, 0, 'rojo'); E(-1, 1, 0, 'rojo')
    # azul
    B('poblado', 1, 0, 4, 'azul'); E(1, 0, 4, 'azul'); E(1, 0, 5, 'azul'); B('ciudad', 1, 0, 0, 'azul'); E(1, 0, 0, 'azul'); E(1, 1, 0, 'azul')
    # blanco
    B('poblado', 0, -1, 2, 'blanco'); E(0, -1, 2, 'blanco'); E(0, -1, 3, 'blanco'); B('poblado', 0, -1, 4, 'blanco'); E(0, -1, 1, 'blanco'); E(0, -1, 0, 'blanco'); B('ciudad', 0, -1, 0, 'blanco')
    # naranja
    B('ciudad', -2, 0, 5, 'naranja'); E(-2, 0, 0, 'naranja'); E(-2, 0, 5, 'naranja'); B('poblado', -2, 0, 1, 'naranja'); E(-2, 0, 1, 'naranja'); E(-2, 0, 4, 'naranja')


def muestrario(c):
    L = [['bosque', 'pradera', 'campo', 'montana'], ['colinas', 'desierto', 'mar', 'mar_ballena'], ['puerto_general', 'puerto_trigo', 'puerto_ladrillo', 'puerto_mineral']]
    for f, row in enumerate(L):
        for k, t in enumerate(row): put(c, t, (k - 1.5) * 100, 120 - f * 106, 0, 0)
    for k, (j, h) in enumerate(JUG.items()):
        x = -165 + k * 62
        put(c, 'poblado', x, -172, 0, 0, h); put(c, 'ciudad', x + 24, -170, 0, 0, h); put(c, 'camino', x + 12, -192, 0, 0, h)
    put(c, 'ladron', 88, -178)
    for k, n in enumerate((2, 3, 6, 8, 11, 12)): put(c, f'ficha_{n}', 117 + (k % 3) * 27, -168 - (k // 3) * 27)


def suelo():
    bpy.ops.mesh.primitive_plane_add(size=6000, location=(0, 0, -.02)); o = bpy.context.object; o.name = 'Mesa'
    m = bpy.data.materials.new('Mesa'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    N = nt.nodes.new; tc = N('ShaderNodeTexCoord'); mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.004, .05, 1)
    nz = N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.6; nz.inputs['Detail'].default_value = 8; nz.inputs['Distortion'].default_value = .6
    cr = N('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = lin('35241A'); cr.color_ramp.elements[0].position = .3
    cr.color_ramp.elements[1].color = lin('553A28'); cr.color_ramp.elements[1].position = .72
    for a, b2 in ((tc.outputs['Object'], mp.inputs['Vector']), (mp.outputs['Vector'], nz.inputs['Vector']), (nz.outputs[0], cr.inputs['Fac']), (cr.outputs['Color'], b.inputs['Base Color'])): nt.links.new(a, b2)
    b.inputs['Roughness'].default_value = .5; o.data.materials.append(m)


def luz(tipo, loc, target, energia, size, color):
    l = bpy.data.lights.new(tipo, 'AREA'); l.energy = energia; l.size = size; l.color = color
    o = bpy.data.objects.new(tipo, l); o.location = loc; o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o)


def camara(loc, target, lens, fstop=None):
    c = bpy.data.cameras.new('Camara'); c.lens = lens; c.clip_end = 10000; o = bpy.data.objects.new('Camara', c)
    o.location = loc; o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o); sc.camera = o
    if fstop: c.dof.use_dof = True; c.dof.focus_distance = (Vector(target) - Vector(loc)).length; c.dof.aperture_fstop = fstop


w = bpy.data.worlds.new('Mundo'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (.62, .74, .95, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .42
if view != 'blend' or True: suelo()
if view in ('tablero', 'cerca', 'blend', 'arriba', 'giro'):
    tablero(col('Tablero'))
    luz('Sol', (-520, -260, 720), (0, 0, 0), 1.25e7, 240, (1, .9, .76)); luz('Relleno', (600, -500, 500), (0, 0, 0), 5e6, 700, (.75, .86, 1))
if view == 'tablero': camara((0, -700, 640), (0, -26, 0), 54)
if view == 'giro':                                          # tablero girando: guarda un PNG por cuadro en la carpeta <salida>
    camara((0, -660, 520), (0, -52, 0), 45); bpy.data.objects['Mesa'].hide_render = True; sc.render.film_transparent = True
    eje = bpy.data.objects.new('Eje', None); sc.collection.objects.link(eje)
    for o in bpy.data.collections['Tablero'].objects: o.parent = eje
if view == 'arriba': camara((0, -1, 1050), (0, 0, 0), 42)
if view == 'cerca': camara((-120, -330, 165), (-8, -8, 8), 50, 0.05)
if view == 'piezas':
    muestrario(col('Piezas')); luz('Sol', (-420, -200, 620), (0, -20, 0), 1.0e7, 200, (1, .92, .8)); luz('Relleno', (500, -500, 400), (0, 0, 0), 4e6, 600, (.75, .86, 1))
    camara((0, -560, 600), (0, -36, 0), 58)
if view.startswith('loseta:'):
    c = col('Piezas')
    ns = view[7:].split(','); n = len(ns)
    for k, t in enumerate(ns): put(c, t, (k % 3 - (min(n, 3) - 1) / 2) * 96, -(k // 3) * 108 + (54 if n > 3 else 0))
    luz('Sol', (-300, -160, 420), (0, 0, 0), 3.6e6, 110, (1, .92, .8)); luz('Relleno', (400, -400, 300), (0, 0, 0), 1.2e6, 400, (.75, .86, 1))
    camara((0, -330, 330) if n > 3 else (0, -240, 200), (0, -2, 4), 50 if n > 3 else 42)
def imanes(c, x, y, rot, flat, sal=0, solo=None):
    """discos en los huecos; sal = cuanto asoman (vista explotada)"""
    me = bpy.data.meshes.get('Iman')
    if not me:
        import bmesh
        bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=48, radius1=IMAN_D / 2, radius2=IMAN_D / 2, depth=IMAN_H)
        me = bpy.data.meshes.new('Iman'); bm.to_mesh(me); bm.free()
        m = bpy.data.materials.new('Neodimio'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
        b.inputs['Metallic'].default_value = 1; b.inputs['Roughness'].default_value = .22; b.inputs['Base Color'].default_value = (.8, .81, .83, 1); me.materials.append(m)
    for a in lados(flat):
        t = math.radians(a + rot)
        if solo is not None and round(a + rot) % 360 not in solo: continue
        for s in (1, -1):
            r = AP - HUECO_H + IMAN_H / 2 + sal
            o = bpy.data.objects.new('Iman', me); o.location = (x + r * math.cos(t) - s * IMAN_X * math.sin(t), y + r * math.sin(t) + s * IMAN_X * math.cos(t), IMAN_Z)
            o.rotation_euler = (0, math.pi / 2, t); c.objects.link(o)


if view == 'imanes':
    c = col('Imanes')
    # dos losetas acercandose, con los discos a medio entrar, y una boca abajo
    put(c, 'pradera', -58, 30); imanes(c, -58, 30, 0, False, 0); put(c, 'bosque', 44, 30); imanes(c, 44, 30, 0, False, 0, (0, 60, 120, 240, 300)); imanes(c, 44, 30, 0, False, 7, (180,))
    o = put(c, 'mar', -6, -62, 16 + BASE - 3); o.rotation_euler = (math.pi, 0, 0)
    luz('Sol', (-260, -260, 380), (0, 0, 0), 5.5e6, 110, (1, .92, .8)); luz('Relleno', (300, -400, 200), (0, 0, 0), 1.6e6, 300, (.75, .86, 1)); camara((-40, -270, 185), (-6, -10, 4), 55)
if view == 'ladron':
    c = col('Ladron'); put(c, 'ladron', -15, 0, 0, -26); put(c, 'ladron', 23, 3, 0, -72)
    luz('Sol', (-120, -120, 120), (0, 0, 15), 1.15e6, 40, (1, .93, .84)); luz('Relleno', (140, -170, 50), (0, 0, 10), 1.6e5, 120, (.85, .9, 1)); camara((0, -124, 62), (0, 0, 19), 54)
if view == 'casas':
    c = col('Casas')
    put(c, 'poblado', -25, -3, 0, 28, JUG['rojo']); put(c, 'ciudad', 3, 4, 0, 22, 'azul'); put(c, 'ladron', 30, -1, 0, -34)
    put(c, 'camino', -24, -20, 0, 6, 'rojo'); put(c, 'camino', 8, -18, 0, -4, 'azul')
    luz('Sol', (-110, -170, 170), (0, 0, 0), 9.0e5, 45, (1, .92, .8)); luz('Relleno', (180, -200, 70), (0, 0, 0), 4.5e5, 160, (.8, .88, 1)); camara((0, -130, 66), (2, -4, 14), 46)
if view == 'figuras':
    c = col('Figuras')
    for k, (j, h) in enumerate(JUG.items()):
        x = -66 + k * 34
        put(c, 'ciudad', x + 8, 14, 0, -12, h); put(c, 'poblado', x - 9, 8, 0, 14, h); put(c, 'camino', x, -10, 0, 4, h)
    put(c, 'ladron', 74, 8, 0, -14)
    for k, n in enumerate((3, 6, 8, 11, 12)): put(c, f'ficha_{n}', -52 + k * 28, -34)
    luz('Sol', (-200, -120, 300), (0, 0, 0), 2.2e6, 90, (1, .92, .8)); luz('Relleno', (300, -300, 200), (0, 0, 0), 7e5, 300, (.75, .86, 1)); camara((0, -190, 130), (2, -6, 6), 42)
if view == 'blend':
    c = col('Piezas_para_editar')
    for k, t in enumerate([*CATALOGO, 'ladron']): put(c, t, 420 + (k % 6) * 105, 260 - (k // 6) * 110)
    camara((0, -690, 610), (0, -22, 0), 42)

sc.render.engine = 'CYCLES'; cy = sc.cycles; cy.samples = S; cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .02
cy.max_bounces = 5; cy.diffuse_bounces = 3; cy.glossy_bounces = 2
sc.render.resolution_x, sc.render.resolution_y = W, H; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
if os.environ.get('BORDE'):                                # solo un recorte: x0,x1,y0,y1 en fraccion, y hacia arriba
    r = sc.render; r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = map(float, os.environ['BORDE'].split(','))
sc.render.filepath = salida; sc.render.image_settings.file_format = 'PNG'
if view == 'blend': bpy.ops.wm.save_as_mainfile(filepath=salida, compress=True)
elif view == 'giro':
    n = int(os.environ.get('CUADROS', 48)); sc.render.use_persistent_data = True; sc.render.image_settings.color_mode = 'RGBA'; os.makedirs(salida, exist_ok=True)
    for k in range(n):
        eje.rotation_euler[2] = 2 * math.pi * k / n; sc.render.filepath = os.path.join(salida, f'{k:03d}.png'); bpy.ops.render.render(write_still=True)
else: bpy.ops.render.render(write_still=True)
