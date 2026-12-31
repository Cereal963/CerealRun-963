// What people are made of, for those who are no longer people: heads, hands and feet out of carve.js, and cloth out of sheets. Used by pilgrims.js and jiangshi.js.
import { THREE, noise, lerp, clamp, loft } from './core.js';
import { carve, smin, smax, ball, ell, caps, box, hyp } from './carve.js';
export const V3 = (x, y, z) => new THREE.Vector3(x, y, z), TAU = Math.PI * 2;

// ---------- heads. The neck begins at 0, the face looks along +z, the crown is at .30
const blank = (x, y, z) => { // smooth, like something handled for a very long time. No mouth to speak of
  const s = Math.abs(x); let d = smin(ell(x, y - .205, z + .012, .078, .097, .099), ell(x, y - .118, z - .022, .055, .068, .066), .060); d = smin(d, caps(x, y, z, 0, -.05, -.022, 0, .10, -.014, .047, .044), .030);
  d = smax(d, -ell(s - .032, y - .186, z - .098, .027, .017, .016), .020); d = smin(d, caps(x, y, z, 0, .186, .082, 0, .146, .093, .007, .011), .022); d = smax(d, -ell(x, y - .118, z - .094, .024, .0035, .008), .010); return smin(d, ell(s - .078, y - .170, z + .010, .010, .027, .017), .010); };
const gaunt = (open, bare) => (x, y, z) => { // dried out, eyes gone back into the skull. open: how far the jaw has dropped. bare: how much bone shows
  const s = Math.abs(x); let d = smin(ell(x, y - .207, z + .014, .075, .098, .097), ell(x, y - .152, z - .026, .050, .060, .060), .040); d = smin(d, caps(s, y, z, 0, .207, .084, .050, .207, .058, .0145, .0115), .020); d = smin(d, caps(s, y, z, .028, .160, .080, .066, .166, .026, .0110, .0090), .020);
  d = smin(d, caps(s, y, z, .057, .142, .002, .024, .084 - open, .064, .0135, .0140), .022); d = smin(d, caps(s, y, z, 0, .080 - open, .072, .024, .084 - open, .064, .0165, .0140), .018); d = smin(d, caps(x, y, z, 0, -.05, -.026, 0, .10, -.020, .037, .040), .020); d = smin(d, caps(s, y, z, .042, .100, -.018, .013, -.030, .012, .0085, .0095), .012);
  d = smax(d, -ell(s - .053, y - .120, z - .054, .015, .026, .028), .016); d = smax(d, -ell(s - .031, y - .184, z - .100, .0225, .0185, .032), .010); d = Math.min(d, ball(s - .0305, y - .1825, z - .0610, .0175)); d = smin(d, caps(x, y, z, 0, .196, .084, 0, .150, .1055, .0060, bare ? .0060 : .0100), .013); d = smax(d, -ell(s - .0080, y - .143, z - .112, .0060, .0080, .014), .004);
  d = smax(d, -ell(x, y - .114 + open * .5, z - .096, .028, .0062 + open * .52, .030), .006); if (!bare) d = smin(d, ell(s - .076, y - .168, z + .012, .009, .028, .016), .008);
  if (d < .02) d += .0020 * noise(x * 46, y * 38, z * 46) + (bare ? .003 * Math.max(0, noise(x * 21 + 3, y * 21, z * 21)) : 0); return d; };

// ---------- hands. The wrist is at 0, the fingers go along +y, the palm looks along -z, the thumb is on +x. curl: how far they have closed
const hand = curl => { const F = [0, 1, 2, 3].map(i => { const x = (1.5 - i) * .0195, l = [.066, .076, .071, .056][i], a = curl * (1 + .14 * i), sp = x * .9; let p = [x, .092, 0]; const P = [p]; for (const [k, b] of [[.45, a * .55], [.32, a * 1.35], [.26, a * 1.9]]) { p = [p[0] + sp * l * k * 2.2, p[1] + l * k * Math.cos(b) * 1.15, p[2] - l * k * Math.sin(b) * 1.15]; P.push(p); } return P; }), T = [[.032, .022, -.004], [.056, .054, -.014], [.063, .082, -.022]];
  const f = (x, y, z) => { let d = box(x, y - .046, z, .037, .047, .0125, .0115); d = smin(d, caps(x, y, z, 0, -.03, 0, 0, .02, 0, .021, .023), .016); for (const P of F) { let e = 9; for (let i = 0; i < 3; i++) { const a = P[i], b = P[i + 1]; e = Math.min(e, caps(x, y, z, a[0], a[1], a[2], b[0], b[1], b[2], .0086 - i * .0008, .0078 - i * .0008)); } e = Math.min(e, ball(x - P[1][0], y - P[1][1], z - P[1][2], .0098)); d = smin(d, e, .006); } let e = 9; for (let i = 0; i < 2; i++) e = Math.min(e, caps(x, y, z, ...T[i], ...T[i + 1], .0118 - i * .002, .0098 - i * .002)); d = smin(d, e, .012); return smin(d, caps(Math.abs(x - .004) % .0195 - .0098, y, z, 0, .02, .0125, 0, .088, .0135, .0022, .0030), .005); };
  f.tips = [...F.map(P => [P[2], P[3]]), [T[1], T[2]]]; return f; };
