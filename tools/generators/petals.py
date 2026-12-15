"""Onboarding v2: Make it yours (petal picker with live flower) + petal reveal.
Also builds WheelAreas, the same picker after onboarding."""
from common import *
import json, math

BYK = {c[0]: c for c in CATS}
ESS = ['love', 'family', 'friends', 'health', 'work', 'money', 'growth', 'fun']
MORE = ['makan', 'travel', 'home', 'pets', 'faith', 'move', 'hobby', 'community', 'side', 'rest']
CUSTOM_COLS = [[c, None] for c in [PINK, SKY, GRN, ORG, LIL, YEL, CORAL, COB]]


def tint(h, a=.2):
    h = h.lstrip('#'); r, g, b = [int(h[i:i+2], 16) for i in (0, 2, 4)]
    return '#%02X%02X%02X' % tuple(round(255 - (255 - v) * a) for v in (r, g, b))


def item(k):
    _, n, shp, c = BYK[k]
    return {'k': k, 'n': n, 'col': c, 'tint': tint(c)}


for cc in CUSTOM_COLS: cc[1] = tint(cc[0])
CAT = {'ess': [item(k) for k in ESS], 'more': [item(k) for k in MORE]}

mini = '<span aria-hidden="true" style="width:9px;height:9px;border-radius:50%;flex:none;background:{{ c.dot }};box-shadow:inset 0 0 0 1.5px {{ c.col }};transition:background .2s"></span>'
CHIP_BASE = f"all:unset;cursor:pointer;box-sizing:border-box;display:inline-flex;align-items:center;gap:6px;height:36px;padding:0 14px 0 12px;border-radius:999px;{BODY};font-size:15px;white-space:nowrap;transition:background .2s,color .2s,transform .2s"


def chips(lst):
    return f'''<sc-for list="{{{{ {lst} }}}}" as="c" hint-placeholder-count="8"><sc-if value="{{{{ c.view }}}}" hint-placeholder-val="{{{{ true }}}}"><button type="button" onClick="{{{{ c.tap }}}}" aria-pressed="{{{{ c.on }}}}" style="{CHIP_BASE};background:{{{{ c.bg }}}};color:{{{{ c.tx }}}};box-shadow:{{{{ c.ring }}}};font-weight:{{{{ c.fw }}}}">{mini}{{{{ c.name }}}}</button></sc-if><sc-if value="{{{{ c.edit }}}}" hint-placeholder-val="{{{{ false }}}}"><span style="{CHIP_BASE};background:#fff;box-shadow:inset 0 0 0 1px #A49DB5;cursor:text">{mini}<input type="text" value="{{{{ c.name }}}}" onChange="{{{{ c.rename }}}}" size="{{{{ c.sz }}}}" aria-label="Rename petal" style="all:unset;{BODY};font-size:15px;font-weight:700;color:{INK};min-width:3ch"></span></sc-if></sc-for>'''


ADD = f'''<sc-if value="{{{{ notAdding }}}}" hint-placeholder-val="{{{{ true }}}}"><button type="button" onClick="{{{{ startAdd }}}}" style="{CHIP_BASE};padding:0 14px;background:transparent;border:1px dashed #A49DB5;color:#5C5670;font-weight:500">+ Add your own</button></sc-if>
<sc-if value="{{{{ adding }}}}" hint-placeholder-val="{{{{ false }}}}"><span style="{CHIP_BASE};padding:0 4px 0 14px;background:#fff;box-shadow:inset 0 0 0 1.5px {INK}"><input type="text" value="{{{{ draft }}}}" onChange="{{{{ typeDraft }}}}" placeholder="e.g. Choir" aria-label="New petal name" style="all:unset;{BODY};font-size:15px;font-weight:600;width:110px;color:{INK}"><button type="button" onClick="{{{{ addOwn }}}}" style="all:unset;cursor:pointer;height:28px;padding:0 12px;border-radius:999px;background:{INK};color:#fff;{BODY};font-weight:700;font-size:14px">Add</button></span></sc-if>'''

