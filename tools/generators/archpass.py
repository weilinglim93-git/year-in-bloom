"""archpass: she found the tap row clunky, the scroll ugly and "Keep this" weird (15 Dec 2:27pm).
A senior designer's redesign, "The arch": one petal per screen, no scrolling. Ten number discs sit on
an arch round a small flower; the chosen petal grows; the weather word sits under the number. Seeds
are a little card deck (tap for the next one), the button says where you go next ("Next: Family",
"See my shape"), "Decide later" skips. Low scores (4 or below) get a "Want to say why?" pill that
opens a bottom sheet. Take it slow stays (music chip, calm line in the centre, breathing flower).
Replaces growpass (drag and tap-row versions in growpass_drag.py / growpass.py).
Boards: WheelCheckIn, DecWheel, DecWheelNew. Run after slowpass and scorepass.
Idempotent (marker data-yb-arch). Usage: python3 archpass.py <boards_dir>"""
import sys, os, math
D = sys.argv[1] if len(sys.argv) > 1 else 'stage/project'
A = "font-family:'Archivo',sans-serif"
X = "font-family:'Archivo',sans-serif;font-stretch:125%;font-weight:900;letter-spacing:-.02em"
S = "font-family:'Instrument Serif',serif;font-weight:400;font-style:italic"
def one(t, old, new):
    assert t.count(old) == 1, old[:70]; return t.replace(old, new)

