import { test } from 'node:test';
import assert from 'node:assert/strict';
import { open, C } from './app.js';

const PLAY = { c21mode: 'play' }, COUNT = { c21mode: 'count', c21ms: JSON.stringify({ count: { bots: 0, ins: true, dev: false, clock: 0 } }) };
// Kör testet mot en nystartad app med 1 000 marker och insats 10.
function game(name, store, fn) {
  test(name, () => {
    const a = open(store);
    try {
      a.run('bank=1000;bet=10;done=true;handMoney=false;history=[];rounds=points=decisions=correct=0');
      fn(a);
      assert.deepEqual(a.errors, [], 'inga skriptfel på sidan');
    } finally { a.close(); }
  });
}

/* ---------- Marker ---------- */
game('ta kort kostar inga extra marker', PLAY, a => {
  a.deal(C(8), C(10), C(2), C(10), C(2), C(3), C(10)); // 12 mot 8, drar 2, 3 och 10
  assert.equal(a.bank(), 990);
  a.click('hit'); assert.equal(a.bank(), 990);
  a.click('hit'); assert.equal(a.bank(), 990);
  a.click('hit'); // 27, tjock
  assert.equal(a.run('done'), true);
  assert.equal(a.bank(), 990);
});

game('vinst efter flera kort ger tillbaka insatsen plus lika mycket', PLAY, a => {
  a.deal(C(8), C(10), C(2), C(10), C(2), C(6)); // 12 + 2 + 6 = 20 mot 18
  a.click('hit'); a.click('hit'); a.click('stand');
  assert.equal(a.bank(), 1010);
});

game('oavgjort efter ett kort lämnar saldot orört', PLAY, a => {
  a.deal(C(8), C(10), C(2), C(10), C(6)); // 18 mot 18
  a.click('hit'); a.click('stand');
  assert.equal(a.bank(), 1000);
});

game('dubbla drar exakt en insats till', PLAY, a => {
  a.deal(C(6), C(5), C(6), C(10), C(2), C(10)); // 11 + 2 = 13, dealern 16 + 10 = tjock
  a.click('double');
  assert.equal(a.bank(), 1020);
  a.deal(C(10), C(5), C(6), C(10), C(2)); // 13 mot 20
  a.click('double');
  assert.equal(a.bank(), 1000);
});

game('dela drar en insats till, men kort på de delade händerna gör det inte', PLAY, a => {
  a.deal(C(10), C(8), C(8), C(7), C(2), C(3), C(10), C(10)); // 8+2+10 = 20 och 8+3+10 = 21 mot 17
  a.click('split'); assert.equal(a.bank(), 980);
  a.click('hit'); assert.equal(a.bank(), 980);
  a.click('stand'); a.click('hit');
  assert.equal(a.run('done'), true);
  assert.equal(a.bank(), 1020);
});

game('blackjack betalar 3:2', PLAY, a => {
  a.deal(C(9), C(1), C(13), C(9));
  assert.equal(a.bank(), 1015);
});

game('ge upp kostar halva insatsen', PLAY, a => {
  a.run('R.surr=true'); a.deal(C(10), C(10), C(6), C(7));
  a.click('surrender');
  assert.equal(a.bank(), 995);
});

/* ---------- Försäkring ---------- */
game('försäkring erbjuds bara mot ess och bara när den är på', COUNT, a => {
  for (let r = 1; r <= 13; r++) {
    a.run('R.ins=true'); a.deal(C(r), C(10), C(7), C(9));
    assert.equal(a.asksInsurance(), r === 1, `dealerns kort ${r}`);
  }
  a.run('insAsk=false;R.ins=false'); a.deal(C(1), C(10), C(7), C(9));
  assert.equal(a.asksInsurance(), false);
});

game('försäkringsfrågan försvinner när försäkring stängs av', COUNT, a => {
  a.deal(C(1), C(10), C(7), C(9)); assert.equal(a.asksInsurance(), true);
  a.rig(C(9), C(10), C(2), C(8)); a.choose('ins', '0');
  assert.equal(a.asksInsurance(), false);
  a.click('hit'); // handen går att spela direkt
  assert.equal(a.run('hands[0].cards.length'), 3);
});

