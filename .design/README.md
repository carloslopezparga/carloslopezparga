# .design

Sistema de diseño del perfil de GitHub de Carlos López Parga, extraído de sus assets y de
`scripts/`.

| Archivo | Contenido |
| --- | --- |
| [`DESIGN.md`](DESIGN.md) | Tokens oscuro y claro (fondo `#070B12`, naranja `#FF6A2B`, cian `#3FD0E0`), acentos por proyecto, Chakra Petch / IBM Plex Sans / IBM Plex Mono, radios 14/12/8/3px, contrastes y entrega |

## Cómo usarlo

1. Copia el bloque CSS de `DESIGN.md` en la hoja de estilos global del proyecto.
2. Carga Chakra Petch, IBM Plex Sans e IBM Plex Mono (Google Fonts o los WOFF2 de
   `scripts/fonts/`, todas con licencia OFL).
3. Usa los tokens, no valores sueltos: si un color o un radio no está en `DESIGN.md`,
   o se deriva de los tokens o se añade aquí primero.

La fuente de verdad son `scripts/svgkit.py` y `scripts/motion.py`: si cambia un color allí, se
cambia en `DESIGN.md` y en cada repo que lleve una copia de esta carpeta.
