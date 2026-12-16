#!/usr/bin/env python3
"""Prompt 2, calmer scoring (idempotent, marker /*yb-calm*/).

Scoring boards (WheelCheckIn, DecWheel, DecWheelNew):
- header says "Score your petals" with "3 of 8" under it; the count beside the name goes
- the Wheel of Life (i) and "Take it slow" open as sheets over the score (no page change)
- "Take it slow" is offered once, before the first petal; after that it is a small icon
- score by tapping or sliding along the arch of numbers; the petal stretches to its new length
- each empty petal gets its own line and a starter question (copy bank)
Your shape and other flowers (WheelReflect, RecapA, Wheel, WheelEmpty, WheelFirstLook):
- name every petal that ties for most full / most room to grow
WheelReflect: three tappable starters under "What do you notice?"
Run after notebox/markpass, before readpass and noscrollbar.
"""
import re, sys, os

D = sys.argv[1] if len(sys.argv) > 1 else '/root/stage2/project'
MARK = '/*yb-calm*/'
SCORE = ['WheelCheckIn', 'DecWheel', 'DecWheelNew']
TIES = ['WheelReflect', 'RecapA', 'Wheel', 'WheelEmpty', 'WheelFirstLook']

EMP = {
 'love': ('Nothing pressed in here yet.', 'When did you feel most cared for?'),
 'family': ('There’s a seat saved here.', 'Which meal or car ride do you remember?'),
 'friends': ('Quiet in this corner.', 'Who made you laugh till it hurt?'),
 'health': ('Your body has a story too.', 'When did you last feel strong, or rested?'),
 'work': ('No desk drama here yet.', 'What did you finish that you nearly gave up on?'),
 'money': ('No judgement in this petal.', 'What was worth every cent?'),
 'growth': ('Still growing under the soil.', 'What can you do now that you couldn’t before?'),
 'fun': ('This petal is bored.', 'When did you lose track of time?'),
 'makan': ('Still hungry.', 'Which meal do you still think about?'),
 'travel': ('Bags packed, no stories yet.', 'Where would you go back to tomorrow?'),
 'pets': ('No paw prints yet.', 'What silly thing did they do?'),
 'faith': ('A quiet petal. That’s okay.', 'When did you feel at peace?'),
 'home': ('The kettle’s on, no stories yet.', 'When did home feel most like yours?'),
 'rest': ('Nothing to do here. Nice.', 'When did you last wake up without an alarm?'),
 'hobby': ('A blank page, for now.', 'What did you make or try for the first time?'),
 'move': ('Shoes by the door.', 'Which walk, run or class felt good?'),
 'community': ('Room for more people here.', 'When did you feel part of something bigger?'),
 'side': ('Still an idea in a drawer.', 'What did you build or start, even a little?'),
}

WIND = ('<svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true" fill="none" stroke="currentColor" '
        'stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9h11a3 3 0 1 0-3-3"></path>'
        '<path d="M3 13h15a3 3 0 1 1-3 3"></path><path d="M3 17h6"></path></svg>')

WIND_SM = WIND.replace('width="17" height="17"', 'width="14" height="14" style="vertical-align:-2px"')

SHEET_BG = ('<div style="position:absolute;inset:0;z-index:45"><button type="button" aria-label="Close" onClick="{{ closeSheets }}" '
            'style="all:unset;position:absolute;inset:0;background:rgba(23,20,43,.28);cursor:pointer"></button>')
SHEET = ('<div role="dialog" aria-label="{a}" data-yb-sheet="{k}" style="position:absolute;left:0;right:0;bottom:0;background:#FAF7F0;'
         'border-radius:28px 28px 0 0;padding:22px 24px 32px;display:flex;flex-direction:column;gap:16px;animation:yb-sheet .28s ease-out">'
         '<span aria-hidden="true" style="align-self:center;width:40px;height:4px;border-radius:2px;background:rgba(23,20,43,.15)"></span>')
