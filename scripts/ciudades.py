"""Ciudades y Caballeros y su ampliacion 5-6: piezas de bloques y catalogos. Las figuras estan en caballeros.py"""
from piezas import *
import caballeros as CAB

# dibujos propios de 10 x 10 cuadros: comercio, politica, ciencia y barbaros
SIGNO = dict(
    comercio=('....##....', '##########', '.#..##..#.', '.#..##..#.', '###.##.###', '###.##.###', '....##....', '....##....', '..######..', '.########.'),
    politica=('#...##...#', '#...##...#', '##.####.##', '##.####.##', '##########', '##########', '##########', '..........', '##########', '##########'),
    ciencia=('..######..', '...####...', '...#..#...', '...#..#...', '..#....#..', '.#......#.', '.########.', '##########', '##########', '.########.'),
    barco=('..######..', '..######..', '..######..', '..######..', '....##....', '#...##...#', '##..##..##', '##########', '##########', '.########.'))
GLYPH['7'] = ('111', '001', '011', '010', '010')
MURO = 10                                  # suelo de la muralla, 5 mm: eso sube la ciudad


def radio():
    """distancia al centro y angulo de cada celda"""
    a = np.arange(N) - O + .5; X, Y = np.meshgrid(a, a, indexing='ij'); return np.hypot(X, Y), np.degrees(np.arctan2(Y, X))


def muralla(col='rojo'):
    """va debajo de la ciudad: redonda, 7 mm de alto, con doce almenas que abrazan el pie. La ciudad entra en los cuatro giros"""
    v = F(col); d, ang = radio(); v.g[d < 20, 0:MURO + 4] = v.c(col)
    v.g[(d > 10) & ((ang + 7.5) % 30 >= 15), MURO + 1:MURO + 4] = 0                                             # NnNnN
    for x, y, a, b in ((-1, 16, 2, 3), (-19, -1, 3, 2), (16, -1, 3, 2)): v.box(x, y, 3, a, b, 5, None)           # saeteras
    v.box(-3, -19, 0, 6, 4, 6, None); v.box(-2, -19, 6, 4, 4, 1, None); v.box(-1, -19, 7, 2, 4, 1, None)         # puerta
    p = planta().repeat(2, 0).repeat(2, 1) & disco(PIE); p = p | np.rot90(p) | np.rot90(p, 2) | np.rot90(p, 3)
    def talla(f): f[~disco(9.4)] = 0; f[ndi.binary_dilation(p, np.ones((3, 3), bool)), 2 * MURO:] = 0            # hueco del pie con 0.25 mm de holgura
    v.talla = talla
    return v


def remate(col):
    """tapa de 9 mm que se encaja sobre las almenas de la torre mayor"""
    v = F(col); v.sq(0, 0, 0, 18, 7, col, cut=1); v.sq(0, 0, 0, 14, 4, None); v.z0 = 7
    return v


def metropolis_politica(col='rojo'):
    """corona"""
    v = remate(col)
    v.sq(0, 0, 7, 18, 2, col, cut=1)
    for s in (-9, 5):
        for t in (-9, 5): v.box(s, t, 9, 4, 4, 3, col); v.box(s + 1, t + 1, 12, 2, 2, 1, col)
    for k, h in ((4, 2), (3, 4), (2, 6), (1, 8)):
        for q in (-9, 6): v.box(-k, q, 9, 2 * k, 3, h - 1, col); v.box(q, -k, 9, 3, 2 * k, h - 1, col)
    v.sq(0, 0, 7, 12, 12, None)
    for q in (-10, 9): v.box(-1, q, 3, 2, 1, 3, col); v.box(q, -1, 3, 1, 2, 3, col)                               # joyas
    return v


def metropolis_comercio(col='rojo'):
    """puesto de mercado con toldo a rayas"""
    v = remate(col)
    v.sq(0, 0, 7, 14, 6, col)
    for q in (-7, 4): v.box(-5, q, 7, 10, 3, 4, None); v.box(-4, q, 11, 8, 3, 1, None)                            # mostradores
    for k in range(4): v.box(-7 - min(k, 2), -7 - min(k, 2), 11 + k, 14 + 2 * min(k, 2), 14 + 2 * min(k, 2), 1, col)
    for a in range(6):                                                                                            # franjas anchas, una alta y una baja
        for k in range(6): v.box(-9 + 3 * a, -9 + k, 14 + k - a % 2, 3, 18 - 2 * k, 2 if k < 5 else 1, col)
    return v


