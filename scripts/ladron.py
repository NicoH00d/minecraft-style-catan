"""Ladron: figura de prismas lisos (cabeza, torso, brazos y piernas), mano derecha levantada a 45 grados y hacha.
Sale en 4 partes acostadas en la misma cama, sin soportes: cuerpo, cabeza, hacha y base."""
import manifold3d as m3
HACHA = ('.....##...', '.##..##...', '####.##...', '#######.#.', '##########', '##########', '##########', '#######.#.', '####.##...', '.##..##...',
         '.....##...', '.....##...', '.....##...', '.....##...', '.....##...', '.....##...')
PX = .9                        # mm por cuadro del hacha; mango de 1.8 mm
B, PIE = 2., 1.2               # grosor de la base y cuanto entran los pies
Z1 = B + 12; Z2 = Z1 + 12      # cadera y hombros
CUELLO, LUZ = .6, .5           # separacion de la cabeza y ranura entre partes
HOMBRO = Z2 - 2; D = .5 ** .5
MX, MY, MZ = -6.5, -6.8 * D, HOMBRO + 6.8 * D - .7     # hueco de la mano: centro y fondo


def caja(x0, x1, y0, y1, z0, z1): return m3.Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def cuerpo():
    m = caja(-4, 4, -2, 2, Z1, Z2)
    for s in (0, 1):
        a, b = (.3, 4) if s else (-4, -.3)
        m += caja(a, b, -2, 2, B - PIE, Z1 - LUZ) + caja(a + .6, b - .6, -1.4, 1.4, Z1 - 1, Z1 + 1)
    m += caja(4 + LUZ, 8 + LUZ, -2, 2, Z2 - 12, Z2) + caja(3, 5, -1.2, 1.2, Z2 - 11, Z2 - .8)           # brazo abajo
    alza = lambda x0, x1: caja(x0, x1, -2, 2, -10, 2).rotate((-135, 0, 0)).translate((0, 0, HOMBRO)) ^ caja(-20, 20, -30, 2, 0, 90)
    m += alza(-8 - LUZ, -4 - LUZ) + (alza(-8, -3) ^ caja(-5, -3, -1.2, 1.2, Z1 + 1, Z2 - .8))              # brazo levantado
    m += caja(-2.4, 2.4, -1.6, 2, Z2 - 1, Z2 + CUELLO) + caja(-1.7, 1.7, -1.4, 2, Z2, Z2 + CUELLO + 2.6)  # cuello y espiga
    return m - caja(MX - 1.1, MX + 1.1, MY - 1.1, MY + 1.1, MZ, 90)


def cabeza():
    c = Z2 + CUELLO                                                    # barbilla
    nariz = caja(-1, 1, -6, -3, c - .7, c + 2.8) - caja(-9, 9, 0, 9, -9, 0).rotate((45, 0, 0)).translate((0, -4, c - .7))   # cuna a 45 oculta detras
    return caja(-4, 4, -4, 4, c, c + 8) + nariz - caja(-1.9, 1.9, -1.6, 2.2, Z2, c + 3)


def base():
    e = caja(-8.5, 8.5, -8.5, 8.5, 0, B) ^ caja(-11, 11, -11, 11, 0, B).rotate((0, 0, 45))   # esquinas a 45 para entrar en el hueco de la ficha
    return e.translate((0, -1, 0)) - caja(-4.15, 4.15, -2.15, 2.15, B - PIE, 9)


def hacha():
    """acostada sobre la cama, mango en x=0"""
    n = len(HACHA); q = []
    for j, f in enumerate(HACHA):
        i = 0
        while i < len(f):
            k = i
            while k < len(f) and f[k] == '#': k += 1
            if k > i: q.append(caja((i - 6) * PX, (k - 6) * PX, (n - 1 - j) * PX, (n - j) * PX, 0, 1.8))
            i = max(k, i + 1)
    return m3.Manifold.batch_boolean(q, m3.OpType.Add)


def hacha_puesta():                                                    # filo hacia el frente
    return hacha().rotate((90, 0, 90)).translate((MX - .9, MY, MZ))


def partes(): return {k: m.translate((0, 1, 0)) for k, m in dict(cuerpo=cuerpo(), cabeza=cabeza(), hacha=hacha_puesta(), base=base()).items()}   # base centrada en el origen


def armado(): return m3.Manifold.batch_boolean(list(partes().values()), m3.OpType.Add)


def cama():
    """las 4 partes acomodadas para imprimir juntas"""
    b = cuerpo().rotate((-90, 0, 0)); c = cabeza().rotate((-90, 0, 0)); out = []; x = 0
    for m in (b, base(), c, hacha()):
        l = m.bounding_box(); out.append(m.translate((x - l[0], -(l[1] + l[4]) / 2, -l[2]))); x += l[3] - l[0] + 5
    return m3.Manifold.compose(out) if hasattr(m3.Manifold, 'compose') else m3.Manifold.batch_boolean(out, m3.OpType.Add)
