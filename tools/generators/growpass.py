"""growpass: (15 Dec 2:20pm: she found dragging odd and the seed pills unreadable; research favours tap
buttons over sliders. Now: one petal per screen, bigger whole flower, one row of 1 to 10 that fills up,
seeds as full-text cards. Drag version kept in growpass_drag.py.)
 she didn't like the Wheel of Life scoring page (15 Dec 2pm). Council (7 of 7): one petal
per screen, a big petal you drag to grow, no 1 to 10 grid, no disclaimer block. Direction "Grow the
petal": progress dashes, petal name big, her question, a big draggable petal (number + weather word
appear at its tip), - and + buttons, the year's mini flower, seeds as a reminder, a quiet "Want to say
why?" for 4 or below, "Keep this" and "Not sure yet". Take it slow stays as a small switch.
Boards: WheelCheckIn, DecWheel, DecWheelNew. Run after slowpass and scorepass.
Idempotent (marker data-yb-grow). Usage: python3 growpass.py <boards_dir>"""
import sys, os
D = sys.argv[1] if len(sys.argv) > 1 else 'stage/project'
A = "font-family:'Archivo',sans-serif"
X = "font-family:'Archivo',sans-serif;font-stretch:125%;font-weight:900;letter-spacing:-.02em"
S = "font-family:'Instrument Serif',serif;font-weight:400;font-style:italic"
def one(t, old, new):
    assert t.count(old) == 1, old[:70]; return t.replace(old, new)

