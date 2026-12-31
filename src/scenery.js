// Where the giants stand. Every world has three scales: things at your feet, ruins that tower over the path, and something that owns the horizon.
import { THREE, U, MDL, FAR, DATA, M, Glow, m4, at, merge, asset, rng, noise, fbm, neutral, lerp, smooth, clamp, L, C, W, rockGeo } from './core.js';
import { A, MAT } from './assets.js';
import { tide } from './tide.js';
import { litter, colossi } from './relics.js';
import { looming } from './looming.js';
import { nests, scorpions } from './brood.js';
import { burrows, crawlers } from './crawl.js';
import { ways, serpents } from './serpent.js';
import { fleet, crushWay } from './fleet.js';
import { orb, rift, ear } from './omens.js';
import { mist, shafts, fx, splash, dust } from './fx.js';
import { skyEye, skyGaze } from './sky.js';
import { Titan, eyes, openEyes, Strider, flock, chain, flash } from './titans.js';
import { mk, grp, solid, deep } from './world.js';
import { flora } from './flora.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z), one = (g, m, o = {}) => asset([{ geo: g, mat: m }], o);
const STILL = new Set(['ground', 'hurdle', 'pulse', 'gap', 'bridge', 'crumble', 'roll']);

export function* scenery(S, sc, H, river, abyss, road) {
  const r = S.r, { z0, z1 } = S, G = S.group, X = {
    r, zr: (a = 20, e = 30) => r.range(z0 + a, z1 - e), side: (a, b) => r.sign() * r.range(a, b), tint: (a, b) => new THREE.Color(r.range(a, b), r.range(a, b), r.range(a, b) * .96), wet: z => river(z) > .02 || abyss(z) > .02,
    // a spot along the path where nothing travels sideways, so tall things can stand close
    quiet: (k, n = 1) => { const c = Math.round(S.s0 + k * (S.end - S.s0)); for (let q = 0; q < 12; q++) for (const i of [c + q, c - q]) { let ok = i > S.s0 + 1 && i < S.end - 2; for (let j = -n; j <= n; j++) { const l = S.lane(i + j); if (!l || !STILL.has(l.kind)) ok = false; } if (ok && !(X.used ??= []).some(u => Math.abs(u - i) < n * 2 + 1)) { X.used.push(i); return -i * L; } } return null; },
    clock: f => { let b = null; S.actors.push((t, dt, pz, k) => { b ??= t; f(t - b, dt, pz, k, t); }); },
  };
  yield* { jungle: wood, desert: waste, ocean: tide, space: orbit }[S.biome](S, sc, H, X, river, abyss, road);
}

