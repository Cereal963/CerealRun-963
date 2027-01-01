// The opening screen: one painting, with the two ways into the game painted on it. The buttons are real, and lie exactly over the painted ones.
const $ = id => document.getElementById(id), clamp = (x, a, b) => Math.max(a, Math.min(b, x)), W = 3200, H = 1800;   // the painting. Every length "in the painting" is in its own pixels
const KEEP = { x: 600, y: 16, w: 2000, h: 1744 };   // in the painting: the title, in both its scripts, and the two buttons. This much is never cut off
const FOOT = 1574, TALL = 144;   // in the painting: where the title ends and the buttons begin, and how tall those are

// Two copies of the painting are kept, one half the size of the other. The small one is enough where it would hardly be enlarged, and on any phone. s: how large one pixel of the painting is, q: screen pixels to a CSS pixel
const half = (s, q) => s * W * Math.min(q, 2) < (q < 2 ? 1627 : 1778);
// The painting's scan lines come every six pixels. Where one lands on nearly, but not quite, a whole number of screen pixels, they beat against the screen in slow waves.
// So near a whole number the painting is drawn at exactly that size, or a little further away from it. The full copy, drawn large, has no such trouble
const steady = (s, q) => { const d = Math.max(178, s * W * q), k = Math.round(d * 6 / W) * W / 6; return Math.round((!half(s, q) && d > 2222 || Math.abs(d - k) > 80 ? d : d * 1.015 >= k ? k : k - 80) / 8) * 8 / W / q; };

// Where everything goes on this screen. s: how large one pixel of the painting is. x1: how much of its width is sharp. bw, bh: the large buttons, for when the painted ones would be too small to press
function layout() {
  const q = devicePixelRatio || 1, vw = innerWidth || 800, vh = innerHeight || 600, css = getComputedStyle($('title')), [t, r, b, l] = ['Top', 'Right', 'Bottom', 'Left'].map(k => parseFloat(css['padding' + k]) || 0), w = vw - l - r, h = vh - t - b;
  const size = s => steady(s, q), px = v => Math.round(v * q) / q, o = { q, vw, vh, x1: W, y1: H };
  o.s = size(Math.min(Math.max(vw / W, vh / H), w / KEEP.w, h / KEEP.h)); const upright = vh > vw * 1.1;
  if (!upright && o.s * TALL >= 44) { // it fills the screen, unless that would cut into what must be kept
    const put = (from, room, keep, len, mid) => { const lo = from - keep * o.s, hi = lo + room - len * o.s; return px(hi < lo ? (lo + hi) / 2 : clamp(mid, lo, hi)); };
    return Object.assign(o, { x: put(l, w, KEEP.x, KEEP.w, (vw - W * o.s) / 2), y: put(t, h, KEEP.y, KEEP.h, (vh - H * o.s) / 2) });
  }
  if (upright) { // the angel and the title across the whole screen, with the large buttons under them. The first one lies over the painted pair
    const bh = clamp(h * .13, 74, 130), gap = clamp(h * .02, 10, 20); o.s = size(Math.min(vw / KEEP.w, (h - bh * 2 - gap * 2) / FOOT)); const bw = Math.min(w - 32, Math.max(520, 1350 * o.s));
    o.y = px(t + (h - bh * 2 - gap - FOOT * o.s) * .42); return Object.assign(o, { x: px(l + (w - W * o.s) / 2), bw, bh, gap, bx: px(l + (w - bw) / 2), by: px(o.y + FOOT * o.s) });
  } // held sideways: down to the title at the foot of the screen, with the large buttons beside it
  const bw = clamp(w * .39, 200, 360), bh = clamp(h * .27, 74, 110), gap = clamp(h * .05, 12, 22); o.s = size(Math.min(vh / FOOT, (w - bw - 28) / KEEP.w)); const free = w - KEEP.w * o.s - bw;
  return Object.assign(o, { x: px(l + free * .4 - KEEP.x * o.s), y: px(vh - FOOT * o.s), x1: KEEP.x + KEEP.w + 120, bw, bh, gap, bx: px(vw - r - bw - free * .3), by: px(t + (h - bh * 2 - gap) / 2) });
}

