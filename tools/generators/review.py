"""Her 14 Dec review: December words (one feelings list, start empty), seeds step (typeable, nudges),
four optional questions, My hopes, Nudge me, Download my year. Holes are written [[x]]."""
import json
import app
from app import *
from ydata import FEEL, G as GJS
from plant import H27

H = lambda s: s.replace('[[', '{{ ').replace(']]', ' }}')
def outh(name, title, inner, logic=EMPTY, bg=PAPER):
    out(name, title, H(inner), logic, bg)

FIELD = f'all:unset;box-sizing:border-box;width:100%;border-radius:16px;background:#fff;padding:12px 16px;{BODY};font-size:16px;line-height:1.4;color:{INK};box-shadow:inset 0 0 0 1px #E6E1EF;resize:none'

# ---------- Wrap 1 of 4: words ----------
WL = ('renderVals(){const s=this.state||{};' + GJS + 'const F=%s;' % json.dumps([[g, c, w] for g, c, w in FEEL]) +
      "const p=s.p||(G?(G.words||[]):['Full','Tender']);const own=s.own||'';"
      "const set=(n)=>{if(G)G.words=n;this.setState({p:n});};"
      "const tog=(w)=>set(p.includes(w)?p.filter(x=>x!==w):p.concat(w));"
      "const add=()=>{const t=own.trim();if(!t){return;}const w=t[0].toUpperCase()+t.slice(1).toLowerCase();if(!p.includes(w)){if(G)G.words=p.concat(w);this.setState({p:p.concat(w),own:''});}else this.setState({own:''});};"
      "const line=p.length?p.map((w,i)=>i?w.toLowerCase():w).join(', ')+'.':'Tap any words below.';"
      "return {line:line,empty:!p.length,own:own,typeOwn:(e)=>this.setState({own:e.target.value}),add:add,"
      "groups:F.map(([g,c,L])=>({g:g,ws:L.concat(p.filter(x=>!F.some(f=>f[2].includes(x))&&g==='The in-betweens')).map(w=>({w:w,on:p.includes(w),t:()=>tog(w),st:p.includes(w)?'background:'+c+'33;color:#17142B;font-weight:700;box-shadow:inset 0 0 0 1.5px '+c:'background:#fff;color:#17142B;font-weight:500;box-shadow:inset 0 0 0 1px #E6E1EF'}))}))};}")
outh('DecWords', 'December, your words', step(1, '2026 felt…', 'Gather the words that hold it. The highs, the lows, the in-betweens.', f'''
<div style="position:absolute;left:0;right:0;top:204px;bottom:104px;overflow-y:auto;padding:0 24px 16px;display:flex;flex-direction:column;gap:12px">
<div style="min-height:62px;border-radius:20px;background:#fff;display:flex;align-items:center;padding:10px 18px;box-sizing:border-box;{SERIF};font-style:italic;font-size:26px;line-height:1.15">[[line]]</div>
<div style="display:flex;gap:8px"><input type="text" value="[[own]]" onChange="[[typeOwn]]" placeholder="Add a word of your own" aria-label="Add a word of your own" style="{FIELD};height:48px;flex:1"><button type="button" onClick="[[add]]" style="all:unset;cursor:pointer;height:48px;padding:0 18px;border-radius:16px;background:{INK};color:#fff;{BODY};font-weight:700;font-size:16px">Add</button></div>
<sc-for list="[[groups]]" as="g" hint-placeholder-count="3"><div style="display:flex;flex-direction:column;gap:8px"><div style="{BODY};font-weight:800;font-size:15px;margin-top:4px">[[g.g]]</div><div style="display:flex;flex-wrap:wrap;gap:6px"><sc-for list="[[g.ws]]" as="c" hint-placeholder-count="9"><button type="button" onClick="[[c.t]]" aria-pressed="[[c.on]]" style="all:unset;cursor:pointer;height:40px;padding:0 14px;border-radius:999px;{BODY};font-size:16px;display:inline-flex;align-items:center;[[c.st]]">[[c.w]]</button></sc-for></div></div></sc-for>
</div>
<div style="position:absolute;left:24px;right:24px;bottom:30px">{btn('Next','DecMoments.dc.html')}</div>''', 'DecMoments.dc.html'), WL, '#F4F6FC')

