#!/usr/bin/env python3
"""'Your year, at a glance' after Name (her ask 15 Dec 6:40pm: new users don't know what to expect).
Date-aware timeline + Peek at an example year. Idempotent (rewrites the board)."""
import sys, json
P = sys.argv[1].rstrip('/') + '/'
H = "font-family:'Archivo',sans-serif"
SER = "font-family:'Instrument Serif',serif;font-weight:400"

JS = r"""renderVals(){const G=(typeof YIB!=='undefined'&&YIB&&YIB.live)?YIB:null;
const MO=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
const td=(G&&G.today)||'10 Feb';const mi=Math.max(0,MO.indexOf((td.split(' ')[1]||'Feb').slice(0,3)));
const ny=G?(G.year||2027):2027;const cy=mi===11?ny-1:ny;const py=cy-1;
let R=[];let title='Your year, at a glance.';
if(mi===11){R=[
 ['Today','Wrap '+cy+' from what you remember','No seeds needed. About 10 minutes, and you can stop any time.',1],
 ['Then','Keep your recap','A page for '+cy+' you can reread, or save as a PDF.',0],
 ['Then','Plant hopes for '+(cy+1),'A hope or two for the parts of life you care about. Sealed till next December.',0],
 ['All of '+(cy+1),'Plant seeds as life happens','A few words about a moment. About 10 seconds each.',0]];title='Your next few weeks, at a glance.';}
else if(mi===0){R=[
 ['Today','Wrap '+py+', or start fresh','Wrapping takes about 10 minutes, from what you remember.',1],
 ['Any day','Plant a seed','A few words about a moment. About 10 seconds. No streaks, no stress.',0],
 ['June','A gentle check-in, if you like','Rate each part of life from 1 to 10. About 3 minutes.',0],
 ['December','Wrap '+cy,'Your words, your moments, your Wheel. You keep the recap.',0]];}
else{R=[
 ['Today','Pick your petals','The parts of life you want to keep. About a minute.',1],
 ['Any day','Plant a seed','A few words about a moment. About 10 seconds. No streaks, no stress.',0],
 mi<=5?['June','A gentle check-in, if you like','Rate each part of life from 1 to 10. About 3 minutes.',0]:['Any time','A first look at your Wheel','Started after June? See how each part of life feels.',0],
 ['December','Wrap '+cy,'Your words, your moments, your Wheel. You keep the recap, then plant hopes for '+(cy+1)+'.',0]];}
return {title:title,rows:R.map((r,j)=>({when:r[0],t:r[1],s:r[2],dot:r[3]?'#2445FF':'#fff',ring:r[3]?'#2445FF':'rgba(23,20,43,.25)',line:j<R.length-1}))};}"""

ARROW = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"></path></svg>'
BACK = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 12H5M11 6l-6 6 6 6"></path></svg>'

BODY = f'''<div data-yb-glance style="width:390px;height:844px;position:relative;overflow:hidden;background:#FAF7F0;color:#17142B">
<div style="position:absolute;inset:0 0 auto 0;height:300px;background:radial-gradient(110% 80% at 10% 0%,#DCE6FF 0%,rgba(220,230,255,0) 60%),radial-gradient(90% 70% at 100% 0%,#FFE0F1 0%,rgba(255,224,241,0) 60%)"></div>
<div style="position:absolute;left:20px;top:20px"><a href="Name.dc.html" aria-label="Back" style="width:44px;height:44px;border-radius:50%;background:rgba(255,255,255,.8);display:flex;align-items:center;justify-content:center;color:#17142B">{BACK}</a></div>
<div style="position:absolute;left:24px;right:24px;top:84px;display:flex;flex-direction:column;gap:8px"><h1 style="margin:0;{H};font-stretch:125%;font-weight:900;letter-spacing:-.02em;font-size:30px;line-height:1.04">{{{{ title }}}}</h1>
<p style="margin:0;{H};font-size:16px;line-height:22px">Here’s what to expect. Skip anything, any time.</p></div>
<div style="position:absolute;left:24px;right:24px;top:212px;display:flex;flex-direction:column">
<sc-for list="{{{{ rows }}}}" as="r" hint-placeholder-count="4"><div style="display:flex;gap:16px;min-height:100px">
<div style="width:18px;display:flex;flex-direction:column;align-items:center;flex:none"><span style="width:14px;height:14px;border-radius:50%;background:{{{{ r.dot }}}};box-shadow:inset 0 0 0 2px {{{{ r.ring }}}};margin-top:4px;flex:none"></span><sc-if value="{{{{ r.line }}}}" hint-placeholder-val="{{{{ true }}}}"><span style="flex:1;width:2px;background:rgba(23,20,43,.12);margin:4px 0"></span></sc-if></div>
<div style="display:flex;flex-direction:column;gap:3px;padding-bottom:16px"><span style="{H};font-weight:700;font-size:14px;color:#4A4560">{{{{ r.when }}}}</span><span style="{SER};font-size:24px;line-height:1.1">{{{{ r.t }}}}</span><span style="{H};font-size:15px;line-height:1.4;color:#4A4560">{{{{ r.s }}}}</span></div></div></sc-for></div>
<div style="position:absolute;left:24px;right:24px;bottom:34px;display:flex;flex-direction:column;gap:14px;align-items:center">
<a href="RecapA.dc.html" data-yb-peek style="display:inline-flex;align-items:center;gap:8px;{H};font-weight:700;font-size:16px;color:#2445FF;text-decoration:none;min-height:44px">Peek at an example year {ARROW}</a>
<a href="Petals.dc.html" data-yb-glancego class="yb-btn" style="align-self:stretch;display:block;text-align:center;background:#17142B;color:#fff;{H};font-weight:700;font-size:18px;padding:18px;border-radius:999px;text-decoration:none">Sounds good</a></div>
</div>'''

PAGE = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Your year, at a glance</title>
<script src="./support.js"></script>
<link rel="stylesheet" href="/_blob/1d1515087925aa691153fe82ff4d3cd9">
<link rel="stylesheet" href="/_blob/57e3beb5402d265fa6ed392784ed1fb3">
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&family=Instrument+Serif:ital@0;1&family=Bricolage+Grotesque:opsz,wght@12..96,200..800&display=swap">
<style>
body{{margin:0;background:#FAF7F0}}
a{{color:#2445FF}}
/*yb-glance*/</style>
</helmet>
{BODY}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview": {{"width": 390, "height": 844}}}}'>
class Component extends DCLogic {{
{JS}
}}
</script>
</body>
</html>
'''
open(P + 'YearGlance.dc.html', 'w', encoding='utf-8').write(PAGE)
cj = json.load(open(P + 'canvas.json'))
cj['boards']['YearGlance.dc.html'] = {"h": 844, "w": 390, "is_interactive": True, "x": 4230, "y": 2500, "title": "Your year, at a glance (after Name, by date)"}
if 'YearGlance.dc.html' not in cj['order']:
    cj['order'].insert(cj['order'].index('Petals.dc.html'), 'YearGlance.dc.html')
json.dump(cj, open(P + 'canvas.json', 'w'), ensure_ascii=False)
print('glance ok')
