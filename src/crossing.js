// The two long crossings of every level: where they go, what drifts past in each row, the one still place in the middle, and the platform that does not do what you expect.
import { THREE, M, m4, asset, rng, lerp, smooth, clamp, noise, fbm, L, LIGHT, waveH, rogue } from './core.js';
import { relief } from './logs.js';
import { fx } from './fx.js';
import { A, MAT } from './assets.js';

// ---------- how long a level is. Everything but the crossings fits in CORE lanes, and a level is as much longer as its crossings are wide
export const CORE = 36;
export const ROWS = d => ({ great: 7 + Math.round(3 * clamp(d / 2.2)), medium: d > 1.1 ? 6 : 5 });   // rows that move. The great one has its resting place on top of that
const APART = 12, CLEAR = 3;   // lanes of something else between the two, and between either of them and a bridge, a ravine or the gate
const wide = l => l.kind === 'float' || l.kind === 'pads';

// what drifts in each world. firm: takes its time and can be trusted. rash: there sooner, but it dives, sinks or throws you. trick: what the world does to you that it did not use to do
// size, speed: how much smaller and faster than elsewhere, in the easiest level and in the hardest. Worlds differ in how far you jump and how long you hang in the air, and this is what makes them equally hard (tools/crossings.py measures it)
export const DRIFT = {
  jungle: { firm: ['log'], rash: ['croc', 'lily'], trick: 'turn', size: [.84, .74], speed: [1.12, 1.25] },
  desert: { firm: ['slab', 'coffin'], rash: ['drum'], trick: 'tip', size: [.79, .76], speed: [1.15, 1.25] },
  ocean: { firm: ['raft', 'boat'], rash: ['whale', 'float'], trick: 'swell', size: [.88, .75], speed: [1.15, 1.5] },
  space: { firm: ['asteroid', 'shard', 'coffin'], rash: ['hex'], trick: 'split', size: [.77, .68], speed: [1.2, 1.3] },
  heaven: { firm: ['sword', 'bier'], rash: ['palm'], trick: 'edge', size: [1.0, .93], speed: [1, 1] },
  sunken: { firm: ['manta', 'turtle'], rash: ['bell'], trick: 'surge', size: [.87, .85], speed: [1, 1] },
  loom: { firm: ['rug', 'button'], rash: ['shroom'], trick: 'ripple', size: [.80, .82], speed: [1, 1] },
  grid: { firm: ['plate', 'barge'], rash: ['node'], trick: 'lapse', size: [1.14, .98], speed: [1, 1] },
};
const at = (a, d) => lerp(a[0], a[1], clamp(d / 2.2));
const TOUCH = new Set(['lily', 'drum', 'float', 'hex', 'palm', 'bell', 'shroom', 'node']);   // those that give way under you

// ---------- the plan of a level: out with the small crossings, in with the two long ones, and not a lane of anything else is touched
export function weave(p, biome, s0, d, v, seed) {
  const r = rng((seed * 61 + 1907) >>> 0), base = p.out.filter(l => !wide(l)); let spare = p.out.length - base.length; const n = ROWS(d), still = l => l && l.kind === 'ground';
  const sharp = base.map(l => l.kind === 'bridge' || l.kind === 'ravine'), away = (j, d) => { let k = 0; for (let i = d < 0 ? j - 1 : j; i >= 0 && i < base.length && !sharp[i]; i += d) k++; return j + d * k >= 0 && j + d * k < base.length ? k : 99; };
  // where one may be let in: between two lanes that do not belong together. ask: how many more lanes of bank it would need there
  const ask = j => [Math.max(+!still(base[j - 1]), CLEAR - away(j, -1)), Math.max(+!still(base[j]), CLEAR - away(j, 1))], S = base.map((l, j) => j).filter(j => j >= 3 && j <= base.length - 4 && !(base[j].set && base[j].set === base[j - 1].set) && !(base[j].ledge && sharp[j - 1]) && !(base[j - 1].ledge && sharp[j]));
  const toll = j => biome === 'heaven' && base.slice(Math.max(0, j - 10), j).some(l => l.kind === 'bridge') ? 7 : 0;   // the dead walk beside the road for a while after their bridge
  let best = null; for (const i of S) for (const j of S) { if (j <= i) continue; const a = ask(i), b = ask(j), gap = Math.max(0, APART - (j - i) - a[1] - b[0]), want = a[0] + a[1] + b[0] + b[1] + gap, sc = r() * 5 - Math.max(0, want - spare) * 30 - Math.max(0, want - 4) * .8 - Math.abs(j - i - 17) * .18 - (i < 5 ? 1.5 : 0) - toll(i) - toll(j); if (!best || sc > best.sc) best = { i, j, sc, give: { a0: a[0], a1: a[1], b0: b[0] + gap, b1: b[1] }, want }; }
  const flip = r() < .6, [first, last] = flip ? ['medium', 'great'] : ['great', 'medium'], out = [], sets = p.sets.slice(), lane = (kind, o = {}) => ({ i: 0, kind, blocked: [], items: [], boxes: [], posts: [], walls: [], ...o }), bank = () => lane('ground', { calm: 1, bank: 1 }), plain = () => { const g = lane('ground', { flat: 1 }); for (let q = 0; q < 3; q++) { const x = r.range(-11.5, 11.5); if (g.blocked.every(u => Math.abs(u - x) > 3)) g.blocked.push(x); } return g; };
  // the lanes the small crossings leave behind become banks: first where one is needed, then wherever there is room to stop and look across
  const give = best.give; spare -= best.want; for (const k of ['b0', 'a0', 'b1', 'a1']) if (spare > 0) { give[k]++; spare--; }
  const X = { a: cross(first, n[first], biome, d, v, r, lane), b: null }; X.b = cross(last, n[last], biome, d, v, r, lane, X.a.kinds);
  const put = (x, k) => { for (let q = give[k + '0']; q > 0; q--) out.push(q > 1 ? plain() : bank()); x.set.lanes.forEach(l => out.push(l)); sets.push(x.set); for (let q = 0; q < give[k + '1']; q++) out.push(q ? plain() : bank()); };
  base.forEach((l, j) => { if (j === best.i) put(X.a, 'a'); if (j === best.j) put(X.b, 'b'); out.push(l); if (spare > 0 && j > 2 && j < base.length - 3 && still(l) && !l.ledge && j !== best.i - 1 && j !== best.j - 1 && r() < .5) { spare--; out.push(plain()); } });
  while (spare-- > 0) out.splice(out.length - 2, 0, plain());
  out.forEach((l, i) => { l.i = s0 + i; }); for (const s of sets) s.i0 = s.lanes[0].i; for (const s of [X.a.set, X.b.set]) for (const k of [-1, s.n]) { const l = out[s.i0 - s0 + k]; l.shore = 1; l.blocked = l.blocked.filter(x => Math.abs(x) > 5); }
  return { out, sets };
}

