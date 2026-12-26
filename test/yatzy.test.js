import { test } from 'node:test';
import assert from 'node:assert/strict';
import { open } from './yatzy-app.js';

function game(name, store, fn) {
  test('yatzy: ' + name, async () => {
    const a = await open(store);
    try { await fn(a); assert.deepEqual(a.errors, [], 'inga skriptfel på sidan'); } finally { a.close(); }
  });
}
const FREE = { ym_pro: 'false', ym_start: '1' };
const plain = x => JSON.parse(JSON.stringify(x));
// Allt i spelet utom ångra-minnet och coachens ord.
const core = a => { const { undo, msg, redo, ...s } = plain(a.state()); return s; };
const playAll = async (a, n) => { for (let k = 0; k < n; k++) await a.score(k, 1, 2, 3, 4, 6); };

/* ---------- Ångra ---------- */
game('ångra ger tillbaka exakt samma läge', {}, async a => {
  assert.equal(a.visible('undoBtn'), false);
  await a.roll(5, 4, 4, 4, 1);
  for (const i of [1, 2, 3]) { a.$('dice').children[i].click(); }
  await a.roll(4, 2);
  const before = core(a);
  await a.pick(3);
  assert.equal(a.state().scored, 16);
  await a.click('undoBtn');
  assert.deepEqual(core(a), before);
  assert.equal(a.visible('undoBtn'), false);
  await a.pick(9);
  assert.equal(a.state().sheet[9], 16);
  assert.equal(a.state().log.length, 2);
});

game('ångra går inte efter nästa slag', {}, async a => {
  await a.score(13, 5, 4, 4, 4, 1);
  assert.equal(a.visible('undoBtn'), true);
  await a.roll(1, 1, 1, 1, 1);
  assert.equal(a.visible('undoBtn'), false);
});

game('ångra tar tillbaka bonusen i övre delen', {}, async a => {
  for (const k of [5, 4, 3, 2]) await a.score(k, ...Array(4).fill(k + 1), 1); // 72 - 0: 24 + 20 + 16 + 12
  assert.equal(a.state().scored, 72 + 50);
  await a.click('undoBtn');
  assert.equal(a.state().scored, 60);
  assert.equal(a.state().bonus, 0);
});

game('ångra finns kvar efter omladdning', {}, async a => {
  await a.score(13, 5, 4, 4, 4, 1);
  const b = await open(a.saved());
  try {
    await b.click('undoBtn');
    assert.equal(b.state().scored, 0);
    assert.deepEqual(plain(b.state().dice), [5, 4, 4, 4, 1]);
  } finally { b.close(); }
});

game('ångra tar tillbaka extra Yatzy', { ym_rule: '"us"' }, async a => {
  await a.score(11, 3, 3, 3, 3, 3);
  await a.score(2, 3, 3, 3, 3, 3);
  assert.equal(a.state().scored, 165);
  assert.match(a.text('coach'), /\+100 poäng/);
  await a.click('undoBtn');
  assert.equal(a.state().scored, 50);
  assert.equal(a.state().yb, 0);
});

game('ångra efter sista rundan räknar partiet en gång', {}, async a => {
  await playAll(a, 15);
  assert.equal(a.$('endDlg').open, true);
  assert.equal(a.stats().length, 1);
  await a.click('endUndoBtn');
  assert.equal(a.$('endDlg').open, false);
  assert.equal(a.stats().length, 0);
  assert.equal(a.state().round, 15);
  await a.pick(14); await a.click('strikeYes');
  assert.equal(a.$('endDlg').open, true);
  assert.equal(a.stats().length, 1);
});

/* ---------- Spela igen ---------- */
game('spela igen går att trycka på när genomgången stängts och efter omladdning', {}, async a => {
  await playAll(a, 15);
  await a.click('reviewBtn');
  a.$('reviewDlg').close();
  assert.equal(a.text('rollBtn'), 'Spela igen');
  const b = await open(a.saved());
  try { assert.equal(b.text('rollBtn'), 'Spela igen'); assert.equal(b.visible('overReviewBtn'), true); } finally { b.close(); }
  await a.click('rollBtn');
  assert.equal(a.state().round, 1);
  assert.equal(a.text('rollBtn'), 'Slå');
  assert.equal(a.visible('undoBtn'), false);
  assert.equal(a.stats().length, 1);
});

