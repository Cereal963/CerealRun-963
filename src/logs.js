// Fallen trees of The Drowned Wood: the ones that drift, the one that bridges the drop, the ones that lie across the path. What holds you is read off the shape you see, so wood is solid exactly where there is wood.
import { THREE, M, at, asset, m4, rng, noise, fbm, clamp } from './core.js';
import { MAT } from './assets.js';

// ---------- a trunk along y whose +x side lies uppermost, worn flat by feet and weather. It ends where it says it does: rings square to its length, broken ends that never reach past them
function bole(len, R, o) {
  const { nu, nv, flat, seed, bend = .03, rag = .10, hollow = .5, wide = 1 } = o, P = [], I = [], w = nv, r = rng(seed * 31 + 7), ring = (y, k, dy) => { for (let j = 0; j < nv; j++) { const a = j / nv * Math.PI * 2, c = Math.cos(a), s = Math.sin(a), t = y / len + .5, q = R * (1 + .045 * Math.sin(a * 3 + seed + t * 3) + .085 * fbm(y * .6 + seed, c * 1.3, s * 1.3, 3)) * k; let x = c * q; if (x > flat * k) x = flat * k + (x - flat * k) * .20; P.push(x + bend * Math.sin(t * 7 + seed), y + dy(a), s * q * wide + bend * 1.4 * Math.sin(t * 5 + seed * 2)); } };
  const torn = (e, n) => a => -e * rag * (.5 + .5 * noise(Math.cos(a) * 2.6 + seed + n, Math.sin(a) * 2.6, e * 3) + .45 * Math.abs(Math.sin(a * 5 + seed * e)));
  ring(-len / 2 + hollow * .9, .42, a => .15 * noise(Math.cos(a) * 2, Math.sin(a) * 2, seed)); ring(-len / 2 + hollow * .45, .74, a => .10 * noise(Math.cos(a) * 3, Math.sin(a) * 3, seed)); ring(-len / 2, .93, torn(-1, 0)); for (let i = 0; i <= nu; i++) { const u = i / nu, y = (u - .5) * (len - rag * 2.6); ring(y, 1, () => 0); } ring(len / 2, .93, torn(1, 4)); ring(len / 2 - hollow * .45, .74, a => .10 * noise(Math.cos(a) * 3, Math.sin(a) * 3, seed + 5)); ring(len / 2 - hollow * .9, .42, a => .15 * noise(Math.cos(a) * 2, Math.sin(a) * 2, seed + 5));
  const n = P.length / 3 / w; for (let i = 0; i < n - 1; i++) for (let j = 0; j < w; j++) { const a = i * w + j, b = i * w + (j + 1) % w; I.push(a, a + w, b, b, a + w, b + w); } for (const [e, y] of [[0, -len / 2 + hollow], [n - 1, len / 2 - hollow]]) { const c = P.length / 3; P.push(0, y, 0); for (let j = 0; j < w; j++) { const a = e * w + j, b = e * w + (j + 1) % w; e ? I.push(c, b, a) : I.push(c, a, b); } }
  for (let i = 0; i < (o.stubs || 0); i++) { const y = r.range(-.38, .38) * len, a = (i % 2 ? 1 : -1) * r.range(1.75, 2.5), g = new THREE.CylinderGeometry(R * .09, R * .20, R * .8, 7).translate(0, R * 1.05, 0), v = new THREE.Vector3(), c = P.length / 3, m = new THREE.Matrix4().makeRotationY(a).multiply(new THREE.Matrix4().makeRotationZ(-Math.PI / 2)); for (let k = 0; k < g.attributes.position.count; k++) { v.fromBufferAttribute(g.attributes.position, k).applyMatrix4(m); P.push(v.x, v.y * .6 + y, v.z); } for (const k of g.index.array) I.push(k + c); }   // what is left of its branches, along the sides and underneath where no one can trip on them
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals(); g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(P.length / 3 * 2), 2)); return g;
}

