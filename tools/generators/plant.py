"""December, part two: Plant 2027. A hope for every petal, then one word. Replaces the old 'Looking ahead' step."""
import json
import app
from app import *

GHOST = 'stroke-dasharray="0.1 5.2" stroke-linecap="round"'
HOPES = {'love': ['More time with the people I love', 'Phones down at dinner', 'Say it more often'],
         'family': ['Monthly dinner with Ah Ma', 'Call home every Sunday', 'Plan a family trip'],
         'friends': ['Host one supper a month', 'Visit Jas in Melbourne', 'Reply faster, love harder'],
         'health': ['Swim once a week', 'Sleep by 12', 'Run a 10k, slowly'],
         'work': ['Find work that fits me', 'Learn one new skill', 'Leave on time on Fridays'],
         'money': ['Feel calmer about money', 'Start an emergency fund', 'Spend on what matters'],
         'growth': ['Read 12 books', 'Say no without guilt', 'Start therapy'],
         'fun': ['Try a pottery class', 'One new hobby', 'More beach days'],
         'makan': ['Cook one new dish a month', 'Try every hawker in Tiong Bahru', 'Bake bread']}
PA = [{'k': k, 'n': n, 'c': COLS[k], 'sug': HOPES[k]} for k, n in AREAS]
DEF = {'health': 'Swim once a week, even in the crazy weeks at work', 'family': 'Have a proper dinner with Ah Ma every month, just the two of us, at her favourite places', 'money': 'Save enough for Japan in autumn without stressing over every coffee'}
WHY = {'family': 'She turns 91. I don’t want to look back and wish I’d gone more.', 'health': 'I feel most like myself after a swim.'}

# the shared petal (logo almond, 10% rounder tip), in JS
SOFT_JS = '''const soft=(b,T,hw)=>{const Lp=b-T,h=hw*1.1,k=.26,f=(v)=>v.toFixed(2);const sd=(sg)=>{const qx=100+sg*2*h,qy=b-.55*Lp;const B=sg>0?[100,b]:[100,T],E=sg>0?[100,T]:[100,b];
let c1=[B[0]+2/3*(qx-B[0]),B[1]+2/3*(qy-B[1])],c2=[E[0]+2/3*(qx-E[0]),E[1]+2/3*(qy-E[1])];const tc=[100+sg*1.05*h,b-.98*Lp];
if(sg>0)c2=[c2[0]*(1-k)+tc[0]*k,c2[1]*(1-k)+tc[1]*k];else c1=[c1[0]*(1-k)+tc[0]*k,c1[1]*(1-k)+tc[1]*k];
return `C${f(c1[0])} ${f(c1[1])} ${f(c2[0])} ${f(c2[1])} ${f(E[0])} ${f(E[1])}`;};return `M100 ${b}`+sd(1)+sd(-1)+'Z';};'''

