// Things that take aim and throw. A Volley runs the wait, the warning, the aim and the flight; whoever uses it draws what is thrown.
// caster: {says: its own [warn, loose], if not the usual ones, x, z, ph, T: seconds between throws, state: 0 waiting / 1 gathering / 2 recovering, t: seconds in that state, muzzle(i, n, out)}
import { THREE, clamp, lerp, L } from './core.js';
import { solid } from './world.js';
export const WARN = .95;   // seconds between the first sign of a throw and the throw
const TV = new THREE.Vector3();
export const turn = (c, P, dt, sp = 2.6) => { const tx = P ? P.x - c.x : 0, tz = P ? P.z - c.z : 9; const want = Math.atan2(tx, tz); let e = want - (c.ry ?? 0); e = Math.atan2(Math.sin(e), Math.cos(e)); c.ry = (c.ry ?? want) + clamp(e, -dt * sp, dt * sp); if (c.ry === undefined || isNaN(c.ry)) c.ry = 0; };   // look at the player, no faster than sp
export const inRange = (c, P, pz) => { const d = pz - c.z; return d > 5.5 && d < 40 && P && !P.dead; };
export class Volley { // one pool for the whole section. Each thing thrown flies a straight line from where and when it left
  // o: {n: pool size, cause, warn, loose: event names, count(c): how many at once, speed, may(c): free to begin, keep(c): free to finish, stop(s): seconds until something solid is in the way, struck(s, x, y, z): something moving is, fan: false for only ever one after another, true: reckon with the whole flight, for things that shoot from far off, high: how far up the body it is aimed, len and rad: for something long, how much of it hurts, rest: seconds it stays after landing}
  constructor(S, o) { Object.assign(this, { S, o, shots: [] }); S.shots = this.shots; S.hazards.push((x, y, z) => this.hit(x, y, z)); }
  hit(x, y, z) { const t = this.S.t; for (const s of this.shots) { if (s.dead || t < s.t0) continue; const u = t - s.t0; if (u > s.life) continue; if (this.o.len) { if (this.along(s, u, x, y, z)) return this.o.cause; continue; } const px = s.x + s.vx * u, pz = s.z + s.vz * u; if (Math.abs(px - x) > .46 || Math.abs(pz - z) > .55) continue; const py = s.y + s.vy * u; if (py > y - .12 && py < y + 1.86) return this.o.cause; } return null; }
  along(s, u, x, y, z) { const { len, rad, speed } = this.o; for (let b = 0; b <= len; b += .25) { const w = u - b / speed; if (w < 0) break; if (Math.hypot(s.x + s.vx * w - x, s.z + s.vz * w - z) < rad) { const py = s.y + s.vy * w; if (py > y - .08 && py < y + 1.80) return true; } } return false; }   // for something long: all of it counts, from the point back
  tick(c, t, dt, on) { // wait, gather, let go, recover
    const { S, o } = this; if (!dt) return; c.t += dt; const n = c.num ||= o.count(c);
    if (c.state === 0 && on && c.t > 1.0 && (!o.may || o.may(c, t))) { c.state = 1; c.t = 0; S.events.push({ type: c.says?.[0] || o.warn, x: c.x, z: c.z }); }
    else if (c.state === 1 && o.keep && !o.keep(c, t)) { c.state = 2; c.t = 0; }
    else if (c.state === 1 && c.t > WARN) this.loose(c, t, n);
    else if (c.state === 2 && c.t > c.T - 1.95) { c.state = 0; c.t = 0; }
  }
  aim(m, wait = 0) { // where something let go at m, after a wait, should be sent
    const P = this.S.pl, sp = this.o.speed; if (!this.o.true) { const q = Math.hypot(P.x - m.x, P.z - m.z) / (sp + 5) + wait, lead = .72; return [P.x + P.vx * q * lead, P.y + (this.o.high ?? 1.0), P.z + P.vz * q * lead]; } const y = Math.min(P.y, .6) + (this.o.high ?? 1.0); let q = 0, x = P.x, z = P.z; for (let i = 0; i < 4; i++) { q = Math.hypot(x - m.x, y - m.y, z - m.z) / sp + wait; x = P.x + P.vx * q; z = P.z + P.vz * q; } return [x, y, z]; }
  loose(c, t, n) { // in turn or in a fan, and always at where the player is about to be
    const { S, o, shots } = this, P = S.pl; c.state = 2; c.t = 0; c.vol = (c.vol || 0) + 1; const fan = o.fan !== false && (c.vol + (c.ph > 3 ? 1 : 0)) % 2 === 0, sp = o.speed; for (let k = 0; k < n; k++) { c.muzzle(k, n, TV); const wait = fan ? .02 : k * .19, [ax, ay, az] = this.aim(TV, wait); let vx = ax - TV.x, vy = ay - TV.y, vz = az - TV.z; const l = Math.hypot(vx, vy, vz) || 1; vx /= l; vy /= l; vz /= l; const an = fan ? (k - (n - 1) / 2) * .088 : 0, co = Math.cos(an), si = Math.sin(an), wx = vx * co - vz * si, wz = vx * si + vz * co; const s = shots.length < o.n ? (shots.push({ i: shots.length }), shots[shots.length - 1]) : shots.reduce((m, q) => q.t0 < m.t0 ? q : m); Object.assign(s, { x: TV.x, y: TV.y, z: TV.z, vx: wx * sp, vy: vy * sp, vz: wz * sp, t0: t + wait, life: 3.4, dead: 0, stuck: 0, roll: k * 1.3, sd: (k * .37 + c.ph) % 1, from: c }); if (o.stop) { s.wall = o.stop(s); s.life = Math.min(s.life, s.wall); } } S.events.push({ type: c.says?.[1] || o.loose, x: c.x, z: c.z });
  }
  fly(t, dt, draw, land) { // draw(s, x, y, z, seconds in flight, 0..1 burnt out), land(s, x, z, y)
    const { S, o } = this; for (const s of this.shots) { if (s.dead) continue; const u = t - s.t0; if (u < 0) { draw(s, s.x, s.y, s.z, u, 0); continue; } if (u > s.life + (this.o.rest ?? 1.1)) { s.dead = 1; continue; } let y = s.y + s.vy * u, x = s.x + s.vx * u, z = s.z + s.vz * u, bu = 0;
      if (!s.stuck && y < .10 && Math.abs(x) < 15) { const l = S.lane(Math.round(-z / L)); if ((!l || solid(l)) && y > -.6) { s.stuck = u; s.life = u; s.rest = .42; if (dt) land(s, x, z, .1); } }
      if (o.stop && !s.stuck && dt && (u >= s.wall || o.struck?.(s, x, y, z))) { s.stuck = Math.min(u, s.wall); s.life = s.stuck; s.rest = s.y + s.vy * s.stuck; land(s, s.x + s.vx * s.stuck, s.z + s.vz * s.stuck, s.rest); }
      if (s.stuck) { x = s.x + s.vx * s.stuck; y = s.rest; z = s.z + s.vz * s.stuck; bu = Math.min(1, (u - s.stuck) / 1.0); } draw(s, x, y, z, u, bu); }
  }
}
export function safe(S, P) { const i = Math.round(-P.z / L), l = S.lane(i), n = S.lane(i + 1); return !l || !solid(l) || !!P.on || (!P.ground && !!n && !solid(n)); }   // on a bridge, a platform, or over a gap
// who may attack, and when. Two at most, never two kinds together, and long breaths between
export class Director {
  constructor(S) { this.S = S; this.now = []; this.next = 0; this.run = 0; const s = S.s0; this.quiet = new Set(); for (const l of S.lanes) if (l.i < s + 6 || l.i > S.end - 3 || [-1, 0, 1].some(k => S.lane(l.i + k)?.set?.drifts)) this.quiet.add(l.i); }   // nor at a long crossing, or while you look at one, or as you step off it
  calm(P) { return this.quiet.has(Math.round(-P.z / L)); }
  free(t, kind, a, b) { this.now = this.now.filter(o => o.b > t && !o.off); return t > this.next - (kind === 'bite' ? 1.1 : 0) && this.now.length < 2 && this.now.every(o => kind !== 'bite' && o.kind === kind ? Math.abs(o.a - a) > .45 : a > o.b + .75 || b < o.a - .75); }
  start(t, c, kind, a, b) { const d = this.S.d, o = { c, kind, a, b }; this.now.push(o); this.run++; this.next = t + (this.run % 3 ? lerp(2.3, .9, clamp(d / 1.8)) : lerp(6, 3.2, clamp(d / 1.8))); c.job = o; return true; }   // every third attack is followed by a longer silence
}
// seconds until something thrown meets something that stands still, and whether something that moves is in its way now
export const wall = S => s => { const v = Math.hypot(s.vx, s.vz) || 1, T = 3.4, dt = .09 / v; for (let u = .10; u < T; u += dt) { const x = s.x + s.vx * u, y = s.y + s.vy * u, z = s.z + s.vz * u; if (y < -.6) break; const i = Math.round(-z / L); for (let j = i - 1; j <= i + 1; j++) { const l = S.lane(j); if (!l) continue; for (const p of l.posts) if (y < p.h + .1 && Math.hypot(p.x - x, p.z - z) < lerp(p.r, p.r1 ?? p.r, clamp(y / p.h)) + .12 && Math.hypot(p.x - s.from.x, p.z - s.from.z) > 1.3) return u; for (const w of l.walls) if (y < w.h + .08 && x > w.x0 - .1 && x < w.x1 + .1 && z > w.z0 - .1 && z < w.z1 + .1) return u; } } return 99; };
export const struck = S => (s, x, y, z) => { for (const g of S.sets) if (g.blades) for (const b of g.blades) if (Math.abs(b.z - z) < 1.05 && Math.abs(b.x - x) < b.hw + .1 && Math.abs(y - b.y - 1.1) < 1.1) return true; const l = S.lane(Math.round(-z / L)); if (l?.kind === 'traffic') for (const p of l.items) if (p.o.visible && Math.abs(p.x - x) < p.hw && Math.abs(l.z - z) < p.hd && y < p.h) return true; return false; };
