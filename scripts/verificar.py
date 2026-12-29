"""Encaje: caminos en los 6 lados, ciudades en los 6 vertices, ficha y ladron en el hueco. Uso: python verificar.py [basegame|extension]"""
import numpy as np, manifold3d as m3, sys
from multiprocessing import Pool
from generar import *
G = 79 / 2; L = 79 / 3 ** .5
import functools, ladron as LAD
@functools.lru_cache(None)
def pieza(n, juego='basegame'):
    if n == 'ladron': return LAD.armado()
    v = crear(n, juego); m = solid(v.f > 0, v.esc); return m + hexbase(v.flat, v.ext) if v.hexbase else m
def imanes():
    """en cada giro relativo: el iman cabe, queda alineado con el del vecino y con polo opuesto"""
    def pos(flat, giro, cx, cy):
        out = []
        for a in lados(flat):
            t = np.radians(a + giro); n = np.array([np.cos(t), np.sin(t)]); u = np.array([-n[1], n[0]])
            out += [((cx, cy) + n * AP + u * s * IMAN_X, s, n) for s in (1, -1)]
        return out
    ok = True; par = 0
    for fa, fb in ((0, 0), (0, 1), (1, 1)):
        for ga in range(0, 360, 60):
            for gb in range(0, 360, 60):
                A = pos(fa, ga + 30 * fa, 0, 0); B = pos(fb, gb + 30 * fb, 79, 0)
                m = [(np.linalg.norm(p - q), s, r) for p, s, n in A for q, r, k in B if np.linalg.norm(p - q) < 3]
                ok &= len(m) == 2 and all(abs(d - (79 - 2 * AP)) < 1e-6 and s == -r for d, s, r in m); par += len(m)
    for f in (False, True):
        b = hexbase(f); im = m3.Manifold.cylinder(IMAN_H, IMAN_D / 2, IMAN_D / 2, 48).rotate((0, 90, 0))
        ok &= max((b ^ im.translate((AP - IMAN_H, s * IMAN_X, IMAN_Z)).rotate((0, 0, a))).volume() for a in lados(f) for s in (1, -1)) < 1e-6
        ok &= b.genus() == 0 and len(b.decompose()) == 1
    return f'imanes: {par} parejas probadas, alineadas y con polo opuesto, caben en el hueco: {ok}. separacion {79 - 2 * AP:.1f} mm'
def chk(a):
    juego, n = a; t = pieza(n, juego); f = crear(n, juego).flat; r = []
    road, city, tok, rob = pieza('camino'), pieza('ciudad'), pieza('ficha_10'), pieza('ladron')
    a0 = 90 if f else 0
    r.append(max((t ^ road.rotate((0, 0, 90)).translate((G, 0, BASE)).rotate((0, 0, 60 * k + a0))).volume() for k in range(6)))
    r.append(max((t ^ city.rotate((0, 0, q)).translate((L, 0, BASE)).rotate((0, 0, 60 * k + 30 + a0))).volume() for k in range(6) for q in (0, 45, 90, 200)))
    if not f:
        r.append((t ^ tok.translate((0, CY, BASE))).volume()); r.append(max((t ^ rob.rotate((0, 0, q)).translate((0, CY, z))).volume() for q in range(-90, 91, 15) for z in (BASE, BASE + 4)))
    r.append(max((t ^ pieza('poblado').rotate((0, 0, q)).translate((L, 0, BASE)).rotate((0, 0, 60 * k + 30 + a0))).volume() for k in range(6) for q in (0, 45, 90, 200)))
    return f'{juego[:4]} {n}', [round(x, 3) for x in r]
if __name__ == '__main__':
    for n in ('camino', 'ciudad', 'poblado', 'ficha_10', 'ladron'): pieza(n)     # una sola vez, lo heredan los procesos
    with Pool(4) as p:
        juegos = [j for j in JUEGOS if j in sys.argv] or list(JUEGOS)
        for n, r in p.imap(chk, [(j, n) for j in juegos for n in JUEGOS[j] if crear(n, j).hexbase]): print(f'{n:22s} choque mm3 [camino, ciudad, (ficha, ladron), poblado] =', r, 'OK' if max(r) < .01 else 'REVISAR')
    print(imanes()); road, city = pieza('camino'), pieza('ciudad')
    q = list(LAD.partes().items())
    print('partes del ladron entre si:', round(max((a ^ b).volume() for i, (_, a) in enumerate(q) for _, b in q[:i]), 4))
    for n in ('ciudad', 'poblado'): m = pieza(n); print(f'camino/{n}:', round(max((road.translate((L / 2, 0, 0)) ^ m.rotate((0, 0, q))).volume() for q in range(0, 360, 15)), 4))
