# Ciudades y Caballeros voxel para 5 y 6 jugadores

Es distinta de la ampliación 5-6 del juego base y no la reemplaza: **necesitas las cuatro carpetas**.

1. [Juego base](../basegame/LEEME.md)
2. [Ampliación 5-6 del base](../extension/LEEME.md)
3. [Ciudades y Caballeros](../cities-and-knights/LEEME.md)
4. Esta

## Qué trae

| Pieza | Cantidad | Tiempo c/u | PLA c/u | Color sugerido |
|---|---|---|---|---|
| caballero_1, 2 y 3 | 2 de cada uno por jugador, 12 en total | 11 a 14 min | 1 a 1.6 g | verde o café |
| yelmo | 12 | 4 min | 0.3 g | gris |
| muralla | 3 por jugador, 6 en total | 6 min | 1 g | verde o café |
| metropolis_comercio, politica, ciencia | 2 de cada una | 6 min | 0.6 g | dorado |
| cuadro_mejoras | 1 por jugador, 2 en total | 1h18 | 19 g | verde o café |
| marcador | 3 por jugador, 6 en total | 5 min | 0.4 g | gris |

**Total: 44 piezas, unas 7.5 h y 70 g de PLA.** Son los mismos modelos de Ciudades y Caballeros: solo cambia el color.

**Para ahorrar:** si ya imprimiste una metrópolis de cada tipo, no necesitas estas 6.

## Ajustes
Los de Ciudades y Caballeros: boquilla 0.4, capa 0.2, relleno 12 %, 2 perímetros, **sin soportes**, y borde (brim) de 3 mm en `yelmo`, `metropolis` y `marcador`.

## Cartas
`cartas_caballeros_5-6.pdf` tiene 7 páginas, que salen en 4 hojas: 18 mercancías (6 de tela, 6 de moneda y 6 de papel), 2 Defensor y 2 hojas de ayuda. Se imprimen igual: al **100 %**, a doble cara con volteo por el lado largo, y con fundas de reverso opaco.

## Cómo se juega
- El tablero es el de la ampliación 5-6 del base: 30 terrenos en filas de 3, 4, 5, 6, 5, 4 y 3, con 28 fichas. La flota bárbara va al lado.
- Las reglas son las de Ciudades y Caballeros, más la **fase de construcción adicional**: al terminar cada turno, los demás jugadores, en orden, pueden gastar lo que tengan en la mano.

| En la fase adicional sí puedes | No puedes |
|---|---|
| Construir caminos, poblados, ciudades y murallas | Comerciar con jugadores ni con el banco |
| Armar, subir de nivel y activar caballeros | Mover caballeros ni expulsar a otros |
| Mejorar tus ciudades | Jugar cartas de progreso |

## Regenerar
`python scripts/generar.py --export cities-and-knights-5-6` y `python scripts/auditar.py cities-and-knights-5-6`