// one crossing, row by row. Rows go opposite ways, so the next thing to stand on is never long in coming
function cross(type, n, biome, d, v, r, lane, not) {
  const D = DRIFT[biome], great = type === 'great', rest = great ? Math.floor(n / 2) : -1, hard = 1 + d * .2, lanes = [], shuf = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = r.int(0, i);[a[i], a[j]] = [a[j], a[i]]; } return a; }; let dir = r.sign(), pv = 0;
  // every kind has its turn, and none more than twice running
  const kinds = []; { const all = [...D.firm, ...D.rash]; let bag = []; for (let k = 0; k < n; k++) { const easy = great && k < 2, last = kinds.slice(-2), ok = q => !(last.length === 2 && last.every(e => e === q)) && !(easy && !D.firm.includes(q)); if (!bag.some(ok)) bag.push(...shuf(all), ...(D.firm.length < 2 ? shuf(D.firm) : [])); let j = bag.findIndex(ok); if (!great && not && k === 0) { const e = bag.findIndex(q => ok(q) && q !== not[0]); if (e >= 0) j = e; } kinds.push(bag.splice(j, 1)[0]); } const miss = all.filter(q => !kinds.includes(q)); for (const q of miss) for (let k = great ? 2 : 0; k < n; k++) { const c = kinds[k]; if (kinds.filter(e => e === c).length > 1 && q !== kinds[k - 1] && q !== kinds[k + 1]) { kinds[k] = q; break; } } }
  const tricks = great ? new Set([2 + (n > 8 ? 1 : 0), rest + 1, n - (n > 7 ? 2 : 1)]) : new Set([1 + r.int(0, 1)]);
  for (let k = 0; k < n; k++) {
    if (k === rest) { lanes.push(lane('pads', { type: 'rest', rest: 1, v: 0, x: clamp(r.range(-3, 3), -3, 3) })); }
    const part = great ? k < 2 ? 'easy' : k >= n - 2 ? 'hard' : 'mid' : 'mid', main = kinds[k], firm = D.firm.includes(main), other = firm ? r.pick(D.rash) : r.pick(D.firm), root = TOUCH.has(main) && biome !== 'sunken' && part === 'mid' && k > 0 && k !== rest - 1 && lanes[lanes.length - 1].v && r() < .34 && !tricks.has(k + 1) && kinds[k + 1] !== 'whale';   // root: this row stays where it is
    dir = -dir; const sp = part === 'easy' ? lerp(.62, .80, r()) * v[0] : part === 'hard' ? lerp(.86, 1.0, r()) * v[1] : lerp(v[0], v[1], r.range(.25, .80)) * (great ? 1 : 1.10), w = root ? 0 : dir * clamp(sp * hard * (part === 'easy' ? 1 : at(D.speed, d)), part === 'easy' ? .6 : k === rest ? 2 : 1.35, 3.4); if (root) dir = -dir;
    lanes.push(lane(root ? 'pads' : 'float', { type: main, other, part, v: w, trick: tricks.has(k) && !root ? D.trick : null, meet: Math.abs(w - pv) })); pv = w;
  }
  const set = { type, n: lanes.length, drifts: n, lanes, i0: 0 }; lanes.forEach((l, k) => { l.set = set; l.k = k; }); return { set, kinds };
}

// ---------- ground that stays: a shelf with a rough, level top. Above water its sides go down into it; over a drop it hangs there, and tapers
function shelf(seed, hw, hd, deep, hang, rag, neat) {
  const P = [], I = [], T = [], n = hw > 3 ? 56 : 36, rim = a => { const c = Math.cos(a), s = Math.sin(a), e = neat ? 12 : 4.6, q = Math.pow(Math.pow(Math.abs(c), e) + Math.pow(Math.abs(s), e), -1 / e); return q * (1 - rag * (.5 + .5 * noise(c * 1.7 + seed, s * 1.7, seed * .37)) - rag * .4 * Math.abs(noise(c * 5 + seed, s * 5, 3))); };
  const R = neat ? [0, 1] : [.0, .22, .45, .66, .84, .96, 1.0], D = neat ? [[1, .22], [1, 3], [1, 5.6], [0, 5.6]] : hang ? [[1.03, .22], [.98, .7], [.86, 1.5], [.66, 2.6], [.42, 3.9], [.16, 5.2], [0, 5.6]] : [[1.05, .22], [1.14, .6], [1.26, 1.1], [1.42, 1.8], [1.55, 2.6]]; const ring = (k, y, w) => { for (let j = 0; j < n; j++) { const a = j / n * 6.28318, q = rim(a) * k, x = Math.cos(a) * hw * q, z = Math.sin(a) * hd * q; T.push(k + (w ? 1 : 0), j / n); if (neat) w *= .0001; P.push(x + w * noise(x * .9, y * 1.3, z * .9 + seed) * .5, y + (w ? w * .45 * noise(x * .7 + 9, z * .7, seed) : .035 * fbm(x * 1.1, z * 1.1, seed, 2) * (neat ? 0 : 1)) - (k > .95 && !w ? .03 : 0), z + w * noise(z * .9 + 5, y * 1.3, x * .9 + seed) * (hang ? .5 : .22)); } };
  for (const k of R) ring(k, 0, 0); for (const [k, y] of D) ring(k, -y / (hang ? 5.6 : 2.6) * deep, Math.min(1, y * .8)); const m = R.length + D.length; for (let i = 0; i < m - 1; i++) for (let j = 0; j < n; j++) { const a = i * n + j, b = i * n + (j + 1) % n; I.push(a, b, a + n, b, b + n, a + n); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(T, 2)); g.setAttribute('aK', new THREE.BufferAttribute(new Uint8Array(P.length / 3 * 2).fill(190), 2, true)); g.setIndex(I); g.computeVertexNormals(); return g;
}

