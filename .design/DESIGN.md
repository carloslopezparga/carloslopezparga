# Sistema de diseño del perfil

Identidad visual real del perfil de GitHub de Carlos López Parga, tal como está en los assets
publicados (`assets/3d/*.webp`, `assets/section-*.svg`) y en el código que los genera
(`scripts/svgkit.py`, `scripts/motion.py`, `scripts/cards/footer.py`). Si este documento y el
código no coinciden, manda el código: se corrige aquí.

Estética de instrumento de laboratorio: fondo azul noche casi negro, escenas 3D, etiquetas
monoespaciadas tipo «fig. 01», un acento cian (señal) y uno naranja (calor). Cada pieza existe en
versión oscura y clara.

## Color

### Tema oscuro (el de referencia)

| Token | Valor | Uso | Fuente |
| --- | --- | --- | --- |
| `bg` | `#070B12` | Fondo de tarjeta y de la escena 3D; color de los velos (scrims) | `svgkit.BG`, `motion.DARK.bg` |
| `panel` | `#070B12` | Mitad de texto de las tarjetas de proyecto | `motion.DARK.panel` |
| `line` | `#1B2735` | Bordes de 1px, filetes bajo las cabeceras, contorno de chips | `svgkit.LINE` |
| `ink` | `#E8EEF4` | Titulares y texto principal | `svgkit.INK` |
| `ink2` | `#A7B4C2` | Texto secundario, etiquetas de cabecera, chips | `svgkit.INK2` |
| `dim` | `#7F8E9E` | Notas, leyendas, texto terciario | `svgkit.DIM` |
| `cyan` | `#3FD0E0` | Acento dominante (señal): botón de contacto, «now», línea de comandos del hero | `svgkit.CYAN` |
| `orange` | `#FF6A2B` | Acento secundario (calor): cuadrados marcadores, cabeceras de sección, «building now», fase | `svgkit.ORANGE` |
| `on-cyan` | `#070B12` / `#08343A` | Texto sobre el botón cian (principal / secundario) | `motion.DARK.on_button*` |

Definidos en `svgkit.py` y sin uso en las tarjetas actuales: `PANEL #0C131D`, `GRID #122030`
(rejilla de puntos), `CYAN_D #164B55`, `ORANGE_D #5A2614`.

### Tema claro

| Token | Valor | Fuente |
| --- | --- | --- |
| `bg` | `#F6F8FA` | `motion.LIGHT.bg` |
| `panel` | `#FFFFFF` | `motion.LIGHT.panel` |
| `line` | `#D0D7DE` | `motion.LIGHT.line` |
| `ink` | `#1F2328` | `motion.LIGHT.ink` |
| `ink2` | `#424A53` | `motion.LIGHT.ink2` |
| `dim` | `#6E7781` | `motion.LIGHT.dim` |
| `cyan` | `#0E97A6` | `motion.LIGHT.cyan` |
| `orange` | `#E4521B` | `motion.LIGHT.orange` |
| `on-cyan` | `#FFFFFF` / `#DDF6F8` | `motion.LIGHT.on_button*` |

### Acento por proyecto

Cada tarjeta de proyecto lleva su propio color en el cuadrado de la cabecera y en el filete de
112px bajo la imagen (`motion.DARK.accents` / `motion.LIGHT.accents`):

| Proyecto | Oscuro | Claro |
| --- | --- | --- |
| Job Hunt Copilot | `#A08CFF` | `#7A5CF0` |
| Quant Vol Stack | `#3FB950` | `#1F883D` |
| Oleacarb | `#B7CF54` | `#6E8A1F` |
| Portfolio | `#4F8BFF` | `#2F6FE0` |
| Cool Evolve | `#69C9FF` | `#1F86C7` |
| Motion Forge | `#FF5FA2` | `#D63384` |

### Cabeceras de sección

`assets/section-*.svg` son transparentes y se apoyan sobre el fondo de la página de GitHub
(`#0D1117` en oscuro, `#FFFFFF` en claro), con sus propios valores (`cards/footer.py`, `heading`):

| | Oscuro | Claro |
| --- | --- | --- |
| Texto | `#E8EEF4` | `#0D1117` |
| Número de sección | `#8B98A6` | `#57606A` |
| Filete | `#2A3A4C` | `#D0D7DE` |
| Cuadrado | `#FF6A2B` | `#FF6A2B` |

Comprobado en los assets: los SVG de cabecera contienen exactamente esos valores, y en los WebP
fijos el panel de texto mide `#070B13` (oscuro, compresión con pérdida) y `#FFFFFF` (claro), el
cuadrado naranja `#FF6A2B`/`#E4521B` y el botón `#3FD0E0`/`#0E97A6`.

## Tipografía

Archivos en `scripts/fonts/` (subconjunto latino, WOFF2), ambas familias con licencia SIL Open
Font License (`OFL-ChakraPetch.txt`, `OFL-IBMPlex.txt`) y disponibles en Google Fonts.