CX, CY, R = 195, 422, 156
def markup(bonus):
    SW = (f'<button type="button" role="switch" aria-checked="{{{{ slowOn }}}}" onClick="{{{{ toggleSlow }}}}" style="all:unset;cursor:pointer;display:inline-flex;align-items:center;gap:8px;height:32px;padding:0 6px 0 12px;border-radius:999px;background:rgba(255,255,255,.8);{A};font-weight:600;font-size:13px;color:#17142B">Take it slow'
          '<span aria-hidden="true" style="width:28px;height:16px;border-radius:999px;background:{{ swBg }};position:relative;display:inline-block"><span style="position:absolute;top:2px;left:{{ swX2 }};width:12px;height:12px;border-radius:50%;background:#fff;box-shadow:0 1px 2px rgba(0,0,0,.2)"></span></span></button>')
    INFO = (f'<a href="WheelIntro.dc.html" aria-label="What&#39;s a Wheel of Life?" style="display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;border-radius:50%;background:rgba(255,255,255,.8);color:#17142B;text-decoration:none;{S};font-size:18px;line-height:1">i</a>')
    MUS = (f'<sc-if value="{{{{ slowOn }}}}" hint-placeholder-val="{{{{ false }}}}"><button type="button" onClick="{{{{ toggleMusic }}}}" aria-pressed="{{{{ musicOn }}}}" style="all:unset;cursor:pointer;display:inline-flex;align-items:center;gap:6px;height:32px;padding:0 12px;border-radius:999px;background:{{{{ muBg }}}};color:{{{{ muFg }}}};{A};font-weight:600;font-size:13px">'
           '<svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18V5l11-2v13"></path><circle cx="6" cy="18" r="3"></circle><circle cx="17" cy="16" r="3"></circle></svg>{{ muLabel }}</button></sc-if>')
    BON = (f'<sc-if value="{{{{ bonusShow }}}}" hint-placeholder-val="{{{{ false }}}}"><a href="Questions.dc.html" style="{A};font-weight:700;font-size:13px;color:#2445FF;text-decoration:none">Bonus: your year type</a></sc-if>' if bonus else '')
    out = []
    out.append('<div data-yb-arch="1" data-yb-grow="1" data-yb-slow="1" data-yb-score="1" aria-hidden="true" style="position:absolute;left:45px;top:230px;width:300px;height:300px;border-radius:50%;background:radial-gradient(circle,{{ glow }} 0%,rgba(255,255,255,0) 68%);opacity:.32;pointer-events:none"></div>')
    # dashes
    out.append('<div style="position:absolute;left:20px;right:20px;top:72px;height:12px;display:flex;gap:4px"><sc-for list="{{ dashes }}" as="d" hint-placeholder-count="8"><button type="button" onClick="{{ d.go }}" aria-label="{{ d.n }}" style="all:unset;cursor:pointer;flex:1;height:12px;display:flex;align-items:center"><span style="display:block;width:100%;height:4px;border-radius:2px;{{ d.st }}"></span></button></sc-for></div>')
    # meta row
    out.append(f'<div style="position:absolute;left:20px;right:20px;top:88px;height:32px;display:flex;align-items:center;justify-content:space-between;gap:8px"><span style="display:flex;align-items:center;gap:8px">{MUS}{BON}</span><span style="display:flex;align-items:center;gap:6px">{SW}{INFO}</span></div>')
    # name row + question
    out.append(f'<div style="position:absolute;left:20px;right:20px;top:126px;display:flex;align-items:baseline;justify-content:space-between;gap:10px"><h1 style="margin:0;{X};font-size:{{{{ nameFs }}}};line-height:1.1;display:flex;align-items:center;gap:10px;min-width:0"><span aria-hidden="true" style="width:10px;height:10px;border-radius:50%;flex:none;background:{{{{ col }}}}"></span>{{{{ name }}}}</h1><span style="flex:none;{A};font-weight:600;font-size:13px;color:rgba(23,20,43,.5)">{{{{ posShort }}}}</span></div>')
    out.append(f'<div style="position:absolute;left:20px;right:20px;top:172px;{A};font-weight:500;font-size:16px;line-height:22px;color:rgba(23,20,43,.85)">How satisfied do you feel with this part of life right now?</div>')
    # arch track
    out.append('<svg aria-hidden="true" viewBox="0 0 390 844" style="position:absolute;left:0;top:0;width:390px;height:844px;pointer-events:none">'
               f'<path d="M{CX-R} {CY} A{R} {R} 0 0 1 {CX+R} {CY}" fill="none" stroke="rgba(23,20,43,.10)" stroke-width="2"></path>'
               '<path d="{{ trackD }}" fill="none" stroke="{{ col }}" stroke-opacity=".35" stroke-width="6" stroke-linecap="round"></path></svg>')
    # flower
    out.append('<svg viewBox="-6 -6 212 212" role="img" aria-label="Your Wheel of Life so far" class="{{ flowerCls }}" style="position:absolute;left:141px;top:278px;width:108px;height:108px;overflow:visible">'
               '<sc-for list="{{ mini }}" as="p" hint-placeholder-count="8"><path d="{{ p.d }}" transform="{{ p.t }}" fill="{{ p.fill }}" fill-opacity="{{ p.fo }}" stroke="{{ p.st }}" stroke-width="{{ p.sw }}" stroke-dasharray="{{ p.dash }}"></path></sc-for>'
               '<circle cx="100" cy="100" r="13" fill="#FFE14D" stroke="#17142B" stroke-width="2"></circle></svg>')
    # readout
    out.append('<div style="position:absolute;left:75px;right:75px;top:392px;height:52px;display:flex;align-items:center;justify-content:center;gap:8px;text-align:center">'
               f'<sc-if value="{{{{ has }}}}" hint-placeholder-val="{{{{ true }}}}"><span style="{X};font-size:32px;line-height:1">{{{{ num }}}}</span><span style="{S};font-size:20px;color:rgba(23,20,43,.7)">{{{{ wx }}}}</span></sc-if>'
               f'<sc-if value="{{{{ hintShow }}}}" hint-placeholder-val="{{{{ false }}}}"><span style="{A};font-weight:500;font-size:14px;color:rgba(23,20,43,.55)">Tap a number</span></sc-if>'
               f'<sc-if value="{{{{ calmShow }}}}" hint-placeholder-val="{{{{ false }}}}"><span style="{S};font-size:17px;line-height:22px;color:#3C3752;max-width:220px">{{{{ calm }}}}</span></sc-if></div>')
    # discs
    out.append('<div role="radiogroup" aria-label="Score for {{ name }}"><sc-for list="{{ discs }}" as="b" hint-placeholder-count="10">'
               f'<button type="button" role="radio" aria-checked="{{{{ b.on }}}}" aria-label="{{{{ b.n }}}}" onClick="{{{{ b.pick }}}}" style="all:unset;cursor:pointer;position:absolute;left:{{{{ b.x }}}};top:{{{{ b.y }}}};width:48px;height:48px;border-radius:50%;box-sizing:border-box;display:flex;align-items:center;justify-content:center;{A};font-weight:700;font-size:17px;transition:transform .2s;{{{{ b.st }}}}">{{{{ b.n }}}}</button></sc-for></div>')
    # legend
    out.append(f'<span style="position:absolute;left:{CX-R-40}px;width:80px;text-align:center;top:452px;{A};font-weight:500;font-size:12px;color:rgba(23,20,43,.55)">not at all</span>'
               f'<span style="position:absolute;left:{CX+R-40}px;width:80px;text-align:center;top:452px;{A};font-weight:500;font-size:12px;color:rgba(23,20,43,.55)">fully</span>')
    # why pill
    out.append(f'<sc-if value="{{{{ low }}}}" hint-placeholder-val="{{{{ false }}}}"><div style="position:absolute;left:0;right:0;top:450px;display:flex;justify-content:center"><button type="button" onClick="{{{{ openSheet }}}}" style="all:unset;cursor:pointer;height:30px;max-width:190px;padding:0 14px;border-radius:999px;box-shadow:inset 0 0 0 1.5px #2445FF;color:#2445FF;background:rgba(255,255,255,.7);{A};font-weight:700;font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;display:flex;align-items:center">{{{{ whyLabel }}}}</button></div></sc-if>')
    # seeds
    out.append(f'<div style="position:absolute;left:20px;right:20px;top:492px;height:32px;display:flex;align-items:center;justify-content:space-between"><span style="{A};font-weight:700;font-size:13px">Your {{{{ name }}}} seeds</span>'
               f'<sc-if value="{{{{ manySeeds }}}}" hint-placeholder-val="{{{{ true }}}}"><span style="display:flex;align-items:center;gap:8px;{A};font-weight:600;font-size:12px;color:rgba(23,20,43,.5)">{{{{ seedPos }}}}<button type="button" onClick="{{{{ nextSeed }}}}" aria-label="Next seed" style="all:unset;cursor:pointer;width:32px;height:32px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;color:#17142B;box-shadow:inset 0 0 0 1px #E6E1EF"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M9 6l6 6-6 6"></path></svg></button></span></sc-if></div>')
    out.append('<sc-if value="{{ hasSeeds }}" hint-placeholder-val="{{ true }}">'
               '<sc-if value="{{ peek2 }}" hint-placeholder-val="{{ true }}"><div aria-hidden="true" style="position:absolute;left:24px;right:24px;top:534px;height:128px;border-radius:20px;background:#fff;box-shadow:0 1px 0 rgba(23,20,43,.06);transform:rotate(1.5deg);opacity:.7"></div></sc-if>'
               '<sc-if value="{{ peek1 }}" hint-placeholder-val="{{ true }}"><div aria-hidden="true" style="position:absolute;left:22px;right:22px;top:531px;height:128px;border-radius:20px;background:#fff;box-shadow:0 1px 0 rgba(23,20,43,.06);transform:rotate(-2deg);opacity:.85"></div></sc-if>'
               f'<div role="button" tabindex="0" onClick="{{{{ nextSeed }}}}" style="cursor:pointer;position:absolute;left:20px;right:20px;top:528px;height:128px;box-sizing:border-box;border-radius:20px;background:#fff;padding:16px;display:flex;flex-direction:column;gap:6px;box-shadow:0 4px 14px rgba(23,20,43,.06)">'
               f'<sc-if value="{{{{ seedHasM }}}}" hint-placeholder-val="{{{{ false }}}}"><span style="{A};font-weight:600;font-size:12px;color:rgba(23,20,43,.5)">{{{{ seedM }}}}</span></sc-if>'
               f'<div style="{A};font-size:{{{{ seedFs }}}};line-height:{{{{ seedLh }}}};color:#17142B;max-height:{{{{ seedMax }}}};overflow:hidden">{{{{ seedT }}}}</div></div></sc-if>'
               f'<sc-if value="{{{{ noSeeds }}}}" hint-placeholder-val="{{{{ false }}}}"><div style="position:absolute;left:20px;right:20px;top:528px;height:128px;box-sizing:border-box;border-radius:20px;background:{{{{ jogBg }}}};display:flex;gap:12px;align-items:flex-start;padding:16px">'
               '<svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true" style="flex:none;margin-top:2px"><path d="M12 3c4 3 6 7 4.5 11S12 21 12 21s-3-3-4.5-7S8 6 12 3z" fill="{{ col }}" stroke="#17142B" stroke-width="1.4"></path></svg>'
               f'<div style="display:flex;flex-direction:column;gap:6px"><span style="{A};font-weight:600;font-size:12px;color:rgba(23,20,43,.55)">No {{{{ name }}}} seeds yet. A thought to start:</span><span style="{S};font-size:20px;line-height:1.25;color:#17142B">{{{{ jog }}}}</span></div></div></sc-if>')
    # decide later + primary
    LATER = f'style="all:unset;cursor:pointer;display:block;text-align:right;{A};font-weight:600;font-size:15px;color:rgba(23,20,43,.6);text-decoration:none;padding:12px 0"'
    BTN = f"display:block;box-sizing:border-box;width:100%;text-align:center;{A};font-weight:700;font-size:17px;padding:18px;border-radius:999px;text-decoration:none;"
    out.append('<div style="position:absolute;left:24px;right:24px;top:668px;display:flex;justify-content:space-between;align-items:center">'f'<sc-if value="{{{{ notFirst }}}}" hint-placeholder-val="{{{{ false }}}}"><button type="button" onClick="{{{{ prev }}}}" style="all:unset;cursor:pointer;display:flex;align-items:center;gap:4px;{A};font-weight:600;font-size:15px;color:#17142B;padding:12px 0"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M15 6l-6 6 6 6"></path></svg>{{{{ prevName }}}}</button></sc-if>'f'<sc-if value="{{{{ firstP }}}}" hint-placeholder-val="{{{{ true }}}}"><span></span></sc-if>'
               f'<sc-if value="{{{{ notLast }}}}" hint-placeholder-val="{{{{ true }}}}"><button type="button" onClick="{{{{ next }}}}" {LATER}>Decide later</button></sc-if>'
               f'<sc-if value="{{{{ last }}}}" hint-placeholder-val="{{{{ false }}}}"><a href="WheelReflect.dc.html" {LATER}>Decide later</a></sc-if></div>'
               '<div style="position:absolute;left:24px;right:24px;bottom:30px">'
               f'<sc-if value="{{{{ canNext }}}}" hint-placeholder-val="{{{{ true }}}}"><button type="button" onClick="{{{{ next }}}}" class="yb-btn" style="all:unset;cursor:pointer;{BTN}background:#17142B;color:#FAF7F0">{{{{ nextLabel }}}}</button></sc-if>'
               f'<sc-if value="{{{{ lastHas }}}}" hint-placeholder-val="{{{{ false }}}}"><a href="WheelReflect.dc.html" class="yb-btn" style="{BTN}background:#17142B;color:#FAF7F0">See my shape</a></sc-if>'
               f'<sc-if value="{{{{ none }}}}" hint-placeholder-val="{{{{ false }}}}"><div aria-disabled="true" style="{BTN}background:rgba(23,20,43,.12);color:rgba(23,20,43,.4)">{{{{ nextLabel }}}}</div></sc-if></div>')
    # why sheet
    out.append('<sc-if value="{{ sheetOpen }}" hint-placeholder-val="{{ false }}"><div style="position:absolute;inset:0;z-index:40">'
               '<button type="button" aria-label="Close" onClick="{{ closeSheet }}" style="all:unset;position:absolute;inset:0;background:rgba(23,20,43,.28);cursor:pointer"></button>'
               '<div role="dialog" aria-label="Want to say why?" style="position:absolute;left:0;right:0;bottom:0;background:#FAF7F0;border-radius:28px 28px 0 0;padding:22px 20px 30px;display:flex;flex-direction:column;gap:14px;animation:yb-sheet .28s ease-out">'
               '<span aria-hidden="true" style="align-self:center;width:40px;height:4px;border-radius:2px;background:rgba(23,20,43,.15)"></span>'
               f'<div style="display:flex;flex-direction:column;gap:4px"><span style="{X};font-size:22px">Want to say why?</span><span style="{A};font-size:15px;color:#4A4560">Optional. Pick any that fit.</span></div>'
               f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:8px"><sc-for list="{{{{ whys }}}}" as="w" hint-placeholder-count="6"><button type="button" onClick="{{{{ w.t }}}}" style="all:unset;cursor:pointer;height:44px;border-radius:14px;display:flex;align-items:center;justify-content:center;{A};font-size:15px;{{{{ w.st }}}}">{{{{ w.n }}}}</button></sc-for></div>'
               f'<button type="button" onClick="{{{{ closeSheet }}}}" style="all:unset;cursor:pointer;{BTN}background:#17142B;color:#FAF7F0">Done</button></div></div></sc-if>')
    return ''.join(out)

