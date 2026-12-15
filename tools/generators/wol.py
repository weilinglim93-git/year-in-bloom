"""Wheel of Life (her 14 Dec review): intro, 1-10 satisfaction scoring with a joined shape,
reflection, Wheel tab with last shape and Check in, petal sheet. Holes are written [[x]]."""
import json
import app
from app import *
import ydata
from ydata import JS, PETS, FEEL, SCORES, LAST, WHY, flower
from plant import H27

H = lambda s: s.replace('[[', '{{ ').replace(']]', ' }}')
def outh(name, title, inner, logic=EMPTY, bg=PAPER):
    out(name, title, H(inner), logic, bg)

INFO = '<a href="WheelIntro.dc.html" aria-label="What&#39;s a Wheel of Life?" style="display:inline-flex;vertical-align:middle;align-items:center;justify-content:center;width:26px;height:26px;border-radius:50%;box-shadow:inset 0 0 0 2px #17142B;color:#17142B;text-decoration:none;font-family:\'Instrument Serif\',serif;font-style:italic;font-size:19px;line-height:1;margin-left:8px">i</a>'
SAFE = "A low score isn’t a report card. Lots of things shape a year."

# ---------- What's a Wheel of Life? (intro before the first score, and the (i)) ----------
INTRO_LOGIC = 'renderVals(){' + JS + PETS + 'const sc=%s;return {petals:PET(A,sc,-1,false),poly:POLY(A,sc)};}' % json.dumps(SCORES)
para = lambda h, t: f'<div style="display:flex;flex-direction:column;gap:4px"><div style="{BODY};font-weight:800;font-size:17px">{h}</div><div style="{BODY};font-size:16px;line-height:1.45">{t}</div></div>'
outh('WheelIntro', 'What’s a Wheel of Life?', f'''{subhead('', 'Wheel.dc.html', close=True).replace('aria-label="Close"', 'aria-label="Close" data-back="1"')}
<div style="position:absolute;left:0;right:0;top:70px;bottom:120px;overflow-y:auto;padding:0 26px 20px;display:flex;flex-direction:column;gap:18px">
<h1 style="margin:0;{DISP};font-size:30px;line-height:1.05;font-weight:900">What’s a Wheel<br>of Life?</h1>
<div style="display:flex;justify-content:center">{flower(170, label='A sample Wheel of Life')}</div>
<div style="{BODY};font-size:16px;line-height:1.45">Your life, split into petals like Love, Health and Work. Rate how satisfied you feel with each, from 1 to 10. Join the dots and you see your shape: where life feels full and where it feels thin.</div>
<div style="{BODY};font-size:16px;line-height:1.45;background:#fff;border-radius:18px;padding:12px 16px">It shows how things feel right now. A low petal can have many reasons.</div>
{para('How many petals?', 'Most people pick 8. Anywhere from 6 to 12 works. Choose the parts your life is made of.')}
{para('How often?', 'Twice a year: in your December wrap, and once in June if you like. What you do with it matters more than how often.')}
</div>
<div style="position:absolute;left:24px;right:24px;bottom:30px;display:flex;flex-direction:column;gap:2px">{btn('Score my petals', 'DecWheel.dc.html')}{textlink('Not now', 'Wheel.dc.html').replace('<a ', '<a data-back="1" ')}</div>''', INTRO_LOGIC, '#F4F6FC')

