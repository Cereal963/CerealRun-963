# The Last Run

A first-person 3D runner that plays in the browser. Sprint, jump and climb through eight dark fantasy worlds while a wall of red lasers erases everything behind you.

## Two ways to play

- **Infinite** runs through all eight worlds in a random order, each one once, then shuffles them and carries on until something catches you.
- **Biomes** lets you choose the world you start in, and goes through the rest in the order below.

Each keeps its own best distance.

## Worlds

- The Drowned Wood
- The Bone Waste
- The Black Tide
- The Hollow Orbit
- The Crimson Ascent
- The Temple Below
- The Endless Loom
- The Dead Signal

## Controls

| Keyboard and mouse | Action |
|---|---|
| W A S D | Run |
| Shift | Sprint, while your stamina lasts |
| Space | Jump (hold to go higher) |
| Mouse | Look |
| Q or right mouse button | Look behind you |
| P or Esc | Pause |

On a touch screen, run with your left thumb (push all the way to sprint), drag with your right thumb to look, and use the button to jump. Keep pushing near a ledge to climb it.

## Run it locally

There is nothing to install or build, but the game has to be opened through a web server. Double-clicking `index.html` won't work, because browsers block JavaScript modules on `file://` pages.

```sh
python3 -m http.server 8000
```

Then open <http://localhost:8000>.

## Project layout

```
index.html          Page, menus and styles
src/                Game code
  main.js           Game loop, input, quality settings and screens
  title.js          The opening screen: the artwork, its two buttons, and how it fits every screen
  order.js          The random order of the worlds in Infinite
  core.js           Shared state, geometry helpers, materials and asset loading
  world.js          Builds each world and runs everything that moves in it
  player.js         First-person movement
  laser.js          The wall behind you
  remains.js        The skeletons lying in The Bone Waste, and what they stop and hold
  looming.js        The Bone Waste: the hooded giants hanging in the air
  brood.js          The Bone Waste: the scorpions, where they sit, and the sand they throw
  crawl.js          The Bone Waste: the centipedes, their trails, and the one that leaps the path
  ribs.js           The Bone Waste: the great ribs, measured, so that what lives on them never
                    sinks in or hangs in the air
  climbers.js       The Bone Waste: the giant centipedes that live on the ribs
  vultures.js       The Bone Waste: the vulture skulls that spit the darts
  skulls.js         The Bone Waste: the skulls far out in the dunes
  sunken.js, heaven.js, loom.js, grid.js
                    The Temple Below, The Crimson Ascent, The Endless Loom, The Dead Signal
  tide.js, deep.js  The Black Tide: storm, whirlpool and wrecks, and its two sea monsters
  skerries.js       The Black Tide: the sea rocks and where a hunter can sit on them
  hunters.js        The Black Tide: the shark hunters, how they move, and their harpoons
  assets.js, scenery.js, titans.js, sky.js
                    Models, landmarks, giant creatures and skies
  logs.js           The Drowned Wood: every log you can stand on, solid exactly where there is wood
  roots.js          The Drowned Wood: the roots that strike across the path
  bloomkin.js       The Drowned Wood: the people who flowered
  hollows.js        The Drowned Wood: the faces in the trees, and the eyes
  blossoms.js       The Drowned Wood: the two giant flowers beyond the lake, and what has
                    grown on the giant who was there before them
  thicket.js        The Drowned Wood: the giant plants along both sides, and what flies and
                    drifts around them
  barkfolk.js       The Drowned Wood: the walking trees and the mandrakes
  ravine.js         The Drowned Wood: the ravine and the trap-pads, exactly one in every level
  murmurs.js        The Drowned Wood: the voices of the roots, the flowers, the traps and the walking trees
  flora.js          The flowers of The Drowned Wood, and whose turn it is to attack
  puppets.js        The giant puppets of The Endless Loom, and what they weave and throw
  pilgrims.js, jiangshi.js, limbs.js
                    The Crimson Ascent: the pilgrims who rise, the dead who hop, and
                    the flesh and cloth both are made of
  watch.js          The Dead Signal: the cameras, hung drones and guns behind the windows,
                    and the corrupted data they fire
  casting.js        Aiming, throwing and flight for anything that shoots, in any world,
                    and the rules for when it may
  serpent.js        The Hollow Orbit: the feathered serpents, their routes and their voice
  fleet.js          The Hollow Orbit: the ships, their attacks and the war behind them
  relics.js         The Hollow Orbit: giant weapons and statues, and what they stop and hold
  omens.js          The Hollow Orbit: the gravity orb, the rift and the sounds in between
  carve.js          Turns a formula for a solid into a mesh; used for serpents and statues
  fx.js, post.js, audio.js
                    Particles, image effects and sound
  wilds.js          The live ambience of The Drowned Wood
assets/
  fonts/            Web fonts
  models/           Model data (JSON)
  textures/         Surface textures and foliage
  ui/               The title artwork at full and half size, both lossless
vendor/three/       Three.js r180
tools/              Test tools and model sources (see tools/README.md)
```

## Credits

- [Three.js](https://threejs.org), MIT License (`vendor/three/LICENSE.txt`)
- IM Fell Double Pica by Igino Marini and Spectral by The Spectral Project Authors, SIL Open Font License 1.1 (`assets/fonts/OFL.txt`)
- Manufacturing Consent by The Manufacturing Consent Project Authors, SIL Open Font License 1.1 (`assets/fonts/OFL-manufacturing-consent.txt`)
- Scanned surface textures from [Poly Haven](https://polyhaven.com) and [ambientCG](https://ambientcg.com), CC0
