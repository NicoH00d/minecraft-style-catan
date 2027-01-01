"""Revisa que cada modelo se pueda imprimir bien. Uso: python auditar.py [juegos] [nombres]
  cuerpos/cerrada  una sola pieza, malla sin huecos (lee el STL exportado)
  cama             lado mas largo en mm y area que toca la cama en mm2
  fina             volumen en mm3 de partes de menos de 0.75 mm de ancho (con boquilla 0.4 salen debiles)
  esbelta          parte delgada mas larga: alto en mm / ancho en mm (mas de 8 veces se marca)
  voladizo         lo mas que una capa sale de la de abajo, en mm, y cuantas partes empiezan en el aire"""
import sys, struct
from multiprocessing import Pool
from generar import *
import ladron as LAD
FINA, ESB = .75, 8


def lee_stl(p):
    b = open(p, 'rb').read(); n = struct.unpack('<I', b[80:84])[0]
    q = np.frombuffer(b[84:], np.dtype([('n', '<3f4'), ('v', '<9f4'), ('a', '<u2')]))['v'].reshape(n * 3, 3)
    V, i = np.unique(np.round(q * 1e4).astype(np.int64), axis=0, return_inverse=True)
    return V / 1e4, i.reshape(-1, 3)


def capas(m, paso=.25, e=.25):
    """el solido hecho cuadricula de 0.25 mm, para medirlo todo igual"""
    x0, y0, _, x1, y1, z1 = m.bounding_box(); nx, ny = int(np.ceil((x1 - x0) / e)) + 4, int(np.ceil((y1 - y0) / e)) + 4
    from PIL import Image, ImageDraw
    out = []
    for z in np.arange(paso / 2, z1, paso):
        im = Image.new('1', (nx, ny)); acc = np.zeros((ny, nx), bool)
        for c in m.slice(float(z)).to_polygons():
            a = np.asarray(c); im = Image.new('1', (nx, ny)); ImageDraw.Draw(im).polygon([((px - x0) / e + 1.5, (py - y0) / e + 1.5) for px, py in a], fill=1); acc ^= np.asarray(im)
        out.append(acc)
    return np.array(out), e


def mide(a):
    juego, n = a; D = f'{OUT}/{juego}'; V, T = lee_stl(f'{D}/stl/{n}.stl'); ok = cerrada(T)
    m = m3.Manifold(m3.Mesh(np.asarray(V, np.float32), np.asarray(T, np.uint32))); m = m.translate((0, 0, -m.bounding_box()[2])); b = m.bounding_box()
    G, e = capas(m); k = int(round(FINA / e)); cuad = np.ones((k, k), bool)
    def delgado(g):                                                      # lo que no llega a 0.75 mm de ancho y sobresale mas de medio milimetro: una esquina no cuenta
        o = ndi.binary_opening(g, cuad); r = g & ~o
        return r & (ndi.distance_transform_edt(~o) * e > .5) if r.any() else r
    l, q = ndi.label(np.array([delgado(g) for g in G])); s = ndi.find_objects(l); A = np.bincount(l.ravel())[1:]
    vol = sum(a for a, c in zip(A, s) if c[0].stop - c[0].start > 2) * e ** 3        # una arista de medio milimetro de alto no es pared
    # partes esbeltas: islas de menos de 9 mm2 por capa que siguen hacia arriba
    chica = np.zeros_like(G)
    for z, g in enumerate(G):
        l, q = ndi.label(g)
        if q: ar = np.bincount(l.ravel()) * e * e; ar[0] = 1e9; chica[z] = ar[l] < 9
    l, q = ndi.label(chica); peor = (0, 0, 1)
    for i, s in enumerate(ndi.find_objects(l)):
        h = (s[0].stop - s[0].start) * e; c = l[s] == i + 1; w = (c.sum(axis=(1, 2)).min() ** .5) * e; x = h / w
        if x > peor[0]: peor = (x, h, w)
    sale = isl = 0                                                       # voladizo e islas sobre la misma cuadricula
    for z in range(1, len(G)):
        nuevo = G[z] & ~G[z - 1]
        if not nuevo.any(): continue
        d = ndi.distance_transform_edt(~G[z - 1]) * e; l2, q2 = ndi.label(G[z])
        toca = np.unique(l2[G[z] & G[z - 1]]); isl += len([i for i in range(1, q2 + 1) if i not in toca]); sale = max(sale, d[nuevo & np.isin(l2, toca)].max(initial=0))
    cama = G[0].sum() * e * e; lado = max(b[3] - b[0], b[4] - b[1], b[5])
    mal = [t for t, x in (('malla', not ok), ('cuerpos', len(m.decompose()) != (4 if n == 'ladron' else 1)), ('grande', lado > 170), ('fina', vol > .5), ('esbelta', peor[0] > ESB), ('islas', isl > 0)) if x]
    return f'{juego:22s} {n:20s} {lado:5.1f} mm  cama {cama:6.0f}  cerrada {ok}  fina {vol:5.1f}  esbelta {peor[1]:4.1f}/{peor[2]:3.1f}  voladizo {sale:4.2f} islas {isl}  ' + ('REVISAR ' + ', '.join(mal) if mal else 'bien')


if __name__ == '__main__':
    pide = sys.argv[1:]; J = [j for j in JUEGOS if j in pide] or list(JUEGOS); solo = [n for n in pide if n not in JUEGOS]; vistos = set(); T = []
    for j in J:
        for n in [*JUEGOS[j], *(['ladron'] if j == 'basegame' else [])]:
            b = open(f'{OUT}/{j}/stl/{n}.stl', 'rb').read()
            if b in vistos or solo and n not in solo: continue          # el mismo archivo en dos carpetas se revisa una vez
            vistos.add(b); T.append((j, n))
    with Pool(4) as p:
        for r in p.imap(mide, T): print(r, flush=True)
