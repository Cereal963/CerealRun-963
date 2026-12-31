// Sculpting without clay: a solid is a function that says how far any point is from its surface. This finds that surface and dresses it with occlusion and worn edges, like the sculpted models have.
import { THREE, clamp, lerp } from './core.js';

// ---------- the pieces solids are made of
export const hyp = (a, b) => Math.sqrt(a * a + b * b);   // a good deal faster than Math.hypot, and this is asked a million times
export const smin = (a, b, k) => { const h = Math.max(k - Math.abs(a - b), 0) / k; return Math.min(a, b) - h * h * k * .25; }, smax = (a, b, k) => -smin(-a, -b, k), ball = (x, y, z, r) => Math.sqrt(x * x + y * y + z * z) - r;
export const ell = (x, y, z, a, b, c) => { const p = x / a, q = y / b, r = z / c, k = Math.sqrt(p * p + q * q + r * r), l = Math.sqrt(p * p / a / a + q * q / b / b + r * r / c / c); return k * (k - 1) / (l + 1e-6); };
export const caps = (x, y, z, ax, ay, az, bx, by, bz, r0, r1) => { const dx = bx - ax, dy = by - ay, dz = bz - az, t = clamp(((x - ax) * dx + (y - ay) * dy + (z - az) * dz) / (dx * dx + dy * dy + dz * dz)); x -= ax + dx * t; y -= ay + dy * t; z -= az + dz * t; return Math.sqrt(x * x + y * y + z * z) - r0 - (r1 - r0) * t; };
export const box = (x, y, z, a, b, c, r = 0) => { const p = Math.abs(x) - a + r, q = Math.abs(y) - b + r, s = Math.abs(z) - c + r; const a0 = p > 0 ? p : 0, b0 = q > 0 ? q : 0, c0 = s > 0 ? s : 0; return Math.sqrt(a0 * a0 + b0 * b0 + c0 * c0) + Math.min(Math.max(p, q, s), 0) - r; };
export const tube = (r, y, R, h) => { const p = r - R, q = Math.abs(y) - h; return hyp(Math.max(p, 0), Math.max(q, 0)) + Math.min(Math.max(p, q), 0); };   // an upright drum: r is the distance from its axis
export const ring = (x, y, z, R, r) => hyp(hyp(x, z) - R, y) - r;

