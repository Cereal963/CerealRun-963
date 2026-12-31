// The centipedes of The Bone Waste. Every one of them is the same few plates, laid end to end along a trail that was measured off the bone and the sand,
// so that the body goes exactly where the head went and the feet come down on something. One of them uses the road.
import { THREE, U, MDL, FAR, COMMON, m4, noise, rng, lerp, smooth, clamp, L } from './core.js';
import { A, MAT } from './assets.js';
import { fx } from './fx.js';
import { solid } from './world.js';
import { Bones } from './remains.js';
import { Skin } from './brood.js';
import { LOOK, chart } from './serpent.js';
import { Sound } from './audio.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z), TAU = Math.PI * 2, NS = 1024, bump = (t, c, w) => Math.exp(-Math.pow((t - c) / w, 2)), curve = pts => { const c = new THREE.CatmullRomCurve3(pts.map(p => V(...p)), false, 'centripetal'); return (t, o) => c.getPoint(t, o); }, W = a => a > Math.PI ? a - TAU : a;
const SAND = [1.05, .56, .28];

// ---------- one plate with its two legs, one head, one tail. Lengths are in plates; y 0 is where the feet are.
// aL: which side a leg is on, how far along it this is, and what a point is: 0 shell, 1 leg, 2 feeler, 3 eye, 4 fang
const mark = (B, from, fn) => { for (const g of B.g.slice(from)) { const P = g.attributes.position, a = new Float32Array(P.count * 3); for (let i = 0; i < P.count; i++) a.set(fn(P.getX(i), P.getY(i), P.getZ(i)), i * 3); g.setAttribute('aL', new THREE.BufferAttribute(a, 3)); } };
const plate = (B, w, h, l, z = 0) => { const n = B.g.length; B.limb((t, o) => o.set(0, .36, z + l * .5 - t * l * 1.14), (t, a) => { const u = Math.abs(W(a)), e = (.90 + .11 * smooth(0, .8, t)) * Math.sqrt(smooth(-.02, .10, t) * smooth(1.02, .92, t)) * (1 + .045 * noise(t * 5, W(a) * 4, 3)); return [w * e * (1 + .10 * bump(u, 1.5, .25)), (Math.cos(a) > 0 ? h * (1 + .10 * bump(u, .55, .10) - .06 * bump(u, 0, .08)) : h * .62) * e]; }, 13, 30, { up: V(0, 1, 0), balls: 2, wear: (t, a) => .36 + .34 * smooth(.76, .95, t) + .14 * bump(Math.abs(W(a)), 1.5, .2), dark: t => .8 * smooth(.09, 0, t) }); mark(B, n, () => [0, 0, 0]); };
const PART = {
  *seg(B) { plate(B, .50, .215, 1.0); for (const s of [-1, 1]) { const n = B.g.length, c = curve([[s * .36, .30, .02], [s * .72, .50, .04], [s * 1.10, .46, .02], [s * 1.36, .20, -.02], [s * 1.50, .0, -.05]]); B.limb(c, t => (.082 - .066 * t) * (1 + .45 * bump(t, .30, .035) + .40 * bump(t, .58, .03) + .3 * bump(t, .02, .06)), 22, 8, { balls: 5, wear: t => .46 + .2 * bump(t, .3, .06) }); mark(B, n, x => [s, clamp((Math.abs(x) - .36) / 1.14), 1]); } },
  *head(B) { plate(B, .56, .23, .95, .05); let n = B.g.length; B.limb((t, o) => o.set(0, .34 - .03 * t, .35 + t * .62), (t, a) => { const e = Math.sqrt(smooth(1.04, .72, t)); return [.56 * e * (1 + .08 * bump(Math.abs(W(a)), 1.4, .3)), (Math.cos(a) > 0 ? .20 : .15) * e]; }, 12, 28, { up: V(0, 1, 0), balls: 2, wear: (t, a) => .42 + .2 * bump(Math.abs(W(a)), .9, .15) }); mark(B, n, () => [0, 0, 0]);
    for (const s of [-1, 1]) { n = B.g.length; B.limb(curve([[s * .40, .22, .22], [s * .74, .16, .50], [s * .72, .12, .92], [s * .40, .10, 1.18], [s * .10, .10, 1.24]]), t => .155 * Math.pow(1 - t, .62) + .006, 26, 12, { balls: 6, wear: t => .4 + .4 * smooth(.55, 1, t) }); mark(B, n, x => [s, clamp(1 - Math.abs(x) / .74), 4]); n = B.g.length; B.limb(curve([[s * .22, .42, .86], [s * .52, .62, 1.35], [s * 1.05, .74, 1.75], [s * 1.70, .70, 1.95], [s * 2.35, .56, 1.90]]), t => .042 * (1 - .75 * t) * (1 + .22 * Math.sin(t * 90)), 40, 6, { balls: 4, wear: () => .5 }); mark(B, n, x => [s, clamp((Math.abs(x) - .22) / 2.13), 2]); n = B.g.length; for (let i = 0; i < 4; i++) B.knob(s * (.30 + .06 * (i % 2)), .48 - .03 * (i >> 1), .60 + .10 * (i >> 1) + .03 * (i % 2), .034); mark(B, n, () => [0, 0, 3]); } },
  *tail(B) { plate(B, .42, .19, .8, .1); for (const s of [-1, 1]) { const n = B.g.length; B.limb(curve([[s * .22, .32, -.25], [s * .42, .40, -.75], [s * .62, .28, -1.35], [s * .66, .10, -1.95]]), t => .095 * (1 - .82 * t) * (1 + .3 * bump(t, .35, .04) + .3 * bump(t, .68, .035)), 20, 8, { balls: 4, wear: () => .5 }); mark(B, n, (x, y, z) => [s, clamp((-z - .25) / 1.7), 2]); } },
};
export function* centipede(low) { // made once, and once more, coarser, for a slow machine
  const at = low ? 'crawlL' : 'crawl'; if (A[at]) return; const F = {}; for (const n in PART) { const B = new Bones(low ? .42 : .72); for (const _ of PART[n](B)) yield; F[n] = yield* B.done(); yield; } A[at] = F;
}
// the same lines move all of them. ARC: along a circle, for the one that jumps
const crawlMat = arc => new THREE.ShaderMaterial({ defines: arc ? { ARC: 1 } : {}, uniforms: { ...U, uP: { value: null }, uRow: { value: 0 }, uWay: { value: 100 }, uHead: { value: 0 }, uS: { value: .7 }, uGo: { value: 0 }, uRear: { value: 0 }, uTo: { value: V(0, 0, 1) }, uR: { value: 5.4 } },
  vertexShader: `attribute vec2 aK; attribute vec3 aL; attribute float aN; uniform highp sampler2D uP; uniform float uRow,uWay,uHead,uS,uGo,uRear,uR,uTime; uniform vec3 uTo; varying vec3 vW,vN,vO,vL; varying vec2 vK;
    #ifdef ARC
    void way(float s,out vec3 p,out vec3 N,out float k){ float a=s/uR; p=vec3(cos(a),sin(a),0.)*uR; N=vec3(cos(a),sin(a),0.); k=0.; }
    #else
    void road(float s,out vec3 p,out vec3 N,out float k){ float u=fract(s/uWay)*${NS}.,i=floor(u),f=u-i; ivec2 a=ivec2(int(i),int(uRow)),b=ivec2(int(mod(i+1.,${NS}.)),int(uRow)); vec4 q=mix(texelFetch(uP,a,0),texelFetch(uP,b,0),f); p=q.xyz; k=q.w; a.y++; b.y++; N=normalize(mix(texelFetch(uP,a,0).xyz,texelFetch(uP,b,0).xyz,f)); }
    // reared: the front leaves the ground, goes straight up, and bends over towards whoever is running past
    void way(float s,out vec3 p,out vec3 N,out float k){ road(s,p,N,k); float l=uS*8.5, t=1.-(uHead-s)/l; if(uRear<.001||t<=0.) return;
      vec3 o,o2,n0,n2; float k2; road(uHead-l,o,n0,k2); road(uHead-l+.3,o2,n2,k2); vec3 F=normalize(o2-o), Y=vec3(0.,1.,0.), Q=normalize(cross(F,Y)); float a=min(t,.4)/.4*1.35, c=max(t-.62,0.)/.38*1.45, m=clamp((t-.4)/.22,0.,1.);
      vec3 w=o+l*(.2963*(F*sin(a)+Y*(1.-cos(a)))+.22*m*(F*.219+Y*.976)+.262*(Y*sin(c)+uTo*(1.-cos(c)))); vec3 na=Y*cos(a)-F*sin(a), nb=Y*sin(c)-uTo*cos(c), nn=normalize(mix(na,nb,smoothstep(.22,.66,t))+Q*.12*m*(1.-m)*4.); p=mix(p,w,uRear); N=normalize(mix(N,nn,uRear)); k*=1.-uRear; }
    #endif
    void main(){ vK=aK; vL=aL; vO=position; vec3 q=position, big=vec3(1.); float i=aN, ph=i*.92-uGo;
    #ifdef ARC
      if(aL.z>.5&&aL.z<2.5){ float f=mix(.8,3.1,smoothstep(.05,.45,aL.y)); big=vec3(.86,f,1.25); q.x=aL.x*(.38+(abs(q.x)-.36)*.86); q.z*=1.25; q.y=.34+(q.y-.36)*f; } else if(aL.z>3.5){ big=vec3(1.3,1.9,1.1); q.x*=1.3; q.y=.20+(q.y-.22)*1.9; q.z*=1.1; } else { big=vec3(1.34,2.9,1.); q.x*=1.34; q.y=.36+(q.y-.36)*2.9; } vO=q;   // stout, to fill the room the old one took
    #endif
     
      if(aL.z>.5&&aL.z<1.5){ float u=aL.y, sw=sin(ph+(aL.x>0.?0.:1.4)), li=max(0.,cos(ph+(aL.x>0.?0.:1.4))); q.z+=sw*.34*u*(1.+.3*u); q.y+=li*.26*u*u*big.y; } else if(aL.z>1.5&&aL.z<2.5){ q.x+=aL.x*.22*aL.y*sin(uTime*2.3+aL.x*1.3)*aL.y; q.y+=.24*aL.y*aL.y*sin(uTime*3.1+aL.x*2.); q.z+=.20*aL.y*sin(uTime*1.7+aL.x); } else if(aL.z>3.5) q.x-=aL.x*.13*aL.y*(.5+.5*sin(uTime*2.7))*(.4+.6*uRear);
      float s=uHead-i*uS+q.z*uS,e=.12*uS,k,k2; vec3 p,N,a,b,n2; way(s,p,N,k); way(s-e,a,n2,k2); way(s+e,b,n2,k2); vec3 T=normalize(b-a); N=normalize(N-T*dot(N,T)); vec3 B=cross(N,T);
      vec3 w=p+(B*q.x+N*(q.y-.5*k*uS*q.x*q.x))*uS; vec3 n=normalize(normal/big); vN=B*n.x+N*n.y+T*n.z;
    #ifdef ARC
      w=(modelMatrix*vec4(w,1.)).xyz; vN=mat3(modelMatrix)*vN;
    #endif
      vW=w; gl_Position=projectionMatrix*viewMatrix*vec4(w,1.); }`,
  fragmentShader: `varying vec3 vW,vN,vO,vL; varying vec2 vK; ${COMMON} ${LOOK.replace('uniform vec3 uC1,uC2,uC3;', '')} void main(){ if(laserGap(vW)<0.) discard; vec3 N=normalize(vN), v=normalize(cameraPosition-vW); vec3 n=texture2D(uNoise,vO.xz*.37+vO.y*.21).rgb, m=texture2D(uNoise,vO.zy*1.7+vO.x*.9).rgb; float cr=smoothstep(.05,.0,abs(texture2D(uNoise,vO.xz*.83+.3).r-.5))*smoothstep(.35,.6,n.g); N=normalize(N+(m-.5)*.45);
    vec3 c=mix(vec3(.040,.017,.010),vec3(.145,.046,.017),smoothstep(.35,.70,n.r*.6+vK.y*.6)); c=mix(c,vec3(.34,.15,.055),smoothstep(.62,.80,vK.y)*.7); float gl=.75;
    if(vL.z>.5&&vL.z<2.5){ c=mix(vec3(.34,.25,.12),vec3(.50,.42,.22),n.r)*(.55+.6*vK.y); c=mix(c,vec3(.10,.035,.02),smoothstep(.72,1.,vL.y)*.8); gl=.45; } else if(vL.z>3.5){ c=mix(vec3(.20,.055,.02),vec3(.030,.010,.008),smoothstep(.45,1.,vL.y)); gl=1.4; }
    c*=1.-.75*cr*step(vL.z,.5); float sd=smoothstep(.55,.95,N.y+(n.b-.5)*.6)*step(vL.z,.5); c=mix(c,vec3(.40,.215,.115)*(.6+.6*n.g),sd*.50); float ao=.25+.75*vK.x; vec3 o=lit(c*3.0,N,vW,gl*(1.-.8*sd)*(.5+m.g),ao)*(.55+.45*vK.x)+c*uFogColor*.35*ao;
    if(vL.z>2.5&&vL.z<3.5) o=vec3(4.6,2.7,.35)*(.35+.65*pow(abs(dot(normalize(vN),v)),2.)); gl_FragColor=vec4(laserBurn(airFog(o,vW),vW),1.); }` });