HOPES_LOGIC = """renderVals(){const s=this.state||{};const G=(typeof YIB!=='undefined'&&YIB&&YIB.live)?YIB:null;const PA=%s;const GEN=['More time for it','One small habit','Something new to try'];const A=(G&&G.petals&&G.petals.length)?G.petals.map(p=>{const m=PA.find(x=>x.k===p.k);return {k:p.k,n:p.n,c:p.c,sug:m?m.sug:GEN};}):PA;const H=s.h||(G?(G.hopes||{}):%s);const Y=s.y||(G?(G.hwhy||{}):%s);const i=s.i??(G?0:3);const cur=A[i]||A[0];
%s
const d=soft(92,24,13);
const n=A.filter(a=>(H[a.k]||'').trim()).length;
const keep=(o)=>{const st=Object.assign({h:H,y:Y,i:i},o);if(G){G.hopes=st.h;G.hwhy=st.y;}this.setState(st);};
const set=(t)=>keep({h:Object.assign({},H,{[cur.k]:t})});
return {name:cur.n,col:cur.c,pos:(i+1)+' of '+A.length,hope:H[cur.k]||'',why:Y[cur.k]||'',
 typeHope:(e)=>set(e.target.value),typeWhy:(e)=>keep({y:Object.assign({},Y,{[cur.k]:e.target.value})}),
 sug:cur.sug.map(t=>({t:t,pick:()=>set(t),bg:H[cur.k]===t?cur.c+'33':'#F6F4FA'})),
 cta:'Next: one word',
 petals:A.map((a,j)=>{const on=!!(H[a.k]||'').trim();return {t:'rotate('+(j*360/A.length)+' 100 100)',d:d,
  fill:on?a.c:'#FFFFFF',fop:on?.95:.55,stroke:j===i?'#17142B':(on?'none':a.c),sw:j===i?2.4:2.2,dash:(on||j===i)?'none':'0.1 5.2',pick:()=>keep({i:j})};}),
 prev:()=>keep({i:(i+A.length-1)%%A.length}),next:()=>keep({i:(i+1)%%A.length})};}""" % (json.dumps(PA), json.dumps(DEF), json.dumps(WHY), SOFT_JS)


def pstep(n, title, sub, body, nxt, back):
    sk = f'<a href="{nxt}" style="{BODY};font-weight:600;font-size:16px;color:{INK};text-decoration:none">Skip</a>'
    return f'''<div style="position:absolute;left:0;right:0;top:0;height:300px;overflow:hidden;-webkit-mask-image:linear-gradient(#000 40%,transparent);mask-image:linear-gradient(#000 40%,transparent)">{theme_bg('spring',0,50)}</div>
{subhead(f'<span style="{BODY};font-weight:600;font-size:14px;color:{GREY}">Plant 2027 · {n} of 2</span>', back, sk)}
{big(title, sub, 82)}
{body}'''


flower = lambda size: f'''<svg viewBox="0 0 200 200" role="img" aria-label="Your 2027 flower" style="width:{size}px;height:{size}px;overflow:visible"><sc-for list="{{{{ petals }}}}" as="p" hint-placeholder-count="9"><path d="{{{{ p.d }}}}" transform="{{{{ p.t }}}}" fill="{{{{ p.fill }}}}" fill-opacity="{{{{ p.fop }}}}" stroke="{{{{ p.stroke }}}}" stroke-width="{{{{ p.sw }}}}" stroke-dasharray="{{{{ p.dash }}}}" stroke-linecap="round" stroke-linejoin="round" onClick="{{{{ p.pick }}}}" style="cursor:pointer;transition:fill .3s"></path></sc-for><circle cx="100" cy="100" r="9" fill="{PINK}"></circle></svg>'''

arrow = lambda d, lab, h: f'<button type="button" onClick="{{{{ {h} }}}}" aria-label="{lab}" style="all:unset;cursor:pointer;width:40px;height:40px;border-radius:50%;background:#F3F0F8;display:flex;align-items:center;justify-content:center;flex:none">{chev(d,18,2.4)}</button>'

