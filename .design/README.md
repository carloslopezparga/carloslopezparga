# .design

Identidad visual del perfil: la de las imágenes de este repositorio y la de las portadas de los demás.

| Archivo | Qué tiene |
| --- | --- |
| [`DESIGN.md`](DESIGN.md) | La idea, los colores y lo que significa cada uno, la letra, las reglas de imagen y los *tokens* que usa el portfolio |

## Dónde vive en el código

- **Colores, luz y cámara**: [`scripts/blender/studio.py`](../scripts/blender/studio.py). Todas las escenas salen del mismo estudio.
- **Escenas**: [`scripts/blender/scenes/`](../scripts/blender/scenes), una por máquina. Cómo se hace otra:
  [`scripts/blender/README.md`](../scripts/blender/README.md).
- **Diagramas**: [`scripts/diagrams.py`](../scripts/diagrams.py), los de los README de los proyectos, en claro y en oscuro.
- **Letra**: `scripts/fonts/` (Chakra Petch e IBM Plex Sans, SIL Open Font License).

Si cambia un color en `studio.py`, se cambia también en `DESIGN.md`: manda el código.