// ---------- the same trunk seen from straight above, in squares of 5 cm: how high the wood is there, or nothing. m: how it lies. Anything more than `side` below its crown is the side of it
const CELL = .05, now = it => { let q; do q = it.next(); while (!q.done); return q.value; };
export const relief = (g, m, side) => now(trace(g, m, side));
function* trace(g, m, side) {   // the long ones in pieces, because they are made while somebody is running
  const p = g.attributes.position, I = g.index.array, n = p.count, q = new Float32Array(n * 3), v = new THREE.Vector3(); let x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9, hi = -1e9; for (let i = 0; i < n; i++) { v.fromBufferAttribute(p, i).applyMatrix4(m); v.toArray(q, i * 3); x0 = Math.min(x0, v.x); x1 = Math.max(x1, v.x); z0 = Math.min(z0, v.z); z1 = Math.max(z1, v.z); hi = Math.max(hi, v.y); }
  x0 -= CELL; x1 += CELL; z0 -= CELL; z1 += CELL; const nx = Math.ceil((x1 - x0) / CELL), nz = Math.ceil((z1 - z0) / CELL), top = new Float32Array(nx * nz).fill(-99);
  for (let i = 0; i < I.length; i += 3) { if (i % 3600 === 3597) yield; const a = I[i] * 3, b = I[i + 1] * 3, c = I[i + 2] * 3, ax = q[a], az = q[a + 2], bx = q[b], bz = q[b + 2], cx = q[c], cz = q[c + 2], d = (bz - cz) * (ax - cx) + (cx - bx) * (az - cz); if (Math.abs(d) < 1e-9) continue; const e = (w, lo) => clamp(Math.round((w - lo) / CELL - .5), 0, 1e6), k1 = Math.min(nx - 1, e(Math.max(ax, bx, cx), x0)), j1 = Math.min(nz - 1, e(Math.max(az, bz, cz), z0));
    for (let j = e(Math.min(az, bz, cz), z0); j <= j1; j++) for (let k = e(Math.min(ax, bx, cx), x0); k <= k1; k++) { const x = x0 + (k + .5) * CELL - cx, z = z0 + (j + .5) * CELL - cz, s = ((bz - cz) * x + (cx - bx) * z) / d, t = ((cz - az) * x + (ax - cx) * z) / d, u = 1 - s - t; if (s < -1e-4 || t < -1e-4 || u < -1e-4) continue; const y = s * q[a + 1] + t * q[b + 1] + u * q[c + 1]; if (y > top[j * nx + k]) top[j * nx + k] = y; } }
  for (let i = 0; i < top.length; i++) if (top[i] < hi - side) top[i] = -99; { const t = top.slice(), of = (k, j) => k < 0 || j < 0 || k >= nx || j >= nz ? -99 : t[j * nx + k]; for (let j = 0, i = 0; j < nz; j++) for (let k = 0; k < nx; k++, i++) if (t[i] < -90) top[i] = Math.max(of(k - 1, j), of(k + 1, j), of(k, j - 1), of(k, j + 1)); }   // half a square more all round, so that no one slips down between the squares
  return { hw: Math.max(x1, -x0), hd: Math.max(z1, -z0), top: hi, at(x, z) { const f = (x - x0) / CELL - .5, h = (z - z0) / CELL - .5, k = Math.round(f), j = Math.round(h); if (k < 0 || j < 0 || k >= nx || j >= nz || top[j * nx + k] < -90) return -99; let s = 0, y = 0; const k0 = Math.floor(f), j0 = Math.floor(h); for (let b = 0; b < 2; b++) for (let a = 0; a < 2; a++) { const K = k0 + a, J = j0 + b, t = K < 0 || J < 0 || K >= nx || J >= nz ? -99 : top[J * nx + K]; if (t < -90) continue; const w = (a ? f - k0 : 1 - f + k0) * (b ? h - j0 : 1 - h + j0) + 1e-5; s += w; y += w * t; } return y / s; } };
}
const LAID = m4(0, 0, 0, 0, 0, Math.PI / 2), ALONG = m4(0, 0, 0, 0, Math.PI / 2).multiply(LAID);   // across the path, and along it