// ---------- many of a kind, drawn together. Every platform keeps a small model of its own that is never drawn; where its parts are is copied from there into one batch for each part
// a shape for far away: whatever lies within c metres of each other becomes one point
function lighter(g, c) {
  const P = g.attributes.position, N = g.attributes.normal, n = P.count, at = new Map(), own = new Map(), sum = [], from = [], to = new Uint32Array(n), I = []; for (let i = 0; i < n; i++) {
    const k = Math.round(P.getX(i) / c) + ',' + Math.round(P.getY(i) / c) + ',' + Math.round(P.getZ(i) / c), x = N.getX(i), y = N.getY(i), z = N.getZ(i), a = Math.abs(x), b = Math.abs(y), d = Math.abs(z), f = k + (b >= a && b >= d ? y > 0 ? 'u' : 'd' : a >= d ? x > 0 ? 'r' : 'l' : z > 0 ? 'f' : 'b'); let s = at.get(k); if (!s) at.set(k, s = [0, 0, 0, 0]); s[0] += P.getX(i); s[1] += P.getY(i); s[2] += P.getZ(i); s[3]++; let q = own.get(f); if (q === undefined) { own.set(f, q = from.length); from.push(i); sum.push(s); } to[i] = q; }
  const m = g.index ? g.index.count : n, w = i => to[g.index ? g.index.getX(i) : i]; for (let i = 0; i < m; i += 3) { const a = w(i), b = w(i + 1), d = w(i + 2); if (sum[a] !== sum[b] && sum[b] !== sum[d] && sum[a] !== sum[d]) I.push(a, b, d); }
  const o = new THREE.BufferGeometry(); for (const k in g.attributes) { const A = g.attributes[k], q = A.itemSize, T = new A.array.constructor(from.length * q); from.forEach((v, i) => { for (let e = 0; e < q; e++) T[i * q + e] = A.array[v * q + e]; }); o.setAttribute(k, new THREE.BufferAttribute(T, q, A.normalized)); } const Q = o.attributes.position; sum.forEach((s, i) => Q.setXYZ(i, s[0] / s[3], s[1] / s[3], s[2] / s[3])); o.setIndex(I); return o;
}
const SHADE = 26;   // no shadow of its own for anything farther off than this
class Herd {
  constructor(S, list) {
    this.S = S; this.list = list; const B = this.b = new Map(); for (const p of list) { const all = []; p.o.traverse(m => { if (m.isMesh) all.push(m); }); if (all.some(m => m.material.isShaderMaterial && !/USE_INSTANCING/.test(m.material.vertexShader))) { p.solo = 1; S.group.add(p.o); continue; }
      p.parts = all.map(m => { const k = m.geometry.uuid + m.material.uuid; let b = B.get(k); if (!b) B.set(k, b = { g: m.geometry, m, n: 0 }); b.n++; return [m, b]; }); }
  }
  *ready() { const { S, b: B } = this; for (const { g } of B.values()) if (!LIGHT.has(g) && (g.index ? g.index.count : g.attributes.position.count) > 1000 && !g.attributes.position.isInterleavedBufferAttribute) { g.boundingSphere || g.computeBoundingSphere(); LIGHT.set(g, lighter(g, g.boundingSphere.radius * .095)); yield; }
    for (const b of B.values()) b.im = [b.g, LIGHT.get(b.g)].map(g => { if (!g) return null; const o = new THREE.InstancedMesh(g, b.m.material, b.n); o.castShadow = b.m.castShadow; o.receiveShadow = true; o.renderOrder = b.m.renderOrder; o.layers.mask = b.m.layers.mask; o.frustumCulled = false; o.instanceMatrix.setUsage(THREE.DynamicDrawUsage); o.shade = 0; o.onBeforeShadow = () => { o.all = o.count; o.count = o.shade; }; o.onAfterShadow = () => { o.count = o.all; }; S.group.add(o); return o; }), b.at = (9 + (b.g.boundingSphere || (b.g.computeBoundingSphere(), b.g.boundingSphere)).radius * 2.2);
  }
  draw(pz) { const { S, b: B } = this, e = S.eye, px = S.px || 0, q = .35 + .65 * (S.detail ?? 1), far = []; for (const b of B.values()) { if (!b.im) return; b.c = [0, 0]; }
    const put = (p, dz) => { p.o.updateMatrixWorld(true); for (const [m, b] of p.parts) { let o = m; while (o !== p.o && o.visible) o = o.parent; if (!o.visible || m.matrixWorld.elements[0] === 0 && m.matrixWorld.elements[1] === 0 && m.matrixWorld.elements[2] === 0) continue; const k = b.im[1] && dz > b.at * q ? 1 : 0; b.im[k].setMatrixAt(b.c[k]++, m.matrixWorld); } };
    for (const p of this.list) { if (!p.o.visible) continue; const dx = p.x - px, dz = p.z - pz; if (e) { const f = dx * e.x + dz * e.z; if (f < -6 || Math.abs(dx * e.z - dz * e.x) > f * 1.95 + 8 + p.hw) { if (p.solo) p.o.visible = false; continue; } } if (p.solo) continue; const d = Math.hypot(dx, dz); if (d < SHADE) put(p, d); else far.push(p, d); }
    for (const b of B.values()) b.im.forEach((o, k) => { if (o) o.shade = b.c[k]; }); for (let i = 0; i < far.length; i += 2) put(far[i], far[i + 1]);
    for (const b of B.values()) b.im.forEach((o, k) => { if (!o) return; o.count = b.c[k]; o.visible = o.count > 0; if (o.visible) o.instanceMatrix.needsUpdate = true; }); }
}

