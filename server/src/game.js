// 21Mentor – spelregler för "Spela med kompis". Ren logik utan nätverk, så att den kan testas i node.
export const MAX_SEATS = 4;
export const TURN_MS = 60000;
export const GUEST_MS = 60 * 60 * 1000; // gratistid per dag för gäster utan Pro
export const HOST_MS = 10 * 60 * 60 * 1000; // gratistid en Pro-värd kan ge bort per månad
export const WEEK_MS = 10 * 60 * 60 * 1000; // bordstid per vecka som ingår i Pro (Pro Plus: obegränsat)
export const TICK_MAX = 5 * 60 * 1000;

export function val(c) { return Math.min(c.r, 10); }
export function hilo(c) { const v = val(c); return v >= 2 && v <= 6 ? 1 : v === 10 || v === 1 ? -1 : 0; }
export function total(a) {
  const n = a.reduce((s, c) => s + val(c), 0), soft = a.some(c => c.r === 1) && n + 10 <= 21;
  return { n: n + (soft ? 10 : 0), soft };
}
export function natural(h) { return !h.fromSplit && h.cards.length === 2 && total(h.cards).n === 21; }
function dealerMustHit(a, h17) { const t = total(a); return t.n < 17 || (h17 && t.n === 17 && t.soft); }

export function legal(h, handsInSeat, rules) {
  const first = h.cards.length === 2 && !h.lock && !h.done;
  return {
    hit: !h.lock && !h.done,
    stand: !h.done,
    double: first,
    split: first && val(h.cards[0]) === val(h.cards[1]) && handsInSeat < 4,
    surrender: !!rules.surr && first && handsInSeat === 1 && !h.fromSplit,
  };
}

export function newTable(code, rules) {
  return {
    code,
    rules: {
      decks: [1, 2, 4, 6, 8].includes(+rules.decks) ? +rules.decks : 6,
      h17: !!rules.h17,
      surr: !!rules.surr,
    },
    shoe: [], seen: Array(11).fill(0), seats: Array(MAX_SEATS).fill(null),
    dealer: [], phase: 'waiting', turn: null, round: 0, reshuffled: false, deadline: 0,
  };
}

export class Game {
  constructor(state, rnd = Math.random, now = Date.now) { this.s = state; this.rnd = rnd; this.now = now; }

  seatOf(id) { return this.s.seats.findIndex(p => p && p.id === id); }

  join(id) {
    let i = this.seatOf(id);
    if (i >= 0) { this.s.seats[i].online = true; this.s.seats[i].left = false; return i; }
    i = this.s.seats.findIndex(p => !p);
    if (i < 0) return -1;
    this.s.seats[i] = { id, online: true, left: false, ready: false, inRound: false, hands: [], res: null, guest: false, used: 0, blocked: false, tick: 0 };
    return i;
  }

  // Spelaren tappar anslutningen eller lämnar bordet.
  drop(id, leave = false) {
    const i = this.seatOf(id); if (i < 0) return;
    const p = this.s.seats[i];
    p.online = false; p.ready = false;
    if (leave) p.left = true;
    if (this.s.phase === 'playing' && this.s.turn && this.s.turn.seat === i) {
      for (const h of p.hands) h.done = true;
      this.next();
    }
    if (this.s.phase !== 'playing') {
      if (leave || !p.inRound) this.s.seats[i] = null;
      this.maybeDeal();
    }
  }

  ready(id) {
    const i = this.seatOf(id); if (i < 0 || this.s.phase === 'playing' || this.s.seats[i].blocked) return false;
    this.s.seats[i].ready = true;
    this.maybeDeal();
    return true;
  }

  maybeDeal() {
    if (this.s.phase === 'playing') return;
    const on = this.s.seats.filter(p => p && p.online && !p.blocked);
    if (this.weekOut()) { this.s.paused = 'week'; return; }
    this.s.paused = null;
    if (on.length && on.every(p => p.ready)) this.deal();
  }

