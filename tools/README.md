# Tools

Test and model tools for Oblivion Line. They find the repo from their own location, so run them from anywhere. Captures with no path given go in `tools/out/`, which git ignores.

Needs Python with `playwright` (and its Chromium) and `pillow`. Sculpting also needs `numpy numba scipy scikit-image fast-simplification`; texture baking needs `opencv-python`.

World names: `jungle desert ocean space heaven sunken loom grid`.

| Command | What it does |
|---|---|
| `scenes.py out.jpg cols W H '{"b":"grid","seed":21,"k":0.3,"fresh":1}' ...` | Captures. `k` is how far through the world; also `yaw`, `pitch`, `find`, `back` |
| `scenes_m.py` | The same at phone quality |
| `bot.py 1,2,3 jungle,grid 0` | Automated player: seeds, worlds, difficulty |
| `marathon.py jungle 9` | Plays that many worlds in a row |
| `live.py grid` | Runs the real game loop and reports errors |
| `leak.py grid 3`, `leak2.py 19` | Looks for shapes that are never released |
| `tris2.py desk high grid` | Triangle counts (`desk`/`touch`, `high`/`low`) |
| `ui.py`, `fit.py` | Menu captures; menu overflow at several screen sizes |
| `view.py out.jpg 300 300 visage` | Looks at one model from four sides |
| `sculpt/<file>.py <name>` | Rebuilds a model into `assets/models/` |
| `sculpt/lod.py` | Rebuilds the distance copies. Run it after any sculpt |

Rendering without a graphics card is slow: allow long timeouts and run one or two at a time. `bake.py` and `bake2.py` made the textures, and need source scans that are not in the repo.
