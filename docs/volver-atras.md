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

## Segunda ronda, el mismo día

Antes de la segunda ronda de mejoras se guardó otra copia, con la primera ronda ya dentro, en la rama **`respaldo/2026-12-27-ronda-2`** de cada repositorio.

| Repositorio | `main` antes de la segunda ronda |
| --- | --- |
| [carloslopezparga](https://github.com/carloslopezparga/carloslopezparga/tree/respaldo/2026-12-27-ronda-2) | `e06e9fe` |
| [coolevolve](https://github.com/carloslopezparga/coolevolve/tree/respaldo/2026-12-27-ronda-2) | `84de462` |
| [handover-demo](https://github.com/carloslopezparga/handover-demo/tree/respaldo/2026-12-27-ronda-2) | `c1baaf7` |
| [job-hunt-copilot](https://github.com/carloslopezparga/job-hunt-copilot/tree/respaldo/2026-12-27-ronda-2) | `8026b29` |
| [motionforge](https://github.com/carloslopezparga/motionforge/tree/respaldo/2026-12-27-ronda-2) | `3088050` |
| [oleacarb-project](https://github.com/carloslopezparga/oleacarb-project/tree/respaldo/2026-12-27-ronda-2) | `7ae92c3` |
| [quant-vol-stack](https://github.com/carloslopezparga/quant-vol-stack/tree/respaldo/2026-12-27-ronda-2) | `0240d5b` |

## Tercera ronda, el mismo día

Copia de antes de la tercera ronda, en la rama **`respaldo/2026-12-27-ronda-3`** de cada repositorio: carloslopezparga `d9e553b`, coolevolve `3a582f9`, handover-demo `cfbd393`, job-hunt-copilot `e9afb2d`, motionforge `9938ef0`, oleacarb-project `73f622f` y quant-vol-stack `05d9a1c`.

> En handover-demo, esa copia y las anteriores llevan una versión de Next.js con fallos de seguridad conocidos. Si vuelves a ella, actualiza después `next` a 16.4.6 o posterior.

## Cuarta ronda, el mismo día

Copia de antes de la cuarta ronda, en la rama **`respaldo/2026-12-27-ronda-4`** de cada repositorio: carloslopezparga `52210a6`, coolevolve `76171db`, handover-demo `1d67d49`, job-hunt-copilot `c0e5bfe`, motionforge `b726084`, oleacarb-project `5e1148a` y quant-vol-stack `a839aaa`.

## Quinta ronda, 28-12-2026

Copia de antes de la quinta ronda, en la rama **`respaldo/2026-12-28-ronda-5`** de cada repositorio: carloslopezparga `4bde0a8`, coolevolve `76171db`, handover-demo `1d67d49`, job-hunt-copilot `50a58d2`, motionforge `35fa525`, oleacarb-project `2b630e2` y quant-vol-stack `d4c4af8`.

## Antes de la sección «At PropHero», 28-12-2026

Copia del perfil justo antes de añadirla, en la rama **`respaldo/2026-12-28-antes-de-prophero`** de este repositorio: `dc5c9c6`. Los demás no cambian.

## Deshacer un cambio, desde la web

Abre la PR ya fusionada y pulsa **Revert**, abajo. GitHub prepara otra PR que deja el repositorio como estaba antes de esa; fusiónala.

## Volver del todo a la versión guardada

Con la terminal, dentro del repositorio:

```bash
git fetch origin && git switch main && git pull && git restore --source=origin/respaldo/2026-12-27 --staged --worktree . && git commit -m "Vuelve a la versión del 27-12-2026" && git push
```

Para volver solo al principio de una ronda posterior, cambia el nombre de la rama por `respaldo/2026-12-27-ronda-2`, `respaldo/2026-12-27-ronda-3`, `respaldo/2026-12-27-ronda-4`, `respaldo/2026-12-28-ronda-5` o, solo en este repositorio, `respaldo/2026-12-28-antes-de-prophero`.

No borra nada del historial: añade un commit con el contenido de antes, así que también se puede deshacer.

Las ramas `respaldo/…` no se tocan ni se borran.
