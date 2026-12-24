#!/usr/bin/env python3
"""Gör butiksbilderna för Yatzy Mentor av den riktiga appen: App Store butik/yatzy/iphone-<språk>-<1..6>.png (1206x2622)
och Google Play butik/yatzy/play-<språk>-<1..6>.png (1080x1920, 9:16 krävs för att kunna lyftas fram).
Kör från repots rot: python3 tools/yatzy/butiksbilder.py [--play] [språk ...]"""
import base64, functools, http.server, sys, threading, time
from playwright.sync_api import sync_playwright

LOC = {"en": ("en-US", "America/New_York", "us"), "sv": ("sv-SE", "Europe/Stockholm", "sc"), "no": ("nb-NO", "Europe/Oslo", "sc"),
       "da": ("da-DK", "Europe/Copenhagen", "sc"), "fi": ("fi-FI", "Europe/Helsinki", "sc"), "de": ("de-DE", "Europe/Berlin", "de")}
TXT = {
 "en": [("The coach shows", "the best move"), ("Three sets of rules", "in one app"), ("See what every", "mistake costs"), ("Every extra Yatzy", "scores a bonus"), ("Review your", "whole game"), ("Track how you", "improve")],
 "sv": [("Coachen visar", "det bästa draget"), ("Tre sorters regler", "i samma app"), ("Se vad varje", "misstag kostar"), ("Extra Yatzy-bonus", "med amerikanska regler"), ("Gå igenom", "hela partiet"), ("Följ hur du", "blir bättre")],
 "no": [("Coachen viser", "det beste trekket"), ("Tre regelsett", "i samme app"), ("Se hva hver", "feil koster"), ("Ekstra Yatzy-bonus", "med amerikanske regler"), ("Gå gjennom", "hele partiet"), ("Følg hvordan du", "blir bedre")],
 "da": [("Coachen viser", "det bedste træk"), ("Tre regelsæt", "i samme app"), ("Se, hvad hver", "fejl koster"), ("Ekstra Yatzy-bonus", "med amerikanske regler"), ("Gennemgå", "hele spillet"), ("Følg, hvordan du", "bliver bedre")],
 "fi": [("Valmentaja näyttää", "parhaan siirron"), ("Kolmet säännöt", "samassa sovelluksessa"), ("Näe, mitä jokainen", "virhe maksaa"), ("Lisä-Yatzysta bonus", "USA:n säännöillä"), ("Käy läpi", "koko peli"), ("Seuraa, miten", "kehityt")],
 "de": [("Der Coach zeigt", "den besten Zug"), ("Drei Regelwerke", "in einer App"), ("Sieh, was jeder", "Fehler kostet"), ("Extra-Yatzys", "bringen Bonus"), ("Analysiere", "die ganze Partie"), ("Verfolge deine", "Fortschritte")]}

