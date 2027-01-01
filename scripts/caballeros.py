"""Ciudades y Caballeros: figuras de prismas lisos (caballeros, yelmo y mercader), de pie, en una sola pieza y sin soportes.
Frente = -y. Medidas en mm. 1 cuadro de la figura = 0.625 mm: cabeza 5, torso 5 x 7.5, piernas 7.5"""
import manifold3d as m3
ESC = 1.5                      # alto de cada escalon de la base: 1, 2 o 3 segun el nivel
CAB, LUZ, PARED = 5., .25, 1.1  # cabeza, holgura del yelmo por lado y grosor del yelmo


def caja(x0, x1, y0, y1, z0, z1): return m3.Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))
def une(*p): return m3.Manifold.batch_boolean(list(p), m3.OpType.Add)
def abre(a, b):
    """tronco entre dos rectangulos (x0, x1, y0, y1, z): reparte un voladizo a 45 grados"""
    return m3.Manifold.batch_hull([caja(*r[:4], r[4], r[4] + .01) for r in (a, b)])


def peana(n):
    """base de n escalones con esquinas de bloque; radio 8.5 mm"""
    return une(*[caja(-a + k, a - k, -b + k, b - k, 0, ESC * (k + 1)) for k in range(n) for a, b in ((7.5, 3.5), (3.5, 7.5), (6, 6))])


def brazo(s, z, y=0):
    """brazo recto. La mano siempre descansa en algo que llega al suelo: nunca cuelga. s = lado (-1 derecha del caballero, 1 izquierda)"""
    b = caja(2.4, 5, y - 1.25, y + 1.25, z + 7.5, z + 15)
    return b if s > 0 else b.mirror((1, 0, 0))


def vara(s, z):
    """hoja o vaina plantada en la base; se ensancha a 45 grados bajo la mano"""
    m = une(caja(3, 4.5, -.7, .7, 0, z + 6.9), abre((3, 4.5, -.7, .7, z + 6.9), (2.5, 5, -1.25, 1.25, z + 7.5)))
    return m if s > 0 else m.mirror((1, 0, 0))


def caballero(nivel):
    z = ESC * nivel; h = z + 15.6                                       # suelo de los pies y barbilla
    p = [peana(nivel),
         caja(-2.5, 2.5, -1.25, 1.25, 0, z + 8) - caja(-.3, .3, -2, -.7, z, z + 3.2) - caja(-.3, .3, .7, 2, z, z + 3.2),   # piernas
         caja(-2.5, 2.5, -1.6, 1.6, z + 3, z + 15) - caja(-.3, .3, -2, -1.1, z + 3, z + 6.6),                                # tunica con abertura
         caja(-2.5, 2.5, -1.95, 1.95, z + 7, z + 8),                                                                       # cinturon
         caja(-.6, .6, -2.05, 0, z + 8.6, z + 14.4), caja(-1.9, 1.9, -2.05, 0, z + 11.4, z + 12.6),                           # cruz
         abre((-2.5, 2.5, -1.6, 1.6, h - .9), (-2.5, 2.5, -2.5, 2.5, h)),                                                   # cuello de malla
         caja(-2.5, 2.5, -2.5, 2.5, h, h + CAB) - (caja(-1.8, 1.8, -3, -1.9, h + .9, h + 4.1) - caja(-.55, .55, -3, 0, h + .9, h + 2.9)),
         brazo(-1, z), brazo(1, z)]
    # espada plantada bajo la mano derecha; la izquierda descansa en la vaina o en el escudo
    p += [vara(-1, z), caja(-5.4, -2.3, -.7, .7, z + 5.2, z + 6.2), abre((-4.5, -3, -.7, .7, z + 4.3), (-5.4, -2.3, -.7, .7, z + 5.2))]
    if nivel == 1: p.append(vara(1, z))
    if nivel > 1:                                                      # escudo apoyado en el suelo, pegado al brazo izquierdo
        e = une(*[caja(3.6 - w, 3.6 + w, -2.9, -1.2, a, b) for w, a, b in ((1, 0, z + 1), (1.75, z + 1, z + 2), (2.5, z + 2, z + 3.25), (3, z + 3.25, z + 10.5))])
        p += [e, caja(3.1, 4.1, -3.4, -2, z + 2, z + 10), caja(1.2, 6, -3.4, -2, z + 6.6, z + 7.6),
              abre((2.5, 5, -1.25, -1.2, z + 5), (2.5, 5, -1.25, 1.25, z + 7.5))]
    if nivel > 2:                                                      # capa hasta el suelo y hombreras
        p += [caja(-4.4, 4.4, 1.2, 2.5, 0, z + 14.4)]
        for s in (0, 1):
            m = une(caja(2.4, 5.7, -1.95, 1.95, z + 13.3, z + 15.3), abre((2.4, 5, -1.25, 1.25, z + 12.6), (2.4, 5.7, -1.95, 1.95, z + 13.3)))
            p.append(m if s else m.mirror((1, 0, 0)))
    return une(*p)