/* ---------- Tur och skicklighet ---------- */
const num = s => Number(s.replace('−', '-').replace('+', '').replace(',', '.'));
for (const [rule, n] of [['sc', 15], ['us', 13], ['de', 13]]) {
  game(`slutresultatet går ihop: ${rule}`, { ym_rule: `"${rule}"` }, async a => {
    await playAll(a, n);
    const [avg, choices, luck, result] = [...a.$('endExtra').querySelectorAll('td:last-child')].map(e => num(e.textContent));
    assert.equal(result, a.state().scored);
    assert.ok(choices < 0);
    assert.ok(Math.abs(avg + choices + luck - result) < 0.01);
  });

  game(`snittet och strategin stämmer: ${rule}`, { ym_rule: `"${rule}"` }, async a => {
    const { startEV, E } = a.YM, avg = num(a.text('sheetNote').match(/[\d,]+(?= poäng)/)[0]);
    assert.ok(Math.abs(startEV(0, 0, false) - avg) < 0.06, `${startEV(0, 0, false)} mot ${avg}`);
    // Tabellens värde före en runda ska vara det bästa möjliga med de regler som sidan spelar efter.
    for (let i = 0, seed = 7; i < 40; i++) {
      seed = seed * 48271 % 2147483647;
      const mask = seed % ((1 << n) - 1), full = [0, 1, 2, 3, 4, 5].filter(k => mask >> k & 1);
      const up = Math.min(63, full.reduce((s, k) => s + (k + 1) * (seed >> k & 3), 0)), y = rule !== 'sc' && (mask >> 11 & 1) === 1 && i % 2 === 0;
      assert.ok(Math.abs(startEV(mask, up, y) - E(mask, up, y)) < 0.02, `läge ${mask}/${up}/${y}: ${startEV(mask, up, y)} mot ${E(mask, up, y)}`);
    }
  });
}

game('gratisläget visar varken förlust eller tur', FREE, async a => {
  await playAll(a, 15);
  assert.equal(a.text('endExtra'), '');
  assert.doesNotMatch(a.text('coach'), /\d/);
});

/* ---------- Coachens återkoppling ---------- */
game('återkopplingen finns kvar efter omladdning, regelbyte och språkbyte', {}, async a => {
  await a.score(13, 1, 6, 2, 3, 2);
  const said = a.text('coach');
  assert.match(said, /14 poäng på Chans.*Kostnad i snitt/);
  const b = await open(a.saved());
  try { assert.equal(b.text('coach'), said); } finally { b.close(); }
  await a.setRule('us');
  assert.notEqual(a.text('coach'), said);
  await a.setRule('sc');
  assert.equal(a.text('coach'), said);
  a.$('langSel').value = 'en'; a.$('langSel').dispatchEvent(new a.window.Event('change'));
  assert.match(a.text('coach'), /14 points on Chance/);
});

/* ---------- Varning ---------- */
game('stryka med slag kvar frågar först', {}, async a => {
  await a.roll(2, 3, 3, 1, 5);
  await a.pick(14);
  assert.equal(a.$('strikeDlg').open, true);
  assert.match(a.text('strikeText'), /Slag kvar i rundan: 2/);
  assert.equal(a.state().sheet[14], null);
  a.$('strikeDlg').close();
  await a.pick(2); // 6 poäng: ingen fråga
  assert.equal(a.state().sheet[2], 6);
});

game('stryka efter sista slaget frågar inte', {}, async a => {
  await a.roll(2, 3, 3, 1, 5); await a.roll(2, 3, 3, 1, 5); await a.roll(2, 3, 3, 1, 5);
  await a.pick(14);
  assert.equal(a.$('strikeDlg').open, false);
  assert.equal(a.state().sheet[14], 0);
});

