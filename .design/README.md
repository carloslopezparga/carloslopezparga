# .design

Sistema de diseño común de los proyectos de Carlos López Parga.

| Archivo | Contenido |
| --- | --- |
| [`DESIGN.md`](DESIGN.md) | Tokens (fondo `#0b0b0b`, tinta `#f2ede6`, ámbar `#d9a441`, Syne / Instrument Sans, radio 18px), contrastes y reglas de uso |

## Cómo usarlo

1. Copia el bloque `:root` de `DESIGN.md` en la hoja de estilos global del proyecto.
2. Carga Syne e Instrument Sans (Google Fonts o archivos propios, ambas con licencia OFL).
3. Usa los tokens, no valores sueltos: si un color o un radio no está en `DESIGN.md`,
   o se deriva de los tokens o se añade aquí primero.

`DESIGN.md` es la fuente de verdad: si cambia un token, se cambia aquí y en cada repo que
lleve una copia de esta carpeta.