// ---------- the surface: a grid that is only looked at closely where something is near (surface nets), h metres a cell
export function* carve(f, lo, hi, h, o = {}) {
  const n = lo.map((l, i) => Math.ceil((hi[i] - l) / h) + 1), [X, Y, Z] = n, D = new Float32Array(X * Y * Z).fill(NaN), B = 6, R = B * h * .87 * (o.lip || 1.3) + h, id = (i, j, k) => (k * Y + j) * X + i; let c = 0;
  for (let k = 0; k < Z - 1; k += B) for (let j = 0; j < Y - 1; j += B) for (let i = 0; i < X - 1; i += B) {
    const d = f(lo[0] + (i + B / 2) * h, lo[1] + (j + B / 2) * h, lo[2] + (k + B / 2) * h), far = Math.abs(d) > R; for (let w = k; w <= Math.min(Z - 1, k + B); w++) for (let v = j; v <= Math.min(Y - 1, j + B); v++) for (let u = i, q = id(i, v, w); u <= Math.min(X - 1, i + B); u++, q++) if (D[q] !== D[q]) { D[q] = far ? d : f(lo[0] + u * h, lo[1] + v * h, lo[2] + w * h); if (!far && ++c % 900 === 0) yield; } }
  const V = new Int32Array(X * Y * Z).fill(-1), P = [], I = [];
  for (let k = 0; k < Z - 1; k++) for (let j = 0; j < Y - 1; j++) for (let i = 0, q = id(0, j, k); i < X - 1; i++, q++) {
    const s = D[q] < 0; if (s === D[q + 1] < 0 && s === D[q + X] < 0 && s === D[q + X + 1] < 0 && s === D[q + X * Y] < 0 && s === D[q + X * Y + 1] < 0 && s === D[q + X * Y + X] < 0 && s === D[q + X * Y + X + 1] < 0) continue;
    let x = 0, y = 0, z = 0, m = 0; for (let e = 0; e < 12; e++) { const a = e >> 2, p = e & 1, r = e >> 1 & 1, u0 = a === 0 ? 0 : p, v0 = a === 1 ? 0 : a === 0 ? p : r, w0 = a === 2 ? 0 : r, A = D[q + u0 + v0 * X + w0 * X * Y], C = D[q + u0 + v0 * X + w0 * X * Y + (a === 0 ? 1 : a === 1 ? X : X * Y)]; if (A < 0 === C < 0) continue; const t = A / (A - C); x += u0 + (a === 0 ? t : 0); y += v0 + (a === 1 ? t : 0); z += w0 + (a === 2 ? t : 0); m++; }
    V[q] = P.length / 3; P.push(lo[0] + (i + x / m) * h, lo[1] + (j + y / m) * h, lo[2] + (k + z / m) * h); } yield;
  for (let k = 1; k < Z - 1; k++) for (let j = 1; j < Y - 1; j++) for (let i = 1, q = id(1, j, k); i < X - 1; i++, q++) for (const [s, u, v] of [[1, X, X * Y], [X, X * Y, 1], [X * Y, 1, X]]) { const a = D[q] < 0, b = D[q + s] < 0; if (a === b) continue; const A = V[q - u - v], C = V[q - v], E = V[q], F = V[q - u]; if (A < 0 || C < 0 || E < 0 || F < 0) continue; a ? I.push(A, C, E, A, E, F) : I.push(A, E, C, A, F, E); } yield;
  // sit every point exactly on the surface, and see how much sky it has
  const N = new Float32Array(P.length), K = new Uint8Array(P.length / 3 * 2), e = h * .6, w = o.reach || 7 * h; for (let i = 0; i < P.length; i += 3) { if (i % 420 === 0) yield; let x = P[i], y = P[i + 1], z = P[i + 2]; const a = f(x + e, y - e, z - e), b = f(x - e, y - e, z + e), g = f(x - e, y + e, z - e), l = f(x + e, y + e, z + e); let p = a - b - g + l, q = -a - b + g + l, r = -a + b - g + l; const m = Math.sqrt(p * p + q * q + r * r) || 1; p /= m; q /= m; r /= m; const d = f(x, y, z), s = clamp(d, -h, h) * .9; x = P[i] -= p * s; y = P[i + 1] -= q * s; z = P[i + 2] -= r * s; N[i] = p; N[i + 1] = q; N[i + 2] = r;
    let ao = 0; for (const t of [.25, .6, 1]) ao += clamp(f(x + p * w * t, y + q * w * t, z + r * w * t) / (w * t), -.2, 1) / 3; K[i / 3 * 2] = 255 * clamp(.12 + ao * .98); K[i / 3 * 2 + 1] = 255 * clamp(.5 + ((a + b + g + l) / 4 - d) / e * (o.wear ?? 1.5)); }
  const G = new THREE.BufferGeometry(); G.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); G.setAttribute('normal', new THREE.BufferAttribute(N, 3)); G.setAttribute('aK', new THREE.BufferAttribute(K, 2, true)); G.setIndex(I); G.computeBoundingSphere(); G.computeBoundingBox(); return G;
}
// take a carving apart: which(x, y, z) names the piece each triangle belongs to
export function split(g, which, n) {
  const p = g.attributes.position, S = Array.from({ length: n }, () => []), I = g.index.array; for (let i = 0; i < I.length; i += 3) { const x = (p.getX(I[i]) + p.getX(I[i + 1]) + p.getX(I[i + 2])) / 3, y = (p.getY(I[i]) + p.getY(I[i + 1]) + p.getY(I[i + 2])) / 3, z = (p.getZ(I[i]) + p.getZ(I[i + 1]) + p.getZ(I[i + 2])) / 3; S[which(x, y, z)].push(I[i], I[i + 1], I[i + 2]); }
  return S.map(I => { const m = new Map(), J = I.map(i => { let j = m.get(i); if (j === undefined) m.set(i, j = m.size); return j; }), q = new THREE.BufferGeometry(); for (const k in g.attributes) { const a = g.attributes[k], s = a.itemSize, A = new a.array.constructor(m.size * s); for (const [i, j] of m) for (let c = 0; c < s; c++) A[j * s + c] = a.array[i * s + c]; q.setAttribute(k, new THREE.BufferAttribute(A, s, a.normalized)); } q.setIndex(J); q.computeBoundingSphere(); q.computeBoundingBox(); return q; });
}