# ---------- scoring ----------
def sc_logic(mode, sample, i0=0, noseeds=False, hopes=None):
    pets = PETS.replace('const A=(G', 'const A0=(G') + ('const A=A0.map(a=>Object.assign({},a,{s:G?a.s:[]}));' if noseeds else 'const A=A0;')
    return ('renderVals(){const s=this.state||{};' + JS + pets +
            'const WHY=%s;const HP=(G&&G.hopes)?G.hopes:%s;' % (json.dumps(WHY), json.dumps(hopes or {})) +
            'const sc=s.r||(G?(G.scores||{}):%s);const i=(s.i===undefined)?(G?0:%d):s.i;const cur=A[i]||A[0];const v=sc[cur.k]||0;' % (json.dumps(sample), i0) +
            "const set=(n)=>{const r=Object.assign({},sc,{[cur.k]:n});if(G){G.scores=r;G.scoredOn=G.today||'today';}this.setState({r:r,i:i});};"
            "const why=s.w||(G?(G.why||{}):{});const wl=why[cur.k]||[];"
            "const tw=(x)=>{const l=wl.includes(x)?wl.filter(y=>y!==x):wl.concat(x);const w=Object.assign({},why,{[cur.k]:l});if(G)G.why=w;this.setState({w:w});};"
            "const done=A.filter(a=>sc[a.k]).length;"
            "return {name:cur.n,col:cur.c,pos:(i+1)+' of '+A.length,"
            "nums:[1,2,3,4,5,6,7,8,9,10].map(n=>({n:n,pick:()=>set(n),st:n===v?'background:'+cur.c+';color:#17142B;font-weight:800;box-shadow:inset 0 0 0 2px #17142B':'background:#fff;color:#17142B;font-weight:600;box-shadow:inset 0 0 0 1px #DAD4E6'})),"
            "has:!!v,none:!v,num:v?String(v):'',wx:v?WXN(v):'',"
            "seeds:cur.s.slice(0,3).map(t=>({t:t})),more:cur.s.length>3?('+'+(cur.s.length-3)+' more'):'',noSeeds:cur.s.length===0,hasSeeds:cur.s.length>0,"
            "low:v>0&&v<=4,whys:WHY.map(x=>({n:x,t:()=>tw(x),st:wl.includes(x)?'background:#17142B;color:#fff':'background:#fff;color:#17142B;box-shadow:inset 0 0 0 1px #DAD4E6'})),"
            "hope:HP[cur.k]||'',hasHope:!!HP[cur.k],"
            "petals:PET(A,sc,i,false),poly:POLY(A,sc),"
            "allDone:done===A.length,notAll:done<A.length,left:done+' of '+A.length+' scored',"
            "last:i===A.length-1,notLast:i<A.length-1,"
            "prev:()=>this.setState({i:(i+A.length-1)%A.length}),next:()=>this.setState({i:Math.min(A.length-1,i+1)})};}")

