"""Construye la escena en Blender y renderiza. Uso: python blender_escena.py <vista> <salida> [ancho alto muestras]
vistas del juego base: tablero | silla | cerca | arriba | piezas | figuras | casas | ladron | imanes | loseta:<nombre> | giro | blend
5 y 6 jugadores: tablero56 | cerca56 | figuras56 | reverso | blend56 | carta:<pieza>
Ciudades y Caballeros: caballeros | cerca_ck | tropa | ciudades | mesa | blend_ck, y con 5 y 6 jugadores: caballeros56 | tropa56 | blend_ck56
Las piezas de otra carpeta se nombran carpeta/<nombre>, por ejemplo extension/mar_faro"""
import bpy, sys, os, math, random
import numpy as np
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from generar import hexbase, mesh_arrays, lados
import ladron as LAD
import caballeros as CAB, ciudades as CIU
from piezas import CAPAS, UNO, JUG_EXT, JUEGOS, EXTENSION, IMAN_D, IMAN_H, IMAN_X, IMAN_Z, HUECO_H, PAL, O, AP, R, BASE, JUG, CATALOGO
OUT = os.path.dirname(HERE); CK = 'cities-and-knights/'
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
    juego, nombre = nombre.split('/') if '/' in nombre else ('basegame', nombre)
    fam = nombre if nombre in CAPAS else nombre.split('_')[0]
    if nombre in CAB.FIGURAS:                                # figuras de prismas lisos, siempre de un color
        f, a = CAB.FIGURAS[nombre]; v, t = mesh_arrays(f(*a)); me = bpy.data.meshes.new(key); me.from_pydata(v.tolist(), [], t.tolist())
        h = CAPAS[fam][0][1]; me.materials.append(mat(recolor or (JUG['rojo'] if h == 'jugador' else h))); me.update(); return me
    d = np.load(f'{OUT}/{juego}/.voxels/{nombre}.npz'); g = d['g']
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
        bv, bt = mesh_arrays(hexbase(bool(d['flat']), bool(d['ext']))); n = len(V)
        V += bv.tolist(); F += (bt + n).tolist(); M += [0] * len(bt)
    me = bpy.data.meshes.new(key); me.from_pydata(V, [], F)
    for c in cols: me.materials.append(mat(c))
    me.polygons.foreach_set('material_index', M); me.update()
    if view.startswith('blend'):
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


