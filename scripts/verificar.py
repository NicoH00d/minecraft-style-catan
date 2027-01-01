"""Encaje de todas las piezas sobre todas las losetas, en todos los giros. Uso: python verificar.py [basegame] [extension] [cities]
Sin argumentos revisa todo. Cada numero es el volumen de choque en mm3: 0 = cabe.
holgura = la menor distancia en mm entre el terreno y lo que se le pone encima (camino, poblado, ciudad, muralla con metropolis y caballeros)"""
import numpy as np, manifold3d as m3, sys
from multiprocessing import Pool
from generar import *
import functools, ladron as LAD, caballeros as CAB
L = 79 / 3 ** .5; G = 79 / 2; CC = 'cities-and-knights'
TORRE = (-3.25, 3.75, 19 + ALZA_C / 2)                              # donde se encaja la metropolis en la ciudad


@functools.lru_cache(None)
def pieza(n, juego='basegame'):
    if n == 'ladron': return LAD.armado()
    if n == 'activo': return m3.Manifold.batch_boolean([CAB.caballero_activo(k) for k in (1, 2, 3)], m3.OpType.Add)      # los tres niveles juntos, con yelmo
    if n == 'metropolis':                              # ciudad sobre muralla con los tres remates a la vez
        c = pieza('ciudad') + m3.Manifold.batch_boolean([pieza('metropolis_' + k, CC).translate(TORRE) for k in ('comercio', 'politica', 'ciencia')], m3.OpType.Add)
        return c.translate((0, 0, MURO / 2)) + pieza('muralla', CC)
    v = crear(n, juego)
    if isinstance(v, m3.Manifold): return v
    m = solid(v.f > 0, v.esc); return m + hexbase(v.flat, v.ext) if v.hexbase else m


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


def choque(a, b): return (a ^ b).volume()


def chk(a):
    """una loseta contra todo lo que se le puede poner encima"""
    juego, n = a; t = pieza(n, juego); f = crear(n, juego).flat; a0 = 90 if f else 0; r = {}; alto = t.trim_by_plane((0, 0, 1), BASE + .05); hol = []      # alto = terreno sin la placa donde se apoyan las piezas
    hol += [alto.min_gap(pieza('camino').rotate((0, 0, 90)).translate((G, 0, BASE)).rotate((0, 0, 60 * k + a0)), 5) for k in range(6)]
    r['camino'] = max(choque(t, pieza('camino').rotate((0, 0, 90)).translate((G, 0, BASE)).rotate((0, 0, 60 * k + a0))) for k in range(6))
    for p in ('poblado', 'ciudad', 'metropolis', 'activo'):
        r[p] = max(choque(t, pieza(p).rotate((0, 0, q)).translate((L, 0, BASE)).rotate((0, 0, 60 * k + 30 + a0))) for k in range(6) for q in ((0, 45, 90, 200) if p != 'metropolis' else (0, 90, 180, 270)))
        hol += [alto.min_gap(pieza(p).rotate((0, 0, 20)).translate((L, 0, BASE)).rotate((0, 0, 60 * k + 30 + a0)), 5) for k in range(6)]
    r['holgura'] = f'{min(hol):.2f} mm'
    if not f:
        r['ficha'] = choque(t, pieza('ficha_10').translate((0, CY, BASE)))
        r['ladron'] = max(choque(t, pieza('ladron').rotate((0, 0, q)).translate((0, CY, z))) for q in range(-90, 91, 15) for z in (BASE, BASE + 4))
        libres = [q for q in range(0, 360, 15) if choque(t, pieza('mercader', CC).rotate((0, 0, q)).translate((0, CY, BASE + 2))) < .01]
        r['mercader'] = 0 if len(libres) >= 6 else 1; r['giros libres del mercader'] = f'{len(libres)}/24'
    return f'{juego} {n}', r