FLOWER = f'''<svg viewBox="0 0 180 180" role="img" aria-label="{{{{ flowerLabel }}}}" style="width:128px;height:128px;overflow:visible"><sc-for list="{{{{ fl }}}}" as="p" hint-placeholder-count="8"><g style="transform:rotate({{{{ p.a }}}}deg);transform-origin:90px 90px;transition:transform .5s cubic-bezier(.2,.8,.2,1)"><g class="yb-pop" style="transform-origin:90px 90px"><path d="{{{{ p.d }}}}" fill="{COB}" opacity=".92"></path></g></g></sc-for><circle cx="90" cy="90" r="9" fill="{PINK}"></circle></svg>'''


def section(title, lst, extra='', right=''):
    return f'''<div style="display:flex;flex-direction:column;gap:10px"><div style="display:flex;align-items:baseline;justify-content:space-between"><span style="{BODY};font-weight:800;font-size:16px">{title}</span>{right}</div><div style="display:flex;flex-wrap:wrap;gap:8px">{chips(lst)}{extra}</div></div>'''


RENAME = f'<button type="button" onClick="{{{{ toggleRen }}}}" style="all:unset;cursor:pointer;{BODY};font-weight:700;font-size:15px;color:{COB};padding:4px 0">{{{{ renLabel }}}}</button>'

LOGIC = '''renderVals(){
const s=this.state||{};const CAT=%s;const CC=%s;const DEF=%s;
const sel=s.sel||DEF;const own=s.own||[];const names=s.names||{};const ren=!!s.ren;const adding=!!s.adding;const draft=s.draft||'';
const set=(o)=>this.setState(o);
const toggle=(k)=>{if(!sel.includes(k)&&sel.length>=12){set({full:true});return;}const n=sel.includes(k)?sel.filter(x=>x!==k):sel.concat([k]);set({sel:n,full:false});};
const nm=(c)=>names[c.k]!=null?names[c.k]:c.n;
const chip=(c)=>{const on=sel.includes(c.k);const name=nm(c);return {...c,name:name,on:on,view:!ren,edit:ren,
 bg:on?c.tint:'transparent',tx:on?'#17142B':'#5C5670',fw:on?'700':'500',ring:on?'inset 0 0 0 1.5px '+c.col:'inset 0 0 0 1px #DAD4E6',dot:on?c.col:'transparent',
 sz:Math.max(3,name.length),tap:()=>toggle(c.k),rename:(e)=>set({names:Object.assign({},names,{[c.k]:e.target.value})})};};
const all=CAT.ess.concat(CAT.more,own);
const picked=all.filter(c=>sel.includes(c.k));const N=Math.max(picked.length,1);
const L=76,hw=Math.max(6,Math.min(19,136/N)),b=90-9,m=90-L*.55;
const T=90-L,Lp=b-T,h=hw/2*1.1,k=.26,f=(v)=>v.toFixed(2);const sd=(sg)=>{const qx=90+sg*2*h,qy=b-.55*Lp;const B=sg>0?[90,b]:[90,T],E=sg>0?[90,T]:[90,b];let c1=[B[0]+2/3*(qx-B[0]),B[1]+2/3*(qy-B[1])],c2=[E[0]+2/3*(qx-E[0]),E[1]+2/3*(qy-E[1])];const tc=[90+sg*1.05*h,b-.98*Lp];if(sg>0)c2=[c2[0]*(1-k)+tc[0]*k,c2[1]*(1-k)+tc[1]*k];else c1=[c1[0]*(1-k)+tc[0]*k,c1[1]*(1-k)+tc[1]*k];return `C${f(c1[0])} ${f(c1[1])} ${f(c2[0])} ${f(c2[1])} ${f(E[0])} ${f(E[1])}`;};const d=`M90 ${b}`+sd(1)+sd(-1)+'Z';
const fl=picked.map((c,i)=>({d:d,c:c.col,dy:(90-L*.68).toFixed(1),a:(15+i*360/N).toFixed(1)}));
const addOwn=()=>{const t=draft.trim();if(!t){set({adding:false});return;}const k='own'+own.length;const cc=CC[own.length%%CC.length];
 if(sel.length>=12){set({adding:false,draft:'',full:true});return;}set({own:own.concat([{k:k,n:t,col:cc[0],tint:cc[1]}]),sel:sel.concat([k]),adding:false,draft:''});};
const G=(typeof YIB!=='undefined'&&YIB&&YIB.live)?YIB:null;if(G){G.petals=picked.map(c=>({k:c.k,n:nm(c),c:c.col}));}
const ok=picked.length>=6&&picked.length<=12;
return {ok:ok,notOk:!ok,countLine:picked.length+' picked.'+(picked.length<6?' Pick at least 6.':(s.full?' 12 is the most.':'')),
ess:CAT.ess.map(chip),more:CAT.more.concat(own).map(chip),fl:fl,
 flowerLabel:'Your flower has '+picked.length+' petals: '+picked.map(nm).join(', '),
 count:picked.length+(picked.length===1?' petal':' petals'),
 renLabel:ren?'Done':'Rename',toggleRen:()=>set({ren:!ren,adding:false}),
 adding:adding,notAdding:!adding,draft:draft,startAdd:()=>set({adding:true,ren:false}),typeDraft:(e)=>set({draft:e.target.value}),addOwn:addOwn};
}'''


