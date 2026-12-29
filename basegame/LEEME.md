# Set voxel 3D para Catan (4 jugadores)

Diseño original de bloques, para impresora de **un solo color**. Hexágono de 78.6 mm entre lados (79 con holgura).

| Pieza | Cantidad | Tiempo c/u | PLA c/u | Color inicial y cambio de filamento (altura) |
|---|---|---|---|---|
| bosque | 4 | 2h10 | 26 g | café, verde oscuro a 7 mm |
| pradera | 4 | 1h22 | 21 g | café, verde claro a 7 mm |
| campo | 4 | 1h57 | 26 g | café, amarillo a 9 mm |
| montana | 3 | 1h52 | 28 g | gris oscuro, gris a 7 mm, blanco a 34 mm |
| colinas | 3 | 1h48 | 28 g | terracota, naranja a 7 mm, terracota a 19 mm |
| desierto | 1 | 1h36 | 23 g | arena oscuro, arena claro a 7 mm |
| mar | 6 | 1h14 | 19 g | azul, blanco a 10 mm |
| mar_ballena | 3 | 1h19 | 20 g | azul, blanco a 10 mm |
| puerto_general (3:1) | 4 | 1h23 | 21 g | azul, café a 9 mm, crema a 14 mm |
| puerto_madera, lana, trigo, ladrillo, mineral (2:1) | 1 de cada uno | 1h24 | 21 g | azul, café a 9 mm, crema a 14 mm |
| ficha 2 y 12 | 1 de cada una | 5 min | 1 g | crema, negro a 3 mm |
| ficha 3, 4, 5, 9, 10, 11 | 2 de cada una | 5 min | 1 g | crema, negro a 3 mm |
| ficha 6 y 8 | 2 de cada una | 5 min | 1 g | crema, rojo a 3 mm |
| camino | 15 por jugador | 5 min | 0.7 g | color del jugador |
| poblado (casa) | 5 por jugador | 12 min | 1.7 g | madera, color del jugador a 10.5 mm |
| ciudad (torre) | 4 por jugador | 18 min | 2.5 g | madera, color del jugador a 17.5 mm |
| ladron (4 partes en un archivo) | 1 | 18 min | 2.6 g | gris oscuro, sin cambios |

**Total: 152 piezas, unas 74 h y 1 kg de PLA.**

## Dos formas de imprimir
1. **Un color por pieza:** no hagas ningún cambio. Casa, torre y camino van enteros en el color del jugador.
2. **Con cambio de filamento:** en el laminador agrega un "cambio de color" o "pausa" a la altura de la tabla. La impresora se detiene, cambias el rollo y sigue. Junta piezas iguales en la misma cama para hacer un solo cambio.

## Ajustes
Boquilla 0.4, capa 0.2, relleno 12 %, 2 perímetros, **sin soportes**. A `ciudad` y `ladron` ponles borde (brim) de 3 mm: tienen poco apoyo en la cama.

## Armar el ladrón
`ladron.stl` trae cuerpo, cabeza, hacha y base acostados en la misma cama. Con una gota de pegamento en cada unión:
1. La cabeza entra en la espiga del cuello.
2. El mango del hacha entra en el hueco de la mano. Es cuadrado, así que puedes girar el filo hacia donde quieras.
3. Los pies entran en el hueco de la base.

## Imanes
- Discos de neodimio de **5 mm de diámetro x 2 mm**. Hueco de 5.3 x 2.2 mm.
- Van 2 por lado, 12 por loseta. Los lados que dan hacia afuera del tablero no los necesitan: con **360** alcanza (444 si llenas todos).
- **Polaridad:** marca con plumón una cara de cada imán. Junto a la marca grabada **+** esa cara mira hacia afuera; junto a **-** mira hacia adentro. Así cualquier lado se une con cualquier otro.
- Fíjalos con una gota de cianoacrilato y prueba cada loseta contra una ya terminada antes de que seque.
- Imprime primero una loseta `mar` y comprueba que el imán entre. Si usas otra medida, cambia `IMAN_D` e `IMAN_H` en `scripts/piezas.py` y regenera.
- Son peligrosos si se tragan: mantenlos lejos de niños pequeños.

## Del juego original se usan
Cartas, dados y reglas.

## Regenerar
`python scripts/generar.py --export` y `python scripts/blender_escena.py tablero salida.png 2000 1300 30`
(requiere `bpy numpy scipy manifold3d`).
