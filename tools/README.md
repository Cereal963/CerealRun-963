# Tools

Test and model tools for The Last Run. They find the repo from their own location, so run them from anywhere. Captures with no path given go in `tools/out/`, which git ignores.

Needs Python with `playwright` (and its Chromium) and `pillow`. Sculpting also needs `numpy numba scipy scikit-image fast-simplification`; texture baking needs `opencv-python`.

World names: `jungle desert ocean space heaven sunken loom grid`.

| Command | What it does |
|---|---|
| `scenes.py out.jpg cols W H '{"b":"grid","seed":21,"k":0.3,"fresh":1}' ...` | Captures. `k` is how far through the world; also `yaw`, `pitch`, `find`, `back` |
| `scenes_m.py` | The same at phone quality |
| `bot.py 1,2,3 jungle,grid 0` | Automated player: seeds, worlds, difficulty |
| `marathon.py jungle 9` | Plays that many worlds in a row. `marathon.py infinite 12 77` does it in Infinite; the last number is the seed |
| `live.py grid` | Runs the real game loop and reports errors. `live.py infinite` starts from the Infinite button |
| `leak.py grid 3`, `leak2.py 19` | Looks for shapes that are never released |
| `tris2.py desk high grid` | Triangle counts (`desk`/`touch`, `high`/`low`) |
| `ui.py`, `fit.py` | Captures of every screen; menu overflow at several screen sizes |
| `logs.py 1-20` | The Drowned Wood: compares the wood you can see with the wood that holds you on every log, and lands on them in every way. Ends with OK or NOT OK |
| `ravine.py 240 20` | The Drowned Wood: one ravine in each of that many levels at every difficulty, a way over from every moment, the real player on every jump and on that many crossings, both ways to die, the laser. Ends with OK or NOT OK |
| `crossings.py 200 20` | The long crossings: that many levels of each world planned (one great and one medium crossing, everything else as it was), that many built and crossed at three difficulties. A way over from every moment, the longest wait, whether everything solid can be seen, and how often an average, a slow and a good model player make it with the laser on. `crossings.py 200 20 grid 4` takes one world. Ends with OK or NOT OK |
| `order.py 200` | Checks the random orders of that many Infinite runs |
| `title.py`, `title.py 1920x1080` | The title at 13 screen sizes: whether the real buttons lie on the painted ones, and captures |
| `view.py out.jpg 300 300 visage` | Looks at one model from four sides |
| `sculpt/<file>.py <name>` | Rebuilds a model into `assets/models/` |
| `sculpt/lod.py` | Rebuilds the distance copies. Run it after any sculpt |

The page has a `GAME` object for tests. `GAME.mode` is `infinite` or `biomes`, and `GAME.order` lists the worlds of this run in order. `GAME.infinite(77)` starts the Infinite run with seed 77, `GAME.seed` tells which one is playing, and `GAME.snap({b:'grid',seed:3})` starts in one world.

Rendering without a graphics card is slow: allow long timeouts and run one or two at a time. `bake.py` and `bake2.py` made the textures, and need source scans that are not in the repo.