def cruces():
    """todo lo que convive en un cruce: caminos de 9 mm contra cada pieza en 24 giros, y las piezas que se montan una en otra"""
    out = []; road = pieza('camino'); x0, _, _, x1, _, alto = road.bounding_box(); hueco = (L - (x1 - x0)) / 2
    for n in ('poblado', 'ciudad', 'metropolis', 'activo'):
        m = pieza(n); v = np.asarray(m.to_mesh().vert_properties)[:, :3]; rad = np.hypot(v[:, 0], v[:, 1])[v[:, 2] <= alto].max()
        out.append((f'camino contra {n}', max(choque(road.translate((L / 2, 0, 0)), m.rotate((0, 0, q))) for q in range(0, 360, 15)), f'holgura {hueco - rad:.2f} mm'))
    c, mu = pieza('ciudad'), pieza('muralla', CC)
    out.append(('ciudad en la muralla, en los 4 giros', max(choque(c.rotate((0, 0, q)).translate((0, 0, MURO / 2)), mu) for q in (0, 90, 180, 270)), ''))
    for k in ('comercio', 'politica', 'ciencia'): out.append((f'metropolis_{k} en la torre', choque(c, pieza('metropolis_' + k, CC).translate(TORRE)), ''))
    for k in (1, 2, 3): out.append((f'yelmo en caballero_{k}', choque(CAB.caballero(k), CAB.yelmo().translate((0, 0, CAB.ESC * k + 15.7))), ''))
    me = pieza('mercader', CC)
    for n in ('ficha_10', 'ficha_6', 'ficha_8'): out.append((f'mercader alrededor de {n}', max(choque(pieza(n), me.rotate((0, 0, q)).translate((0, 0, 2))) for q in range(0, 360, 15)), ''))
    out.append(('mercader y ladron en la misma ficha', min(max(choque(pieza('ladron').rotate((0, 0, q)).translate((0, 0, 4)), me.rotate((0, 0, g)).translate((0, 0, 2))) for q in (-35, 0, 35)) for g in range(0, 360, 15)), ''))
    fl, ba = pieza('flota_barbara', CC), pieza('barco_barbaro', CC)
    out.append(('barco en las 8 casillas', max(choque(fl, ba.rotate((0, 0, 45 + 45 * k if k < 7 else 90)).translate((26 * np.cos(np.radians(-45 + 45 * k)), 26 * np.sin(np.radians(-45 + 45 * k)) - (k == 7), BASE + 4))) for k in range(8)), ''))
    cu, mk = pieza('cuadro_mejoras', CC), pieza('marcador', CC)
    out.append(('marcador en los 15 peldanos', max(choque(cu, mk.translate((*asiento(r, c), 2 + 2 * c))) for r in range(3) for c in range(1, 6)), ''))
    q = list(LAD.partes().values()); out.append(('partes del ladron entre si', max(choque(a, b) for i, a in enumerate(q) for b in q[:i]), ''))
    return out


if __name__ == '__main__':
    for n in ('camino', 'ciudad', 'poblado', 'ficha_10', 'ladron', 'activo', 'metropolis'): pieza(n)     # una sola vez, lo heredan los procesos
    pieza('mercader', CC); pide = sys.argv[1:]; mal = 0
    with Pool(4) as p:
        T = [(j, n) for j in ('basegame', 'extension') if not pide or j in pide for n in JUEGOS[j] if crear(n, j).hexbase]
        for n, r in p.imap(chk, T):
            ok = max(x for x in r.values() if not isinstance(x, str)) < .01; mal += not ok
            print(f'{n:28s}', 'OK     ' if ok else 'REVISAR', {k: (round(x, 2) if not isinstance(x, str) else x) for k, x in r.items()}, flush=True)
    if not pide or 'cities' in pide:
        for n, x, nota in cruces(): mal += x > .01; print(f'{n:40s}', 'OK     ' if x < .01 else 'REVISAR', round(x, 3), nota)
    print(imanes()); print('por revisar:', mal)