game('försäkringsfrågan följer inte med vid byte av spelläge', COUNT, a => {
  a.deal(C(1), C(10), C(7), C(9)); assert.equal(a.asksInsurance(), true);
  a.rig(C(9), C(10), C(2), C(8)); a.choose('mode', 'play');
  assert.equal(a.asksInsurance(), false);
  assert.equal(a.$('hit').disabled, false);
});

game('försäkringsfrågan följer inte med till spel med kompis', COUNT, a => {
  a.deal(C(1), C(10), C(7), C(9)); assert.equal(a.asksInsurance(), true);
  a.run(`mpStart('ABCD',false)`);
  assert.equal(a.bank(), 1000, 'insatsen betalas tillbaka');
  const me = { hands: [{ cards: [C(10), C(2)], stake: 1 }], inRound: true, online: true };
  a.sockets.at(-1).onmessage({ data: JSON.stringify({
    t: 'state', code: 'ABCD', you: 0, seats: [me, null, null, null], phase: 'playing', round: 1, turn: { seat: 0, hand: 0 },
    dealer: [C(8), null], rules: { decks: 6, h17: false, surr: false }, rc: 0, left: 300, pool: [0, 24, 24, 24, 24, 24, 24, 24, 24, 24, 96],
  }) });
  assert.equal(a.asksInsurance(), false);
  assert.equal(a.$('hit').disabled, false);
  assert.equal(a.bank(), 990);
});

game('försäkring kostar halva insatsen och betalar 2:1', COUNT, a => {
  a.deal(C(1), C(10), C(7), C(13)); a.click('insY'); // dealern har blackjack
  assert.equal(a.bank(), 1000);
  a.deal(C(1), C(10), C(10), C(8)); a.click('insY'); // dealern har 19
  assert.equal(a.bank(), 985);
  a.click('stand');
  assert.equal(a.bank(), 1005);
});

/* ---------- Ändrade inställningar ---------- */
const HAND = [C(9), C(10), C(2), C(8)]; // 12 mot 9: ingen blackjack, handen pågår

game('ändrade regler mitt i en hand kostar inga marker', PLAY, a => {
  a.deal(...HAND); assert.equal(a.bank(), 990);
  for (const [id, v] of [['decks', '8'], ['h17', '1'], ['surr', '1'], ['decks', '6']]) {
    a.choose(id, v);
    assert.equal(a.run('done'), false);
    assert.equal(a.bank(), 990, `efter ${id}=${v}`); // bara den nya handens insats är ute
  }
});

game('byte av träningsläge mitt i en hand kostar inga marker', PLAY, a => {
  a.deal(...HAND);
  a.run('dealPlayer=()=>[draw(),draw()]'); // samma hand oavsett fokus, så att ingen blackjack delas ut
  a.choose('focus', 'hard'); a.choose('focus', 'soft');
  assert.equal(a.bank(), 990);
});

game('hela insatsen betalas tillbaka för en delad och dubblad hand', PLAY, a => {
  a.deal(C(10), C(8), C(8), C(7), C(3), C(2)); // delar till 8+3 och 8+2
  a.click('split'); a.click('double'); assert.equal(a.bank(), 970);
  a.rig(...HAND); a.choose('decks', '8');
  assert.equal(a.bank(), 990);
});

game('ändrade regler går bra när alla marker är insatta', PLAY, a => {
  a.run('bank=10'); a.deal(...HAND); assert.equal(a.bank(), 0);
  a.choose('decks', '8');
  assert.equal(a.run('done'), false);
  assert.equal(a.bank(), 0); a.click('stand');
  assert.equal(a.bank(), 0);
});

game('en avslutad hand betalas inte tillbaka en gång till', PLAY, a => {
  a.deal(...HAND); a.click('stand'); assert.equal(a.bank(), 990); // 12 mot 17: förlust
  a.run('bet=10'); a.choose('decks', '8');
  assert.equal(a.bank(), 980);
});

