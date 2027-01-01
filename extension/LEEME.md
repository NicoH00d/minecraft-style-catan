# Ampliación voxel para 5 y 6 jugadores

Se suma al [juego base](../basegame/LEEME.md): mismas medidas, mismos imanes, mismos ajustes de impresión. Si juegas con Ciudades y Caballeros necesitas también [su propia ampliación](../cities-and-knights-5-6/LEEME.md). Las losetas y fichas nuevas llevan **5-6** grabado por debajo para separarlas al guardar.

## Qué trae

| Pieza | Cantidad | Tiempo c/u | PLA c/u | Color inicial y cambio de filamento (altura) |
|---|---|---|---|---|
| bosque_cabana | 2 | 2h07 | 26 g | café, verde oscuro a 7 mm |
| pradera_corral | 2 | 1h34 | 21 g | café, verde claro a 7 mm |
| campo_granero | 2 | 2h17 | 28 g | café, amarillo a 9 mm |
| montana_picos | 2 | 1h58 | 29 g | gris oscuro, gris a 7 mm, blanco a 34 mm |
| colinas_cantera | 2 | 2h07 | 30 g | terracota, naranja a 7 mm, terracota a 19 mm |
| desierto_ruinas | 1 | 1h55 | 24 g | arena oscuro, arena claro a 7 mm |
| mar_faro | 1 | 1h36 | 23 g | azul, blanco a 10 mm, rojo a 40 mm |
| mar_naufragio | 1 | 1h21 | 20 g | azul, café a 9 mm, blanco a 26 mm |
| puerto_general (3:1) | 1 | 1h24 | 21 g | azul, café a 9 mm, crema a 14 mm |
| puerto_lana (2:1) | 1 | 1h25 | 21 g | azul, café a 9 mm, crema a 14 mm |
| ficha 2, 3, 4, 5, 6, 8, 9, 10, 11, 12 | 1 de cada una | 6 min | 1 g | crema, negro a 3 mm (rojo en 6 y 8) |
| camino | 15 por jugador, 30 en total | 7 min | 1 g | verde o café |
| poblado | 5 por jugador, 10 en total | 12 min | 1.5 g | verde o café |
| ciudad | 4 por jugador, 8 en total | 20 min | 2.3 g | verde o café |

**Total: 73 piezas, unas 37 h y 450 g de PLA.** Los archivos `camino`, `poblado` y `ciudad` son los mismos del juego base: solo cambia el color.

La caja original trae 28 fichas porque reemplaza las del base. Aquí solo imprimes las 10 que faltan: con las 18 del base suman las mismas 28.

## Ajustes
Boquilla 0.4, capa 0.2, relleno 12 %, 2 perímetros, **sin soportes**. Solo `camino` lleva borde (brim) de 3 mm.

## Imanes
Discos de 5 x 2 mm, igual que en el base. El tablero grande usa **524** en total: 164 más que los 360 del base. Si ya llenaste todos los huecos del base (444), necesitas 180 para llenar también los de estas losetas.

## Cartas y tablas de costes
`cartas_5-6.pdf` trae 25 materias primas (5 de cada una), 9 cartas de desarrollo y 2 tablas de costes.

1. Imprime al **100 %**, sin "ajustar a la página", a doble cara, en cartulina de 250 a 300 g.
2. Corta con las marcas de las orillas. Cada carta mide 54 x 80 mm.
3. Mézclalas con las tuyas usando **fundas con reverso opaco** (56 x 82 mm). Sin fundas se distinguen por el reverso. Mide antes una carta tuya: algunas ediciones usan otro tamaño.

| En estas cartas | En el juego original |
|---|---|
| Caballero (6) | Caballero |
| Carreteras (1) | Construcción de carreteras |
| Monopolio (1) | Monopolio |
| Abundancia (1) | Invento o Año de la abundancia, según la edición |

Para cambiar textos o colores edita `cartas/cartas.html`, ábrelo en el navegador e imprime a PDF.

## Armar el tablero
- **30 terrenos** en filas de 3, 4, 5, 6, 5, 4 y 3: los 19 del base y los 11 nuevos, revueltos.
- **22 losetas de mar** alrededor, una de puerto y una de mar, alternando: 11 y 11.
- **28 fichas** al azar, sin que un 6 y un 8 queden juntos. Los dos desiertos no llevan ficha; el ladrón empieza en uno de ellos.
- Mide unos 63 cm de ancho por 64 cm de fondo.

## Cómo cambian los turnos
Depende de tu edición, así que usa la que diga tu reglamento:

- **Fase especial de construcción (ediciones anteriores):** al terminar cada turno, los demás jugadores, en orden, pueden construir y comprar cartas de desarrollo con lo que tengan en la mano. No comercian ni juegan cartas de desarrollo.
- **Jugadores en pareja (reglas nuevas, edición 2025):** el jugador 1 tira los dados y hace su turno normal. Después, el tercer jugador a su izquierda hace un turno corto: puede construir y comerciar solo con la reserva, no con otros jugadores. Luego los dos marcadores pasan a la izquierda.

## Regenerar
`python scripts/generar.py --export extension`, `python scripts/verificar.py extension` y `python scripts/auditar.py extension`