// a bare foot with nothing under it. The ankle is at 0; it points down and a little forward
const foot = (x, y, z) => { const c = Math.cos(.52), s = Math.sin(.52), q = -y * c + z * s, w = z * c + y * s; let d = caps(x, q, w, 0, -.07, -.012, 0, .02, -.004, .031, .029); d = smin(d, ball(x, q - .018, w + .030, .028), .022); d = smin(d, caps(x, q, w, 0, .04, -.004, 0, .135, -.004, .031, .026), .030); d = smin(d, ell(x + .004, q - .158 + (x + .02) * .16, w + .004, .042, .042, .0125), .018); return d + .0022 * smoothPos(q - .165) * Math.cos((x + .004) * 370); };
const smoothPos = v => clamp(v / .02);

const K = {};   // each carved once
function* once(k, f, lo, hi, h, o) { return K[k] ??= yield* carve(f, lo, hi, h, o); }
export const blankHead = q => once('blank' + q, blank, [-.10, -.055, -.125], [.10, .315, .125], [.022, .0155, .0110][q], { reach: .05 });
export const gauntHead = (q, open = 0, bare = 0) => once('gaunt' + q + open + bare, gaunt(open, bare), [-.10, -.075, -.125], [.10, .318, .130], [.022, .0145, .0088][q], { reach: .034, wear: 1.1 });
const limp = hand(.42), reach = hand(.20); export const TIPS = reach.tips;
export const limpHand = q => once('limp' + q, limp, [-.055, -.035, -.095], [.080, .190, .025], [.020, .0118, .0074][q], { reach: .02 });
export const reachHand = q => once('reach' + q, reach, [-.055, -.035, -.070], [.080, .190, .025], [.020, .0112, .0066][q], { reach: .02 });
export const bareFoot = q => once('foot' + q, foot, [-.055, -.225, -.060], [.055, .080, .160], [.024, .0150, .0095][q], { reach: .03 });

// ---------- cloth: f(u, v) gives a point, u going round or across and v along
export function sheet(nu, nv, f, ringed) {
  const P = [], uv = [], I = [], w = nu + 1; for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) { P.push(...f(i / nu, j / nv)); uv.push(i / nu, j / nv); } for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const a = j * w + i, b = a + w; I.push(a, a + 1, b, b, a + 1, b + 1); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(I); g.computeVertexNormals();
  if (ringed) { const n = g.attributes.normal; for (let j = 0; j <= nv; j++) { const a = j * w, b = a + nu, x = n.getX(a) + n.getX(b), y = n.getY(a) + n.getY(b), z = n.getZ(a) + n.getZ(b), l = Math.hypot(x, y, z) || 1; n.setXYZ(a, x / l, y / l, z / l); n.setXYZ(b, x / l, y / l, z / l); } } return g;
}
export const curve = pts => { const c = new THREE.CatmullRomCurve3(pts.map(p => V3(...p)), false, 'centripetal'); return (t, o) => c.getPoint(clamp(t), o); };
export const line = P => t => { t = clamp(t) * (P.length - 1); const i = Math.min(P.length - 2, Math.floor(t)), k = t - i, e = k * k * (3 - 2 * k); return P[i].map((a, j) => lerp(a, P[i + 1][j], e)); };   // a profile through a few measured points
export const pipe = (pts, r, nu = 10, nv = 6, cap = true) => loft(curve(pts), typeof r === 'function' ? r : () => r, nu, nv, { cap });

// ---------- everything about one figure sewn into one geometry. aX: what it is. aW: how loose it is, which way it sways, how much it goes with the head, how much with the limbs
export class Sew {
  constructor() { this.P = []; this.N = []; this.K = []; this.X = []; this.W = []; this.I = []; this.u = []; }
  add(g, kind, w, m, ao = 1) {
    if (m) g = g.clone().applyMatrix4(m); const p = g.attributes.position, n = g.attributes.normal, k = g.attributes.aK, t = g.attributes.uv, o = this.P.length / 3, flip = m && m.determinant() < 0, f = typeof w === 'function' ? w : () => w;
    for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), u = t ? t.getX(i) : 0, v = t ? t.getY(i) : 0, q = f(x, y, z, u, v), a = typeof ao === 'function' ? ao(x, y, z, u, v) : ao; this.P.push(x, y, z); this.N.push(n.getX(i), n.getY(i), n.getZ(i)); this.K.push(255 * clamp((k ? k.getX(i) : 1) * a), k ? k.getY(i) * 255 : 128); this.X.push(kind); this.W.push(q[0] || 0, q[1] || 0, q[2] || 0, q[3] || 0); this.u.push(u, v); }
    const I = g.index ? g.index.array : Array.from({ length: p.count }, (_, i) => i); for (let i = 0; i < I.length; i += 3) flip ? this.I.push(I[i] + o, I[i + 2] + o, I[i + 1] + o) : this.I.push(I[i] + o, I[i + 1] + o, I[i + 2] + o); return this; }
  done() { const g = new THREE.BufferGeometry(), f = (n, a, s) => g.setAttribute(n, new THREE.Float32BufferAttribute(a, s)); f('position', this.P, 3); f('normal', this.N, 3); f('uv', this.u, 2); g.setAttribute('aK', new THREE.BufferAttribute(new Uint8Array(this.K), 2, true)); f('aX', this.X, 1); f('aW', this.W, 4); g.setIndex(this.I); g.computeBoundingSphere(); g.computeBoundingBox(); return g; }
}
// places a part made along +y so that it runs from a towards b, its front turned to f
export function along(a, b, f, s = 1, mirror = 1) { const y = V3(...b).sub(V3(...a)).normalize(), z = V3(...f); z.addScaledVector(y, -z.dot(y)).normalize(); const x = V3(0, 0, 0).crossVectors(y, z); return new THREE.Matrix4().makeBasis(x.multiplyScalar(s * mirror), y.multiplyScalar(s), z.multiplyScalar(s)).setPosition(...a); }
export { hyp };