def picker(nm, ttl, head_html, foot_html, default):
    logic = LOGIC % (json.dumps(CAT), json.dumps(CUSTOM_COLS), json.dumps(default))
    body = f'''{head_html}
<div style="position:absolute;left:20px;right:20px;top:226px;bottom:136px;overflow-y:auto;display:flex;flex-direction:column;gap:20px;padding:4px 4px 12px">
{section('Consider starting with these', 'ess', right=RENAME)}
{section('A little more you', 'more', extra=ADD)}</div>
<div style="position:absolute;left:0;right:0;bottom:128px;height:26px;background:linear-gradient(rgba(250,247,240,0),{PAPER});pointer-events:none"></div>
{foot_html}'''
    open(f'out/project/{nm}.dc.html', 'w').write(page(ttl, phone(body), logic=logic))


BACK = lambda href: f'<a href="{href}" aria-label="Back" style="width:44px;height:44px;border-radius:50%;background:rgba(255,255,255,.8);display:flex;align-items:center;justify-content:center;color:{INK}"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 6l-6 6 6 6"></path></svg></a>'
TINT = f'<div aria-hidden="true" style="position:absolute;left:0;right:0;top:0;height:330px;overflow:hidden;-webkit-mask-image:linear-gradient(#000 35%,transparent);mask-image:linear-gradient(#000 35%,transparent)">{theme_bg("spring",0,55)}</div>'

onb_head = f'''{TINT}
<div style="position:absolute;left:20px;top:20px">{BACK('Name.dc.html')}</div>
<div style="position:absolute;left:24px;right:150px;top:78px;display:flex;flex-direction:column;gap:8px"><h1 style="margin:0;{DISP};font-size:30px;line-height:1.02;font-weight:900">Make it yours.</h1><p style="margin:0;{BODY};font-size:16px;line-height:22px">Pick the petals for your Wheel of Life: the parts your life is made of.</p></div>
<div style="position:absolute;right:22px;top:70px;width:128px;height:128px">{FLOWER}</div>'''
onb_foot = f'''<div style="position:absolute;left:20px;right:20px;bottom:30px;display:flex;flex-direction:column;gap:10px"><div style="{BODY};font-size:15px;text-align:center;color:#5C5670"><b style="color:#17142B">{{{{ countLine }}}}</b> Most people pick 8. Choose 6 to 12.</div>
<sc-if value="{{{{ ok }}}}" hint-placeholder-val="{{{{ true }}}}"><a href="PetalReveal.dc.html" class="yb-btn" style="display:block;text-align:center;background:{INK};color:#fff;{BODY};font-weight:700;font-size:18px;padding:18px;border-radius:999px;text-decoration:none">Continue</a></sc-if><sc-if value="{{{{ notOk }}}}" hint-placeholder-val="{{{{ false }}}}"><span aria-disabled="true" style="display:block;text-align:center;background:#DAD4E6;color:#fff;{BODY};font-weight:700;font-size:18px;padding:18px;border-radius:999px">Continue</span></sc-if></div>'''
picker('Petals', 'Make it yours (onboarding)', onb_head, onb_foot, ESS)
_nb = BACK('Name.dc.html'); _db = BACK('DecMomentsNew.dc.html')
dec_head = onb_head.replace(f'<div style="position:absolute;left:20px;top:20px">{_nb}</div>', f'<div style="position:absolute;left:20px;right:20px;top:20px;display:flex;align-items:center;gap:12px">{_db}<span style="{BODY};font-weight:600;font-size:14px;color:#4A4560">Wrap 2026 · 3 of 4</span></div>')
picker('DecPetals', 'December, make it yours (newcomer)', dec_head, onb_foot.replace('PetalReveal.dc.html', 'WheelIntro.dc.html'), ESS)