H = "font-family:'Archivo',sans-serif;font-stretch:125%;font-weight:900;letter-spacing:-.02em;font-size:24px;line-height:1.15"
P = "font-family:'Archivo',sans-serif;font-size:16px;line-height:1.45;color:#3C3752"
BTN = ("all:unset;cursor:pointer;display:block;box-sizing:border-box;width:100%;text-align:center;font-family:'Archivo',sans-serif;"
       "font-weight:700;font-size:17px;padding:18px;border-radius:999px;")
OPT = ("all:unset;cursor:pointer;box-sizing:border-box;width:100%;display:flex;flex-direction:column;gap:4px;padding:16px 18px;"
       "border-radius:20px;background:#fff;")

INFO = (SHEET_BG + SHEET.format(a='What’s a Wheel of Life?', k='info') +
 f'<span style="{H}">What’s a Wheel of Life?</span>'
 f'<span style="{P}">A popular coaching exercise. Each petal is one part of your life. You score how satisfied you feel with it, from 1 (not at all) to 10 (fully).</span>'
 f'<span style="{P}">There are no right answers. Your score is just yours, and the petal grows to match it.</span>'
 f'<span style="{P}">You score in your December wrap. In June you get one optional check-in, which you can skip.</span>'
 f'<button type="button" onClick="{{{{ closeSheets }}}}" style="{BTN}background:#17142B;color:#FAF7F0">Back to {{{{ name }}}}</button>'
 '</div></div>')

SLOW = (SHEET_BG + SHEET.format(a='Take it slow', k='slow') +
 f'<div style="display:flex;flex-direction:column;gap:6px"><span style="{H}">{{{{ slowTitle }}}}</span>'
 f'<span style="{P}">{{{{ slowSub }}}}</span></div>'
 f'<button type="button" data-yb-pace="slow" onClick="{{{{ pickSlow }}}}" style="{OPT}box-shadow:{{{{ slowRing }}}}">'
 "<span style=\"font-family:'Archivo',sans-serif;font-weight:800;font-size:17px;color:#17142B\">Take it slow</span>"
 "<span style=\"font-family:'Archivo',sans-serif;font-size:15px;line-height:1.4;color:#4A4560\">A short breathing pause, soft music if you tap it, and a calm line on each petal.</span></button>"
 f'<button type="button" data-yb-pace="quick" onClick="{{{{ pickQuick }}}}" style="{OPT}box-shadow:{{{{ quickRing }}}}">'
 "<span style=\"font-family:'Archivo',sans-serif;font-weight:800;font-size:17px;color:#17142B\">Keep it quick</span>"
 "<span style=\"font-family:'Archivo',sans-serif;font-size:15px;line-height:1.4;color:#4A4560\">One petal at a time. Tap a number and move on.</span></button>"
 "<span style=\"font-family:'Archivo',sans-serif;font-size:14px;color:#4A4560;text-align:center\">You can change this any time with the " + WIND_SM + " button.</span>"
 '</div></div>')

STARTERS = ['I spend most of my time on', 'I was surprised by', 'I miss']

JS_SCORE = r"""const EMP=__EMP__;const LF=LEN(10);const PETS=(A,sc,sel)=>PET(A,sc,sel,false).map((p,j)=>{const a=A[j];const v=sc[a.k];const L=v?LEN(v):40;return Object.assign({},p,{d:soft(100,100-LF-5,Math.min(13,6+L*.09)),sty:'transform-origin:100px 100px;transform:rotate('+(j*360/A.length).toFixed(2)+'deg) scaleY('+((L+5)/(LF+5)).toFixed(3)+');transition:transform .45s cubic-bezier(.34,1.56,.64,1)'});});"""

def esc_js(t):
    return t.replace('\\', '\\\\').replace("'", "\\'")

