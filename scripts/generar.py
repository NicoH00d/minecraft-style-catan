"""Genera voxels, revisa voladizos y exporta los STL de cada juego a su carpeta.
Uso: python generar.py [--export] [basegame|extension|cities-and-knights|cities-and-knights-5-6] [nombres]"""
import sys, os, zipfile, time
import numpy as np, manifold3d as m3
from multiprocessing import Pool
from scipy import ndimage as ndi
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ciudades import *
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def boxes(m):
    m = m.copy(); out = []; m = m[:, :, :int(np.nonzero(m.any((0, 1)))[0].max()) + 2] if m.any() else m
    idx = np.argwhere(m)
    for x, y, z in idx:
        if not m[x, y, z]: continue
        a = x + 1
        while a < m.shape[0] and m[a, y, z]: a += 1
        b = y + 1
        while b < m.shape[1] and m[x:a, b, z].all(): b += 1
        c = z + 1
        while c < m.shape[2] and m[x:a, y:b, c].all(): c += 1
        m[x:a, y:b, z:c] = False
        out.append((x, y, z, a - x, b - y, c - z))
    return out


def solid(m, esc=.5):
    B = [m3.Manifold.cube((d * esc, e * esc, f * esc)).translate(((x - N) * esc, (y - N) * esc, z * esc)) for x, y, z, d, e, f in boxes(m)]
    if not B: return None
    # descarta astillas de volumen cero que deja la union
    C = [c for c in m3.Manifold.batch_boolean(B, m3.OpType.Add).decompose() if c.volume() > .001]
    return C[0] if len(C) == 1 else m3.Manifold.batch_boolean(C, m3.OpType.Add)


def lados(flat):
    return [(30 if flat else 0) + 60 * k for k in range(6)]


def hexbase(flat, ext=False):
    """placa hexagonal con 2 huecos de iman por lado. Mirando el lado desde fuera los polos van opuestos,
    asi cualquier lado se une con cualquier otro. Abajo lleva grabado + y - junto a cada hueco."""
    def ring(a, z0, z1):
        r = a * 2 / 3 ** .5
        return m3.Manifold.cylinder(z1 - z0, r, r, 6).rotate((0, 0, 0 if flat else 30)).translate((0, 0, z0))
    placa = m3.Manifold.batch_hull([ring(AP - .5, 0, .01), ring(AP, .5, float(BASE))])
    quita = []
    for ang in lados(flat):
        for s in (1, -1):
            h = m3.Manifold.cylinder(HUECO_H + 1, HUECO_D / 2, HUECO_D / 2, 48).rotate((0, 90, 0)).translate((AP - HUECO_H, s * IMAN_X, IMAN_Z))
            m = m3.Manifold.cube((5., 1.2, .8), True)
            if s > 0: m = m + m3.Manifold.cube((1.2, 5., .8), True)
            quita += [h.rotate((0, 0, ang)), m.translate((AP - 7, s * IMAN_X, 0)).rotate((0, 0, ang))]
    if ext: quita += [m3.Manifold.cube((2., 2., 1.6), True).translate((2. * x, 2. * y, 0)) for x, y in marca56()]
    return placa - m3.Manifold.batch_boolean(quita, m3.OpType.Add)


def voladizos(g, z0):
    occ = g > 0; worst = 0; cnt = 0; isl = 0
    for z in range(max(z0 + 1, 1), occ.shape[2]):
        L = occ[:, :, z]
        if not L.any(): break
        cur = L & occ[:, :, z - 1]; k = 0
        while True:
            nx = ndi.binary_dilation(cur) & L
            if (nx == cur).all(): break
            cur = nx; k += 1
            if k > 3: cnt += int((nx).sum() >= 0)
        isl += int((L & ~cur).sum()); worst = max(worst, k)
    return worst, isl


def mesh_arrays(m):
    me = m.to_mesh()
    return np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts)


def stl(path, m):
    v, t = mesh_arrays(m); tri = v[t].astype('<f4')
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    rec = np.zeros(len(t), dtype=[('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')]); rec['n'] = n; rec['v'] = tri
    with open(path, 'wb') as f:
        f.write(b'\0' * 80); f.write(np.uint32(len(t)).tobytes()); f.write(rec.tobytes())
    return v, t