edit_head = f'''{TINT}
<div style="position:absolute;left:20px;right:20px;top:20px;display:flex;align-items:center;justify-content:space-between">{BACK('Wheel.dc.html')}<a href="Wheel.dc.html" style="{BODY};font-weight:700;font-size:16px;color:{COB};text-decoration:none;padding:10px 4px">Done</a></div>
<div style="position:absolute;left:24px;right:150px;top:78px;display:flex;flex-direction:column;gap:8px"><h1 style="margin:0;{DISP};font-size:30px;line-height:1.02;font-weight:900">Your petals</h1><p style="margin:0;{BODY};font-size:16px;line-height:22px">Seeds you’ve planted stay put if you remove a petal.</p></div>
<div style="position:absolute;right:22px;top:70px;width:128px;height:128px">{FLOWER}</div>'''
edit_foot = f'''<div style="position:absolute;left:20px;right:20px;bottom:30px;display:flex;flex-direction:column;gap:10px"><div style="{BODY};font-size:15px;text-align:center;color:#5C5670"><b style="color:#17142B">{{{{ countLine }}}}</b> Most people pick 8. Choose 6 to 12.</div>
<sc-if value="{{{{ ok }}}}" hint-placeholder-val="{{{{ true }}}}"><a href="Wheel.dc.html" class="yb-btn" style="display:block;text-align:center;background:{INK};color:#fff;{BODY};font-weight:700;font-size:18px;padding:18px;border-radius:999px;text-decoration:none">Save petals</a></sc-if><sc-if value="{{{{ notOk }}}}" hint-placeholder-val="{{{{ false }}}}"><span aria-disabled="true" style="display:block;text-align:center;background:#DAD4E6;color:#fff;{BODY};font-weight:700;font-size:18px;padding:18px;border-radius:999px">Save petals</span></sc-if></div>'''
picker('WheelAreas', 'Edit petals (after onboarding)', edit_head, edit_foot, ESS + ['makan'])