game('en hand utan lekpengar ger inga marker vid regelbyte', PLAY, a => {
  a.choose('money', '0'); a.deal(...HAND); assert.equal(a.bank(), 1000);
  a.choose('money', '1'); a.choose('decks', '8');
  assert.equal(a.bank(), 990);
});

game('byte av spelläge mitt i en hand kostar inga marker', PLAY, a => {
  a.deal(...HAND); a.choose('mode', 'count');
  assert.equal(a.bank(), 990);
});

game('första valet av spelläge kostar inga marker', {}, a => {
  assert.equal(a.$('modeAsk').hidden, false);
  a.deal(...HAND); assert.equal(a.bank(), 990); // handen som ligger bakom frågan
  a.click('maPlay');
  assert.equal(a.bank(), 990);
});

/* ---------- Omladdning av sidan ---------- */
// Laddar om sidan med det som är sparat på enheten. Den nya sidan delar själv ut en hand med insatsen `bet`.
function reload(a, fn) {
  const b = open(a.saved());
  try { fn(b); assert.deepEqual(b.errors, []); } finally { b.close(); }
}

game('insatsen betalas tillbaka när sidan laddas om mitt i en hand', PLAY, a => {
  a.deal(...HAND);
  assert.equal(a.saved().c21bank, '990'); assert.equal(a.saved().c21out, '10');
  // Öppna om med lekpengarna avstängda, så att starthanden inte rör saldot.
  a.choose('money', '0');
  reload(a, b => {
    assert.equal(b.bank(), 1000);
    reload(b, c => assert.equal(c.bank(), 1000, 'betalas bara tillbaka en gång'));
  });
});

game('dubblad och delad insats räknas med vid omladdning', PLAY, a => {
  a.deal(C(10), C(8), C(8), C(7), C(3), C(2));
  a.click('split'); a.click('double');
  assert.equal(a.saved().c21out, '30'); assert.equal(a.bank(), 970);
  a.choose('money', '0');
  reload(a, b => assert.equal(b.bank(), 1000));
});

game('en avslutad hand betalas inte tillbaka vid omladdning', PLAY, a => {
  a.deal(...HAND); a.click('stand'); // förlust
  assert.equal(a.saved().c21out, '0');
  a.choose('money', '0');
  reload(a, b => assert.equal(b.bank(), 990));
});

game('allt insatt vid omladdning ger tillbaka insatsen, inte nya marker', PLAY, a => {
  a.run('bank=10'); a.deal(...HAND); assert.equal(a.bank(), 0);
  a.choose('money', '0');
  reload(a, b => assert.equal(b.bank(), 10));
});

game('insatsen vid bordet med kompisar betalas inte tillbaka vid omladdning', PLAY, a => {
  a.deal(...HAND); a.run(`mpStart('ABCD',false)`);
  const me = { hands: [{ cards: [C(10), C(2)], stake: 1 }], inRound: true, online: true };
  a.sockets.at(-1).onmessage({ data: JSON.stringify({
    t: 'state', code: 'ABCD', you: 0, seats: [me, null, null, null], phase: 'playing', round: 1, turn: { seat: 0, hand: 0 },
    dealer: [C(8), null], rules: { decks: 6, h17: false, surr: false }, rc: 0, left: 300, pool: [0, 24, 24, 24, 24, 24, 24, 24, 24, 24, 96],
  }) });
  assert.equal(a.bank(), 990); assert.equal(a.saved().c21out, '0'); // handen finns kvar på servern
});

const SESS = '[history.length,rounds,points,decisions,correct]';
game('historik och räknare finns kvar efter omladdning', PLAY, a => {
  a.deal(...HAND); a.click('stand');  // fel beslut, förlust
  a.deal(C(8), C(10), C(9), C(10)); a.click('stand'); // rätt beslut, 19 mot 18
  assert.deepEqual([...a.run(SESS)], [2, 2, 0, 2, 1]);
  const text = a.$('hist').textContent;
  reload(a, b => {
    // starthanden kan vara blackjack och redan avgjord
    const extra = b.run('done') ? 1 : 0;
    assert.equal(b.run('history.length'), 2 + extra);
    assert.equal(b.run('rounds'), 2 + extra);
    assert.deepEqual([...b.run('[decisions,correct]')], [2, 1]);
    assert.equal(b.$('hist').textContent, text);
  });
});

