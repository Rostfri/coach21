// Laddar den riktiga index.html i jsdom, så att testerna trycker på samma knappar som spelaren.
import { readFileSync } from 'node:fs';
import { JSDOM, VirtualConsole } from 'jsdom';

const HTML = readFileSync(new URL('../index.html', import.meta.url), 'utf8');
export const C = (r, s = '♠') => ({ r, s });

// store: värden i localStorage före start. Utan c21mode visas frågan om spelläge, som vid första besöket.
export function open(store = {}) {
  const errors = [], sockets = [];
  const virtualConsole = new VirtualConsole().on('jsdomError', e => errors.push(e));
  const { window } = new JSDOM(HTML, {
    url: 'https://21mentor.test/', runScripts: 'dangerously', virtualConsole,
    beforeParse(w) {
      for (const [k, v] of Object.entries({ c21lang: 'sv', c21pro: '1', ...store })) w.localStorage.setItem(k, v);
      w.matchMedia = () => ({ matches: true, addEventListener() {} }); // minskad rörelse: inga animationer
      w.Element.prototype.scrollIntoView = () => {};
      w.WebSocket = class { constructor() { this.readyState = 1; sockets.push(this); } send() {} close() {} };
    },
  });
  const run = code => window.eval(code), $ = id => window.document.getElementById(id);
  const app = {
    run, $, errors, sockets,
    bank: () => run('bank'),
    click(id) { if ($(id).disabled) throw new Error(`Knappen ${id} är avstängd`); $(id).click(); },
    choose(id, value) { $(id).value = value; if ($(id).value !== value) throw new Error(`${id} saknar valet ${value}`); $(id).dispatchEvent(new window.Event('change')); },
    asksInsurance: () => $('insY').style.display !== 'none',
    // Nästa giv drar korten i ordningen: dealerns öppna, spelarens två, dealerns dolda, sedan dragna kort.
    // Riggen gäller även om appen blandar om, tills nästa anrop.
    rig(...cards) {
      window.rigged = cards;
      run(`shuffle=()=>{dealt=[];deck=Array.from({length:300},()=>({r:5,s:'♠'})).concat(rigged.slice().reverse())};shuffle()`);
    },
    deal(...cards) { app.rig(...cards); run('done=true;bet=10;start()'); },
    // Allt som sparats på enheten. Skicka det till open() för att ladda om sidan.
    saved: () => Object.fromEntries(Object.entries(window.localStorage)),
    close: () => window.close(),
  };
  return app;
}
