// Things that take aim and throw. A Volley runs the wait, the warning, the aim and the flight; whoever uses it draws what is thrown.
// caster: {x, z, ph, T: seconds between throws, state: 0 waiting / 1 gathering / 2 recovering, t: seconds in that state, muzzle(i, n, out)}
import { THREE, clamp, L } from './core.js';
import { solid } from './world.js';
export const WARN = .95;   // seconds between the first sign of a throw and the throw
const TV = new THREE.Vector3();
export const turn = (c, P, dt, sp = 2.6) => { const tx = P ? P.x - c.x : 0, tz = P ? P.z - c.z : 9; const want = Math.atan2(tx, tz); let e = want - (c.ry ?? 0); e = Math.atan2(Math.sin(e), Math.cos(e)); c.ry = (c.ry ?? want) + clamp(e, -dt * sp, dt * sp); if (c.ry === undefined || isNaN(c.ry)) c.ry = 0; };   // look at the player, no faster than sp
export const inRange = (c, P, pz) => { const d = pz - c.z; return d > 5.5 && d < 40 && P && !P.dead; };
export class Volley { // one pool for the whole section. Each thing thrown flies a straight line from where and when it left
  // o: {n: pool size, cause, warn, loose: event names, count(c): how many at once, speed, may(c): free to begin, keep(c): free to finish, stop(s): seconds until something solid is in the way, struck(s, x, y, z): something moving is}
  constructor(S, o) { Object.assign(this, { S, o, shots: [] }); S.shots = this.shots; S.hazards.push((x, y, z) => this.hit(x, y, z)); }
  hit(x, y, z) { const t = this.S.t; for (const s of this.shots) { if (s.dead || t < s.t0) continue; const u = t - s.t0; if (u > s.life) continue; const px = s.x + s.vx * u, pz = s.z + s.vz * u; if (Math.abs(px - x) > .46 || Math.abs(pz - z) > .55) continue; const py = s.y + s.vy * u; if (py > y - .12 && py < y + 1.86) return this.o.cause; } return null; }
  tick(c, t, dt, on) { // wait, gather, let go, recover
    const { S, o } = this; if (!dt) return; c.t += dt; const n = c.num ||= o.count(c);
    if (c.state === 0 && on && c.t > 1.0 && (!o.may || o.may(c, t))) { c.state = 1; c.t = 0; S.events.push({ type: o.warn, x: c.x, z: c.z }); }
    else if (c.state === 1 && o.keep && !o.keep(c, t)) { c.state = 2; c.t = 0; }
    else if (c.state === 1 && c.t > WARN) this.loose(c, t, n);
    else if (c.state === 2 && c.t > c.T - 1.95) { c.state = 0; c.t = 0; }
  }
  loose(c, t, n) { // in turn or in a fan, and always at where the player is about to be
    const { S, o, shots } = this, P = S.pl; c.state = 2; c.t = 0; c.vol = (c.vol || 0) + 1; const fan = (c.vol + (c.ph > 3 ? 1 : 0)) % 2 === 0, sp = o.speed; for (let k = 0; k < n; k++) { c.muzzle(k, n, TV); const wait = fan ? .02 : k * .19, tof = Math.hypot(P.x - TV.x, P.z - TV.z) / (sp + 5), lead = .72, ax = P.x + P.vx * (tof + wait) * lead, az = P.z + P.vz * (tof + wait) * lead, ay = P.y + 1.0; let vx = ax - TV.x, vy = ay - TV.y, vz = az - TV.z; const l = Math.hypot(vx, vy, vz) || 1; vx /= l; vy /= l; vz /= l; const an = fan ? (k - (n - 1) / 2) * .088 : 0, co = Math.cos(an), si = Math.sin(an), wx = vx * co - vz * si, wz = vx * si + vz * co; const s = shots.length < o.n ? (shots.push({ i: shots.length }), shots[shots.length - 1]) : shots.reduce((m, q) => q.t0 < m.t0 ? q : m); Object.assign(s, { x: TV.x, y: TV.y, z: TV.z, vx: wx * sp, vy: vy * sp, vz: wz * sp, t0: t + wait, life: 3.4, dead: 0, stuck: 0, roll: k * 1.3, sd: (k * .37 + c.ph) % 1, from: c }); if (o.stop) { s.wall = o.stop(s); s.life = Math.min(s.life, s.wall); } } S.events.push({ type: o.loose, x: c.x, z: c.z });
  }
  fly(t, dt, draw, land) { // draw(s, x, y, z, seconds in flight, 0..1 burnt out), land(s, x, z, y)
    const { S, o } = this; for (const s of this.shots) { if (s.dead) continue; const u = t - s.t0; if (u < 0) { draw(s, s.x, s.y, s.z, u, 0); continue; } if (u > s.life + 1.1) { s.dead = 1; continue; } let y = s.y + s.vy * u, x = s.x + s.vx * u, z = s.z + s.vz * u, bu = 0;
      if (!s.stuck && y < .10 && Math.abs(x) < 15) { const l = S.lane(Math.round(-z / L)); if ((!l || solid(l)) && y > -.6) { s.stuck = u; s.life = u; s.rest = .42; if (dt) land(s, x, z, .1); } }
      if (o.stop && !s.stuck && dt && (u >= s.wall || o.struck?.(s, x, y, z))) { s.stuck = Math.min(u, s.wall); s.life = s.stuck; s.rest = s.y + s.vy * s.stuck; land(s, s.x + s.vx * s.stuck, s.z + s.vz * s.stuck, s.rest); }
      if (s.stuck) { x = s.x + s.vx * s.stuck; y = s.rest; z = s.z + s.vz * s.stuck; bu = Math.min(1, (u - s.stuck) / 1.0); } draw(s, x, y, z, u, bu); }
  }
}