# Fyller i ett läge: rutor {index: poäng}. Överst räknas bonusen ut av appen själv.
SET = """([sheet,dice,rollNo,hints])=>{const s=YM.S;document.getElementById('hints').checked=hints;let m=0,up=0,sc=0,n=0;s.sheet=s.sheet.map(()=>null);
for(const [k,v] of Object.entries(sheet)){s.sheet[k]=v;m|=1<<k;sc+=v;n++;if(k<6)up+=v}
Object.assign(s,{mask:m,up:Math.min(63,up),scored:sc,round:n+1,rollNo,dice,held:[false,false,false,false,false],bonus:0,yb:0,loss:0});YM.render()}"""
# Spelar ett parti med coachen, med några näst bästa val inblandade, genom appens egna knappar.
PLAY = """async()=>{let x=11;Math.random=()=>{x=(x*48271)%2147483647;return x/2147483647};const w=ms=>new Promise(r=>setTimeout(r,ms));
document.getElementById('hints').checked=false;let i=0;
while(!YM.S.done&&i++<200){const S=YM.S;if(S.rollNo===0){document.getElementById('rollBtn').click();await w(5);continue}
 const a=YM.analysis();const miss=Math.random()<.3;
 if(a.catBest&&!(miss&&a.cats.length>1&&a.best-a.cats[1][1]<9)){document.querySelector(`tr[data-k="${a.cats[0][0]}"]`).click();await w(340);continue}
 if(a.catBest){document.querySelector(`tr[data-k="${a.cats[1][0]}"]`).click();await w(340);continue}
 const p=YM.keepOf(a,miss);p.forEach((h,j)=>{if(h!==YM.S.held[j])document.querySelector(`.die[data-i="${j}"]`).click()});document.getElementById('rollBtn').click();await w(5)}
return [YM.S.scored,YM.S.loss,i]}"""
# Vilka tärningar som ska sparas: bästa valet, eller ett rimligt sämre (kostar 1–8 poäng).
KEEP = """()=>{YM.keepOf=(a,miss)=>{const ks=[];const rec=(d,c)=>{if(d===6){ks.push(c.slice());return}for(let n=0;n<=5-c.reduce((p,q)=>p+q,0);n++){c[d]=n;rec(d+1,c)}c[d]=0};rec(0,[0,0,0,0,0,0]);
const D=YM.S.dice,cnt=[0,0,0,0,0,0];D.forEach(v=>cnt[v-1]++);const ok=ks.map((c,i)=>[c,a.kv[i]]).filter(([c])=>c.every((n,f)=>n<=cnt[f])).filter(([c])=>c.reduce((p,q)=>p+q,0)<5).sort((p,q)=>q[1]-p[1]);
let pick=ok[0];if(miss){const z=ok.find(o=>a.best-o[1]>1&&a.best-o[1]<8);if(z)pick=z}const u=pick[0].slice();return D.map(v=>{if(u[v-1]>0){u[v-1]--;return true}return false})}}"""
STATS = {"sc": [205, 231, 218, 246, 224, 259, 238, 271, 262], "us": [198, 236, 215, 251, 229, 312, 244, 268, 281], "de": [201, 229, 212, 248, 226, 295, 241, 262, 274]}

FRAME = """<body style="margin:0;width:402px;height:874px;overflow:hidden;background:linear-gradient(#a11d26,#9b1b24 45%,#6d0f17);font-family:Inter;position:relative">
<div style="position:absolute;top:44px;left:0;right:0;text-align:center;font-weight:700;font-size:{fs}px;line-height:1.22;letter-spacing:-.02em;color:#fff"><div style="color:#ffc83d">{a}</div>{b}</div>
<img src="data:image/png;base64,{img}" style="position:absolute;left:42px;top:152px;width:318px;height:696px;border-radius:24px;box-shadow:0 10px 30px rgba(0,0,0,.45)"></body>"""

PLAY_FRAME = """<body style="margin:0;width:360px;height:640px;overflow:hidden;background:linear-gradient(#a11d26,#9b1b24 45%,#6d0f17);font-family:Inter;position:relative">
<div style="position:absolute;top:24px;left:0;right:0;text-align:center;font-weight:700;font-size:{fs}px;line-height:1.22;letter-spacing:-.02em;color:#fff"><div style="color:#ffc83d">{a}</div>{b}</div>
<img src="data:image/png;base64,{img}" style="position:absolute;left:49px;top:104px;width:262px;height:524px;border-radius:22px;box-shadow:0 10px 30px rgba(0,0,0,.45)"></body>"""


def j(d):
    return {str(k): v for k, v in d.items()}


