# Sistema de diseño del perfil

Identidad visual de Carlos López Parga en GitHub: la del perfil y la de las portadas de sus repositorios.
Los valores son los del código que genera las imágenes ([`scripts/blender/studio.py`](../scripts/blender/studio.py)).
Si este documento y el código no coinciden, manda el código: se corrige aquí.

**La idea:** máquinas en miniatura, fotografiadas en el mismo estudio. Cada proyecto es una máquina que hace delante de ti
lo que hace el proyecto. Lo naranja es lo que entra; lo cian, lo que sale.

## Color

### Acentos y materiales (los mismos en los dos temas)

| Nombre | Valor | Qué significa o dónde va |
| --- | --- | --- |
| `orange` | `#FF6A2B` | Lo que entra: trabajo manual, calor, sin resolver. También el punto final del nombre |
| `cyan` | `#3FD0E0` | Lo que sale: ordenado, frío, resuelto. Pantallas y luces de estado |
| `bone` | `#E9E6DF` | Cuerpo de las máquinas |
| `slate` / `graphite` | `#4A5766` / `#222C38` | Piezas secundarias y pantallas |
| `stone` | `#9AA5B1` | Piezas neutras |
| `steel` / `brass` | `#C9D1DA` / `#E0A15A` | Metales |

No hay un color por proyecto: el significado del color es siempre el mismo.

### Lo que cambia con el tema

| Pieza | Oscuro | Claro |
| --- | --- | --- |
| Base (`slab`) | `#18222E` | `#E8ECF1` |
| Letras (`letters`) | `#F4F6F8` | `#1B2430` |

Las escenas se renderizan sin fondo y se colocan sobre el color de página de GitHub en cada tema: `#0D1117` en oscuro y
`#FFFFFF` en claro. Así la sombra cae sobre la página, sin marco ni caja. No van transparentes porque Safari y el iPhone
no leen la transparencia de un AVIF animado: saldría una caja negra (comprobado en macOS el 27-12-2026). En el tema
atenuado de GitHub se nota un rectángulo algo más oscuro.

### Tokens de la marca para interfaces

Los usa el portfolio, que sale de esta identidad.

**Oscuro**

| Token | Valor | Uso |
| --- | --- | --- |
| `bg` | `#070B12` | Fondo |
| `panel` | `#070B12` | Paneles |
| `line` | `#1B2735` | Bordes y filetes de 1 px |
| `ink` | `#E8EEF4` | Titulares y texto principal |
| `ink2` | `#A7B4C2` | Texto secundario |
| `dim` | `#7F8E9E` | Notas, leyendas, texto terciario |
| `cyan` | `#3FD0E0` | Acento dominante (señal) |
| `orange` | `#FF6A2B` | Acento secundario (calor) |
| `on-cyan` | `#070B12` / `#08343A` | Texto sobre el botón cian (principal / secundario) |

**Claro**

| Token | Valor |
| --- | --- |
| `bg` | `#F6F8FA` |
| `panel` | `#FFFFFF` |
| `line` | `#D0D7DE` |
| `ink` | `#1F2328` |
| `ink2` | `#424A53` |
| `dim` | `#6E7781` |
| `cyan` | `#0E97A6` |
| `orange` | `#E4521B` |
| `on-cyan` | `#FFFFFF` / `#DDF6F8` |

## Tipografía

| Familia y peso | Dónde |
| --- | --- |
| Chakra Petch 700 | El nombre en 3D de la portada y los títulos de las vistas previas sociales |
| IBM Plex Sans 500 | El texto de las vistas previas sociales |

Archivos en `scripts/fonts/` (WOFF2, subconjunto latino), con licencia SIL Open Font License. En el README, el texto es
Markdown y usa la letra de GitHub: se lee en el móvil, se busca y se traduce.

## Reglas de imagen

- **Una cámara, una luz.** Teleobjetivo, vista desde arriba (15–27°), luz grande y cálida a la izquierda, borde frío por
  detrás. La cámara no se mueve: se mueve la máquina.
- **Bucle exacto.** El último fotograma lleva al primero.
- **Sin texto dentro de la imagen,** salvo el nombre.
- **Si se dibujan datos, son reales.** Si es una ilustración, el texto de al lado lo dice.
- **Movimiento reducido:** `<picture>` sirve el fotograma fijo con `prefers-reduced-motion`.
- **Peso:** AVIF animado de 1600 px, menos de medio mega por escena. El fotograma fijo, en WebP, hace de respaldo.
- **Texto alternativo:** cuenta lo que pasa en la escena, no solo el nombre del proyecto.

## Historial

- 2026-12-27: escenas 3D nuevas con trazado de rayos (Blender) y texto en Markdown. Sustituyen a las tarjetas hechas con
  MotionForge, que llevaban el texto dentro de la imagen. La versión anterior está en la rama `respaldo/2026-12-27`.
- 2026-12-15: primera versión de este documento con la identidad real del perfil.
