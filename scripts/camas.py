"""Arma las 29 camas de PRINTING_GUIDE.md en plates/: un 3MF por cama, con las piezas en su lugar, sus ajustes y los cambios de color.
Uso: python camas.py
El mismo archivo sirve en tres laminadores. Bambu Studio y OrcaSlicer leen un proyecto para la A1 mini, con una pausa en cada cambio de rollo.
PrusaSlicer lee los ajustes por pieza y los cambios de color, y conserva la impresora que cada quien tenga elegida."""
import json, math, os, sys, zipfile
from collections import Counter
import numpy as np
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ciudades                                        # agrega Ciudades y Caballeros a JUEGOS
from piezas import JUEGOS
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAMA = 180                                             # lado de la cama en mm
B, X, K = 'basegame/', 'extension/', 'cities-and-knights/'
ROLLO = {'blue': '1F66B0', 'brown': '6E4A2E', 'cream': 'EADFC4', 'orange': 'E8711A', 'terracotta': '8E3524', 'gray': '868D93', 'yellow': 'DB9A12', 'dark green': '24572F',
         'dark gray': '4A5158', 'red': 'C22B28', 'green': '12A56B', 'dark brown': '4A2716', 'light green': '72AB35'}
MAR, PUERTO = ('blue', 10, 'cream'), ('blue', 9, 'brown', 14, 'cream')      # color inicial, altura del cambio, color nuevo...
BORDE = {'camino', 'yelmo', 'marcador', 'ladron', 'barco_barbaro', 'dado', 'dado_eventos', 'metropolis_comercio', 'metropolis_politica', 'metropolis_ciencia'}      # 3 mm de borde: poco apoyo en la cama
MACIZO = {'dado', 'dado_eventos'}
ETIQUETA = '<?xml version="1.0" encoding="UTF-8"?>\n'
MALLAS = {}


def malla(n):
    """vertices centrados y triangulos de un STL"""
    if n not in MALLAS:
        b = open(f"{RAIZ}/{n.replace('/', '/stl/')}.stl", 'rb').read()
        v = np.frombuffer(b[84:], np.dtype([('n', '<3f4'), ('v', '<9f4'), ('a', '<u2')]))['v'].reshape(-1, 3).astype(float)
        V, i = np.unique((v - (v.min(0) + v.max(0)) / 2).round(4), axis=0, return_inverse=True); T = i.reshape(-1, 3)
        MALLAS[n] = V, T[(T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 0] != T[:, 2])]
    return MALLAS[n]


# ---------- acomodo: cada pieza es (archivo, x, y, giro), con el 0 al centro de la cama ----------
def panal(*l, paso=81.6):
    """hasta tres losetas encajadas, con 3 mm entre ellas. Las de mar giran 30 grados para quedar como las de tierra"""
    h = paso * 3 ** .5 / 4
    return [(n, x, y, 30 if malla(n)[0][:, 0].max() > 40 else 0) for n, (x, y) in zip(l, ((-paso / 2, -h), (paso / 2, -h), (0, h)))]