// ---------- the rows
const HALF = 62, EDGE = 54, GIVE = { jungle: 1.8, desert: 1.8, ocean: 1.8, space: 9 };   // they come and go this far out to either side; how far something sinks when it gives way
const PART = { easy: [1.22, 1.4, 2.2, .30], mid: [1, 2.3, 3.6, .85], hard: [.86, 2.7, 4.2, .72] };   // size, the gaps between them, how many of the other kind
const BEAT = { edge: 7.6, surge: 9.5, ripple: 5.4, lapse: 8.2, swell: 15 };
const make = (S, P, r, l, type, size) => { const p = P[type](r, S.biome, size); if (size !== 1 && !p.sized) { const g = new THREE.Group(); g.add(...p.o.children); g.scale.set(size, 1, size); p.o.add(g); p.hw *= size; p.hd = Math.min(1.5, p.hd * size); } Object.assign(p, { ph: r() * 6.28, dip: 0, dv: 0, x: 0, top: 0, z: l.z, dx: 0, size, type, lane: type === l.type ? l : Object.assign(Object.create(l), { type }) }); p.o.position.z = l.z; if (p.face) p.o.rotation.y = l.v * p.face > 0 ? Math.PI : 0; if (TOUCH.has(type)) { p.sink = Math.max(p.sink, 2.1 - S.d * .2); p.held = p.sunk = p.rest = 0; } return p; };
function row(S, l, P, r) {
  const D = DRIFT[S.biome], [big, g0, g1, mix] = PART[l.part], size = big * (l.part === 'easy' ? 1 : at(D.size, S.d)), firm = D.firm.includes(l.type) ? l.type : l.other, rash = firm === l.type ? l.other === 'whale' && l.meet < 3.6 ? 'float' : l.other : l.type, grow = l.part === 'easy' ? 1 : 1 + S.d * .10, gap = () => r.range(g0, g1) * grow, most = (2.0 * Math.max(l.meet, .9) + 1.8) * (l.trick === 'edge' ? .4 : l.trick === 'lapse' ? .46 : rash === 'whale' ? .6 : 1) * (l.k && !S.lane(l.i - 1).v ? .75 : 1), still = !l.v;   // most: no more than this between two you can trust, so that one is never far off
   let x = still ? -24 : 0, end = still ? 24 : HALF * 2, since = 0, last = 0, turn = 0;
  const put = (type, g) => { const p = make(S, P, r, l, type, size * r.range(.95, 1.05)); x += g; p.off = x + p.hw; x += p.hw * 2; l.items.push(p); return p; };
  while (x < end || turn % 2) { if (still) { const p = put(l.items.length % 3 === 1 ? firm : rash, Math.min(gap(), most)); if (p.sub) p.sub = 0; continue; }
    if (last !== 2 && l.items.length && r() < (rash === l.type ? 1 : mix)) { const g = Math.min(gap(), most * .36), p = put(rash, g); last = 2; since = g + p.hw * 2; } else { const g = Math.min(gap(), Math.max(g0 * .7, most - since)), p = put(firm, last === 2 ? g : Math.min(g, most)); last = 1; since = 0; if (l.trick && l.trick !== 'swell' && l.trick !== 'surge' && turn++ % 2 === 0) TRICK[l.trick].set?.(S, p, r, P, l); } }
  l.span = still ? 0 : x + Math.min(gap(), most); for (const p of l.items) l.boxes.push(...(p.boxes || [p]));
}
// how a row goes by. Where everything is follows from the time alone, apart from what the player's weight does to it
function pass(S, l, t, dt, near) {
  const b = S.biome, sea = b === 'ocean', h = l.span / 2, dir = Math.sign(l.v), push = l.trick === 'surge' ? TRICK.surge.at(S, l, t, dt, near) : 0;
  for (const p of l.items) { let e = 1; if (l.v) { const nx = ((p.off + l.v * t + dir * push) % l.span + l.span) % l.span - h; p.dx = Math.abs(nx - p.x) < 2 ? nx - p.x : 0; p.x = nx; e = smooth(EDGE + 6, EDGE - 4, Math.abs(nx)); } else { p.x = p.off; p.dx = 0; } p.o.visible = e > .01 && !(p.sunk >= .99); p.gone = e < .5 || p.sunk > .55; if (e <= .01) { if (p.boxes) for (const q of p.boxes) q.gone = true; continue; } const z = l.z; let sub = 0;
    if (p.sub) { const c = (t + p.ph * 2) % 9; sub = c < 5.4 ? 0 : c < 6.6 ? .06 * Math.sin(c * 34) * .5 : c < 7.4 ? smooth(6.6, 7.4, c) : c < 8.2 ? 1 : smooth(9, 8.2, c); if (near && p.spout && c < .1 && dt) fx.soft.emit(6, { p: [p.x + 3.4 * dir, .9, z], vel: [0, 7, 0], vs: [.7, 1.4, .7], life: 1.2, size: .5, col: [1.2, 1.4, 1.4], g: -6, grow: 2.5 }); if (near && dt && c > 5.4 && c < 6.6 && Math.random() < .3) fx.soft.emit(2, { p: [p.x, S.med + .1, z], spread: [p.hw, .02, .9], vel: [0, .8, 0], vs: [.3, .4, .3], life: .5, size: .2, col: [1.2, 1.4, 1.4], g: -2 }); }
    let y = sea ? S.med + waveH(p.x, z, t) + (p.sink ? .3 : .12) : b === 'desert' && p.sink ? 0 : .035 * Math.sin(t * 1.4 + p.ph), jx = 0; if (p.hover) y += .09 * p.hover * Math.sin(t * 1.7 + p.ph);
    if (sea) { p.o.rotation.z = (waveH(p.x + 1.3, z, t) - waveH(p.x - 1.3, z, t)) / 2.6 * .8; p.o.rotation.x = -(waveH(p.x, z + 1, t) - waveH(p.x, z - 1, t)) / 2 * .7; } else p.o.rotation.z = .018 * Math.sin(t * 1.1 + p.ph);
    y -= sub * (p.spout ? 2.5 : 1.3); if (p.roll && p.trick !== 'turn') p.roll.rotation.x = .10 * Math.sin(t * .6 + p.ph);
    if (p.sink && !p.trick) { if (dt) { if (p.on) { p.held += dt; if (p.held > p.sink) p.sunk = Math.min(1, p.sunk + dt * 1.6); } else { p.held = 0; if (p.sunk > 0) { p.rest += dt; if (p.rest > 1.6) p.sunk = Math.max(0, p.sunk - dt * 1.2); if (!p.sunk) p.rest = 0; } } } if (p.on && p.held > p.sink * .42) jx = .035 * Math.sin(t * 46); y -= p.sunk * (GIVE[b] ?? S.def?.sink ?? 9); }
    if (p.up) y += p.up(p, t, dt, near) || 0; if (p.trick) y += TRICK[p.trick].go(S, p, t, dt, near, l) || 0; if (dt) { p.dv += (-p.dip * 90 - p.dv * 9) * dt; p.dip += p.dv * dt; } p.top = y + p.y - p.dip; p.o.position.set(p.x + jx + (p.jx || 0), y - p.dip, z); if (e < 1) { if (b === 'space' || p.hover || S.def) p.o.scale.setScalar(e); else p.o.position.y -= (1 - e) * 1.6; } else if (p.o.scale.x !== 1) p.o.scale.setScalar(1);
    if (p.boxes) for (const q of p.boxes) { q.x = p.x + q.at; q.dx = p.dx + (q.da || 0); q.top = p.top + (q.ty || 0); q.gone = p.gone || !!q.off; if (q.on && q.dv) { p.dv += q.dv; q.dv = 0; } else q.dv = 0; } }
}