def markup(bonus):
    I_LINK = ('<a href="WheelIntro.dc.html" aria-label="What&#39;s a Wheel of Life?" style="display:inline-flex;align-items:center;justify-content:center;width:36px;height:36px;border-radius:50%;'
              f'background:rgba(255,255,255,.85);box-shadow:inset 0 0 0 1px #DAD4E6;color:#17142B;text-decoration:none;{S};font-size:20px;line-height:1">i</a>')
    SW = (f'<button type="button" role="switch" aria-checked="{{{{ slowOn }}}}" onClick="{{{{ toggleSlow }}}}" style="all:unset;cursor:pointer;display:inline-flex;align-items:center;gap:8px;height:36px;padding:0 6px 0 12px;border-radius:999px;background:rgba(255,255,255,.85);box-shadow:inset 0 0 0 1px #DAD4E6;{A};font-weight:700;font-size:14px;color:#17142B">Take it slow'
          '<span aria-hidden="true" style="width:34px;height:22px;border-radius:999px;background:{{ swBg }};position:relative;display:inline-block"><span style="position:absolute;top:2px;left:{{ swX }};width:18px;height:18px;border-radius:50%;background:#fff;box-shadow:0 1px 2px rgba(0,0,0,.2)"></span></span></button>')
    MUS = (f'<button type="button" onClick="{{{{ toggleMusic }}}}" aria-pressed="{{{{ musicOn }}}}" style="all:unset;cursor:pointer;align-self:flex-start;display:inline-flex;align-items:center;gap:6px;height:34px;padding:0 14px;border-radius:999px;background:{{{{ muBg }}}};color:{{{{ muFg }}}};{A};font-weight:700;font-size:14px">'
           '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18V5l11-2v13"></path><circle cx="6" cy="18" r="3"></circle><circle cx="17" cy="16" r="3"></circle></svg>{{ muLabel }}</button>')
    TOP = ('<div data-yb-grow="1" data-yb-slow="1" data-yb-score="1" style="position:absolute;left:20px;right:20px;top:72px;display:flex;flex-direction:column;gap:10px">'
           '<div style="display:flex;gap:4px"><sc-for list="{{ dashes }}" as="d" hint-placeholder-count="8"><button type="button" onClick="{{ d.go }}" aria-label="{{ d.n }}" style="all:unset;cursor:pointer;flex:1;height:14px;display:flex;align-items:center"><span style="display:block;width:100%;height:4px;border-radius:2px;{{ d.st }}"></span></button></sc-for></div>'
           f'<div style="display:flex;align-items:center;justify-content:space-between;gap:8px"><span style="{A};font-weight:600;font-size:14px;color:#4A4560">{{{{ pos }}}}</span><span style="display:flex;gap:6px;align-items:center">' + SW + I_LINK + '</span></div>'
           f'<h1 style="margin:0;{X};font-size:{{{{ nameFs }}}};line-height:1.05;display:flex;align-items:center;gap:10px"><span aria-hidden="true" style="width:14px;height:14px;border-radius:50%;flex:none;background:{{{{ col }}}}"></span>{{{{ name }}}}</h1>'
           f'<div style="{A};font-weight:600;font-size:16px;line-height:1.35;color:#17142B">How satisfied do you feel with this part of life right now?</div>'
           f'<sc-if value="{{{{ slowOn }}}}" hint-placeholder-val="{{{{ false }}}}"><div style="{S};font-size:19px;line-height:1.3;color:#3C3752;animation:yb-fadein .8s ease-out">{{{{ calm }}}}</div>' + MUS + '</sc-if></div>')
    STAGE = ('<div style="position:absolute;left:0;right:0;top:{{ stageTop }};bottom:150px;overflow-y:auto;padding:0 20px 16px;display:flex;flex-direction:column;gap:12px">'
             '<div style="flex:none;display:flex;justify-content:center"><svg viewBox="-6 -6 212 212" role="img" aria-label="Your Wheel of Life so far" style="width:160px;height:160px;overflow:visible">'
             '<sc-for list="{{ mini }}" as="p" hint-placeholder-count="8"><path d="{{ p.d }}" transform="{{ p.t }}" fill="{{ p.fill }}" fill-opacity="{{ p.fo }}" stroke="{{ p.st }}" stroke-width="{{ p.sw }}" stroke-dasharray="{{ p.dash }}"></path></sc-for>'
             '<circle cx="100" cy="100" r="11" fill="#FFE14D" stroke="#17142B" stroke-width="1.5"></circle></svg></div>'
             '<div style="flex:none;height:40px;display:flex;align-items:center;justify-content:center;gap:10px">'
             f'<sc-if value="{{{{ has }}}}" hint-placeholder-val="{{{{ true }}}}"><span style="{X};font-size:42px;line-height:1">{{{{ num }}}}</span><span style="{A};font-weight:700;font-size:14px;background:#fff;border-radius:999px;padding:4px 10px">{{{{ wx }}}}</span></sc-if>'
             f'<sc-if value="{{{{ none }}}}" hint-placeholder-val="{{{{ false }}}}"><span style="{A};font-weight:600;font-size:15px;color:#4A4560">Tap a number. The petal grows with it.</span></sc-if></div>'
             '<div role="radiogroup" aria-label="Score for {{ name }}" style="flex:none;display:flex;border-radius:16px;overflow:hidden;background:#fff;box-shadow:inset 0 0 0 1px #DAD4E6">'
             f'<sc-for list="{{{{ bar }}}}" as="b" hint-placeholder-count="10"><button type="button" role="radio" aria-checked="{{{{ b.on }}}}" onClick="{{{{ b.pick }}}}" style="all:unset;cursor:pointer;flex:1;height:54px;display:flex;align-items:center;justify-content:center;{A};font-size:18px;{{{{ b.st }}}}">{{{{ b.n }}}}</button></sc-for></div>'
             f'<div style="flex:none;display:flex;justify-content:space-between;{A};font-weight:600;font-size:15px;color:#3C3752;margin-top:-4px"><span>1 = not at all</span><span>10 = fully</span></div>'
             f'<sc-if value="{{{{ low }}}}" hint-placeholder-val="{{{{ false }}}}"><sc-if value="{{{{ whyShut }}}}" hint-placeholder-val="{{{{ true }}}}"><button type="button" onClick="{{{{ openWhy }}}}" style="all:unset;cursor:pointer;align-self:flex-start;{A};font-weight:700;font-size:15px;color:#2445FF">Want to say why?</button></sc-if></sc-if>'
             f'<sc-if value="{{{{ whyOpen }}}}" hint-placeholder-val="{{{{ false }}}}"><div style="flex:none;display:flex;flex-direction:column;gap:8px"><span style="{A};font-weight:700;font-size:15px">What’s behind this? <span style="font-weight:500;color:#4A4560">· optional</span></span>'
             f'<div style="display:flex;flex-wrap:wrap;gap:6px"><sc-for list="{{{{ whys }}}}" as="w" hint-placeholder-count="6"><button type="button" onClick="{{{{ w.t }}}}" style="all:unset;cursor:pointer;height:36px;padding:0 14px;border-radius:999px;{A};font-size:15px;{{{{ w.st }}}}">{{{{ w.n }}}}</button></sc-for></div></div></sc-if>'
             f'<div style="flex:none;display:flex;flex-direction:column;gap:8px;margin-top:4px"><span style="{A};font-weight:700;font-size:15px">Your {{{{ name }}}} seeds</span>'
             f'<sc-if value="{{{{ hasSeeds }}}}" hint-placeholder-val="{{{{ true }}}}"><sc-for list="{{{{ seeds }}}}" as="m" hint-placeholder-count="3"><div style="background:#fff;border-radius:14px;padding:9px 14px;{A};font-size:15px;line-height:1.35;color:#17142B;box-shadow:inset 0 0 0 1px #EEEAF4">{{{{ m.t }}}}</div></sc-for>'
             f'<sc-if value="{{{{ hasMore }}}}" hint-placeholder-val="{{{{ false }}}}"><span style="{A};font-size:14px;color:#4A4560">{{{{ more }}}}</span></sc-if></sc-if>'
             f'<sc-if value="{{{{ noSeeds }}}}" hint-placeholder-val="{{{{ false }}}}"><div style="{A};font-size:15px;color:#4A4560">No seeds here yet. Go with your gut.</div></sc-if></div></div>')
    LOWER = ''
    BON = (f'<sc-if value="{{{{ allDone }}}}" hint-placeholder-val="{{{{ false }}}}"><a href="Questions.dc.html" style="{A};font-weight:700;font-size:15px;color:#2445FF;text-decoration:none">Bonus: your year type</a></sc-if>' if bonus else '')
    NOTSURE = f'style="all:unset;cursor:pointer;{A};font-weight:700;font-size:16px;color:#4A4560;text-decoration:none;padding:8px 0"'
    BTN = f"display:block;box-sizing:border-box;width:100%;text-align:center;{A};font-weight:700;font-size:18px;padding:18px;border-radius:999px;text-decoration:none;"
    BOTTOM = ('<div style="position:absolute;left:24px;right:24px;bottom:96px;display:flex;align-items:center;justify-content:space-between">'
              f'<sc-if value="{{{{ notLast }}}}" hint-placeholder-val="{{{{ true }}}}"><button type="button" onClick="{{{{ next }}}}" {NOTSURE}>Not sure yet</button></sc-if>'
              f'<sc-if value="{{{{ last }}}}" hint-placeholder-val="{{{{ false }}}}"><a href="WheelReflect.dc.html" {NOTSURE}>Not sure yet</a></sc-if>' + BON + '</div>'
              '<div style="position:absolute;left:24px;right:24px;bottom:30px">'
              f'<sc-if value="{{{{ keepNext }}}}" hint-placeholder-val="{{{{ true }}}}"><button type="button" onClick="{{{{ next }}}}" class="yb-btn" style="all:unset;cursor:pointer;{BTN}background:#17142B;color:#fff">Keep this</button></sc-if>'
              f'<sc-if value="{{{{ keepLast }}}}" hint-placeholder-val="{{{{ false }}}}"><a href="WheelReflect.dc.html" class="yb-btn" style="{BTN}background:#17142B;color:#fff">Keep this, see my shape</a></sc-if>'
              f'<sc-if value="{{{{ none }}}}" hint-placeholder-val="{{{{ false }}}}"><div aria-disabled="true" style="{BTN}background:#E6E1EF;color:#8A84A0">Keep this</div></sc-if></div>')
    return TOP + STAGE + LOWER + BOTTOM