/* ---------- Svit ---------- */
const HIDDEN = { ym_hints: 'false' };
// Gör det val som coachen tycker är bäst och svarar vilken ruta det blev, eller null om det blev ett slag till.
async function best(a) {
  const m = a.YM.analysis();
  if (m.catBest) { await a.pick(m.cats[0][0]); return m.cats[0][0]; }
  throw new Error('Välj tärningar där det bästa är att föra in');
}
game('sviten växer utan råd, bryts av misstag och följer med till nästa parti', HIDDEN, async a => {
  await a.roll(5, 5, 5, 5, 5); await best(a);
  assert.equal(a.state().run, 1);
  await a.roll(2, 3, 4, 5, 6); await best(a);
  assert.equal(a.state().run, 2);
  await a.click('newBtn'); await a.click('confirmNewBtn');
  assert.match(a.text('run'), /i rad: 2 · Rekord: 2/);
  await a.score(13, 1, 1, 1, 2, 2);
  assert.match(a.text('run'), /i rad: 0 · Rekord: 2/);
});

game('sviten räknas inte när råden har visats', {}, async a => {
  await a.roll(5, 5, 5, 5, 5); await best(a);
  assert.equal(a.state().run || 0, 0);
  a.$('hints').click();
  await a.roll(2, 3, 4, 5, 6);
  a.$('hints').click(); a.$('hints').click(); // tjuvkikar
  await best(a);
  assert.equal(a.state().run || 0, 0);
  await a.roll(1, 1, 1, 1, 1); a.$('hints').click(); a.$('hints').click();
  await a.pick(13); // misstag med råden framme bryter inte heller
  assert.equal(a.state().run || 0, 0);
});

game('ett ångrat misstag bryter inte sviten men rätt svar efteråt räknas inte', HIDDEN, async a => {
  await a.roll(5, 5, 5, 5, 5); await best(a);
  await a.roll(2, 3, 4, 5, 6); await a.pick(13);
  assert.equal(a.state().run, 0);
  await a.click('undoBtn');
  assert.equal(a.state().run, 1);
  await best(a);
  assert.equal(a.state().run, 1);
  assert.equal(a.state().runBest, 1);
  await a.roll(6, 6, 6, 6, 6); await a.pick(13);
  await a.click('undoBtn'); await a.pick(0); await a.click('strikeYes'); // fel även andra gången
  assert.equal(a.state().run, 0);
});

game('ett ångrat rätt val räknas en gång', HIDDEN, async a => {
  await a.roll(5, 5, 5, 5, 5); await best(a);
  await a.click('undoBtn');
  assert.equal(a.state().run || 0, 0);
  assert.equal(a.state().runBest || 0, 0);
  await best(a);
  assert.equal(a.state().run, 1);
});

/* ---------- Fest ---------- */
const lively = a => {
  a.window.matchMedia = () => ({ matches: false });
  a.window.requestAnimationFrame = () => 0;
  a.window.HTMLCanvasElement.prototype.getContext = () => ({ scale() {} });
};
const party = a => a.window.document.querySelector('.fx');
game('konfetti och gyllene tärningar vid Yatzy, men inte när rutan är struken', {}, async a => {
  lively(a);
  await a.roll(4, 4, 4, 4, 4);
  assert.ok(party(a));
  assert.equal(a.$('dice').querySelectorAll('.gold').length, 5);
  party(a).remove();
  await a.pick(3);
  await a.score(14, 1, 2, 3, 4, 6);
  await a.roll(2, 2, 2, 2, 2);
  assert.equal(party(a), null);
  assert.equal(a.$('dice').querySelectorAll('.gold').length, 0);
});

game('glitter när bonusen nås', {}, async a => {
  lively(a);
  for (const k of [5, 4, 3]) await a.score(k, ...Array(4).fill(k + 1), 1);
  assert.equal(party(a), null);
  await a.score(2, 3, 3, 3, 3, 1);
  assert.ok(party(a));
  assert.ok(a.$('bonusRow').classList.contains('shine'));
});

