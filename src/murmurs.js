// What the roots, the flowers and the walking trees of The Drowned Wood sound like. Made live like everything else, and all of it on a string, so that a pause or the next world cuts it off at once.
import { Sound } from './audio.js';
const R = (a, b) => a + (b - a) * Math.random();
// how far each one carries, and how hard it shakes you
export const HEARD = { rootUp: [46, .7], rootWind: [26, .2], rootSlam: [44, 2.4], kinSwell: [40, 0], kinSpew: [40, .12], kinSigh: [20, 0], padGrowl: [24, .18], padSnap: [26, 1.1], padChew: [20, 0], padOpen: [18, 0], barkCreak: [34, 0], barkKnock: [40, 0], barkSink: [26, .15], giantMoan: [900, 0], giantBurst: [900, 0] };
export const WARNS = ['rootWind', 'rootSlam', 'kinSwell', 'padGrowl', 'padSnap'];   // these mean something is about to hurt: everything that is only atmosphere steps back for them

const duck = Sound.prototype.duck;
Object.assign(Sound.prototype, {
  // ---- what is only atmosphere. It does not begin while a warning is being given or the wall is close, and one that has begun drops back the moment a warning is
  faint(f) { if ((this.dk || 0) > .3 || (this.wall || 0) > .4) return; const b = this.bus, d = this.dim ??= []; this.bus = (p, w) => { const g = b.call(this, p, w); d.push(g); return g; }; this.strung(f); if (d.length > 60) d.splice(0, d.length - 60); },
  duck(v) { duck.call(this, v); if (this.c) for (const g of this.dim || []) g.gain.setTargetAtTime(.2, this.c.currentTime, .05); this.dim = []; },
  // wood giving way a fibre at a time: short knocks of noise, close enough together to be a creak. f0..f1: pitch, r0..r1: seconds between them
  fibres(d, f0, f1, r0, r1, g, p, when = 0, q = 13) { let w = 0; while (w < d) { const u = w / d; this.hiss((f0 + (f1 - f0) * u) * R(.94, 1.06), (f0 + (f1 - f0) * u) * .86, .022, g * (.45 + .55 * Math.sin(u * 3.1)) * R(.6, 1.1), q, 1, .002, p, when + w); w += (r0 + (r1 - r0) * u) * R(.75, 1.3); } },
  splinters(n, d, g, p, when = 0) { for (let i = 0; i < n; i++) { const f = R(1100, 3600); this.hiss(f, f * .5, R(.016, .05), g * R(.3, 1), R(1.5, 5), 1, .001, p + R(-.25, .25), when + d * Math.pow(Math.random(), 1.6)); } },
  soil(d, g, p, when = 0) { this.hiss(1500, 620, d, g * .8, .6, 0, d * .15, p, when); for (let i = 0; i < 9; i++) this.hiss(R(260, 700), R(140, 260), .05, g * R(.3, .9), 1.4, 0, .002, p + R(-.2, .2), when + R(0, d)); },
  // ---- the roots
  rootUp(v, p) { this.strung(() => { this.tone(31, 57, 1.5, .55 * v, 'sawtooth', 1, 0, .5, p); this.hiss(110, 380, 1.5, .60 * v, .7, 1, .4, p); this.fibres(1.5, 150, 330, .085, .030, .62 * v, p); this.splinters(9, 1.4, .30 * v, p, .1); this.soil(1.3, .28 * v, p, .5); }); },
  rootWind(v, p) { this.strung(() => { this.fibres(.66, 190, 460, .052, .017, .80 * v, p); this.tone(50, 92, .68, .40 * v, 'sawtooth', 1, 0, .4, p); this.tone(118, 176, .66, .10 * v, 'triangle', 1, 0, .4, p); this.hiss(240, 620, .66, .24 * v, 1.1, 1, .5, p); }); },
  rootSlam(v, p) { this.strung(() => { this.hiss(3400, 800, .06, .95 * v, .9, 1, .001, p); this.tone(210, 60, .12, .45 * v, 'square', 1, 0, .001, p); this.tone(104, 22, .85, 1.05 * v, 'sine', 2, .01, .003, p); this.hiss(1300, 90, .50, .80 * v, .5, 2, .002, p, .01); this.splinters(13, .45, .50 * v, p, .02); this.soil(.9, .30 * v, p, .14); }); },
  // ---- the ones who flowered: petals coming unstuck, and a breath drawn in through them
  kinSwell(v, p) { this.strung(() => { for (let i = 0; i < 11; i++) { const w = .06 + i * .072, f = R(420, 900) + i * 60; this.hiss(f, f * 2.1, .045, .30 * v, 4, 0, .012, p, w); this.tone(R(130, 190) + i * 9, R(230, 320) + i * 14, .05, .10 * v, 'sine', 0, w, .006, p); } this.hiss(260, 1150, .92, .34 * v, 1.6, 1, .74, p); this.hiss(900, 2600, .92, .10 * v, 4, 1, .8, p); this.tone(88, 213, .92, .20 * v, 'triangle', 1, 0, .6, p); this.tone(93, 226, .92, .11 * v, 'sawtooth', 1, .02, .7, p); }); },
  kinSpew(v, p) { this.strung(() => { this.hiss(1900, 240, .22, .62 * v, .8, 1, .004, p); this.tone(330, 74, .19, .42 * v, 'sine', 1, 0, .003, p); this.hiss(520, 190, .34, .34 * v, 1.2, 1, .01, p, .03); this.hiss(3000, 1300, .50, .09 * v, 2.5, 2, .03, p); }); },
  kinSigh(v, p) { this.faint(() => { const f = R(.85, 1.15); this.hiss(190 * f, 430 * f, 1.5, .20 * v, 2.2, 1, .9, p); this.hiss(430 * f, 150 * f, 1.9, .17 * v, 2.0, 1, .3, p, 1.45); this.tone(62 * f, 55 * f, 1.8, .07 * v, 'triangle', 1, 1.4, .5, p); }); },
  // ---- the traps: a growl for as long as it is safe to leave, the jaws, what follows, and the slow opening
  padGrowl(v, p) { this.strung(() => { for (let i = 0; i < 19; i++) { const w = i * .049, k = .35 + .65 * i / 19; this.tone(R(52, 60) + i * 2.1, R(38, 46) + i * 1.6, .060, .46 * v * k, 'sawtooth', 1, w, .008, p); this.hiss(210 + i * 16, 120, .050, .44 * v * k, 2.2, 1, .006, p, w); } this.hiss(600, 1700, .92, .13 * v, 3, 1, .7, p); }); },
  padSnap(v, p) { this.strung(() => { this.hiss(700, 3000, .10, .50 * v, .8, 0, .05, p); this.hiss(4200, 420, .08, 1.15 * v, 1.0, 1, .001, p, .10); this.tone(165, 38, .30, 1.0 * v, 'sine', 1, .10, .002, p); for (let i = 0; i < 9; i++) this.hiss(R(2400, 4600), R(1200, 2000), .016, .42 * v, 5, 1, .001, p + R(-.2, .2), .11 + i * .013); this.hiss(900, 260, .28, .42 * v, 1.1, 1, .01, p, .15); }); },
  padChew(v, p) { this.faint(() => { let w = 0; for (let i = 0; i < 3; i++) { this.hiss(R(320, 520), R(150, 240), .15, .32 * v, 1.6, 0, .05, p, w); this.hiss(R(1500, 2300), 800, .035, .16 * v, 3, 0, .003, p, w + .10); this.tone(R(70, 96), R(44, 56), .13, .22 * v, 'triangle', 0, w, .03, p); w += R(.24, .36); } }); },
  padOpen(v, p) { this.faint(() => { this.fibres(.62, 260, 170, .030, .075, .34 * v, p); this.hiss(240, 700, .60, .20 * v, 1.8, 1, .3, p); for (let i = 0; i < 6; i++) this.tone(R(150, 220), R(260, 380), .045, .07 * v, 'sine', 0, .08 + i * .085, .006, p); }); },
  // ---- the trees that are not trees
  barkCreak(v, p) { this.faint(() => { const f = R(.7, 1.25); this.fibres(R(.5, 1.3), 210 * f, 330 * f, R(.05, .08), R(.02, .07), .34 * v, p); this.tone(66 * f, 52 * f, .9, .09 * v, 'triangle', 1, 0, .2, p); }); },
  barkKnock(v, p) { this.faint(() => { const f = R(150, 260), n = 2 + Math.random() * 3 | 0; let w = 0; for (let i = 0; i < n; i++) { this.tone(f, f * .82, .12, .24 * v, 'sine', 2, w, .002, p); this.tone(f * 2.7, f * 2.3, .05, .07 * v, 'triangle', 2, w, .001, p); this.hiss(f * 5, f * 3, .018, .20 * v, 3, 1, .001, p, w); w += R(.16, .42); } }); },
  barkSink(v, p) { this.faint(() => { this.fibres(1.0, 300, 130, .030, .070, .34 * v, p); this.soil(1.2, .30 * v, p, .1); this.tone(58, 34, 1.1, .26 * v, 'triangle', 1, 0, .2, p); }); },
  // ---- and the two beyond the lake. So low and so far off that it is hard to say when it began
  giantMoan(v, p) { this.faint(() => { const f = R(.84, 1.12), d = R(4.5, 6.5); for (const [m, g, y] of [[1, .17, 'triangle'], [1.498, .07, 'sine'], [2.01, .04, 'sawtooth'], [2.83, .014, 'sine']]) { this.tone(39 * f * m, 58 * f * m, d * .45, g * v, y, 2, 0, d * .3, p); this.tone(57 * f * m, 34 * f * m, d * .62, g * v, y, 2, d * .38, d * .2, p * .6); } this.hiss(120, 330, d, .10 * v, 1.4, 2, d * .5, p); }); },
  giantBurst(v, p) { this.faint(() => { this.tone(70, 26, 1.9, .22 * v, 'sine', 2, 0, .05, p); this.hiss(190, 700, 2.4, .20 * v, .8, 2, .25, p); this.hiss(1900, 3300, 3.2, .018 * v, 2, 2, 1.2, p, .6); }); },
});