# ---------- Wrap 2 of 4: seeds you remember (newcomer) ----------
NUDGE = [('A first', 'A first I want to remember'), ('A trip', 'A trip I keep thinking about'), ('A person', 'Someone who made my year'),
         ('A hard bit', 'Something hard I got through'), ('A small joy', 'A small joy that stuck')]
ML = ('renderVals(){const s=this.state||{};' + GJS + 'const N=%s;' % json.dumps(NUDGE) +
      "const v=s.v||(G?(G.jot||['','','']):['Moved into our first flat','','']);const ph=s.ph||['A moment from 2026','Another one','One more, if you like'];"
      "const typ=(k)=>(e)=>{const n=v.slice();n[k]=e.target.value;if(G)G.jot=n;this.setState({v:n,ph:ph});};"
      "const nudge=(t)=>{let k=v.findIndex(x=>!x.trim());if(k<0)k=2;const p=ph.slice();p[k]=t;this.setState({ph:p,v:v,hot:k});};"
      "return {v0:v[0],v1:v[1],v2:v[2],p0:ph[0],p1:ph[1],p2:ph[2],t0:typ(0),t1:typ(1),t2:typ(2),"
      "r0:s.hot===0?'box-shadow:inset 0 0 0 2px #2445FF':'',r1:s.hot===1?'box-shadow:inset 0 0 0 2px #2445FF':'',r2:s.hot===2?'box-shadow:inset 0 0 0 2px #2445FF':'',"
      "nudges:N.map(([n,t])=>({n:n,t:()=>nudge(t)}))};}")
box = lambda k: f'<input type="text" value="[[v{k}]]" onChange="[[t{k}]]" placeholder="[[p{k}]]" aria-label="Seed {k+1}" style="all:unset;box-sizing:border-box;width:100%;height:56px;border-radius:18px;background:#fff;padding:0 16px;{SERIF};font-style:italic;font-size:22px;color:{INK};[[r{k}]]">'
outh('DecMomentsNew', 'December, seeds you remember (newcomer)', step(2, 'Seeds to<br>remember', 'A seed is a moment you want to keep. No seeds yet? Jot a few you remember, or skip.', f'''
<div style="position:absolute;left:0;right:0;top:220px;bottom:104px;overflow-y:auto;padding:0 24px 16px;display:flex;flex-direction:column;gap:10px">
{box(0)}{box(1)}{box(2)}
<div style="{BODY};font-weight:700;font-size:15px;padding-top:8px">Need a nudge?</div>
<div style="display:flex;flex-wrap:wrap;gap:8px"><sc-for list="[[nudges]]" as="c" hint-placeholder-count="5"><button type="button" onClick="[[c.t]]" style="all:unset;cursor:pointer;height:40px;padding:0 14px;border-radius:999px;background:#fff;box-shadow:inset 0 0 0 1.5px {HAIR};{BODY};font-weight:600;font-size:15px;display:inline-flex;align-items:center">[[c.n]]</button></sc-for></div>
<div style="{BODY};font-size:14px;color:{GREY}">Your recap only shows the seeds you add.</div>
</div>
<div style="position:absolute;left:24px;right:24px;bottom:30px">{btn('Next','DecPetals.dc.html')}</div>''', 'DecPetals.dc.html', 'DecWords.dc.html'), ML, '#F4F6FC')

# ---------- Wrap 4 of 4: a few questions ----------
QS = [('proud', 'What are you proud of?', 'A line is enough'), ('hard', 'What was hard?', 'Only if you want to. It stays on this phone.'),
      ('who', 'Who made your year better?', 'A name, or a few'), ('book', 'If 2026 were a book, its title would be…', 'The Year I…')]
QL = ('renderVals(){const s=this.state||{};' + GJS + 'const Q=%s;' % json.dumps(QS) +
      "const a=s.a||(G?(G.prompts||{}):{proud:'Saying no to the wrong project, and yes to the right one.'});"
      "return {qs:Q.map(([k,q,ph])=>({q:q,ph:ph,v:a[k]||'',t:(e)=>{const n=Object.assign({},a,{[k]:e.target.value});if(G)G.prompts=n;this.setState({a:n});}}))};}")