  shuffle() {
    const s = this.s; s.shoe = []; s.seen = Array(11).fill(0);
    for (let d = 0; d < s.rules.decks; d++) for (const su of ['♠', '♥', '♦', '♣']) for (let r = 1; r <= 13; r++) s.shoe.push({ r, s: su });
    for (let i = s.shoe.length - 1; i > 0; i--) { const j = Math.floor(this.rnd() * (i + 1)); [s.shoe[i], s.shoe[j]] = [s.shoe[j], s.shoe[i]]; }
  }

  draw(visible = true) {
    if (!this.s.shoe.length) this.shuffle();
    const c = this.s.shoe.pop();
    if (visible) this.s.seen[val(c)]++;
    return c;
  }

  deal() {
    const s = this.s;
    s.seats = s.seats.map(p => p && (p.left || !p.online) ? null : p);
    s.reshuffled = false;
    if (!s.shoe.length || s.shoe.length < s.rules.decks * 52 * 0.25) { s.reshuffled = s.round > 0; this.shuffle(); }
    const players = [];
    s.seats.forEach(p => { if (!p) return; p.res = null; p.inRound = p.ready; p.ready = false; p.hands = p.inRound ? [{ cards: [], stake: 1 }] : []; if (p.inRound) players.push(p); });
    if (!players.length) return;
    for (const p of players) p.hands[0].cards.push(this.draw());
    s.dealer = [this.draw()];
    for (const p of players) p.hands[0].cards.push(this.draw());
    s.dealer.push(this.draw(false));
    s.round++; s.phase = 'playing'; s.turn = null;
    const up = val(s.dealer[0]);
    if ((up === 1 || up === 10) && total(s.dealer).n === 21) return this.finish();
    for (const p of players) if (natural(p.hands[0])) p.hands[0].done = true;
    this.next();
  }

  // Hitta nästa hand som ska spelas, annars spelar dealern.
  next() {
    const s = this.s;
    for (let i = 0; i < s.seats.length; i++) {
      const p = s.seats[i]; if (!p || !p.inRound) continue;
      for (let j = 0; j < p.hands.length; j++) {
        const h = p.hands[j]; if (h.done) continue;
        if (h.lock || total(h.cards).n >= 21) { h.done = true; continue; }
        s.turn = { seat: i, hand: j }; s.deadline = this.now() + TURN_MS; return;
      }
    }
    this.finish();
  }

  act(id, a) {
    const s = this.s, i = this.seatOf(id);
    if (s.phase !== 'playing' || !s.turn || s.turn.seat !== i) return false;
    const p = s.seats[i], h = p.hands[s.turn.hand];
    if (!h || !legal(h, p.hands.length, s.rules)[a]) return false;
    if (a === 'surrender') { h.surr = true; h.done = true; }
    else if (a === 'split') {
      const c = h.cards.pop(), ace = c.r === 1;
      h.cards.push(this.draw()); h.fromSplit = true; h.lock = ace;
      p.hands.splice(s.turn.hand + 1, 0, { cards: [c, this.draw()], stake: 1, fromSplit: true, lock: ace });
      if (ace) { h.done = true; p.hands[s.turn.hand + 1].done = true; }
    }
    else if (a === 'stand') h.done = true;
    else { h.cards.push(this.draw()); if (a === 'double') { h.stake = 2; h.done = true; } }
    this.next();
    return true;
  }

  // Tiden för draget har gått ut: handen stannar.
  timeout() {
    const s = this.s;
    if (s.phase !== 'playing' || !s.turn || this.now() < s.deadline) return false;
    const p = s.seats[s.turn.seat]; p.hands[s.turn.hand].done = true;
    this.next();
    return true;
  }