game('trasig sparad historik stoppar inte spelet', { ...PLAY, c21hist: '{trasig' }, a => {
  assert.equal(a.run('rounds') <= 1, true);
  a.deal(...HAND); a.click('stand');
  assert.equal(a.run('done'), true);
});

game('Rensa kräver två tryck och rör inte marker eller långsiktig statistik', PLAY, a => {
  a.deal(...HAND); a.click('stand');
  const bank = a.bank(), stats = a.saved().c21stats;
  const before = a.run('history.length');
  a.click('histClear'); assert.equal(a.run('history.length'), before);
  a.click('histClear');
  assert.deepEqual([...a.run(SESS)], [0, 0, 0, 0, 0]);
  assert.equal(JSON.parse(a.saved().c21hist).rounds, 0);
  assert.equal(a.bank(), bank); assert.equal(a.saved().c21stats, stats);
});

/* ---------- Omdöme, svit och Snabbt spel ---------- */
const WIN = [C(8), C(10), C(9), C(10)], LOSE = [C(10), C(10), C(8), C(9)]; // 19 mot 18 och 18 mot 19: stanna är rätt i båda
const HIDDEN = { ...PLAY, c21hide: '1' };
const text = (a, id) => a.$(id).textContent.replace(/[\u2066-\u2069]/g, '');
const verdict = a => text(a, 'verdict');
const run = a => [...a.run('[RUN.n,RUN.best]')];

game('omdömet skiljer på beslut och resultat', PLAY, a => {
  a.deal(...WIN); assert.equal(verdict(a), ''); a.click('stand');
  assert.match(verdict(a), /Perfekt spelat!/);
  a.deal(...LOSE); a.click('stand');
  assert.match(verdict(a), /Rätt beslut – otur den här gången!/);
  a.deal(C(6), C(5), C(6), C(10), C(10), C(10)); a.click('hit'); a.run('done||act("stand")'); // 11 mot 6: dubbla är rätt
  assert.match(verdict(a), /Du vann, men det fanns ett bättre beslut\..*mot 6♠.*Dubbla/);
  a.deal(...HAND); a.click('stand');
  assert.match(verdict(a), /Se hur du kunde ha spelat handen\..*mot 9♠.*Ta kort/);
});

game('inget omdöme utan beslut, och det gamla försvinner vid ny hand', PLAY, a => {
  a.deal(...WIN); a.click('stand'); assert.notEqual(verdict(a), '');
  a.deal(C(9), C(1), C(13), C(9)); // blackjack direkt
  assert.equal(a.run('done'), true); assert.equal(verdict(a), '');
});

game('omdömet ligger kvar när bordet städas efter en förlust', PLAY, a => {
  a.deal(...LOSE); a.click('stand'); a.run('sweep()');
  assert.equal(a.run('cleared'), true); assert.match(verdict(a), /otur/);
});

game('omdömet täcker alla delade händer', PLAY, a => {
  a.deal(C(10), C(8), C(8), C(7), C(2), C(3), C(10), C(10)); // 8+2 och 8+3 mot 17
  a.click('split'); a.click('stand'); a.click('hit'); // fel båda gångerna: 10 ska ta kort och 11 ska dubbla
  assert.equal(a.$('verdict').querySelectorAll('small').length, 2);
  assert.match(verdict(a), /Ta kort.*Dubbla/);
});

game('fel om försäkring och överskriden tid räknas i omdömet', COUNT, a => {
  a.deal(C(1), C(10), C(10), C(8)); a.click('insY'); a.click('stand');
  assert.match(verdict(a), /Du vann, men.*Ingen försäkring/);
  a.deal(...LOSE); a.run('clockOut()');
  assert.match(verdict(a), /Se hur/); assert.equal(run(a)[0], 0);
});