// ---------- what is new in each world. All of them say so at least a second before anything happens
const say = (S, type, x, z) => S.events.push({ type, x, z }), box = (p, at, hw, o = {}) => ({ at, hw, hd: p.hd, x: 0, z: p.z, top: 0, dx: 0, dip: 0, dv: 0, lane: p.lane, o: p.o, on: false, gone: false, ...o });
const weight = (p, on, dt, wait, back) => { if (!dt) return p.h || 0; if (on) { p.h = (p.h || 0) + dt; p.away = 0; } else { p.away = (p.away || 0) + dt; if (p.away > wait) p.h = Math.max(0, Math.min(p.h || 0, back) - dt * 1.4); } return p.h || 0; };   // how long somebody has been standing there
const turns = (l, T, p) => (l.turns = (l.turns || 0) + 1) % 2 * T / 2 + p.ph * .12;   // one of any two neighbours can always be stood on
const WARN = 1.15;
let turned; const TH = .13; function* turning(P) { // the log that will not lie still: what it looks like from above at every angle it can have
  const d = P.log(rng(5), 'jungle', 1); turned = { crown: d.crown, maps: [] }; for (const s of [1, -1]) for (let k = 0; k < 10; k++) { turned.maps.push(relief(d.roll.geometry, m4(0, 0, 0, s * k * TH).multiply(m4(0, 0, 0, 0, 0, Math.PI / 2)), .8 + .2 * Math.min(1, k / 4))); if (k % 2) yield; }
}
const TRICK = {
  // The Drowned Wood: a bare, pale trunk. Stand on it and it creaks, shivers, and then turns over under you
  turn: { set(S, p, r, P, l) { const q = P.log(r, 'jungle', 1); p.o.clear(); p.o.add(...q.o.children); p.roll = q.roll; p.roll.material = S.pale ??= M({ roughness: .8 }, { tri: { wall: 'bark', s: 2.6, obj: 1, wet: 1, tint: 0xfff0d8, bump: .55 } }); Object.assign(p, { trick: 'turn', hw: q.hw, th: 0, om: 0, d: l.z % 2 < 0 ? 1 : -1, y: .07, hd: q.hd + .1 }); p.wood = (x, z) => { const k = Math.min(9, Math.round(Math.abs(p.th) / TH)), h = turned.maps[(p.th < 0 ? 10 : 0) + k].at(x - p.x, z - p.z); return h < -90 ? -99 : p.o.position.y + .07 - turned.crown + h; }; },
    go(S, p, t, dt, near) { const was = p.h || 0, h = weight(p, p.on, dt, .9, .5) - .35; if (dt && p.on && was - .35 <= 0 && h > 0) say(S, 'crCreak', p.x, p.z); if (h > WARN && p.on) { p.om = Math.min(1.0, p.om + dt * .75); p.th = clamp(p.th + p.d * p.om * dt, -1.17, 1.17); p.dz = Math.abs(p.th) < 1.16 ? p.d * p.om * .60 * dt : 0; } else { p.dz = 0; p.om = 0; if (!p.on && p.away > .9) p.th -= Math.sign(p.th) * Math.min(Math.abs(p.th), dt * .7); } const w = h > 0 && h < WARN + .2 && p.on ? .05 * Math.sin(h * 26) * Math.min(1, h * 2) : 0; p.roll.rotation.x = p.th + w; if (near && dt && p.on && h > 0) for (const e of [-1, 1]) fx.soft.emit(1, { p: [p.x, S.med + .1, p.z + e * .85], spread: [p.hw, .02, .12], vel: [0, 1.3, e * .5], vs: [.4, .5, .3], life: .6, size: .26, col: [1.2, 1.35, 1.15], g: -4 }); return 0; } },
  // The Bone Waste: the slab trembles, and then the end you stand on goes down
  tip: { set(S, p) { Object.assign(p, { trick: 'tip', a: 0, low: 0, dd: 0 }); p.wood = (x, z) => p.top + (x - p.x) * Math.tan(p.a); },
    go(S, p, t, dt, near) { const was = p.h || 0, h = weight(p, p.on, dt, 1.0, .5) - .35, P = S.pl; if (dt && p.on && was - .35 <= 0 && h > 0) say(S, 'crSand', p.x, p.z); if (p.on && P) p.dd = clamp((P.x - p.x) / p.hw * 1.3, -1, 1); const q = clamp((h - WARN) / 2.3); if (dt) { p.a += ((h > WARN ? -.40 * q * p.dd : 0) - p.a) * Math.min(1, dt * 4); p.low += ((h > WARN ? .30 * q + .75 * q * q : 0) - p.low) * Math.min(1, dt * 5); } p.jx = h > 0 && p.on ? .025 * Math.sin(t * 52) : 0; p.o.rotation.z = p.a; if (near && dt && h > 0 && p.on && Math.random() < .7) fx.soft.emit(1, { p: [p.x + p.dd * p.hw, .05, p.z], spread: [.8, .05, 1.1], vel: [0, .7, 0], vs: [.6, .4, .6], life: 1, size: .4, col: [1.1, .56, .32], g: -2, grow: 2 }); return -p.low; } },
  // The Black Tide: one wave, higher than the rest, that runs along a single row and lifts all there is in it
  swell: { at(S, l, t, dt, pz) { const R = rogue.v[l.wave], T = BEAT.swell, D = 150, d = -Math.sign(l.v) || 1, u = (t + l.i * 2.7) % T / T, x = d * (u * D - D / 2); R.set(x, l.z, Math.abs(l.z - pz) < 90 ? 1.75 * smooth(0, .12, u) * smooth(1, .88, u) : 0, 4.6); if (!dt || Math.abs(l.z - pz) > 24) return; const px = S.pl?.x || 0, s = (px - x) * d / (D / T); if (s < 3.1 && l.ws >= 3.1) say(S, 'crRogue', x * .4 + px * .6, l.z); l.ws = s; for (let i = 0; i < 3; i++) { const q = (Math.random() - .5) * 6; fx.soft.emit(1, { p: [x + d * 1.0, S.med + 1.7 * Math.exp(-q * q / 11.5), l.z + q], spread: [.5, .1, .5], vel: [d * 7, 1.4, 0], vs: [1, .7, .8], life: .8, size: .42, col: [1.9, 2.2, 2.2], g: -5, grow: 2 }); } } },
  // The Hollow Orbit: a cracked rock. The crack lights up, and then there are two of them
  split: { set(S, p, r, P) { const K = A.halves ??= halves(A.asteroid[0]), g = new THREE.Group(), s = [-1, 1].map((d, i) => { const h = new THREE.Group(), m = new THREE.Mesh(K[i], MAT3().rock), f = new THREE.Mesh(A.crackG ??= new THREE.CircleGeometry(1, 14), MAT3().hot); m.position.y = -.47; m.castShadow = m.receiveShadow = true; f.rotation.y = -d * Math.PI / 2; f.scale.set(1.02, .42, 1); f.position.set(d * .03, -.42, 0); h.add(m, f); g.add(h); return h; }), c = new THREE.Mesh(A.crackL ??= crackLine(), MAT3().hot); g.add(c); p.o.clear(); p.o.add(g); Object.assign(p, { trick: 'split', hw: 1.9, hd: 1.25, y: 0, s, c, off2: 0 }); p.boxes = [-1, 1].map(d => box(p, d * .95, .95, { d })); },
    go(S, p, t, dt, near) { const on = p.boxes.some(q => q.on), was = p.h || 0, h = weight(p, on, dt, 2.2, .4) - .30; if (dt && on && was - .30 <= 0 && h > 0) say(S, 'crCrack', p.x, p.z); const k = clamp(h / WARN), a = 1.35 * smooth(WARN, WARN + .75, h), da = dt ? a - p.off2 : 0; if (p.off2 < .02 && a >= .02) say(S, 'crBurst', p.x, p.z); p.off2 = a; p.c.visible = h > 0 && a < .3; p.c.scale.set(.25 + k * 1.5, 1, 1); p.s.forEach((o, i) => { const d = i ? 1 : -1; o.position.x = d * a; o.rotation.z = -d * .10 * clamp(a); o.children[1].visible = h > 0; }); p.boxes.forEach(q => { q.at = q.d * (.95 + a); q.da = q.d * da; }); if (near && dt && h > 0 && a < .2 && Math.random() < .5) fx.add.emit(1, { p: [p.x, .05, p.z + (Math.random() - .5) * 2.2], vel: [0, 1.1, 0], vs: [.3, .5, .3], life: .6, size: .05, col: [1.2, 1.6, 7], g: 0 }); return 0; } },
  // The Crimson Ascent: a sword that remembers what it is. It rings, and then stands on its edge for a while
  edge: { set(S, p, r, P, l) { Object.assign(p, { trick: 'edge', c0: turns(l, BEAT.edge, p) }); },
    go(S, p, t, dt, near) { const T = BEAT.edge, c = (t + p.c0) % T, w = c > 4.3 && c < 5.6, a = c < 5.6 ? 0 : c < 5.95 ? smooth(5.6, 5.95, c) : c < 7.0 ? 1 : smooth(T, 7.0, c); if (dt && near && w && !p.w && Math.abs(p.x) < 22) say(S, 'crRing', p.x, p.z); p.w = w; p.gone = p.gone || a > .28; p.o.rotation.x = w ? .07 * Math.sin(t * 38) : a * Math.PI / 2 * Math.sign(p.lane.v); if (near && dt && w && Math.random() < .9) fx.add.emit(2, { p: [p.x, .08, p.z], spread: [p.hw * .9, .04, .5], vel: [0, .9, 0], vs: [.5, .5, .5], life: .5, size: .06, col: [7, 1.6, .5], g: -2 }); return 0; } },
  // The Temple Below: a current that comes through one row and takes it along
  surge: { at(S, l, t, dt, near) { const T = BEAT.surge, k = (t + l.i * 1.9) / T, n = Math.floor(k), c = (k - n) * T, J = 4.8, w = c > T - 1.3; l.rush = c > T - .7 || c < 1.3; if (dt && near && w && !l.w) say(S, 'crSurge', S.pl?.x || 0, l.z); l.w = w; if (dt && near && (w || c < 1.7)) { const d = Math.sign(l.v), q = Math.abs(l.z - (S.pl?.z || 0)) < 16, px = S.pl?.x || 0; for (let i = 0; i < (q ? w ? 7 : 12 : 1); i++) fx.add.emit(1, { p: [px + (Math.random() - .5) * 30 - d * 5, .1 + Math.random() * 1.3, l.z + (Math.random() - .5) * 3.0], vel: [d * (w ? 4 : 13), .1, 0], vs: [.8, .25, .3], life: .8, size: .10, col: [.5, 2.4, 2.9], g: 0, stretch: w ? .30 : .16 }); if (q && Math.random() < .6) fx.soft.emit(1, { p: [px + (Math.random() - .5) * 24 - d * 6, -.5 + Math.random() * .7, l.z + (Math.random() - .5) * 2], vel: [d * (w ? 3 : 9), .2, 0], vs: [.8, .3, .4], life: 1.1, size: .55, col: [.20, .55, .62], g: 0, grow: 2 }); } return J * (n % 4096 + smooth(0, 1.7, c)); } },
  // The Endless Loom: something crawls along underneath, and what stands on the rug is thrown
  ripple: { set(S, p) { const m = p.o.getObjectByProperty('isMesh', true), q = new THREE.Mesh(A.lump ??= lump(), m.material); q.castShadow = true; p.o.add(q); Object.assign(p, { trick: 'ripple', q, c0: p.ph * 2 }); },
    go(S, p, t, dt, near) { const T = BEAT.ripple, c = (t + p.c0) % T, d = Math.sign(p.lane.v), w = c < 1.35, go = c >= 1.35 && c < 2.55, f = go ? (c - 1.35) / 1.2 : 0, P = S.pl, round = p.type === 'button', e = round ? .34 : .84, x = d * p.hw * e * (2 * f - 1); if (dt && near && w && !p.w && Math.abs(p.x) < 22) say(S, 'crRip', p.x, p.z); p.w = w; p.q.visible = w || go; p.q.position.set(x + (w ? .05 * Math.sin(t * 19) : 0), .02, 0); p.q.scale.set(round ? .8 * p.size : 1, (w ? .55 * smooth(0, .5, c) * (1 + .18 * Math.sin(t * 13)) : smooth(1.02, .9, f)) + .001, p.size * (round ? .82 : 1)); if (dt && go && p.on && P && P.ground && !P.dead && Math.abs(P.x - p.x - x) < .55) { P.leave(); P.vy = 6.6; P.air = 0; P.jumped = false; p.dv += 2; say(S, 'crToss', p.x, p.z); } return 0; } },
  // The Dead Signal: a plate that loses its signal from behind, one piece after another
  lapse: { set(S, p, r, P, l) { const n = 5, w = 2.24 * at(DRIFT.grid.size, S.d), d = Math.sign(l.v), g = new THREE.Group(); p.s = []; for (let i = 0; i < n; i++) { const q = P.plate().o; q.scale.set(w * 2 / n / 3.9 * .96, 1, p.hd / 1.2); q.position.x = -w + (i + .5) * w * 2 / n; g.add(q); p.s.push(q); } p.o.clear(); p.o.add(g); Object.assign(p, { trick: 'lapse', hw: w, c0: turns(l, BEAT.lapse, p) }); p.boxes = p.s.map((q, i) => box(p, q.position.x, w / n, { k: d > 0 ? i : n - 1 - i })); },
    go(S, p, t, dt, near) { const T = BEAT.lapse, c = (t + p.c0) % T, w = c > 4.2 && c < 5.5; if (dt && near && w && !p.w && Math.abs(p.x) < 22) say(S, 'crLapse', p.x, p.z); p.w = w; p.boxes.forEach((q, i) => { const a = 5.5 + q.k * .30, off = q.k < 4 && c > a && c < T - .5, s = p.s[i]; q.off = off; s.visible = !off; s.position.y = w && q.k < 4 ? .05 * Math.sin(t * 24 + q.k * 1.7) * smooth(4.2, 4.8, c) : 0; if (near && dt && !off && c > a - .06 && c <= a) fx.add.emit(6, { p: [p.x + q.at, .05, p.z], spread: [.3, .05, 1], vel: [0, .6, 0], vs: [1, .8, 1], life: .6, size: .05, col: [.4, 2.2, 3.0], g: -2 }); }); return 0; } },
};
let M3; const MAT3 = () => M3 ??= { rock: M({ roughness: 1 }, { tri: { wall: 'regolith', s: 2.6, obj: 1, bump: 1.5, tint: 0xb9b2c4 } }), hot: M({ color: 0, emissive: 0x6a7cff, emissiveIntensity: 5, side: THREE.DoubleSide }) };
function halves(g) { const q = g.index ? g.toNonIndexed() : g, P = q.attributes.position, N = q.attributes.normal, out = [[[], []], [[], []]]; for (let i = 0; i < P.count; i += 3) { const x = (P.getX(i) + P.getX(i + 1) + P.getX(i + 2)) / 3, z = (P.getZ(i) + P.getZ(i + 1) + P.getZ(i + 2)) / 3, o = out[x > .10 * Math.sin(z * 5) ? 1 : 0]; for (let k = i; k < i + 3; k++) { o[0].push(P.getX(k), P.getY(k), P.getZ(k)); o[1].push(N.getX(k), N.getY(k), N.getZ(k)); } } return out.map(([p, n]) => { const h = new THREE.BufferGeometry(); h.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); h.setAttribute('normal', new THREE.Float32BufferAttribute(n, 3)); return h; }); }
function crackLine() { const P = [], I = []; for (let i = 0; i <= 16; i++) { const u = i / 16, z = (u - .5) * 2.3, x = .10 * Math.sin(z * 5), w = .035 * Math.sin(u * Math.PI) + .006; P.push(x - w, .03, z, x + w, .03, z); if (i < 16) I.push(i * 2, i * 2 + 2, i * 2 + 1, i * 2 + 1, i * 2 + 2, i * 2 + 3); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals(); return g; }
function lump() { const g = new THREE.PlaneGeometry(1.5, 2.5, 18, 8).rotateX(-Math.PI / 2), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i), q = Math.abs(z) / 1.25; const h = Math.pow(Math.max(0, Math.cos(x / .75 * Math.PI / 2)), 1.4); p.setY(i, .46 * h * (1 - .35 * q * q) - .07 * (1 - h) ** 6); p.setZ(i, z * Math.sqrt(1 - .86 * (x / .75) ** 2)); } g.computeVertexNormals(); return g; }

