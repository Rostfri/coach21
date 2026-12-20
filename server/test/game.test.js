import { test } from 'node:test';
import assert from 'node:assert/strict';
import { Game, newTable, total, natural, hilo, val } from '../src/game.js';

const C = (r, s = '♠') => ({ r, s });
// Fast slumpfrö, så att testerna ger samma kortföljd varje gång.
const seeded = (seed = 21) => () => { seed = (seed + 0x6D2B79F5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
// Bygg en sko där korten dras i given ordning (pop tar från slutet).
function rigged(rules, cards) {
  const st = newTable('ABCD', rules);
  const g = new Game(st, seeded(), () => 1000);
  g.shuffle = function () { this.s.shoe = Array.from({ length: 300 }, () => C(5)); this.s.seen = Array(11).fill(0); };
  g.shuffle();
  st.shoe.push(...cards.slice().reverse());
  return g;
}
function seat(g, n) { const ids = []; for (let i = 0; i < n; i++) { const id = 'player' + i + 'xxxxxxxxxxxx'; g.join(id); ids.push(id); } return ids; }

test('giv: varje spelare får två kort, dealern ett öppet och ett dolt', () => {
  const g = rigged({ decks: 6 }, [C(10), C(9), C(7), C(8), C(6), C(2)]); // p0, p1, dealer up, p0, p1, hole
  const [a, b] = seat(g, 2);
  g.ready(a); assert.equal(g.s.phase, 'waiting');
  g.ready(b); assert.equal(g.s.phase, 'playing');
  assert.deepEqual(g.s.seats[0].hands[0].cards.map(c => c.r), [10, 8]);
  assert.deepEqual(g.s.seats[1].hands[0].cards.map(c => c.r), [9, 6]);
  assert.deepEqual(g.s.dealer.map(c => c.r), [7, 2]);
  const v = g.view(a);
  assert.equal(v.dealer[1], null); assert.equal(v.you, 0); assert.deepEqual(v.turn, { seat: 0, hand: 0 });
  assert.equal(v.pool[2], 1, 'dolt kort räknas som osett');
  assert.equal(JSON.stringify(v).includes('shoe'), false);
});

test('turordning och fel spelare kan inte agera', () => {
  const g = rigged({}, [C(10), C(9), C(7), C(8), C(6), C(10), C(3)]);
  const [a, b] = seat(g, 2); g.ready(a); g.ready(b);
  assert.equal(g.act(b, 'stand'), false);
  assert.equal(g.act(a, 'stand'), true);
  assert.deepEqual(g.s.turn, { seat: 1, hand: 0 });
  assert.equal(g.act(b, 'hit'), true); // 9+6+3 = 18
  assert.equal(g.act(b, 'stand'), true);
  assert.equal(g.s.phase, 'done');
  // dealer 7+10 = 17 stannar. p0 18 vinner, p1 18 vinner
  assert.deepEqual(g.s.seats[0].res, [1]); assert.deepEqual(g.s.seats[1].res, [1]);
});

test('dealern kollar blackjack: alla förlorar utom spelare med blackjack', () => {
  const g = rigged({}, [C(1), C(9), C(1), C(10), C(8), C(13)]);
  const [a, b] = seat(g, 2); g.ready(a); g.ready(b);
  assert.equal(g.s.phase, 'done');
  assert.deepEqual(g.s.seats[0].res, [0]); assert.deepEqual(g.s.seats[1].res, [-1]);
});

test('blackjack betalar 1,5 och hoppas över i turordningen', () => {
  const g = rigged({}, [C(1), C(10), C(9), C(12), C(7), C(8)]);
  const [a, b] = seat(g, 2); g.ready(a); g.ready(b);
  assert.deepEqual(g.s.turn, { seat: 1, hand: 0 });
  g.act(b, 'stand');
  assert.deepEqual(g.s.seats[0].res, [1.5]); // dealer 9+8 = 17, p1 17 oavgjort
  assert.deepEqual(g.s.seats[1].res, [0]);
});

test('dubbla: ett kort, dubbel insats', () => {
  const g = rigged({}, [C(6), C(6), C(5), C(10), C(10)]);
  const [a] = seat(g, 1); g.ready(a);
  g.act(a, 'double');
  assert.equal(g.s.seats[0].hands[0].stake, 2);
  assert.equal(g.s.phase, 'done'); // 6+5+10 = 21, dealer 6+10 = 16 drar 5 → 21? skon har femmor
  assert.equal(total(g.s.dealer).n, 21); assert.deepEqual(g.s.seats[0].res, [0]);
});

test('dela: två händer, dubbla efter delning, max fyra händer', () => {
  const g = rigged({}, [C(8), C(6), C(8), C(10), C(8), C(8), C(3), C(10), C(10), C(10), C(10)]);
  const [a] = seat(g, 1); g.ready(a);
  assert.equal(g.act(a, 'split'), true); // hand0: 8,8  hand1: 8,3
  assert.equal(g.s.seats[0].hands.length, 2);
  assert.equal(g.act(a, 'split'), true); // hand0: 8,10 hand1: 8,8 hand2: 8,3 → vänta: kort i ordning
  const p = g.s.seats[0];
  assert.equal(p.hands.length, 3);
  assert.equal(p.hands.every(h => h.fromSplit), true);
});

test('delade ess får ett kort och spelas inte vidare', () => {
  const g = rigged({}, [C(1), C(6), C(1), C(10), C(9), C(2)]);
  const [a] = seat(g, 1); g.ready(a);
  g.act(a, 'split');
  assert.equal(g.s.phase, 'done');
  assert.equal(g.s.seats[0].hands.length, 2);
  assert.equal(natural(g.s.seats[0].hands[1]), false, '21 efter delning är inte blackjack');
});

test('ge upp: bara när regeln är på och bara på första handen', () => {
  const g1 = rigged({ surr: false }, [C(10), C(10), C(6), C(9), C(7)]);
  const [a] = seat(g1, 1); g1.ready(a);
  assert.equal(g1.act(a, 'surrender'), false);
  const g2 = rigged({ surr: true }, [C(10), C(10), C(6), C(9), C(7)]);
  const [b] = seat(g2, 1); g2.ready(b);
  assert.equal(g2.act(b, 'surrender'), true);
  assert.deepEqual(g2.s.seats[0].res, [-0.5]);
  assert.equal(g2.s.dealer.length, 2, 'dealern drar inte när alla gett upp');
});

test('dealern drar på mjuk 17 bara med H17', () => {
  for (const [h17, len] of [[false, 2], [true, 3]]) {
    const g = rigged({ h17 }, [C(10), C(1), C(10), C(6), C(3)]);
    const [a] = seat(g, 1); g.ready(a); g.act(a, 'stand');
    assert.equal(g.s.dealer.length, len);
  }
});

test('frånkoppling under egen tur: handen stannar och spelet går vidare', () => {
  const g = rigged({}, [C(10), C(9), C(7), C(8), C(6), C(10)]);
  const [a, b] = seat(g, 2); g.ready(a); g.ready(b);
  g.drop(a);
  assert.deepEqual(g.s.turn, { seat: 1, hand: 0 });
  g.act(b, 'stand');
  assert.equal(g.s.phase, 'done');
  assert.equal(g.s.seats[0], null, 'frånkopplad spelare tas bort efter omgången');
});

test('tidsgräns: handen stannar efter 60 s', () => {
  const st = newTable('ABCD', {}); let t = 0;
  const g = new Game(st, seeded(), () => t);
  const [a, b] = seat(g, 2); g.ready(a); g.ready(b);
  if (g.s.phase !== 'playing') return;
  const before = JSON.stringify(g.s.turn);
  t = 59000; assert.equal(g.timeout(), false);
  t = 61000; assert.equal(g.timeout(), true);
  assert.notEqual(JSON.stringify(g.s.turn), before);
});

test('bordet är fullt vid fyra spelare, och samma id återansluter till samma plats', () => {
  const g = new Game(newTable('ABCD', {}), seeded());
  const ids = seat(g, 4);
  assert.equal(g.join('another0000000000000'), -1);
  g.drop(ids[2]);
  assert.equal(g.s.seats[2], null);
  assert.equal(g.join('another0000000000000'), 2);
});

test('löpande räkning och osedda kort stämmer över många omgångar', () => {
  const g = new Game(newTable('ABCD', { decks: 2 }), seeded());
  const [a, b] = seat(g, 2);
  for (let r = 0; r < 300; r++) {
    g.ready(a); g.ready(b);
    let guard = 0;
    while (g.s.phase === 'playing' && guard++ < 50) {
      const t = g.s.turn, id = [a, b][t.seat], h = g.s.seats[t.seat].hands[t.hand];
      g.act(id, total(h.cards).n < 17 ? (h.cards.length === 2 && val(h.cards[0]) === val(h.cards[1]) ? 'split' : 'hit') : 'stand');
    }
    assert.equal(g.s.phase, 'done');
    const v = g.view(a);
    const all = [...g.s.shoe];
    const seenCount = v.pool.reduce((x, y) => x + y, 0) + g.s.seen.reduce((x, y) => x + y, 0);
    assert.equal(seenCount, 104, 'alla kort är antingen sedda eller kvar i skon');
    let rc = 0; for (let v2 = 1; v2 <= 10; v2++) rc += g.s.seen[v2] * hilo({ r: v2 });
    assert.equal(v.rc, rc);
    assert.equal(v.left, all.length);
  }
});

test('gäst utan Pro: tid räknas per giv och spärrad gäst hindrar inte bordet', async () => {
  const { GUEST_MS } = await import('../src/game.js');
  let t = 1000; const g = new Game(newTable('ABCD', {}), seeded(), () => t);
  const [a, b] = seat(g, 2);
  g.s.seats[1].guest = true;
  const play = () => { let n = 0; while (g.s.phase === 'playing' && n++ < 50) { const tt = g.s.turn; g.act([a, b][tt.seat], 'stand'); } };
  g.ready(a); g.ready(b); play();
  assert.deepEqual(g.tickGuests().length, 0, 'första given ger ingen tid');
  t += 10 * 60 * 1000;
  g.ready(a); g.ready(b); play();
  const ticks = g.tickGuests();
  assert.equal(ticks.length, 1); assert.equal(ticks[0][1], 5 * 60 * 1000, 'högst 5 min per giv');
  g.setUsed(g.s.seats[1], GUEST_MS);
  assert.equal(g.view(b).guestLeft, 0);
  assert.equal(g.ready(b), false, 'spärrad gäst kan inte vara redo');
  g.ready(a);
  assert.equal(g.s.phase, 'playing', 'bordet delar ut utan den spärrade gästen');
  assert.equal(g.s.seats[1].inRound, false);
  assert.equal(g.view(a).guestLeft, null);
});

test('värdens månadspott: när den är slut spärras alla gäster vid bordet', async () => {
  const { HOST_MS } = await import('../src/game.js');
  const g = new Game(newTable('ABCD', {}), seeded(), () => 1000);
  const [a, b, c] = seat(g, 3);
  g.s.host = a; g.s.seats[1].guest = true; g.s.seats[2].guest = true;
  g.setHostUsed(HOST_MS - 60000);
  assert.equal(g.view(b).guestLeft, 60000, 'gästens tid begränsas av potten');
  assert.equal(g.view(a).hostLeft, 60000); assert.equal(g.view(b).hostLeft, null);
  g.setHostUsed(HOST_MS);
  assert.equal(g.s.seats[1].blocked && g.s.seats[2].blocked, true);
  assert.equal(g.view(c).why, 'host');
  g.ready(a); assert.equal(g.s.phase, 'playing');
});

test('värdens veckotid: när den är slut delas inga fler kort ut, utom med Pro Plus', async () => {
  const { WEEK_MS } = await import('../src/game.js');
  let t = 1000; const g = new Game(newTable('ABCD', {}), seeded(), () => t);
  const [a] = seat(g, 1); g.s.host = a;
  const play = () => { let n = 0; while (g.s.phase === 'playing' && n++ < 50) g.act(a, 'stand'); };
  g.ready(a); play();
  assert.equal(g.tickTable(), 0); t += 60000; assert.equal(g.tickTable(), 60000);
  g.s.hostWeek = WEEK_MS;
  assert.equal(g.view(a).weekLeft, 0);
  g.ready(a); assert.notEqual(g.s.phase, 'playing'); assert.equal(g.view(a).paused, 'week');
  g.s.hostSub = true; g.ready(a);
  // Rundan har delats ut. Vid blackjack direkt är den redan klar ('done'), annars pågår den.
  assert.ok(['playing', 'done'].includes(g.s.phase), g.s.phase); assert.notEqual(g.view(a).paused, 'week');
  assert.equal(g.view(a).weekLeft, null);
});
