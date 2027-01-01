"""Modelos voxel del set. Unidad = 1 mm. Cada pieza es una matriz 3D de colores."""
import numpy as np
from scipy import ndimage as ndi

N, NZ, O = 96, 64, 48          # cuadricula, altura maxima, origen
AP = 39.3                      # apotema del hexagono (78.6 mm entre lados; 79 con holgura)
R = AP * 2 / 3 ** .5
# imanes de neodimio en los 6 lados: cambia estas dos medidas si usas otros
IMAN_D, IMAN_H = 5.0, 2.0      # diametro y grosor del iman
HUECO_D, HUECO_H = IMAN_D + .3, IMAN_H + .2
IMAN_X = 13.0                  # distancia de cada iman al centro del lado
BASE = int(np.ceil(HUECO_D + 1.6))   # grosor de la placa hexagonal
IMAN_Z = BASE / 2 + .1
RIM = 4.2                      # borde libre para caminos
CY = -14                       # centro del hueco de la ficha

PAL = dict(
    tierra='6E4A2E', pasto='5C9E3F', hoja='24572F', hoja2='3C7D37', lima='72AB35',
    blanco='F1F1EC', negro='24262B', oro='DB9A12', crema='EADFC4', agua='3E93D6',
    piedra='868D93', piedra2='4A5158', violeta='8B4BD8', arcilla='8E3524', naranja='C96A2C',
    arena='DDBE7E', arena2='B98A45', cacto='4C8F3C', cafe='4B2E22', mar='1F66B0',
    rojo='C22B28', tabla='C79A5B', capa='4B4E57', azul='2455B8', naranja_j='E8711A', crudo='F1EFE8', verde_j='12A56B', chocolate='4A2716')


def hexd(x, y, flat=False):
    if flat:
        x, y = y, x
    return np.maximum(np.abs(x), np.abs(x) / 2 + np.abs(y) * .8660254)


def verts(flat=False):
    v = [(0, R), (0, -R), (AP, R / 2), (AP, -R / 2), (-AP, R / 2), (-AP, -R / 2)]
    return [(b, a) for a, b in v] if flat else v


def noise(seed, scale=6, n=48):
    r = np.random.default_rng(seed)
    k = int(np.ceil(n / scale)) + 3
    z = ndi.zoom(r.random((k, k)), scale, order=3)
    return np.clip(z[2:2 + n, 2:2 + n], 0, 1)


cc = np.arange(48) * 2 - O + 1.0           # centros de las celdas de 2 mm
CX, CYY = np.meshgrid(cc, cc, indexing='ij')


