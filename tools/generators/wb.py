from common import *
from home_parts import wheel
def welcome(bg_html, title, points, cta, href, base, sub=''):
  return f'''{bg_html}
<div aria-hidden="true" class="yb-float" style="position:absolute;left:-60px;top:40px;width:200px;opacity:.85">{gflower('100%',YEL,.42)}</div>
<div aria-hidden="true" class="yb-float" style="position:absolute;right:-70px;top:300px;width:220px;opacity:.8;animation-delay:-2.5s">{gflower('100%','#FFB3D9',.38)}</div>
<div style="position:absolute;left:24px;right:24px;top:28px;display:flex;justify-content:space-between;align-items:center">{wordmark()}</div>
<div style="position:absolute;left:50%;top:104px;width:310px;height:310px;margin-left:-155px;border-radius:50%;background:rgba(255,255,255,.16);border:1.5px solid rgba(255,255,255,.8);box-shadow:inset 0 0 40px rgba(255,255,255,.5),0 24px 60px rgba(40,70,20,.2);backdrop-filter:blur(6px);display:flex;align-items:center;justify-content:center"><div class="yb-breathe" style="width:186px">{BQ}</div></div>
<div style="position:absolute;right:44px;top:110px">{stk('love',size=48,rot=12)}</div>
<div style="position:absolute;left:16px;right:16px;bottom:16px;border-radius:32px;background:rgba(255,255,255,.62);backdrop-filter:blur(18px);border:1.5px solid rgba(255,255,255,.85);padding:26px 22px 22px;display:flex;flex-direction:column;gap:14px">
<h1 style="margin:0;{SERIF};font-size:46px;line-height:1;font-weight:400">{title}</h1>
{f'<p style="margin:0;{BODY};font-size:18px;line-height:26px">{sub}</p>' if sub else ''}<div style="display:flex;flex-direction:column;gap:10px">{"".join(f'<div style="display:flex;align-items:center;gap:12px;{BODY};font-size:17px;line-height:22px">{ic}<span><b style="font-weight:800">{a}</b> {b}</span></div>' for ic,a,b in points)}</div>
<a href="{href}" class="yb-btn" style="margin-top:6px;text-align:center;background:{INK};color:#fff;{BODY};font-weight:700;font-size:18px;padding:18px;border-radius:999px;text-decoration:none">{cta}</a>
<div style="{BODY};font-size:15px;text-align:center">Free. No sign-up. Stays on your phone.</div></div>'''

MW=f'<span style="width:32px;height:32px;display:flex;align-items:center;justify-content:center;flex:none">{wheel(30)}</span>'
PINKW='<span style="font-style:italic">in <span style="color:#D81B84">bloom</span>.</span>'
meadow=f"""{grad('meadow',60)}
<div aria-hidden="true" class="yb-float" style="position:absolute;left:-60px;top:40px;width:200px;opacity:.85">{gflower('100%',YEL,.42)}</div>
<div aria-hidden="true" class="yb-float" style="position:absolute;right:-70px;top:300px;width:220px;opacity:.8;animation-delay:-2.5s">{gflower('100%','#FFB3D9',.38)}</div>"""
winter=f"""{theme_bg('winter',0,55)}{petals(PETALS['winter'],7,4)}
<div aria-hidden="true" class="yb-float" style="position:absolute;left:-60px;top:40px;width:200px;opacity:.8">{gflower('100%','#FFFFFF',.5)}</div>
<div aria-hidden="true" class="yb-float" style="position:absolute;right:-70px;top:300px;width:220px;opacity:.7;animation-delay:-2.5s">{gflower('100%','#CFE4FF',.45)}</div>"""
spring=f"""{theme_bg('spring',1,55)}{petals(PETALS['spring'],7,6)}
<div aria-hidden="true" class="yb-float" style="position:absolute;left:-60px;top:40px;width:200px;opacity:.85">{gflower('100%','#D8F5DF',.5)}</div>
<div aria-hidden="true" class="yb-float" style="position:absolute;right:-70px;top:300px;width:220px;opacity:.8;animation-delay:-2.5s">{gflower('100%',YEL,.42)}</div>"""
SPARK=sticker('faith','tri',LIL,size=32)
W=[('WelcomeB','Welcome, Feb to Nov',meadow,'Your year, '+PINKW,[(stk('growth',size=32),'Plant','the highs, lows and in‑betweens'),(MW,'Explore','your Wheel of Life'),(SPARK,'Bloom','into a recap every December')],'Start planning','Name.dc.html','#A9CF8E'),
('DecWelcome','Welcome, December',winter,'Your 2026, '+PINKW,[(stk('rest',size=32),'Wrap','2026 in words'),(stk('friends',size=32),'Look back','at your key moments,'),(SPARK,'Celebrate','your blooms and glooms')],'Wrap my year','NameDec.dc.html','#EEF3FF'),
('JanWelcome','Welcome, January',spring,'Your 2027, '+PINKW,[(stk('growth',size=32),'Start','2027'),(stk('rest',size=32),'Or choose to wrap','2026'),(MW,'Explore','your Wheel of Life')],'Start planning','NameJan.dc.html','#FBF8EC')]
for nm,ttl,bg,t,pts,cta,href,base,*rest in W:
    open(f'out/project/{nm}.dc.html','w').write(page(ttl,phone(welcome(bg,t,pts,cta,href,base,*rest),base)))