def tablero56(c):
    """30 terrenos en filas 3-4-5-6-5-4-3 y anillo de 22: 11 puertos y 11 de mar. Las losetas nuevas van repartidas"""
    X = 'extension/'
    bolsa = ['bosque'] * 4 + ['pradera'] * 4 + ['campo'] * 4 + ['montana'] * 3 + ['colinas'] * 3 + ['desierto'] + \
        [X + n for n, k in (('bosque_cabana', 2), ('pradera_corral', 2), ('campo_granero', 2), ('montana_picos', 2), ('colinas_cantera', 2), ('desierto_ruinas', 1)) for _ in range(k)]
    fichas = [2, 12] + [n for n in (3, 4, 5, 6, 8, 9, 10, 11) for _ in range(2)] + [-n for n in (2, 3, 4, 5, 6, 8, 9, 10, 11, 12)]     # negativas = ampliacion
    D = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]
    celdas = [(q, r) for r in range(-3, 4) for q in range(-3 + max(0, -r), 3 - max(0, r))]
    pos = {(q, r): (axial(q, r)[0] + PASO / 2, axial(q, r)[1]) for q in range(-6, 7) for r in range(-6, 7)}
    vec = lambda p: [(p[0] + a, p[1] + b) for a, b in D]
    fam = lambda t: t.split('/')[-1].split('_')[0]
    for sem in range(20000):                               # sin terrenos iguales juntos de mas, sin 6 y 8 vecinos ni numeros repetidos vecinos
        rg = random.Random(sem); b = bolsa[:]; rg.shuffle(b); T = dict(zip(celdas, b))
        if any(fam(T[p]) == 'desierto' for p in celdas if sum(v in T for v in vec(p)) < 6): continue
        if sum(fam(T[p]) == fam(T[v]) for p in celdas for v in vec(p) if v in T) > 6: continue
        break
    else: raise SystemExit('sin reparto valido')
    con = [p for p in celdas if fam(T[p]) != 'desierto']; malos = ({6, 8}, {2, 12}); N = {}
    def numera(k, quedan):
        if k == len(con): return True
        for n in rg.sample(quedan, len(quedan)):
            if any(abs(N[v]) == abs(n) or {abs(N[v]), abs(n)} in malos for v in vec(con[k]) if v in N): continue
            N[con[k]] = n; r = quedan[:]; r.remove(n)
            if numera(k + 1, r): return True
            del N[con[k]]
        return False
    assert numera(0, fichas)
    for p in celdas:
        x, y = pos[p]; a = rg.choice((0, 0, 0, 60, -60)); put(c, T[p], x, y, 0, a)
        u, w = x + 14 * math.sin(math.radians(a)), y - 14 * math.cos(math.radians(a))
        if p in N: put(c, f'{X if N[p] < 0 else ""}ficha_{abs(N[p])}', u, w, BASE)
        elif T[p] == 'desierto': put(c, 'ladron', u, w, BASE, -35)
    # anillo en orden de giro
    mar = sorted({v for p in celdas for v in vec(p)} - set(celdas), key=lambda p: math.atan2(pos[p][1], pos[p][0]))
    assert len(celdas) == 30 and len(mar) == 22
    puertos = ['general', 'trigo', 'general', X + 'puerto_lana', 'mineral', 'general', 'ladrillo', X + 'puerto_general', 'madera', 'general', 'lana']
    ops = []
    for p in mar[::2]:
        x, y = pos[p]; o = []
        for v in vec(p):
            if v in T:
                a = math.atan2(pos[v][1] - y, pos[v][0] - x)
                o.append((math.degrees(a), {(round(x + R * math.cos(a + s * math.pi / 6)), round(y + R * math.sin(a + s * math.pi / 6))) for s in (-1, 1)}))
        ops.append(o)
    def elige(k, usados):                                  # cada puerto toca dos vertices que no comparte con otro
        if k == len(ops): return []
        for a, vs in ops[k]:
            if any(math.dist(u, w) < 6 for u in vs for w in usados): continue
            r = elige(k + 1, usados | vs)
            if r is not None: return [a] + r
    giros = elige(0, frozenset()); assert giros
    for p, n, a in zip(mar[::2], puertos, giros): put(c, n if '/' in n else 'puerto_' + n, *pos[p], 0, a - 90)
    agua = ['mar', 'mar_ballena', X + 'mar_faro', 'mar', 'mar', 'mar_ballena', 'mar', X + 'mar_naufragio', 'mar', 'mar_ballena', 'mar']
    agua = agua[5:] + agua[:5]
    for k, (p, n) in enumerate(zip(mar[1::2], agua)): put(c, n, *pos[p], 0, 30 if n[-4:] in ('faro', 'agio') else 30 + 60 * (0, 3, 1, 5, 2, 4)[k % 6])
    # seis jugadores: caminos, casas y torres respetando la regla de distancia
    s = PASO / 3 ** .5; clave = lambda x, y: (round(x / 4), round(y / 4)); V, E = {}, {}
    for p in celdas:
        vs = [(pos[p][0] + s * math.cos(math.radians(30 + 60 * k)), pos[p][1] + s * math.sin(math.radians(30 + 60 * k))) for k in range(6)]
        for v in vs: V.setdefault(clave(*v), v)
        for k in range(6): E[frozenset((clave(*vs[k]), clave(*vs[(k + 1) % 6])))] = 1
    vecinos = {v: [next(iter(e - {v})) for e in E if v in e] for v in V}; casas, pasos = {}, set()
    libre = lambda v: v not in casas and all(w not in casas for w in vecinos[v]); rutas = {}
    col6 = [*JUG.values(), *JUG_EXT.values()]
    for vuelta in range(2):
        for j, h in enumerate(col6):
            a = 2 * math.pi * (j / 6 + vuelta * .42) + .3; rad = (150, 95)[vuelta]
            v = min((v for v in V if libre(v)), key=lambda v: math.dist(V[v], (rad * math.cos(a), rad * math.sin(a))))
            casas[v] = 1; put(c, X * (j > 3) + ('ciudad' if vuelta == j % 2 else 'poblado'), *V[v], BASE, (0, 60, 120)[j % 3], h); u = v
            for paso in range(4):
                op = [w for w in vecinos[u] if frozenset((u, w)) not in pasos and (w not in casas)]
                if not op: break
                w = rg.choice(op); pasos.add(frozenset((u, w))); (x0, y0), (x1, y1) = V[u], V[w]; rutas.setdefault(h, []).extend((u, w))
                put(c, X * (j > 3) + 'camino', (x0 + x1) / 2, (y0 + y1) / 2, BASE, math.degrees(math.atan2(y1 - y0, x1 - x0)), h); u = w
            if libre(u) and u != v: casas[u] = 1; put(c, X * (j > 3) + 'poblado', *V[u], BASE, 0, h)
    todos = set(celdas) | set(mar); unidos = sum(v in todos for p in todos for v in vec(p)); print('losetas', len(todos), 'imanes', unidos * 2, 'llenando todo', len(todos) * 12)
    cruces = {}                                            # cruces libres junto a los caminos de cada color
    for h, r in rutas.items(): cruces[h] = [v for v in dict.fromkeys(r) if v not in casas and not any(v in q for q in cruces.values())]
    return pos, T, V, casas, cruces