TA = f'all:unset;box-sizing:border-box;width:100%;border-radius:16px;background:#F6F4FA;padding:12px 16px;white-space:pre-wrap;overflow-wrap:break-word'
hopes_body = f'''<div style="position:absolute;left:0;right:0;top:172px;display:flex;justify-content:center">{flower(156)}</div>
<div style="position:absolute;left:16px;right:16px;top:340px;background:#fff;border-radius:28px;padding:14px 16px 16px;display:flex;flex-direction:column;gap:10px">
<div style="display:flex;align-items:center;gap:10px">{arrow('M15 6l-6 6 6 6','Previous petal','prev')}<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:2px"><span style="display:flex;align-items:center;gap:8px"><span style="width:12px;height:12px;border-radius:50%;background:{{{{ col }}}}"></span><span style="{DISP};font-size:22px;font-weight:900;line-height:1">{{{{ name }}}}</span></span><span style="{BODY};font-size:13px;color:{GREY}">{{{{ pos }}}}</span></div>{arrow('M9 6l6 6-6 6','Next petal','next')}</div>
<label style="display:flex;flex-direction:column;gap:6px"><span style="{BODY};font-weight:700;font-size:15px">In 2027, I hope…</span>
<textarea rows="3" value="{{{{ hope }}}}" onChange="{{{{ typeHope }}}}" placeholder="Write as much or as little as you like. Leave it blank to skip this petal." style="{TA};min-height:96px;{SERIF};font-style:italic;font-size:20px;line-height:1.25;color:{INK};resize:none"></textarea></label>
<div style="display:flex;gap:6px;flex-wrap:wrap"><sc-for list="{{{{ sug }}}}" as="g" hint-placeholder-count="3"><button type="button" onClick="{{{{ g.pick }}}}" style="all:unset;flex:none;cursor:pointer;border-radius:999px;padding:6px 12px;background:{{{{ g.bg }}}};{BODY};font-size:14px;font-weight:600;color:{INK}">{{{{ g.t }}}}</button></sc-for></div>
<label style="display:flex;flex-direction:column;gap:6px"><span style="{BODY};font-weight:700;font-size:15px">Why it matters <span style="font-weight:500;color:{GREY}">· optional</span></span>
<textarea rows="2" value="{{{{ why }}}}" onChange="{{{{ typeWhy }}}}" placeholder="Because…" style="{TA};min-height:68px;{BODY};font-size:16px;line-height:1.4;color:{INK};resize:none"></textarea></label></div>
<div style="position:absolute;left:24px;right:24px;bottom:30px"><a href="DecAhead.dc.html" class="yb-btn" style="display:block;text-align:center;background:{INK};color:#fff;{BODY};font-weight:700;font-size:18px;padding:18px;border-radius:999px;text-decoration:none">{{{{ cta }}}}</a></div>'''
out('PlantHopes', 'Plant 2027: a hope for each petal', pstep(1, 'A hope for<br>every petal', 'Tap a petal, write your hope. Skip any.', hopes_body, 'DecAhead.dc.html', 'PlantIntro.dc.html'), HOPES_LOGIC, '#FBF7F2')

# intro: the turn from wrapping to planting
INTRO_LOGIC = '''renderVals(){const G=(typeof YIB!=='undefined'&&YIB&&YIB.live)?YIB:null;const A=(G&&G.petals&&G.petals.length)?G.petals:%s;%s const d=soft(92,24,13);
return {petals:A.map((a,j)=>({t:'rotate('+(j*360/A.length)+' 100 100)',d:d,fill:'#FFFFFF',fop:.6,stroke:a.c,sw:2.2,dash:'0.1 5.2'}))};}''' % (json.dumps(PA), SOFT_JS)
intro = f'''{theme_bg('spring', 1, 55)}
<div style="position:absolute;left:24px;right:24px;top:28px;display:flex;justify-content:space-between;align-items:center">{wordmark()}<a href="RecapDone.dc.html" style="{BODY};font-weight:600;font-size:16px;color:{INK};text-decoration:none">Later</a></div>
<div style="position:absolute;left:0;right:0;top:120px;display:flex;justify-content:center">{flower(250)}</div>
<div style="position:absolute;left:16px;right:16px;bottom:16px;border-radius:32px;background:rgba(255,255,255,.66);backdrop-filter:blur(18px);border:1.5px solid rgba(255,255,255,.85);padding:24px 22px 18px;display:flex;flex-direction:column;gap:12px">
<span style="{BODY};font-weight:700;font-size:14px;letter-spacing:.06em;text-transform:uppercase;color:{GREY}">2026, wrapped</span>
<h1 style="margin:0;{SERIF};font-size:44px;line-height:1;font-weight:400">Now, plant <span style="font-style:italic">2027.</span></h1>
<p style="margin:0;{BODY};font-size:17px;line-height:24px">Give every petal a hope for the year ahead, and write a letter to open next December. Skip anything.</p>
<a href="PlantHopes.dc.html" class="yb-btn" style="margin-top:4px;text-align:center;background:{INK};color:#fff;{BODY};font-weight:700;font-size:18px;padding:18px;border-radius:999px;text-decoration:none">Start planting</a>
<a href="DecAhead.dc.html" style="align-self:center;{BODY};font-weight:600;font-size:16px;color:{INK};padding:8px;text-decoration:none">Just pick a word</a></div>'''
out('PlantIntro', 'Plant 2027: intro', intro, INTRO_LOGIC, '#FFF2F7')