// ---------- the three of them. Each shape is made once
const K = {};
const drifts = () => K.drift ??= [4.5, 5.9, 7.5].map((len, i) => { const geo = bole(len, .66, { nu: Math.round(len * 3.4), nv: 24, flat: .47, wide: 1.27, seed: 70 + i, stubs: 4 }); return { geo, len, shape: relief(geo, LAID, .8) }; });
// one that floats: the group is what moves, the log rolls a little inside it. wood(x, z): how high it is there now
export function drift(r, mk, grp, foam, size) {   // size: 1 for the middle one
  const d = size ? drifts()[size < .93 ? 0 : size < 1.1 ? 1 : 2] : r.pick(drifts()), m = mk(d.geo, MAT.log), up = d.shape.top; m.rotation.z = Math.PI / 2; m.position.y = .07 - up; return { o: grp(m, foam(d.len / 2, .5, -.71)), hw: d.shape.hw, hd: d.shape.hd, y: .07, roll: m, crown: up, sized: 1,
    wood(x, z) { const a = this.roll.rotation.x, dx = x - this.x, dz = z - this.z, h = d.shape.at(dx, dz - up * a); return h < -90 ? -99 : this.top - up + h + dx * this.o.rotation.z - dz * a; } };
}
// the one over the drop, lying from z0 (near) to z1 (far)
export function* bridge(x, z0, z1, mk) {
  const len = +(z0 - z1).toFixed(2); K.span ??= new Map(); if (!K.span.has(len)) { const geo = bole(len, 1.34, { nu: Math.round(len * 2.6), nv: 34, flat: .93, wide: 1.08, seed: 11 + Math.round(len), bend: .045, rag: .16, hollow: 1.1 }); yield; K.span.set(len, { geo, shape: yield* trace(geo, ALONG, .75) }); yield; }
  const d = K.span.get(len), m = mk(d.geo, MAT.log), z = (z0 + z1) / 2, y = -d.shape.top + .02;
  m.rotation.set(0, Math.PI / 2, Math.PI / 2, 'YXZ'); m.position.set(x, y, z); return { m, box: { x, z, hw: d.shape.hw, hd: d.shape.hd, top: .02, wood: (X, Z) => { const h = d.shape.at(X - x, Z - z); return h < -90 ? -99 : h + y; } } };
}
// the one across the path: climb it or clear it
export function fallen(l, h, sc) {
  const d = K.fell ??= (() => { const geo = at(bole(30, .575, { nu: 84, nv: 18, flat: .44, seed: 5, bend: .035 }), 0, 0, 0, 0, 0, Math.PI / 2); return { shape: relief(geo, m4(), .22), as: asset([{ geo, mat: MAT.trunk2 ??= M({ roughness: 1 }, { tri: { wall: 'bark', top: 'moss', s: 1.8, ts: 1.6, lo: .5, hi: .9, topTint: 0xa8c870 } }) }]) }; })(), y = h + .02 - d.shape.top, tilt = .008;
  sc.add(d.as, m4(0, y, l.z, 0, 0, tilt)); return (X, Z) => { const q = d.shape.at(X, Z - l.z); return q < -90 ? -99 : q + y + X * tilt; };
}
// what is left standing. You stand inside the splinters, level with the heartwood
export function crown(b, geo, s, ry) { const d = relief(geo, m4(0, 0, 0, 0, ry, 0, s), 1.0 * s); delete b.disc; Object.assign(b, { hw: d.hw, hd: d.hd, wood: (x, z) => d.at(x - b.x, z - b.z) < -90 ? -99 : b.top }); }