def main():
    args = [a for a in sys.argv[1:] if a != "--play"]
    play = "--play" in sys.argv
    vh, dlg, W, HH, frame, name = (744, 712, 360, 640, PLAY_FRAME, "play") if play else (814, 780, 402, 874, FRAME, "iphone")

    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    h = functools.partial(H, directory=".")
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8199), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for lang in args or LOC:
            loc, tz, rule = LOC[lang]

            def app(rule, intro=False, stats=None):
                c = b.new_context(locale=loc, timezone_id=tz, viewport={"width": 372, "height": vh}, device_scale_factor=3, service_workers="block")
                init = {"ym_rule": rule, "ym_seenIntro": not intro, "ym_lang": lang}
                if not intro:
                    init["ym_pro"] = True
                if stats:
                    init["ym_stats" + {"sc": "", "us": "_us", "de": "_de"}[rule]] = stats
                import json
                c.add_init_script("for(const [k,v] of Object.entries(%s))if(localStorage.getItem(k)==null)localStorage.setItem(k,JSON.stringify(v))" % json.dumps(init))
                g = c.new_page()
                g.on("pageerror", lambda e: print("FEL", e))
                g.goto("http://127.0.0.1:8199/yatzy/index.html")
                g.wait_for_function("window.YM&&YM.T")
                g.evaluate(KEEP)
                g.add_style_tag(content="*{animation:none!important;transition:none!important;caret-color:transparent!important}::-webkit-scrollbar{display:none}dialog,dialog .dlg{max-height:%dpx!important}" % dlg)
                return g

            def out(n, g):
                g.evaluate("document.activeElement&&document.activeElement.blur()")
                g.wait_for_timeout(350)
                img = base64.b64encode(g.screenshot()).decode()
                f = b.new_context(viewport={"width": W, "height": HH}, device_scale_factor=3).new_page()
                a, c = TXT[lang][n - 1]
                f.set_content(frame.format(a=a, b=c, img=img, fs=(27 if play else 32) if max(len(a), len(c)) > 19 else (30 if play else 35)))
                f.wait_for_timeout(200)
                assert f.evaluate("document.querySelector('div').scrollWidth") <= W
                f.screenshot(path=f"butik/yatzy/{name}-{lang}-{n}.png")
                g.context.close(); f.context.close()

            sheet = j({0: 2, 1: 6, 3: 12, 4: 10} if rule == "sc" else {0: 2, 1: 6, 3: 12, 9: 30})
            g = app(rule); g.evaluate(SET, [sheet, [6, 3, 6, 5, 6], 1, True]); out(1, g)
            if play:  # menyn i stället för välkomstrutan: Google vill inte ha "gratis" i bilderna
                g = app(rule); g.click("#menuBtn"); g.wait_for_selector("#menuDlg[open]"); out(2, g)
            else:
                g = app(rule, intro=True); g.wait_for_selector("#introDlg[open]"); out(2, g)
            g = app(rule); g.evaluate(SET, [sheet, [6, 3, 6, 5, 6], 1, False])
            g.click('.die[data-i="0"]'); g.evaluate("let q=[.9,.01,.5,.7,.2],i=0;Math.random=()=>q[i++%5]"); g.click("#rollBtn"); g.wait_for_timeout(300)
            g.evaluate("scrollTo(0,150)"); out(3, g)
            jr = "de" if rule == "de" else "us"
            g = app(jr); g.evaluate(SET, [j({0: 3, 2: 9, 3: 12, 8: 25, 11: 50}), [5, 5, 5, 5, 5], 2, True])
            g.evaluate("scrollTo(0,document.getElementById('dice').getBoundingClientRect().top+scrollY-14)"); out(4, g)
            g = app(rule); print(lang, "parti", g.evaluate(PLAY)); g.wait_for_selector("#endDlg[open]"); g.click("#reviewBtn"); g.wait_for_selector("#reviewDlg[open]"); out(5, g)
            st = [{"s": s, "l": l, "y": y, "b": bo, "d": 1} for s, l, y, bo in zip(STATS[rule], [31.2, 24.5, 27.1, 18.3, 21.6, 14.2, 16.8, 11.5, 9.4], [0, 1, 0, 1, 0, 2 if rule != "sc" else 1, 0, 1, 1], [0, 1, 0, 1, 0, 1, 1, 1, 1])]
            g = app(rule, stats=st); g.click("#menuBtn"); g.click("#mStats"); g.wait_for_selector("#statsDlg[open]"); out(6, g)
        b.close()


main()
