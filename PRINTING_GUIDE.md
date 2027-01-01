# Printing guide

The complete game, all four sets for 3 to 6 players, with nothing printed twice.

<img src="basegame/renders/9_camas.jpg" alt="The 29 plates, numbered in printing order" width="100%">

| | Each set on its own | This guide |
|---|:---:|:---:|
| Plates, on a 180 mm bed | 47 | **29** |
| Filament swaps | 39 | **30** |
| Time | 137 h | **124 h** |
| Pieces | 363 | **348** |
| PLA | 1.70 kg | 1.75 kg |

The sets repeat very little: each one only adds what the others lack. Most of the savings come from sharing plates and from thicker layers on the tiles, which use a bit more plastic.

[Don't print twice](#dont-print-twice) •
[Every piece](#every-piece-counted-once) •
[The 29 plates](#the-29-plates) •
[Settings](#settings) •
[Filament](#filament) •
[Magnets and cards](#magnets-and-cards)

## Don't print twice

- **Metropolises: print 3, not 18.** There is only one of each kind in play, even with six players. You need one `metropolis_comercio`, one `metropolis_politica` and one `metropolis_ciencia`.
- **Roads, settlements and cities:** `camino`, `poblado` and `ciudad` are the same files in `basegame/` and `extension/`. Load them once and set the copies.
- **Cities & Knights 5-6:** its 10 files are the ones in `cities-and-knights/`.
- **Robber, merchant, barbarian track, ship and dice:** one set serves any number of players.
- **The two `dado`:** skip them if your own dice are two different colors. You still need `dado_eventos`.

Two things look repeated, but you need both: the number tokens, and the `puerto_general` and `puerto_lana` harbors. Those in `extension/` have **5-6** engraved underneath.

## Every piece, counted once

An empty cell means you already have it.

| Piece | Base game | + 5-6 | + Cities & Knights | + Cities & Knights 5-6 | Total |
|---|:---:|:---:|:---:|:---:|:---:|
| Terrain tiles | 19 | 11 | | | **30** |
| Sea tiles | 9 | 2 | 1, the barbarian track | | **12** |
| Harbors | 9 | 2 | | | **11** |
| Number tokens | 18 | 10 | | | **28** |
| Roads | 60 | 30 | | | **90** |
| Settlements | 20 | 10 | | | **30** |
| Cities | 16 | 8 | | | **24** |
| Robber | 1 | | | | **1** |
| Knights | | | 24 | 12 | **36** |
| Helmets | | | 24 | 12 | **36** |
| City walls | | | 12 | 6 | **18** |
| Improvement boards | | | 4 | 2 | **6** |
| Improvement markers | | | 12 | 6 | **18** |
| Metropolises | | | 3 | | **3** |
| Merchant and barbarian ship | | | 2 | | **2** |
| Dice | | | 3 | | **3** |
| **Total** | **152** | **73** | **85** | **38** | **348** |

## The 29 plates

**Each plate is a file ready to slice.** Click its number to download it, or [get all 29 at once](plates/catan_voxel_camas.zip?raw=true). The pieces are in place, with their settings and filament swaps.

| Slicer | What you get |
|---|---|
| Bambu Studio, OrcaSlicer | A project for the A1 mini that pauses at every swap. With another printer, select it and choose *Transfer* if it asks, to keep the settings. |
| PrusaSlicer | The same plate on your own printer, with a color change at every swap. |
| Any other | Use the `.stl` files: set the copies, press *Arrange* and add the swaps listed here. |

Pieces marked <sup>5-6</sup> come from `extension/` and <sup>CK</sup> from `cities-and-knights/`. Delete them from the plate if you don't play that set.

<img src="basegame/renders/10_cama_de_un_jugador.jpg" alt="Everything for the red player on a single plate" width="100%">

**One player fits on one plate:** 15 `camino`, 5 `poblado` and 4 `ciudad`, plus 3 `muralla`, 2 of each `caballero` and 1 `cuadro_mejoras` for Cities & Knights.

| Plate | Pieces | Filament | Time | PLA |
|:---:|---|---|:---:|:---:|
| [1](plates/01_mar.3mf?raw=true) | 3 `mar` | blue, cream at 10 mm | 3h17 | 61 g |
| [2](plates/02_jugador_blanco.3mf?raw=true) | White player, `dado_eventos` <sup>CK</sup> | cream | 6h58 | 66 g |
| [3](plates/03_fichas.3mf?raw=true) | Tokens, all but 6 and 8: 14, and 8 more <sup>5-6</sup> | cream, dark gray at 3 mm | 1h57 | 22 g |
| [4](plates/04_montana.3mf?raw=true) | 3 `montana` | dark gray, gray at 7 mm, cream at 34 mm | 4h55 | 88 g |
| [5](plates/05_fichas_6_y_8.3mf?raw=true) | Tokens 6 and 8: 4, and 2 more <sup>5-6</sup> | cream, red at 3 mm | 0h34 | 6 g |
| [6](plates/06_jugador_rojo.3mf?raw=true) | Red player, 1 `dado` <sup>CK</sup> | red | 6h58 | 67 g |
| [7](plates/07_jugador_azul.3mf?raw=true) | Blue player | blue | 6h39 | 62 g |
| [8](plates/08_mar.3mf?raw=true) | 3 `mar` | blue, cream at 10 mm | 3h17 | 61 g |
| [9](plates/09_mar_ballena.3mf?raw=true) | 3 `mar_ballena` | blue, cream at 10 mm | 3h30 | 63 g |
| [10](plates/10_puertos.3mf?raw=true) | 3 `puerto_general` | blue, brown at 9 mm, cream at 14 mm | 3h40 | 66 g |
| [11](plates/11_puertos.3mf?raw=true) | `puerto_general`, `puerto_madera`, `puerto_lana` | blue, brown at 9 mm, cream at 14 mm | 3h42 | 67 g |
| [12](plates/12_puertos.3mf?raw=true) | `puerto_trigo`, `puerto_ladrillo`, `puerto_mineral` | blue, brown at 9 mm, cream at 14 mm | 3h43 | 67 g |
| [13](plates/13_ladron_y_yelmos.3mf?raw=true) | `ladron`, 36 `yelmo` <sup>CK</sup>, 18 `marcador` <sup>CK</sup>, `barco_barbaro` <sup>CK</sup> | gray | 3h20 | 22 g |
| [14](plates/14_colinas.3mf?raw=true) | 3 `colinas` | terracotta, orange at 7 mm, terracotta at 19 mm | 4h58 | 91 g |
| [15](plates/15_jugador_naranja.3mf?raw=true) | Orange player | orange | 6h39 | 62 g |
| [16](plates/16_bosque.3mf?raw=true) | 3 `bosque` | brown, dark green at 7 mm | 5h37 | 81 g |
| [17](plates/17_bosque_cabana.3mf?raw=true) | 1 `bosque`, 2 `bosque_cabana` <sup>5-6</sup> | brown, dark green at 7 mm | 5h33 | 81 g |
| [18](plates/18_pradera.3mf?raw=true) | 3 `pradera` | brown, light green at 7 mm | 3h38 | 66 g |
| [19](plates/19_pradera_corral.3mf?raw=true) | 1 `pradera`, 2 `pradera_corral` <sup>5-6</sup> | brown, light green at 7 mm | 3h57 | 67 g |
| [20](plates/20_campo.3mf?raw=true) | 3 `campo` | brown, yellow at 9 mm | 5h00 | 80 g |
| [21](plates/21_campo_granero.3mf?raw=true) | 1 `campo`, 2 `campo_granero` <sup>5-6</sup> | brown, yellow at 9 mm | 5h36 | 85 g |
| [22](plates/22_desiertos.3mf?raw=true) | `desierto`, `desierto_ruinas` <sup>5-6</sup> | brown, yellow at 7 mm | 3h05 | 49 g |
| | **The base game is ready to play** | | **97&nbsp;h** | **1.38&nbsp;kg** |
| [23](plates/23_metropolis.3mf?raw=true) | 3 `metropolis` <sup>CK</sup>, `mercader` <sup>CK</sup>, 1 `dado` <sup>CK</sup> | yellow | 0h45 | 8 g |
| [24](plates/24_montana_picos.3mf?raw=true) | 2 `montana_picos` <sup>5-6</sup> | dark gray, gray at 7 mm, cream at 34 mm | 3h27 | 61 g |
| [25](plates/25_colinas_cantera.3mf?raw=true) | 2 `colinas_cantera` <sup>5-6</sup> | terracotta, orange at 7 mm, terracotta at 19 mm | 3h46 | 63 g |
| [26](plates/26_mar_faro_y_flota.3mf?raw=true) | `mar_faro` <sup>5-6</sup>, `flota_barbara` <sup>CK</sup> | blue, cream at 10 mm, red at 40 mm | 2h53 | 49 g |
| [27](plates/27_puertos_y_naufragio.3mf?raw=true) | `puerto_general` <sup>5-6</sup>, `puerto_lana` <sup>5-6</sup>, `mar_naufragio` <sup>5-6</sup> | blue, brown at 9 mm, cream at 14 mm | 3h41 | 66 g |
| [28](plates/28_jugador_verde.3mf?raw=true) | Green player | green | 6h39 | 62 g |
| [29](plates/29_jugador_cafe.3mf?raw=true) | Brown player | dark brown | 6h39 | 62 g |
| | **All four sets are complete** | | **124&nbsp;h** | **1.75&nbsp;kg** |

- **What the last plates add.** Plates 23 and 26 complete Cities & Knights for 3 and 4 players. Plates 24 to 29 add the bigger board and players 5 and 6.
- **Keep the order.** After plates 1, 2, 3, 4, 5, 7 and 22, the next one starts with the filament that is already loaded.
- **Bigger bed?** A 220 mm bed takes 4 tiles. A 256 mm bed takes 8, in rows of 3, 2 and 3, and the 19 tile plates become 10.
- **No swaps?** Delete the pauses and print each tile in one color. Keep the ones on plates 3 and 5, or the numbers will be hard to read.

> [!TIP]
> Test as you go. With plate 1, check that the magnets fit before printing 50 more tiles. Add a spare `yelmo` to plate 2 and check that it goes on a knight and that the city sits on its wall. If the helmet is tight, scale the ones on plate 13 to 105%.

## Settings

The plate files already include these. 0.4 mm nozzle, 2 walls and no supports for everything.

| What | Layer | Infill | Brim |
|---|:---:|:---:|:---:|
| Tiles | 0.25 mm | 12% | None |
| Tokens | 0.2 mm | 12% | None |
| Players | 0.2 mm | 12% | 3 mm, only on `camino` |
| Plates 13 and 23 | 0.2 mm | 12% | 3 mm, except on `mercader` |
| Dice | 0.2 mm | 100% | 3 mm |

Use 0.25 mm for the first layer of the tiles too. Every block and every swap height then lands exactly on a layer, and you save 10 hours over 0.2 mm.

Times and weights are PrusaSlicer estimates at 80 to 160 mm/s, without failed prints. A faster printer needs less: on an A1 mini, Bambu Studio estimates 80 hours for all 29 plates.

## Filament

13 colors cover everything: here cream stands in for white, dark gray for black, and yellow for sand and gold. Only blue and brown need more than a 250 g spool.

At every pause, unload the old color, load the new one, purge until it comes out clean and resume.

| Color | PLA | Where it goes |
|---|:---:|---|
| Blue | 492 g | sea, harbors, blue player |
| Brown | 339 g | base of the land tiles, docks |
| Cream | 131 g | white player, tokens, snow, foam and sails |
| Orange | 114 g | orange player, hills |
| Terracotta | 100 g | hills |
| Gray | 96 g | mountains, robber, helmets, markers, barbarian ship |
| Yellow | 87 g | fields, deserts, metropolises, merchant |
| Dark green | 78 g | forest |
| Dark gray | 72 g | base of the mountains, token numbers |
| Red | 68 g | red player, tokens 6 and 8, lighthouse |
| Green | 62 g | green player |
| Dark brown | 62 g | brown player |
| Light green | 49 g | pasture |

Printing the hills only in terracotta removes 4 swaps and makes the orange player easier to spot.

## Magnets and cards

**Magnets, 5 x 2 mm:** the base game takes 360 and the 5-6 player board 524 in total, so the extension only adds 164. Those 524 cover both boards if the same six sea or harbor tiles always go in the corners. With 624 you fill every side and can shuffle the sea too. [How to glue them](README.md#magnets).

**Cards:** 22 letter-size sheets, at 100% scale and flipped on the long edge. Print the last pages on one side only: they are cost tables and help sheets, one per player.

| PDF | Double-sided | One side | Sheets |
|---|:---:|:---:|:---:|
| [`cartas_5-6.pdf`](extension/cartas_5-6.pdf) | 1 to 8 | 9 | 5 |
| [`cartas_caballeros.pdf`](cities-and-knights/cartas_caballeros.pdf) | 1 to 22 | 23, 24 | 13 |
| [`cartas_caballeros_5-6.pdf`](cities-and-knights-5-6/cartas_caballeros_5-6.pdf) | 1 to 6 | 7 | 4 |

If you will only play Cities & Knights, skip pages 7 to 9 of the first one. It doesn't use development cards or those cost tables.
