"""slowpass: her decision (15 Dec, council 7 of 7): the Wheel check-in (June invite and the December rating) is quick by default, with an
optional "Take it slow" switch (remembered) that adds soft music you tap to play (never autoplays),
a breathing pause you can always skip, and a calm, non-prescriptive line for each petal.
Idempotent (marker data-yb-slow). Usage: python3 slowpass.py <boards_dir>"""
import sys, os
D = sys.argv[1] if len(sys.argv) > 1 else 'stage/project'
A = "font-family:'Archivo',sans-serif"
S = "font-family:'Instrument Serif',serif;font-weight:400;font-style:italic"
def one(t, old, new):
    assert t.count(old) == 1, old[:70]; return t.replace(old, new)
def run(b):
  p = os.path.join(D, b + '.dc.html'); t = open(p).read()
  if 'data-yb-slow' in t: print(b, 'already done'); return

  CSS = ('@keyframes yb-breathe{0%,100%{transform:scale(.55)}50%{transform:scale(1)}}'
         '@keyframes yb-fadein{from{opacity:0}to{opacity:1}}'
         '.yb-breath{animation:yb-breathe 8s ease-in-out infinite}'
         '@media (prefers-reduced-motion:reduce){.yb-breath{animation:none;transform:scale(.8)}}')
  i = t.index('</style>'); t = t[:i] + CSS + t[i:]

  SW = ('<div data-yb-slow="1" style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-top:10px">'
        f'<button type="button" role="switch" aria-checked="{{{{ slowOn }}}}" onClick="{{{{ toggleSlow }}}}" style="all:unset;cursor:pointer;display:inline-flex;align-items:center;gap:8px;height:36px;padding:0 6px 0 12px;border-radius:999px;background:rgba(255,255,255,.85);box-shadow:inset 0 0 0 1px #DAD4E6;{A};font-weight:700;font-size:14px;color:#17142B">Take it slow'
        '<span aria-hidden="true" style="width:34px;height:22px;border-radius:999px;background:{{ swBg }};position:relative;display:inline-block"><span style="position:absolute;top:2px;left:{{ swX }};width:18px;height:18px;border-radius:50%;background:#fff;box-shadow:0 1px 2px rgba(0,0,0,.2)"></span></span></button>'
        f'<sc-if value="{{{{ slowOn }}}}" hint-placeholder-val="{{{{ false }}}}"><button type="button" onClick="{{{{ toggleMusic }}}}" aria-pressed="{{{{ musicOn }}}}" style="all:unset;cursor:pointer;display:inline-flex;align-items:center;gap:6px;height:36px;padding:0 14px;border-radius:999px;background:{{{{ muBg }}}};color:{{{{ muFg }}}};{A};font-weight:700;font-size:14px">'
        '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18V5l11-2v13"></path><circle cx="6" cy="18" r="3"></circle><circle cx="17" cy="16" r="3"></circle></svg>{{ muLabel }}</button></sc-if></div>')
  t = one(t, 'A low score isn’t a report card. Lots of things shape a year.</div>', 'A low score isn’t a report card. Lots of things shape a year.</div>' + SW)
  t = one(t, '<div style="position:absolute;left:0;right:0;top:206px;bottom:104px;overflow-y:auto;', '<div style="position:absolute;left:0;right:0;top:252px;bottom:104px;overflow-y:auto;')  # room for the switch

  CALM = f'<sc-if value="{{{{ slowOn }}}}" hint-placeholder-val="{{{{ false }}}}"><div style="{S};font-size:19px;line-height:1.3;text-align:center;color:#3C3752;animation:yb-fadein .8s ease-out">{{{{ calm }}}}</div></sc-if>'
  t = one(t, '>How satisfied do you feel with this part of life right now?</div>', '>How satisfied do you feel with this part of life right now?</div>' + CALM)

  OV = ('<sc-if value="{{ breathing }}" hint-placeholder-val="{{ false }}"><div style="position:absolute;inset:0;z-index:50;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:28px;padding:32px;'
        'background:rgba(250,247,240,.9);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);animation:yb-fadein .6s ease-out">'
        '<div aria-hidden="true" class="yb-breath" style="width:190px;height:190px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#FFD3EC,#B69CFF 55%,#4CC2FF);opacity:.85"></div>'
        f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px;text-align:center"><span style="{S};font-size:30px;line-height:1.15">Breathe in as it grows,<br>out as it shrinks.</span>'
        f'<span style="{A};font-size:15px;color:#4A4560">Two slow breaths, then your petals.</span></div>'
        f'<button type="button" onClick="{{{{ skipBreath }}}}" style="all:unset;cursor:pointer;height:44px;padding:0 22px;border-radius:999px;background:#fff;box-shadow:inset 0 0 0 1.5px #17142B;{A};font-weight:700;font-size:16px">Skip</button></div></sc-if>')
  end = t.rindex('</x-dc>'); k = t.rindex('</div>', 0, end)
  t = t[:k] + OV + t[k:]

  MUSIC = ("const MU=(typeof window!=='undefined')?(window.__ybMusic||(window.__ybMusic={on:false,ctx:null,g:null,os:[],"
           "toggle(){if(this.on){const g=this.g,c=this.ctx;this.on=false;try{g.gain.setTargetAtTime(0,c.currentTime,.6);const os=this.os;setTimeout(()=>{os.forEach(o=>{try{o.stop()}catch(e){}});},2500);}catch(e){}this.os=[];return;}"
           "try{const C=window.AudioContext||window.webkitAudioContext;const c=this.ctx||(this.ctx=new C());c.resume&&c.resume();const g=c.createGain();g.gain.value=0;const f=c.createBiquadFilter();f.type='lowpass';f.frequency.value=900;g.connect(c.destination);f.connect(g);"
           "const os=[];[[220,.5],[277.18,.32],[329.63,.3],[440,.12],[493.88,.08]].forEach(([fr,a],n)=>{const o=c.createOscillator();o.type=n<3?'sine':'triangle';o.frequency.value=fr;o.detune.value=(n%2?4:-4);const og=c.createGain();og.gain.value=a;"
           "const l=c.createOscillator();l.frequency.value=.05+n*.03;const lg=c.createGain();lg.gain.value=a*.5;l.connect(lg);lg.connect(og.gain);o.connect(og);og.connect(f);o.start();l.start();os.push(o,l);});"
           "g.gain.setTargetAtTime(.07,c.currentTime,1.5);this.g=g;this.os=os;this.on=true;}catch(e){this.on=false;}}})):{on:false,toggle(){}};")
  LOGIC = (MUSIC +
           "const slow=s.slow===undefined?!!(G&&G.slow):s.slow;"
           "const CALM=['Think about the last few months, not just today.','There’s no right number. Just yours.','Notice the first number that comes to mind.','Small moments count here too.','It’s fine if this one feels mixed.','You can come back to any petal.','Let your seeds jog your memory.','Whatever you pick is enough for now.'];"
           "const toggleSlow=()=>{const n=!slow;if(G)G.slow=n;if(!n&&MU.on)MU.toggle();this.setState({slow:n,br:n?'on':'done'});"
           "if(n){clearTimeout(this._bt);this._bt=setTimeout(()=>{if((this.state||{}).br==='on')this.setState({br:'done'});},16000);}};"
           "const brOn=slow&&(s.br==='on'||s.br===undefined);if(brOn&&s.br===undefined&&!this._bt){this._bt=setTimeout(()=>{this.setState({br:'done'});},16000);}")
  RET = ("slowOn:slow,swBg:slow?'#2445FF':'#DAD4E6',swX:slow?'14px':'2px',toggleSlow:toggleSlow,"
         "musicOn:!!MU.on,muLabel:MU.on?'Pause music':'Play soft music',muBg:MU.on?'#17142B':'#fff',muFg:MU.on?'#fff':'#17142B',"
         "toggleMusic:()=>{MU.toggle();this.setState({mu:!!MU.on});},calm:CALM[i%CALM.length],breathing:brOn,skipBreath:()=>{clearTimeout(this._bt);this.setState({br:'done'});},")
  t = one(t, "const done=A.filter(a=>sc[a.k]).length;return {name:cur.n,", "const done=A.filter(a=>sc[a.k]).length;" + LOGIC + "return {" + RET + "name:cur.n,")
  open(p, 'w').write(t); print(b + ': Take it slow added')

for b in ('WheelCheckIn', 'DecWheel', 'DecWheelNew'):
    run(b)