outh('DecPrompts', 'December, a few questions', step(4, 'A few<br>questions', 'All optional. Answer one, all or none.', f'''
<div style="position:absolute;left:0;right:0;top:204px;bottom:104px;overflow-y:auto;padding:0 20px 16px;display:flex;flex-direction:column;gap:12px">
<sc-for list="[[qs]]" as="q" hint-placeholder-count="4"><label style="background:#fff;border-radius:22px;padding:14px 16px;display:flex;flex-direction:column;gap:8px"><span style="{BODY};font-weight:800;font-size:18px;line-height:1.25">[[q.q]]</span><textarea rows="2" value="[[q.v]]" onChange="[[q.t]]" placeholder="[[q.ph]]" style="all:unset;box-sizing:border-box;width:100%;min-height:56px;{SERIF};font-style:italic;font-size:21px;line-height:1.3;color:{INK};resize:none"></textarea></label></sc-for>
<div style="{BODY};font-size:15px;line-height:1.4;color:#4A4560;padding:2px 6px">If this year feels heavy, talking helps. Samaritans of Singapore: call 1767, any time.</div>
</div>
<div style="position:absolute;left:24px;right:24px;bottom:30px">{btn('Play my recap','RecapA.dc.html')}</div>''', 'RecapA.dc.html', 'WheelReflect.dc.html'), QL, '#F4F6FC')

# ---------- My hopes (home for the hopes during the year) ----------
from plant import PA
HL = ('renderVals(){' + GJS + 'const PA=%s;const HS=%s;' % (json.dumps(PA), json.dumps(H27)) +
      "const A=(G&&G.petals&&G.petals.length)?G.petals:PA;const HP=G?(G.hopes||{}):HS;const w=G?(G.word||''):'rest';const ww=G?(G.wordWhy||''):'2026 was a sprint. I want a year that feels like a long walk.';"
      "const L=A.filter(a=>(HP[a.k]||'').trim()).map(a=>({n:a.n,c:a.c,h:HP[a.k]}));const yr=G?(G.year||2027):2027;"
      "return {yr:String(yr),word:w,hasWord:!!w,ww:ww,hasWhy:!!ww,list:L,has:L.length>0,none:!L.length&&!w,letter:G?!!(G.letter||'').trim():true,count:L.length+' of '+A.length+' petals have a hope'};}")
outh('MyHopes', 'My 2027 hopes', subhead('My [[yr]] hopes', 'NewYearHome.dc.html') + f'''
<div style="position:absolute;left:0;right:0;top:76px;bottom:110px;overflow-y:auto;padding:0 22px 16px;display:flex;flex-direction:column;gap:14px">
<sc-if value="[[hasWord]]" hint-placeholder-val="[[true]]"><div style="background:#fff;border-radius:24px;padding:16px 18px;display:flex;flex-direction:column;gap:4px"><span style="{BODY};font-weight:700;font-size:14px;color:{GREY}">My word</span><span style="{DISP};font-size:40px;font-weight:900;line-height:1;color:{COB}">[[word]]</span><sc-if value="[[hasWhy]]" hint-placeholder-val="[[true]]"><span style="{SERIF};font-style:italic;font-size:20px;line-height:1.25">[[ww]]</span></sc-if></div></sc-if>
<sc-if value="[[has]]" hint-placeholder-val="[[true]]"><div style="{BODY};font-size:14px;color:{GREY}">[[count]]</div><div style="background:#fff;border-radius:24px;padding:4px 16px"><sc-for list="[[list]]" as="h" hint-placeholder-count="6"><div style="display:flex;flex-direction:column;gap:2px;padding:12px 0;border-bottom:1px solid {HAIR}"><span style="display:flex;align-items:center;gap:8px;{BODY};font-weight:700;font-size:14px"><span style="width:10px;height:10px;border-radius:50%;background:[[h.c]]"></span>[[h.n]]</span><span style="{SERIF};font-style:italic;font-size:21px;line-height:1.2">[[h.h]]</span></div></sc-for></div></sc-if>
<sc-if value="[[none]]" hint-placeholder-val="[[false]]"><div style="{BODY};font-size:16px;line-height:1.4">No hopes planted yet. Plant one for any petal, any time.</div></sc-if>
<sc-if value="[[letter]]" hint-placeholder-val="[[true]]"><div style="display:flex;align-items:center;gap:12px;background:#FFF2F7;border-radius:20px;padding:14px 16px"><span aria-hidden="true" style="width:34px;height:34px;border-radius:50%;background:{PINK};flex:none"></span><span style="{BODY};font-size:15px;line-height:1.4">Your letter is sealed. It opens with your next recap.</span></div></sc-if>
</div>
<div style="position:absolute;left:24px;right:24px;bottom:30px">{btn('Edit my hopes','PlantHopes.dc.html')}</div>''', HL)