def vert(q, r, k):
    (x, y), a, s = axial(q, r), math.radians(30 + 60 * k), PASO / 3 ** .5; return x + s * math.cos(a), y + s * math.sin(a)


def soldado(c, x, y, z, nivel, h, yelmo=True, rot=0):
    put(c, f'{CK}caballero_{nivel}', x, y, z, rot, h)
    if yelmo: put(c, CK + 'yelmo', x, y, z + CAB.ESC * nivel + 15.7, rot)


def amuralla(c, x, y, z, a, h, met=None, muro=True):
    """ciudad completa: muralla, ciudad y el remate de la metropolis en la torre"""
    if muro: put(c, CK + 'muralla', x, y, z, a, h); z += CIU.MURO / 2
    put(c, 'ciudad', x, y, z, a, h)
    if met: t = math.radians(a); put(c, CK + 'metropolis_' + met, x - 3.25 * math.cos(t) - 3.75 * math.sin(t), y - 3.25 * math.sin(t) + 3.75 * math.cos(t), z + 19 + CIU.ALZA_C / 2, a)


def expande(c, mets):
    """a las ciudades ya puestas en el tablero les mete muralla y a algunas metropolis"""
    for k, o in enumerate([o for o in c.objects if o.name.split('.')[0].split('/')[-1] == 'ciudad']):
        (x, y, z), a, h = o.location, math.degrees(o.rotation_euler[2]), o.data.materials[0].name[4:]
        bpy.data.objects.remove(o); amuralla(c, x, y, z, a, h, mets.get(k), k not in (3,))


def cuadro(c, x, y, h, niveles, rot=0):
    put(c, CK + 'cuadro_mejoras', x, y, 0, rot, h); t = math.radians(rot)
    for r, n in enumerate(niveles):
        if n: u, v = CIU.asiento(r, n); put(c, CK + 'marcador', x + u * math.cos(t) - v * math.sin(t), y + u * math.sin(t) + v * math.cos(t), 2 + 2 * n, rot, 'crudo')


def flota(c, x, y, paso=3):
    put(c, CK + 'flota_barbara', x, y); t = math.radians(-45 + 45 * paso); put(c, CK + 'barco_barbaro', x + 26 * math.cos(t), y + 26 * math.sin(t), BASE + 4, 45 + 45 * paso)