// ---------- the one place that stays where it is, with smaller stones to either side of it for whoever comes off course
const STILL = { jungle: { mat: () => MAT.mossRock, y: .10 }, desert: { mat: () => MAT.sandstone, y: .08 }, ocean: { mat: () => MAT.seaGiant, y: .22 }, space: { mat: () => MAT.regolith, y: 0, hang: 4.6 } };
function shelves(S) { const b = S.biome; return A['shelf' + b] ??= (() => { const K = STILL[b] || S.def.still, sea = b === 'ocean' ? 1.9 : 0, one = (seed, hw, hd, deep, rag) => { const geo = shelf(seed, hw, hd, deep + sea, !!K.hang, K.neat ? 0 : rag, K.neat); return { as: asset([{ geo, mat: K.mat() }], { far: null }), shape: relief(geo, m4(), .2), hw }; }; return { y: K.y, big: one(7, 6.5, 1.8, K.hang || 2.2, .09), small: [0, 1, 2].map(i => one(11 + i * 3, 1.35, 1.18, (K.hang || 2.2) * .6, .11)) }; })(); }
function* haven(S, l, sc, r, v) {
  const K = shelves(S), lay = (q, x, turn) => { const m = m4(x, K.y, l.z, 0, turn ? Math.PI : 0, 0), f = turn ? -1 : 1; sc.add(q.as, m); const b = { x, z: l.z, hw: q.shape.hw, hd: q.shape.hd, top: K.y + q.shape.top, still: 1, wood: (X, Z) => { const h = q.shape.at((X - x) * f, (Z - l.z) * f); return h < -90 ? -99 : h + K.y; } }; l.boxes.push(b); return b; };
  lay(K.big, l.x, r() < .5); yield; const most = 2.2 * Math.max(Math.abs(v), .8) + 1.4; for (const s of [-1, 1]) for (let x = l.x + s * 6.2; Math.abs(x) < 23;) { x += s * (Math.min(r.range(1.5, 3.0), most) + 1.35); lay(r.pick(K.small), x, r() < .5); x += s * 1.35; }
  S.prop(sc, S.def?.lamp || 'brazier', l.x + r.sign() * 5.0, l.z + .1, l, r);   // at the very end, out of the way
}

