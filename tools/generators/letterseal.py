"""LetterSeal: the moment after "Seal my hopes". The letter slides into an envelope,
the flap closes and the wax seal (the mark, from LogoPlaces) stamps it shut.
Also points DecAhead's seal button here and adds the board to canvas.json.
Usage: python3 letterseal.py <boards_dir>"""
import sys, os, json
from common import *
from app import page, phone
from logob11 import g1_bal as M, IVORY
from logob10 import tile
D = sys.argv[1] if len(sys.argv) > 1 else 'stage/project'
GREY = '#5C5670'

seal = (f'''<div style="position:relative;width:84px;height:84px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FF7CC6,{PINK} 55%,#D92E8D);'''
        f'''box-shadow:0 6px 16px rgba(217,46,141,.35),inset 0 0 0 5px rgba(255,255,255,.18);display:flex;align-items:center;justify-content:center">'''
        f'''{tile(lambda: M(bg='none', ink=IVORY, accent=COB, small=True), 64, '50%')}</div>''')

CSS_ANIM = '''
@keyframes ls-in{0%,12%{transform:translateY(-250px)}55%,100%{transform:translateY(14px)}}
@keyframes ls-flap{0%,58%{transform:rotateX(180deg);z-index:0}74%{transform:rotateX(90deg);z-index:0}74.5%{z-index:3}90%,100%{transform:rotateX(0deg);z-index:3}}
@keyframes ls-seal{0%,70%{opacity:0;transform:scale(1.9) rotate(-14deg)}84%{opacity:1;transform:scale(.92) rotate(3deg)}92%{transform:scale(1.04) rotate(-1deg)}100%{opacity:1;transform:scale(1) rotate(0)}}
@keyframes ls-text{0%,76%{opacity:0;transform:translateY(10px)}100%{opacity:1;transform:translateY(0)}}
.ls-letter{animation:ls-in 2.4s ease-in-out both}
.ls-flap{transform-origin:50% 0;animation:ls-flap 2.4s linear both;backface-visibility:visible}
.ls-seal{animation:ls-seal 3.2s ease-out both}
.ls-text{animation:ls-text 4s ease-out both}
@media (prefers-reduced-motion:reduce){.ls-letter,.ls-flap,.ls-seal,.ls-text{animation:none}}
'''

W, EH = 300, 196   # envelope width, height
X = (390 - W) // 2
TOP = 250
inner = f'''{theme_bg('winter', 1, 50)}
<div style="position:absolute;left:{X}px;top:{TOP}px;width:{W}px;height:{EH}px;perspective:900px">
<div style="position:absolute;inset:0;border-radius:16px;background:#F3EBDD;box-shadow:0 16px 36px rgba(23,20,43,.14)"></div>
<div class="ls-letter" style="position:absolute;z-index:1;left:16px;right:16px;top:12px;height:{EH-30}px;border-radius:10px;background:#FFFDF8;box-shadow:0 2px 8px rgba(23,20,43,.08);padding:18px 18px 0;box-sizing:border-box;display:flex;flex-direction:column;gap:8px;overflow:hidden">
<span style="{SERIF};font-style:italic;font-size:20px;line-height:1.1">Dear next-December me,</span>
<span style="{SERIF};font-style:italic;font-size:16px;line-height:1.3;color:#3C3752;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden">{{{{ preview }}}}</span></div>
<svg viewBox="0 0 {W} {EH}" aria-hidden="true" style="position:absolute;inset:0;z-index:2;width:100%;height:100%;overflow:visible"><path d="M0 16 Q0 {EH} 16 {EH} L{W-16} {EH} Q{W} {EH} {W} {EH-16} L{W} 16 L{W//2} {EH//2+18} Z" fill="#FBF4E8"></path><path d="M0 {EH-8} L{W//2-20} {EH//2+6} M{W} {EH-8} L{W//2+20} {EH//2+6}" stroke="rgba(23,20,43,.08)" stroke-width="1.5" fill="none"></path></svg>
<svg class="ls-flap" viewBox="0 0 {W} {EH//2+30}" aria-hidden="true" style="position:absolute;left:0;top:0;width:{W}px;height:{EH//2+30}px;overflow:visible"><path d="M10 0 L{W-10} 0 Q{W} 0 {W} 10 L{W} 18 L{W//2+10} {EH//2+24} Q{W//2} {EH//2+32} {W//2-10} {EH//2+24} L0 18 L0 10 Q0 0 10 0 Z" fill="#EFE3CF"></path></svg>
<div class="ls-seal" style="position:absolute;z-index:4;left:{W//2-42}px;top:{EH//2-14}px">{seal}</div>
</div>
<div class="ls-text" style="position:absolute;left:32px;right:32px;top:{TOP+EH+52}px;display:flex;flex-direction:column;align-items:center;gap:8px;text-align:center">
<span style="{SERIF};font-size:40px;line-height:1">Sealed till next <i>December.</i></span>
<span style="{BODY};font-size:16px;line-height:1.45;color:{GREY}">{{{{ inside }}}} It opens at your 2027 wrap.</span></div>
<a href="RecapDone.dc.html" class="yb-btn ls-text" style="position:absolute;left:24px;right:24px;bottom:34px;display:block;text-align:center;background:{INK};color:#fff;{BODY};font-weight:700;font-size:18px;padding:18px;border-radius:999px;text-decoration:none">Continue</a>'''

