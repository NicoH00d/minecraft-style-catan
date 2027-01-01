<div align="center">

<img src="basegame/renders/banner.jpg" alt="Catan Voxel" width="100%">

# Catan Voxel

**A full Catan board made of blocks. 3D print it, snap it together with magnets, play.**<br>
Base game, 5-6 player extension and Cities & Knights. Designed for single-color printers. No supports.

![Pieces](https://img.shields.io/badge/pieces-363_in_4_sets-f9b62a?style=for-the-badge)
![Players](https://img.shields.io/badge/players-3_to_6-2f9e44?style=for-the-badge)
![Supports](https://img.shields.io/badge/supports-0-e8590c?style=for-the-badge)
![PLA](https://img.shields.io/badge/PLA-1.7_kg_for_everything-1c7ed6?style=for-the-badge)

![Blender](https://img.shields.io/badge/Blender-5.3-E87D0D?style=flat-square&logo=blender&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/status-digitally_verified-868e96?style=flat-square)

[**Print it**](#print-it-in-3-steps) •
[**Pieces**](#whats-in-the-box) •
[**5-6 players**](#5-6-player-extension) •
[**Cities & Knights**](#cities--knights) •
[**Colors**](#two-ways-to-print-it) •
[**Magnets**](#magnets) •
[**Robber**](#the-robber) •
[**Customize**](#make-it-yours)

<img src="basegame/renders/giro.gif" alt="Spinning board" width="640">

</div>

## Highlights

- **Magnetic tiles:** any side of any tile connects to any other.
- **One color is enough:** print each piece in a single color, or swap filament at a set height for the full look.
- **Zero supports:** every model is designed to print straight off the bed.
- **Easy to read from your seat:** roads, settlements and cities are tall enough to spot across the table.
- **Packed with detail:** hilltop villages, walled cities, windmills, mountains with a mine, ships and a whale.
- **A robber with an axe:** arm raised, ready to ruin someone's turn.
- **Room for six:** the extension adds 11 new terrains, a lighthouse, a shipwreck, two player colors and printable cards.
- **Cities & Knights too:** 24 knights with removable helmets, city walls, metropolises, a barbarian fleet and 96 printable cards.
- **Everything is code:** change a number, run one command, get new STLs.

## Gallery

<img src="basegame/renders/5_detalle.jpg" alt="Close-up of the board" width="100%">

| Settlement, city, roads and robber | Harbors with raised icons |
|:---:|:---:|
| <img src="basegame/renders/3_poblado_ciudad_ladron.jpg" alt="Settlement, city, roads and robber"> | <img src="basegame/renders/6_puertos.jpg" alt="Harbors"> |

<sub>These are Blender renders of the same models you print.</sub>

## Print it in 3 steps

1. **Download** and unzip what you want to play:

   | Game | Players | You need |
   |---|:---:|---|
   | Catan | 3 to 4 | [Base game](basegame/catan_voxel_impresion.zip) |
   | Catan | 5 to 6 | Base game + [5-6 extension](extension/catan_voxel_5-6_impresion.zip) |
   | Cities & Knights | 3 to 4 | Base game + [Cities & Knights](cities-and-knights/catan_voxel_ciudades_y_caballeros_impresion.zip) |
   | Cities & Knights | 5 to 6 | All three + [Cities & Knights 5-6](cities-and-knights-5-6/catan_voxel_ciudades_y_caballeros_5-6_impresion.zip) |

   Printing more than one? The [printing guide](PRINTING_GUIDE.md) puts all four on 29 plates instead of 47, with nothing printed twice. Each plate is a file ready to slice.

2. **Open** the `.stl` files in your slicer (Cura, PrusaSlicer, Bambu Studio or any other).
3. **Print** with these settings:

| Nozzle | Layer | Infill | Walls | Supports | Brim |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 0.4 mm | 0.2 mm | 12% | 2 | None | 3 mm, only for `camino`, `ladron` and the [small expansion pieces](#cities--knights) |

> [!TIP]
> Start with `ladron.stl` and one `mar.stl`. They tell you if the joints and magnets fit on your printer before you commit to the full set.

## What's in the box

<img src="basegame/renders/7_terrenos.jpg" alt="The 6 terrains: forest, pasture, fields, mountains, hills and desert" width="100%">

| Group | Pieces | Count |
|---|---|:---:|
| Terrain | 4 forest, 4 pasture, 4 fields, 3 mountains, 3 hills, 1 desert | **19** |
| Sea | 6 sea, 3 sea with a whale | **9** |
| Harbors | four 3:1 and one 2:1 per resource | **9** |
| Number tokens | 2 and 12 once, all others twice | **18** |
| Roads | 15 per player | **60** |
| Settlements | 5 per player | **20** |
| Cities | 4 per player | **16** |
| Robber | 4 parts to glue | **1** |

**Total:** 152 pieces, about 77 hours and 1 kg of PLA, as estimated by the slicer. You use the cards, dice and rules from your original game.

<details>
<summary><b>Full print list: files, times and filament swaps</b></summary>

<br>

File names are in Spanish. Time and weight are per piece. Heights are where you pause to swap filament.

| File | Piece | Qty | Time | PLA | Colors |
|---|---|:---:|:---:|:---:|---|
| `bosque` | Forest | 4 | 2h10 | 26 g | brown, dark green at 7 mm |
| `pradera` | Pasture | 4 | 1h22 | 21 g | brown, light green at 7 mm |
| `campo` | Fields | 4 | 1h57 | 26 g | brown, yellow at 9 mm |
| `montana` | Mountains | 3 | 1h52 | 28 g | dark gray, gray at 7 mm, white at 34 mm |
| `colinas` | Hills | 3 | 1h53 | 29 g | terracotta, orange at 7 mm, terracotta at 19 mm |
| `desierto` | Desert | 1 | 1h36 | 23 g | dark sand, light sand at 7 mm |
| `mar` | Sea | 6 | 1h14 | 19 g | blue, white at 10 mm |
| `mar_ballena` | Sea with a whale | 3 | 1h19 | 20 g | blue, white at 10 mm |
| `puerto_general` | 3:1 harbor | 4 | 1h23 | 21 g | blue, brown at 9 mm, cream at 14 mm |
| `puerto_madera` | 2:1 lumber harbor | 1 | 1h24 | 21 g | same as 3:1 |
| `puerto_lana` | 2:1 wool harbor | 1 | 1h24 | 21 g | same as 3:1 |
| `puerto_trigo` | 2:1 grain harbor | 1 | 1h24 | 21 g | same as 3:1 |
| `puerto_ladrillo` | 2:1 brick harbor | 1 | 1h24 | 21 g | same as 3:1 |
| `puerto_mineral` | 2:1 ore harbor | 1 | 1h24 | 21 g | same as 3:1 |
| `ficha_2`, `ficha_12` | Tokens 2 and 12 | 1 each | 5 min | 1 g | cream, black at 3 mm |
| `ficha_3`, `4`, `5`, `9`, `10`, `11` | Tokens | 2 each | 5 min | 1 g | cream, black at 3 mm |
| `ficha_6`, `ficha_8` | Tokens 6 and 8 | 2 each | 5 min | 1 g | cream, red at 3 mm |
| `camino` | Road | 60 | 7 min | 1 g | player color |
| `poblado` | Settlement | 20 | 12 min | 1.5 g | player color |
| `ciudad` | City | 16 | 20 min | 2.3 g | player color |
| `ladron` | Robber | 1 | 18 min | 2.6 g | dark gray |

</details>

## 5-6 player extension

<img src="extension/renders/1_tablero_5-6.jpg" alt="The 30-terrain board for 5 and 6 players" width="100%">

It grows the board to **30 terrains and 11 harbors**, in rows of 3-4-5-6-5-4-3. All terrain and sea tiles are new designs, with **5-6** engraved underneath so you can sort the sets when you pack up. You need the base game too.

<img src="extension/renders/2_terrenos.jpg" alt="The 6 new terrains: cabin forest, sheep pen, barn, twin peaks, quarry and desert ruins" width="100%">

<img src="extension/renders/5_detalle.jpg" alt="Close-up of the 5-6 player board" width="100%">

| Lighthouse, shipwreck and wool harbor | Green and brown players |
|:---:|:---:|
| <img src="extension/renders/3_mar_y_puerto.jpg" alt="Lighthouse, shipwreck and wool harbor"> | <img src="extension/renders/4_figuras.jpg" alt="Green and brown settlements, cities and roads"> |

| Group | Pieces | Count |
|---|---|:---:|
| Terrain | 2 forest, 2 pasture, 2 fields, 2 mountains, 2 hills, 1 desert | **11** |
| Sea | 1 lighthouse, 1 shipwreck | **2** |
| Harbors | one 3:1 and one 2:1 wool | **2** |
| Number tokens | one of each, 2 to 12 | **10** |
| Roads, settlements, cities | 15, 5 and 4 per new player | **48** |
| Cards | 25 resources and 9 development, as a PDF | **34** |
| Cost tables | one per new player, same PDF | **2** |

**Total:** 73 printed pieces, about 37 hours and 450 g of PLA. The 10 tokens plus the 18 in the base game make the full set of 28.

<img src="extension/renders/6_cartas.jpg" alt="Printable cards and cost table" width="100%">

[`cartas_5-6.pdf`](extension/cartas_5-6.pdf) has cards with original art, in Spanish, at 54 x 80 mm. Print it at 100%, double-sided. Their backs differ from your original deck, so use sleeves with an opaque back. To translate or restyle them, edit [`cartas.html`](extension/cartas/cartas.html) and print it to PDF.

<details>
<summary><b>Full print list for the extension</b></summary>

<br>

| File | Piece | Qty | Time | PLA | Colors |
|---|---|:---:|:---:|:---:|---|
| `bosque_cabana` | Forest with a cabin | 2 | 2h07 | 26 g | brown, dark green at 7 mm |
| `pradera_corral` | Pasture with a sheep pen and a well | 2 | 1h34 | 21 g | brown, light green at 7 mm |
| `campo_granero` | Fields with a barn and a silo | 2 | 2h17 | 28 g | brown, yellow at 9 mm |
| `montana_picos` | Twin peaks with a ruined tower | 2 | 1h58 | 29 g | dark gray, gray at 7 mm, white at 34 mm |
| `colinas_cantera` | Clay quarry with a kiln | 2 | 2h07 | 30 g | terracotta, orange at 7 mm, terracotta at 19 mm |
| `desierto_ruinas` | Desert with an obelisk | 1 | 1h55 | 24 g | dark sand, light sand at 7 mm |
| `mar_faro` | Sea with a lighthouse | 1 | 1h36 | 23 g | blue, white at 10 mm, red at 40 mm |
| `mar_naufragio` | Sea with a shipwreck | 1 | 1h21 | 20 g | blue, brown at 9 mm, white at 26 mm |
| `puerto_general` | 3:1 harbor | 1 | 1h24 | 21 g | blue, brown at 9 mm, cream at 14 mm |
| `puerto_lana` | 2:1 wool harbor | 1 | 1h25 | 21 g | same as 3:1 |
| `ficha_2` to `ficha_12` | Number tokens | 1 each | 6 min | 1 g | cream, black at 3 mm (red for 6 and 8) |
| `camino` | Road | 30 | 7 min | 1 g | green or brown |
| `poblado` | Settlement | 10 | 12 min | 1.5 g | green or brown |
| `ciudad` | City | 8 | 20 min | 2.3 g | green or brown |

</details>

Setup and turn order for 5 and 6 players are in the [extension guide](extension/LEEME.md) (Spanish). Follow the rulebook of your own edition.

## Cities & Knights

<img src="cities-and-knights/renders/1_tablero.jpg" alt="The board with knights, walls, metropolises, improvement boards and the barbarian fleet" width="100%">

Every piece of the expansion, made to fit the same board. You need the base game too.

<img src="cities-and-knights/renders/2_caballeros_y_mercader.jpg" alt="Knights of level 1, 2 and 3 with and without helmet, and the merchant around a number token" width="100%">

- **Helmet on, knight active.** Helmets lift off when a knight rests. The steps of the base show its level.
- **The merchant goes around the number token**, so the number stays visible and the robber still fits inside.

<img src="cities-and-knights/renders/3_muralla_y_metropolis.jpg" alt="City wall, walled city and the three metropolises" width="100%">

- **The wall slides under the city**, in any of its four turns.
- **Each metropolis is a cap for the tall tower:** a crown, a market or an observatory.

| Barbarian fleet, improvement board and dice | Close-up of the board |
|:---:|:---:|
| <img src="cities-and-knights/renders/4_flota_cuadro_y_dados.jpg" alt="Barbarian track with its ship, city improvement board and dice"> | <img src="cities-and-knights/renders/5_detalle.jpg" alt="Knights and a walled metropolis on the board"> |

| Group | Pieces | Count |
|---|---|:---:|
| Knights | 2 of each level per player | **24** |
| Helmets | one per knight | **24** |
| City walls | 3 per player | **12** |
| Metropolises | 4 each of trade, politics and science | **12** |
| Improvement boards | one per player, with 3 markers each | **4 + 12** |
| Barbarians | track and ship | **2** |
| Dice | 1 event die, 2 number dice | **3** |
| Merchant | 1 | **1** |
| Cards | 36 commodities, 54 progress and 6 Defender, as a PDF | **96** |
| Help sheets | one per player, same PDF | **4** |

**Total:** 94 printed pieces, about 18 hours and 170 g of PLA. Only one metropolis of each kind can be in play, so 3 are enough if you want to save time.

<img src="cities-and-knights/renders/6_cartas.jpg" alt="Commodity, progress and Defender cards" width="100%">

[`cartas_caballeros.pdf`](cities-and-knights/cartas_caballeros.pdf) has cards with original art and short texts in Spanish, at 54 x 80 mm. Print it at 100%, double-sided, and use sleeves with an opaque back. To translate or restyle them, edit [`cartas.html`](cities-and-knights/cartas/cartas.html) and print it to PDF.

<details>
<summary><b>Full print list for Cities & Knights</b></summary>

<br>

| File | Piece | Qty | Time | PLA | Brim | Colors |
|---|---|:---:|:---:|:---:|:---:|---|
| `caballero_1` | Knight, level 1 | 8 | 11 min | 1 g | | player color |
| `caballero_2` | Knight, level 2 | 8 | 12 min | 1.2 g | | player color |
| `caballero_3` | Knight, level 3 | 8 | 14 min | 1.6 g | | player color |
| `yelmo` | Helmet | 24 | 4 min | 0.3 g | 3 mm | gray |
| `muralla` | City wall | 12 | 6 min | 1 g | | player color |
| `metropolis_comercio` | Trade metropolis | 4 | 6 min | 0.7 g | 3 mm | gold |
| `metropolis_politica` | Politics metropolis | 4 | 4 min | 0.4 g | 3 mm | gold |
| `metropolis_ciencia` | Science metropolis | 4 | 6 min | 0.6 g | 3 mm | gold |
| `cuadro_mejoras` | Improvement board | 4 | 1h18 | 19 g | | player color |
| `marcador` | Improvement marker | 12 | 5 min | 0.4 g | 3 mm | gray |
| `mercader` | Merchant | 1 | 13 min | 1.3 g | | gold |
| `flota_barbara` | Barbarian track | 1 | 1h41 | 23 g | | blue, cream at 10 mm |
| `barco_barbaro` | Barbarian ship | 1 | 9 min | 0.8 g | 3 mm | black |
| `dado_eventos` | Event die | 1 | 12 min | 2.3 g | 3 mm | white |
| `dado` | Number die | 2 | 12 min | 2.2 g | 3 mm | one red, one yellow |

</details>

How each piece works is in the [print guide](cities-and-knights/LEEME.md) (Spanish). Follow the rulebook of your own edition.

### Cities & Knights for 5 and 6 players

<img src="cities-and-knights-5-6/renders/1_tablero_5-6.jpg" alt="The 30-terrain board with Cities and Knights for six players" width="100%">

This set is not the same as the 5-6 player extension of the base game: you need both. It adds the green and brown players: **12 knights, 12 helmets, 6 walls, 6 metropolises, 2 improvement boards and 6 markers**. That is 44 pieces, about 7.5 hours and 70 g of PLA, from the same models as above.

<img src="cities-and-knights-5-6/renders/2_figuras.jpg" alt="Green and brown knights, metropolises and improvement boards" width="100%">

[`cartas_caballeros_5-6.pdf`](cities-and-knights-5-6/cartas_caballeros_5-6.pdf) has the 18 extra commodities, 2 Defender cards and 2 help sheets. The extra building phase is explained in its [guide](cities-and-knights-5-6/LEEME.md) (Spanish).

## Two ways to print it

| With filament swaps | One color per piece |
|:---:|:---:|
| <img src="basegame/renders/1_tablero_con_cambios_de_filamento.jpg" alt="Board with filament swaps"> | <img src="basegame/renders/2_tablero_un_color_por_pieza.jpg" alt="Board with one color per piece"> |
| Pause at a set height and change the spool | Just hit print |

Print several copies of the same tile on one bed and a single swap covers them all. Even with one color per piece, do the swap on the number tokens: a number in the same color as its token is hard to read.

> [!TIP]
> Give players colors that are not on the tiles. Orange is the hardest to spot, next to the hills and fields: swap it for purple, or print the hills in terracotta.

## Magnets

<img src="basegame/renders/8_imanes.jpg" alt="Tiles with their magnets and the + and - marks underneath" width="100%">

- **5 x 2 mm** neodymium discs, 2 per side of each tile.
- The base game needs **360**, or 444 if you also fill the outer edge of the board.
- The 5-6 player board needs **524** in total, or 624 filling everything.
- The **+** and **-** marks underneath tell you which way each magnet faces.
- The barbarian track has magnet holes too, in case you want to snap it to the edge. They are optional.

> [!WARNING]
> Magnets are dangerous if swallowed. Keep them away from small children.

<details>
<summary><b>How to glue them the right way round</b></summary>

<br>

1. Stack the magnets and mark the top face of each one as you take it off. That way it is always the same pole.
2. Next to a **+**, the marked face points outward. Next to a **-**, it points inward.
3. Fix each magnet with a drop of super glue.
4. Test the tile against a finished one before the glue sets.

</details>

## The robber

<img src="basegame/renders/4_ladron.jpg" alt="Robber with a raised arm and an axe" width="100%">

`ladron.stl` holds all 4 parts, laid flat on the same bed. Use a drop of glue on each joint:

1. The head goes on the neck peg.
2. The axe handle goes into the hand. It is square, so you can turn the blade any way you like.
3. The feet go into the base.

## Make it yours

You need **Python 3.13**. No Blender install required: `bpy` ships with it.

```bash
pip install bpy numpy scipy manifold3d
```

```bash
python scripts/generar.py --export
```

That builds all 76 STLs and checks every mesh. Add a folder name, such as `basegame` or `cities-and-knights`, to build only that set. Then check that everything fits:

```bash
python scripts/verificar.py
```

Check that everything prints (thin walls, overhangs, loose islands, bed contact):

```bash
python scripts/auditar.py
```

Rebuild the 29 plates of the printing guide:

```bash
python scripts/camas.py
```

And take your own pictures:

```bash
python scripts/blender_escena.py tablero board.png 2000 1300 30
```

```bash
python scripts/blender_escena.py tablero56 board_5-6.png 2000 1300 30
```

```bash
python scripts/blender_escena.py caballeros cities_knights.png 2000 1300 30
```

```mermaid
flowchart LR
    A["piezas.py + ladron.py<br>ciudades.py + caballeros.py"] --> B["generar.py"]
    B --> C["stl/ of each set"]
    B --> D["blender_escena.py"]
    A --> E["verificar.py"]
    C --> F["Your slicer"]
    C --> I["auditar.py"]
    C --> K["camas.py"]
    D --> G["Renders and .blend"]
    E --> H["Fit and magnets"]
    I --> J["Printability"]
    K --> L["plates/"]
```

| I want to change... | Where |
|---|---|
| Magnet size | `IMAN_D` and `IMAN_H` in `scripts/piezas.py` |
| Tiles, settlements, cities or roads | `scripts/piezas.py` |
| The robber | `scripts/ladron.py` |
| Knights, helmets and the merchant | `scripts/caballeros.py` |
| Walls, metropolises, barbarians, boards and dice | `scripts/ciudades.py` |
| Cameras and lights | `scripts/blender_escena.py` |
| What goes on each plate | `scripts/camas.py` |
| Cards and cost tables | `extension/cartas/cartas.html` and `cities-and-knights/cartas/cartas.html` |

<details>
<summary><b>Project structure</b></summary>

<br>

```
PRINTING_GUIDE.md                  all four sets on the fewest plates
plates/                            the 29 plates, ready to slice
  catan_voxel_camas.zip            all of them in one download
basegame/                          3 to 4 players
  catan_voxel_impresion.zip        all STLs plus the print guide
  catan_voxel.blend                board and pieces to view or edit in Blender
  LEEME.md                         print guide in Spanish
  stl/                             one file per model
  renders/                         images used in this README
extension/                         5 to 6 players
  catan_voxel_5-6_impresion.zip    all STLs, cards and print guide
  catan_voxel_5-6.blend            the big board and the new pieces
  cartas_5-6.pdf                   printable cards and cost tables
  cartas/                          source of the cards
  LEEME.md                         print guide in Spanish
  stl/  renders/
cities-and-knights/                Cities & Knights, 3 to 4 players
  *_impresion.zip                  all STLs, cards and print guide
  *.blend                          board with the expansion, and its pieces
  cartas_caballeros.pdf            printable cards and help sheets
  cartas/                          source of the cards, also for 5 to 6
  LEEME.md  stl/  renders/
cities-and-knights-5-6/            Cities & Knights, 5 to 6 players
  same layout
scripts/                           the code that builds everything
```

</details>

## Status

- [x] 76 models with watertight meshes
- [x] Every piece fits on every tile, with at least 0.4 mm to spare
- [x] Magnet polarity
- [x] No supports, loose islands or walls thinner than 0.75 mm
- [x] Test slicing in Bambu Studio, OrcaSlicer and PrusaSlicer
- [ ] First real print

## License

[MIT](LICENSE). It covers the models and code in this repo, not the CATAN or Minecraft names and trademarks.

## Disclaimer

Unofficial fan project for personal use, inspired by the blocky look of Minecraft. Not affiliated with or endorsed by CATAN, Mojang or Microsoft. All names and trademarks belong to their owners.

<div align="center">
<br>

**Like it? Leave a star and share a photo of your board.**

</div>