// ---------- a whole crossing, with everything in it that moves
export const lay = P => function* (S, s, sc) {
  const r = rng((S.seed * 43 + s.i0 * 17 + 311) >>> 0); if (S.biome === 'jungle' && !turned) yield* turning(P); let v = 0; const list = [];
  for (const l of s.lanes) { if (l.rest) yield* haven(S, l, sc, r, v); else { row(S, l, P, r); list.push(...l.items); v = l.v; } yield; }
  s.lanes.filter(l => l.trick === 'swell').forEach((l, k) => { l.wave = s.type === 'great' ? k : 3; S.own.push({ dispose() { rogue.v[l.wave].z = 0; } }); });
  const herd = s.herd = new Herd(S, list); S.own.push({ dispose() { s.herd = null; } }); yield* herd.ready(); yield;
  s.up = (t, dt, pz) => { for (const l of s.lanes) { if (l.rest) continue; if (l.trick === 'swell') TRICK.swell.at(S, l, t, dt, pz); pass(S, l, t, dt, Math.abs(l.z - pz) < 42); } herd.draw(pz); };
  // what is behind you gives you the time it takes: a row about every two seconds, and a while to stand still in the middle
  s.pace = s.type === 'great' ? 1.35 + .16 * S.d : 1.6 + .2 * S.d;
};
// the crossing a place belongs to, if any
export const over = (S, z) => { const l = S.lane(Math.round(-z / L)); return l?.set?.drifts ? l.set : null; };