def score_board(s, name):
    if MARK in s:
        return s, False
    # 1 header: Score your petals + n of N
    s, n = re.subn(r"<span style=\"font-family:'Archivo',sans-serif;font-weight:700;font-size:16px\"><span style=\"[^\"]*\">(Check in|Wrap 20\d\d · 3 of 4)</span></span>",
        "<span style=\"display:flex;flex-direction:column;align-items:center;gap:1px;text-align:center\"><span data-yb-title style=\"font-family:'Archivo',sans-serif;font-weight:700;font-size:16px;color:#17142B\">Score your petals</span><span style=\"font-family:'Archivo',sans-serif;font-weight:600;font-size:13px;color:#4A4560\">{{ pos }}</span></span>", s)
    assert n == 1, (name, 'header')
    s, n = re.subn(r"<span style=\"flex:none;font-family:'Archivo',sans-serif;font-weight:600;font-size:14px;color:#4A4560\">\{\{ posShort \}\}</span>", '', s)
    assert n == 1, (name, 'posShort')
    # 2 Take it slow switch -> small icon that opens the sheet
    s, n = re.subn(r'<button type="button" role="switch" aria-checked="\{\{ slowOn \}\}".*?</button>',
        '<button type="button" onClick="{{ openSlow }}" aria-label="Take it slow" data-yb-slowbtn="1" aria-pressed="{{ slowOn }}" '
        'style="all:unset;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;border-radius:50%;'
        'background:{{ slowIcBg }};color:{{ slowIcFg }}">' + WIND + '</button>', s, flags=re.S)
    assert n == 1, (name, 'switch')
    # 3 (i) opens a sheet instead of a page
    s, n = re.subn(r'<a href="WheelIntro\.dc\.html" aria-label="What&#39;s a Wheel of Life\?" style="([^"]*)">i</a>',
        lambda m: '<button type="button" onClick="{{ openInfo }}" aria-label="What&#39;s a Wheel of Life?" style="all:unset;cursor:pointer;box-sizing:border-box;' + m.group(1) + '">i</button>', s)
    assert n == 1, (name, 'info')
    # 4 slide along the arch
    s, n = re.subn(r'<div role="radiogroup" aria-label="Score for \{\{ name \}\}">',
        '<div role="radiogroup" aria-label="Score for {{ name }}" data-yb-slide="1" onPointerDown="{{ dragStart }}" onPointerMove="{{ dragMove }}" onPointerUp="{{ dragEnd }}" onPointerCancel="{{ dragEnd }}">', s)
    assert n == 1, (name, 'radiogroup')
    s, n = re.subn(r'(onClick="\{\{ b\.pick \}\}" style="all:unset;cursor:pointer;)', r'\1touch-action:none;-webkit-user-select:none;user-select:none;', s)
    assert n == 1, (name, 'disc')
    # 5 petal stretches: full-length path scaled to the score
    s, n = re.subn(r'(<sc-for list="\{\{ mini \}\}" as="p"[^>]*><path d="\{\{ p\.d \}\}") transform="\{\{ p\.t \}\}"',
        r'\1 style="{{ p.sty }}" vector-effect="non-scaling-stroke"', s)
    assert n == 1, (name, 'mini')
    # 6 empty petal line + thought
    s, n = re.subn(r'\{\{ name \}\} is waiting for its first seed\. A thought to start:', '{{ emptyLine }}', s)
    assert n == 1, (name, 'empty')
    # 7 sheets + first offer, inside the screen
    i = s.rfind('</div>\n</x-dc>')
    assert i > 0, (name, 'end')
    s = s[:i] + '<sc-if value="{{ infoOpen }}" hint-placeholder-val="{{ false }}">' + INFO + '</sc-if>' \
        '<sc-if value="{{ slowOpen }}" hint-placeholder-val="{{ false }}">' + SLOW + '</sc-if>' + s[i:]
    # JS
    emp = '{' + ','.join(f"{k}:['{esc_js(a)}','{esc_js(b)}']" for k, (a, b) in EMP.items()) + '}'
    s, n = re.subn(r'(const SAMPLE=)', JS_SCORE.replace('__EMP__', emp).replace('\\', '\\\\') + r'\1', s, count=1)
    assert n == 1, (name, 'js')
    s = s.replace('mini:PET(A,sc,i,false),', 'mini:PETS(A,sc,i),', 1)
    assert 'pick:()=>set(n),st:n===v' in s, (name, 'pick')
    s = s.replace('pick:()=>set(n),st:n===v', 'pick:()=>{if(this._mv){this._mv=false;return;}set(n);},st:n===v', 1)
    assert 'mini:PETS(' in s, (name, 'minijs')
    s, n = re.subn(r"jog:\(JOG\[cur\.k\]\|\|'[^']*'\),", "jog:((EMP[cur.k]||[])[1]||JOG[cur.k]||'When did this part of life feel good this year?'),emptyLine:('No '+cur.n+' seeds yet. A thought to help you score, no need to answer:'),", s)
    assert n == 1, (name, 'jogjs')
    extra = (MARK + "const DRG=(e,me)=>{const t=e.currentTarget;const box=t&&t.parentElement;if(!box)return;const r=box.getBoundingClientRect();const k=r.width/390||1;"
      "const x=(e.clientX-r.left)/k,y=(e.clientY-r.top)/k;let best=0,bd=46;DP.forEach((p,q)=>{const d=Math.hypot(p[0]+24-x,p[1]+24-y);if(d<bd){bd=d;best=q+1;}});"
      "if(best&&best!==v){this._mv=true;set(best);try{navigator.vibrate&&navigator.vibrate(6)}catch(err){}}};"
      "const asked=!!(s.asked||(G&&G.slowAsked));const offer=false;/* her call 16 Dec: no pace question; the wind button is enough */"
      "const pace=(n)=>{if(G){G.slow=n;G.slowAsked=true;}if(!n&&MU.on)MU.toggle();clearTimeout(this._bt);this.setState({slow:n,asked:true,so:false,br:n?'on':'done'});"
      "if(n){this._bt=setTimeout(()=>{if((this.state||{}).br==='on')this.setState({br:'done'});},16000);}};")
    s = s.replace('return {discs:', extra + 'return {dragStart:(e)=>{this._dg=true;this._mv=false;try{e.target.setPointerCapture&&e.target.setPointerCapture(e.pointerId)}catch(err){}},'
      "dragMove:(e)=>{if(this._dg)DRG(e);},dragEnd:()=>{this._dg=false;},"
      "infoOpen:!!s.io,openInfo:()=>this.setState({io:true}),slowOpen:!!s.so||offer,openSlow:()=>this.setState({so:true}),"
      "closeSheets:()=>{if(offer&&G)G.slowAsked=true;this.setState({io:false,so:false,asked:true});},"
      "slowTitle:offer?'How would you like to do this?':'Take it slow',"
      "slowSub:offer?(A.length+' petals, one at a time. Quick is about 2 minutes. Slow is about 5.'):'Change the pace any time. Your scores stay as they are.',"
      "pickSlow:()=>pace(true),pickQuick:()=>pace(false),"
      "slowRing:slow&&asked?'inset 0 0 0 2px #2445FF':'inset 0 0 0 1px #E6E1EF',quickRing:!slow&&asked?'inset 0 0 0 2px #2445FF':'inset 0 0 0 1px #E6E1EF',"
      "slowIcBg:slow?'#2445FF':'rgba(255,255,255,.8)',slowIcFg:slow?'#fff':'#17142B',discs:", 1)
    assert 'dragStart:' in s, (name, 'ret')
    # breathing waits for the choice
    s = s.replace("const brOn=slow&&(s.br==='on'||s.br===undefined);", "const brOn=slow&&(s.br==='on'||(s.br===undefined&&!!(s.asked||!G||G.slowAsked)));", 1)
    s = s.replace("if(brOn&&s.br===undefined&&!this._bt)", "if(brOn&&s.br===undefined&&!this._bt&&!!(s.asked||!G||G.slowAsked))", 1)
    return s, True