CSS = ('@keyframes yb-sheet{from{transform:translateY(40px);opacity:0}to{transform:none;opacity:1}}'
       '@keyframes yb-fbreath{0%,100%{transform:scale(.94)}50%{transform:scale(1.06)}}.yb-fbreath{animation:yb-fbreath 8s ease-in-out infinite;transform-origin:center}'
       '@media (prefers-reduced-motion:reduce){.yb-fbreath{animation:none}}')
DISCS = []
for k in range(1, 11):
    th = math.radians(180 - 20 * (k - 1))
    DISCS.append([round(CX + R * math.cos(th) - 24, 1), round(CY - R * math.sin(th) - 24, 1)])
LOGIC = ("const DP=" + str(DISCS) + ";const ARC=(n)=>{const th=Math.PI*(180-20*(n-1))/180;return 'M" + str(CX - R) + " " + str(CY) + " A" + str(R) + " " + str(R) + " 0 0 1 '+(" + str(CX) + "+" + str(R) + "*Math.cos(th)).toFixed(1)+' '+(" + str(CY) + "-" + str(R) + "*Math.sin(th)).toFixed(1);};"
         "const SO=(G&&G.seeds)?G.seeds.filter(x=>x&&x.k===cur.k).map(x=>({t:x.t,m:x.m||''})):cur.s.map(t=>({t:t,m:''}));const SO3=SO.slice(0,3);"
         "const si=(s.si===undefined?0:s.si)%(SO3.length||1);const sd=SO3[si]||{t:'',m:''};const longS=sd.t.length>90;"
         "const go=(j)=>{this.setState({i:j,ws:false,si:0});};"
         "const JOG={love:'Think of one moment this year when you felt close to someone.',family:'Think of one time with family this year that stayed with you.',friends:'Who did you laugh with most this year?',health:'How have your body and mind felt on most days lately?',work:'Think of one day at work or school this year that stood out.',money:'How does money feel day to day lately?',growth:'What is one thing you learnt about yourself this year?',fun:'When did you last lose track of time doing something you enjoy?',makan:'Which meal this year do you still think about?',home:'How does it feel to walk through your door lately?',rest:'When did you last feel truly rested?',travel:'Which trip or outing this year do you still think about?',pets:'What is a small moment with your pet you smiled at?',faith:'When did you feel most at peace this year?',creativity:'What did you make or try this year?',community:'When did you feel part of something bigger this year?',side:'What did you build or start this year?'};")