game('sviten räknas bara när råden är dolda', HIDDEN, a => {
  a.deal(...WIN); a.click('stand'); a.deal(...LOSE); a.click('stand');
  assert.deepEqual(run(a), [2, 2]); assert.match(text(a, 'run'), /I rad: 2 · Rekord: 2/);
  a.$('hide').click(); // visa råden
  a.deal(...WIN); a.click('stand'); a.deal(...HAND); a.click('stand'); // rätt och fel: ändrar inget
  assert.deepEqual(run(a), [2, 2]); assert.match(text(a, 'run'), /Dölj råden/);
  a.deal(...WIN); a.$('hide').click(); a.click('stand'); // rådet hann visas för den här handen
  assert.deepEqual(run(a), [2, 2]);
  a.deal(...HAND); a.click('stand');
  assert.deepEqual(run(a), [0, 2]);
  reload(a, b => { assert.deepEqual(run(b), [0, 2]); assert.equal(b.$('hide').checked, true); });
});

game('en rekordsvit firas en gång per svit, tidigast vid fem', HIDDEN, a => {
  const party = () => [...a.$('run').ownerDocument.querySelectorAll('.toast')].filter(e => /rekordsvit/.test(e.textContent)).length;
  const right = n => { for (let i = 0; i < n; i++) { a.deal(...WIN); a.click('stand'); } };
  right(4); assert.equal(party(), 0);
  right(1); assert.equal(party(), 1);
  right(3); assert.equal(party(), 1);
  a.deal(...HAND); a.click('stand');
  right(8); assert.equal(party(), 1);
  right(1); assert.equal(party(), 2);
});

game('rekommenderad knapp markeras bara när råden visas', PLAY, a => {
  const rec = () => [...a.$('hit').parentNode.querySelectorAll('.rec')].map(e => e.id).join();
  a.deal(...HAND); assert.equal(rec(), 'hit');
  a.$('hide').click(); assert.equal(rec(), '');
  a.$('hide').click(); a.click('stand'); assert.equal(rec(), '');
});

game('rekommenderat försäkringsval markeras', COUNT, a => {
  a.deal(C(1), C(10), C(7), C(9));
  assert.equal(a.$('insN').classList.contains('rec'), true);
  assert.equal(a.$('stand').classList.contains('rec'), false);
});

game('Snabbt spel sparas och stänger av rörelserna', PLAY, a => {
  a.run(`matchMedia=()=>({matches:false})`); assert.equal(a.run('calm()'), false);
  a.run('render=()=>{}'); // jsdom kan inte animera
  a.choose('fast', '1');
  assert.equal(a.run('calm()'), true); assert.equal(a.saved().c21fast, '1');
});

test('alla språk har samma texter', () => {
  const a = open(PLAY);
  try {
    const bad = a.run(`(()=>{let L=LANGS.filter(l=>l!=='sv'&&l!=='en'),all=new Set(L.flatMap(l=>Object.keys(T[l])));return L.filter(l=>[...all].some(k=>!T[l][k])).join()})()`);
    assert.equal(bad, '');
  } finally { a.close(); }
});

/* ---------- Varför? ---------- */
const FREE = { ...PLAY, c21pro: '0', c21start: '1' }; // provveckan är slut
const why = a => text(a, 'whyBody');
// Sätter en hand direkt på bordet och räknar som Varför? gör.
const calc = (a, cards, up, rules = '{}') => JSON.parse(a.run(`(()=>{Object.assign(R,{decks:6,h17:false,surr:false,shoe:true,focus:'all',dev:false},${rules});
  hands=[{cards:${JSON.stringify(cards.map(r => C(r)))},stake:1}];idx=0;done=false;dealer=[{r:${up},s:'♠'},{r:5,s:'♠'}];handMoney=false;insAsk=false;
  let best=advice();return JSON.stringify({best,tc:devTC,...whyCalc(whySnap(best))})})()`));

