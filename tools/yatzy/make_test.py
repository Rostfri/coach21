"""Gör testversionen yatzy/test/ (https://21mentor.com/yatzy/test/) av filerna i yatzy/.

Testversionen har egen sparning (statistik, provperiod) och ingen service worker, så den påverkar inte den skarpa
sidan. Den skarpa sidan yatzy/ visas direkt i Android-appen, så prova alltid här först.
Kör: python3 tools/yatzy/make_test.py [målmapp]
"""
import pathlib, shutil, sys
src = pathlib.Path(__file__).resolve().parents[2] / 'yatzy'
dst = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else src / 'test'
dst.mkdir(parents=True, exist_ok=True)
h = (src / 'index.html').read_text(encoding='utf8')
for a, b in [("'ym_'+k", "'ymt_'+k"),
             ("',PKG=", " TEST',PKG="),
             ("if('serviceWorker'in navigator&&", "if(false&&"),
             ('<link rel="manifest" href="manifest.json">', '<meta name="robots" content="noindex">'),
             ('<h1>Yatzy Mentor</h1>', '<h1>Yatzy Mentor <small style="font-size:.5em;color:var(--gold)">TEST</small></h1>')]:
    assert a in h, a
    h = h.replace(a, b)
(dst / 'index.html').write_text(h, encoding='utf8')
for f in ['i18n.js', 'yatzy_ev.bin.gz', 'yatzy_us_ev.bin.gz', 'yatzy_de_ev.bin.gz', 'icon-192.png', 'apple-touch-icon.png']:
    shutil.copy(src / f, dst / f)
print('klart:', dst)