game('personligt rekord firas, och inget rör sig med minskad rörelse', { ym_stats: '[{"s":1,"l":0,"y":0,"b":0,"d":1}]' }, async a => {
  a.window.matchMedia = () => ({ matches: true });
  await playAll(a, 15);
  assert.match(a.text('endTitle'), /rekord/);
  assert.equal(a.text('endNum'), String(a.state().scored));
  assert.equal(party(a), null);
  lively(a);
  await a.click('endUndoBtn'); await a.pick(14); await a.click('strikeYes');
  assert.ok(a.$('endDlg').contains(party(a)));
});

game('stjärnorna följer besluten, inte poängen', {}, async a => {
  await playAll(a, 15);
  assert.ok(a.state().loss > 40);
  assert.equal(a.$('stars').querySelectorAll('.on').length, 1);
  assert.match(a.text('starsText'), /1 av 5/);
});

/* ---------- Varför? ---------- */
// Slumpade men alltid likadana lägen som kan uppstå i ett parti: rutor, poäng i övre delen, slag och tärningar.
function* positions(rule, count, seed = 11) {
  const n = rule === 'sc' ? 15 : 13, next = m => (seed = seed * 48271 % 2147483647) % m;
  for (let i = 0; i < count; i++) {
    const m = next((1 << n) - 1);
    let u = 0;
    for (let k = 0; k < 6; k++) if (m >> k & 1) u += (k + 1) * next(5);
    const same = next(6) + 1, five = i % 8 === 0; // fem lika ofta nog för att jokerreglerna ska provas
    yield { m, u: Math.min(63, u), y: rule !== 'sc' && (m >> 11 & 1) === 1 && next(2) === 1, n: i % 3 + 1, d: Array.from({ length: 5 }, () => five ? same : next(6) + 1) };
  }
}
const row = tr => { const v = tr.lastElementChild.textContent; return Math.round(num(v) * 10); };
const setLang = (a, l) => { a.$('langSel').value = l; a.$('langSel').dispatchEvent(new a.window.Event('change')); };
const choose = (a, i) => { a.$('whySel').value = String(i); a.$('whySel').dispatchEvent(new a.window.Event('change')); };