// ---------- The Drowned Wood
function* wood(S, sc, H, X, river, abyss, road) {
  const { r, zr, side, tint, wet, quiet } = X, { z0, z1 } = S, G = S.group; const zR = S.zR, sunk = (x, z) => H(x, z) < S.med + .12, clear = (x, z) => z < zR + 12 && x < -12 && x > -260; const tr = A.trunks ??= [one(MDL.trunkA, MAT.barkGiant), one(MDL.trunkB, MAT.barkGiant)], T = [];
  // trees as wide as houses, going up until the air swallows them
  for (let i = 0; i < 400 && T.length < 19; i++) { const s = r.range(.58, 1.25), x = r.sign() * (13.5 + 33 * s + r() * r() * 70), z = zr(50, 150); if (clear(x, z)) continue; if (T.some(o => Math.hypot(o.x - x, o.z - z) < 21 + 12 * s)) continue; const k = r.int(0, 1), m = m4(x, H(x, z) - 3 * s, z, 0, r() * 6.3, 0, s, s * r.range(1, 1.3), s); T.push({ x, z, s, k, m }); sc.add(tr[k], m, tint(.75, 1.1)); } yield;
  for (const [k, w] of [[-.03, 1], [.13, 0], [.32, 1]]) { const z = k < 0 ? z0 + 2 : quiet(k); if (z === null || z < zR + 6) continue; sc.add((A.arcs ??= [one(MDL.archA, MAT.barkGiant), one(MDL.archB, MAT.barkGiant)])[w], m4(r.range(-5, 5), 1.5, z, 0, r.range(-.28, .28) + (r() < .5 ? Math.PI : 0), 0, r.range(1.7, 2.0)), tint(.85, 1.1)); }
  for (let i = 0; i < 72; i++) { const z = zr(20, 130), x = z > zR + 20 ? r.range(-110, 110) : r.range(46, 130), y = r.range(58, 118); sc.add(A.roof, m4(x, y, z, r.range(-.2, .2), r() * 6, r.range(-.2, .2), r.range(26, 50), 22, r.range(26, 50)), tint(.6, 1.1)); } yield;
  // sentinels drowned to the knee
  const st = A.giantJ ??= one(MDL.mourner, MAT.mossGiant); for (const [k, s] of [[.2, 1], [.2, -1], [.5, 1], [.74, -1], [.93, 1], [.93, -1]]) { const z = -(Math.round(S.s0 + k * 36) + .5) * L, sz = r.range(2.0, 2.7), x = s * (14 + 2.95 * sz + r() * 2); sc.add(st, m4(x, H(x, z) - r.range(2.4, 4.4), z, r.range(-.05, .05), -s * r.range(.25, .7), s * r.range(-.10, .02), sz), tint(.85, 1.1)); }
  // eyes under the bark
  { const list = [], ray = new THREE.Raycaster(), q = new THREE.Vector3(), M4 = new THREE.Matrix4(); for (const o of T.filter(o => Math.abs(o.x) < 74).slice(0, 15)) { const me = new THREE.Mesh(MDL[o.k ? 'trunkB' : 'trunkA'], new THREE.MeshBasicMaterial()); me.matrixWorld.copy(o.m); me.matrixAutoUpdate = false; for (let n = 0; n < 4; n++) { const y = r.range(5, 40) * o.s + H(o.x, o.z), a = Math.atan2(-o.x * .55, z0 - o.z > 20 ? 34 : 10) + r.range(-.7, .7), dir = V(-Math.sin(a), 0, -Math.cos(a)); ray.set(V(o.x, y, o.z).addScaledVector(dir, -60), dir); const h = ray.intersectObject(me, false)[0]; if (!h) continue; const nn = h.face.normal.clone().transformDirection(o.m).multiplyScalar(.35).addScaledVector(dir, -1).normalize(), R = r.range(.45, 1.5) * (r() < .15 ? 1.8 : 1); list.push([h.point.x - dir.x * -R * .12, h.point.y, h.point.z - dir.z * -R * .12, nn.x, nn.y, nn.z, R, r() < .8 ? 0 : 1, 0]); } }
    if (list.length) { const im = eyes(list); G.add(im); S.own.push(im.geometry); S.actors.push((t, dt, pz) => openEyes(im, i => { const d = pz - list[i][2]; return d > -4 && d < 46 ? 1 : 0; }, dt, t)); } } yield;
  // undergrowth
  for (let i = 0; i < 96; i++) { const x = side(15, 60), z = zr(28, 85); if (wet(z) || road(z) > .3 || clear(x, z)) continue; sc.add(r.pick(A.tree), m4(x, H(x, z) - .4, z, r.range(-.05, .05), r() * 6.3, r.range(-.05, .05), r.range(.8, 1.2)), tint(.6, 1.0)); }
  for (let i = 0; i < 70; i++) { const x = side(13.6, 40), z = zr(24, 70); if (wet(z) || clear(x, z)) continue; sc.add(r() < .2 ? r.pick(A.palm) : r.pick(A.thinTree), m4(x, H(x, z) - .2, z, r.range(-.12, .12), r() * 6.3, 0, r.range(.75, 1.2)), tint(.6, 1.0)); } yield;
  for (let i = 0; i < 780; i++) { const x = side(12.8, 13 + 27 * r()), z = zr(16, 50); if (river(z) > .25 || abyss(z) > .02 || sunk(x, z)) continue; sc.add(r.pick(r() < .66 ? A.fern : A.broad), m4(x, H(x, z) - .05, z, r.range(-.15, .15), r() * 6.3, r.range(-.15, .15), r.range(.7, 1.7)), tint(.55, 1.1)); } yield;
  for (let i = 0; i < 7600; i++) { const x = r() < .5 ? r.range(-13, 13) : side(12, 30), z = zr(12, 30), h = H(x, z), l = S.lane(Math.round(-z / L)); if (h < S.med + .32 || abyss(z) > .02 || (l && l.kind !== 'ground' && r() < .75)) continue; if (noise(x * .21, z * .21, 5) < -.05 + .16 * r() && r() < .85) continue; const inn = Math.abs(x) < 12.6; sc.add(A.grass, m4(x, h - .03, z, 0, r() * 6.3, 0, r.range(.7, 1.3) * (inn ? .72 : 1.35)), tint(.6, 1.15)); } yield;
  for (let i = 0; i < 150; i++) { const x = r() < .3 ? r.range(-12.5, 12.5) : side(12, 30), z = zr(10, 36), l = S.lane(Math.round(-z / L)), inn = Math.abs(x) < 13; if (wet(z) || sunk(x, z) || (inn && l && l.kind !== 'ground')) continue; const f = r.pick(A.fungi), a = r() * 6, s = inn ? r.range(.4, .66) : r.range(.9, 2.4), X = inn ? x : Math.sign(x) * Math.max(Math.abs(x), W + .2 + s * .7); sc.add(f, m4(X, H(X, z) - .03, z, 0, a, 0, s), tint(.8, 1.2)); }
  for (let i = 0; i < 46; i++) { const x = side(16, 52), z = zr(10, 60); if (wet(z) || sunk(x, z)) continue; sc.add(A.toadstool, m4(x, H(x, z) - .1, z, r.range(-.1, .1), r() * 6, r.range(-.1, .1), r.range(2.2, 6.5)), tint(.7, 1.1)); }
  for (let i = 0; i < 260; i++) { const x = r() < .4 ? r.range(-13, 13) : side(12, 32), z = zr(12, 20), l = S.lane(Math.round(-z / L)), inn = Math.abs(x) < 13; if (abyss(z) > .02 || (inn && l && (!solid(l) || Math.abs(z - l.z) < 1.35))) continue; const s = inn ? r.range(.12, .3) : r.range(.3, 1.9), X = s < .5 ? x : Math.sign(x) * Math.max(Math.abs(x), W + .3 + s * 1.05); sc.add(s < .5 ? r.pick(A.pebble) : r.pick(A.rock), m4(X, H(X, z), z, r() * 6, r() * 6, 0, s), tint(.7, 1.0)); } // big ones keep clear of the path: nothing there may be walked through
  for (let i = 0; i < 90; i++) { const x = side(7, 26), z = zr(10, 30); if (clear(x, z) || z < zR) continue; sc.add(A.vine, m4(x, r.range(9.5, 20), z, 0, r() * 6, 0, r.range(.8, 1.9)), tint(.55, 1.0)); } yield;
  // the Rootfather, kneeling at the end of the valley with his arms around it
  const gx = -168, gz = z1 - 262, gs = 1.62, god = mk(MDL.rootgod, Titan({ color: 0x161a12, haze: [.96, .16, 215], rim: .10, tile: .011, bump: 2.4, sway: [3.2, 0, 80], breath: 1.0, breathK: .02 }), false); god.position.set(gx, -12, gz); god.rotation.y = .46; god.scale.setScalar(gs); god.updateMatrixWorld(); god.receiveShadow = false; god.frustumCulled = false; G.add(god);
  const ge = eyes(DATA.eyes.map(([x, y, z, a, b, c, R]) => { const p = V(x, y, z).applyMatrix4(god.matrixWorld), q = V(a, b, c).transformDirection(god.matrixWorld); return [p.x, p.y, p.z, q.x, q.y, q.z, R * gs, 0, .22]; })); G.add(ge); S.own.push(ge.geometry); S.idol = { x: gx + 24, y: 182, z: gz + 46, r: .15, on: k => k > .4 };
  S.actors.push((t, dt, pz, k) => openEyes(ge, i => smooth(.40 + i * .026, .45 + i * .026, k) * .95, dt, t)); G.add(flock(150, gx, 205, gz + 80, 165, 190, 4.4, 0x070908, .2), flock(26, 10, 46, z1 - 50, 38, 16, .8, 0x070908, .15));
  S.cues = [{ k: .06, type: 'call' }, { k: .45, type: 'call' }, { k: .82, type: 'call' }];
  for (let i = 0; i < 16; i++) { const x = -r.range(22, 95), z = r.range(zR - 14, z1 - 60); if (wet(z)) continue; sc.add(r() < .5 ? A.stump : r.pick(A.rock), m4(x, S.med - .3, z, r.range(-.3, .3), r() * 6, r.range(-.3, .3), r.range(1.2, 3.4)), tint(.6, .9)); }
  const mm = [], sh = []; for (let i = 0; i < 46; i++) { const z = zr(4, 60), rv = river(z) > .5; mm.push([r.range(-34, 34), rv ? .3 : 1.6 + r() * 3, z, r.range(11, 21), rv ? .42 : .18]); } for (const s of S.sets) if (s.lanes[0] && deep(s.lanes[0])) for (let i = 0; i < 9; i++) mm.push([r.range(-26, 26), r.range(-10, -4), -(s.i0 + r() * s.n) * L, r.range(16, 26), .7]);
  for (let i = 0; i < 26; i++) mm.push([r.range(-300, 90), r.range(-6, 14), z1 - r.range(20, 230), r.range(60, 120), .22]); for (let i = 0; i < 34; i++) sh.push([r.range(-20, 20), r.range(3.5, 7), zr(0, 34), r.range(.7, 2.6), r.range(13, 20), r.range(.25, .7)]); G.add(mist(mm)); if (!S.volumetric) G.add(shafts(sh)); yield;
  { const own = new Set([...tr, ...A.arcs || [], st]), skin = new THREE.MeshBasicMaterial({ side: THREE.DoubleSide }), big = []; for (const e of sc.b.values()) if (own.has(e.asset)) for (const m of e.m) { const me = new THREE.Mesh((e.asset.far || e.asset.parts)[0].geo, skin); me.matrixWorld.copy(m); me.matrixAutoUpdate = false; big.push({ x: m.elements[12], z: m.elements[14], me }); } yield* flora(S, sc, H, { river, abyss, big }); }
}

