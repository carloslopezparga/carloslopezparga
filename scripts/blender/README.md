# How the machines are made

Each picture on the profile is a small 3D scene written in Python: no modelling by hand, no downloaded assets. Blender's Cycles path-traces it, GitHub Actions does the rendering, and the result is a loop that weighs less than most photos.

| Piece | What it does |
| --- | --- |
| [`studio.py`](studio.py) | The photo studio: one palette, one light rig, one lens, and the parts everything is built from (boxes, gears, tubes, lettering). It also frames the shot by itself. |
| [`scenes/`](scenes) | One file per machine. `build(studio)` sets it up and returns `pose(t)`, which places everything at moment `t` of the loop, from 0 to 1. |
| [`render.py`](render.py) | Renders a scene as transparent PNG frames. |
| [`pack.py`](pack.py) | Turns the frames into an animated AVIF and a still WebP, for GitHub's dark and light themes. |
| [`render-3d.yml`](../../.github/workflows/render-3d.yml) | Does all of it on GitHub Actions, in 16 slices per scene. |
| [`web.py`](web.py) | Exports a machine to be played live in a page: its geometry in a GLB, its motion in a JSON. |
| [`solid.py`](solid.py) | Exports a machine as a solid that GitHub can open and turn. |

## The rules

1. **Orange goes in, cyan comes out.** The two accents of the brand always mean the same thing.
2. **Every loop closes.** `pose(1)` is `pose(0)`. Things that travel advance a whole number of places; things that turn, a whole number of teeth.
3. **The camera does not move, the machine does.** What stands still weighs nothing in the file.
4. **No text inside the picture,** except the name. Words are Markdown, so they can be read on a phone, searched and translated.
5. **If it draws data, the data is real.** The sheets of `slices.py` are the fitted densities of [quant-vol-stack](https://github.com/carloslopezparga/quant-vol-stack), with the parameters of its `models/model.json`.

## Scenes

| Scene | Shows | Used in |
| --- | --- | --- |
| `line` | Loose pieces in, equal pieces out, an arm that stacks them | This profile |
| `racks` | The air loop of a data hall and a page of controller code | [coolevolve](https://github.com/carloslopezparga/coolevolve) |
| `sorter` | Job postings through a scanning ring | [job-hunt-copilot](https://github.com/carloslopezparga/job-hunt-copilot) |
| `slices` | Twelve Student-t densities, from 3 to 14 minutes | [quant-vol-stack](https://github.com/carloslopezparga/quant-vol-stack) |
| `forge` | One object, a web page and a phone on the same timeline | [motionforge](https://github.com/carloslopezparga/motionforge) |
| `kiln` | Olive pits, a rotary kiln, carbon and a battery | [oleacarb-project](https://github.com/carloslopezparga/oleacarb-project) |
| `network` | A forward pass through 4, 5, 5 and 3 beads | [portfolio](https://github.com/carloslopezparga/portfolio) |
| `record` | A property record that opens a barrier when it is complete | [handover-demo](https://github.com/carloslopezparga/handover-demo) |
| `sheets` | A spreadsheet per team in, one page out, and a person for the row that does not add up | [At PropHero](https://github.com/carloslopezparga#at-prophero), on this profile |
| `forward`, `campus` | Two alternative covers for the profile | `assets/alternativas/` |

## Render one

On GitHub, with no installation: **Actions → Render 3D → Run workflow**, write the names of the scenes and choose the branch. The new files arrive as a commit on that branch.

On your computer (Python 3.13):

```bash
pip install -r scripts/blender/requirements.txt
python scripts/blender/render.py line --preview       # three quick frames in out/
python scripts/blender/render.py line --theme both    # the whole loop: slow without a farm
python scripts/blender/pack.py line --frames out --dest assets/taller
```

`pack.py` reduces the projects to 960 px, twice the size they are shown at, and leaves the hero at 1600. For the banner of a
repository, which fills the page, ask for the full size: `--width 1600 --quality 74`.

## The same machines, live

Six of them can be opened in [the workshop](https://motionforge-gamma.vercel.app/workshop): turned around, stopped, dragged through time and clicked part by part. No render there: the browser draws them.

```bash
python scripts/blender/web.py racks sorter slices forge kiln sheets --dest out/web
```

`web.py` poses the scene at every frame of its loop and writes down what changes. Whatever stays still is joined into one mesh per material, and it carries its own shade: how dark each corner is gets worked out here, once, so that a phone does not have to. The page that plays them is in [MotionForge](https://github.com/carloslopezparga/motionforge), and [its guide](https://github.com/carloslopezparga/motionforge/blob/main/docs/workshop.md) tells the rest.

## Turn one here

GitHub has a viewer for solids, so there is no need to leave: open a file and drag it. A solid has one colour and stands still, at the moment of the still picture.

[`line`](../../assets/solids/line.stl) · [`sheets`](../../assets/solids/sheets.stl) · [`racks`](../../assets/solids/racks.stl) · [`sorter`](../../assets/solids/sorter.stl) · [`slices`](../../assets/solids/slices.stl) · [`forge`](../../assets/solids/forge.stl) · [`kiln`](../../assets/solids/kiln.stl) · [`network`](../../assets/solids/network.stl) · [`record`](../../assets/solids/record.stl)

```bash
python scripts/blender/solid.py line
```

## Tests

Three tests look after the result: `scripts/check_readme.py` (weight, alternative text, that every loop moves and is opaque),
`scripts/safari/test.py` (that the loops move in the Safari of an iPhone and of a Mac) and `scripts/safari_live.py` (the same for the workshop and the other live sites).

A frame of 1600 × 800 px at 24 samples takes around half a minute on four cores.