for (const rule of ['sc', 'us', 'de']) {
  game(`förklaringens delar är exakt coachens värde: ${rule}`, { ym_rule: `"${rule}"` }, async a => {
    for (const q of positions(rule, 240)) {
      const an = a.YM.analyse(q), ms = a.YM.explain(an), at = JSON.stringify(q);
      assert.ok(Math.abs(ms[0].v - an.best) < 1e-6, 'rådet först ' + at);
      for (const m of ms) {
        assert.ok(Math.abs(m.now + m.bon + m.yz + m.left - m.v) < 1e-6, `${m.t} ${m.k} ${at}`);
        assert.ok(m.yz > -0.02, `50 på Yatzy skadar aldrig ${at}`);
        if (m.t === 'cat') { const n = m.k < 6 ? m.s / (m.k + 1) : 3; assert.ok(n > 3 ? m.bon > -0.02 : n < 3 ? m.bon < 0.02 : m.bon === 0, `fler än tre är före takten, färre är efter ${at}`); }
        if (m.ends) assert.ok(Math.abs(m.ends.reduce((s, e) => s + e[2], 0) - 1) < 1e-9, at);
        const c = a.YM.compare(ms[0], m);
        assert.equal(c.now + c.bon + c.yz + c.left + c.rest, c.total, at);
        const diff = p => ms[0][p] - m[p], near = ms[0].near || m.near;
        for (const [p, v] of [['now', diff('now')], ['yz', diff('yz')], ...(near ? [['rest', diff('bon') + diff('left')]] : [['bon', diff('bon')], ['left', diff('left')]])]) assert.ok(Math.abs(c[p] / 10 - v) < 0.16, `${p} ${at}`);
      }
    }
  });

  game(`chanserna stämmer med spelade rundor: ${rule}`, { ym_rule: `"${rule}"` }, async a => {
    // Spelar rundan klart 4 000 gånger med coachens egna råd och jämför med det som förklaringen säger.
    const N = 4000;
    let seed = 5; const rnd = () => (seed = seed * 48271 % 2147483647) / 2147483647;
    for (const q of [{ m: 0, u: 0, y: false, n: 1, d: [1, 2, 4, 4, 4] }, { m: 0b1011, u: 9, y: false, n: 1, d: [3, 3, 5, 6, 1] }, { m: 1 << 2, u: 9, y: false, n: 2, d: [2, 3, 4, 6, 6] }]) {
      const keep = a.YM.explain(a.YM.analyse(q)).find(m => m.t === 'keep'), seen = {}, memo = new Map();
      const advice = (n, d) => { const key = n + d.slice().sort().join(''); if (!memo.has(key)) { const b = a.YM.explain(a.YM.analyse({ ...q, n, d }))[0]; memo.set(key, b); } return memo.get(key); };
      const kept = i => a.YM.keepDice(i), roll = d => [...d, ...Array.from({ length: 5 - d.length }, () => 1 + Math.floor(rnd() * 6))];
      let pts = 0;
      for (let i = 0; i < N; i++) {
        let n = q.n + 1, d = roll(kept(keep.k)), b = advice(n, d);
        while (b.t === 'keep') { d = roll(kept(b.k)); b = advice(++n, d); }
        const e = b.k * 2 + (b.s > 0); seen[e] = (seen[e] || 0) + 1; pts += b.now;
      }
      for (const [k, ok, p] of keep.ends) assert.ok(Math.abs((seen[k * 2 + ok] || 0) / N - p) < 0.035, `${JSON.stringify(q)} ruta ${k}: ${p}`);
      assert.ok(Math.abs(pts / N - keep.now) < 1, `poäng ${pts / N} mot ${keep.now}`);
    }
  });

  game(`texten stämmer med siffrorna på alla språk: ${rule}`, { ym_rule: `"${rule}"` }, async a => {
    const L = a.window.YM_I18N, langs = Object.keys(L);
    let i = 0;
    for (const q of positions(rule, 90, 23)) {
      const l = langs[i++ % langs.length], S = a.state(), T = L[l];
      Object.assign(S, { mask: q.m, up: q.u, rollNo: q.n, dice: q.d, round: 2, sheet: S.sheet.map((_, k) => q.m >> k & 1 ? (k === 11 && q.y ? 50 : 0) : null) });
      setLang(a, l);
      await a.click('whyBtn');
      const ms = a.YM.explain(a.YM.analysis());
      for (let j = 0; j < a.$('whySel').options.length; j++) {
        choose(a, j);
        const text = a.text('whyBody'), rows = [...a.$('whyBody').querySelectorAll('tr')], at = `${l} ${JSON.stringify(q)} val ${j}: ${text}`;
        assert.doesNotMatch(a.text('whyDlg'), /undefined|NaN|[{}]|why[A-Z]/, at);
        if (!rows.length) { assert.ok(text.startsWith(T.whyEqual), at); continue; }
        assert.equal(rows.slice(0, -1).reduce((s, r) => s + row(r), 0), row(rows.at(-1)), at);
        // Siffrorna i texten på raden ger samma skillnad som raden.
        const [x, y] = rows[0].firstElementChild.textContent.match(/\d+(?:[.,]\d)?/g).slice(-2).map(num);
        assert.ok(Math.abs(Math.round((x - y) * 10) - row(rows[0])) <= 0, at);
        const top = Math.max(...rows.slice(0, -1).map(row)), lead = a.$('whyBody').querySelector('.lead').textContent;
        const of = k => rows.slice(0, -1).find(r => ({ whyMainNow: r === rows[0], whyMainBon: r.textContent.startsWith(T.whyBon), whyMainYz: r.textContent.startsWith(T.whyYz), whyMainLeft: r !== rows[0] && (r.textContent.startsWith(T.whyLeft) || r.textContent.startsWith(T.whyBoxes.split('{')[0])), whyMainRest: r.textContent.startsWith(T.whyRest) })[k]);
        const key = ['whyMainNow', 'whyMainBon', 'whyMainYz', 'whyMainLeft', 'whyMainRest'].find(k => T[k] === lead);
        assert.equal(row(of(key)), top, at);
      }
      if (!a.$('whySel').options.length) { assert.equal(a.text('whyBody'), T.whyOnly); assert.equal(ms.length, 1); }
      a.$('whyDlg').close();
    }
  });
}

