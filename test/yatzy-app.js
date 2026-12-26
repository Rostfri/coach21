// Laddar den riktiga yatzy/index.html i jsdom, så att testerna trycker på samma knappar som spelaren.
import { readFileSync } from 'node:fs';
import { JSDOM, VirtualConsole } from 'jsdom';

const file = f => readFileSync(new URL('../yatzy/' + f, import.meta.url));
const HTML = file('index.html').toString().replace('<script src="i18n.js"></script>', () => `<script>${file('i18n.js')}</script>`);
export const tick = () => new Promise(r => setTimeout(r, 5));

// store: värden i localStorage före start, som de sparas av appen (saved()).
export async function open(store = {}) {
  const errors = [], dice = [];
  const virtualConsole = new VirtualConsole().on('jsdomError', e => errors.push(e));
  const { window } = new JSDOM(HTML, {
    url: 'https://21mentor.test/yatzy/', runScripts: 'dangerously', virtualConsole,
    beforeParse(w) {
      const base = { ym_lang: '"sv"', ym_rule: '"sc"', ym_pro: 'true', ym_seenIntro: 'true' };
      for (const [k, v] of Object.entries({ ...base, ...store })) w.localStorage.setItem(k, v);
      w.fetch = async f => new Response(file(f));
      Object.assign(w, { Blob, Response, DecompressionStream });
      w.setTimeout = f => setTimeout(f, 0); // inga väntetider för tryckmarkeringar
      w.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
      w.HTMLDialogElement.prototype.close = function () { this.open = false; };
      const random = w.Math.random;
      w.Math.random = () => dice.length ? (dice.shift() - 0.5) / 6 : random();
    },
  });
  const $ = id => window.document.getElementById(id), YM = window.YM;
  const until = async (ok, what) => { for (let i = 0; i < 1000; i++) { if (ok()) return; await tick(); } throw new Error('Hände aldrig: ' + what); };
  const app = {
    window, $, YM, errors,
    state: () => YM.S,
    text: id => $(id).textContent.replace(/\s+/g, ' ').trim(),
    visible: id => !$(id).hidden,
    async click(id) { if ($(id).disabled || $(id).hidden) throw new Error(`Knappen ${id} går inte att trycka på`); $(id).click(); await tick(); await tick(); },
    // Slår och låter de tärningar som inte är sparade visa d, i ordning.
    async roll(...d) { dice.push(...d); await app.click('rollBtn'); if (dice.length) throw new Error('Alla tärningar användes inte'); },
    async pick(k) { window.document.querySelector(`#sheet tr[data-k="${k}"]`).click(); await tick(); await tick(); },
    async score(k, ...d) { await app.roll(...d); await app.pick(k); if ($('strikeDlg').open) await app.click('strikeYes'); },
    async setRule(x) { YM.setRule(x); await until(() => YM.T, 'strategin laddas'); },
    stats: (key = '') => JSON.parse(window.localStorage.getItem('ym_stats' + key) || '[]'),
    saved: () => Object.fromEntries(Object.entries(window.localStorage)),
    close: () => window.close(),
  };
  await until(() => YM.T, 'strategin laddas');
  return app;
}