def sc_body(mode):
    hope = ('<sc-if value="[[hasHope]]" hint-placeholder-val="[[true]]"><div style="background:#FFF4FA;border-radius:16px;padding:10px 14px;display:flex;flex-direction:column;gap:2px">'
            f'<span style="{BODY};font-weight:700;font-size:13px">You hoped to</span><span style="{SERIF};font-style:italic;font-size:20px;line-height:1.2">[[hope]]</span></div></sc-if>') if mode == 'hopes' else ''
    ytype = ('' if mode == 'year' else
             f'<sc-if value="[[notAll]]" hint-placeholder-val="[[true]]"><div style="{BODY};font-size:14px;color:{GREY};text-align:center">Score every petal to unlock your year type</div></sc-if>'
             f'<sc-if value="[[allDone]]" hint-placeholder-val="[[false]]"><a href="Questions.dc.html" style="align-self:center;{BODY};font-weight:700;font-size:15px;color:{COB};text-decoration:none">Bonus: your year type</a></sc-if>')
    return f'''<div style="position:absolute;left:0;right:0;top:206px;bottom:104px;overflow-y:auto;padding:0 20px 16px;display:flex;flex-direction:column;gap:12px">
<div style="display:flex;justify-content:center">{flower(196)}</div>
<div style="background:#fff;border-radius:28px;padding:16px;display:flex;flex-direction:column;gap:12px">
<div style="display:flex;align-items:center;gap:10px"><button type="button" onClick="[[prev]]" aria-label="Previous petal" style="all:unset;cursor:pointer;width:44px;height:44px;border-radius:50%;background:#F3F0F8;display:flex;align-items:center;justify-content:center;flex:none">{chev('M15 6l-6 6 6 6',18,2.4)}</button><div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:2px"><span style="display:flex;align-items:center;gap:8px"><span style="width:12px;height:12px;border-radius:50%;background:[[col]]"></span><span style="{DISP};font-size:22px;font-weight:900;line-height:1.1">[[name]]</span></span><span style="{BODY};font-size:13px;color:{GREY}">[[pos]]</span></div><button type="button" onClick="[[next]]" aria-label="Next petal" style="all:unset;cursor:pointer;width:44px;height:44px;border-radius:50%;background:#F3F0F8;display:flex;align-items:center;justify-content:center;flex:none">{chev(RIGHT,18,2.4)}</button></div>
{hope}
<div style="{BODY};font-weight:700;font-size:17px;line-height:1.3;text-align:center">How satisfied do you feel with this part of life right now?</div>
<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:8px"><sc-for list="[[nums]]" as="b" hint-placeholder-count="10"><button type="button" onClick="[[b.pick]]" style="all:unset;cursor:pointer;height:46px;border-radius:14px;display:flex;align-items:center;justify-content:center;{BODY};font-size:19px;[[b.st]]">[[b.n]]</button></sc-for></div>
<div style="display:flex;justify-content:space-between;{BODY};font-weight:600;font-size:14px;color:{GREY}"><span>1 = not at all</span><span>10 = fully</span></div>
<sc-if value="[[has]]" hint-placeholder-val="[[true]]"><div style="display:flex;align-items:baseline;justify-content:center;gap:10px"><span style="{DISP};font-size:40px;font-weight:900;line-height:1">[[num]]</span><span style="{BODY};font-weight:700;font-size:14px;background:#F3F0F8;border-radius:999px;padding:4px 10px">[[wx]]</span></div></sc-if>
<sc-if value="[[low]]" hint-placeholder-val="[[false]]"><div style="display:flex;flex-direction:column;gap:8px;border-top:1px solid {HAIR};padding-top:12px"><div style="{BODY};font-weight:700;font-size:15px">What’s behind this? <span style="font-weight:500;color:{GREY}">· optional</span></div><div style="display:flex;flex-wrap:wrap;gap:6px"><sc-for list="[[whys]]" as="w" hint-placeholder-count="6"><button type="button" onClick="[[w.t]]" style="all:unset;cursor:pointer;height:38px;padding:0 14px;border-radius:999px;{BODY};font-weight:600;font-size:15px;display:inline-flex;align-items:center;[[w.st]]">[[w.n]]</button></sc-for></div></div></sc-if>
<div style="display:flex;flex-direction:column;gap:6px;border-top:1px solid {HAIR};padding-top:12px"><div style="{BODY};font-weight:700;font-size:14px;color:{GREY}">Your seeds here, as a reminder</div>
<sc-if value="[[hasSeeds]]" hint-placeholder-val="[[true]]"><div style="display:flex;flex-wrap:wrap;gap:6px"><sc-for list="[[seeds]]" as="m" hint-placeholder-count="3"><span style="background:#F6F4FA;border-radius:999px;padding:6px 12px;{SERIF};font-style:italic;font-size:17px;line-height:1.2">[[m.t]]</span></sc-for><span style="{BODY};font-weight:700;font-size:14px;color:{GREY};padding:6px 4px">[[more]]</span></div></sc-if>
<sc-if value="[[noSeeds]]" hint-placeholder-val="[[false]]"><div style="{BODY};font-size:15px;color:{GREY}">No seeds here yet. Go with your gut.</div></sc-if></div>
</div>{ytype}</div>
<div style="position:absolute;left:24px;right:24px;bottom:30px"><sc-if value="[[notLast]]" hint-placeholder-val="[[true]]"><button type="button" onClick="[[next]]" class="yb-btn" style="all:unset;box-sizing:border-box;cursor:pointer;display:block;width:100%;text-align:center;background:{INK};color:#fff;{BODY};font-weight:700;font-size:18px;padding:18px;border-radius:999px">Next petal</button></sc-if><sc-if value="[[last]]" hint-placeholder-val="[[false]]">{btn('See my shape', 'WheelReflect.dc.html')}</sc-if></div>'''

def wrap_head(n, title, sub, nxt, back):
    return step(n, title, sub, '', nxt, back).replace(' of 4</span>', ' of 4</span>')

TITLE = 'Your Wheel<br>of Life' + INFO
outh('DecWheel', 'December, your Wheel of Life', step(3, TITLE, SAFE, sc_body('wrap'), 'WheelReflect.dc.html', 'DecMoments.dc.html'), sc_logic('wrap', {'love': 7, 'family': 9}, 2), '#F4F6FC')
outh('DecWheelNew', 'December, your Wheel of Life (newcomer)', step(3, TITLE, SAFE, sc_body('wrap'), 'WheelReflect.dc.html', 'DecPetals.dc.html'), sc_logic('wrap', {}, 0, noseeds=True), '#F4F6FC')
outh('DecWheelHopes', 'December 2027: score each petal, with its hope', step(3, TITLE, SAFE, sc_body('hopes'), 'WheelReflect.dc.html', 'DecMoments.dc.html').replace('Wrap 2026', 'Wrap 2027'), sc_logic('hopes', {'love': 8, 'family': 9, 'friends': 7}, 3, hopes=H27), '#F4F6FC')
outh('WheelCheckIn', 'Wheel of Life, check in', f'''<div style="position:absolute;left:0;right:0;top:0;height:300px;overflow:hidden;-webkit-mask-image:linear-gradient(#000 40%,transparent);mask-image:linear-gradient(#000 40%,transparent)">{theme_bg('spring',0,50)}</div>
{subhead(f'<span style="{BODY};font-weight:600;font-size:14px;color:{GREY}">Check in</span>', 'Wheel.dc.html')}
{big(TITLE, SAFE, 82)}''' + sc_body('year'), sc_logic('year', {'love': 7, 'family': 8, 'friends': 8, 'health': 5}, 4), '#F4F6FC')