game('varför fyror och inte fyrtal', {}, async a => {
  for (let i = 0; i < 3; i++) await a.roll(5, 4, 4, 4, 4);
  await a.click('whyBtn');
  assert.match(a.text('whyAdvice'), /föra in på Fyror/);
  assert.match(a.text('whyDice'), /5-4-4-4-4 · Slag 3 av 3/);
  const i = [...a.$('whySel').options].findIndex(o => /Fyrtal/.test(o.textContent));
  choose(a, i);
  const text = a.text('whyBody');
  assert.match(text, /läge för bonusen/);
  assert.match(text, /Poäng nu: 16 mot 16/);
  assert.match(text, /Här får du 4\./);
  assert.match(text, /i snitt\+7,2/);
});

game('varför efter ett misstag jämför med det egna valet, även efter omladdning', HIDDEN, async a => {
  await a.roll(1, 6, 2, 3, 2);
  assert.equal(a.visible('whyBtn'), false); // råden är dolda: avslöja inget
  await a.pick(13);
  const cost = a.text('coach').match(/Kostnad i snitt: ([\d,]+)/)[1];
  const b = await open(a.saved());
  try {
    await b.click('whyBtn');
    assert.match(b.$('whySel').selectedOptions[0].textContent, /Chans \(ditt val\)/);
    assert.equal(row([...b.$('whyBody').querySelectorAll('tr')].at(-1)), Math.round(num(cost) * 10));
    b.$('whyDlg').close();
    await b.click('undoBtn');
    assert.equal(b.visible('whyBtn'), false);
  } finally { b.close(); }
});

game('varför ingår i ett tips men inte annars i gratisläget', FREE, async a => {
  await a.roll(1, 6, 2, 3, 2);
  assert.equal(a.visible('whyBtn'), false);
  await a.click('tipBtn');
  await a.click('whyBtn');
  assert.equal(a.$('whyDlg').open, true);
  a.$('whyDlg').close();
  await a.pick(13);
  assert.equal(a.visible('whyBtn'), false);
});

game('varför är låst och leder till Pro när gratistipsen är slut', FREE, async a => {
  const locked = () => a.visible('whyBtn') && a.$('whyBtn').classList.contains('locked');
  for (const left of [2, 1, 0]) {
    await a.roll(1, 6, 2, 3, 2);
    assert.equal(locked(), false);
    await a.click('tipBtn');
    assert.equal(a.state().tips, left);
    assert.equal(locked(), false); // även det sista tipset ger hela förklaringen
    await a.click('whyBtn');
    assert.equal(a.$('whyDlg').open, true);
    a.$('whyDlg').close();
    await a.pick(left);
  }
  assert.equal(locked(), true);
  await a.roll(1, 6, 2, 3, 2);
  assert.equal(locked(), true);
  await a.click('whyBtn');
  assert.equal(a.$('whyDlg').open, false);
  assert.equal(a.$('proDlg').open, true);
  assert.match(a.text('proList'), /Varför\?/);
  a.$('proDlg').close();
  await a.click('newBtn'); await a.click('confirmNewBtn');
  assert.equal(a.visible('whyBtn'), false);
});

game('ett pågående parti från förra versionen fungerar', HIDDEN, async a => {
  await a.score(13, 1, 6, 2, 3, 2);
  const g = JSON.parse(a.saved().ym_game); g.log.forEach(x => delete x.q);
  const b = await open({ ...a.saved(), ym_game: JSON.stringify(g) });
  try { assert.match(b.text('coach'), /14 poäng på Chans/); assert.equal(b.visible('whyBtn'), false); } finally { b.close(); }
});

/* ---------- Texter ---------- */
game('alla språk har samma texter', {}, async a => {
  const L = a.window.YM_I18N, keys = Object.keys(L.sv).sort();
  for (const l of Object.keys(L)) assert.deepEqual(Object.keys(L[l]).sort(), keys, l);
});