// ---------- The Bone Waste
function* waste(S, sc, H, X, river, abyss, road) {
  const { r, zr, side, tint, wet, quiet } = X, { z0, z1 } = S, G = S.group, rb = A.ribs2 ??= [one(MDL.rib, MAT.boneGiant), one(MDL.ribB, MAT.boneGiant)], vt = A.verts ??= one(MDL.vert, MAT.boneGiant);
  // you run through what is left of it
  const a = S.s0 + 7, n = 8; for (let k = 0; k < n; k++) { const z = -(a + k * 3 + .5) * L, s = .80 + .16 * Math.sin((k + .8) / n * Math.PI); for (const q of [-1, 1]) { const br = r() < .16, m = m4(0, -1.6, z, r.range(-.05, .05), q > 0 ? 0 : Math.PI, r.range(-.03, .03), s * r.range(.97, 1.05)); sc.add(rb[br ? 1 : 0], m, tint(.85, 1.08)); (S.ribs ??= []).push({ m, geo: MDL[br ? 'ribB' : 'rib'], s: q, z, broken: br }); } for (let j = 0; j < 2; j++) if (r() > .12) sc.add(vt, m4(0, -1.6 + 37.2 * s, z - j * 5.4, r.range(-.05, .05), Math.PI, r.range(-.08, .08), s * 1.0), tint(.85, 1.05)); }
  const hn = A.handsD ??= one(MDL.handReach, MAT.mummy); for (const [x, k, s, ry] of [[-33, .10, 3.0, .7], [38, .66, 3.7, -.8], [-52, .86, 4.6, .55], [74, 1.12, 5.2, -.5]]) { const z = lerp(z0, z1, k); (S.rocks ??= []).push([x, z, s * 1.6]); sc.add(hn, m4(x, H(x, z) - 1.5 * s * .4, z, r.range(-.12, .12), ry, -Math.sign(x) * -.12, s), tint(.9, 1.05)); } yield;
  nests(S, r, wet); const clearOf = (x, z, d = 0) => S.nests.every(o => o.hang || Math.hypot(x - o.x, z - o.z) > o.r + d);   // the living choose their places first
  yield* looming(S, r, [-(a + .5) * L, -(a + (n - 1) * 3 + .5) * L]);   // what used to stand along here does not stand any more
  burrows(S); const trod = (x, z, d) => S.walks.some(q => Math.hypot(q[0] - x, q[1] - z) < d);
  // a graveyard of swords no one could have lifted
  const sw = A.swordsD ??= one(A.colossusSword, MAT.iron); for (let i = 0; i < 13; i++) { const x = side(24, 105), z = zr(30, 170), s = r.range(.55, 1.5); if (wet(z) || trod(x, z, 3.5)) continue; sc.add(sw, m4(x, H(x, z) + 17 * s, z, r.range(-.22, .22), r() * 6, -Math.PI / 2 + r.range(-.22, .22), s)); }
  for (let i = 0; i < 9; i++) { const an = r.range(-1.2, 1.2), d = r.range(260, 430), x = Math.sin(an) * d, z = z1 - Math.cos(an) * d * .7 + 30; if (Math.abs(x) < 90) continue; const h = r.range(36, 90), w = r.range(24, 52); sc.add(r.pick(A.mesa), new THREE.Matrix4().compose(V(x, h * .42, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, r() * 6, 0)), V(w, h, w))); } yield;
  for (let i = 0; i < 95; i++) { const x = side(13.6, 75), z = zr(18, 80); if (wet(z) || road(z) > .3 || !clearOf(x, z, 1.5) || trod(x, z, 5.2)) continue; const s = r.range(.5, 2.8) * (Math.abs(x) > 22 ? 1.6 : 1); sc.add(r.pick(A.sandrock), m4(x, H(x, z) + s * .1, z, r.range(-.2, .2), r() * 6, 0, s), tint(.75, 1.0)); }
  for (let i = 0; i < 190; i++) { const inn = r() < .25, x = inn ? r.range(-13, 13) : side(12.6, 46), z = zr(14, 50), l = S.lane(Math.round(-z / L)); if (wet(z) || (inn && l && l.kind !== 'ground')) continue; sc.add(A.shrub, m4(x, H(x, z) - .05, z, 0, r() * 6, 0, r.range(.45, 1.2) * (inn ? .45 : 1)), tint(.45, .8)); }
  for (let i = 0; i < 170; i++) { const x = r.range(-34, 34), z = zr(12, 30); if (wet(z)) continue; const inn = Math.abs(x) < 13; sc.add(r.pick(A.sandpebble), m4(x, H(x, z), z, r() * 6, r() * 6, 0, r.range(.06, inn ? .2 : .55)), tint(.75, 1.0)); }
  const bs = A.bitsD ??= [one(FAR.rib, MAT.boneGiant), one(FAR.vert, MAT.boneGiant), one(FAR.skull, MAT.boneGiant), one(FAR.vert, MAT.boneGiant)]; for (let i = 0; i < 74; i++) { const x = side(12.8, 44), z = zr(12, 40), k = r.int(0, 3); if (wet(z) || !clearOf(x, z) || trod(x, z, 2.6)) continue; const s = [r.range(.06, .20), r.range(.12, .4), r.range(.035, .10), r.range(.1, .3)][k]; sc.add(bs[k], m4(x, H(x, z) - s * (k ? 1 : 3), z, r.range(-.6, .6), r() * 6, r.range(-.6, .6), s), tint(.8, 1.05)); }
  for (let i = 0; i < 26; i++) { const x = side(12.8, 24), z = zr(8, 20), s = 1.25; if (wet(z) || !clearOf(x, z) || trod(x, z, 1.8)) continue; sc.add(A.arrowsD ??= one(A.arrow, MAT.iron), m4(x, H(x, z) + 1.7, z, 0, r() * 6, r.range(.9, 1.35), s)); } yield;
  // black stones hang near the dead sun
  const ob = []; for (const [x, y, d, s] of [[-150, 105, 190, 1.9], [-30, 170, 330, 2.6], [118, 88, 210, 1.5], [205, 150, 380, 2.8], [-245, 70, 300, 1.7], [52, 62, 120, .8]]) { const o = mk(A.obelisk, MAT.obsidian, false); o.position.set(x, y, z1 - d); o.scale.setScalar(s); G.add(o); ob.push([o, y, r() * 6]); } S.actors.push(t => { for (const [o, y, p] of ob) { o.position.y = y + 3 * Math.sin(t * .17 + p); o.rotation.y = t * .05 + p; o.rotation.z = .05 * Math.sin(t * .11 + p); } });
  // three of them are still walking
  const tm = () => Titan({ color: 0x2a1a16, haze: [.90, .50, 230], rim: .40, tile: .02, bump: 6 }), lm = Titan({ color: 0x261714, haze: [.94, .55, 230], rim: .35, tile: 1.4, bump: 4 }); const w = [[-330, z1 - 260, 1.42, 205, 1.75, 8.5], [420, z1 - 470, -1.75, 250, 2.2, 9], [170, z1 - 640, 2.6, 230, 2.0, 8]].map(([x, z, ry, Hh, s, v]) => new Strider(tm(), lm, { x, z, ry, H: Hh, s, v })); w.forEach(o => G.add(o.group)); X.clock((t, dt) => w.forEach((o, i) => o.update(t + i * 3, (x, z) => { if (dt) { S.events.push({ type: 'step', x, z, far: Math.hypot(x, z - z1) }); fx.soft.emit(10, { p: [x, 4, z], spread: [16, 2, 16], vel: [0, 5, 0], vs: [9, 5, 9], life: 4, size: 26, col: [1.0, .5, .28], g: -1, drag: .6, grow: 2.4 }); } })));
  G.add(flock(70, -30, 58, lerp(z0, z1, .5), 46, 34, 1.1, 0x0c0605, .1)); S.idol = { x: -.27 * 900, y: .31 * 900, z: z1 - .91 * 900, r: .13, on: () => true, sun: 1 };
  yield* scorpions(S, X); yield* crawlers(S, X, wet);
  S.cues = [{ k: .12, type: 'call' }, { k: .5, type: 'call' }, { k: .82, type: 'call' }];
  const mm = []; for (let i = 0; i < 24; i++) mm.push([r.range(-60, 60), r.range(.5, 3), zr(0, 110), r.range(18, 36), .16]); for (let i = 0; i < 26; i++) mm.push([r.range(-300, 300), r.range(6, 60), z1 - r.range(120, 420), r.range(110, 240), .30]); for (const s of S.sets) if (deep(s.lanes[0])) for (let i = 0; i < 8; i++) mm.push([r.range(-26, 26), r.range(-14, -6), -(s.i0 + r() * s.n) * L, r.range(16, 26), .6]); G.add(mist(mm)); yield;
}