class Crawler { // n plates of size s
  constructor(S, n, s, arc) { const F = S.detail < .5 ? A.crawlL : A.crawl, mt = this.m = crawlMat(arc); this.n = n; this.s = s; mt.uniforms.uS.value = s; this.u = mt.uniforms; this.g = new THREE.Group(); S.own.push(mt); const dark = S.detail < .5 ? null : new THREE.ShaderMaterial({ defines: mt.defines, uniforms: mt.uniforms, vertexShader: mt.vertexShader, fragmentShader: '#include <packing>\nvoid main(){ gl_FragColor=packDepthToRGBA(gl_FragCoord.z); }' }); if (dark) S.own.push(dark); for (const [k, from, c] of [['head', 0, 1], ['seg', 1, n - 2], ['tail', n - 1, 1]]) { const b = F[k], g = new THREE.InstancedBufferGeometry(); g.index = b.index; for (const a in b.attributes) g.attributes[a] = b.attributes[a]; g.setAttribute('aN', new THREE.InstancedBufferAttribute(new Float32Array(Array.from({ length: c }, (_, i) => from + i)), 1)); g.instanceCount = c; const o = new THREE.Mesh(g, mt); o.frustumCulled = false; if (dark) { o.castShadow = true; o.customDepthMaterial = dark; } this.g.add(o); S.own.push(g); } S.group.add(this.g); }
}