def tmf(path, name, parts):
    mats = ''.join(f'<base name="{c}" displaycolor="#{PAL[c]}FF"/>' for c, _ in parts)
    obj, comp = '', ''
    for k, (c, m) in enumerate(parts):
        v, t = mesh_arrays(m)
        vs = ''.join('<vertex x="%g" y="%g" z="%g"/>' % tuple(p) for p in v); ts = ''.join('<triangle v1="%d" v2="%d" v3="%d"/>' % tuple(p) for p in t)
        obj += f'<object id="{k+2}" type="model" name="{name}_{c}" pid="1" pindex="{k}"><mesh><vertices>{vs}</vertices><triangles>{ts}</triangles></mesh></object>'
        comp += f'<component objectid="{k+2}"/>'
    n = len(parts) + 2
    model = ('<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xml:lang="es" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">'
             f'<resources><basematerials id="1">{mats}</basematerials>{obj}<object id="{n}" type="model" name="{name}"><components>{comp}</components></object></resources>'
             f'<build><item objectid="{n}"/></build></model>')
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml', '<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
        z.writestr('_rels/.rels', '<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="r0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        z.writestr('3D/3dmodel.model', model)


def cerrada(T):
    e = np.sort(np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]), 1)
    return bool((np.unique(e, axis=0, return_counts=True)[1] == 2).all())


def run(a):
    juego, nombre, export = a; t0 = time.time(); D = f'{OUT}/{juego}'
    v = crear(nombre, juego)
    if isinstance(v, m3.Manifold):                            # figura de prismas: no usa voxels
        b = v.bounding_box(); msg = f'{juego:22s} {nombre:20s} alto {b[5]:4.1f} mm  prismas lisos'
        if export: _, T = stl(f'{D}/stl/{nombre}.stl', v); msg += f'  tris {len(T)}  cerrada {cerrada(T)}  cuerpos {len(v.decompose())}  vol {v.volume()/1000:.1f} cm3'
        return msg + f'  ({time.time()-t0:.1f}s)'
    np.savez_compressed(f'{D}/.voxels/{nombre}.npz', g=v.f, colors=np.array(v.colors), flat=v.flat, hexbase=v.hexbase, esc=v.esc, ext=v.ext)
    worst, isl = voladizos(v.f, 2 * BASE if v.hexbase else 0)
    top = (np.nonzero(v.f.any((0, 1)))[0].max() + 1) * v.esc
    msg = f'{juego:22s} {nombre:20s} alto {top:4.1f} mm  voladizo max {worst * v.esc} mm  islas {isl}'
    if export:
        full = solid(v.f > 0, v.esc)
        if v.hexbase: full = full + hexbase(v.flat, v.ext)
        V, T = stl(f'{D}/stl/{nombre}.stl', full)
        if '--color' in sys.argv:                              # opcional, solo para impresoras multicolor
            os.makedirs(f'{D}/3mf', exist_ok=True); parts = []
            for i, c in enumerate(v.colors):
                m = solid(v.f == i + 1, v.esc)
                if i == 0 and v.hexbase: m = hexbase(v.flat, v.ext) if m is None else m + hexbase(v.flat, v.ext)
                if m is not None: parts.append((c, m))
            if nombre in ('poblado', 'ciudad', 'camino'):
                for j, c in (JUG_EXT if v.ext else JUG).items(): tmf(f'{D}/3mf/{nombre}_{j}.3mf', f'{nombre}_{j}', [(c, parts[0][1])] + parts[1:])
            else: tmf(f'{D}/3mf/{nombre}.3mf', nombre, parts)
        msg += f'  tris {len(T)}  cerrada {cerrada(T)}  cuerpos {len(full.decompose())}  vol {full.volume()/1000:.1f} cm3'
    return msg + f'  ({time.time()-t0:.1f}s)'


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if a[0] != '-']; exp = '--export' in sys.argv
    juegos = [j for j in JUEGOS if j in args] or list(JUEGOS); sel = [a for a in args if a not in JUEGOS]
    for j in juegos:
        for d in ('stl', '.voxels'): os.makedirs(f'{OUT}/{j}/{d}', exist_ok=True)
    if exp and 'basegame' in juegos and (not sel or 'ladron' in sel):     # prismas lisos, no usa voxels
        import ladron
        k = ladron.cama(); _, T = stl(f'{OUT}/basegame/stl/ladron.stl', k)
        print(f'{"basegame":22s} {"ladron":20s} partes {len(k.decompose())}  cerrada {cerrada(T)}  vol {k.volume() / 1000:.1f} cm3', flush=True)
    with Pool(4) as p:
        for m in p.imap(run, [(j, n, exp) for j in juegos for n in JUEGOS[j] if not sel or n in sel]): print(m, flush=True)