# step 2: one word, why it, and a letter to open next December
AHEAD_LOGIC = """renderVals(){const s=this.state||{};const G=(typeof YIB!=='undefined'&&YIB&&YIB.live)?YIB:null;
const w=s.w!==undefined?s.w:(G?(G.word||''):'rest');const W=['rest','courage','roots','play','enough','soft'];
const up=(o)=>{if(G){if('w' in o)G.word=o.w;if('ww' in o)G.wordWhy=o.ww;if('lt' in o)G.letter=o.lt;}this.setState(o);};
const own=W.includes(w)?'':w;
return {seal:(G&&!Object.values(G.hopes||{}).some(x=>(x||'').trim())&&!(s.lt!==undefined?s.lt:(G.letter||'')).trim())?'Done':'Seal my hopes',word:w,hasWord:!!w,own:own,typeOwn:(e)=>up({w:e.target.value.trim().toLowerCase()}),
 ww:s.ww!==undefined?s.ww:(G?(G.wordWhy||''):'2026 was a sprint. I want a year that feels like a long walk.'),typeWhy:(e)=>up({ww:e.target.value}),
 lt:s.lt!==undefined?s.lt:(G?(G.letter||''):'Dear me, by the time you read this, I hope you swam more than you scrolled, and that Ah Ma’s dinners became our thing. Be proud of the small stuff too.'),typeLetter:(e)=>up({lt:e.target.value}),
 chips:W.map(x=>({t:x,pick:()=>up({w:x===w?'':x}),bg:x===w?'#17142B':'#fff',fg:x===w?'#fff':'#17142B'}))};}"""
ahead = f'''<div style="position:absolute;left:20px;right:20px;top:208px;display:flex;flex-direction:column;gap:12px">
<div style="display:flex;flex-wrap:wrap;gap:8px"><sc-for list="{{{{ chips }}}}" as="c" hint-placeholder-count="6"><button type="button" onClick="{{{{ c.pick }}}}" style="all:unset;cursor:pointer;border-radius:999px;padding:9px 16px;background:{{{{ c.bg }}}};color:{{{{ c.fg }}}};{BODY};font-weight:600;font-size:16px;box-shadow:inset 0 0 0 1.5px rgba(23,20,43,.12)">{{{{ c.t }}}}</button></sc-for><input type="text" value="{{{{ own }}}}" onChange="{{{{ typeOwn }}}}" placeholder="+ My own" aria-label="Your own word" style="all:unset;box-sizing:border-box;width:120px;border-radius:999px;padding:9px 16px;{BODY};font-weight:600;font-size:16px;color:{INK};box-shadow:inset 0 0 0 1.5px {COB}"></div>
<sc-if value="{{{{ hasWord }}}}" hint-placeholder-val="{{{{ true }}}}"><label style="display:flex;flex-direction:column;gap:6px"><span style="{BODY};font-weight:700;font-size:15px">Why <span style="{SERIF};font-style:italic;font-weight:400;font-size:20px">{{{{ word }}}}</span>? <span style="font-weight:500;color:{GREY}">· optional</span></span>
<textarea rows="2" value="{{{{ ww }}}}" onChange="{{{{ typeWhy }}}}" placeholder="Because…" style="{TA};min-height:64px;background:#fff;{BODY};font-size:16px;line-height:1.4;color:{INK};resize:none"></textarea></label></sc-if>
<label style="display:flex;flex-direction:column;gap:6px;margin-top:6px"><span style="{BODY};font-weight:700;font-size:15px">A letter to you, next December <span style="font-weight:500;color:{GREY}">· optional</span></span>
<span style="{BODY};font-size:14px;color:{GREY};margin-top:-2px">Sealed till then. It opens your 2027 recap.</span>
<textarea rows="6" value="{{{{ lt }}}}" onChange="{{{{ typeLetter }}}}" placeholder="Dear me, by the time you read this, I hope…" style="{TA};min-height:170px;background:#fff;{SERIF};font-size:20px;line-height:1.3;color:{INK};resize:none"></textarea></label></div>
<div style="position:absolute;left:24px;right:24px;bottom:34px">{btn('{{ seal }}','RecapDone.dc.html')}</div>'''
out('DecAhead', 'Plant 2027: one word and a letter', pstep(2, 'One word<br>for 2027', 'Something to grow toward.', ahead, 'RecapDone.dc.html', 'PlantHopes.dc.html'), AHEAD_LOGIC, '#FBF7F2')
print('ok')