# ---------- after scoring: the shape is the starting point ----------
REF_LOGIC = ('renderVals(){const s=this.state||{};' + JS + PETS +
             'const sc=G?(G.scores||{}):%s;' % json.dumps(SCORES) +
             "const lift=s.l!==undefined?s.l:(G?(G.lift||''):'health');const planted=s.p!==undefined?s.p:(G?!!G.liftPlanted:false);"
             "const sco=A.filter(a=>sc[a.k]);const hi=sco.slice().sort((a,b)=>sc[b.k]-sc[a.k])[0];const lo=sco.slice().sort((a,b)=>sc[a.k]-sc[b.k])[0];"
             "const L=A.find(a=>a.k===lift);"
             "const step=s.st!==undefined?s.st:(G?(G.step||''):'Swim once a week, even a short one');"
             "return {petals:PET(A,sc,-1,false),poly:POLY(A,sc),"
             "fullest:hi?hi.n:'',lowest:lo?lo.n:'',hasHL:!!hi&&sco.length>1&&sc[hi.k]!==sc[lo.k],even:!!hi&&sco.length>1&&sc[hi.k]===sc[lo.k],"
             "notice:s.n!==undefined?s.n:(G?(G.notice||''):''),typeNotice:(e)=>{if(G)G.notice=e.target.value;this.setState({n:e.target.value});},"
             "chips:A.map(a=>({n:a.n,pick:()=>{const v=lift===a.k?'':a.k;if(G){G.lift=v;G.liftPlanted=false;}this.setState({l:v,p:false});},"
             "st:lift===a.k?'background:'+a.c+'33;color:#17142B;font-weight:700;box-shadow:inset 0 0 0 1.5px '+a.c:'background:transparent;color:#5C5670;font-weight:500;box-shadow:inset 0 0 0 1px #DAD4E6',"
             "dot:lift===a.k?'background:'+a.c:'box-shadow:inset 0 0 0 1.5px '+a.c})),"
             "hasLift:!!L,liftName:L?L.n:'',step:step,typeStep:(e)=>{if(G)G.step=e.target.value;this.setState({st:e.target.value});},"
             "notPlanted:!!L&&!planted,planted:!!L&&planted,"
             "plant:()=>{if(G&&L){G.hopes=Object.assign({},G.hopes||{},{[L.k]:step||(G.hopes||{})[L.k]||''});G.liftPlanted=true;}this.setState({p:true});}};}")
