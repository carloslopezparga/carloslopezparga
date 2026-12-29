# How the machines are made

Each picture on the profile is a small 3D scene written in Python: no modelling by hand, no downloaded assets. Blender's Cycles path-traces it, GitHub Actions does the rendering, and the result is a loop that weighs less than most photos.

<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="../../assets/taller/stages-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="../../assets/taller/stages-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="../../assets/taller/stages-dark.avif">
  <source type="image/avif" srcset="../../assets/taller/stages-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/taller/stages-dark.webp">
  <img src="../../assets/taller/stages-light.webp" width="100%" alt="The machine of the profile at work, parted by two slanted lines that sway from side to side. On the left it is only a mesh of lines, in the middle grey plaster with light and shadow, and on the right it has its colours: orange pieces go in and cyan ones come out.">
</picture>

One machine in its three states. **The mesh** is what the Python writes: boxes, tubes, gears, letters and where each one is at every moment. **Plaster** is that same mesh under the lights of the studio, to judge the shapes before the colours. **Finished**, it has its materials.

| Piece | What it does |
| --- | --- |
| [studio.py](studio.py) | The photo studio: one palette, one light rig, one lens, and the parts everything is built from (boxes, gears, tubes, lettering). It also frames the shot by itself. |
| [scenes/](scenes) | One file per machine. `build(studio)` sets it up and returns `pose(t)`, which places everything at moment `t` of the loop, from 0 to 1. |
| [render.py](render.py) | Renders a scene as transparent PNG frames. |
| [pack.py](pack.py) | Turns the frames into an animated AVIF and a still WebP, for GitHub's dark and light themes. |
| [render-3d.yml](../../.github/workflows/render-3d.yml) | Does all of it on GitHub Actions, in 16 slices per scene. |
| [web.py](web.py) | Exports a machine to be played live in a page: its geometry in a GLB, its motion in a JSON. |
| [solid.py](solid.py) | Exports a machine as a solid that GitHub can open and turn. |
| [stages.py](stages.py) | Draws a machine in its three states at once: the picture above. |

## The rules