RET = ("discs:DP.map((p,k)=>{const n=k+1;return {n:n,x:p[0]+'px',y:p[1]+'px',on:n===v,pick:()=>set(n),"
       "st:n===v?'background:#17142B;color:#FAF7F0;box-shadow:0 4px 12px rgba(23,20,43,.18);transform:scale(1.06)':(v&&n<v?'background:'+cur.c+'2E;color:#17142B;box-shadow:inset 0 0 0 1px rgba(23,20,43,.08)':'background:rgba(255,255,255,.75);color:#17142B;box-shadow:inset 0 0 0 1px rgba(23,20,43,.08)')};}),"
       "trackD:v?ARC(v):'',glow:cur.c,flowerCls:slow?'yb-fbreath':'',mini:PET(A,sc,i,false),"
       "dashes:A.map((a,j)=>({n:a.n,go:()=>go(j),st:j===i?'background:#17142B':(sc[a.k]?'background:'+a.c:'background:rgba(23,20,43,.12)')})),"
       "nameFs:cur.n.length>12?'27px':'34px',posShort:(i+1)+' of '+A.length,swX2:slow?'14px':'2px',"
       "hintShow:!v&&!slow,calmShow:!v&&slow,"
       "whyLabel:wl.length?('✓ '+wl.join(', ')):'Want to say why?',sheetOpen:!!s.ws&&v>0&&v<=4,openSheet:()=>this.setState({ws:true}),closeSheet:()=>this.setState({ws:false}),"
       "hasSeeds:SO3.length>0,noSeeds:SO3.length===0,manySeeds:SO3.length>1,peek1:SO3.length>1,peek2:SO3.length>2,seedPos:(si+1)+' of '+SO3.length,"
       "nextSeed:()=>{if(SO3.length>1)this.setState({si:(si+1)%SO3.length});},seedT:sd.t,seedM:sd.m,seedHasM:!!sd.m,seedFs:longS?'14px':'16px',seedLh:longS?'18px':'24px',seedMax:longS?'72px':'72px',"
       "jog:(JOG[cur.k]||'Think of one moment this year in this part of life.'),jogBg:cur.c+'1F',notFirst:i>0,firstP:i===0,prevName:i>0?A[i-1].n:'',"
       "nextLabel:i<A.length-1?('Next: '+A[i+1].n):'See my shape',canNext:!!v&&i<A.length-1,lastHas:!!v&&i===A.length-1,bonusShow:done===A.length&&!slow,")
