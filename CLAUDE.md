# The Last Run

First-person browser runner in Three.js: run, sprint and jump through eight worlds while a laser wall erases everything behind you. No build step, no CDN.

**This repo is the main copy. Make changes here.** `README.md` has the code layout, `tools/README.md` the test tools.

## What the owner wants
- The highest visual quality possible (the reference was Battlefront), with the focus on POV and what you see while running.
- Environments that make the player feel small and insignificant; Lovecraftian, otherworldly backgrounds.
- Dark Souls-inspired obstacles and varied things to jump on.
- Original creatures and designs: inspired by things, never copied. No named characters from *Dao of the Bizarre Immortal*, no Tron light cycles, discs or logos. Writing on talismans is invented strokes.
- The Temple Below: running only, no swimming. The Endless Loom: slow motion only, no strobing.

## Adding a world
1. Write `src/<name>.js` in the shape of `src/grid.js` (the newest example).
2. Import it in `src/world.js` and add it to `DEF`. Give it a line in `DRIFT` in `src/crossing.js` (what drifts in its long crossings) and a `still` in its definition (what the resting place is made of). The play order, the menu and Infinite's shuffle follow from that. The title artwork has "eight worlds" painted on it.
3. Sculpt its models in `tools/sculpt/<name>.py`, add them to `PACK` in `lod.py`, and run `lod.py`.

## Before merging
Run `tools/bot.py` and `tools/live.py` on the worlds you touched, and look at captures from `tools/scenes.py`.

## Lessons
- Release per-segment geometry: push it to `S.own`, or give a platform `own: n` for its first n children. Cache shared shapes.
- In worlds with a mirror floor, swap the reflection texture out before the mirror pass.
- Heavy crowds need mid and far copies through `lod.py`.
- A level is `CORE` lanes plus its two long crossings (`src/crossing.js`), so levels differ in length. Use `S.lanes.length` and `S.end`, and `S.per(n)` for how many of something are strewn along it. After touching the crossings run `tools/crossings.py`.
- Worlds download on demand; Run is disabled while one downloads.
- The game used to be called Oblivion Line. Players' settings and scores are saved under names that start with `oblivion.`, so keep those.
- `assets/ui/` is the owner's artwork: never redraw, recolour, crop or lossily compress it. `src/title.js` places the real buttons as percentages of it. `tools/title.py` checks them at every screen size.

## Open
- Not yet checked: speed on a real graphics card or phone, sound by ear, difficulty from real play.

## Playable copy
https://claude.ai/artifact/JyAzQNZmU83KHh4Cxxng9q (public) held the game as of pull request 11 on 31 Dec 2026. Update it only when the owner asks. It uses older folder names: `js/ mdl/ tex/ font/ ui/ lib/` for `src/ assets/models/ assets/textures/ assets/fonts/ assets/ui/ vendor/three/`. Only `index.html`, `src/core.js` and `src/title.js` contain those paths.