LOGIC = ("const BASE=385,TOPY=20;const PL=(n)=>(BASE-TOPY)*n/10;const HW=(L)=>Math.min(44,14+L*.08);"
         "const showV=v||5;"
         "const down=(e)=>{if(e.button>0)return;const r=e.currentTarget.getBoundingClientRect();const sc2=Math.min(r.width/200,r.height/400);const h=400*sc2;const y0=r.top+(r.height-h);"
         "const calc=(cy)=>{const f=((y0+BASE*sc2)-cy)/((BASE-TOPY)*sc2);return Math.max(1,Math.min(10,Math.round(f*10)));};let last=calc(e.clientY);set(last);"
         "const mv=(ev)=>{const n=calc(ev.clientY);if(n!==last){last=n;set(n);}};const up=()=>{window.removeEventListener('pointermove',mv);window.removeEventListener('pointerup',up);window.removeEventListener('pointercancel',up);};"
         "window.addEventListener('pointermove',mv);window.addEventListener('pointerup',up);window.addEventListener('pointercancel',up);if(e.preventDefault)e.preventDefault();};"
         "const inc=()=>set(Math.min(10,(v||5)+(v?1:0)));const dec=()=>set(Math.max(1,(v||5)-(v?1:0)));"
         "const key=(e)=>{if(e.key==='ArrowUp'||e.key==='ArrowRight'){inc();e.preventDefault();}else if(e.key==='ArrowDown'||e.key==='ArrowLeft'){dec();e.preventDefault();}};"
         "const go=(j)=>{this.setState({i:j,wo:false});};")