def dados(c, x, y):
    for k, (n, h, a) in enumerate((('dado_eventos', 'crudo', 18), ('dado', 'rojo', -12), ('dado', 'oro', 32))): put(c, CK + n, x + 24 * k, y - 9 * (k % 2), 0, a, h)


def mesa_ck(c, lados, arriba):
    """cuadros de mejoras de cada jugador, flota y dados alrededor del tablero"""
    for (x, y), j, n in zip(lados, [*JUG.values(), *JUG_EXT.values()], ((2, 4, 1), (4, 1, 2), (1, 2, 4), (3, 0, 2), (1, 3, 0), (0, 2, 3))): cuadro(c, x, y, j, n)
    x, y = arriba; flota(c, x, y); dados(c, -x - 24, y)


def caballeros(c):
    """juego base con Ciudades y Caballeros"""
    tablero(c); expande(c, {0: 'politica', 1: 'comercio', 2: 'ciencia'})
    for q, r, k, n, j, y, a in ((-1, 1, 5, 2, 'rojo', 1, 20), (-1, 1, 3, 1, 'rojo', 0, -25), (1, 0, 5, 3, 'azul', 1, -15), (1, 0, 1, 1, 'azul', 1, 30), (0, -1, 3, 2, 'blanco', 0, 0),
                                (0, -1, 1, 1, 'blanco', 1, 25), (-2, 0, 0, 3, 'naranja', 1, -20), (-2, 0, 2, 1, 'naranja', 0, 10)): soldado(c, *vert(q, r, k), BASE, n, JUG[j], y, a)
    x, y = axial(1, 1); put(c, CK + 'mercader', x, y - 14, BASE + 2)
    mesa_ck(c, ((-268, -176), (268, -176), (324, -40), (-324, -40)), (292, 150))


def caballeros56(c):
    """tablero de 5 y 6 con Ciudades y Caballeros para seis"""
    pos, T, V, casas, cruces = tablero56(c); expande(c, {1: 'politica', 2: 'comercio', 4: 'ciencia'})
    for j, (h, vs) in enumerate(cruces.items()):
        for k, v in enumerate(vs[:2]): soldado(c, *V[v], BASE, 1 + (j + 2 * k) % 3, h, (j + k) % 3 > 0, (20, -25, 10, 0, -15, 30)[j] * (1 - 2 * k))
    p = next(p for p in sorted(pos, key=lambda p: math.hypot(*pos[p])) if 'pradera' in T.get(p, '') and any(math.dist(V[v], pos[p]) < 50 for v in casas))      # junto a una casa
    f = min((o for o in c.objects if 'ficha' in o.name), key=lambda o: math.dist(o.location[:2], pos[p])); put(c, CK + 'mercader', f.location[0], f.location[1], BASE + 2)
    mesa_ck(c, ((-300, -212), (300, -212), (392, -52), (-392, -52), (-392, 62), (392, 62)), (325, 205))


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
suelo()
if view in ('tablero56', 'cerca56', 'blend56'):
    tablero56(col('Tablero'))
    luz('Sol', (-620, -320, 860), (0, 0, 0), 1.8e7, 280, (1, .9, .76)); luz('Relleno', (760, -640, 600), (0, 0, 0), 7.5e6, 850, (.75, .86, 1))
    if view != 'cerca56': camara((0, -830, 800), (0, -30, 0), 50)
    else: camara((-150, -420, 210), (-10, -40, 8), 50, 0.05)
if view in ('caballeros', 'cerca_ck', 'blend_ck'):
    caballeros(col('Tablero'))
    luz('Sol', (-520, -260, 720), (0, 0, 0), 1.45e7, 240, (1, .9, .76)); luz('Relleno', (600, -500, 500), (0, 0, 0), 6e6, 700, (.75, .86, 1))
    if view == 'cerca_ck': camara((-150, -330, 150), (-16, -52, 14), 62, 0.05)
    else: camara((0, -830, 760), (0, -20, 0), 50)
if view in ('caballeros56', 'blend_ck56'):
    caballeros56(col('Tablero'))
    luz('Sol', (-620, -320, 860), (0, 0, 0), 2.1e7, 280, (1, .9, .76)); luz('Relleno', (760, -640, 600), (0, 0, 0), 9e6, 850, (.75, .86, 1)); camara((0, -960, 900), (0, -24, 0), 50)
