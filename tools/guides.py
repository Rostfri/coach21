#!/usr/bin/env python3
# Bygger strategisidorna: guide/<lang>/<slug>.html, guide/<lang>/index.html, sitemap.xml, robots.txt
# Kör: python3 tools/guides.py   (från repots rot)
import os, sys, html, datetime
sys.path.insert(0, os.path.dirname(__file__))
from guides_content import C
SITE='https://21mentor.com'
SLUGS=['how-to-count-cards','basic-strategy','illustrious-18']
HL={'zh':'zh-Hans','zh-tw':'zh-Hant'}
NAV={'zh-tw':'繁中','zh':'简中'}
UP=[2,3,4,5,6,7,8,9,10,11]
def lab(u): return 'A' if u==11 else str(u)
# Grundstrategi, 6 lekar S17 DAS, ingen surrender
def hard(t,u):
    if t>=17: return 'S'
    if t>=13: return 'S' if u<=6 else 'H'
    if t==12: return 'S' if 4<=u<=6 else 'H'
    if t==11: return 'D' if u<=10 else 'H'
    if t==10: return 'D' if u<=9 else 'H'
    if t==9: return 'D' if 3<=u<=6 else 'H'
    return 'H'
def soft(o,u):  # o = andra kortet (A+o)
    if o>=8: return 'S'
    if o==7: return 'Ds' if 3<=u<=6 else ('S' if u in (2,7,8) else 'H')
    if o==6: return 'D' if 3<=u<=6 else 'H'
    if o in (4,5): return 'D' if 4<=u<=6 else 'H'
    return 'D' if 5<=u<=6 else 'H'
def pair(p,u):
    if p in (11,8): return 'P'
    if p==10: return 'S'
    if p==9: return 'P' if u in (2,3,4,5,6,8,9) else 'S'
    if p==7: return 'P' if u<=7 else 'H'
    if p==6: return 'P' if u<=6 else 'H'
    if p==5: return hard(10,u)
    if p==4: return 'P' if u in (5,6) else 'H'
    return 'P' if u<=7 else 'H'