def metropolis_ciencia(col='rojo'):
    """observatorio: cupula con ranura y telescopio a 45 grados"""
    v = remate(col)
    d, _ = radio()
    for k in range(3): v.g[d <= 8.6, 7 + k] = v.c(col)
    for k in range(9): v.g[d <= (8 ** 2 - (k - .5) ** 2 + 1) ** .5 if k else d <= 8, 10 + k] = v.c(col)
    v.box(-2, -10, 9, 4, 8, 12, None)
    for k in range(12): v.box(-2, -1 - k, 9 + k, 4, 4, 2, col)
    return v


def barco_barbaro(col='negro'):
    """barco largo con vela a rayas y escudos en la borda, sobre una base de olas que lo mantiene de pie"""
    v = F(col); v.sq(0, 0, 0, 38, 2, col, cut=5, w2=20)
    for x, y, a, b in ((-12, -10, 8, 2), (3, -10, 9, 2), (-9, 8, 9, 2), (6, 8, 7, 2), (-19, -4, 2, 6), (17, -3, 2, 7)): v.box(x, y, 2, a, b, 1, col)        # crestas
    for z, L, W, c in ((2, 26, 10, 2), (3, 28, 12, 3), (4, 30, 12, 3), (5, 32, 14, 4), (6, 32, 14, 4), (7, 32, 14, 4), (8, 32, 14, 4)): v.sq(0, 0, z, L, 1, col, cut=c, w2=W)
    v.sq(0, 0, 7, 26, 2, None, cut=2, w2=10)
    for s in (-1, 1):                                                # proa y popa: suben a 45 grados y luego derechas
        for k in range(13): x = 13 + min(k, 6); v.box(x if s > 0 else -x - 4, -2, 5 + k, 4, 4, 1, col)
        v.box(19 if s > 0 else -24, -2, 16, 5, 4, 2, col); v.box(20 if s > 0 else -24, -2, 18, 4, 4, 1, col)
        for k in range(-10, 11, 5): v.box(k - 1, 7 if s > 0 else -8, 5, 3, 1, 3, col)                                # escudos
    v.box(-2, -2, 3, 4, 4, 34, col)
    for k in range(20): w = min(4 + 2 * k, 20); v.box(-1, -w // 2, 14 + k, 3, w, 1, col)                              # vela: abre a 45 grados desde el mastil
    for y in (-8, -3, 1, 6): v.box(2, y, 21, 1, 2, 12, col)
    return v


def flota_barbara():
    """loseta con el recorrido. El barco empieza en su dibujo y avanza una casilla con cada barco del dado; en el 7 atacan.
    Las casillas llegan a 11 mm y el dibujo se hunde hasta 10: con el cambio de filamento a 10 mm el numero sale azul sobre claro"""
    v = olas(Vox('mar', 'agua', 'piedra2', 'blanco', flat=True), 205, bajo=0)
    v.g[:, :, BASE + 3:] = 0
    for w, h in ((36, 2), (32, 3), (27, 4)): v.sq(0, 0, BASE, w, h, 'piedra2', cut=7 if w > 27 else 5)               # isla
    v.sq(0, -22, BASE, 14, 4, 'piedra2', w2=24)                                                                      # playa del 7
    for k in range(8):
        t = np.radians(-45 + 45 * k); x, y = int(round(26 * np.cos(t))), int(round(26 * np.sin(t)))
        if k < 7: v.sq(x, y, BASE, 14 if k == 0 else 12, 4, 'blanco', cut=2)
        if k:  texto(v, str(k), x, y, BASE + 3, 1, None, px=2)
        else:
            for j, f in enumerate(SIGNO['barco']):
                for i, b in enumerate(f):
                    if b == '#': v.box(x - 5 + i, y + 4 - j, BASE + 3, 1, 1, 1, None)
    # fuerte sitiado
    z = BASE + 4
    v.box(-9, -9, z, 18, 18, 7, 'piedra2'); v.box(-7, -7, z + 1, 14, 14, 9, None)
    for q in range(-8, 9, 4):
        for w in (-9, 7): v.box(q - 1, w, z + 7, 2, 2, 2, 'piedra2'); v.box(w, q - 1, z + 7, 2, 2, 2, 'piedra2')
    for x in (-11, 6):
        for y in (-11, 6): v.box(x, y, BASE, 5, 5, 14, 'piedra2'); [v.box(x + i, y + j, BASE + 14, 2, 2, 2, 'piedra2') for i in (0, 3) for j in (0, 3)]
    v.box(-4, -11, BASE + 4, 8, 4, 10, 'piedra2'); [v.box(-4 + i, -11, BASE + 14, 2, 4, 2, 'piedra2') for i in (0, 3, 6)]
    v.box(-2, -11, BASE + 4, 4, 3, 5, None); v.box(-1, -11, BASE + 9, 2, 3, 1, None)
    v.box(-4, -3, z + 1, 8, 8, 15, 'piedra2')                                                                        # torre del homenaje
    v.box(-5, -4, z + 16, 10, 10, 1, 'piedra2'); v.box(-3, -2, z + 16, 6, 6, 1, None)
    for i in range(0, 10, 4):
        for q in (0, 8): v.box(-5 + i, -4 + q, z + 17, 2, 2, 2, 'piedra2'); v.box(-5 + q, -4 + i, z + 17, 2, 2, 2, 'piedra2')
    for x, y, a0, b in ((-1, -3, 2, 1), (-1, 4, 2, 1), (-4, 0, 1, 2), (3, 0, 1, 2)): v.box(x, y, z + 10, a0, b, 3, None)
    return v


def cubo(caras):
    """dado de 16 mm. caras: dibujos de n x n cuadros hundidos 1 mm, en orden -z, +z, -y, +y, -x, +x"""
    v = F('crudo'); v.box(-16, -16, 0, 32, 32, 32, 'crudo'); v.z0 = 32        # 1 mm de hondo sale limpio sin recortar a 45
    for ax in range(3):                                              # aristas matadas medio milimetro
        for p in (0, 1):
            for q in (0, 1):
                e = [slice(O - 16, O + 16), slice(O - 16, O + 16), slice(0, 32)]; r = [k for k in range(3) if k != ax]
                for k, w in zip(r, (p, q)): b = (O - 16 if k < 2 else 0); e[k] = slice(b + 31 * w, b + 31 * w + 1)
                v.g[tuple(e)] = 0
    for c, g in enumerate(caras):
        n = len(g); w = 20 // n; i0 = (32 - w * n) // 2; m = np.zeros((32, 32), bool)
        for r, fila in enumerate(g):
            for k, b in enumerate(fila):
                if b == '#': m[i0 + k * w:i0 + (k + 1) * w, 32 - i0 - (r + 1) * w:32 - i0 - r * w] = True
        if c in (0, 3, 4): m = m[::-1]                               # que se lean derechos desde fuera
        B = v.g[O - 16:O + 16, O - 16:O + 16, 0:32]
        for d in (0, 1):
            t = d if c % 2 == 0 else 31 - d
            (B[:, :, t] if c < 2 else B[:, t, :] if c < 4 else B[t, :, :])[m] = 0
    return v


def dado_eventos():
    """tres barcos y un simbolo de cada rama"""
    return cubo([SIGNO[k] for k in ('comercio', 'barco', 'politica', 'barco', 'ciencia', 'barco')])        # barco opuesto a cada rama


PUNTOS = {1: ('...', '.#.', '...'), 2: ('#..', '...', '..#'), 3: ('#..', '.#.', '..#'), 4: ('#.#', '...', '#.#'), 5: ('#.#', '.#.', '#.#'), 6: ('#.#', '#.#', '#.#')}


def puntos(n, k=10, t=2):
    """cara de n puntos en k cuadros; cada punto mide t cuadros"""
    g = [['.'] * k for _ in range(k)]; pos = (0, (k - t) // 2, k - t)
    for i, f in enumerate(PUNTOS[n]):
        for j, c in enumerate(f):
            if c == '#':
                for a in range(t):
                    for b in range(t): g[pos[i] + a][pos[j] + b] = '#'
    return [''.join(f) for f in g]


def dado():
    """dado normal: los lados opuestos suman 7"""
    return cubo([puntos(n) for n in (1, 6, 2, 5, 3, 4)])


PASO_C, PASO_R = 14, 20                   # peldano y carril del cuadro de mejoras


def asiento(r, c):
    """centro del asiento del marcador en la rama r (0 a 2) y el peldano c (1 a 5); el piso esta en z = 2 + 2c"""
    return -42 + c * PASO_C + 7, 30 - (r + 1) * PASO_R + 15


def cuadro_mejoras(col='rojo'):
    """tres escaleras de cinco peldanos: comercio, politica y ciencia. Los puntos dicen hasta que valor del dado rojo ganas carta"""
    v = P(col); v.box(-42, -30, 0, 6 * PASO_C, 3 * PASO_R, 2, col)
    for r, rama in enumerate(('comercio', 'politica', 'ciencia')):
        y = 30 - (r + 1) * PASO_R + 1                                # 1 mm libre al frente separa los carriles
        for c in range(6):
            x = -42 + c * PASO_C; z = 3 + 2 * c; v.box(x, y, 0, PASO_C, PASO_R - 1, z, col)
            if c == 0:
                for j, f in enumerate(SIGNO[rama]):
                    for i, b in enumerate(f):
                        if b == '#': v.box(x + 2 + i, y + 14 - j, z, 1, 1, 1, col)
                continue
            for j, f in enumerate(puntos(c + 1, 8, 2)):
                for i, b in enumerate(f):
                    if b == '#': v.box(x + 3 + i, y + 8 - j, z - 1, 1, 1, 1, None)
            v.box(x + 3, y + 10, z - 1, 8, 8, 1, None)               # asiento del marcador, 8 x 8 mm
            if c > 3:                                                # almenas: desde aqui se gana la metropolis
                for i in (0, 4, 8, 12): v.box(x + i, y + PASO_R - 2, z, 2, 1, 2, col)
    return v


def marcador(col='rojo'):
    """torrecita que sube por la escalera"""
    v = F(col); v.sq(0, 0, 0, 14, 4, col, cut=1); v.sq(0, 0, 4, 10, 9, col)
    for k in range(3): v.sq(0, 0, 11 + k, 10 + 2 * min(k, 2), 1, col)
    v.sq(0, 0, 14, 14, 2, col)
    for a in (-7, -2, 3):
        for q in (-7, 5): v.box(a, q, 16, 4, 2, 3, col); v.box(q, a, 16, 2, 4, 3, col)
    for s in (-5, 4): v.box(-1, s, 6, 2, 1, 4, None); v.box(s, -1, 6, 1, 2, 4, None)
    return v


# ---------- catalogos ----------
CAPAS.update(caballero=[(0, 'jugador')], yelmo=[(0, 'piedra')], muralla=[(0, 'jugador')], metropolis=[(0, 'oro')], mercader=[(0, 'oro')], barco=[(0, 'negro')],
             flota=[(0, 'mar'), (10, 'crema')], dado_eventos=[(0, 'crudo')], dado=[(0, 'jugador')], cuadro=[(0, 'jugador')], marcador=[(0, 'piedra')])
UNO.update({k: v[0][1] for k, v in CAPAS.items() if k not in UNO})
CIUDADES = {  # nombre: (funcion, args, cantidad)
    **{f'caballero_{n}': (CAB.caballero, (n,), 8) for n in (1, 2, 3)}, 'yelmo': (CAB.yelmo, (), 24), 'muralla': (muralla, (), 12),
    'metropolis_comercio': (metropolis_comercio, (), 4), 'metropolis_politica': (metropolis_politica, (), 4), 'metropolis_ciencia': (metropolis_ciencia, (), 4),
    'cuadro_mejoras': (cuadro_mejoras, (), 4), 'marcador': (marcador, (), 12), 'mercader': (CAB.mercader, (), 1),
    'flota_barbara': (flota_barbara, (), 1), 'barco_barbaro': (barco_barbaro, (), 1), 'dado_eventos': (dado_eventos, (), 1), 'dado': (dado, (), 2)}
CIUDADES56 = {k: (*CIUDADES[k][:2], n) for k, n in (('caballero_1', 4), ('caballero_2', 4), ('caballero_3', 4), ('yelmo', 12), ('muralla', 6), ('metropolis_comercio', 2),
                                                    ('metropolis_politica', 2), ('metropolis_ciencia', 2), ('cuadro_mejoras', 2), ('marcador', 6))}
JUEGOS.update({'cities-and-knights': CIUDADES, 'cities-and-knights-5-6': CIUDADES56})