# ---------- Reveal: petals gather into her flower ----------
REV = [BYK[k] for k in ESS + ['makan']]
N = len(REV)
L, hw = 104, max(12, min(30, 260 / N))
d = f'M130 130 C {130-hw:.1f} {130-L*.45:.1f}, {130-hw*.8:.1f} {130-L}, 130 {130-L-8} C {130+hw*.8:.1f} {130-L}, {130+hw:.1f} {130-L*.45:.1f}, 130 130z'
SAMPLE_REV = [{'k': k, 'n': n, 'c': c} for k, n, s_, c in REV]
REV_LOGIC = '''renderVals(){const G=(typeof YIB!=='undefined'&&YIB&&YIB.live)?YIB:null;const R=(G&&G.petals&&G.petals.length)?G.petals:%s;const N=R.length;const L=104,hw=Math.max(12,Math.min(30,260/N));
const d='M130 130 C '+(130-hw).toFixed(1)+' '+(130-L*.45).toFixed(1)+', '+(130-hw*.8).toFixed(1)+' '+(130-L)+', 130 '+(130-L-8)+' C '+(130+hw*.8).toFixed(1)+' '+(130-L)+', '+(130+hw).toFixed(1)+' '+(130-L*.45).toFixed(1)+', 130 130z';
return {pet:R.map((r,i)=>({d:d,c:r.c,n:r.n,st:'--a:'+(i*360/N).toFixed(1)+'deg;animation-delay:'+(.25+i*.11).toFixed(2)+'s;mix-blend-mode:multiply'})),labels:R,flabel:'Your flower: '+R.map(r=>r.n).join(', ')};}''' % json.dumps(SAMPLE_REV)
pet = '<sc-for list="{{ pet }}" as="p" hint-placeholder-count="9"><path d="{{ p.d }}" fill="{{ p.c }}" opacity=".93" class="yb-gather" style="{{ p.st }}"><title>{{ p.n }}</title></path></sc-for>'
labels = f'<sc-for list="{{{{ labels }}}}" as="l" hint-placeholder-count="9"><span class="yb-rise3" style="display:inline-flex;align-items:center;gap:6px;{BODY};font-weight:600;font-size:13px;padding:4px 10px 4px 6px;border-radius:999px;background:rgba(255,255,255,.75)"><span style="width:10px;height:10px;border-radius:50%;background:{{{{ l.c }}}}"></span>{{{{ l.n }}}}</span></sc-for>'
style = '''<style>
@keyframes ybGather{0%{opacity:0;transform:rotate(calc(var(--a) - 140deg)) translateY(-120px) scale(.15)}60%{opacity:1}100%{opacity:.93;transform:rotate(var(--a)) translateY(0) scale(1)}}
.yb-gather{transform-origin:130px 130px;transform:rotate(var(--a));animation:ybGather 1.2s cubic-bezier(.2,.8,.2,1) both}
@keyframes ybCore{0%{transform:scale(0)}70%{transform:scale(1.2)}100%{transform:scale(1)}}
.yb-core{transform-origin:130px 130px;animation:ybCore .6s cubic-bezier(.3,1.4,.5,1) both;animation-delay:1.45s}
@media (prefers-reduced-motion:reduce){.yb-gather,.yb-core{animation:none}}
</style>'''
flower = f'<svg viewBox="0 0 260 260" role="img" aria-label="{{ flabel }}" style="width:250px;height:250px;overflow:visible">{pet}<circle class="yb-core" cx="130" cy="130" r="18" fill="{YEL}" stroke="#fff" stroke-width="4"></circle></svg>'
rev = f'''{style}{theme_bg('spring', 1, 55)}{petals(PETALS['spring'], 7, 9)}
<div style="position:absolute;left:24px;right:24px;top:28px">{wordmark()}</div>
<div style="position:absolute;left:50%;top:84px;width:320px;height:320px;margin-left:-160px;border-radius:50%;background:rgba(255,255,255,.18);border:1.5px solid rgba(255,255,255,.85);box-shadow:inset 0 0 40px rgba(255,255,255,.55);backdrop-filter:blur(6px);display:flex;align-items:center;justify-content:center">{flower}</div>
<div style="position:absolute;left:16px;right:16px;bottom:16px;border-radius:32px;background:rgba(255,255,255,.62);backdrop-filter:blur(18px);border:1.5px solid rgba(255,255,255,.85);padding:24px 22px 18px;display:flex;flex-direction:column;gap:12px">
<h1 class="yb-rise" style="margin:0;{SERIF};font-size:44px;line-height:1;font-weight:400">Your year <span style="font-style:italic">starts here.</span></h1>
<p class="yb-rise2" style="margin:0;{BODY};font-size:17px;line-height:24px">These are your petals. Plant a hope for the year in each, or skip for now.</p>
<div style="display:flex;flex-wrap:wrap;gap:6px">{labels}</div>
<a href="PlantHopes.dc.html" class="yb-btn" style="margin-top:4px;text-align:center;background:{INK};color:#fff;{BODY};font-weight:700;font-size:18px;padding:18px;border-radius:999px;text-decoration:none">Plant my hopes</a>
<div style="display:flex;justify-content:center;gap:18px"><a href="HomeEmpty.dc.html" style="{BODY};font-weight:600;font-size:16px;color:{INK};padding:8px;text-decoration:none">Skip for now</a><a href="Petals.dc.html" style="{BODY};font-weight:600;font-size:16px;color:{INK};padding:8px;text-decoration:none">Edit my petals</a></div></div>'''
open('out/project/PetalReveal.dc.html', 'w').write(page('Your flower (reveal)', phone(rev, '#FFF2F7'), logic=REV_LOGIC))
print('ok')