DEVQ=[[16,10,0,'S','H'],[15,10,4,'S','H'],[16,9,5,'S','H'],[12,3,2,'S','H'],[12,2,3,'S','H'],[13,2,-1,'S','H'],[13,3,-2,'S','H'],[12,4,0,'S','H'],[12,5,-2,'S','H'],[12,6,-1,'S','H'],[10,10,4,'Dbl','H'],[10,11,4,'Dbl','H'],[11,11,1,'Dbl','H'],[9,2,1,'Dbl','H'],[9,7,3,'Dbl','H'],['10,10',5,5,'P','S'],['10,10',6,4,'P','S']]
FAB=[[14,10,3],[15,10,0],[15,9,2],[15,11,1]]
def idx(n): return ('+%d'%n) if n>0 else ('0' if n==0 else '−%d'%(-n))
CSS='''*{box-sizing:border-box}body{margin:0;background:#101b20;color:#e8efe9;font:17px/1.6 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
a{color:#9fd8bd}header{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:12px 16px;border-bottom:1px solid #23363a;flex-wrap:wrap}
.logo{display:flex;align-items:center;gap:8px;text-decoration:none;color:#f1d98a;font:700 20px Georgia,serif}.logo b{display:inline-block;background:#1f6b46;border:2px solid #d9b85c;border-radius:7px;padding:0 6px;color:#fff;font:italic 800 17px system-ui}
nav.lang{font-size:14px;line-height:1.9}nav.lang a{margin:0 3px;text-decoration:none}nav.lang a.on{color:#f1d98a;font-weight:700}
main{max-width:760px;margin:0 auto;padding:18px 16px 40px}h1{font:700 32px/1.2 Georgia,serif;color:#f1d98a;margin:10px 0 14px}h2{font:700 22px/1.3 Georgia,serif;color:#f1d98a;margin:28px 0 8px}
.crumb{font-size:14px;color:#9fb3ac}.cta{background:#163a2c;border:1px solid #2f6b50;border-radius:14px;padding:16px 18px;margin:26px 0}.cta strong{font-size:19px;color:#fff}.cta p{margin:4px 0 12px;color:#cfe0d8}
.btn{display:inline-block;background:#d9b85c;color:#14241c;font-weight:700;text-decoration:none;padding:10px 18px;border-radius:10px}
.tw{overflow-x:auto;margin:10px 0}table{border-collapse:collapse;font-size:14px;min-width:100%}th,td{border:1px solid #101b20;padding:5px 4px;text-align:center}th{background:#1c2c30;color:#f1d98a}
td.H{background:#c94b4b;color:#fff}td.S{background:#3f8f4f;color:#fff}td.D{background:#d9b85c;color:#14241c}td.Ds{background:#e8a33c;color:#14241c}td.P{background:#4a74c9;color:#fff}td.L{background:#1c2c30;font-weight:700}
.legend span{display:inline-block;margin:3px 10px 3px 0;font-size:14px}.legend i{display:inline-block;width:14px;height:14px;border-radius:3px;vertical-align:-2px;margin-right:5px}
table.dev td{text-align:left;padding:6px 8px;background:#16262a}table.dev th{text-align:left;padding:6px 8px}.small{font-size:14px;color:#9fb3ac}
.list a{display:block;background:#16262a;border:1px solid #23363a;border-radius:12px;padding:14px 16px;margin:10px 0;text-decoration:none;color:#e8efe9}.list a b{color:#f1d98a;font-size:18px}
footer{max-width:760px;margin:0 auto;padding:16px;border-top:1px solid #23363a;font-size:13px;color:#9fb3ac}'''
def e(s): return html.escape(s, quote=True)
def chart(u):
    cols=''.join('<th>%s</th>'%lab(x) for x in UP)
    def tbl(title, rows):
        h='<h2>%s</h2><div class="tw"><table><tr><th>%s ↓ / %s →</th>%s</tr>'%(e(title),e(u['hand']),e(u['up']),cols)
        for name,f in rows: h+='<tr><td class="L">%s</td>%s</tr>'%(name,''.join('<td class="%s">%s</td>'%(f(x),{'H':'H','S':'S','D':'D','Ds':'Ds','P':'P'}[f(x)]) for x in UP))
        return h+'</table></div>'
    out=tbl(u['hard'],[(('8−' if t==8 else ('17+' if t==17 else str(t))),(lambda x,t=t:hard(t,x))) for t in range(8,18)])
    out+=tbl(u['soft'],[('A,%d'%o,(lambda x,o=o:soft(o,x))) for o in range(2,10)])
    out+=tbl(u['pairs'],[(('A,A' if p==11 else '%d,%d'%(p,p)),(lambda x,p=p:pair(p,x))) for p in (11,10,9,8,7,6,5,4,3,2)])
    cl={'H':'#c94b4b','S':'#3f8f4f','D':'#d9b85c','Ds':'#e8a33c','P':'#4a74c9'}
    out+='<p class="legend">'+''.join('<span><i style="background:%s"></i><b>%s</b> = %s</span>'%(cl[k],k,e(u[k])) for k in ('H','S','D','Ds','P'))+'</p>'
    return out+'<p class="small">%s</p>'%e(u['rules'])
def dev(u,lang):
    lc=(lambda x:x) if lang=='de' else (lambda x:x[0].lower()+x[1:])
    A={'S':u['S'],'H':u['H'],'Dbl':u.get('Dbl',u['D'].split(',')[0].split('،')[0]),'P':u['P']}
    F=u.get('fmt','<b>{a}</b>, %s {b}'%u['otherwise'])
    h='<div class="tw"><table class="dev"><tr><th>%s</th><th>%s</th><th>%s</th><th>%s</th></tr>'%(e(u['hand']),e(u['up']),e(u['at']),e(u['act']))
    h+='<tr><td>%s</td><td>A</td><td dir="ltr">%s</td><td>%s</td></tr>'%(e(u['ins']),'+3',e(u['ins']))
    for hd,vs,n,a,b in DEVQ: h+='<tr><td>%s</td><td>%s</td><td dir="ltr">%s</td><td>%s</td></tr>'%(hd,lab(vs),idx(n),F.format(a=e(A[a]),b=e(lc(A[b]))))
    h+='<tr><th colspan="4">Fab 4 (%s)</th></tr>'%e(u['sur'])
    for hd,vs,n in FAB: h+='<tr><td>%d</td><td>%s</td><td dir="ltr">%s</td><td>%s</td></tr>'%(hd,lab(vs),idx(n),F.format(a=e(u['sur']),b=e(lc(u['H']))))
    return h+'</table></div>'