class Vox:
    def __init__(s, *colors, flat=False, hexbase=True):
        s.g = np.zeros((N, N, NZ), np.uint8)
        s.colors, s.flat, s.hexbase, s.fino, s.ext = list(colors), flat, hexbase, False, False
        s.z0, s.talla = 0, None      # z0: por debajo de esa altura no se recortan voladizos (techos que salen en puente). talla: corte en la cuadricula final
        m = np.ones((48, 48), bool)
        for dx in (-1, 1):
            for dy in (-1, 1):
                m &= hexd(CX + dx, CYY + dy, flat) <= AP - RIM
                for vx, vy in verts(flat):
                    m &= np.hypot(CX + dx - vx, CYY + dy - vy) > 10.8
        s.mask = m

    def c(s, name):
        if name not in s.colors:
            s.colors.append(name)
        return s.colors.index(name) + 1

    def box(s, x, y, z, dx, dy, dz, col, only_empty=False):
        x, y, z, dx, dy, dz = map(int, (x, y, z, dx, dy, dz))
        sl = (slice(max(x + O, 0), max(x + O + dx, 0)), slice(max(y + O, 0), max(y + O + dy, 0)), slice(max(z, 0), z + dz))
        v = 0 if col is None else s.c(col)
        if only_empty:
            a = s.g[sl]; a[a == 0] = v
        else:
            s.g[sl] = v

    def sq(s, x, y, z, w, h, col, cut=0, w2=None):
        """cuadrado centrado con esquinas recortadas"""
        w2 = w2 or w
        s.box(x - w // 2 + cut, y - w2 // 2, z, w - 2 * cut, w2, h, col)
        s.box(x - w // 2, y - w2 // 2 + cut, z, w, w2 - 2 * cut, h, col)

    def land(s, h, top, body=None, topn=2, alt=None, p=.15, seed=0):
        """columnas de 2x2 mm; h en mm. alt = segundo color de superficie salpicado"""
        r = np.random.default_rng(seed + 99)
        h = np.where(s.mask, h, 0).astype(int)
        s.h = h
        for i, j in zip(*np.nonzero(h)):
            x, y, k = i * 2 - O, j * 2 - O, h[i, j]
            s.box(x, y, BASE, 2, 2, k, body or top)
            t = alt if (alt and r.random() < p) else top
            n = min(topn, k)
            s.box(x, y, BASE + k - n, 2, 2, n, t)

    def ground(s, x, y):
        """altura de la superficie en x,y (mm)"""
        col = s.g[int(x) + O, int(y) + O]
        nz = np.nonzero(col)[0]
        return int(nz[-1]) + 1 if len(nz) else BASE

    def socket(s, cx=0, cy=CY, d=24):
        a = np.arange(N) - O + .5
        x, y = np.meshgrid(a, a, indexing='ij')
        s.g[np.hypot(x - cx, y - cy) <= d / 2, BASE:] = 0

    def speckle(s, col, alt, p, seed, size=2):
        r = np.random.default_rng(seed)
        k = r.random((N // size, N // size, NZ // size)) < p
        k = k.repeat(size, 0).repeat(size, 1).repeat(size, 2)
        s.g[(s.g == s.c(col)) & k] = s.c(alt)

    def clip(s):
        a = np.arange(N) - O + .5
        x, y = np.meshgrid(a, a, indexing='ij')
        bad = hexd(x, y, s.flat) > AP - RIM - .3
        for vx, vy in verts(s.flat):
            bad |= np.hypot(x - vx, y - vy) < 10.4
        s.g[bad, :] = 0

    def finish(s):
        if s.hexbase:
            s.clip()
        fix_diag(s.g)
        # losetas: 1 mm pasa a 0.5. figuras: modeladas en 0.5 mm pasan a 0.25, menos que el ancho de linea
        s.esc = .25 if s.fino else .5
        f = s.g.repeat(2, 0).repeat(2, 1).repeat(2, 2)
        if s.talla: s.talla(f)
        s.f = autosoporte(f, BASE if s.hexbase else s.z0)
        return s


def fix_diag(g):
    """rellena contactos solo-por-arista para que la malla sea manifold"""
    for _ in range(12):
        n = 0
        for a, b in ((0, 2), (1, 2), (0, 1)):
            G = np.moveaxis(g, (a, b), (0, 1))
            p, q, r, t = G[:-1, :-1], G[1:, :-1], G[:-1, 1:], G[1:, 1:]
            m = (p > 0) & (t > 0) & (q == 0) & (r == 0)
            q[m] = p[m]; n += m.sum()
            m = (q > 0) & (r > 0) & (p == 0) & (t == 0)
            p[m] = q[m]; n += m.sum()
        if n == 0:
            return


def autosoporte(f, z0):
    """en la cuadricula fina recorta todo voladizo a 45 grados: se imprime sin soportes"""
    k8 = np.ones((3, 3), bool)
    for _ in range(3):
        for z in range(2 * z0 + 1, f.shape[2]):
            L = f[:, :, z] > 0
            if L.any(): f[:, :, z][L & ~ndi.binary_dilation(L & (f[:, :, z - 1] > 0), k8)] = 0
        a = f.copy(); fix_diag(f)
        if (a == f).all(): break
    return f


def sock_dist():
    return np.hypot(CX, CYY - CY)


# ---------- elementos ----------
def pino(v, x, y, tiers=(10, 8, 6), leaf='hoja', trunk='tierra', z=None):
    z = v.ground(x, y) if z is None else z
    v.sq(x, y, z, 4, 4, trunk, cut=1); z += 3
    first = True
    for w in tiers:
        ws = [4, 6, 8, 10, 12]
        seq = [q for q in ws if (q < w if first else w - 4 < q < w)] + [w, w]
        for q in seq:
            v.sq(x, y, z, q, 1, leaf, cut=2 if q >= 8 else (1 if q >= 6 else 0)); z += 1
        first = False
    v.sq(x, y, z, 4, 1, leaf, cut=1); v.sq(x, y, z + 1, 2, 2, leaf)


def roble(v, x, y, s=0, leaf='hoja2', trunk='tierra', th=4):
    z = v.ground(x, y)
    v.sq(x, y, z, 4, th + 1, trunk, cut=1); z += th
    for w, h, c in ((4, 1, 0), (6, 1, 1), (8, 1, 2), (10 if s else 8, 3, 2), (8 if s else 6, 2, 2 if s else 1), (4, 1, 1)):
        v.sq(x, y, z, w, h, leaf, cut=c); z += h


def tronco(v, x, y, z, L, axis, col='tierra', tip='crema'):
    d = (L, 2, 2) if axis == 0 else (2, L, 2)
    v.box(x, y, z, *d, col)
    if tip:
        e = (1, 2, 2) if axis == 0 else (2, 1, 2)
        v.box(x, y, z, *e, tip)
        v.box(x + (L - 1 if axis == 0 else 0), y + (L - 1 if axis else 0), z, *e, tip)


def oveja(v, x, y, d=0, wool='blanco', face='negro'):
    """d: 0 +x, 1 +y, 2 -x, 3 -y. Cuerpo 6x4x4"""
    z = max(v.ground(x + i, y + j) for i in (-3, 0, 2) for j in (-2, 1))
    a = np.zeros((9, 4, 7), np.uint8)
    W, F = v.c(wool), v.c(face)
    a[0:2, :, 0:2] = F; a[4:6, :, 0:2] = F
    a[0:6, :, 2:5] = W; a[1:5, 1:3, 5] = W
    a[5:7, 1:3, 2] = F; a[5:8, 1:3, 3:5] = F; a[5:7, 1:3, 5] = W
    if d == 2: a = a[::-1]
    if d in (1, 3):
        a = a.transpose(1, 0, 2)
        if d == 3: a = a[:, ::-1]
    ox = x - (3 if d == 0 else 5 if d == 2 else 2); oy = y - (3 if d == 1 else 5 if d == 3 else 2)
    t = v.g[ox + O:ox + O + a.shape[0], oy + O:oy + O + a.shape[1], z:z + 7]
    t[a > 0] = a[a > 0]
    for i in range(a.shape[0]):           # patas hasta el suelo
        for j in range(a.shape[1]):
            if a[i, j, 0]:
                k = z - 1
                while k >= BASE and v.g[ox + O + i, oy + O + j, k] == 0:
                    v.g[ox + O + i, oy + O + j, k] = F; k -= 1


def cerca(v, x0, y0, x1, y1, col='tierra'):
    n = max(abs(x1 - x0), abs(y1 - y0)); sx, sy = np.sign(x1 - x0), np.sign(y1 - y0)
    for k in range(0, n + 1):
        x, y = x0 + k * sx, y0 + k * sy
        z = v.ground(x, y)
        if k % 6 in (0, 1):
            v.box(x, y, z, 2 if sy else 1, 2 if sx else 1, 6, col)
    zs = [v.ground(x0, y0) - 6]
    v_z = zs[0]
    for k in range(0, n + 1):
        x, y = x0 + k * sx, y0 + k * sy
        v.box(x, y, v_z + 2, 2 if sy else 1, 2 if sx else 1, 3, col, only_empty=True)


def techo(v, x, y, z, dx, dy, col, axis=0):
    """techo a dos aguas escalonado 1:1. axis = eje de la cumbrera"""
    k = 0
    while (dy if axis == 0 else dx) - 2 * k > 0:
        if axis == 0: v.box(x, y + k, z + k, dx, dy - 2 * k, 1, col)
        else: v.box(x + k, y, z + k, dx - 2 * k, dy, 1, col)
        k += 1
    return z + k


def marca56():
    """cuadros del texto 5-6 en espejo (se lee desde abajo). El 6 va relleno: sin islas sueltas en la primera capa"""
    out = [(-4, -1)]; x = -5
    for g in (GLYPH['5'], ('0', '0', '1', '0', '0'), GLYPH['6']):
        w = 3
        for r, fila in enumerate(g):
            for k in range(w):
                if (fila * 3 if len(fila) == 1 else fila)[k] == '1': out.append((-(x + k), 2 - r))
        x += w + 1
    return out


# ---------- losetas de tierra ----------
def bosque():
    v = Vox('tierra', 'pasto', 'hoja', 'hoja2')
    n = noise(4, 8)
    h = 2 + 2 * np.floor(np.clip((CYY + 6) / 14, 0, 2) + n * 1.3)
    h[sock_dist() < 15.5] = 2
    v.land(h, 'pasto', 'tierra', alt='hoja2', p=.14)
    v.socket()
    for x, y, t in ((-6, 14, (10, 10, 8, 6)), (12, 22, (10, 8, 6)), (-18, 24, (10, 8, 6)), (2, 30, (8, 6)), (-27, 4, (10, 8, 6)), (25, 2, (10, 8, 6))):
        pino(v, x, y, t)
    for x, y, s in ((24, 16, 1), (-26, -11, 0), (8, 8, 0), (-16, 8, 0), (22, -14, 0)):
        roble(v, x, y, s)
    v.speckle('hoja', 'hoja2', .16, 3); v.speckle('hoja2', 'hoja', .12, 5)
    # troncos apilados y tocon
    z = v.ground(-14, -26)
    for k, (dy, dz) in enumerate(((0, 0), (2, 0), (4, 0), (1, 2), (3, 2), (2, 4))):
        tronco(v, 14, -30 + dy, BASE + 2 + dz, 9, 0, tip=None)
    v.box(-17, -27, BASE + 2, 4, 4, 2, 'tierra'); v.box(-16, -26, BASE + 4, 2, 2, 1, 'pasto')
    return v


def pradera():
    v = Vox('tierra', 'lima', 'blanco', 'negro')
    n = noise(12, 9)
    h = 2 + 2 * np.floor(np.clip((CYY + 2) / 18, 0, 1.4) + n * 1.25)
    h[sock_dist() < 15.5] = 2
    h[(CX > 4) & (CX < 24) & (CYY > 10) & (CYY < 26)] = 4
    v.land(h, 'lima', 'tierra')
    v.socket()
    # granero
    z = BASE + 4
    v.box(6, 12, z, 14, 12, 8, 'blanco')
    v.box(10, 11, z, 6, 2, 7, 'tierra'); v.box(11, 11, z, 4, 1, 6, None); v.box(11, 12, z, 4, 1, 6, 'negro')
    zt = z + 8
    for k in range(9):
        if 16 - 2 * k <= 0: break
        v.box(5 + k, 11, zt + k, 16 - 2 * k, 14, 1, 'tierra')
        if 16 - 2 * k - 4 > 0: v.box(7 + k, 11, zt + k, 16 - 2 * k - 4, 1, 1, 'blanco')
    for x, y, d in ((-22, 6, 0), (-8, 10, 3), (-14, 22, 2), (25, -4, 3), (-24, -8, 1), (0, 27, 0)):
        oveja(v, x, y, d)
    cerca(v, -30, -14, -30, 11); cerca(v, 16, -25, 27, -25) if False else None
    r = np.random.default_rng(5)
    for _ in range(26):                     # flores
        x, y = r.integers(-16, 16) * 2, r.integers(-19, 18) * 2
        i, j = (x + O) // 2, (y + O) // 2
        if v.mask[i, j] and v.g[x + O, y + O, v.ground(x, y) - 1] == v.c('lima') and v.ground(x, y) == BASE + v.h[i, j] and np.hypot(x + 1, y + 1 - CY) > 14.5:
            v.box(x, y, v.ground(x, y), 2, 2, 1, 'blanco' if r.random() < .55 else 'lima')
    return v


def campo():
    v = Vox('tierra', 'oro', 'crema', 'agua')
    r = np.random.default_rng(7)
    h = np.full((48, 48), 2)
    v.land(h, 'tierra')
    for i, j in zip(*np.nonzero(v.mask)):
        x, y = i * 2 - O, j * 2 - O
        if np.hypot(x + 1, y + 1 - CY) < 15: continue
        if (y // 2) % 3 == 0 and y not in (4, 6):
            continue                        # surco
        if y in (2, 4, 6):                    # acequia
            v.box(x, y, BASE, 2, 2, 1, 'agua'); v.box(x, y, BASE + 1, 2, 2, 3, None); continue
        k = int(r.choice((4, 5, 5, 6))) if y > 7 else int(r.choice((3, 3, 4)))
        v.box(x, y, BASE + 2, 2, 2, k, 'oro')
        if r.random() < .35: v.box(x + r.integers(0, 2), y + r.integers(0, 2), BASE + 2 + k, 1, 1, 1, 'oro')
    v.socket()
    # molino: las puntas bajas de las aspas tocan el suelo, asi no lleva soportes
    mx, my = -12, 16
    v.box(mx - 11, my - 8, BASE + 2, 22, 16, 20, None)
    z = BASE + 2
    v.sq(mx, my + 1, z, 12, 5, 'crema', cut=1); v.sq(mx, my + 1, z + 5, 10, 11, 'crema', cut=1)
    v.sq(mx, my + 1, z + 16, 12, 1, 'tierra', cut=1)
    for k in range(6): v.sq(mx, my + 1, z + 17 + k, 12 - 2 * k, 1, 'tierra', cut=1 if k < 4 else 0)
    v.box(mx + 2, my + 6, z, 0, 0, 0, 'tierra')
    v.box(mx + 5, my, z + 9, 1, 2, 3, 'tierra')
    hz = z + 10
    for t in range(1, 10):
        for sx in (-1, 1):
            for sz in (-1, 1):
                zz = hz + sz * t - (1 if sz < 0 else 0)
                x = mx + (t if sx > 0 else -t - 2) + (0 if sx > 0 else 1)
                v.box(x - (0 if sx > 0 else 0), my - 6, zz, 2, 2, 1, 'tierra')
                if t > 3:
                    x2 = x + (sx * 2 if sx * sz < 0 else -sx * 2) if False else x + (2 if sx > 0 else -2)
                    v.box(x2, my - 6, zz, 2, 2, 1, 'crema')
    v.box(mx - 1, my - 7, hz - 1, 2, 3, 2, 'tierra')
    # pacas
    for x, y, zz in ((14, 12, 0), (20, 12, 0), (17, 12, 4)):
        if zz == 0: v.box(x - 1, y - 1, BASE + 2, 7, 6, 8, None)
        v.box(x, y, BASE + 2 + zz, 5, 4, 4, 'oro'); v.box(x + 2, y, BASE + 2 + zz, 1, 4, 4, 'tierra')
    return v


def montana():
    v = Vox('piedra2', 'piedra', 'blanco', 'violeta')
    n = noise(21, 5); n2 = noise(33, 9)
    def cone(px, py, H, s, e=1.):
        d = np.maximum(np.abs(CX - px), np.abs(CYY - py) * e) * .55 + np.hypot(CX - px, (CYY - py) * e) * .45
        return H - s * d
    h = np.maximum.reduce([cone(2, 18, 45, 2.15), cone(-19, 10, 27, 1.9), cone(22, 8, 23, 1.8), cone(-10, 26, 32, 2.1), cone(25, -10, 11, 1.4), cone(-26, -8, 13, 1.5)])
    h = h + (n - .5) * 13 + (n2 - .5) * 4
    h = np.maximum(2, 2 * np.round(h / 2))
    h[sock_dist() < 15.5] = 2
    v.land(h, 'piedra')
    # vetas oscuras y nieve
    nz3 = ndi.zoom(np.random.default_rng(2).random((14, 14, 12)), (48 / 14, 48 / 14, 32 / 12), order=1) > .62
    nz3 = nz3.repeat(2, 0).repeat(2, 1).repeat(2, 2)
    P = v.c('piedra')
    v.g[(v.g == P) & nz3] = v.c('piedra2')
    line = 24 + (n * 12)
    for i, j in zip(*np.nonzero(v.h)):
        k = v.h[i, j]
        if k > line[i, j]:
            t = 4 if k > line[i, j] + 7 else 2
            v.box(i * 2 - O, j * 2 - O, BASE + k - t, 2, 2, t, 'blanco')
    v.socket()
    # bocamina
    yb = 4
    v.box(-6, 0, BASE + 2, 12, yb + 6, 11, 'piedra2')
    v.box(-4, 0, BASE + 2, 8, 6, 20, None) if False else None
    v.box(-3, -2, BASE + 2, 6, yb + 7, 7, None); v.box(-2, -2, BASE + 9, 4, yb + 7, 1, None)
    v.box(-6, -2, BASE + 2, 12, 2, 12, None)
    v.box(-3, 7, BASE + 2, 2, 2, 4, 'violeta'); v.box(1, 6, BASE + 2, 2, 3, 3, 'violeta'); v.box(-1, 8, BASE + 2, 2, 1, 6, 'violeta')
    # cristales
    for x, y, hh in ((10, 1, 6), (12, 1, 9), (12, 3, 5), (14, 0, 4), (-20, -6, 5), (-18, -6, 8), (-18, -8, 4), (22, -16, 7), (20, -16, 4), (22, -18, 4), (-10, 1, 4)):
        z = v.ground(x, y); v.box(x, y, BASE, 2, 2, z - BASE + hh - 2, 'violeta')
    r = np.random.default_rng(3)          # vetas de mineral en las paredes
    k = np.argwhere(v.h > 10); r.shuffle(k)
    for i, j in k[:46]:
        t = v.h[i, j]; zz = int(r.integers(2, max(3, t // 2 - 1))) * 2 + BASE - 1 + 1
        x, y = i * 2 - O, j * 2 - O
        a = v.g[x + O:x + O + 2, y + O:y + O + 2, zz:zz + 2]; a[a > 0] = v.c('violeta')
    return v


def estratos(v):
    """franjas de la mesa de arcilla en relieve: ranuras de medio milimetro en la cara de la roca, para que se vean en un solo color"""
    H = v.h.repeat(4, 0).repeat(4, 1); roca = v.g.copy()
    def talla(f):
        for z in range(3, int(H.max()) - 2, 2):                      # dos franjas por escalon de 4 mm: una de 1 mm y otra de 0.5
            for q in range(2 * (BASE + z), 2 * (BASE + z) + (2 if z % 4 == 3 else 1)):
                L = f[:, :, q] > 0; quita = L & (H > z + 1) & ~ndi.binary_erosion(L) & (roca[:, :, q // 2].repeat(2, 0).repeat(2, 1) > 0); f[:, :, q][quita] = 0
    v.talla = talla


def colinas():
    v = Vox('arcilla', 'naranja', 'arena', 'cafe')
    n = noise(41, 6); n2 = noise(17, 8)
    d = np.hypot(CX * .8 + 6, CYY - 20)
    h = np.maximum(28 - d * .95, 12 - np.hypot(CX - 30, CYY + 6) * .9) + (n - .5) * 11
    h = np.maximum(h, 13 - np.hypot(CX + 28, CYY + 4) * .9 + (n2 - .5) * 4)
    h = np.where(h < 4, 2, 4 * np.round(h / 4) + 2)
    h[sock_dist() < 15.5] = 2
    h[(CX > 10) & (CX < 26) & (CYY > 4) & (CYY < 18)] = 6
    v.land(h, 'naranja')
    # estratos por altura
    bands = ['naranja', 'naranja', 'arcilla', 'arcilla', 'arcilla', 'arcilla', 'arena', 'arena', 'naranja', 'naranja', 'naranja', 'naranja', 'arcilla', 'arcilla', 'arena', 'arena',
             'naranja', 'naranja', 'arcilla', 'arcilla', 'arcilla', 'arcilla', 'arena', 'arena', 'naranja', 'naranja', 'arcilla', 'arcilla', 'arena', 'arena', 'naranja', 'naranja', 'naranja', 'naranja']
    for k, b in enumerate(bands):
        L = v.g[:, :, BASE + k]; L[L > 0] = v.c(b)
    v.socket(); estratos(v)
    # horno de ladrillo
    z = BASE + 6
    v.box(13, 7, z, 10, 9, 8, 'arcilla')
    for k in range(0, 8, 2): v.box(13, 7, z + k, 10, 9, 1, 'cafe') if k in (0,) else None
    v.box(12, 6, z + 8, 12, 11, 1, 'cafe'); v.box(14, 8, z + 9, 8, 7, 2, 'arcilla'); v.box(15, 9, z + 11, 5, 5, 9, 'arcilla')
    v.box(14, 8, z + 20, 7, 7, 2, 'cafe'); v.box(16, 10, z + 14, 3, 3, 12, None)
    v.box(16, 7, z + 1, 4, 3, 4, None); v.box(17, 7, z + 5, 2, 3, 1, None); v.box(16, 9, z + 1, 4, 1, 2, 'naranja')
    # ladrillos apilados
    for x, y, nn in ((-24, -14, 3), (18, -22, 4), (-22, -8, 2)):
        zz = v.ground(x, y)
        for k in range(nn):
            for a in range(2):
                if k % 2 == 0: v.box(x + a * 3, y, zz + k * 2, 3, 6, 2, 'arcilla' if (a + k) % 2 else 'cafe')
                else: v.box(x, y + a * 3, zz + k * 2, 6, 3, 2, 'cafe' if (a + k) % 2 else 'arcilla')
    return v


def desierto():
    v = Vox('arena2', 'arena', 'cacto', 'arcilla')
    n = noise(51, 9)
    w = np.sin((CYY + CX * .45) * .3 + n * 4)
    h = 2 + 2 * np.round(np.clip(w * 1.3 + .6 + CYY / 30, 0, 3))
    h[sock_dist() < 15.5] = 2
    h[(np.abs(CX + 4) < 17) & (np.abs(CYY - 17) < 17)] = 2
    v.land(h, 'arena', 'arena', alt='arena2', p=.05)
    v.socket()
    # piramide escalonada con entrada
    cx, cy = -4, 17
    for k in range(8):
        s = 30 - 4 * k
        v.sq(cx, cy, BASE + 2 + 2 * k, s, 2, 'arena2'); v.sq(cx, cy, BASE + 3 + 2 * k, s, 1, 'arena' if k % 2 else 'arena2')
    v.box(cx - 4, 1, BASE + 2, 8, 9, 8, 'arena'); v.box(cx - 5, 0, BASE + 10, 10, 10, 1, 'arcilla')
    v.box(cx - 2, 0, BASE + 2, 4, 6, 6, None); v.box(cx - 1, 0, BASE + 8, 2, 6, 1, None)
    r = np.random.default_rng(8)          # bloques rotos
    for _ in range(9):
        k = int(r.integers(1, 5)); s = 30 - 4 * k; a = int(r.integers(-s // 2, s // 2 - 1) // 2 * 2)
        side = r.integers(0, 3)
        x, y = ((cx - s // 2, cy + a) if side == 0 else (cx + s // 2 - 2, cy + a) if side == 1 else (cx + a, cy + s // 2 - 2))
        v.box(x, y, BASE + 2 + 2 * k, 2, 2, 2, None)
    def cactus(x, y, H, arms=True, fl=True):
        z = v.ground(x, y); v.box(x, y, z, 3, 3, H, 'cacto')
        if arms:
            v.box(x + 3, y, z + 4, 1, 3, 2, 'cacto'); v.box(x + 4, y, z + 5, 2, 3, 5, 'cacto')
            v.box(x - 1, y, z + 6, 1, 3, 2, 'cacto'); v.box(x - 3, y, z + 7, 2, 3, 4, 'cacto')
        if fl: v.box(x, y + 1, z + H, 2, 2, 1, 'arcilla')
    cactus(20, 12, 15); cactus(-26, -4, 12); cactus(20, -12, 10, False); cactus(26, 0, 6, False); cactus(-20, -18, 6, False)
    # columnas rotas
    for x, y, H in ((-30, 12, 9), (14, 27, 7)):
        z = v.ground(x, y); v.box(x - 1, y - 1, z, 6, 6, 1, 'arena2'); v.box(x, y, z + 1, 4, 4, H, 'arena'); v.box(x, y, z + H + 1, 2, 4, 2, 'arena2')
    return v


# ---------- mar y puertos (hexagono con lado plano arriba) ----------
ICONO = dict(
    madera=('....##....', '...####...', '..######..', '...####...', '..######..', '.########.', '..######..', '##########', '....##....', '....##....'),
    lana=('..#####...', '.#######..', '########..', '##########', '##########', '########.#', '.######...', '.##..##...', '.##..##...', '..........'),
    trigo=('....##....', '..#.##.#..', '..######..', '..#.##.#..', '..######..', '..#.##.#..', '..######..', '....##....', '....##....', '....##....'),
    ladrillo=('####.#####', '####.#####', '..........', '##.####.##', '##.####.##', '..........', '####.#####', '####.#####', '..........', '..........'),
    mineral=('....##....', '....##....', '...####...', '##.####...', '##.####.##', '##.####.##', '##.####.##', '######.###', '##########', '.########.'))


def olas(v, seed, cresta='agua', bajo=0):
    n = noise(seed, 10); r = np.random.default_rng(seed)
    w = np.sin(CYY * .62 + n * 7)
    h = np.where(w > .55, 3, 2); h = np.where(w > .9, 4, h)
    if bajo: h = np.where(w > .55, 2, 1)            # puertos: agua por debajo del cambio de filamento
    v.land(h, 'mar')
    f = noise(seed + 1, 6)
    for i, j in zip(*np.nonzero(v.h >= 3)):
        k = v.h[i, j]
        if cresta: v.box(i * 2 - O, j * 2 - O, BASE + 1, 2, 2, k - 1, cresta)
        if k == 4 and f[i, j] > .45: v.box(i * 2 - O, j * 2 - O, BASE + 3, 2, 2, 1, 'blanco')
    return v


def mar():
    v = olas(Vox('mar', 'agua', 'blanco', 'piedra2', flat=True), 61)
    for x, y, a, b, H in ((-16, 6, 10, 8, 4), (-14, 8, 6, 4, 9), (-12, 10, 2, 2, 12), (16, -14, 8, 6, 3), (18, -12, 4, 2, 6), (4, 18, 4, 4, 3)):
        v.box(x, y, BASE, a, b, H + 1, 'piedra2')
    for x, y, a, b in ((-18, 4, 14, 12), (14, -16, 12, 10), (2, 16, 8, 8)):
        v.box(x, y, BASE, a, b, 3, 'blanco', only_empty=True)
    return v


def mar_ballena():
    v = olas(Vox('mar', 'agua', 'blanco', 'piedra2', flat=True), 73)
    z = BASE + 2
    v.box(-20, -5, BASE, 26, 12, 3, 'blanco', only_empty=True)
    v.box(-18, -3, z, 20, 8, 3, 'piedra2'); v.box(-16, -2, z + 3, 15, 6, 2, 'piedra2'); v.box(-13, -1, z + 5, 9, 4, 1, 'piedra2')
    v.box(-18, -3, z, 5, 8, 2, 'blanco'); v.box(-14, -4, z + 2, 1, 10, 1, 'blanco') if False else None
    v.box(-15, -3, z + 3, 1, 1, 1, 'blanco')
    v.box(-9, 0, z + 6, 2, 2, 3, 'blanco'); v.box(-10, -1, z + 9, 4, 4, 1, 'blanco'); v.box(-11, 0, z + 10, 1, 2, 1, 'blanco'); v.box(-6, 0, z + 10, 1, 2, 1, 'blanco')
    v.box(12, -4, BASE, 10, 10, 3, 'blanco', only_empty=True)          # cola
    v.box(15, -1, BASE, 4, 4, 9, 'piedra2')
    for k in range(7): v.box(14 - k, -1, z + 5 + k, 6 + 2 * k, 4, 2, 'piedra2')
    v.box(16, -1, z + 11, 2, 4, 3, None); v.box(15, -1, z + 12, 4, 4, 2, None); v.box(7, -1, z + 12, 1, 4, 1, None)
    return v


# ---------- losetas nuevas de la ampliacion 5-6 ----------
def bosque_cabana():
    v = Vox('tierra', 'pasto', 'hoja', 'hoja2')
    n = noise(104, 8)
    h = 2 + 2 * np.floor(np.clip((CYY + 4) / 16, 0, 1.6) + n * 1.3)
    h[sock_dist() < 15.5] = 2
    h[(CX > -15) & (CX < 9) & (CYY > 3) & (CYY < 25)] = 4
    v.land(h, 'pasto', 'tierra'); v.socket()
    # cabana de troncos con porche, ventana y chimenea
    z = BASE + 4; x0, y0 = -12, 9
    v.box(x0, y0, z, 18, 13, 9, 'tierra')
    for k in range(1, 9, 3): v.box(x0, y0, z + k + 1, 18, 1, 1, None); v.box(x0, y0 + 12, z + k + 1, 18, 1, 1, None); v.box(x0, y0, z + k + 1, 1, 13, 1, None); v.box(x0 + 17, y0, z + k + 1, 1, 13, 1, None)
    for x in (x0, x0 + 16): v.box(x, y0, z, 2, 2, 9, 'tierra')
    v.box(x0 + 7, y0, z, 4, 2, 6, None); v.box(x0 + 12, y0, z + 3, 3, 1, 3, None); v.box(x0 + 3, y0, z + 3, 3, 1, 3, None)
    techo(v, x0 - 1, y0 - 1, z + 9, 20, 15, 'hoja2', axis=0)
    v.box(x0 + 13, y0 + 7, z + 9, 4, 4, 11, 'tierra'); v.box(x0 + 14, y0 + 8, z + 17, 2, 2, 3, None)
    v.box(x0 + 6, y0 - 3, z - 2, 6, 3, 2, 'tierra')
    for x, y, t in ((-25, 8, (10, 10, 8, 6)), (-14, 28, (8, 6)), (2, 29, (10, 8, 6)), (15, 25, (10, 10, 8, 6)), (26, 10, (10, 8, 6)), (-27, -8, (8, 6))): pino(v, x, y, t)
    for x, y, s in ((14, 12, 0), (26, -8, 1), (-20, -19, 0)): roble(v, x, y, s)
    for k, (dy, dz) in enumerate(((0, 0), (2, 0), (4, 0), (1, 2), (3, 2), (2, 4))): tronco(v, 13, -30 + dy, BASE + 2 + dz, 9, 0, tip=None)
    return v


def pradera_corral():
    v = Vox('tierra', 'lima', 'blanco', 'negro')
    n = noise(112, 9)
    h = 2 + 2 * np.floor(np.clip((CYY + 2) / 20, 0, 1.2) + n * 1.2)
    h[sock_dist() < 15.5] = 2
    h[(CX > -31) & (CX < 5) & (CYY > 2) & (CYY < 27)] = 4
    h[(CX > 8) & (CX < 26) & (CYY > 6) & (CYY < 24)] = 4
    v.land(h, 'lima', 'tierra'); v.socket()
    z = BASE + 4
    # corral con ovejas
    for y in (4, 24):
        v.box(-24, y, z + 2, 26, 1, 2, 'tierra'); v.box(-24, y, z, 26, 1, 1, 'tierra')
        for x in range(-24, 3, 5): v.box(x, y - (y == 24) * 0, z, 2, 2, 6, 'tierra')
    for x in (-24, 1):
        v.box(x, 4, z + 2, 1, 21, 2, 'tierra'); v.box(x, 4, z, 1, 21, 1, 'tierra')
        for y in range(4, 25, 5): v.box(x, y, z, 2, 2, 6, 'tierra')
    for x, y, d in ((-17, 10, 0), (-7, 9, 1), (-14, 19, 2), (-4, 18, 3)): oveja(v, x, y, d)
    for x, y, d in ((25, -6, 3), (-26, -10, 1), (12, 28, 0)): oveja(v, x, y, d)
    # pozo con techito
    cx, cy = 17, 14
    v.sq(cx, cy, z, 12, 5, 'blanco', cut=2); v.sq(cx, cy, z + 1, 6, 5, None, cut=1)
    for sx in (-6, 4): v.box(cx + sx, cy - 1, z + 5, 2, 3, 6, 'tierra')
    for k in range(4): v.box(cx - 6, cy - 1, z + 11 + k, 2 + k + 1, 3, 1, 'tierra'); v.box(cx + 3 - k, cy - 1, z + 11 + k, 3 + k, 3, 1, 'tierra')
    v.box(cx - 6, cy - 1, z + 15, 12, 3, 1, 'tierra')
    for k in range(5): v.box(cx - 7 + 0 * k, cy - 4 + k, z + 15 + k, 14, 9 - 2 * k, 1, 'tierra')
    r = np.random.default_rng(15)
    for _ in range(26):
        x, y = r.integers(-16, 16) * 2, r.integers(-19, 18) * 2
        i, j = (x + O) // 2, (y + O) // 2
        if v.mask[i, j] and v.ground(x, y) == BASE + v.h[i, j] and np.hypot(x + 1, y + 1 - CY) > 14.5: v.box(x, y, v.ground(x, y), 2, 2, 1, 'lima')
    return v


def campo_granero():
    v = Vox('tierra', 'oro', 'crema', 'agua')
    r = np.random.default_rng(107)
    v.land(np.full((48, 48), 2), 'tierra')
    for i, j in zip(*np.nonzero(v.mask)):
        x, y = i * 2 - O, j * 2 - O
        if np.hypot(x + 1, y + 1 - CY) < 15: continue
        if (x // 2) % 3 == 0 or y in (0, 2): continue                 # surcos en el otro sentido y un camino
        k = int(r.choice((4, 5, 5, 6))) if y > 3 else int(r.choice((3, 3, 4)))
        v.box(x, y, BASE + 2, 2, 2, k, 'oro')
        if r.random() < .35: v.box(x + r.integers(0, 2), y + r.integers(0, 2), BASE + 2 + k, 1, 1, 1, 'oro')
    v.socket()
    z = BASE + 2
    # granero de techo quebrado
    v.box(-25, 2, z, 27, 22, 30, None)
    x0, y0, W, L = -20, 6, 16, 16
    v.box(x0, y0, z, W, L, 9, 'crema')
    for k in range(4): v.box(x0 - 1 + k // 2, y0 - 1, z + 9 + k, W + 2 - 2 * (k // 2), L + 2, 1, 'tierra')
    for k in range(7): v.box(x0 + 1 + k, y0 - 1, z + 13 + k, W - 2 - 2 * k, L + 2, 1, 'tierra')
    v.box(x0 + 1, y0 - 1, z + 9, W - 2, 1, 4, None); v.box(x0 + 4, y0, z, 8, 2, 7, None); v.box(x0 + 4, y0 + 1, z, 8, 1, 7, 'tierra')
    for k in range(7): v.box(x0 + 4 + k, y0, z + k, 1, 1, 1, 'crema'); v.box(x0 + 11 - k, y0, z + k, 1, 1, 1, 'crema')
    v.box(x0 + 6, y0 - 1, z + 11, 4, 2, 3, None)
    # silo
    a = np.arange(N) - O + .5; X, Y = np.meshgrid(a, a, indexing='ij'); d = np.hypot(X - 5, Y - 17)
    v.box(-1, 11, z, 13, 13, 30, None)
    for k in range(19): v.g[d <= (5 if k % 5 else 5.6), z + k] = v.c('crema')
    for k in range(5): v.g[d <= 5.2 - k, z + 19 + k] = v.c('tierra')
    # espantapajaros y pacas
    x, y = 21, 11; v.box(x - 5, y - 4, z, 12, 10, 9, None); v.box(x, y, z, 2, 2, 5, 'tierra')
    for k in range(4): v.box(x - 1 - k, y, z + 5 + k, 4 + 2 * k, 2, 1, 'tierra')
    v.box(x - 4, y, z + 9, 10, 2, 1, 'tierra'); v.box(x - 1, y - 1, z + 10, 4, 4, 4, 'crema'); v.box(x - 2, y - 2, z + 14, 6, 6, 1, 'tierra'); v.box(x, y, z + 15, 2, 2, 2, 'tierra')
    for x, y, zz in ((21, 22, 0), (14, 26, 0)):
        v.box(x - 1, y - 1, z, 7, 6, 8, None); v.box(x, y, z, 5, 4, 4, 'oro')
    return v


def montana_picos():
    v = Vox('piedra2', 'piedra', 'blanco', 'violeta')
    n = noise(121, 5); n2 = noise(133, 9)
    def cone(px, py, H, s):
        d = np.maximum(np.abs(CX - px), np.abs(CYY - py)) * .55 + np.hypot(CX - px, CYY - py) * .45
        return H - s * d
    h = np.maximum.reduce([cone(-14, 14, 42, 2.2), cone(15, 19, 38, 2.25), cone(0, 26, 24, 1.9), cone(-27, -4, 15, 1.5), cone(-20, -20, 9, 1.4)])
    h = np.maximum(2, 2 * np.round((h + (n - .5) * 12 + (n2 - .5) * 4) / 2))
    h[sock_dist() < 15.5] = 2
    h[(CX > 15) & (CX < 31) & (CYY > -14) & (CYY < 3)] = 4
    v.land(h, 'piedra')
    v.socket()
    # torre vigia en ruinas
    z = BASE + 4; x, y = 18, -11
    v.box(x, y, z, 11, 11, 13, 'piedra'); v.box(x + 2, y + 2, z + 9, 7, 7, 5, None)
    for a in range(0, 11, 4):
        for b in range(0, 11, 4):
            if a in (0, 8) or b in (0, 8): v.box(x + a, y + b, z + 13, 3, 3, 3 if (a, b) != (8, 8) else 0, 'piedra')
    v.box(x + 4, y, z, 3, 2, 5, None); v.box(x + 5, y, z + 5, 1, 2, 1, None); v.box(x, y + 4, z + 5, 1, 3, 3, None); v.box(x + 10, y + 4, z + 5, 1, 3, 3, None)
    r = np.random.default_rng(13)
    for k in range(3, 13, 3):
        for a in range(0, 11, 3): v.box(x + a + k % 2, y, z + k, 1, 1, 1, None) if r.random() < .5 else None
    # cristales
    for x, y, hh in ((-9, 2, 6), (-7, 2, 9), (-7, 4, 5), (6, 5, 5), (8, 5, 8), (-24, -14, 4), (-22, -14, 7)):
        z = v.ground(x, y); v.box(x, y, BASE, 2, 2, z - BASE + hh - 2, 'violeta')
    return v


def colinas_cantera():
    v = Vox('arcilla', 'naranja', 'arena', 'cafe')
    n = noise(141, 6)
    d = np.hypot((CX + 2) * .95, CYY - 6)
    h = np.clip((d - 9) * 1.25, 0, 24) * np.clip((CYY + 4) / 16, 0, 1) + (n - .5) * 5
    h = np.maximum(h, 11 - np.hypot(CX + 28, CYY + 6) * .9)
    h = np.where(h < 4, 2, 4 * np.round(h / 4) + 2)
    h[sock_dist() < 15.5] = 2
    h[(CX > 9) & (CX < 28) & (CYY > -8) & (CYY < 8)] = 2
    v.land(h, 'naranja'); v.socket(); estratos(v)
    z = BASE + 2
    # escalera tallada en la cantera
    for k in range(9): v.box(-6, 14 + 2 * k, z, 6, 2, 2 * k + 2, 'naranja'); v.box(-6, 14 + 2 * k, z + 2 * k + 2, 6, 2, 30, None)
    # horno de dos chimeneas
    v.box(11, -5, z, 15, 11, 7, 'arcilla'); v.box(10, -6, z + 7, 17, 13, 1, 'cafe'); v.box(12, -4, z + 8, 13, 9, 2, 'arcilla')
    for x, H in ((12, 13), (20, 10)):
        v.box(x, -2, z + 10, 5, 5, H, 'arcilla'); v.box(x - 1, -3, z + 10 + H, 7, 7, 2, 'cafe'); v.box(x + 1, -1, z + 10 + H - 2, 3, 3, 9, None)
    for x in (13, 20): v.box(x, -5, z, 4, 3, 4, None); v.box(x + 1, -5, z + 4, 2, 3, 1, None)
    # ladrillos apilados y vagoneta
    for x, y, nn in ((-12, 7, 3), (4, 8, 2), (-25, -12, 3), (19, -20, 3)):
        zz = v.ground(x, y)
        for k in range(nn):
            for a in range(2):
                if k % 2 == 0: v.box(x + a * 3, y, zz + k * 2, 3, 6, 2, 'arcilla' if (a + k) % 2 else 'cafe')
                else: v.box(x, y + a * 3, zz + k * 2, 6, 3, 2, 'cafe' if (a + k) % 2 else 'arcilla')
        v.box(x + 2, y, zz + 1, 1, 6, 1, None)
    return v


def desierto_ruinas():
    v = Vox('arena2', 'arena', 'cacto', 'arcilla')
    n = noise(151, 9)
    w = np.sin((CYY - CX * .5) * .3 + n * 4)
    h = 2 + 2 * np.round(np.clip(w * 1.3 + .5 + CYY / 30, 0, 3))
    h[sock_dist() < 15.5] = 2
    h[(np.abs(CX) < 19) & (CYY > 3) & (CYY < 31)] = 2
    v.land(h, 'arena'); v.socket()
    z = BASE + 2
    # plataforma y obelisco
    v.sq(0, 17, z, 32, 2, 'arena2', w2=26); v.sq(0, 17, z + 2, 28, 2, 'arena', w2=22)
    v.sq(0, 19, z + 4, 12, 3, 'arena2')
    for k in range(24): v.sq(0, 19, z + 7 + k, 8 if k < 12 else 6, 1, 'arena')
    for k in range(3): v.sq(0, 19, z + 31 + k, 6 - 2 * k, 1, 'arena2')
    for k in range(9, 28, 4): v.box(-2, 15 if k < 19 else 16, z + k, 4, 1, 2, None)
    for k in range(4): v.box(-4, 4 + k, z + k, 8, 3, 1, 'arena2')
    # columnas: enteras y rotas
    for x, y, H in ((-12, 9, 14), (9, 9, 9), (-12, 23, 7), (9, 23, 14)):
        v.box(x - 1, y - 1, z + 4, 6, 6, 1, 'arena2'); v.box(x, y, z + 5, 4, 4, H, 'arena')
        if H == 14: v.box(x - 1, y - 1, z + 5 + H, 6, 6, 2, 'arena2')
        else: v.box(x, y, z + 5 + H, 2, 4, 2, 'arena2')
    v.box(-26, 0, v.ground(-24, 1), 9, 4, 4, 'arena'); v.box(-23, 0, v.ground(-30, 1) + 2, 1, 4, 3, None)     # columna caida
    def cactus(x, y, H, brazos=True):
        zc = v.ground(x, y); v.box(x, y, zc, 3, 3, H, 'cacto')
        if brazos: v.box(x + 3, y, zc + 4, 1, 3, 2, 'cacto'); v.box(x + 4, y, zc + 5, 2, 3, 5, 'cacto'); v.box(x - 1, y, zc + 6, 1, 3, 2, 'cacto'); v.box(x - 3, y, zc + 7, 2, 3, 4, 'cacto')
        v.box(x, y + 1, zc + H, 2, 2, 1, 'arcilla')
    cactus(24, 2, 13); cactus(20, -16, 9, False); cactus(-24, 14, 10, False); cactus(-22, -18, 12)
    return v


def mar_faro():
    v = olas(Vox('mar', 'agua', 'blanco', 'piedra2', flat=True), 161)
    for w, k in ((30, 3), (26, 5), (20, 7), (16, 9)): v.sq(0, 2, BASE, w, k, 'piedra2', cut=4 if w > 16 else 2)
    for x, y, a, b, H in ((-22, -14, 8, 6, 4), (-20, -12, 4, 3, 7), (18, 18, 6, 6, 4)): v.box(x, y, BASE, a, b, H, 'piedra2')
    z = BASE + 9
    a = np.arange(N) - O + .5; X, Y = np.meshgrid(a, a, indexing='ij'); d = np.hypot(X, Y - 2)
    for k in range(24): v.g[d <= 6.6 - k * .09 + (.6 if (k // 6) % 2 else 0), z + k] = v.c('blanco')
    for k in range(3): v.g[d <= 5 + k, z + 24 + k] = v.c('piedra2')
    for k in range(6): v.g[d <= 4.2, z + 27 + k] = v.c('blanco')
    for a0 in range(4): v.box(-1 + (a0 == 0) * 4 - (a0 == 1) * 4, 1 + (a0 == 2) * 4 - (a0 == 3) * 4, z + 28, 2, 2, 3, None)
    for k in range(6): v.g[d <= 5.2 - k, z + 33 + k] = v.c('piedra2')
    v.box(-2, -6, z, 4, 4, 6, None); v.box(-1, -6, z + 6, 2, 4, 1, None)
    for k in range(4): v.box(-3, -14 + 2 * k, BASE, 6, 2, 3 + 2 * k, 'piedra2'); v.box(-3, -14 + 2 * k, BASE + 3 + 2 * k, 6, 2, 8 if k < 3 else 0, None)
    return v


def mar_naufragio():
    v = olas(Vox('mar', 'agua', 'blanco', 'tierra', flat=True), 173, None, bajo=1)
    z = BASE
    v.box(-22, -8, z, 42, 18, 3, None); v.box(-22, -8, z, 42, 18, 2, 'mar')
    # casco partido e inclinado: la proa sale del agua
    for k in range(30):
        x = -18 + k; H = 3 + k // 3; w = 10 if k < 24 else 10 - 2 * ((k - 23) // 2)
        v.box(x, 1 - w // 2, z, 1, w, H + 2, 'tierra')
        if 3 < k < 26: v.box(x, 1 - w // 2 + 2, z + H, 1, w - 4, 3, None)
        if k % 5 == 0 and k < 24: v.box(x, 1 - w // 2, z, 1, w, H + 3, 'tierra'); v.box(x, 1 - w // 2 + 2, z + H, 1, w - 4, 4, None)
    v.box(-13, -4, z + 3, 4, 3, 6, None); v.box(-6, 3, z + 5, 3, 4, 6, None)                         # boquetes
    v.box(0, 0, z, 2, 2, 27, 'tierra')
    for k in range(5): v.box(0 - k, 0, z + 14 + k, 2 + 2 * k, 2, 1, 'tierra')
    v.box(-5, 0, z + 19, 12, 2, 1, 'tierra')
    for k in range(7): v.box(-5 + k // 2, 0, z + 20 + k, 12 - k - (k % 3), 1, 1, 'blanco')
    # barriles y rocas
    for x, y in ((-20, 16), (14, -16), (20, -12)): v.sq(x, y, z, 6, 5, 'tierra', cut=1); v.sq(x, y, z + 5, 4, 1, 'tierra')
    for x, y, a, b, H in ((-24, -16, 10, 7, 4), (-22, -14, 5, 4, 8), (16, 14, 8, 8, 4), (18, 16, 3, 3, 7)): v.box(x, y, z, a, b, H, 'tierra')
    return v


F3 = {'0': '757', '1': '262', '2': '', '3': ''}
GLYPH = {'0': ('111', '101', '101', '101', '111'), '1': ('010', '110', '010', '010', '111'), '2': ('111', '001', '111', '100', '111'),
         '3': ('111', '001', '111', '001', '111'), '4': ('101', '101', '111', '001', '001'), '5': ('111', '100', '111', '001', '111'),
         '6': ('111', '100', '111', '101', '111'), '8': ('111', '101', '111', '101', '111'), '9': ('111', '101', '111', '001', '111'),
         ':': ('0', '1', '0', '1', '0')}


def texto(v, s, cx, cy, z, h, col, px=2, gap=1):
    W = sum(len(GLYPH[c][0]) * px for c in s) + gap * (len(s) - 1)
    x = cx - W // 2
    for c in s:
        g = GLYPH[c]
        for r, row in enumerate(g):
            for k, b in enumerate(row):
                if b == '1': v.box(x + k * px, cy + 5 * px // 2 - (r + 1) * px, z, px, px, h, col)
        x += len(g[0]) * px + gap


def puerto(res):
    """muelle hacia +y; cartel legible desde el lado del mar"""
    col = dict(general='crema', madera='hoja2', lana='blanco', trigo='oro', ladrillo='arcilla', mineral='violeta')[res]
    v = olas(Vox('mar', 'blanco', 'tierra', flat=True), 85 + len(res), None, bajo=1)
    z = BASE
    # muelle de tablones con dos brazos hacia los vertices
    def plank(x, y, a, b):
        v.box(x, y, z, a, b, 6, 'tierra')
        for k in range(0, a, 3): v.box(x + k, y, z + 5, 1, b, 1, None)
    plank(-14, 26, 28, 8)
    for k in range(4):
        for sx in (-1, 1):
            x = 14 + k * 1 if sx > 0 else -15 - k
            v.box(x, 28 + k, z, 1, 6 - k, 6, 'tierra')
    plank(-3, 18, 6, 8)
    for x, y in ((-14, 25), (12, 25), (-5, 19), (3, 19)): v.box(x, y, z, 2, 2, 9, 'tierra')
    # barco a lo largo de x
    bx, by = -1, 5
    v.box(bx - 17, by - 6, z, 34, 14, 12, None); v.box(bx - 17, by - 6, z, 34, 14, 2, 'mar')
    zz = z + 2
    for k, (L, W) in enumerate(((20, 6), (22, 8), (24, 10), (26, 10))):
        v.sq(bx, by + 1, zz + k, L, 1, 'tierra', cut=2, w2=W)
    v.sq(bx, by + 1, zz + 4, 26, 2, 'tierra', cut=2, w2=10); v.sq(bx, by + 1, zz + 4, 22, 2, None, cut=1, w2=6)
    v.box(bx + 9, by - 2, zz + 4, 4, 6, 4, 'tierra'); v.box(bx - 13, by, zz + 6, 2, 2, 2, 'tierra')
    v.box(bx - 1, by, zz + 3, 2, 2, 24, 'tierra')
    for k in range(14):                      # vela con bordes a 45 grados
        w = 2 + 2 * min(k + 1, 7) if k < 13 else 12
        v.box(bx - w // 2, by - 1, zz + 10 + k, w, 1, 1, col); v.box(bx - w // 2, by - 1 + 1, zz + 10 + k, w, 1, 1, col, only_empty=True)
    # carga con forma propia de cada recurso
    cz = zz + 4
    if res == 'madera':
        for a, b in ((0, 0), (2, 0), (4, 0), (1, 2), (3, 2)): v.box(bx + 2, by - 2 + a, cz + b, 6, 2, 2, col); v.box(bx - 9, by - 2 + a, cz + b, 6, 2, 2, col)
    elif res == 'mineral':
        for x, y, k in ((2, -2, 4), (4, -1, 7), (6, 0, 3), (3, 1, 5), (5, 2, 4), (-9, -2, 3), (-7, 0, 6), (-5, -1, 4), (-8, 2, 4)): v.box(bx + x, by + y, cz, 2, 2, k, col)
    elif res == 'ladrillo':
        for x0 in (2, -9):
            for k in range(2):
                for a in range(2): v.box(bx + x0 + (a * 3 if k else 0), by - 2 + (0 if k else a * 3), cz + 2 * k, 2 if k else 5, 5 if k else 2, 2, col)
            v.box(bx + x0, by - 2, cz, 5, 5, 1, col)
    elif res == 'lana':
        for x0 in (2, -9): v.box(bx + x0, by - 1, cz, 6, 4, 3, col); v.box(bx + x0 + 1, by, cz + 3, 4, 2, 1, col); v.box(bx + x0 - 1 + (x0 > 0), by, cz + 2, 2, 2, 3, col)
    elif res == 'trigo':
        for x0 in (2, -9): v.box(bx + x0 + 1, by - 1, cz, 3, 3, 4, col); v.box(bx + x0, by - 2, cz + 3, 5, 5, 2, col); v.box(bx + x0 + 2, by, cz + 5, 1, 1, 1, col)
    else:
        v.box(bx + 2, by - 2, cz, 4, 4, 4, col); v.box(bx - 8, by - 2, cz, 5, 5, 3, col); v.box(bx + 3, by - 1, cz + 3, 2, 2, 1, None)
    # cartel: numero e icono en relieve de 1 mm
    tx = 'tierra' if res in ('general', 'lana', 'trigo') else 'blanco'
    if res == 'general':
        v.box(-13, -27, z, 26, 16, 6, 'tierra'); v.box(-12, -26, z + 6, 24, 14, 1, col); texto(v, '3:1', 0, -19, z + 7, 1, tx, px=2, gap=2)
    else:
        v.box(-20, -27, z, 40, 16, 6, 'tierra'); v.box(-19, -26, z + 6, 38, 14, 1, col); texto(v, '2:1', -8, -19, z + 7, 1, tx, px=2, gap=2)
        for j, fila in enumerate(ICONO[res]):
            for i, c in enumerate(fila):
                if c == '#': v.box(6 + i, -15 - j, z + 7, 1, 1, 1, tx)
    return v


# ---------- figuras ----------
def P(*c):
    return Vox(*c, hexbase=False)


def F(*c):
    """figura en unidades de 0.5 mm. El primer color es el del jugador"""
    v = P(*c); v.fino = True; return v


RP = 18.45      # radio de la loma del poblado: 9.2 mm, cabe entre los caminos con cualquier giro. Un bloque = 1 mm = 2 unidades
ALZA = 6        # 3 mm de base bajo camino, poblado y ciudad: los saca por encima del trigo y el pasto de las losetas


def sube(v, dz=ALZA):
    """levanta todo lo construido y deja libre la parte de abajo para la base"""
    v.g[:, :, dz:] = v.g[:, :, :-dz].copy(); v.g[:, :, :dz] = 0


def camino(col='rojo'):
    """puente de bloques: 26 x 7 mm y 9 de alto, con arcos a los lados, tablones y barandal"""
    v = F(col); L, W, D = 52, 14, 6 + ALZA
    v.box(-26, -7, 0, L, W, D, col)
    for x in (-20, 4):                                                                           # dos arcos hundidos 1 mm por lado
        for k, h in ((0, 6), (2, 8), (4, 10)):
            for y in (-7, 5): v.box(x + k, y, 0, 16 - 2 * k, 2, h, None)
    for k in range(0, L, 6): v.box(-26 + k, -5, D, 4, 10, 2, col)                                 # tablones de 2 mm
    for y in (-7, 5):
        v.box(-26, y, D, L, 2, 4, col)
        for x in (-26, -14, -1, 12, 24): v.box(x, y, D + 4, 2, 2, 2, col)                         # postes
        for x in (-21, -7, 3, 17): v.box(x, y, D + 2, 4, 2, 2, None)
    return v


def circulo(r, paso=2):
    """mascara redonda hecha de bloques; r llega hasta la esquina mas lejana de cada bloque"""
    a = (np.arange(N) // paso) * paso - O + paso / 2
    x, y = np.meshgrid(a, a, indexing='ij')
    return np.hypot(np.abs(x) + paso / 2, np.abs(y) + paso / 2) <= r


def casita(v, x, y, z, w, d, h, eje, col, puerta, ventanas, alero=2, chim=None):
    """casa de bloques. (x, y) esquina, h alto del muro, eje de la cumbrera (0 = x, 1 = y). puerta y ventanas: lados 'NSEO'"""
    v.box(x + 1, y + 1, z, w - 2, d - 2, h, 'piedra'); v.box(x, y, z, w, d, 1, 'piedra')
    for px in (x, x + w - 2):
        for py in (y, y + d - 2): v.box(px, py, z, 2, 2, h, 'tierra')
    v.box(x, y, z + h - 1, w, d, 1, 'tierra')                                                    # viga
    L = (d if eje == 0 else w) + 2 * alero; k = 0
    if chim:
        cx, cy, dz = chim; v.box(cx, cy, z + h, 3, 3, L // 2 + dz, 'piedra')
    while L - 4 * k > 0:                                                                         # techo de escalones de 1 mm
        t = L - 4 * k
        if eje == 0: v.box(x - 1, y - alero + 2 * k, z + h + 2 * k, w + 2, t, 2, col)
        else: v.box(x - alero + 2 * k, y - 1, z + h + 2 * k, t, d + 2, 2, col)
        if t > 4:                                                                                # fronton hundido: se ve el borde en zigzag
            for e in (0, 1):
                if eje == 0: v.box(x - 1 if e == 0 else x + w, y - alero + 2 * k + 2, z + h + 2 * k, 1, t - 4, 2, None)
                else: v.box(x - alero + 2 * k + 2, y - 1 if e == 0 else y + d, z + h + 2 * k, t - 4, 1, 2, None)
        k += 1
    def hueco(lado, a, z0, dz, hondo):
        cx, cy = x + w // 2, y + d // 2
        if lado in 'SN': v.box(cx - a // 2, y + (0 if lado == 'S' else d - 1 - hondo), z0, a, 1 + hondo, dz, None)
        else: v.box(x + (0 if lado == 'O' else w - 1 - hondo), cy - a // 2, z0, 1 + hondo, a, dz, None)
    hueco(puerta, 2, z + 1, 4, 2)
    for l in ventanas: hueco(l, 2, z + 3, 2, 1)


def almenas(v, x, y, z, dx, dy, h, col):
    """bloques de 1 mm con huecos de 1 mm a lo largo de un muro"""
    for k in range(0, max(dx, dy) - 1, 4):
        if dx >= dy: v.box(x + k, y, z, 2, dy, h, col)
        else: v.box(x, y + k, z, dx, 2, h, col)


def torre_mayor(v, x, y, L, h, col):
    """torre de castillo: paredes lisas, una ventana por cara y azotea plana con almenas NnNnN"""
    v.box(x, y, 0, L, L, h, col); m = L // 2 - 1
    for a, b, da, db in ((m, 0, 3, 2), (m, L - 2, 3, 2), (0, m, 2, 3), (L - 2, m, 2, 3)): v.box(x + a, y + b, h - 8, da, db, 5, None)
    x, y, M = x - 1, y - 1, L + 2                                                                # corona 0.5 mm mas ancha
    v.box(x, y, h, M, M, 3, col); v.box(x + 2, y + 2, h + 2, M - 4, M - 4, 1, None)
    for a in range(0, M, 5):                                                                     # N de 1.5 mm, n de 1 mm
        for q in (0, M - 2): v.box(x + a, y + q, h + 3, 3, 2, 3, col); v.box(x + q, y + a, h + 3, 2, 3, 3, col)


def poblado(col='rojo'):
    """aldea: tres casitas a distinta altura sobre una loma de bloques, con pozo, huerto, vereda y arbol"""
    v = F(col, 'tierra', 'piedra', 'pasto')
    a = np.arange(N) // 2 * 2 - O + 1.; X, Y = np.meshgrid(a, a, indexing='ij')
    m = circulo(RP); G = v.c('pasto')
    v.g[m, 0:2] = G
    v.g[m & (Y > -5 + 2.2 * np.sin(X * .33 + .6)), 2:4] = G
    v.g[m & (Y > 0) & (X < 2 + 2 * np.sin(Y * .5)), 4:6] = G
    # vereda con escalones, medio bloque mas abajo
    v.box(1, -19, 1, 4, 12, 1, None); v.box(1, -8, 2, 4, 2, 1, 'pasto')
    casita(v, -12, 1, 6, 12, 10, 8, 0, col, 'S', 'ONE', chim=(-10, 7, 3))
    casita(v, 4, -4, 4, 10, 10, 7, 1, col, 'S', 'EN', chim=(11, 2, 3))
    casita(v, -12, -11, 2, 8, 8, 6, 1, col, 'S', 'OE', alero=1)
    # pozo con techito
    x, y = 7, -13
    v.box(x, y, 2, 6, 6, 3, 'piedra'); v.box(x + 2, y + 2, 3, 2, 2, 2, None)
    for q in (x, x + 4): v.box(q, y + 2, 5, 2, 2, 3, 'tierra')
    v.box(x - 1, y, 8, 8, 6, 1, col); v.box(x - 1, y + 1, 9, 8, 4, 1, col); v.box(x - 1, y + 2, 10, 8, 2, 1, col)
    # huerto: marco de troncos y surcos
    v.box(-4, -17, 2, 5, 7, 1, 'tierra')
    for k, q in enumerate((-4, -1)):
        for j in range(3): v.box(q, -17 + 2 * j + j // 2, 3, 2, 2, 1 + (j + k) % 2, col)
    # arbol
    x, y = 7, 7
    v.box(x + 2, y + 2, 4, 2, 2, 6, 'tierra'); v.box(x, y, 9, 6, 6, 5, col); v.box(x + 1, y + 1, 14, 4, 4, 2, col)
    # base: la loma baja 3 bloques mas y la orilla libre queda en terrazas
    sube(v); v.g[m, 0:ALZA] = G
    orilla = m & ~ndi.binary_erosion(m, np.ones((5, 5), bool)); obra = ((v.g[:, :, ALZA:] > 0) & (v.g[:, :, ALZA:] != G)).any(2)
    obra = ndi.binary_dilation(obra, np.ones((3, 3), bool)); t = noise(9, 3)[::1, ::1].repeat(2, 0).repeat(2, 1)
    for k, z in ((.38, 6), (.55, 4), (.7, 2)): v.g[orilla & ~obra & (t > k), z:] = 0
    return v


ALZA_C, PIE = 5, 8.35  # la ciudad sube 2.5 mm (con 3 ya pide borde de adherencia) sobre un pie de 8.35 mm de radio, que entra en la muralla


def planta():
    """contorno de la ciudad, puerta incluida: cabe en un circulo de 9.2 mm"""
    m = np.zeros((N, N), bool)
    for x, y, a, b in ((-8, -16, 16, 32), (-16, -8, 32, 16), (-13, -13, 26, 26), (-5, -17, 10, 5)): m[x + O:x + O + a, y + O:y + O + b] = True
    return m


def disco(r):
    """mascara redonda en la cuadricula de 0.25 mm de las figuras, para usar en talla: ninguna esquina pasa de r mm"""
    a = np.abs(np.arange(2 * N) - N + .5) * .25 + .125; x, y = np.meshgrid(a, a, indexing='ij')
    return np.hypot(x, y) <= r


def ciudad(col='rojo'):
    """ciudad amurallada: muros rectos con almenas, torres en las esquinas, puerta, casas, salon y torre mayor"""
    v = F(col, 'tierra', 'piedra')
    for x, y, a, b in ((-8, -16, 16, 32), (-16, -8, 32, 16), (-13, -13, 26, 26)): v.box(x, y, 0, a, b, 6, 'piedra')
    # muros: paso de ronda y almenas
    for x, y, a, b in ((-8, -16, 16, 3), (-8, 13, 16, 3), (-16, -8, 3, 16), (13, -8, 3, 16)): v.box(x, y, 6, a, b, 4, 'piedra')
    for x in (-16, 14): almenas(v, x, -5, 10, 2, 11, 2, 'piedra')
    almenas(v, -5, 14, 10, 11, 2, 2, 'piedra')
    # torres de esquina
    def torre(x, y, L, z, techo):
        v.box(x, y, 0, L, L, z, 'piedra'); v.box(x, y, z - 1, L, L, 1, 'tierra')
        if techo:
            for k in range((L + 2) // 2): v.box(x - 1 + k, y - 1 + k, z + 2 * k, L + 2 - 2 * k, L + 2 - 2 * k, 2, col)
        else:
            for p in range(0, L, 4):
                for q in range(0, L, 4):
                    if p in (0, L - 2) or q in (0, L - 2): v.box(x + p, y + q, z, 2, 2, 2, 'piedra')
        for p, q, a, b in ((L // 2 - 1, 0, 2, 1), (L // 2 - 1, L - 1, 2, 1), (0, L // 2 - 1, 1, 2), (L - 1, L // 2 - 1, 1, 2)): v.box(x + p, y + q, z - 5, a, b, 3, None)
    torre(-13, -13, 6, 16, False); torre(7, -13, 6, 16, False); torre(7, 7, 6, 24, True)
    # casas
    casita(v, -12, -6, 6, 8, 8, 6, 1, col, 'S', 'E', alero=1)
    casita(v, 4, -6, 6, 8, 8, 6, 1, col, 'S', 'O', alero=1)
    # salon y torre mayor
    casita(v, -3, 3, 6, 12, 10, 14, 0, col, 'S', 'SNE')
    torre_mayor(v, -12, 2, 11, 36, 'piedra')
    # puerta
    v.box(-5, -17, 0, 10, 5, 12, 'piedra'); almenas(v, -5, -17, 12, 10, 5, 2, 'piedra'); v.box(-2, -17, 2, 4, 3, 6, None); v.box(-1, -17, 8, 2, 3, 1, None)
    # base de roca: solo las puntas quedan al aire, a 45 grados, para que el pie entre en la muralla de Ciudades y Caballeros
    sube(v, ALZA_C); v.g[planta(), 0:ALZA_C] = v.c('piedra')
    def talla(f): f[~disco(PIE), 0:2 * ALZA_C] = 0
    v.talla = talla
    return v


def ficha(n, ext=False):
    c = 'rojo' if n in (6, 8) else 'negro'
    v = P('crema', c)
    a = np.arange(N) - O + .5
    x, y = np.meshgrid(a, a, indexing='ij')
    v.g[np.hypot(x, y) <= 11.1, 0:3] = 1
    texto(v, str(n), 0, 2, 3, 1, c, px=2, gap=2)
    k = 6 - abs(7 - n); w = 3 * k - 1
    for i in range(k): v.box(0 - w // 2 + 3 * i, -8, 3, 2, 2, 1, c)
    if ext:                                 # marca 5-6 hundida por debajo, para separarlas al guardar
        m = v.g[:, :, 0].copy(); v.g[:, :, 0] = 0
        for x, y in marca56(): m[int(x) + O - 1, int(y) + O] = 0
        v.g[:, :, 0] = m
    return v


# impresora de un solo color: filamento por alturas (mm). Cada salto es una pausa para cambiar el rollo
CAPAS = {
    'bosque': [(0, 'tierra'), (7, 'hoja2')], 'pradera': [(0, 'tierra'), (7, 'lima')], 'campo': [(0, 'tierra'), (9, 'oro')],
    'montana': [(0, 'piedra2'), (7, 'piedra'), (34, 'blanco')], 'colinas': [(0, 'arcilla'), (7, 'naranja'), (19, 'arcilla')], 'desierto': [(0, 'arena2'), (7, 'arena')],
    'mar_faro': [(0, 'mar'), (10, 'blanco'), (40, 'rojo')], 'mar_naufragio': [(0, 'mar'), (9, 'tierra'), (26, 'blanco')],
    'mar': [(0, 'mar'), (10, 'blanco')], 'mar_ballena': [(0, 'mar'), (10, 'blanco')], 'puerto': [(0, 'mar'), (9, 'tierra'), (14, 'crema')],
    'ficha': [(0, 'crema'), (3, 'negro')], 'poblado': [(0, 'jugador')], 'ciudad': [(0, 'jugador')], 'camino': [(0, 'jugador')], 'ladron': [(0, 'capa')]}
UNO = dict(bosque='hoja2', pradera='lima', campo='oro', montana='piedra', colinas='naranja', desierto='arena', mar='mar', mar_ballena='mar', puerto='mar',
           ficha='crema', poblado='jugador', ciudad='jugador', camino='jugador', ladron='capa')
JUG = dict(rojo='rojo', azul='azul', blanco='crudo', naranja='naranja_j')
JUG_EXT = dict(verde='verde_j', cafe='chocolate')
CATALOGO = {  # nombre: (funcion, args, cantidad)
    'bosque': (bosque, (), 4), 'pradera': (pradera, (), 4), 'campo': (campo, (), 4),
    'montana': (montana, (), 3), 'colinas': (colinas, (), 3), 'desierto': (desierto, (), 1),
    'mar': (mar, (), 6), 'mar_ballena': (mar_ballena, (), 3),
    **{f'puerto_{r}': (puerto, (r,), 4 if r == 'general' else 1) for r in ('general', 'madera', 'lana', 'trigo', 'ladrillo', 'mineral')},
    'camino': (camino, (), 60), 'poblado': (poblado, (), 20), 'ciudad': (ciudad, (), 16),
    **{f'ficha_{n}': (ficha, (n,), 1 if n in (2, 12) else 2) for n in (2, 3, 4, 5, 6, 8, 9, 10, 11, 12)}}


# ampliacion 5-6: las losetas y fichas llevan la marca 5-6 por debajo
EXTENSION = {
    'bosque_cabana': (bosque_cabana, (), 2), 'pradera_corral': (pradera_corral, (), 2), 'campo_granero': (campo_granero, (), 2),
    'montana_picos': (montana_picos, (), 2), 'colinas_cantera': (colinas_cantera, (), 2), 'desierto_ruinas': (desierto_ruinas, (), 1),
    'mar_faro': (mar_faro, (), 1), 'mar_naufragio': (mar_naufragio, (), 1), 'puerto_general': (puerto, ('general',), 1), 'puerto_lana': (puerto, ('lana',), 1),
    'camino': (camino, (), 30), 'poblado': (poblado, (), 10), 'ciudad': (ciudad, (), 8),
    **{f'ficha_{n}': (ficha, (n, True), 1) for n in (2, 3, 4, 5, 6, 8, 9, 10, 11, 12)}}
JUEGOS = {'basegame': CATALOGO, 'extension': EXTENSION}


def crear(nombre, juego='basegame'):
    """Vox terminado, o un solido de manifold3d si la figura es de prismas"""
    f, a, _ = JUEGOS[juego][nombre]
    v = f(*a)
    if not isinstance(v, Vox): return v
    v.ext = juego == 'extension'
    return v.finish()