game('väntevärdena stämmer med kända värden för sex lekar', PLAY, a => {
  const near = (x, y) => assert.ok(Math.abs(x - y) < .004, `${x} ska vara nära ${y}`);
  let x = calc(a, [10, 6], 10); near(x.ev.hit, -.539); near(x.ev.stand, -.541); near(x.dealerBust, .230);
  x = calc(a, [10, 10], 10); near(x.ev.stand, .555); // givet att dealern inte har blackjack
  x = calc(a, [6, 5], 6); near(x.ev.double, .668); near(x.ev.hit, .334);
  assert.ok(x.stand.reduce((p, q) => p + q, 0) > .9999);
});

game('förklaringen motsäger aldrig coachens råd, oavsett regler', PLAY, a => {
  const pairs = []; for (let i = 1; i <= 10; i++) for (let j = i; j <= 10; j++) if (i > 1 || j < 10) pairs.push([i, j]);
  for (const decks of [4, 6, 8]) for (const h17 of [false, true]) for (const surr of [false, true]) for (const h of [...pairs, [2, 3, 7], [2, 4, 10], [1, 2, 4]]) for (let up = 1; up <= 10; up++) {
    const x = calc(a, h, up, JSON.stringify({ decks, h17, surr })), top = Math.max(...Object.values(x.ev));
    // De enda skillnaderna gäller val som är nästan lika bra, och då säger rutan det.
    assert.ok(top - x.ev[x.best] < .006, `${h} mot ${up}: ${JSON.stringify(x)}`);
    if (x.best === 'double') assert.ok(x.ev.double > 0);
    if (x.best === 'split') assert.ok(x.half > Math.max(x.ev.hit, x.ev.stand) || x.half > 0);
  }
});

game('avvikelser räknas med spelarens true count', COUNT, a => {
  for (const h17 of [false, true]) for (const [n, up, tc] of a.run('DEVQ').map(d => [d[0], d[1], d[2]])) for (const d of [-.9, .1, 1, 2]) {
    const x = JSON.parse(a.run(`(()=>{Object.assign(R,{decks:6,h17:${h17},surr:false,shoe:true,focus:'all',dev:true});runningCount=()=>${(tc + d) * 3};decksLeft=()=>3;
      let n=${n},c=n===20?[10,10]:n>11?[10,n-10]:[2,n-2];hands=[{cards:c.map(r=>({r,s:'♠'})),stake:1}];idx=0;done=false;dealer=[{r:${up === 11 ? 1 : up},s:'♠'},{r:5,s:'♠'}];handMoney=false;insAsk=false;
      let best=advice();return JSON.stringify({best,tc:devTC,...whyCalc(whySnap(best))})})()`));
    if (x.tc === null) continue; // rådet är vanlig grundstrategi
    assert.ok(Math.max(...Object.values(x.ev)) - x.ev[x.best] < .02, `${n} mot ${up}, true count ${tc + d}, mjuk 17 ${h17}: ${JSON.stringify(x)}`);
  }
});

game('12 mot 6 när dealern drar på mjuk 17: stanna ner till true count -3', COUNT, a => {
  const adv = (h17, tc) => a.run(`(()=>{Object.assign(R,{h17:${h17},surr:false,shoe:true,focus:'all',dev:true});runningCount=()=>${tc * 3};decksLeft=()=>3;hands=[{cards:[{r:10,s:'♠'},{r:2,s:'♠'}],stake:1}];idx=0;done=false;dealer=[{r:6,s:'♠'},{r:5,s:'♠'}];insAsk=false;return advice()})()`);
  assert.deepEqual([adv(false, -2), adv(true, -2), adv(true, -3.5)], ['hit', 'stand', 'hit']);
});

game('rutan jämför valen och följer rådet som visas', PLAY, a => {
  a.deal(...HAND); // 12 mot 9
  assert.equal(a.$('whyBtn').hidden, false); assert.equal(a.$('whyBox').hidden, true);
  a.click('whyBtn');
  assert.equal(a.$('whyBox').hidden, false); assert.equal(a.$('whySel').hidden, true);
  const rows = [...a.$('whyBody').querySelectorAll('.hrow')].map(e => e.dataset.a);
  assert.deepEqual(rows, ['hit', 'stand', 'double']);
  assert.match(why(a), /Om du stannar vinner du bara när dealern blir tjock.*Ta kort ✓.*Risk att bli tjock.*6 kortlekar/);
  assert.doesNotMatch(why(a), /%[NP]|\(Du\)|NaN|undefined/);
  a.$('whyBox').ownerDocument.dispatchEvent(new (a.run('KeyboardEvent'))('keydown', { key: 'Escape' }));
  assert.equal(a.$('whyBox').hidden, true); assert.equal(a.$('felt').inert, false);
});

