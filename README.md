<div align="center">

<img src="renders/banner.png" alt="Catan Voxel" width="100%">

# Catan Voxel

**Un tablero completo de Catan hecho de bloques, para imprimir en 3D y unir con imanes.**<br>
Pensado para impresoras de un solo color. Sin soportes.

![Piezas](https://img.shields.io/badge/piezas-152-f9b62a?style=for-the-badge)
![Jugadores](https://img.shields.io/badge/jugadores-4-2f9e44?style=for-the-badge)
![Soportes](https://img.shields.io/badge/soportes-0-e8590c?style=for-the-badge)
![PLA](https://img.shields.io/badge/PLA-1_kg-1c7ed6?style=for-the-badge)

![Blender](https://img.shields.io/badge/Blender-5.3-E87D0D?style=flat-square&logo=blender&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white)
![Estado](https://img.shields.io/badge/estado-revisado_en_digital-868e96?style=flat-square)

[**Imprimir**](#imprime-en-3-pasos) •
[**Piezas**](#qué-incluye) •
[**Colores**](#dos-formas-de-imprimirlo) •
[**Imanes**](#imanes) •
[**Ladrón**](#ladrón) •
[**Modificar**](#hazlo-tuyo)

<img src="renders/giro.gif" alt="Tablero girando" width="640">

</div>

## Lo mejor

- **Se une con imanes:** cada loseta lleva imanes y cualquier lado se une con cualquier otro.
- **Un solo color basta:** se ve bien con un color por pieza, y mejor si cambias el rollo a cierta altura.
- **Cero soportes:** todos los modelos están pensados para salir directo de la cama.
- **Piezas con detalle:** casas con chimenea, torres, molinos, montañas con mina, barcos y una ballena.
- **Ladrón con hacha:** brazo en alto y listo para arruinarle el turno a alguien.
- **Todo es código:** cambia una medida, corre un comando y tienes los STL nuevos.

## Galería

<img src="renders/5_detalle.png" alt="Tablero de cerca" width="100%">

| Casa, torre, caminos y ladrón | Puertos con ícono en relieve |
|:---:|:---:|
| <img src="renders/3_casa_torre_ladron.png" alt="Casa, torre, caminos y ladrón"> | <img src="renders/6_puertos.png" alt="Puertos"> |

<sub>Las imágenes son renders hechos en Blender con los mismos modelos que se imprimen.</sub>

## Imprime en 3 pasos

1. **Descarga** [`catan_voxel_impresion.zip`](catan_voxel_impresion.zip) y descomprímelo.
2. **Abre** los `.stl` en tu laminador (Cura, PrusaSlicer, Bambu Studio u otro).
3. **Imprime** con estos ajustes:

| Boquilla | Capa | Relleno | Perímetros | Soportes | Borde (brim) |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 0.4 mm | 0.2 mm | 12 % | 2 | No | 3 mm, solo en `ciudad` y `ladron` |

> [!TIP]
> Empieza con `ladron.stl` y una `mar.stl`. Así compruebas que las uniones y los imanes entren bien antes de imprimir todo.

## Qué incluye

| Grupo | Piezas | Cantidad |
|---|---|:---:|
| Terreno | bosque 4, pradera 4, campo 4, montaña 3, colinas 3, desierto 1 | **19** |
| Mar | mar 6, mar con ballena 3 | **9** |
| Puertos | cuatro de 3:1 y uno de 2:1 por recurso | **9** |
| Fichas | 2 y 12 una vez, las demás dos veces | **18** |
| Caminos | 15 por jugador | **60** |
| Poblados | 5 por jugador | **20** |
| Ciudades | 4 por jugador | **16** |
| Ladrón | 4 partes para pegar | **1** |

<img src="renders/7_terrenos.png" alt="Los 6 terrenos: bosque, pradera, campo, montaña, colinas y desierto" width="100%">

**Total:** 152 piezas, unas 74 horas y 1 kg de PLA, según el laminador. Del juego original usas las cartas, los dados y las reglas.

Tiempo, peso y altura de cambio de color de cada pieza: [**LEEME.md**](LEEME.md)

## Dos formas de imprimirlo

| Con cambio de filamento | Un color por pieza |
|:---:|:---:|
| <img src="renders/1_tablero_con_cambios_de_filamento.png" alt="Con cambio de filamento"> | <img src="renders/2_tablero_un_color_por_pieza.png" alt="Un color por pieza"> |
| Pones una pausa a cierta altura y cambias el rollo | Mandas a imprimir y ya |

## Imanes

<img src="renders/8_imanes.png" alt="Losetas con sus imanes y las marcas + y - de abajo" width="100%">

- Discos de neodimio de **5 x 2 mm**, 2 por lado de cada loseta.
- Necesitas **360**, o 444 si también llenas los lados que dan hacia afuera.
- Las marcas **+** y **-** de abajo te dicen qué cara va hacia afuera.

> [!WARNING]
> Los imanes son peligrosos si se tragan. Mantenlos lejos de niños pequeños.

<details>
<summary><b>Cómo pegarlos sin equivocarte</b></summary>

<br>

1. Marca con plumón una cara de cada imán, siempre la misma.
2. Junto al **+**, la cara marcada mira hacia afuera. Junto al **-**, mira hacia adentro.
3. Fija cada imán con una gota de cianoacrilato.
4. Prueba la loseta contra una ya terminada antes de que seque.

</details>

## Ladrón

<img src="renders/4_ladron.png" alt="Ladrón con el brazo levantado y el hacha" width="100%">

`ladron.stl` trae las 4 partes acostadas en la misma cama. Con una gota de pegamento en cada unión:

1. La cabeza entra en la espiga del cuello.
2. El mango del hacha entra en la mano. Es cuadrado, así que puedes girar el filo.
3. Los pies entran en la base.

## Hazlo tuyo

Necesitas **Python 3.13**. No hace falta instalar Blender: `bpy` ya lo trae.

```bash
pip install bpy numpy scipy manifold3d
```

```bash
python scripts/generar.py --export
```

Eso crea los 28 STL en `stl/` y revisa cada malla. Luego comprueba el encaje y saca tu propia foto:

```bash
python scripts/verificar.py
```

```bash
python scripts/blender_escena.py tablero tablero.png 2000 1300 30
```

```mermaid
flowchart LR
    A["piezas.py + ladron.py"] --> B["generar.py"]
    B --> C["stl/"]
    B --> D["blender_escena.py"]
    A --> E["verificar.py"]
    C --> F["Laminador"]
    D --> G["Renders y .blend"]
    E --> H["Encaje e imanes"]
```

| Quiero cambiar... | Archivo |
|---|---|
| La medida de los imanes | `IMAN_D` e `IMAN_H` en `scripts/piezas.py` |
| Losetas, casa, torre o caminos | `scripts/piezas.py` |
| El ladrón | `scripts/ladron.py` |
| Cámaras y luces | `scripts/blender_escena.py` |

<details>
<summary><b>Estructura del proyecto</b></summary>

<br>

```
catan_voxel_impresion.zip   todos los STL y la guía de impresión
catan_voxel.blend           tablero y piezas para ver o editar en Blender
LEEME.md                    guía de impresión detallada
stl/                        un archivo por modelo
renders/                    imágenes de este README
scripts/                    código que genera todo
```

</details>

## Estado

- [x] 28 modelos con malla cerrada
- [x] Encaje entre piezas y polaridad de los imanes
- [x] Laminado de prueba en PrusaSlicer
- [ ] Primera impresión real

## Aviso

Proyecto de fan, no oficial y para uso personal, inspirado en el estilo de bloques de Minecraft. No está afiliado ni respaldado por CATAN, Mojang ni Microsoft. Sus nombres y marcas pertenecen a sus dueños.

<div align="center">
<br>

**¿Te gustó? Déjale una estrella y comparte una foto de tu tablero.**

</div>
