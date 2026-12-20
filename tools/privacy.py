#!/usr/bin/env python3
# Bygger privacy.html (svenska + engelska, språkmeny) och privacy/<lang>.html. Kör från repots rot.
import os, sys, html
sys.path.insert(0, os.path.dirname(__file__))
from privacy_content import P
GH='https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement'
CF='https://www.cloudflare.com/privacypolicy/'
IS='https://github.com/Rostfri/coach21/issues'
HL={'zh':'zh-Hans','zh-tw':'zh-Hant'}
CSS='body{margin:0;background:#101b20;color:#f5f2e9;font:16px/1.6 system-ui}main{max-width:760px;margin:auto;padding:24px}h1{color:#e6c88b;font-size:26px}h2{color:#e6c88b;font-size:20px;margin-top:32px}a{color:#9fd8bd}hr{border:0;border-top:1px solid #3a4a50;margin:40px 0}small{color:#b4c7c0}nav{font-size:14px;line-height:2}nav a{margin-right:10px;white-space:nowrap}'
def section(l):
    p=P[l]; e=html.escape
    lk=lambda u,t:'<a href="%s">%s</a>'%(u,e(t))
    out='<h1>21Mentor – %s</h1><small>%s</small>'%(e(p['t']),e(p['u']))
    for h,x in p['s']:
        out+='<h2>%s</h2><p>%s</p>'%(e(h),e(x).replace('{gh}',lk(GH,p['gh'])).replace('{cf}',lk(CF,p['cf'])).replace('{is}',lk(IS,p['is_'])))
    return out
def nav(pre): return '<nav>'+' '.join('<a href="%s%s.html" lang="%s">%s</a>'%(pre,l,HL.get(l,l),html.escape(P[l]['name'])) for l in P)+'</nav>'
def doc(lang,title,body,dir_=''):
    return '<!doctype html>\n<html lang="%s"%s>\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<title>%s</title>\n<style>%s</style>\n</head>\n<body>\n<main>\n%s\n</main>\n</body>\n</html>\n'%(lang,dir_,html.escape(title),CSS,body)
root=os.path.join(os.path.dirname(__file__),'..'); os.makedirs(os.path.join(root,'privacy'),exist_ok=True)
for l in P:
    d=' dir="rtl"' if P[l].get('dir')=='rtl' else ''
    open(os.path.join(root,'privacy',l+'.html'),'w').write(doc(HL.get(l,l),'21Mentor – '+P[l]['t'],nav('')+section(l),d))
open(os.path.join(root,'privacy.html'),'w').write(doc('sv','21Mentor – Integritetspolicy / Privacy Policy',nav('privacy/')+section('sv')+'\n<hr>\n'+section('en')))
print(len(P),'språk')