game('dolda råd avslöjas inte, men beslutet går att få förklarat efteråt', HIDDEN, a => {
  a.deal(C(9), C(10), C(2), C(8), C(2), C(3)); assert.equal(a.$('whyBtn').hidden, true);
  a.click('hit'); a.click('whyBtn'); // handen pågår: bara det första beslutet
  assert.equal(a.$('whySel').options.length, 1); assert.match(why(a), /Ta kort ✓ \(Du\)/); a.click('whyX');
  a.click('stand'); a.click('whyBtn'); // 14 mot 9: fel
  assert.equal(a.$('whySel').options.length, 2); assert.equal(a.$('whySel').value, '1');
  assert.match(why(a), /Stanna \(Du\)/); a.click('whyX');
  a.click('whyV'); assert.equal(a.$('whyBox').hidden, false); a.click('whyX'); // även från omdömet
  a.deal(C(9), C(1), C(13), C(9)); assert.equal(a.$('whyBtn').hidden, true); // blackjack: inget beslut
});

game('försäkring förklaras med andelen tior', COUNT, a => {
  a.deal(C(1), C(10), C(7), C(9)); a.click('whyBtn');
  assert.match(why(a), /vart tredje kort är värt 10\. Här är andelen 30,9 %.*Ingen försäkring ✓.*Försäkring.*−3,7/);
});

game('beslutstiden står still medan rutan är öppen', COUNT, a => {
  a.run('R.clock=5'); a.deal(...HAND); a.run('render()');
  assert.equal(a.$('clock').hidden, false);
  a.run('stopped=[];const ct=clearTimeout;clearTimeout=t=>{stopped.push(t);ct(t)}');
  const timer = a.run('ckT'); a.click('whyBtn'); assert.ok(a.run('stopped').includes(timer));
  a.click('whyX'); assert.notEqual(a.run('ckT'), timer); a.run('clearTimeout(ckT)');
});

game('gratis: tre händer per dag, sedan lås', FREE, a => {
  assert.equal(a.run('hasPro()'), false);
  for (let i = 0; i < 3; i++) {
    a.deal(...HAND); a.click('whyBtn'); assert.equal(a.$('whyBox').hidden, false);
    assert.match(why(a), new RegExp(`kvar i dag: ${2 - i}`)); a.click('whyX');
    a.click('stand'); a.click('whyBtn'); assert.equal(a.$('whyBox').hidden, false, 'samma hand räknas en gång'); a.click('whyX');
  }
  assert.equal(a.run('whyFree()'), 0);
  a.deal(...HAND); assert.match(text(a, 'whyBtn'), /🔒/); assert.match(text(a, 'coach'), /Ta kort/); // rådet är fortfarande gratis
  a.click('whyBtn'); assert.equal(a.$('whyBox').hidden, true); assert.equal(a.$('proBox').hidden, false);
  assert.match(text(a, 'proText'), /kvar i dag: 0.*Lär dig varför, inte bara vad/);
  a.run(`localStorage.setItem('c21why',JSON.stringify({d:'2020-1-1',n:3}))`); assert.equal(a.run('whyFree()'), 3); // ny dag
  a.run(`localStorage.setItem('c21why','trasig')`); assert.equal(a.run('whyFree()'), 3);
});

test('förklaringarna fungerar på alla språk', () => {
  const a = open(PLAY);
  try {
    a.deal(...HAND);
    const bad = a.run(`LANGS.filter(l=>{lang=l;render();openWhy();let t=$('whyBody').textContent;closeWhy();return /%[NP]|undefined|NaN/.test(t)||!t.includes('6')}).join()`);
    assert.equal(bad, ''); assert.deepEqual(a.errors, []);
  } finally { a.close(); }
});