export function fitArt() {
  const o = layout(), { s, x, y, vw, vh } = o, ways = $('ways'), set = (e, p) => { for (const k in p) k[0] === '-' ? e.style.setProperty(k, p[k] + 'px') : e.style[k] = typeof p[k] === 'number' ? p[k] + 'px' : p[k]; }, all = { left: x, top: y, width: W * s, height: H * s };
  load(o).catch(() => { }); set($('art'), all); ways.classList.toggle('big', !!o.bw); set(ways, o.bw ? { left: o.bx, top: o.by, width: o.bw, height: 'auto', gap: o.gap, '--u': Math.min(o.bh / TALL, o.bw / 580), '--h': o.bh, '--l': 1 / o.q } : { ...all, '--u': s });
  // where an edge of the painting shows, it melts into what lies beyond
  const melt = (at, end, view, a, b) => [at > .5 ? `transparent 0, #000 ${a}px` : '#000 0', at + end * s < view - .5 ? `#000 ${end * s - b}px, transparent ${end * s}px` : '#000 100%'].join(), side = clamp(vw * .03, 12, 56), foot = clamp(vh * .03, 8, 30);
  for (const [e, a, m] of [[$('art'), '90deg', melt(x, o.x1, vw, side, o.x1 < W ? 120 * s : side)], [$('pic'), '180deg', melt(y, H, vh, foot, o.bw ? (H - FOOT) * s : foot)]]) e.style.webkitMaskImage = e.style.maskImage = `linear-gradient(${a}, ${m})`;
  haze(o);
}

// What lies beyond the painting is the painting again, turned over at every edge it meets, and far out of focus
function haze({ s, x, y, vw, vh }) {
  const pic = $('pic'), c = $('haze'), g = c.getContext('2d', { willReadFrequently: true }), k = 64 / Math.min(vw, vh), w = W * s * k, h = H * s * k, X = x * k, Y = y * k; if (!pic.naturalWidth) return;
  const n = c.width = Math.ceil(vw * k), m = c.height = Math.ceil(vh * k); g.imageSmoothingQuality = 'high';
  for (let j = -Math.ceil(Y / h); Y + j * h < m; j++) for (let i = -Math.ceil(X / w); X + i * w < n; i++) { g.setTransform(i & 1 ? -1 : 1, 0, 0, j & 1 ? -1 : 1, X + (i + .5) * w, Y + (j + .5) * h); g.drawImage(pic, -w / 2, -h / 2, w, h); }
  const im = g.getImageData(0, 0, n, m), d = im.data, v = [], R = 2; for (let i = 0; i < d.length; i += 4) { const pale = Math.min(d[i], d[i + 1], d[i + 2]) * .8; for (let c = 0; c < 3; c++) d[i + c] -= pale; } // less its white, or the title would smear across it in grey
  // three running averages each way are as good as a blur
  const run = (at, step, len) => { let a = 0; for (let i = -R; i <= R; i++) a += d[at + clamp(i, 0, len - 1) * step]; for (let i = 0; i < len; i++) { v[i] = a / (R * 2 + 1); a += d[at + Math.min(len - 1, i + R + 1) * step] - d[at + Math.max(0, i - R) * step]; } for (let i = 0; i < len; i++) d[at + i * step] = v[i]; };
  for (let p = 0; p < 9; p++) { for (let i = 0; i < m; i++) run(i * n * 4 + p % 3, 4, n); for (let i = 0; i < n; i++) run(i * 4 + p % 3, n * 4, m); } g.putImageData(im, 0, 0);
}

// Only the copy this screen needs is fetched, and it is never shown before it is whole
let have = 0;
async function load({ s, q } = layout()) {
  const n = half(s, q) ? 1600 : 3200; if (n <= have) return; const old = have; have = n;
  try { const i = new Image(); i.src = `assets/ui/the-last-run-${n}.webp`; await i.decode(); if (n < have) return; $('pic').src = i.src; await $('pic').decode(); } catch (e) { have = old; throw e; }
}

// While the game loads, its name stands where the painting has it, and the bar where the buttons will be
function fitName() { const h = document.querySelector('#load h1'); if (!h) return; const { s, x, y, bx, by, bw, bh, gap } = layout(), r = $('lrow').style; h.style.left = x + W / 2 * s + 'px'; h.style.top = y + 1130 * s + 'px'; h.style.fontSize = 387 * s + 'px'; r.left = (bw ? bx + bw / 2 : x + W / 2 * s) + 'px'; r.top = (bw ? by + bh + gap / 2 : y + 1658 * s) + 'px'; r.width = (bw || 1316 * s) + 'px'; }
fitName(); export const artReady = load(); artReady.catch(() => { });

let bye = 0;
export function showArt(on, focus) {
  const e = $('title'); clearTimeout(bye); $('c').tabIndex = on ? -1 : 0;
  if (on) { e.hidden = false; fitArt(); e.classList.remove('out'); if (focus) $('inf').focus({ preventScroll: true }); } else if (window.TEST) e.hidden = true; else if (!e.hidden) { e.classList.add('out'); bye = setTimeout(() => { e.hidden = true; }, 450); }
}
for (const b of $('ways').children) b.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') b.focus({ preventScroll: true }); });   // the mouse moves the same light the keys do, so only one is ever lit
addEventListener('resize', () => { fitName(); if (!$('title').hidden) fitArt(); });