AND = "((l)=>l.length<2?l.join(''):l.slice(0,-1).join(', ')+' and '+l[l.length-1])"

def ties(s, name):
    old = "fullest:hi?hi.n:'',lowest:lo?lo.n:''"
    if old not in s:
        return s, False
    L = 'sco' if 'const sco=' in s else 'scored'
    assert 'const ' + L + '=' in s, (name, 'list')
    s = s.replace(old, f"fullest:hi?{AND}({L}.filter(a=>sc[a.k]===sc[hi.k]).map(a=>a.n))+' · '+sc[hi.k]:'',lowest:lo?{AND}({L}.filter(a=>sc[a.k]===sc[lo.k]).map(a=>a.n))+' · '+sc[lo.k]:''", 1)
    return s, True

def notice(s):
    if 'data-yb-starter' in s:
        return s, False
    lab = "What do you notice? <span style=\"font-weight:500;color:#4A4560\">· optional</span></span>"
    assert lab in s, 'notice label'
    chips = ('<span style="display:flex;flex-wrap:wrap;gap:6px"><sc-for list="{{ starters }}" as="c" hint-placeholder-count="3">'
             '<button type="button" data-yb-starter="1" onClick="{{ c.pick }}" style="all:unset;cursor:pointer;height:34px;padding:0 14px;border-radius:999px;'
             "background:#fff;box-shadow:inset 0 0 0 1px #DAD4E6;font-family:'Archivo',sans-serif;font-size:14px;color:#17142B;display:inline-flex;align-items:center\">{{ c.n }}</button></sc-for></span>")
    s = s.replace(lab, lab + chips, 1)
    s = s.replace('<textarea rows="3" value="{{ notice }}"', '<textarea rows="3" data-yb-notice="1" aria-label="What do you notice" value="{{ notice }}"', 1)
    st = '[' + ','.join(f"'{esc_js(x)}'" for x in STARTERS) + ']'
    js = ("starters:" + st + ".map(x=>({n:x+'…',pick:(e)=>{const r=(e&&e.currentTarget&&e.currentTarget.getRootNode)?e.currentTarget.getRootNode():document;"
          "const c0=s.n!==undefined?s.n:(G?(G.notice||''):'');const t=(c0.trim()?c0.replace(/\\s*$/,'')+'\\n':'')+x+' ';if(G)G.notice=t;this.setState({n:t});"
          "setTimeout(()=>{const ta=r.querySelector('textarea[data-yb-notice]');if(ta){ta.focus();try{ta.setSelectionRange(ta.value.length,ta.value.length)}catch(err){}}},60);}})),")
    assert 'notice:s.n!==undefined' in s
    s = s.replace('notice:s.n!==undefined', js + 'notice:s.n!==undefined', 1)
    return s, True

changed = []
for b in SCORE:
    p = os.path.join(D, b + '.dc.html'); s = open(p).read()
    s, c = score_board(s, b)
    if c: open(p, 'w').write(s); changed.append(b)
for b in TIES:
    p = os.path.join(D, b + '.dc.html')
    if not os.path.exists(p): continue
    s = open(p).read(); s, c = ties(s, b)
    if b == 'WheelReflect':
        s, c2 = notice(s); c = c or c2
    if c: open(p, 'w').write(s); changed.append(b)
# 16 Dec: say plainly how often you score (her question: twice a year, or a setting?)
_wi = os.path.join(D, 'WheelIntro.dc.html')
if os.path.exists(_wi):
    _s = open(_wi).read()
    _n = _s.replace('Twice a year: in your December wrap, and once in June if you like.', 'In your December wrap. In June you get one optional check-in, which you can skip.')
    if _n != _s: open(_wi, 'w').write(_n); changed.append('WheelIntro')
print('calmpass:', ', '.join(changed) or 'nothing to do')
