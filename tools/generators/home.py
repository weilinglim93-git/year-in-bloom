from common import *
from home_parts import wheel, seed, BAR, LOGIC
COLLECT={'Home':'HomeC.dc.html','Seeds':'Seeds.dc.html','Wheel':'Wheel.dc.html','Recap':'RecapTab.dc.html'}
DEC={'Home':'DecHome.dc.html','Seeds':'Seeds.dc.html','Wheel':'Wheel.dc.html','Recap':'RecapDone.dc.html'}
JAN={'Home':'JanHome.dc.html','Seeds':'Seeds.dc.html','Wheel':'Wheel.dc.html','Recap':'PastYears.dc.html'}
def top(pill,col=INK):
    av=f'<a href="Settings.dc.html" aria-label="Settings" style="width:36px;height:36px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:conic-gradient(from 200deg,#FFB3DA,#BFE3FF,#D8F5DF,#FFF1A8,#FFB3DA);color:{INK};{BODY};font-weight:800;font-size:15px;text-decoration:none;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.9)">J</a>'
    return f'<div style="position:absolute;left:24px;right:20px;top:20px;display:flex;align-items:center;gap:10px">{wordmark()}<span style="margin-left:auto;{BODY};font-weight:700;font-size:13px;background:{col};color:#fff;padding:5px 10px;border-radius:999px">{pill}</span>{av}</div>'
def hero(theme,hi,h1,sub,bottom,art=None,var=0):
    art=art or f'<div style="position:absolute;right:14px;top:12px;width:104px" class="yb-breathe">{BQ}</div>'
    hi_html=f'<div style="{SERIF};font-style:italic;font-size:24px;line-height:1">{hi}</div>' if hi else ''
    return f'''<div style="position:absolute;left:16px;right:16px;top:66px;height:262px;border-radius:30px;overflow:hidden">{theme_bg(theme,var,44)}{petals(PETALS[theme],6,9)}
{art}
<div style="position:absolute;left:20px;top:22px;width:216px;display:flex;flex-direction:column;gap:6px">{hi_html}<h1 style="margin:0;{DISP};font-size:26px;line-height:1.02;font-weight:900">{h1}</h1><div style="{BODY};font-weight:500;font-size:15px;line-height:1.3;width:320px;white-space:nowrap">{sub}</div></div>
{bottom}</div>'''
ARROW=f'<svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"></path></svg>'
def linkbar(label,href,pos='left:14px;right:14px'):
    return f'<a href="{href}" class="yb-btn" style="position:absolute;{pos};bottom:14px;height:62px;display:flex;align-items:center;justify-content:space-between;background:rgba(255,255,255,.92);border-radius:22px;padding:0 18px 0 18px;color:{INK};text-decoration:none;{BODY};font-weight:700;font-size:18px">{label}{ARROW}</a>'
def head(t,link,href='#'):
    l=f'<a href="{href}" style="{BODY};font-weight:600;font-size:15px;color:{COB};text-decoration:none">{link}</a>' if link else ''
    return f'<div style="display:flex;justify-content:space-between;align-items:baseline"><h2 style="margin:0;{BODY};font-weight:800;font-size:19px">{t}</h2>{l}</div>'
def col(t,inner):
    return f'<div style="position:absolute;left:20px;right:20px;top:{t}px;display:flex;flex-direction:column;gap:10px">{inner}</div>'
def out(name,title,inner,logic='renderVals() { return {}; }',bg=PAPER):
    open(f'out/project/{name}.dc.html','w').write(page(title,phone(inner,bg),logic=logic))

# Feb-Nov: capture + recent memories
seeds4=seed('makan','Penang food trip','Food · Oct',-1)+seed('work','Said yes to the new role','Work & study · Sep',1)+seed('family',"Ah Ma’s 90th birthday",'Family · Aug',-1)+seed('growth','Tough week, still standing','Personal growth · Jul',1)
out('HomeC','Home, Feb to Nov',top('2026')+hero('spring','Hi Jun,','What’s<br>blooming or glooming?','The highs, the lows, the in-betweens.',BAR)
    +col(344,head('Lately','All seeds','Seeds.dc.html')+seeds4)+tabbar('Home',links=COLLECT),LOGIC)

# December: reflection first, capture still there
dec_bar=BAR.replace('position:absolute;left:14px;right:14px;bottom:14px;','position:absolute;left:20px;right:20px;top:344px;box-shadow:0 1px 0 rgba(23,20,43,.06);').replace('background:rgba(255,255,255,.92)','background:#fff').replace('A few words…','Anything else to plant?').replace("What's blooming or glooming? A few words","Anything else to plant? A few words")
out('DecHome','Home, December',top('December',COB)+hero('winter','Hi Jun,','Time to wrap<br>2026.','Your words, your seeds, one recap.',linkbar('Wrap my year','DecWords.dc.html'))
    +dec_bar+col(428,head('Lately','All seeds','Seeds.dc.html')+seed('makan','Penang food trip','Food · Oct',-1)+seed('work','Said yes to the new role','Work & study · Sep',1)+seed('family',"Ah Ma’s 90th birthday",'Family · Aug',-1))
    +tabbar('Home',links=DEC),LOGIC,'#F4F6FC')

# January: wrap last year or start fresh
jan_bottom=linkbar('Wrap last year','DecWords.dc.html','left:14px;right:179px').replace('font-size:18px">','font-size:17px">')+linkbar('Start fresh','NewYearHome.dc.html','left:179px;right:14px').replace('background:rgba(255,255,255,.92)',f'background:{INK}').replace(f'color:{INK};text-decoration',f'color:#fff;text-decoration').replace('font-size:18px">','font-size:17px">')
out('JanHome','Home, January',top('January',GRN)+hero('spring','Hi Jun,','Hello,<br>2027.','Wrap last year, or start fresh.',jan_bottom,var=1)
    +col(344,f'<p style="margin:0 0 6px;{BODY};font-size:16px;line-height:1.4">No rush. You can wrap 2026 any time, from Recap.</p>'+head('End of 2026','All seeds','Seeds.dc.html')+seed('friends','Countdown at Marina Bay','Friends · Dec',-1)+seed('rest','Slow Christmas at home','Fun & leisure · Dec',1))
    +tabbar('Home',links=JAN))

# Recap tab, Feb-Nov: recap opens 1 Dec + looking ahead
out('RecapTab','Recap tab, Feb to Nov',top('2026')+hero('winter','','Your 2026<br>recap','Blooms on 1 Dec. Keep planting.',linkbar('See a sample','RecapA.dc.html'))
    +col(344,head('Looking ahead','')+seed('travel','A word for 2027','Pick one word to grow toward',0)+'<div style="height:8px"></div>'+head('Past years','')+seed('faith','2025, wrapped','Play recap any time',0))
    +tabbar('Recap',links=COLLECT))