for b in ('WheelCheckIn', 'DecWheel', 'DecWheelNew'):
    p = os.path.join(D, b + '.dc.html'); t = open(p).read()
    if 'data-yb-arch' in t: print(b, 'already done'); continue
    a = t.index('<div style="position:absolute;left:24px;right:24px;top:82px;')
    z = t.index('<sc-if value="{{ breathing }}"', a)
    bonus = 'Questions.dc.html' in t[a:z]
    t = t[:a] + markup(bonus) + t[z:]
    i = t.index('</style>'); t = t[:i] + CSS + t[i:]
    t = one(t, "return {slowOn:slow,", LOGIC + "return {" + RET + "slowOn:slow,")
    import re as _re
    m = _re.search(r'<a href="[^"]+" aria-label="Back"[^>]*>.*?</a>', t[:t.index('data-yb-arch')], _re.S)
    anc = m.group(0); sty = _re.search(r'style="([^"]*)"', anc).group(1); svg = anc[anc.index('<svg'):anc.rindex('</a>')]
    t = t.replace(anc, '<sc-if value="{{ firstP }}" hint-placeholder-val="{{ true }}">' + anc + '</sc-if><sc-if value="{{ notFirst }}" hint-placeholder-val="{{ false }}"><button type="button" onClick="{{ prev }}" aria-label="Previous petal" style="all:unset;cursor:pointer;box-sizing:border-box;' + sty + '">' + svg + '</button></sc-if>', 1)
    t = one(t, "next:()=>this.setState({i:Math.min(A.length-1,i+1)})", "next:()=>this.setState({i:Math.min(A.length-1,i+1),ws:false,si:0})")
    open(p, 'w').write(t); print(b + ': the arch')