| Clave en `svgkit.FONTS` | Familia y peso | Uso |
| --- | --- | --- |
| `display` | Chakra Petch 700 | Nombre del hero (88), títulos de tarjeta (74, 60, 38) |
| `display6` | Chakra Petch 600 | Cabeceras de sección (32, MAYÚSCULAS, interletrado +1.5), títulos de «Right now» (38), pie (40) |
| `sans` | IBM Plex Sans 400 | Texto corrido (18–20), interlineado 1.42–1.45 |
| `sans5` | IBM Plex Sans 500 | Entradillas (22–27) |
| `sans6` | IBM Plex Sans 600 | Etiqueta del botón (22) |
| `mono` | IBM Plex Mono 400 | Chips, notas, leyendas (13–15) |
| `mono5` | IBM Plex Mono 500 | Etiquetas de cabecera tipo «fig. 01», «building now» (14–16) |

Tamaños en px sobre el lienzo de diseño (1200 de ancho para tarjetas anchas, 600 para medias).

## Forma y composición

- **Lienzo.** Tarjetas anchas de 1200px (exportadas a 1600) y medias de 600px (exportadas a 800);
  el README las muestra a `width="100%"` y `width="400"`.
- **Radio.** 14px en tarjetas anchas, 12px en medias, 8px en el botón, 3px en los chips.
- **Borde y filetes** de 1px en `line`, sin sombras.
- **Cabecera de tarjeta.** Cuadrado de 8–10px en el acento, etiqueta en mono, nota alineada a la
  derecha en `dim` y filete a todo el ancho debajo.
- **Chips.** Alto 28–30px, relleno `panel`, contorno `line`, texto mono 14px en `ink2`.
- **Velos.** Degradado de `bg` sobre la escena 3D (0.8–0.86 de opacidad) bajo cualquier texto.

## Contraste (WCAG 2.x)

| Par | Ratio |
| --- | --- |
| Oscuro: `ink` / `ink2` / `dim` sobre `bg` | 16.9 / 9.3 / 5.9 : 1 |
| Oscuro: `cyan` / `orange` sobre `bg` | 10.6 / 6.9 : 1 |
| Oscuro: texto del botón sobre `cyan` | 10.6 : 1 (`#070B12`), 7.2 : 1 (`#08343A`) |
| Claro: `ink` / `ink2` sobre `bg` | 14.8 / 8.4 : 1 |
| Claro: `dim` sobre `bg` / `panel` | 4.3 / 4.55 : 1 |
| Claro: `cyan` / `orange` sobre `bg` | 3.3 / 3.6 : 1 |
| Claro: texto del botón sobre `cyan` | 3.5 : 1 (`#FFFFFF`), 3.1 : 1 (`#DDF6F8`) |

En el tema claro, cian y naranja solo superan 3:1: valen para marcas, filetes y texto grande, no
para texto pequeño. La segunda línea del botón claro (`#DDF6F8`, mono 14px) queda por debajo de
4.5:1; se corrige al volver a renderizar el pie.

## Movimiento y entrega

- Cada tarjeta es un bucle 3D renderizado aparte (Motion Forge, privado) y compuesto por
  `scripts/motion.py`: WebP animado a 20 fps (Oleacarb a 15 fps), bucles de 4 a 10 s, más un
  fotograma fijo `-still`.
- El README sirve cada pieza con `<picture>`: `prefers-color-scheme` elige oscuro o claro y
  `prefers-reduced-motion` el fotograma fijo.
- GitHub muestra las imágenes como `<img>`, donde no cargan fuentes web: el texto se convierte a
  contornos con HarfBuzz (`svgkit.py`) antes de rasterizarlo.

## CSS para páginas web

```css
:root {
  --bg: #070B12;
  --panel: #070B12;
  --line: #1B2735;
  --ink: #E8EEF4;
  --ink-2: #A7B4C2;
  --dim: #7F8E9E;
  --cyan: #3FD0E0;
  --orange: #FF6A2B;
  --on-cyan: #070B12;

  --font-display: "Chakra Petch", system-ui, sans-serif;   /* 600–700 */
  --font-body: "IBM Plex Sans", system-ui, sans-serif;      /* 400–600 */
  --font-mono: "IBM Plex Mono", ui-monospace, monospace;    /* 400–500 */

  --radius-lg: 14px;
  --radius-md: 12px;
  --radius-button: 8px;
  --radius-chip: 3px;
}

@media (prefers-color-scheme: light) {
  :root {
    --bg: #F6F8FA;
    --panel: #FFFFFF;
    --line: #D0D7DE;
    --ink: #1F2328;
    --ink-2: #424A53;
    --dim: #6E7781;
    --cyan: #0E97A6;
    --orange: #E4521B;
    --on-cyan: #FFFFFF;
  }
}
```

## Historial

- 2026-12-15: sustituye la versión anterior del mismo día (fondo `#0b0b0b`, ámbar `#d9a441`,
  Syne / Instrument Sans, radio 18px), que no correspondía a ningún asset del perfil. Si algún
  repo copió esa versión de `.design/`, debe actualizarse con esta.