# next December: rate each petal against the hope you planted
H27 = {'love': 'A weekend away, just us', 'family': 'Monthly dinner with Ah Ma', 'health': 'Swim once a week', 'work': 'Lead one project I’m proud of', 'money': 'Save for Japan', 'fun': 'Try a pottery class'}
WA2 = [dict(a, h=H27.get(a['k'], '')) for a in app.WA]
L2 = app.DW_LOGIC.replace(json.dumps(app.WA), json.dumps(WA2)).replace("return {name:cur.n,", "return {hope:cur.h,hasHope:!!cur.h,noHope:!cur.h,name:cur.n,")
L2 = L2.replace("const r=s.r||{love:'Sunny',family:'Rainbow'}", "const r=s.r||{love:'Sunny',family:'Rainbow'};const i0=0").replace("?2:s.i", "?4:s.i")
hope_row = f'''<sc-if value="{{{{ hasHope }}}}" hint-placeholder-val="{{{{ true }}}}"><div style="margin-top:-6px;text-align:center;border-radius:16px;background:#FFF2F7;padding:8px 12px"><span style="{BODY};font-size:13px;font-weight:700;color:{GREY}">You hoped to </span><span style="{SERIF};font-style:italic;font-size:19px">{{{{ hope }}}}</span></div></sc-if>
<sc-if value="{{{{ noHope }}}}" hint-placeholder-val="{{{{ false }}}}"><div style="margin-top:-6px;text-align:center;{BODY};font-size:13px;color:{GREY}">No hope planted here. That’s fine.</div></sc-if>'''
b2 = app.dw_body.replace('top:172px;display:flex;justify-content:center"><svg', 'top:196px;display:flex;justify-content:center"><svg').replace('width:244px;height:244px', 'width:184px;height:184px').replace('top:432px', 'top:398px').replace('aria-label="Your 2026 flower so far"', 'aria-label="Your 2027 flower so far"')
b2 = b2.replace('<sc-if value="{{ hasSeeds }}"', hope_row + '\n<sc-if value="{{ hasSeeds }}"', 1)
assert 'You hoped to' in b2
hdr = app.step(3, 'Your year<br>in petals', 'Did each hope bloom? Slide from gloom to bloom.', b2, 'DecPrompts.dc.html', 'DecMoments.dc.html').replace('Wrap 2026 ·', 'Wrap 2027 ·')
_old_out=None and out('DecWheelHopes', 'December 2027: rate each petal against its hope', hdr, L2, '#F4F6FC')
print('hopes ok')
