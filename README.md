<div align="center">

<img src="basegame/renders/banner.jpg" alt="Catan Voxel" width="100%">

# Catan Voxel

**A full Catan board made of blocks. 3D print it, snap it together with magnets, play.**<br>
Base game for 3 to 4 players, plus an extension for 5 to 6. Designed for single-color printers. No supports.

![Pieces](https://img.shields.io/badge/pieces-152_+_73-f9b62a?style=for-the-badge)
![Players](https://img.shields.io/badge/players-3_to_6-2f9e44?style=for-the-badge)
![Supports](https://img.shields.io/badge/supports-0-e8590c?style=for-the-badge)
![PLA](https://img.shields.io/badge/PLA-1_kg_+_450_g-1c7ed6?style=for-the-badge)

![Blender](https://img.shields.io/badge/Blender-5.3-E87D0D?style=flat-square&logo=blender&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/status-digitally_verified-868e96?style=flat-square)

[**Print it**](#print-it-in-3-steps) •
[**Pieces**](#whats-in-the-box) •
[**5-6 players**](#5-6-player-extension) •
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
- **Packed with detail:** houses with chimneys, towers, windmills, mountains with a mine, ships and a whale.
- **A robber with an axe:** arm raised, ready to ruin someone's turn.
- **Room for six:** the extension adds 11 new terrains, a lighthouse, a shipwreck, two player colors and printable cards.
- **Everything is code:** change a number, run one command, get new STLs.

## Gallery

<img src="basegame/renders/5_detalle.jpg" alt="Close-up of the board" width="100%">

| House, tower, roads and robber | Harbors with raised icons |
|:---:|:---:|
| <img src="basegame/renders/3_casa_torre_ladron.jpg" alt="House, tower, roads and robber"> | <img src="basegame/renders/6_puertos.jpg" alt="Harbors"> |

<sub>These are Blender renders of the same models you print.</sub>

## Print it in 3 steps

1. **Download** and unzip the [base game](basegame/catan_voxel_impresion.zip). For 5 or 6 players, also get the [extension](extension/catan_voxel_5-6_impresion.zip).
2. **Open** the `.stl` files in your slicer (Cura, PrusaSlicer, Bambu Studio or any other).
3. **Print** with these settings:

| Nozzle | Layer | Infill | Walls | Supports | Brim |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 0.4 mm | 0.2 mm | 12% | 2 | None | 3 mm, only for `ciudad` and `ladron` |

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

**Total:** 152 pieces, about 74 hours and 1 kg of PLA, as estimated by the slicer. You use the cards, dice and rules from your original game.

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
| `colinas` | Hills | 3 | 1h48 | 28 g | terracotta, orange at 7 mm, terracotta at 19 mm |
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
| `camino` | Road | 60 | 5 min | 0.7 g | player color |
| `poblado` | Settlement | 20 | 12 min | 1.7 g | wood, player color at 10.5 mm |
| `ciudad` | City | 16 | 18 min | 2.5 g | wood, player color at 17.5 mm |
| `ladron` | Robber | 1 | 18 min | 2.6 g | dark gray |

</details>

## 5-6 player extension

<img src="extension/renders/1_tablero_5-6.jpg" alt="The 30-terrain board for 5 and 6 players" width="100%">

It grows the board to **30 terrains and 11 harbors**, in rows of 3-4-5-6-5-4-3. All terrain and sea tiles are new designs, with **5-6** engraved underneath so you can sort the sets when you pack up. You need the base game too.

<img src="extension/renders/2_terrenos.jpg" alt="The 6 new terrains: cabin forest, sheep pen, barn, twin peaks, quarry and desert ruins" width="100%">

<img src="extension/renders/5_detalle.jpg" alt="Close-up of the 5-6 player board" width="100%">

| Lighthouse, shipwreck and wool harbor | Green and brown players |
|:---:|:---:|
| <img src="extension/renders/3_mar_y_puerto.jpg" alt="Lighthouse, shipwreck and wool harbor"> | <img src="extension/renders/4_figuras.jpg" alt="Green and brown houses, towers and roads"> |

| Group | Pieces | Count |
|---|---|:---:|
| Terrain | 2 forest, 2 pasture, 2 fields, 2 mountains, 2 hills, 1 desert | **11** |
| Sea | 1 lighthouse, 1 shipwreck | **2** |
| Harbors | one 3:1 and one 2:1 wool | **2** |
| Number tokens | one of each, 2 to 12 | **10** |
| Roads, settlements, cities | 15, 5 and 4 per new player | **48** |
| Cards | 25 resources and 9 development, as a PDF | **34** |
| Cost tables | one per new player, same PDF | **2** |

**Total:** 73 printed pieces, about 36 hours and 450 g of PLA. The 10 tokens plus the 18 in the base game make the full set of 28.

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
| `montana_picos` | Twin peaks with a ruined tower | 2 | 1h59 | 29 g | dark gray, gray at 7 mm, white at 34 mm |
| `colinas_cantera` | Clay quarry with a kiln | 2 | 2h02 | 29 g | terracotta, orange at 7 mm, terracotta at 19 mm |
| `desierto_ruinas` | Desert with an obelisk | 1 | 1h55 | 24 g | dark sand, light sand at 7 mm |
| `mar_faro` | Sea with a lighthouse | 1 | 1h36 | 23 g | blue, white at 10 mm, red at 40 mm |
| `mar_naufragio` | Sea with a shipwreck | 1 | 1h21 | 20 g | blue, brown at 9 mm, white at 26 mm |
| `puerto_general` | 3:1 harbor | 1 | 1h24 | 21 g | blue, brown at 9 mm, cream at 14 mm |
| `puerto_lana` | 2:1 wool harbor | 1 | 1h25 | 21 g | same as 3:1 |
| `ficha_2` to `ficha_12` | Number tokens | 1 each | 6 min | 1 g | cream, black at 3 mm (red for 6 and 8) |
| `camino` | Road | 30 | 5 min | 0.7 g | green or brown |
| `poblado` | Settlement | 10 | 12 min | 1.7 g | wood, green or brown at 10.5 mm |
| `ciudad` | City | 8 | 18 min | 2.5 g | wood, green or brown at 17.5 mm |

</details>

Setup and turn order for 5 and 6 players are in the [extension guide](extension/LEEME.md) (Spanish). Follow the rulebook of your own edition.

## Two ways to print it

| With filament swaps | One color per piece |
|:---:|:---:|
| <img src="basegame/renders/1_tablero_con_cambios_de_filamento.jpg" alt="Board with filament swaps"> | <img src="basegame/renders/2_tablero_un_color_por_pieza.jpg" alt="Board with one color per piece"> |
| Pause at a set height and change the spool | Just hit print |

Print several copies of the same tile on one bed and a single swap covers them all.

## Magnets

<img src="basegame/renders/8_imanes.jpg" alt="Tiles with their magnets and the + and - marks underneath" width="100%">

- **5 x 2 mm** neodymium discs, 2 per side of each tile.
- The base game needs **360**, or 444 if you also fill the outer edge of the board.
- The 5-6 player board needs **524** in total, or 624 filling everything.
- The **+** and **-** marks underneath tell you which way each magnet faces.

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

That builds all 51 STLs, 28 in `basegame/stl/` and 23 in `extension/stl/`, and checks every mesh. Add `basegame` or `extension` to build only one. Then check the fit and take your own picture:

```bash
python scripts/verificar.py
```

```bash
python scripts/blender_escena.py tablero board.png 2000 1300 30
```

```bash
python scripts/blender_escena.py tablero56 board_5-6.png 2000 1300 30
```

```mermaid
flowchart LR
    A["piezas.py + ladron.py"] --> B["generar.py"]
    B --> C["basegame/stl + extension/stl"]
    B --> D["blender_escena.py"]
    A --> E["verificar.py"]
    C --> F["Your slicer"]
    D --> G["Renders and .blend"]
    E --> H["Fit and magnets"]
```

| I want to change... | Where |
|---|---|
| Magnet size | `IMAN_D` and `IMAN_H` in `scripts/piezas.py` |
| Tiles, houses, towers or roads | `scripts/piezas.py` |
| The robber | `scripts/ladron.py` |
| Cameras and lights | `scripts/blender_escena.py` |
| Cards and cost tables | `extension/cartas/cartas.html` |

<details>
<summary><b>Project structure</b></summary>

<br>

```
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
scripts/                           the code that builds everything
```

</details>

## Status

- [x] 51 models with watertight meshes
- [x] Fit between pieces and magnet polarity
- [x] Test slicing in PrusaSlicer
- [ ] First real print

## License

[MIT](LICENSE). It covers the models and code in this repo, not the CATAN or Minecraft names and trademarks.

## Disclaimer

Unofficial fan project for personal use, inspired by the blocky look of Minecraft. Not affiliated with or endorsed by CATAN, Mojang or Microsoft. All names and trademarks belong to their owners.

<div align="center">
<br>

**Like it? Leave a star and share a photo of your board.**

</div>