// ---------- the trails. A list of places with a way up from each and how sharply the ground falls away to either side, walked at an even pace
class Trail {
  constructor(q) { const n = q.length, at = [0]; for (let i = 0; i < n; i++) at.push(at[i] + q[i].p.distanceTo(q[(i + 1) % n].p)); this.len = at[n]; const P = this.P = [], N = this.N = [], K = this.K = []; let j = 0; for (let i = 0; i < NS; i++) { const s = i / NS * this.len; while (at[j + 1] < s) j++; const f = (s - at[j]) / (at[j + 1] - at[j] || 1), a = q[j % n], b = q[(j + 1) % n]; P.push(a.p.clone().lerp(b.p, f)); N.push(a.n.clone().lerp(b.n, f)); K.push(lerp(a.k || 0, b.k || 0, f)); }
    const soft = (A, r, m) => { const w = Math.max(1, Math.round(m / this.len * NS)); for (let k = 0; k < r; k++) { const c = A.map(v => v.clone ? v.clone() : v); for (let i = 0; i < NS; i++) { const a = c[(i + NS - w) % NS], b = c[(i + w) % NS]; if (c[i].clone) A[i].copy(c[i]).multiplyScalar(2).add(a).add(b).multiplyScalar(.25); else A[i] = (c[i] * 2 + a + b) / 4; } } }; soft(P, 3, .30); soft(N, 6, .5); soft(K, 4, .6); this.T = P.map((p, i) => P[(i + 1) % NS].clone().sub(P[(i + NS - 1) % NS]).normalize()); N.forEach((v, i) => v.addScaledVector(this.T[i], -v.dot(this.T[i])).normalize()); }
  at(s, p, n) { const u = ((s / this.len) % 1 + 1) % 1 * NS, i = Math.floor(u) % NS, j = (i + 1) % NS, f = u - Math.floor(u); p.lerpVectors(this.P[i], this.P[j], f); n?.lerpVectors(this.N[i], this.N[j], f).normalize(); return p; }
  nearest(x, y, z) { let m = 1e9, b = 0; this.P.forEach((p, i) => { const d = (p.x - x) ** 2 + (p.y - y) ** 2 + (p.z - z) ** 2; if (d < m) { m = d; b = i; } }); return b / NS * this.len; }
}
const onSand = (S, pts, dip) => { const c = new THREE.CatmullRomCurve3(pts.map(([x, z]) => V(x, 0, z)), false, 'centripetal'), l = c.getLength(), n = Math.ceil(l / .4), o = []; for (let i = 0; i <= n; i++) { const p = c.getPointAt(i / n), h = S.H(p.x, p.z), q = V(S.H(p.x - .7, p.z) - S.H(p.x + .7, p.z), 1.4, S.H(p.x, p.z - .7) - S.H(p.x, p.z + .7)).normalize(); p.y = h - (dip ? dip(i / n, i / n * l) : 0); o.push({ p, n: q, k: 0 }); } return o; };
// up one rib and round it as it goes, along the spine, and down the next
function* overRibs(S, a, b) {
  const line = [[-.6, 20.4, .5], [-.4, 22.2, 4.6], [-.2, 23.6, 8.9], [0, 24.6, 13.8], [.2, 24.8, 18.9], [.4, 24.0, 24.1], [.6, 22.1, 29.3], [.8, 18.4, 33.3], [1.0, 14.5, 36.6], [1.2, 9.6, 38.3], [1.4, 3.9, 38.4], [1.5, .6, 38.4]].map(q => V(q[1], q[2], .3)), cv = new THREE.CatmullRomCurve3(line), out = [], p = V(0, 0, 0), q = V(0, 0, 0), t = V(0, 0, 0), n1 = V(0, 0, 0), n2 = V(0, 0, 0), hit = V(0, 0, 0);
  for (const [rib, dn] of [[a, 0], [b, 1]]) { const sk = new Skin(rib.geo, rib.m), n = 150, turn = 3.2 * TAU * (dn ? -1 : 1), part = []; for (let i = 0; i <= n; i++) { const u = i / n; cv.getPointAt(u, p); cv.getTangentAt(u, t); n1.set(-t.y, t.x, 0).normalize(); n2.crossVectors(t, n1); const an = -.35 + turn * smooth(.10, .92, u) + (dn ? .7 : 0), end = smooth(.90, 1, u); q.copy(p).addScaledVector(n1, Math.cos(an) * 3.4 * (1 - end)).addScaledVector(n2, Math.sin(an) * 3.4 * (1 - end)); if (end > 0) q.y += 5.0 * end; q.applyMatrix4(rib.m); p.applyMatrix4(rib.m); sk.at(q, hit); part.push({ p: hit.clone(), n: q.clone().sub(hit).normalize(), k: .52 * smooth(0, .08, u) * smooth(1, .9, u) }); if (i % 10 === 9) yield; } out.push(...(dn ? part.reverse() : part)); }
  const s = a.s, f = out[0].p, e = out[out.length - 1].p; if (b.s !== s) { out.push(...onSand(S, [[e.x, e.z], [e.x - b.s * 2.2, e.z + .6], [0, (e.z + f.z) / 2], [f.x - s * 2.2, f.z + .6], [f.x, f.z]], u => 3.4 * smooth(0, .07, u) * smooth(1, .93, u)).slice(2, -2)); return out; }   // back the long way, underneath
  out.push(...onSand(S, [[e.x, e.z], [e.x + s * 3.2, e.z + 2.2], [(e.x + f.x) / 2 + s * 5.5, (e.z + f.z) / 2], [f.x + s * 3.0, f.z - 2.4], [f.x, f.z]], u => 0).slice(2, -2)); return out;
}
// out of the eye of something that died looking at the road
function* outOfSkull(S, m, geo, e, x, z, s) {
  const sk = new Skin(geo, m), out = [], hit = V(0, 0, 0), g = (a, b, c) => V(a * e, b, c).applyMatrix4(m), c = (a, b, n, fn) => { for (let i = 0; i < n; i++) fn(a.clone().lerp(b, i / n), i / n); }, up = V(0, 1, 0), low = g(4, 14, -16), inn = g(5, 31, -18), sill = g(16.5, 34.5, -13); c(low, inn, 10, p => out.push({ p, n: up.clone(), k: 0 })); c(inn, sill, 10, p => out.push({ p, n: up.clone(), k: 0 }));
  const guide = new THREE.CatmullRomCurve3([g(19, 37, -11), g(17, 37.5, -6), g(13, 37, -1), g(11.5, 34, 4), g(12, 29.5, 8), g(13, 25, 12), g(14, 19, 15), g(14.5, 12, 15.5), g(14.5, 5, 15.5)]); for (let i = 0; i <= 44; i++) { const q = guide.getPointAt(i / 44); sk.at(q, hit); const h = S.H(q.x, q.z); if (hit.y < h + .15) break; out.push({ p: hit.clone(), n: q.clone().sub(hit).normalize(), k: .25 }); if (i % 6 === 5) yield; }
  const l = out[out.length - 1].p, f = g(14.5, 12, 26); out.push(...onSand(S, [[l.x, l.z], [f.x, f.z], [x - s * 8.4, z + 7.6], [x - s * 9.2, z + 1.5], [x - s * 7.6, z - 6.5], [x - s * 1.5, z - 9.8], [low.x, low.z]], (u, d) => 2.8 * smooth(.78, .93, u)).slice(1)); const h = out[out.length - 1].p; c(h, low, 8, p => out.push({ p, n: up.clone(), k: 0 })); return out;
}
const walk = pts => { const c = new THREE.CatmullRomCurve3(pts.map(([x, z]) => V(x, 0, z)), false, 'centripetal'); return c.getSpacedPoints(Math.ceil(c.getLength() / .8)).map(p => [p.x, p.z]); };
// they choose their ground after the scorpions and before the stones, which then keep off it
const ROUND = [[1.5, 5.5], [-2.5, 9], [-8.4, 7.6], [-9.2, 1.5], [-7.6, -6.5], [-1.5, -9.8], [2.6, -3.5]];
export function burrows(S) {
  const r = rng((S.seed * 13 + 501) >>> 0), H = S.H, dry = z => S.abyss(z) < .02 && S.river(z) < .02, open = (x, z) => dry(z) && H(x, z) > -.9 && Math.abs(x) > 14.6 && !S.lanes.some(l => l.kind === 'slam' && l.s * x > 0 && Math.abs(l.z - z) < 5 && Math.abs(x) < 27) && S.ribs.every(q => q.s * x < 0 || Math.abs(q.z - z) > 4.4 || Math.abs(x) > 25.5) && S.nests.every(o => o.hang || Math.hypot(o.x - x, o.z - z) > 8) && S.loom.every(o => Math.hypot(o.x - x, o.z - z) > 2.3 * o.s + 1 || o.y > 6) && S.rocks.every(o => Math.hypot(o[0] - x, o[1] - z) > o[2] + .9) && S.walks.every(q => Math.hypot(q[0] - x, q[1] - z) > 5), ribbed = (z, d) => S.ribs.some(q => Math.abs(q.z - z) < d);
  S.walks = []; S.holes = []; const claim = (o, W) => { S.holes.push(o); S.walks.push(...W); };
  for (let i = 0; i < 500; i++) { const s = r.sign(), z = lerp(S.z0 - 16, S.z1 + 12, r()), among = ribbed(z, 12), x = s * (among ? r.range(35.5, 38) : r.range(25.5, 30)); if (among && i < 300 || ![-7, -3.5, 0, 3.5, 7].every(d => dry(z + d)) || S.nests.some(o => !o.hang && Math.hypot(o.x - x, o.z - z) < 11.5) || S.loom.some(o => Math.hypot(o.x - x, o.z - z) < 7 + o.s * 2 && o.y < 9)) continue; const W = walk(ROUND.map(([a, b]) => [x + a * s, z + b])); if (!W.every(q => open(...q))) continue; claim({ skull: 1, x, z, s }, [...W, [x, z], [x - 3, z], [x + 3, z], [x, z - 4], [x, z + 3]]); break; }
  for (let j = 0, i = 0; i < 400 && j < 2; i++) { const s = r.sign(), z = lerp(S.z0 - 16, S.z1 + 12, r()), a = r.range(8, 12), among = ribbed(z, a + 5), x = s * (among ? r.range(31.5, 34) : r.range(20.5, 24)), b = 4.4; if (among && i < 240 || S.holes.some(c => Math.abs(c.z - z) < 18)) continue; const P = []; for (let k = 0; k <= 16; k++) { const f = k / 16 * TAU + 1.2; P.push([x + Math.cos(f) * b * (1 + .25 * Math.sin(f * 3)), z + Math.sin(f) * a]); } const W = walk(P); if (!W.every(q => open(...q))) continue; claim({ P, x, z, s, b }, W); j++; }
}
export function* crawlers(S, X, wet) {
  yield* centipede(S.detail < .5); const r = rng((S.seed * 29 + 77) >>> 0), G = S.group, list = [], R = S.ribs, H = S.H;
  // one that lives on the great skeleton
  { const side = s => R.filter(q => q.s === s && !q.broken).sort((a, b) => b.z - a.z), c = []; for (const s of [-1, 1]) { const q = side(s); for (let i = 0; i < q.length - 1; i++) if (q[i].z - q[i + 1].z < 12 && [q[i], q[i + 1]].every(o => !S.nests.some(n => n.hang === o) && !wet(o.z)) && !S.nests.some(n => !n.hang && n.s === s && n.z < q[i].z + 3 && n.z > q[i + 1].z - 3)) c.push([q[i], q[i + 1], Math.abs((S.z0 - q[i].z) / (S.z0 - S.z1) - .4)]); }
    if (!c.length) for (const q of side(-1)) { const o = side(1).find(o => o.z === q.z); if (o && [q, o].every(e => !wet(e.z) && H(e.s * 19, e.z) > -.9 && !S.nests.some(n => n.hang === e || !n.hang && n.s === e.s && Math.abs(n.z - e.z) < 6))) c.push(r() < .5 ? [q, o, r()] : [o, q, r()]); } c.sort((a, b) => a[2] - b[2]); if (c.length) { const [a, b] = c[0], t = new Trail(yield* overRibs(S, a, b)); yield; list.push({ t, n: 27, s: .78, key: t.nearest(a.s * 19.5, 13, a.z), z: a.z + 2, bone: 1 }); } }
  // one that lives in a skull beside the road, and some that only cross the sand and go under it when they feel like it
  for (const o of S.holes) { const { x, z, s } = o;
    if (o.skull) { const geo = S.detail < .5 ? FAR.skull || MDL.skull : MDL.skull, m = m4(x, H(x, z) - 2.3, z, .06, -s * .62, s * .05, .2), k = new THREE.Mesh(geo, MAT.boneGiant); k.applyMatrix4(m); k.castShadow = k.receiveShadow = true; G.add(k); const t = new Trail(yield* outOfSkull(S, m, geo, s > 0 ? -1 : 1, x, z, s)); list.push({ t, n: 20, s: .60, key: t.nearest(x - s * 9, H(x - s * 9, z + 4), z + 4), z: z + 4, watch: 1 }); }
    else { const q = onSand(S, o.P, u => 2.3 * (bump(u, .30, .055) + bump(u, .82, .10))); q.pop(); const t = new Trail(q), kx = x - s * o.b; list.push({ t, n: r.int(20, 25), s: r.range(.62, .74), key: t.nearest(kx, H(kx, z + 2), z + 2), z: z + 2, watch: 1, sand: 1 }); } yield; }
  const tex = chart(list.map(c => c.t)); list.forEach((c, k) => { for (let i = 0; i < NS; i++) tex.image.data[(k * 3 * NS + i) * 4 + 3] = c.t.K[i]; }); S.own.push(tex); const p = V(0, 0, 0), n = V(0, 0, 0), q = V(0, 0, 0);
  for (const [k, c] of list.entries()) { c.b = new Crawler(S, c.n, c.s); const u = c.b.u; u.uP.value = tex; u.uRow.value = k * 3; u.uWay.value = c.t.len; c.head = null; c.r = 0; c.go = 0; c.to = V(-1, 0, 0); c.ph = r() * 9; c.wasUp = 1; }
  S.crawl = list; yield;
  S.actors.push((t, dt, pz) => { const P = S.pl; for (const c of list) { const u = c.b.u, far = pz - c.z; c.b.g.visible = far > -40 && far < 105; if (!c.b.g.visible) continue;
    // it keeps time with you: it gets to the place it likes best just before you do, and some of them wait there
    const from = c.watch ? 36 : 16, stay = c.watch && far < from && far > -9, want = far > from ? c.key - (far - from) * .55 : stay ? c.key : c.key + (from - far) * .5; c.head ??= want - 3; let v = clamp((want - c.head) * 1.4, 0, 7.5); if (!stay) v = Math.max(v, .7 + .4 * Math.sin(t * .5 + c.ph)); if (c.r > .15) v = 0; c.v = (c.v ?? v) + (v - (c.v ?? v)) * Math.min(1, dt * 3); c.head += c.v * dt; c.go += c.v * dt * 3.4 / c.s * .62 + dt * .5;
    const up = stay && Math.abs(c.key - c.head) < 2.4 && c.v < .7 && P && !P.dead ? 1 : 0; c.r += clamp(up - c.r, -dt * .9, dt * 1.3); u.uHead.value = c.head; u.uGo.value = c.go; u.uRear.value = smooth(0, 1, c.r); if (P) { c.t.at(c.head, p, n); q.set(P.x - p.x, 0, P.z - p.z).normalize(); c.to.lerp(q, Math.min(1, dt * 1.6)); u.uTo.value.copy(c.to).normalize(); }
    if (!dt || far > 60) continue; c.t.at(c.head, p, n); const l = P ? Math.hypot(P.x - p.x, P.z - p.z) : 99, on = p.y - S.H(p.x, p.z) > -.15 ? 1 : 0; if (on !== c.wasUp) { c.wasUp = on; S.events.push({ type: 'cePour', x: p.x, z: p.z }); fx.soft.emit(26, { p: [p.x, S.H(p.x, p.z) + .1, p.z], spread: [.8, .1, .8], vel: [0, 2.8, 0], vs: [1.8, 1.6, 1.8], life: 1.3, size: .6, col: SAND, g: -6, drag: .9, grow: 2.4 }); }
    if (c.v > .4 && Math.random() < dt * 9) { const s = c.head - Math.random() * c.n * c.s; c.t.at(s, p, n); if (p.y - S.H(p.x, p.z) > -.4) fx.soft.emit(1, { p: [p.x + n.x * .3, p.y + n.y * .3, p.z + n.z * .3], vel: [0, .2, 0], vs: [.4, .2, .4], life: 1.1, size: .22, col: SAND, g: -2.2, drag: 1, grow: 1.8 }); } c.t.at(c.head - c.n * c.s * .3, p, n); c.say = (c.say ?? .3) - dt * clamp(.25 + c.v * .5, 0, 2.2); if (c.say < 0 && l < 42) { c.say = .30 + Math.random() * .12; S.events.push({ type: c.bone && Math.random() < .22 ? 'ceScrape' : 'ceRun', x: p.x, z: p.z }); } } });
}