if view in ('tropa', 'ciudades', 'mesa', 'tropa56'):
    c = col('Piezas')
    if view == 'tropa':                                     # cada nivel sin yelmo y con yelmo, y el mercader alrededor de una ficha
        for n, h in ((1, 'rojo'), (2, 'naranja_j'), (3, 'azul')):
            x = -74 + 46 * (n - 1); soldado(c, x, 6, 0, n, h, False, 14); soldado(c, x + 20, 0, 0, n, h, True, 4)
        put(c, CK + 'yelmo', -55, -24, 0, 24); put(c, CK + 'yelmo', -8, -24, 0, -18); put(c, 'ficha_6', 74, -3); put(c, CK + 'mercader', 74, -3, 2, 0)
        camara((2, -252, 118), (2, -6, 12), 54)
    if view == 'ciudades':                                  # muralla sola, ciudad con muralla y las tres metropolis
        put(c, CK + 'muralla', -72, -2, 0, 16, 'rojo'); amuralla(c, -42, 6, 0, 14, 'rojo')
        for k, (m, h) in enumerate((('politica', 'azul'), ('comercio', 'blanco'), ('ciencia', 'naranja_j'))): amuralla(c, -8 + 33 * k, 6, 0, 14, h, m); put(c, CK + 'metropolis_' + m, -6 + 32 * k, -24, 0, (20, -16, 30)[k])
        camara((-8, -232, 118), (-8, -6, 15), 54)
    if view == 'mesa': flota(c, -52, 14, 6); cuadro(c, 48, 18, 'azul', (3, 5, 1), -8); dados(c, 14, -44); camara((0, -236, 176), (-2, -5, 4), 50)
    if view == 'tropa56':
        for k, h in enumerate(JUG_EXT.values()):
            x = -50 + 100 * k; cuadro(c, x, 32, h, ((2, 4, 1), (1, 3, 5))[k], 0); amuralla(c, x - 31, -18, 0, 14, h, ('comercio', 'ciencia')[k])
            for n in (1, 2, 3): soldado(c, x - 30 + 21 * n, -20 - 3 * (n % 2), 0, n, h, n != 2 - k, 10)
        camara((0, -262, 176), (0, 2, 8), 54)
    luz('Sol', (-180, -200, 260), (0, 0, 0), 2.6e6, 70, (1, .92, .8)); luz('Relleno', (260, -280, 120), (0, 0, 0), 1.2e6, 220, (.8, .88, 1))
if view in ('tablero', 'silla', 'cerca', 'blend', 'arriba', 'giro'):
    tablero(col('Tablero'))
    luz('Sol', (-520, -260, 720), (0, 0, 0), 1.25e7, 240, (1, .9, .76)); luz('Relleno', (600, -500, 500), (0, 0, 0), 5e6, 700, (.75, .86, 1))
if view == 'tablero': camara((0, -700, 640), (0, -26, 0), 54)
if view == 'silla': camara((-70, -640, 470), (-20, -40, 0), 78)        # ojos de un jugador sentado a la mesa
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
    camara((0, -330, 330) if n > 3 else (0, -240, 200), (0, -2, 4), 50 if n > 3 else float(os.environ.get('LENTE', 42)))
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
    put(c, 'camino', -29, -27, 0, 6, 'rojo'); put(c, 'camino', 6, -27, 0, -4, 'azul')
    luz('Sol', (-110, -170, 170), (0, 0, 0), 9.0e5, 45, (1, .92, .8)); luz('Relleno', (180, -200, 70), (0, 0, 0), 4.5e5, 160, (.8, .88, 1)); camara((0, -128, 78), (1, -9, 16), 47)
