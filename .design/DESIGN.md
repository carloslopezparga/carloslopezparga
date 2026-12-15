# Sistema de diseño común

Referencia visual compartida para las páginas, demos y tarjetas de Carlos López Parga.
Es oscura por defecto, con una tinta cálida y un solo acento ámbar.

## Tokens base

| Token | Valor | Uso |
| --- | --- | --- |
| `--bg` | `#0b0b0b` | Fondo de página y de tarjeta |
| `--ink` | `#f2ede6` | Texto principal, iconos, trazos |
| `--amber` | `#d9a441` | Acento: enlaces, foco, botón principal, un dato destacado |
| `--font-display` | Syne | Titulares y cifras grandes |
| `--font-body` | Instrument Sans | Texto corrido, interfaz, etiquetas |
| `--radius` | `18px` | Tarjetas, paneles, imágenes y botones |

```css
:root {
  --bg: #0b0b0b;
  --ink: #f2ede6;
  --amber: #d9a441;

  /* derivados: mezclas de la tinta sobre el fondo, no colores nuevos */
  --ink-muted: color-mix(in srgb, var(--ink) 68%, var(--bg)); /* ≈ #a8a5a0 */
  --line: color-mix(in srgb, var(--ink) 14%, var(--bg));      /* ≈ #2b2b2a */

  --font-display: "Syne", system-ui, sans-serif;
  --font-body: "Instrument Sans", system-ui, sans-serif;

  --radius: 18px;
}
```

## Contraste (WCAG 2.x)

Calculado con la luminancia relativa de cada par:

| Par | Ratio | Uso permitido |
| --- | --- | --- |
| `--ink` sobre `--bg` | 16.9 : 1 | Cualquier texto |
| `--amber` sobre `--bg` | 8.75 : 1 | Enlaces, etiquetas, cifras, texto corto |
| `--bg` sobre `--amber` | 8.75 : 1 | Texto del botón principal |
| `--ink-muted` sobre `--bg` | ≈ 8.0 : 1 | Texto secundario |
| `--ink` sobre `--amber` | 1.93 : 1 | **No usar** para texto |

## Reglas

- **Un acento.** El ámbar marca una cosa por vista: la acción principal, el enlace o el dato
  que importa. No se usa como fondo de secciones ni en párrafos largos.
- **Texto sobre ámbar en `--bg`**, nunca en `--ink`.
- **Tipografía.** Syne solo en titulares (peso 600–800, interletrado ligeramente negativo en
  tamaños grandes). Instrument Sans para todo lo demás (400 el texto, 500–600 la interfaz).
  Ambas tienen licencia SIL Open Font License y están en Google Fonts.
- **Radio único de 18px** en tarjetas, paneles, imágenes y botones. Un elemento anidado dentro
  de otro con relleno usa `18px − relleno` (mínimo 6px) para que las esquinas sean concéntricas.
- **Líneas finas** con `--line` (1px) en lugar de sombras para separar superficies.
- **Movimiento** con `prefers-reduced-motion` respetado: sin animación, un fotograma fijo.

## En imágenes que se sirven como `<img>`

GitHub muestra las imágenes del README como `<img>`, donde no cargan fuentes web. En SVG, el
texto se convierte a contornos antes de publicarlo (como hace `scripts/svgkit.py` en este repo);
en WebP o PNG la tipografía va ya rasterizada.

## Estado en este repo

Las tarjetas 3D (`assets/3d/*.webp`) y las cabeceras de sección (`assets/section-*.svg`) de este
perfil son anteriores a este sistema: usan la paleta de `scripts/svgkit.py` (fondo `#070B12`,
cian `#3FD0E0`, naranja `#FF6A2B`) con Chakra Petch e IBM Plex. No se han vuelto a renderizar.
Cuando se regeneren, deben pasar a los tokens de este documento.
