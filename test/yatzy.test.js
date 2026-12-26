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
const core = a => { const { undo, msg, ...s } = plain(a.state()); return s; };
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

/* ---------- Texter ---------- */
game('alla språk har samma texter', {}, async a => {
  const L = a.window.YM_I18N, keys = Object.keys(L.sv).sort();
  for (const l of Object.keys(L)) assert.deepEqual(Object.keys(L[l]).sort(), keys, l);
});