if view == 'figuras':
    c = col('Figuras')
    for k, (j, h) in enumerate(JUG.items()):
        x = -66 + k * 34
        put(c, 'ciudad', x + 8, 19, 0, -12, h); put(c, 'poblado', x - 9, 5, 0, 14, h); put(c, 'camino', x, -16, 0, 4, h)
    put(c, 'ladron', 74, 8, 0, -14)
    for k, n in enumerate((3, 6, 8, 11, 12)): put(c, f'ficha_{n}', -52 + k * 28, -37)
    luz('Sol', (-200, -120, 300), (0, 0, 0), 2.2e6, 90, (1, .92, .8)); luz('Relleno', (300, -300, 200), (0, 0, 0), 7e5, 300, (.75, .86, 1)); camara((0, -190, 130), (2, -6, 6), 42)
if view == 'figuras56':
    c = col('Figuras'); X = 'extension/'
    for k, (j, h) in enumerate(JUG_EXT.items()):
        x = -34 + k * 62
        put(c, X + 'ciudad', x + 10, 16, 0, -12, h); put(c, X + 'poblado', x - 13, 10, 0, 16, h); put(c, X + 'camino', x - 2, -13, 0, 4, h)
    for k, n in enumerate((2, 6, 8, 12)): put(c, f'{X}ficha_{n}', -44 + k * 29, -34)
    luz('Sol', (-200, -120, 300), (0, 0, 0), 2.2e6, 90, (1, .92, .8)); luz('Relleno', (300, -300, 200), (0, 0, 0), 7e5, 300, (.75, .86, 1)); camara((0, -170, 120), (0, -8, 6), 48)
if view.startswith('carta:'):                               # ilustracion con fondo transparente para las cartas
    c = col('Carta'); bpy.data.objects['Mesa'].hide_render = True; sc.render.film_transparent = True
    if view[6:] == 'caminos':
        for k in (-1, 1): put(c, 'extension/camino', 11.9 * k, 6.3 * k, 0, 28, 'verde_j')
        camara((0, -95, 80), (0, -1, 1), 54)
    else: put(c, view[6:], 0, 0); camara((0, -250, 205), (0, 0, 9), 88)
    luz('Sol', (-300, -160, 420), (0, 0, 0), 3.6e6, 110, (1, .92, .8)); luz('Relleno', (400, -400, 300), (0, 0, 0), 1.6e6, 400, (.75, .86, 1))
if view == 'reverso':                                       # marca 5-6 por debajo
    c = col('Reverso'); o = put(c, 'extension/pradera_corral', -48, 0, 40); o.rotation_euler = (math.pi, 0, 0)
    for k, n in enumerate((6, 10)): o = put(c, f'extension/ficha_{n}', 12 + 27 * k, 0, 4); o.rotation_euler = (math.pi, 0, 0)
    luz('Sol', (-200, -120, 300), (0, 0, 0), 2.2e6, 60, (1, .92, .8)); camara((0, -60, 300), (0, 0, 0), 60)
if view == 'blend56':
    c = col('Piezas_para_editar')
    for k, t in enumerate(EXTENSION): put(c, 'extension/' + t, 520 + (k % 6) * 105, 260 - (k // 6) * 110)
if view in ('blend_ck', 'blend_ck56'):
    c = col('Piezas_para_editar'); ext = view[-2:] == '56'
    for k, t in enumerate(CIU.CIUDADES56 if ext else CIU.CIUDADES): put(c, CK + t, (600 if ext else 520) + (k % 5) * 95, 180 - (k // 5) * 90, 0, 0, 'verde_j' if ext and CAPAS[t if t in CAPAS else t.split('_')[0]][0][1] == 'jugador' else None)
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
if view.startswith('blend'): bpy.ops.wm.save_as_mainfile(filepath=salida, compress=True)
elif view == 'giro':
    n = int(os.environ.get('CUADROS', 48)); sc.render.use_persistent_data = True; sc.render.image_settings.color_mode = 'RGBA'; os.makedirs(salida, exist_ok=True)
    for k in range(n):
        eje.rotation_euler[2] = 2 * math.pi * k / n; sc.render.filepath = os.path.join(salida, f'{k:03d}.png'); bpy.ops.render.render(write_still=True)
else: bpy.ops.render.render(write_still=True)