def cta(u): return '<div class="cta"><strong>%s</strong><p>%s</p><a class="btn" href="/count/">%s</a></div>'%(e(u['cta']),e(u['ctasub']),e(u['open']))
def alts(slug):
    f=(slug+'.html') if slug else ''
    s=''.join('<link rel="alternate" hreflang="%s" href="%s/guide/%s/%s">'%(HL.get(l,l),SITE,l,f) for l in C)
    return s+'<link rel="alternate" hreflang="x-default" href="%s/guide/en/%s">'%(SITE,f)
def langnav(lang,slug):
    f=(slug+'.html') if slug else ''
    return '<nav class="lang">'+' '.join('<a href="../%s/%s"%s>%s</a>'%(l,f,' class="on"' if l==lang else '',NAV.get(l,l.upper())) for l in C)+'</nav>'
def page(lang,slug,title,desc,body):
    u=C[lang]['ui']; f=(slug+'.html') if slug else ''
    return '''<!DOCTYPE html>
<html lang="%s"%s><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s</title><meta name="description" content="%s"><link rel="canonical" href="%s/guide/%s/%s">%s
<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:type" content="article"><meta property="og:url" content="%s/guide/%s/%s"><meta property="og:image" content="%s/icon-512.png">
<meta name="theme-color" content="#101b20"><link rel="icon" href="/icon-192.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><style>%s</style></head>
<body><header><a class="logo" href="/"><b>21</b>Mentor</a>%s</header><main>%s</main>
<footer>%s <a href="/privacy/%s.html">Privacy</a></footer></body></html>
'''%(HL.get(lang,lang),' dir="rtl"' if C[lang].get('dir')=='rtl' else '',e(title),e(desc),SITE,lang,f,alts(slug),e(title),e(desc),SITE,lang,f,SITE,CSS,langnav(lang,slug),body,e(u['disc']),lang)
def build(root):
    urls=[]
    for lang,c in C.items():
        u=c['ui']; d=os.path.join(root,'guide',lang); os.makedirs(d,exist_ok=True)
        for slug in SLUGS:
            p=c['pages'][slug]
            b='<p class="crumb"><a href="/">%s</a> › <a href="./">%s</a></p><h1>%s</h1>'%(e(u['home']),e(u['guides']),e(p['h']))
            for blk in p['b']:
                k=blk[0]
                if k=='h2': b+='<h2>%s</h2>'%e(blk[1])
                elif k=='p': b+='<p>%s</p>'%blk[1]
                elif k in('ul','ol'): b+='<%s>%s</%s>'%(k,''.join('<li>%s</li>'%x for x in blk[1]),k)
                elif k=='chart': b+=chart(u)
                elif k=='dev': b+=dev(u,lang)
                elif k=='cta': b+=cta(u)
            b+='<h2>%s</h2><div class="list">%s</div>'%(e(u['other']),''.join('<a href="%s.html"><b>%s</b><br><span class="small">%s</span></a>'%(s,e(c['pages'][s]['h']),e(c['pages'][s]['d'])) for s in SLUGS if s!=slug))
            open(os.path.join(d,slug+'.html'),'w').write(page(lang,slug,p['t'],p['d'],b)); urls.append('%s/guide/%s/%s.html'%(SITE,lang,slug))
        t='21Mentor – '+u['guides']
        b='<h1>%s</h1><div class="list">%s</div>%s'%(e(u['guides']),''.join('<a href="%s.html"><b>%s</b><br><span class="small">%s</span></a>'%(s,e(c['pages'][s]['h']),e(c['pages'][s]['d'])) for s in SLUGS),cta(u))
        open(os.path.join(d,'index.html'),'w').write(page(lang,'',t,c['pages']['how-to-count-cards']['d'],b)); urls.append('%s/guide/%s/'%(SITE,lang))
    today=datetime.date.today().isoformat()
    sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for x in [SITE+'/',SITE+'/count/']+urls: sm+='<url><loc>%s</loc><lastmod>%s</lastmod></url>\n'%(x,today)
    open(os.path.join(root,'sitemap.xml'),'w').write(sm+'</urlset>\n')
    open(os.path.join(root,'robots.txt'),'w').write('User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n'%SITE)
    print(len(urls),'sidor')
build(os.path.join(os.path.dirname(__file__),'..'))
