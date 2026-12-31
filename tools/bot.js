// A look-ahead player. Every 0.2 s it simulates two-step plans against the real world and takes the best survivor.
window.BOT = (o) => {
  const G = GAME, S0 = G.cur, dt = 1 / 30, PP = Object.getPrototypeOf(G.p), mute = new Proxy({}, { get: () => () => { } });
  const A = [[1, 0, 0, 0], [1, 0, 1, 0], [0, 0, 0, 0], [1, 0, 0, 1], [1, 0, 1, 1], [0, 1, 0, 0], [0, -1, 0, 0], [.7, .7, 0, 0], [.7, -.7, 0, 0], [-1, 0, 0, 0], [.8, .6, 0, 1], [.8, -.6, 0, 1], [0, 1, 0, 1], [0, -1, 0, 1]];
  const log = [], emits = [window.FX.soft, window.FX.add], keep = emits.map(e => e.emit); let deaths = 0, t0 = G.T, tw = 0, lastZ = G.p.z, stuck = 0, plan = null, minGap = 99;
  const lim = o.time || 90; const clone = p => { const q = Object.create(PP); for (const k in p) if (!['cam', 'snd', 'hands', 'armL', 'armR', 'gem'].includes(k)) q[k] = p[k]; q.snd = mute; q.climb = p.climb ? { ...p.climb } : null; q.on = p.on; return q; };
  while (G.T - t0 < lim && G.cur === S0) {
    const S = G.cur, p = G.p, T = G.T; emits.forEach(e => e.emit = () => { }); const items = []; for (const l of S.lanes) for (const b of l.boxes) if (b.lane) items.push([b, b.on, b.dv, b.dip, b.gone]);
    const H = 10, C = []; for (const a of A) for (const b of A) C.push({ q: clone(p), a, b, dead: 0, sc: 0 }); const ev = S.events; S.events = []; let lz = G.laser.z; const v = 2.7;
    for (let i = 0; i < H * 2 + 6; i++) { const t = T + (i + 1) * dt; S.update(t, 0, p.z); lz -= (G.laser.on ? v : 0) * dt; for (const c of C) { if (c.dead) continue; const act = i < H ? c.a : c.b; if (act[3] && (i === 0 || i === H)) c.q.buffer = .14; c.q.update(dt, t, S, lz, { f: act[0], r: act[1], sprint: !!act[2], hold: true }, 0); if (c.q.dead) c.dead = i + 1; } }
    for (const [b, on, dv, dip, gone] of items) { b.on = on; b.dv = dv; b.dip = dip; b.gone = gone; } S.events = ev; S.update(T, 0, p.z); emits.forEach((e, i) => e.emit = keep[i]);
    let best = null; for (const c of C) { const q = c.q; c.sc = c.dead ? -100 + c.dead : -(q.z - p.z) + (q.ground ? .6 : 0) - Math.abs(q.x) * .015 - (q.y < -.5 && !q.on ? 1.2 : 0) + (c.a[2] ? 0 : .05); const l = S.lane(Math.round(-q.z / 3.6)); if (!c.dead && l && l.hit && Math.abs(q.z - l.z) < 1.2) c.sc -= .5; if (!best || c.sc > best.sc) best = c; }
    const a = best.a; G.stick.y = a[0]; G.stick.x = a[1]; G.stick.run = !!a[2]; G.held.j = 1; if (a[3]) p.jump(); for (let i = 0; i < 6 && G.cur === S0; i++) { G.step(dt); if (G.laser.on) minGap = Math.min(minGap, G.laser.z - p.z); if (p.dead) break; }
    if (p.dead) { const z = -Math.round(p.z / 3.6), l = S.lane(z); log.push(p.dead + '@' + (l ? l.kind + (l.set ? '/' + l.set.type : '') : '?') + ':' + (z - S.s0) + ' x' + p.x.toFixed(1)); deaths++; const zz = p.z - (o.skip || 5.5); let y = null, x = p.x; for (let k = 0; k < 40 && y === null; k++) { const f = S.floor(x = (k % 2 ? 1 : -1) * k * .5, zz, 3); if (f) y = f.y; } p.reset(S); Object.assign(p, { x, z: zz, y: y ?? 0, best: zz }); G.laser.z = zz + 30; if (deaths > (o.maxDeaths || 14)) break; }
    if (Math.abs(p.z - lastZ) < .3) stuck++; else { stuck = 0; lastZ = p.z; } if (stuck > 45) { const z = -Math.round(p.z / 3.6), l = S.lane(z + 1); log.push('STUCK before ' + (l ? l.kind + (l.set ? '/' + l.set.type : '') : '?') + ':' + (z + 1 - S.s0)); p.z -= 6; stuck = 0; G.laser.z = p.z + 30; }
    if (G.state !== 'play') { G.p.dead = null; break; }
  }
  const done = G.cur !== S0, z = done ? S0.z1 : G.p.z; return JSON.stringify({ b: S0.biome, done, t: +(G.T - t0).toFixed(1), m: Math.round(S0.z0 - z), mps: +((S0.z0 - z) / (G.T - t0)).toFixed(2), minGap: +minGap.toFixed(1), deaths, log });
};