// ---------- the one that uses the road. It keeps to the same circle, the same hour and the same reach as what used to live there
export function leaper(S) { // stands in for the worm: a group that is turned about its middle, with the head at the front of a turn of four radians
  const it = centipede(S.detail < .5); while (!it.next().done); const R = A.worm.R, n = 22, s = 4.0 * R / (n + .9), c = new Crawler(S, n, s, 1), g = new THREE.Group(); g.add(c.g); c.u.uR.value = R - .36 * s + .2; c.u.uHead.value = (4.0 - 1.15 * s / R) * c.u.uR.value; c.u.uS.value = s; g.up2 = t => { c.u.uGo.value = t * 16; }; return g;
}
Object.assign(Sound.prototype, {
  ceRun(v, p) { const n = 9, f = 2100 + Math.random() * 500; for (let i = 0; i < n; i++) this.hiss(f + 260 * Math.sin(i * 1.7), f * .8, .018, 1.7 * v * (.5 + .5 * Math.sin((i + .5) / n * Math.PI)), 9, 1, .001, p + (i / n - .5) * .24, i * .036 + Math.random() * .008); },
  ceScrape(v, p) { this.hiss(900, 1500, .34, 1.3 * v, 9, 1, .08, p); this.hiss(1900, 1300, .28, .85 * v, 12, 1, .06, p, .10); },
  cePour(v, p) { this.hiss(700, 2600, .45, .40 * v, .7, 1, .04, p); this.hiss(4600, 2200, 1.7, .20 * v, .8, 1, .25, p, .25); this.tone(90, 44, .4, .22 * v, 'sine', 1, 0, .02, p); this.ceRun(v * .9, p); },
});