RET = ("dashes:A.map((a,j)=>({n:a.n,go:()=>go(j),st:j===i?'background:#17142B':(sc[a.k]?'background:'+a.c:'background:rgba(23,20,43,.14)')})),"
       "nameFs:cur.n.length>12?'27px':'34px',stageTop:slow?'322px':'246px',"
       "ghost:soft(BASE,TOPY,HW(PL(10))),petal:soft(BASE,BASE-PL(showV),HW(PL(showV))),pfo:v?.92:.22,psw:v?1.6:0,"
       "tipTop:(((BASE-PL(v||5))/400)*100).toFixed(1)+'%',down:down,key:key,inc:inc,dec:dec,stop:(e)=>{if(e.stopPropagation)e.stopPropagation();},"
       "mini:PET(A,sc,i,false),hasMore:cur.s.length>3,bar:[1,2,3,4,5,6,7,8,9,10].map(n=>({n:n,on:n===v,pick:()=>set(n),st:(n>1?'box-shadow:inset 1px 0 0 #EEEAF4;':'')+(n===v?'background:#2445FF;color:#fff;font-weight:800':(v&&n<v?'background:rgba(36,69,255,.13);color:#17142B;font-weight:600':'background:transparent;color:#17142B;font-weight:600'))})),"
       "whyOpen:!!s.wo&&v>0&&v<=4,whyShut:!(s.wo&&v>0&&v<=4),openWhy:()=>this.setState({wo:true}),shutWhy:()=>this.setState({wo:false}),"
       "keepNext:!!v&&i<A.length-1,keepLast:!!v&&i===A.length-1,")
for b in ('WheelCheckIn', 'DecWheel', 'DecWheelNew'):
    p = os.path.join(D, b + '.dc.html'); t = open(p).read()
    if 'data-yb-grow' in t: print(b, 'already done'); continue
    a = t.index('<div style="position:absolute;left:24px;right:24px;top:82px;')
    z = t.index('<sc-if value="{{ breathing }}"', a)
    bonus = 'Questions.dc.html' in t[a:z]
    t = t[:a] + markup(bonus) + t[z:]
    t = one(t, "return {slowOn:slow,", LOGIC + "return {" + RET + "slowOn:slow,")
    t = one(t, "pos:(i+1)+' of '+A.length,", "pos:'Petal '+(i+1)+' of '+A.length,")
    t = one(t, "next:()=>this.setState({i:Math.min(A.length-1,i+1)})", "next:()=>this.setState({i:Math.min(A.length-1,i+1),wo:false})")
    open(p, 'w').write(t); print(b + ': grow the petal')