TA = f'all:unset;box-sizing:border-box;width:100%;border-radius:16px;background:#fff;padding:12px 16px;{BODY};font-size:16px;line-height:1.4;color:{INK};box-shadow:inset 0 0 0 1px #E6E1EF;resize:none'
REF = f'''<div style="position:absolute;left:0;right:0;top:206px;bottom:104px;overflow-y:auto;padding:0 22px 18px;display:flex;flex-direction:column;gap:14px">
<div style="display:flex;justify-content:center">{flower(190)}</div>
<sc-if value="[[hasHL]]" hint-placeholder-val="[[true]]"><div style="display:flex;justify-content:center;gap:8px;flex-wrap:wrap;{BODY};font-size:14px"><span style="background:#fff;border-radius:999px;padding:6px 12px">Fullest: <b>[[fullest]]</b></span><span style="background:#fff;border-radius:999px;padding:6px 12px">Thinnest: <b>[[lowest]]</b></span></div></sc-if><sc-if value="[[even]]" hint-placeholder-val="[[false]]"><div style="display:flex;justify-content:center;{BODY};font-size:14px"><span style="background:#fff;border-radius:999px;padding:6px 12px">Every petal is at the same level right now.</span></div></sc-if>
<label style="display:flex;flex-direction:column;gap:8px"><span style="{BODY};font-weight:700;font-size:17px">What do you notice? <span style="font-weight:500;color:{GREY}">· optional</span></span><textarea rows="3" value="[[notice]]" onChange="[[typeNotice]]" placeholder="A line is enough" style="{TA};min-height:84px"></textarea></label>
<div style="display:flex;flex-direction:column;gap:8px"><span style="{BODY};font-weight:700;font-size:17px">Which petal would you most like to lift? <span style="font-weight:500;color:{GREY}">· optional</span></span><div style="display:flex;flex-wrap:wrap;gap:6px"><sc-for list="[[chips]]" as="c" hint-placeholder-count="9"><button type="button" onClick="[[c.pick]]" style="all:unset;cursor:pointer;display:inline-flex;align-items:center;gap:6px;height:38px;padding:0 14px 0 12px;border-radius:999px;{BODY};font-size:15px;white-space:nowrap;[[c.st]]"><span aria-hidden="true" style="width:9px;height:9px;border-radius:50%;flex:none;[[c.dot]]"></span>[[c.n]]</button></sc-for></div></div>
<sc-if value="[[hasLift]]" hint-placeholder-val="[[true]]"><div style="display:flex;flex-direction:column;gap:10px"><label style="display:flex;flex-direction:column;gap:8px"><span style="{BODY};font-weight:700;font-size:17px">What’s one small step for it? <span style="font-weight:500;color:{GREY}">· optional</span></span><textarea rows="2" value="[[step]]" onChange="[[typeStep]]" placeholder="Something you could do this month" style="{TA};min-height:64px"></textarea></label>
<sc-if value="[[notPlanted]]" hint-placeholder-val="[[true]]"><button type="button" onClick="[[plant]]" style="all:unset;cursor:pointer;align-self:flex-start;display:inline-flex;align-items:center;gap:8px;height:46px;padding:0 18px;border-radius:999px;background:#fff;box-shadow:inset 0 0 0 2px {INK};{BODY};font-weight:700;font-size:16px">{chev(PLUS,18,2.4)}Plant a hope for this petal</button></sc-if>
<sc-if value="[[planted]]" hint-placeholder-val="[[false]]"><div style="background:#EAF8EF;border-radius:16px;padding:12px 14px;{BODY};font-size:15px;line-height:1.4">Hope planted for <b>[[liftName]]</b>. You’ll find it with your hopes for 2027.</div></sc-if></div></sc-if>
</div>
<div style="position:absolute;left:24px;right:24px;bottom:30px">{btn('Next', 'DecPrompts.dc.html')}</div>'''
outh('WheelReflect', 'Your shape: what do you notice?', step(3, 'Your shape', 'Your shape is a starting point. What do you notice?', REF, 'DecPrompts.dc.html', 'DecWheel.dc.html'), REF_LOGIC, '#F4F6FC')

# ---------- Wheel tab ----------
hdr = f'''<div style="position:absolute;left:24px;right:20px;top:20px;display:flex;align-items:center;gap:6px"><h1 style="margin:0;{DISP};font-size:22px;font-weight:900;white-space:nowrap">Wheel of Life</h1>{INFO}<span style="margin-left:auto"></span><a href="WheelAreas.dc.html" style="{BODY};font-weight:600;font-size:15px;color:{COB};text-decoration:none;margin-right:6px;white-space:nowrap">Edit petals</a>{avatar()}</div>'''
TAB_LOGIC = lambda sample, ghost_default: ('renderVals(){' + JS + PETS +
    'const sc=G?(G.scores||{}):%s;const any=A.some(a=>sc[a.k]);' % json.dumps(sample) +
    "return {petals:PET(A,sc,-1,true),poly:POLY(A,sc),any:any,none:!any,when:G?(G.scoredOn?'Last check-in: '+G.scoredOn:''):'Last check-in: 14 Dec',"
    "legend:A.map(a=>({n:a.n,v:sc[a.k]?String(sc[a.k]):'',dot:'background:'+a.c,pick:()=>{if(G)G.sel=a.k;}}))};}")