def yelmo():
    """se pone sobre la cabeza del caballero activo. Entra con 0.25 mm por lado; se imprime tal cual"""
    c = CAB / 2 + LUZ; e = c + PARED; d = CAB - .1; H = d + 1.2
    m = une(caja(-e, e, -e, e, 0, H), caja(-.7, .7, -e - .5, e, 0, H), caja(-.7, .7, -e - .5, e, H - .1, H + .9))    # refuerzo que sube por la frente y corona
    m = m + caja(-e, e, -e - .5, 0, 2.2, 2.9) + abre((-e, e, -e, 0, 1.7), (-e, e, -e - .5, 0, 2.2))
    for s in (-1, 1):
        x0, x1 = sorted((s * .7, s * 2.6)); m -= caja(x0, x1, -9, 0, 2.9, 4.1)                                              # visor
    return m - caja(-c, c, -c, c, -1, d)


def caballero_activo(nivel): return caballero(nivel) + yelmo().translate((0, 0, ESC * nivel + 15.7))


RA, RB = 11.95, 13.9           # aro del mercader: pasa por fuera de la ficha y dentro del claro de la loseta


def mercader():
    """aro de mercado que rodea la ficha: el numero queda a la vista y el ladron cabe adentro. El comerciante va en un lado, mirando al numero"""
    z = .8; h = z + 15.4; Y = 12.4                                        # Y = distancia del cuerpo al centro
    p = [m3.Manifold.cylinder(1.8, RB, RB, 24).rotate((0, 0, 7.5)),
         caja(-2.5, 2.5, Y - 1.5, Y + 1.4, 0, z + 15), caja(-2.5, 2.5, Y - 1.85, Y + 1.4, z + 6.6, z + 7.6),                                  # tunica larga y cinturon
         abre((-2.5, 2.5, Y - 1.5, Y + 1.4, h - 1), (-2.5, 2.5, Y - 2.5, Y + 2.5, h)), caja(-2.5, 2.5, Y - 2.5, Y + 2.5, h, h + CAB),           # cabeza
         caja(-.6, .6, Y - 3.3, Y - 2.5, h + .9, h + 2.7), abre((-.6, .6, Y - 2.6, Y - 2.4, h + .1), (-.6, .6, Y - 3.3, Y - 2.4, h + .9)),       # nariz
         abre((-2.5, 2.5, Y - 2.5, Y + 2.5, h + 2.9), (-4, 4, Y - 4, Y + 4, h + 4.4)), caja(-4, 4, Y - 4, Y + 4, h + 4.4, h + 5.2),              # sombrero
         caja(-2.5, 2.5, Y - 2.5, Y + 2.5, h + 5, h + 7.4)]
    for s in (-1, 1):                                                    # costal amarrado bajo cada mano
        c = une(caja(2.4, 5.1, Y - 1.5, Y + 1.1, 0, z + 5.4), abre((2.4, 5.1, Y - 1.5, Y + 1.1, z + 5.4), (2.7, 4.8, Y - 1.2, Y + .8, z + 5.9)),
                caja(3, 4.5, Y - .9, Y + .5, z + 5, z + 7), abre((3, 4.5, Y - .9, Y + .5, z + 6.8), (2.5, 5, Y - 1.35, Y + 1.15, z + 7.5)))
        p += [c if s > 0 else c.mirror((1, 0, 0)), brazo(s, z, Y - .1)]
    for a, l, t in ((62, 2.6, 4.4), (78, 2.6, 3), (118, 3, 3.6), (242, 2.6, 3.6), (258, 3, 5), (298, 2.6, 3)):                                  # cajas
        p.append(caja(-l / 2, l / 2, RA - .3, RB - .25, 0, t).rotate((0, 0, a)))
    hueco = une(m3.Manifold.cylinder(2.2, RA, RA, 64).translate((0, 0, -1)), m3.Manifold.cylinder(RA - 8, RA, 8, 64).translate((0, 0, 1.2)))     # ficha, y 45 grados hacia el comerciante
    return une(*p) - hueco - m3.Manifold.cylinder(3, 10.5, 10.5, 24)


FIGURAS = {**{f'caballero_{n}': (caballero, (n,)) for n in (1, 2, 3)}, 'yelmo': (yelmo, ()), 'mercader': (mercader, ())}
