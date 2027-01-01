// The order of the worlds in an Infinite run: all eight shuffled, then shuffled again, for as long as you last. It comes from the run's seed alone.
import { rng } from './core.js';
export class Deal {
  constructor(worlds, seed) { this.worlds = worlds; this.seed = seed; this.q = []; this.rounds = 0; }   // q: every world played so far, then the ones to come
  shuffle(n) { // one more round of every world, less any still waiting from the last. It never opens with the world that closed the one before
    const late = this.q.slice(n), a = this.worlds.filter(w => !late.includes(w)), r = rng(this.seed * 4099 + this.rounds++ * 131 + 17), swap = (i, j) => { [a[i], a[j]] = [a[j], a[i]]; };
    for (let i = a.length - 1; i > 0; i--) swap(i, r.int(0, i)); if (a[0] === this.q[this.q.length - 1]) swap(0, r.int(1, a.length - 1)); this.q.push(...a);
  }
  // the n-th world. One that is not here yet lets the nearest one that is go first, and is next in line itself, so none is ever left out. No world follows itself
  turn(n, here = () => true) {
    let j = n; for (; ; j++) { if (j >= this.q.length) this.shuffle(n); if (here(this.q[j]) && this.q[j] !== this.q[n - 1]) break; }
    if (j > n) this.q.splice(n, 0, ...this.q.splice(j, 1)); return this.q[n];
  }
}