# ---------- Nudge me ----------
NL = ("renderVals(){const s=this.state||{};" + GJS + "const n=s.n||(G&&G.nudge?G.nudge:{seeds:true,wheel:true});"
      "const t=(k)=>()=>{const x=Object.assign({},n,{[k]:!n[k]});if(G)G.nudge=x;this.setState({n:x});};"
      "const sw=(on)=>on?'background:#18B26B':'background:#D9D5E2';const kn=(on)=>on?'right:3px':'left:3px';"
      "return {ts:t('seeds'),tw:t('wheel'),s1:sw(n.seeds),k1:kn(n.seeds),s2:sw(n.wheel),k2:kn(n.wheel),a1:String(!!n.seeds),a2:String(!!n.wheel)};}")
sw = lambda h, s, k, a, label, sub: f'<button type="button" role="switch" aria-checked="[[{a}]]" onClick="[[{h}]]" style="all:unset;cursor:pointer;display:flex;align-items:center;gap:12px;min-height:64px;padding:10px 14px 10px 16px"><span style="flex:1;display:flex;flex-direction:column;gap:2px"><span style="{BODY};font-weight:700;font-size:16px">{label}</span><span style="{BODY};font-size:14px;line-height:1.35;color:{GREY}">{sub}</span></span><span aria-hidden="true" style="width:46px;height:28px;border-radius:999px;position:relative;flex:none;[[{s}]]"><span style="position:absolute;top:3px;width:22px;height:22px;border-radius:50%;background:#fff;box-shadow:0 1px 2px rgba(0,0,0,.2);[[{k}]]"></span></span></button>'
outh('Nudges', 'Settings, nudge me', subhead('Nudge me', 'Settings.dc.html') + col(80, f'''<div style="{BODY};font-size:16px;line-height:1.45;padding:0 4px">A gentle reminder, never a streak. Turn them off any time.</div>
<div style="background:#fff;border-radius:22px;overflow:hidden">{sw('ts','s1','k1','a1','Plant a seed','Once a month, on the 1st')}<div style="height:1px;background:{HAIR};margin-left:16px"></div>{sw('tw','s2','k2','a2','Check in on your Wheel of Life','Every 3 months')}</div>''', 14) + f'<div style="position:absolute;left:24px;right:24px;bottom:30px">{btn("Done","Settings.dc.html")}</div>', NL)

# ---------- Download my year ----------
out('Backup', 'Settings, download my year', subhead('Download my year', 'Settings.dc.html') + col(80, f'''
<div style="display:flex;flex-direction:column;gap:8px;padding:0 4px"><div style="{DISP};font-size:24px;font-weight:900;line-height:1.1">Everything stays on this phone</div><div style="{BODY};font-size:16px;line-height:1.45">So keep a copy. Download your year now and then, in case you change phones or clear your browser.</div></div>
{btn('Download my year')}
<div style="{BODY};font-size:14px;color:{GREY};text-align:center;margin-top:-4px">Last downloaded 2 Dec · 24 seeds, 2 years</div>
{group([row('Restore from a download', '', '#', sub='Choose the file on this phone')])}''', 14))
print('review ok')