LOGIC = ('renderVals(){const G=(typeof YIB!==\'undefined\'&&YIB&&YIB.live)?YIB:null;'
         'const n=G?Object.values(G.hopes||{}).filter(x=>(x||\'\').trim()).length:6;'
         'const lt=G?(G.letter||\'\').trim():\'I hope you went for more swims, called home more, and stopped apologising for resting.\';'
         'const hp=n===1?\'1 hope\':n+\' hopes\';'
         'const inside=lt&&n?\'Your letter and \'+hp+\' are inside.\':lt?\'Your letter is inside.\':n?\'Your \'+hp+(n===1?\' is\':\' are\')+\' inside.\':\'\';'
         'return {preview:lt||\'Your hopes for 2027, kept safe.\',inside:inside};}')

html = page('Plant 2027: sealed', phone(inner, '#EEF2FF'), logic=LOGIC)
a = 'input::placeholder{color:rgba(23,20,43,.38)}\n</style>'
assert html.count(a) == 1; html = html.replace(a, 'input::placeholder{color:rgba(23,20,43,.38)}' + CSS_ANIM + '</style>')
open(os.path.join(D, 'LetterSeal.dc.html'), 'w').write(html); print('LetterSeal written')

# DecAhead: the seal button goes to the sealing moment (the prototype skips it when nothing was written)
p = os.path.join(D, 'DecAhead.dc.html'); s = open(p).read()
old = '<a href="RecapDone.dc.html" class="yb-btn" style="display:block;text-align:center;background:#17142B;color:#fff;font-family:\'Archivo\',sans-serif;font-weight:700;font-size:18px;padding:18px;border-radius:999px;text-decoration:none;">{{ seal }}'
if old in s:
    s = s.replace(old, old.replace('RecapDone.dc.html', 'LetterSeal.dc.html')); open(p, 'w').write(s); print('DecAhead points to LetterSeal')
else: print('DecAhead already done')

cj = os.path.join(D, 'canvas.json'); c = json.load(open(cj))
if 'LetterSeal.dc.html' not in c['boards']:
    da = c['boards']['DecAhead.dc.html']; nb = dict(da); nb['title'] = 'Plant 2027: sealed'
    nb['x'] = max(v['x'] for v in c['boards'].values() if v.get('y') == da['y']) + 470
    c['boards']['LetterSeal.dc.html'] = nb
    if 'LetterSeal.dc.html' not in c['order']: c['order'].insert(c['order'].index('DecAhead.dc.html') + 1 if 'DecAhead.dc.html' in c['order'] else len(c['order']), 'LetterSeal.dc.html')
    json.dump(c, open(cj, 'w'), separators=(',', ':'), ensure_ascii=False); print('canvas.json: added LetterSeal')