1. **Orange goes in, cyan comes out.** The two accents of the brand always mean the same thing.
2. **Every loop closes.** `pose(1)` is `pose(0)`. Things that travel advance a whole number of places; things that turn, a whole number of teeth.
3. **The camera does not move, the machine does.** What stands still weighs nothing in the file.
4. **No text inside the picture,** except the name. Words are Markdown, so they can be read on a phone, searched and translated.
5. **If it draws data, the data is real.** The sheets of `slices.py` are the fitted densities of [quant-vol-stack](https://github.com/carloslopezparga/quant-vol-stack), with the parameters of its `models/model.json`.

## Scenes

<p align="center">
<picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/taller/racks-dark.webp"><img src="../../assets/taller/racks-light.webp" width="200" alt="A small data hall with its cooling unit"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/taller/sorter-dark.webp"><img src="../../assets/taller/sorter-light.webp" width="200" alt="Job postings going through a ring"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/taller/slices-dark.webp"><img src="../../assets/taller/slices-light.webp" width="200" alt="Twelve bell curves, one behind another"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/taller/forge-dark.webp"><img src="../../assets/taller/forge-light.webp" width="200" alt="A browser window, a turning object and a phone over a timeline"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/taller/kiln-dark.webp"><img src="../../assets/taller/kiln-light.webp" width="200" alt="Olive pits, a rotary kiln and a battery"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/taller/network-dark.webp"><img src="../../assets/taller/network-light.webp" width="200" alt="A network of beads joined by threads"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/taller/record-dark.webp"><img src="../../assets/taller/record-light.webp" width="200" alt="A house, a checklist and a barrier"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/taller/sheets-dark.webp"><img src="../../assets/taller/sheets-light.webp" width="200" alt="Three spreadsheets and a screen"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/taller/weekly-dark.webp"><img src="../../assets/taller/weekly-light.webp" width="200" alt="A machine that writes a letter, with a calendar behind"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/taller/launch-dark.webp"><img src="../../assets/taller/launch-light.webp" width="200" alt="A house on a launch pad"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/taller/match-dark.webp"><img src="../../assets/taller/match-light.webp" width="200" alt="Two boards joined line by line"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/taller/terms-dark.webp"><img src="../../assets/taller/terms-light.webp" width="200" alt="Small houses on a belt, in front of a contract"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/taller/brief-dark.webp"><img src="../../assets/taller/brief-light.webp" width="200" alt="A long sheet, a short page and a magnifying glass"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/taller/funnel-dark.webp"><img src="../../assets/taller/funnel-light.webp" width="200" alt="A funnel with four rings, and a map with pins"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/taller/waiting-dark.webp"><img src="../../assets/taller/waiting-light.webp" width="200" alt="Three trays in line before a barrier, under a clock"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/taller/dates-dark.webp"><img src="../../assets/taller/dates-light.webp" width="200" alt="A house and three signs on a ruler of days"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/taller/invoice-dark.webp"><img src="../../assets/taller/invoice-light.webp" width="200" alt="A sheet, and two piles with a rule laid across them"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/taller/payouts-dark.webp"><img src="../../assets/taller/payouts-light.webp" width="200" alt="A spreadsheet, a mirror ball and three trays with coins"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/taller/office-dark.webp"><img src="../../assets/taller/office-light.webp" width="200" alt="Three robots at their desks"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/taller/inbox-dark.webp"><img src="../../assets/taller/inbox-light.webp" width="200" alt="Three blocks joined by cables"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/taller/odds-dark.webp"><img src="../../assets/taller/odds-light.webp" width="200" alt="A pair of scales in front of three boards"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/taller/signs-dark.webp"><img src="../../assets/taller/signs-light.webp" width="200" alt="Traffic signs, a camera and a network"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/taller/lathe-dark.webp"><img src="../../assets/taller/lathe-light.webp" width="200" alt="A lathe turning a bar"></picture>
</p>

| Scene | Shows |
| --- | --- |
| `line` | Loose pieces in, equal pieces out, an arm that stacks them<br><sub>This profile</sub> |
| `racks` | The air loop of a data hall and a page of controller code<br><sub>[coolevolve](https://github.com/carloslopezparga/coolevolve)</sub> |
| `sorter` | Job postings through a scanning ring<br><sub>[job-hunt-copilot](https://github.com/carloslopezparga/job-hunt-copilot)</sub> |
| `slices` | Twelve Student-t densities, from 3 to 14 minutes<br><sub>[quant-vol-stack](https://github.com/carloslopezparga/quant-vol-stack)</sub> |
| `forge` | One object, a web page and a phone on the same timeline<br><sub>[motionforge](https://github.com/carloslopezparga/motionforge)</sub> |
| `kiln` | Olive pits, a rotary kiln, carbon and a battery<br><sub>[oleacarb-project](https://github.com/carloslopezparga/oleacarb-project)</sub> |
| `network` | A forward pass through 4, 5, 5 and 3 beads<br><sub>[portfolio](https://github.com/carloslopezparga/portfolio)</sub> |
| `record` | A property record that opens a barrier when it is complete<br><sub>[handover-demo](https://github.com/carloslopezparga/handover-demo)</sub> |
| `sheets` | A spreadsheet per team in, one page out, and a person for the row that does not add up<br><sub>[At PropHero](https://github.com/carloslopezparga#at-prophero), on this profile</sub> |
| `weekly`<br>`waiting`<br>`launch`<br>`match`<br>`terms`<br>`funnel`<br>`dates`<br>`brief`<br>`invoice` | One small machine per project: a letter that sends itself, a queue before a gate, a launch pad, two sheets that have to match, a contract applied to every sale, a funnel with its map, dates that move together, three lines out of a long page, and a pile that has to be as tall as its total<br><sub>[At PropHero](https://github.com/carloslopezparga#at-prophero), inside its fold</sub> |
| `payouts`<br>`office`<br>`inbox`<br>`odds`<br>`signs`<br>`lathe` | One for each project without a repository: a sheet that shares out the money, three agents at their desks, a flow in three blocks, a pair of scales, a network that reads signs, and a lathe<br><sub>[Projects](https://github.com/carloslopezparga#projects), in the fold «Six more»</sub> |
| `forward`<br>`campus` | Two alternative covers for the profile<br><sub>[Both, in their folder](../../assets/alternativas)</sub> |

## Render one

On GitHub, with no installation: **Actions → Render 3D → Run workflow**, write the names of the scenes and choose the branch. The new files arrive as a commit on that branch.

On your computer (Python 3.13):

```bash
cd scripts/blender
pip install -r requirements.txt
# three quick frames, in out/
python render.py line --preview
# the whole loop: slow
python render.py line
python pack.py line
```

And its three states, with the frames you have just drawn:

```bash
python stages.py line
python pack.py line \
  --frames ../../out/stages \
  --name stages \
  --width 960
```

`pack.py` reduces the projects to 880 px, twice the size they are shown at, and leaves the hero at 1600. A scene can ask for less with a `WIDTH` of its own. For the banner of a
repository, which fills the page, ask for the full size: `--width 1600`.

## The same machines, live

Six of them can be opened in [the workshop](https://motionforge-gamma.vercel.app/workshop): turned around, stopped, dragged through time and clicked part by part. No render there: the browser draws them.

```bash
python web.py racks sorter \
  slices forge kiln sheets
```

`web.py` poses the scene at every frame of its loop and writes down what changes. Whatever stays still is joined into one mesh per material, and it carries its own shade: how dark each corner is gets worked out here, once, so that a phone does not have to. The page that plays them is in [MotionForge](https://github.com/carloslopezparga/motionforge), and [its guide](https://github.com/carloslopezparga/motionforge/blob/main/docs/workshop.md) tells the rest.

## Turn one here

GitHub has a viewer for solids, so there is no need to leave: open a file and drag it. A solid has one colour and stands still, at the moment of the still picture.

[`line`](../../assets/solids/line.stl) · [`sheets`](../../assets/solids/sheets.stl) · [`racks`](../../assets/solids/racks.stl) · [`sorter`](../../assets/solids/sorter.stl) · [`slices`](../../assets/solids/slices.stl) · [`forge`](../../assets/solids/forge.stl) · [`kiln`](../../assets/solids/kiln.stl) · [`network`](../../assets/solids/network.stl) · [`record`](../../assets/solids/record.stl) · [`weekly`](../../assets/solids/weekly.stl) · [`launch`](../../assets/solids/launch.stl) · [`match`](../../assets/solids/match.stl) · [`terms`](../../assets/solids/terms.stl) · [`brief`](../../assets/solids/brief.stl) · [`funnel`](../../assets/solids/funnel.stl) · [`waiting`](../../assets/solids/waiting.stl) · [`dates`](../../assets/solids/dates.stl) · [`invoice`](../../assets/solids/invoice.stl) · [`payouts`](../../assets/solids/payouts.stl) · [`office`](../../assets/solids/office.stl) · [`inbox`](../../assets/solids/inbox.stl) · [`odds`](../../assets/solids/odds.stl) · [`signs`](../../assets/solids/signs.stl) · [`lathe`](../../assets/solids/lathe.stl)

```bash
python solid.py line
```

## Tests

Three tests look after the result: `scripts/check_readme.py` (weight, alternative text, that every loop moves and is opaque),
`scripts/safari/test.py` (that the loops move in the Safari of an iPhone and of a Mac) and `scripts/safari_live.py` (the same for the workshop and the other live sites).

A frame of 1600 × 800 px at 24 samples takes around half a minute on four cores.

The code and the machines are [MIT](../../LICENSE). The typefaces in [`scripts/fonts`](../fonts) keep their own licence, OFL 1.1.