  finish() {
    const s = this.s; s.phase = 'done'; s.turn = null; s.deadline = 0;
    s.seen[val(s.dealer[1])]++;
    const players = s.seats.filter(p => p && p.inRound);
    const dbj = s.dealer.length === 2 && total(s.dealer).n === 21;
    if (!dbj && players.some(p => p.hands.some(h => !h.surr && total(h.cards).n <= 21 && !natural(h))))
      while (dealerMustHit(s.dealer, s.rules.h17)) s.dealer.push(this.draw());
    const dn = total(s.dealer).n;
    for (const p of players) {
      p.res = p.hands.map(h => {
        const n = total(h.cards).n;
        return h.surr ? -0.5 : n > 21 ? -h.stake : dbj ? (natural(h) ? 0 : -h.stake) : natural(h) ? 1.5 : dn > 21 || n > dn ? h.stake : n === dn ? 0 : -h.stake;
      });
      for (const h of p.hands) h.done = true;
    }
    s.seats.forEach((p, i) => { if (p && (p.left || !p.online)) s.seats[i] = null; });
  }

  // Gästers speltid: räknas vid varje giv, högst 5 min åt gången. Returnerar gäster som fått ny tid.
  tickGuests() {
    const now = this.now(), out = [];
    for (const p of this.s.seats) {
      if (!p || !p.guest || !p.inRound) continue;
      const d = p.tick ? Math.min(now - p.tick, TICK_MAX) : 0;
      p.tick = now;
      if (d > 0) out.push([p, d]);
    }
    return out;
  }
  weekLeft() { return this.s.hostSub ? null : Math.max(0, (this.s.weekCap || WEEK_MS) - (this.s.hostWeek || 0)); }
  weekOut() { const l = this.weekLeft(); return l !== null && l <= 0; }
  // Bordets speltid (en gång per bord, inte per spelare) räknas mot värdens veckotid.
  tickTable() {
    const now = this.now(), d = this.s.tableTick ? Math.min(now - this.s.tableTick, TICK_MAX) : 0;
    this.s.tableTick = now; return d;
  }
  hostLeft() { if (this.s.hostSub) return Infinity; return Math.max(0, (this.s.hostCap || HOST_MS) - (this.s.hostUsed || 0)); }
  setUsed(p, used) {
    p.used = used;
    const day = p.guest && used >= (this.s.limit || GUEST_MS), host = p.guest && this.hostLeft() <= 0;
    p.blocked = day || host; p.why = host ? 'host' : day ? 'day' : null;
    if (p.blocked) p.ready = false;
  }
  setHostUsed(ms) { this.s.hostUsed = ms; for (const p of this.s.seats) if (p && p.guest) this.setUsed(p, p.used); }

  // Det som skickas till en spelare. Skon och dealerns dolda kort skickas aldrig.
  view(id) {
    const s = this.s, hidden = s.phase === 'playing';
    const pool = Array(11).fill(0);
    for (const c of s.shoe) pool[val(c)]++;
    if (hidden && s.dealer[1]) pool[val(s.dealer[1])]++;
    let rc = 0;
    for (let v = 1; v <= 10; v++) rc += s.seen[v] * (v >= 2 && v <= 6 ? 1 : v === 10 || v === 1 ? -1 : 0);
    return {
      t: 'state', code: s.code, rules: s.rules, phase: s.phase, round: s.round, reshuffled: s.reshuffled,
      you: this.seatOf(id), turn: s.turn, guestLeft: (p => p && p.guest ? Math.max(0, Math.min((s.limit || GUEST_MS) - p.used, this.hostLeft())) : null)(s.seats[this.seatOf(id)]),
      why: (p => p && p.why || null)(s.seats[this.seatOf(id)]), hostLeft: s.host && s.host === id ? this.hostLeft() : null,
      weekLeft: s.host && s.host === id ? this.weekLeft() : null, paused: s.paused || null, left: s.shoe.length + (hidden ? 1 : 0), pool, rc,
      dealer: hidden ? [s.dealer[0], null] : s.dealer,
      seats: s.seats.map(p => p && { online: p.online, ready: p.ready, inRound: p.inRound, res: p.res, blocked: !!p.blocked,
        hands: p.hands.map(h => ({ cards: h.cards, stake: h.stake, surr: !!h.surr, done: !!h.done, fromSplit: !!h.fromSplit, lock: !!h.lock })) }),
    };
  }
}