def rejilla(l, px, py, cols, x0, y0, giro=0):
    return [(n, x0 + i % cols * px, y0 - i // cols * py, giro) for i, n in enumerate(l)]


def jugador(*extra):
    """todo lo de un color: base, 5-6 y Ciudades y Caballeros"""
    chicas = [B + 'poblado'] * 5 + [B + 'ciudad'] * 4 + [K + 'muralla'] * 3 + [K + f'caballero_{i}' for i in (1, 1, 2, 2, 3, 3)] + [K + e for e in extra]
    return [(K + 'cuadro_mejoras', -42.5, 21, 0)] + rejilla([B + 'camino'] * 15, 10.5, 30, 8, 7.5, 36, 90) + rejilla(chicas, 23, 23, 7, -69, -23)


CAMAS = [                                              # en orden de impresion: nombre, piezas, colores
    ('mar', panal(*[B + 'mar'] * 3), MAR),
    ('jugador_blanco', jugador('dado_eventos'), ('cream',)),
    ('fichas', rejilla([B + f'ficha_{i}' for i in (2, 12, 3, 3, 4, 4, 5, 5, 9, 9, 10, 10, 11, 11)] + [X + f'ficha_{i}' for i in (2, 3, 4, 5, 9, 10, 11, 12)], 25, 25, 6, -62.5, 37.5), ('cream', 3, 'dark gray')),
    ('montana', panal(*[B + 'montana'] * 3), ('dark gray', 7, 'gray', 34, 'cream')),
    ('fichas_6_y_8', rejilla([B + 'ficha_6', B + 'ficha_6', B + 'ficha_8', B + 'ficha_8', X + 'ficha_6', X + 'ficha_8'], 25, 25, 3, -25, 12.5), ('cream', 3, 'red')),
    ('jugador_rojo', jugador('dado'), ('red',)),
    ('jugador_azul', jugador(), ('blue',)),
    ('mar', panal(*[B + 'mar'] * 3), MAR),
    ('mar_ballena', panal(*[B + 'mar_ballena'] * 3), MAR),
    ('puertos', panal(*[B + 'puerto_general'] * 3), PUERTO),
    ('puertos', panal(B + 'puerto_general', B + 'puerto_madera', B + 'puerto_lana'), PUERTO),
    ('puertos', panal(B + 'puerto_trigo', B + 'puerto_ladrillo', B + 'puerto_mineral'), PUERTO),
    ('ladron_y_yelmos', rejilla([K + 'yelmo'] * 36 + [K + 'marcador'] * 18, 16, 16, 9, -64, 60) + [(B + 'ladron', -30, -50, 0), (K + 'barco_barbaro', 40, -50, 0)], ('gray',)),
    ('colinas', panal(*[B + 'colinas'] * 3), ('terracotta', 7, 'orange', 19, 'terracotta')),
    ('jugador_naranja', jugador(), ('orange',)),
    ('bosque', panal(*[B + 'bosque'] * 3), ('brown', 7, 'dark green')),
    ('bosque_cabana', panal(B + 'bosque', *[X + 'bosque_cabana'] * 2), ('brown', 7, 'dark green')),
    ('pradera', panal(*[B + 'pradera'] * 3), ('brown', 7, 'light green')),
    ('pradera_corral', panal(B + 'pradera', *[X + 'pradera_corral'] * 2), ('brown', 7, 'light green')),
    ('campo', panal(*[B + 'campo'] * 3), ('brown', 9, 'yellow')),
    ('campo_granero', panal(B + 'campo', *[X + 'campo_granero'] * 2), ('brown', 9, 'yellow')),
    ('desiertos', panal(B + 'desierto', X + 'desierto_ruinas'), ('brown', 7, 'yellow')),
    ('metropolis', rejilla([K + f'metropolis_{i}' for i in ('comercio', 'politica', 'ciencia')], 24, 20, 3, -24, 22) + [(K + 'mercader', -18, -14, 0), (K + 'dado', 22, -14, 0)], ('yellow',)),
    ('montana_picos', panal(*[X + 'montana_picos'] * 2), ('dark gray', 7, 'gray', 34, 'cream')),
    ('colinas_cantera', panal(*[X + 'colinas_cantera'] * 2), ('terracotta', 7, 'orange', 19, 'terracotta')),
    ('mar_faro_y_flota', panal(X + 'mar_faro', K + 'flota_barbara'), ('blue', 10, 'cream', 40, 'red')),
    ('puertos_y_naufragio', panal(X + 'puerto_general', X + 'puerto_lana', X + 'mar_naufragio'), PUERTO),
    ('jugador_verde', jugador(), ('green',)),
    ('jugador_cafe', jugador(), ('dark brown',))]


# ---------- 3MF ----------
def num(v):
    return f'{round(v, 4) + 0.0:.4f}'.rstrip('0').rstrip('.')


def meta(d, sangria, tipo=''):
    return ''.join(f'{sangria}<metadata {tipo}key="{k}" value="{v}"/>\n' for k, v in d.items())


def proyecto(losetas, color):
    """ajustes de Bambu Studio: los de fabrica para la A1 mini mas lo que pide la guia"""
    p = json.load(open(f'{RAIZ}/scripts/a1_mini.json', encoding='utf8')); guia = {'sparse_infill_density': '12%', 'brim_type': 'no_brim'}
    if losetas: p['base'].update(p['losetas']); guia.update(layer_height='0.25', initial_layer_print_height='0.25')
    return json.dumps({**p['base'], **guia, 'filament_colour': ['#' + color], 'different_settings_to_system': [';'.join(sorted(guia)), '', '']}, indent=1, ensure_ascii=False)


def arma(i, nombre, piezas, colores):
    capa = .25 if len(piezas) <= 3 else .2                                              # solo las losetas van de a tres, y a 0.25: todos sus escalones son multiplos
    tipos = list(dict.fromkeys(p[0] for p in piezas)); receta = ', '.join([colores[0]] + [f'{c} at {h} mm' for h, c in zip(colores[1::2], colores[2::2])])
    res, copias, items, bambu, lugar, prusa = [], [], [], [], [], []
    for j, n in enumerate(tipos, 1):                                                    # una malla por modelo
        V, T = malla(n); c = n.split('/')[1]
        res.append(f'  <object id="{j}" type="model">\n   <mesh>\n    <vertices>\n' + ''.join(f'     <vertex x="{num(a)}" y="{num(b)}" z="{num(z)}"/>\n' for a, b, z in V) + '    </vertices>\n    <triangles>\n'
                   + ''.join(f'     <triangle v1="{a}" v2="{b}" v3="{z}"/>\n' for a, b, z in T) + '    </triangles>\n   </mesh>\n  </object>\n')
        aj = {'name': c, 'layer_height': capa, 'perimeters': 2, 'fill_density': '12%', 'brim_type': 'outer_only', 'brim_width': 3 if c in BORDE else 0}
        if c in MACIZO: aj.update(fill_density='100%', fill_pattern='rectilinear')
        prusa.append(f' <object id="{j}" instances_count="{sum(p[0] == n for p in piezas)}">\n' + meta(aj, '  ', 'type="object" ') + f'  <volume firstid="0" lastid="{len(T) - 1}">\n'
                     + meta({'name': c, 'volume_type': 'ModelPart', 'matrix': '1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1'}, '   ', 'type="volume" ') + '  </volume>\n </object>\n')
    for q, (n, x, y, giro) in enumerate(piezas):                                        # y un objeto por pieza, que apunta a su malla
        o, j, c = len(tipos) + 1 + q, tipos.index(n) + 1, n.split('/')[1]; t = math.radians(giro); s, k = num(math.sin(t)), num(math.cos(t))
        copias.append(f'  <object id="{o}" type="model">\n   <components>\n    <component objectid="{j}"/>\n   </components>\n  </object>\n')
        items.append(f'  <item objectid="{o}" transform="{k} {s} 0 {num(-math.sin(t))} {k} 0 0 0 1 {num(x + CAMA / 2)} {num(y + CAMA / 2)} {num(malla(n)[0][:, 2].max())}"/>\n')
        aj = {'name': c, 'extruder': 1}
        if c in BORDE: aj.update(brim_type='outer_only', brim_width=3)
        if c in MACIZO: aj.update(sparse_infill_density='100%', sparse_infill_pattern='zig-zag')
        bambu.append(f'  <object id="{o}">\n' + meta(aj, '    ') + f'    <part id="{j}" subtype="normal_part">\n' + meta({'name': c, 'matrix': '1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1'}, '      ') + '    </part>\n  </object>\n')
        lugar.append('    <model_instance>\n' + meta({'object_id': o, 'instance_id': 0, 'identify_id': 100 + q}, '      ') + '    </model_instance>\n')
    F = {
        '[Content_Types].xml': ETIQUETA + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">\n'
        + ''.join(f' <Default Extension="{e}" ContentType="application/{t}"/>\n' for e, t in (('rels', 'vnd.openxmlformats-package.relationships+xml'), ('model', 'vnd.ms-package.3dmanufacturing-3dmodel+xml'), ('config', 'xml'), ('xml', 'xml'))) + '</Types>\n',
        '_rels/.rels': ETIQUETA + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
        ' <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n</Relationships>\n',
        '3D/3dmodel.model': ETIQUETA + '<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:slic3rpe="http://schemas.slic3r.org/3mf/2017/06"'
        ' xmlns:BambuStudio="http://schemas.bambulab.com/package/2021">\n <metadata name="Application">BambuStudio-02.05.00.66</metadata>\n <metadata name="BambuStudio:3mfVersion">1</metadata>\n'      # asi reconoce Bambu Studio sus proyectos
        f' <metadata name="slic3rpe:Version3mf">1</metadata>\n <metadata name="Title">Catan Voxel, plate {i} of {len(CAMAS)}</metadata>\n <metadata name="Description">{receta}</metadata>\n <resources>\n'
        + ''.join(res + copias) + ' </resources>\n <build>\n' + ''.join(items) + ' </build>\n</model>\n',
        'Metadata/project_settings.config': proyecto(capa == .25, ROLLO[colores[0]]),
        'Metadata/model_settings.config': ETIQUETA + '<config>\n' + ''.join(bambu) + '  <plate>\n' + meta({'plater_id': 1, 'plater_name': f'Plate {i}, {receta}', 'locked': 'false'}, '    ') + ''.join(lugar) + '  </plate>\n</config>\n',
        'Metadata/Slic3r_PE.config': '',                                                # vacio a proposito: PrusaSlicer lo abre como proyecto sin cambiar la impresora elegida
        'Metadata/Slic3r_PE_model.config': ETIQUETA + '<config>\n' + ''.join(prusa) + '</config>\n'}
    if len(colores) > 1:                                                                # el color nuevo empieza en la primera capa por encima de la altura
        paso = list(zip(colores[1::2], colores[2::2])); fin = '<mode value="SingleExtruder"/>\n'
        F['Metadata/custom_gcode_per_layer.xml'] = (ETIQUETA + '<custom_gcodes_per_layer>\n<plate>\n<plate_info id="1"/>\n'
            + ''.join(f'<layer top_z="{num(h + capa)}" type="1" extruder="1" color="" extra="{c}" gcode="M400 U1"/>\n' for h, c in paso) + fin + '</plate>\n</custom_gcodes_per_layer>\n')
        F['Metadata/Prusa_Slicer_custom_gcode_per_print_z.xml'] = (ETIQUETA + '<custom_gcodes_per_print_z>\n'
            + ''.join(f'<code print_z="{num(h + .2)}" type="0" extruder="1" color="#{ROLLO[c]}" extra="" gcode="M600"/>\n' for h, c in paso) + fin + '</custom_gcodes_per_print_z>\n')
    f = f'{RAIZ}/plates/{i:02}_{nombre}.3mf'
    with zipfile.ZipFile(f, 'w') as z:
        for n, t in F.items(): mete(z, n, t, zipfile.ZIP_DEFLATED)
    return f, capa, receta


def mete(z, nombre, datos, modo):
    """con fecha fija, para que rehacer sin cambios de exactamente los mismos archivos"""
    e = zipfile.ZipInfo(nombre, (2027, 1, 1, 0, 0, 0)); e.compress_type = modo; e.external_attr = 0o644 << 16; z.writestr(e, datos, compresslevel=9)


def revisa(piezas):
    """margen al filo de la cama y entre una pieza y el borde de otra (los bordes de dos piezas si se pueden juntar)"""
    P = []
    for n, x, y, giro in piezas:
        t = math.radians(giro); p = np.unique(malla(n)[0][:, :2], axis=0) @ np.array([[math.cos(t), math.sin(t)], [-math.sin(t), math.cos(t)]]) + (x, y); P.append((p, 3 if n.split('/')[1] in BORDE else 0))
    margen = min(CAMA / 2 - np.abs(p).max() - b for p, b in P); A = [cKDTree(p) for p, _ in P]
    return margen, min(A[i].query(A[j].data)[0].min() - max(P[i][1], P[j][1]) for i in range(len(A)) for j in range(i))


if __name__ == '__main__':
    os.makedirs(f'{RAIZ}/plates', exist_ok=True); hay, F = Counter(), []
    for i, (nombre, piezas, colores) in enumerate(CAMAS, 1):
        f, capa, receta = arma(i, nombre, piezas, colores); margen, hueco = revisa(piezas); hay.update(p[0] for p in piezas); F.append(f)
        print(f'{i:2} {nombre:20} {len(piezas):2} piezas  capa {capa:.2f}  margen {margen:4.1f} mm  hueco {hueco:4.1f} mm  {receta}'); assert margen > 2 and hueco > .4, nombre
    with zipfile.ZipFile(f'{RAIZ}/plates/catan_voxel_camas.zip', 'w') as z:
        for f in F: mete(z, os.path.basename(f), open(f, 'rb').read(), zipfile.ZIP_STORED)
    pide = Counter({B + 'ladron': 1})                                                   # lo que piden los cuatro juegos, sin repetir metropolis
    for j, cat in JUEGOS.items():
        for n, v in cat.items():
            d = B if n in ('camino', 'poblado', 'ciudad') else K if 'cities' in j else j + '/'
            pide[d + n] = 1 if 'metropolis' in n else pide[d + n] + v[2]
    print(f'{sum(hay.values())} piezas, faltan o sobran: {({n: hay[n] - pide[n] for n in pide | hay if hay[n] != pide[n]}) or "ninguna"}'); assert hay == pide
