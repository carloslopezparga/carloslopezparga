# Cómo volver a la versión anterior

Antes de los cambios del 27 de diciembre de 2026 se guardó la versión que había en `main` en la rama **`respaldo/2026-12-27`** de cada repositorio.

| Repositorio | `main` antes de los cambios |
| --- | --- |
| [carloslopezparga](https://github.com/carloslopezparga/carloslopezparga/tree/respaldo/2026-12-27) | `51778cf` |
| [coolevolve](https://github.com/carloslopezparga/coolevolve/tree/respaldo/2026-12-27) | `53c80d0` |
| [handover-demo](https://github.com/carloslopezparga/handover-demo/tree/respaldo/2026-12-27) | `34f459d` |
| [job-hunt-copilot](https://github.com/carloslopezparga/job-hunt-copilot/tree/respaldo/2026-12-27) | `63280ee` |
| [motionforge](https://github.com/carloslopezparga/motionforge/tree/respaldo/2026-12-27) | `a14ff94` |
| [oleacarb-project](https://github.com/carloslopezparga/oleacarb-project/tree/respaldo/2026-12-27) | `6957a4c` |
| [quant-vol-stack](https://github.com/carloslopezparga/quant-vol-stack/tree/respaldo/2026-12-27) | `7b36e9a` |

## Deshacer un cambio, desde la web

Abre la PR ya fusionada y pulsa **Revert**, abajo. GitHub prepara otra PR que deja el repositorio como estaba antes de esa; fusiónala.

## Volver del todo a la versión guardada

Con la terminal, dentro del repositorio:

```bash
git fetch origin && git switch main && git pull && git restore --source=origin/respaldo/2026-12-27 --staged --worktree . && git commit -m "Vuelve a la versión del 27-12-2026" && git push
```

No borra nada del historial: añade un commit con el contenido de antes, así que también se puede deshacer.

Las ramas `respaldo/2026-12-27` no se tocan ni se borran.