// ---------- the warnings
export const HEARD = { crCreak: [26, .1], crSand: [24, .1], crRogue: [60, .5], crCrack: [26, .25], crBurst: [26, .6], crRing: [24, 0], crSurge: [60, .3], crRip: [22, 0], crToss: [14, .5], crLapse: [22, 0] };
export const WARNS = ['crCreak', 'crSand', 'crRogue', 'crCrack', 'crRing', 'crSurge', 'crRip', 'crLapse'];
export const SOUNDS = {
  crCreak(v, p) { this.tone(92, 61, .55, .34 * v, 'sawtooth', 1, 0, .10, p); this.tone(141, 88, .42, .22 * v, 'sawtooth', 1, .30, .08, p); for (let i = 0; i < 6; i++) this.hiss(1500 - i * 140, 700, .035, .34 * v, 5, 1, .002, p, .05 + i * (.07 + Math.random() * .05)); },
  crSand(v, p) { this.hiss(420, 1500, 1.1, .46 * v, .8, 1, .3, p); this.tone(54, 41, 1.0, .46 * v, 'triangle', 1, 0, .2, p); },
  crRogue(v, p) { this.hiss(70, 260, 2.6, .9 * v, .6, 2, 1.5, p); this.tone(43, 31, 2.6, .42 * v, 'sine', 2, 0, 1.2, p); this.hiss(900, 2600, 1.4, .20 * v, .6, 2, 1.0, p, 1.2); },
  crCrack(v, p) { for (let i = 0; i < 6; i++) this.hiss(3100 - i * 330, 1000, .045, .34 * v, 2.4, 1, .001, p, i * .12 + Math.random() * .05); this.tone(310, 620, 1.1, .10 * v, 'sine', 2, 0, .6, p); },
  crBurst(v, p) { this.tone(120, 38, .5, .75 * v, 'sine', 2, 0, .003, p); this.hiss(2400, 300, .35, .5 * v, .7, 1, .002, p); },
  crRing(v, p) { for (const [f, g] of [[1180, .11], [1772, .07], [2636, .05], [3391, .03]]) this.tone(f, f * .996, 1.5, g * v, 'sine', 2, 0, .004, p); this.hiss(5200, 3400, .3, .10 * v, 6, 1, .002, p); },
  crSurge(v) { this.hiss(120, 520, 1.9, .7 * v, .6, 2, 1.1); this.tone(36, 58, 1.8, .42 * v, 'sine', 2, 0, .9); },
  crRip(v, p) { for (let i = 0; i < 7; i++) this.hiss(620 + i * 60, 380, .05, .36 * v, 1.6, 1, .006, p, i * .14); this.tone(74, 96, 1.0, .20 * v, 'triangle', 1, 0, .4, p); },
  crToss(v, p) { this.tone(95, 210, .22, .55 * v, 'triangle', 1, 0, .004, p); this.hiss(500, 1500, .2, .4 * v, .8, 1, .004, p); },
  crLapse(v, p) { for (let i = 0; i < 4; i++) { this.tone(880 - i * 120, 660 - i * 120, .09, .12 * v, 'square', 1, i * .28, .003, p); this.hiss(3800, 2500, .05, .16 * v, 3, 1, .002, p, i * .28 + .05); } },
};