TABBODY = f'''<div style="position:absolute;left:0;right:0;top:66px;bottom:96px;overflow-y:auto;padding:0 22px 16px;display:flex;flex-direction:column;gap:12px;align-items:stretch">
<sc-if value="[[any]]" hint-placeholder-val="[[true]]"><div style="{BODY};font-size:15px;color:{GREY}">[[when]]</div></sc-if>
<sc-if value="[[none]]" hint-placeholder-val="[[false]]"><div style="{BODY};font-size:16px;line-height:1.4">No check-in yet. Score your petals any time to see your shape.</div></sc-if>
<div style="display:flex;justify-content:center">{flower(250, extra='')}</div>
{btn('Check in', 'WheelIntro.dc.html')}
<div style="{BODY};font-weight:700;font-size:15px;margin-top:4px">Tap a petal to see its seeds</div>
<div style="display:flex;flex-wrap:wrap;gap:6px"><sc-for list="[[legend]]" as="l" hint-placeholder-count="9"><a href="WheelPetal.dc.html" onClick="[[l.pick]]" style="display:inline-flex;align-items:center;gap:6px;height:38px;padding:0 12px;border-radius:999px;background:#fff;box-shadow:inset 0 0 0 1px #E6E1EF;text-decoration:none;color:{INK};{BODY};font-weight:600;font-size:15px"><span style="width:9px;height:9px;border-radius:50%;[[l.dot]]"></span>[[l.n]]<b style="margin-left:2px">[[l.v]]</b></a></sc-for></div>
</div>'''
outh('Wheel', 'Wheel of Life, last check-in', hdr + TABBODY + tab('Wheel'), TAB_LOGIC(SCORES, True))
outh('WheelEmpty', 'Wheel of Life, no check-in yet', hdr + TABBODY + tab('Wheel'), TAB_LOGIC({}, True))

# ---------- a petal's seeds ----------
PET_LOGIC = ('renderVals(){' + JS + PETS + 'const sc=G?(G.scores||{}):%s;' % json.dumps(SCORES) +
             "const k=G&&G.sel?G.sel:'makan';const a=A.find(x=>x.k===k)||A[0];const v=sc[a.k];"
             "const D=%s;" % json.dumps({'Penang food trip': '12 Oct', 'Char kway teow, again': '13 Oct', 'First time making laksa': '8 Mar', 'Omakase for Mum': '2 May'}) +
             "return {name:a.n,col:a.c,score:v?(v+' · '+WXN(v)):'',hasScore:!!v,seeds:a.s.map(t=>({t:t,d:D[t]||''})),has:a.s.length>0,none:a.s.length===0,plant:'Plant a '+a.n+' seed'};}")
SHEET = f'''<div style="position:absolute;inset:0;background:rgba(23,20,43,.35)"></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:470px;background:{PAPER};border-radius:30px 30px 0 0;padding:22px 22px 30px;box-sizing:border-box;display:flex;flex-direction:column;gap:12px">
<div style="display:flex;align-items:center;gap:12px"><span style="width:16px;height:16px;border-radius:50%;background:[[col]]"></span><div style="display:flex;flex-direction:column"><span style="{DISP};font-size:24px;font-weight:900">[[name]]</span><sc-if value="[[hasScore]]" hint-placeholder-val="[[true]]"><span style="{BODY};font-size:14px;color:{GREY}">Last check-in: [[score]]</span></sc-if></div><a href="Wheel.dc.html" aria-label="Close" data-back="1" style="margin-left:auto;width:44px;height:44px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;color:{INK}">{chev(CLOSE,18)}</a></div>
<div style="flex:1;overflow-y:auto;display:flex;flex-direction:column"><sc-if value="[[has]]" hint-placeholder-val="[[true]]"><sc-for list="[[seeds]]" as="m" hint-placeholder-count="3"><a href="SeedEdit.dc.html" style="display:flex;align-items:center;gap:12px;padding:10px 0;border-bottom:1px solid {HAIR};text-decoration:none;color:{INK}"><span style="flex:1;{SERIF};font-style:italic;font-size:21px;line-height:1.15">[[m.t]]</span><span style="{BODY};font-weight:600;font-size:14px">[[m.d]]</span></a></sc-for></sc-if>
<sc-if value="[[none]]" hint-placeholder-val="[[false]]"><div style="{BODY};font-size:16px;line-height:1.4;color:{GREY};padding:10px 0">No seeds in this petal yet.</div></sc-if></div>
{btn('[[plant]]', 'CaptureA.dc.html')}</div>'''
outh('WheelPetal', 'Wheel of Life, a petal’s seeds', hdr + f'<div style="position:absolute;left:0;right:0;top:70px;display:flex;justify-content:center">{flower(250)}</div>' + SHEET, PET_LOGIC.replace("return {name:a.n,", "return {petals:PET(A,sc,A.indexOf(a),true),poly:POLY(A,sc),name:a.n,"))
print('wol ok')
