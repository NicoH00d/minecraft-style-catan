# Ciudades y Caballeros voxel (3 y 4 jugadores)

Se suma al [juego base](../basegame/LEEME.md): mismas medidas, mismos ajustes. Trae todas las piezas de la expansión y sus cartas. Las reglas completas son las de tu edición.

## Qué trae

| Pieza | Cantidad | Tiempo c/u | PLA c/u | Color sugerido |
|---|---|---|---|---|
| caballero_1 | 2 por jugador, 8 en total | 11 min | 1 g | color del jugador |
| caballero_2 | 2 por jugador, 8 en total | 12 min | 1.2 g | color del jugador |
| caballero_3 | 2 por jugador, 8 en total | 14 min | 1.6 g | color del jugador |
| yelmo | 24 | 4 min | 0.3 g | gris |
| muralla | 3 por jugador, 12 en total | 6 min | 1 g | color del jugador |
| metropolis_comercio, politica, ciencia | 4 de cada una | 6 min | 0.6 g | dorado |
| cuadro_mejoras | 1 por jugador, 4 en total | 1h18 | 19 g | color del jugador |
| marcador | 3 por jugador, 12 en total | 5 min | 0.4 g | gris |
| mercader | 1 | 13 min | 1.3 g | dorado |
| flota_barbara | 1 | 1h41 | 23 g | azul, crema a 10 mm |
| barco_barbaro | 1 | 9 min | 0.8 g | negro |
| dado_eventos | 1 | 12 min | 2.3 g | blanco |
| dado | 2 | 12 min | 2.2 g | uno rojo y uno amarillo |

**Total: 94 piezas, unas 18 h y 170 g de PLA.**

**Para ahorrar:** en la mesa nunca hay más de una metrópolis de cada tipo. Con 3 en total, una de cada una, alcanza.

## Ajustes
Boquilla 0.4, capa 0.2, relleno 12 %, 2 perímetros, **sin soportes**.

- **Borde (brim) de 3 mm** en las piezas de poco apoyo: `yelmo`, `metropolis`, `marcador`, `barco_barbaro` y los dados.
- **Dados** al 100 % de relleno, para que pesen parejo. Si quieres tiradas justas, usa los dados de tu juego y pinta uno de rojo: solo te hace falta el de eventos.
- Prueba primero un `caballero_1` con su `yelmo`. Entra con 0.25 mm de holgura por lado. Si te queda apretado, escala el yelmo al 105 %.

## Cómo se usa cada pieza

| Pieza | En la mesa |
|---|---|
| Caballero | Se para en un cruce libre junto a tus caminos. Con yelmo está activo, sin yelmo está inactivo. Los escalones de la base dicen el nivel |
| Muralla | Va debajo de la ciudad. El pie entra entre las almenas, en cualquiera de los cuatro giros |
| Metrópolis | Es una tapa que se encaja en la torre alta de la ciudad: mercado, corona u observatorio |
| Mercader | Rodea la ficha de número, que queda a la vista. El ladrón cabe adentro |
| Flota bárbara | Va al lado del tablero. El barco empieza en su dibujo y avanza una casilla con cada barco del dado. En la 7 atacan. Tiene huecos para imanes por si la quieres pegar a la orilla |
| Cuadro de mejoras | Tres escaleras: balanza = comercio, corona = política, matraz = ciencia. Sube la torrecita un peldaño con cada mejora |

En el cuadro, el peldaño dice lo que cuesta: el 1 vale una mercancía, el 5 vale cinco. Los puntos grabados son el valor más alto del dado rojo con el que robas carta. Las almenas marcan los peldaños 4 y 5, donde se gana la metrópolis.

## Cartas
`cartas_caballeros.pdf` tiene 24 páginas tamaño carta, que salen en 13 hojas:

| Cartas | Cantidad |
|---|---|
| Mercancías: tela, moneda y papel | 12 de cada una, 36 en total |
| Progreso: ciencia, política y comercio | 18 de cada una, 54 en total |
| Defensor | 6 |
| Hoja de ayuda | 1 por jugador, 4 en total |

1. Imprime al **100 %**, sin "ajustar a la página", a doble cara con volteo por el lado largo, en cartulina de 250 a 300 g. Las páginas 23 y 24, las de ayuda, van por un solo lado.
2. Corta con las marcas de las orillas. Cada carta mide 54 x 80 mm.
3. Las mercancías van en la mano junto con las materias primas, así que usa **fundas con reverso opaco** (56 x 82 mm) en las dos. El reverso ya es igual al de las cartas de la [ampliación 5-6](../extension/LEEME.md).

Los textos están escritos para este set y resumen cada efecto. Para cambiarlos edita `cartas/cartas.html`, ábrelo en el navegador e imprime a PDF.

## Lo que cambia al jugar
La hoja de ayuda trae costos, mejoras y ataque bárbaro. Además:

- Cada quien empieza con 1 poblado y 1 ciudad. Gana quien llega a **13 puntos**.
- No se usan las cartas de desarrollo, el Gran Ejército ni las tablas de costes del base.
- En muchas ediciones el ladrón no se mueve hasta el primer ataque bárbaro. Si sale 7 antes de eso, solo se descartan cartas.

## Regenerar
`python scripts/generar.py --export cities-and-knights`, `python scripts/verificar.py cities` y `python scripts/auditar.py cities-and-knights`