// ---------- The Hollow Orbit
function* orbit(S, sc, H, X) {
  const { r, zr, side, tint, quiet } = X, { z0, z1 } = S, G = S.group; MAT.holy ??= M({ roughness: .9 }, { vao: 1, tri: { wall: 'regolith', s: 7, tint: 0x908e92, bump: 1.2 }, emit: '{ float c=fract(sin(dot(floor(vW.xy*vec2(.12,.09)),vec2(12.98,78.23)))*43758.5); totalEmissiveRadiance+=vec3(1.5,.66,.20)*smoothstep(.36,.10,vK.x)*(.35+.65*step(.3,c))*(.75+.25*sin(uTime*1.3+c*40.))*2.0; }' });
  const W = ways(S, [crushWay(S)]), wide = [10, 7, 8, 18], keep = S.keep = [], clear = (x, y, z, d) => W.every((w, i) => w.near(x, y, z) > wide[i] + d) && keep.every(k => Math.hypot(k[0] - x, k[1] - y, k[2] - z) > k[3] + d), adrift = (x, y, z, d) => keep.every(k => Math.hypot(k[0] - x, k[1] - y, k[2] - z) > k[3] + d); S.columns = [];   // the serpents choose their way first; everything adrift keeps off it
  // a cathedral, torn up by the roots
  const ca = mk(MDL.cathedral, MAT.holy); ca.position.set(26, -16, z1 - 128); ca.rotation.set(.03, -.16, .05); ca.scale.setScalar(1.25); G.add(ca); const c2 = mk(MDL.cathedral, MAT.holy, false); c2.position.set(170, 60, z1 - 420); c2.rotation.set(.5, -.9, 1.1); c2.scale.setScalar(1.3); G.add(c2); S.actors.push(t => { ca.position.y = -16 + 1.6 * Math.sin(t * .11); ca.rotation.z = .05 + .01 * Math.sin(t * .07); c2.rotation.y = -.9 + t * .004; });
  { const nv = A.naveS ??= A.nave.map(g => one(neutral(g), MAT.voidV)); for (const [k, i] of [[.20, 0], [.34, 1], [.48, 0], [.62, 2], [.76, 0], [.90, 1]]) { const z = quiet(k, 0); if (z !== null) { sc.add(nv[i], m4(0, -.4, z, 0, r() < .5 ? 0 : Math.PI, r.range(-.015, .015), 1.02, r.range(.95, 1.12), 1.02), tint(.85, 1.05)); S.columns.push(z); } } }
  // hands that have found the edge of the floor
  const hd = []; for (const [k, s] of [[.2, 1], [.42, -1], [.66, 1], [.86, -1]]) { const z = quiet(k, 1); if (z === null) continue; const o = mk(MDL.handGrip, MAT.pale), sc2 = r.range(1.35, 1.7); o.scale.setScalar(sc2); o.rotation.set(0, -s * Math.PI / 2, s * .10, 'YXZ'); o.position.set(s * (17.6 + 1.2 * sc2), -4.0 * sc2, z); G.add(o); hd.push([o, -4.0 * sc2, s, r() * 6, z]); keep.push([s * 20, 2, z, 7]); } S.actors.push((t, dt, pz) => { for (const [o, y, s, p, z] of hd) { const n = smooth(34, 12, Math.abs(pz - z)); o.position.y = y - 3.2 * (1 - n) + .12 * Math.sin(t * 1.9 + p) * n; } });
  // the larger statues, the orb and the rift: beside the path or above it, away from the traps and well short of the gate
  yield* colossi(S, sc, X, clear, keep);
  { const spot = (a, b, d) => { let m = null; for (let i = 0; i < 90; i++) { const s = r.sign(), x = s * r.range(24, 33), y = r.range(11, 27), z = lerp(z0, z1, r.range(a, b)); if (S.lanes.some(l => l.kind === 'slam' && l.s === s && Math.abs(l.z - z) < 9) || !clear(x, y, z, d) || (S.orb && s * S.orb.x > 0)) continue; const q = Math.abs(x) + Math.abs(y - 17) * .8; if (!m || q < m[3]) m = [x, y, z, q]; } if (m) keep.push([m[0], m[1], m[2], d + 1]); return m; }; let m = spot(.40, .66, 8.5); if (m) S.orb = orb(S, r, m[0], m[1], m[2], 2.7); yield; m = spot(.16, .42, 8); if (m) S.rift = rift(S, r, m[0], m[1] + 2, m[2], 15); yield; }
  // rock still clinging to the underside of the floor
  for (let i = S.s0 - 4; i <= S.end + 1; i++) { const l = S.lane(i); if (l && !solid(l)) continue; for (let q = 0; q < 6; q++) sc.add(r.pick(A.freeRock), m4(-15 + q * 6 + r.range(-1, 1), -2.2 - r() * 1.6, -i * L, r() * 6, r() * 6, 0, r.range(2.6, 3.8), r.range(1.6, 3.2), r.range(2.0, 2.9)), tint(.6, .9)); } yield;
  for (let i = 0; i < 250; i++) { const a = r() * 6.28, d = 19 + 150 * r() * r(), x = Math.cos(a) * d, y = Math.sin(a) * d * .7, z = zr(30, 260); if (Math.abs(y) < 14 && Math.abs(x) < 36) continue; const s = r.range(.4, 2.6) * (d > 50 ? 3 : 1); if (!clear(x, y, z, s)) continue; if (Math.hypot(x, y * .8) < 95) keep.push([x, y, z, s * 1.3]); sc.add(r.pick(A.freeRock), m4(x, y, z, r() * 6, r() * 6, r() * 6, s, s * r.range(.6, 1), s), tint(.6, 1.05)); }
  // coffins adrift, and what the others lost: heads, shoulders, half a wing
  const dr = [], lost = A.lost ??= ['knight', 'astronomer', 'guardian'].flatMap(n => [1, 2].map(i => A.saints[n].near[i].clone().center())); for (let i = 0; i < 11; i++) { const k = i % 4, s = k ? r.range(1.6, 5) : r.range(1, 2); let x, y, z, n = 0; do { x = side(27, 80); y = r.range(-18, 44); z = zr(10, 130); } while (!clear(x, y, z, 2 + s) && n++ < 30); if (n > 30) continue; keep.push([x, y, z, 1.6 * s]); const o = mk(k ? r.pick(lost) : MDL.coffin, MAT.voidObj, false); o.position.set(x, y, z); o.rotation.set(r() * 6, r() * 6, r() * 6); o.scale.setScalar(s); G.add(o); dr.push([o, r.range(-.05, .05), r.range(-.04, .04)]); } S.actors.push((t, dt) => { for (const [o, a, b] of dr) { o.rotation.x += a * dt; o.rotation.y += b * dt; } });
  // tethers down to it
  G.add(chain([V(8, -58, z1 - 128), V(-330, -190, z1 - 560)], 15, MAT.iron, .10), chain([V(44, -50, z1 - 134), V(-240, -260, z1 - 620)], 15, MAT.iron, .12), chain([V(-150, 34, z0 - 20), V(120, 120, z1 - 210)], 9, MAT.iron, .22, true), chain([V(130, -20, z0 - 40), V(38, 70, z1 - 124)], 7, MAT.iron, .3)); yield;
  yield* litter(S, sc, X);
  yield* serpents(S, W, X); yield* fleet(S, X, W, adrift);
  G.add(flock(70, 30, 40, z1 - 125, 95, 70, 3.2, 0x1a1730, 0)); let woke = 0; S.idol = { x: 0, y: 0, z: 0, r: .26, on: k => k > .26, follow: 1 };
  S.actors.push((t, dt, pz, k) => { const w = smooth(.17, .40, k), bl = Math.pow(Math.max(0, Math.sin(t * .21)), 90); skyEye.value += ((w * (1 - bl * .96)) - skyEye.value) * Math.min(1, dt * (bl > .1 ? 7 : .9)); if (k > .17 && !woke) { woke = 1; S.events.push({ type: 'awake', x: 0, z: pz }); } const g = .16 * (1 - w); skyGaze.set(.10 + g * Math.sin(t * .5) + .03 * Math.sin(t * 1.9) * (Math.sin(t * .77) > .6 ? 1 : 0), -.05 + g * Math.cos(t * .37)); });
  S.cues = [{ k: .05, type: 'call' }, { k: .6, type: 'call' }, { k: .85, type: 'call' }]; S.storm = ear(S); yield;
}
