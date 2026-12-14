from common import *
from home_parts import wheel, seed, BAR, LOGIC
import json

GREY = '#4A4560'
HAIR = 'rgba(23,20,43,.08)'
COLLECT = {'Home': 'HomeC.dc.html', 'Seeds': 'Seeds.dc.html', 'Wheel': 'Wheel.dc.html', 'Recap': 'RecapTab.dc.html'}
DEC = {'Home': 'DecHome.dc.html', 'Seeds': 'Seeds.dc.html', 'Wheel': 'Wheel.dc.html', 'Recap': 'RecapDone.dc.html'}
JAN = {'Home': 'JanHome.dc.html', 'Seeds': 'Seeds.dc.html', 'Wheel': 'Wheel.dc.html', 'Recap': 'PastYears.dc.html'}
EMPTY = 'renderVals() { return {}; }'


def out(name, title, inner, logic=EMPTY, bg=PAPER):
    open(f'out/project/{name}.dc.html', 'w').write(page(title, phone(inner, bg), logic=logic))


def chev(d='M15 6l-6 6 6 6', s=22, w=2.2):
    return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"><path d="{d}"></path></svg>'


RIGHT = 'M9 6l6 6-6 6'
ARROW = 'M4 12h15M13 6l6 6-6 6'
CLOSE = 'M6 6l12 12M18 6L6 18'
SEARCH = 'M10.5 4a6.5 6.5 0 1 0 0 13a6.5 6.5 0 1 0 0-13M15.5 15.5L20 20'
PLUS = 'M12 5v14M5 12h14'


def avatar(letter='W', href='Settings.dc.html'):
    return f'<a href="{href}" aria-label="Settings" style="width:36px;height:36px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:conic-gradient(from 200deg,#FFB3DA,#BFE3FF,#D8F5DF,#FFF1A8,#FFB3DA);color:{INK};{BODY};font-weight:800;font-size:15px;text-decoration:none;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.9)">{letter}</a>'


def top(pill, col=INK, letter='W'):
    return f'<div style="position:absolute;left:24px;right:20px;top:20px;display:flex;align-items:center;gap:10px">{wordmark()}<span style="margin-left:auto;{BODY};font-weight:700;font-size:13px;background:{col};color:#fff;padding:5px 10px;border-radius:999px">{pill}</span>{avatar(letter)}</div>'


def hero(theme, hi, h1, sub, bottom, art=None, var=0, h=262):
    art = art or f'<div style="position:absolute;right:14px;top:12px;width:104px" class="yb-breathe">{BQ}</div>'
    hi_html = f'<div style="{SERIF};font-style:italic;font-size:24px;line-height:1">{hi}</div>' if hi else ''
    return f'''<div style="position:absolute;left:16px;right:16px;top:66px;height:{h}px;border-radius:30px;overflow:hidden">{theme_bg(theme,var,44)}{petals(PETALS[theme],6,9)}
{art}
<div style="position:absolute;left:20px;top:22px;width:216px;display:flex;flex-direction:column;gap:6px">{hi_html}<h1 style="margin:0;{DISP};font-size:26px;line-height:1.02;font-weight:900">{h1}</h1><div style="{BODY};font-weight:500;font-size:15px;line-height:1.3;width:320px;white-space:nowrap">{sub}</div></div>
{bottom}</div>'''


def linkbar(label, href, pos='left:14px;right:14px', dark=False, size=18):
    bg, fg = (INK, '#fff') if dark else ('rgba(255,255,255,.92)', INK)
    return f'<a href="{href}" class="yb-btn" style="position:absolute;{pos};bottom:14px;height:62px;display:flex;align-items:center;justify-content:space-between;background:{bg};border-radius:22px;padding:0 18px;color:{fg};text-decoration:none;{BODY};font-weight:700;font-size:{size}px">{label}{chev(ARROW,28,2.4)}</a>'


def head(t, link='', href='#'):
    l = f'<a href="{href}" style="{BODY};font-weight:600;font-size:15px;color:{COB};text-decoration:none">{link}</a>' if link else ''
    return f'<div style="display:flex;justify-content:space-between;align-items:baseline"><h2 style="margin:0;{BODY};font-weight:800;font-size:19px">{t}</h2>{l}</div>'


def col(t, inner, gap=10, lr=20):
    return f'<div style="position:absolute;left:{lr}px;right:{lr}px;top:{t}px;display:flex;flex-direction:column;gap:{gap}px">{inner}</div>'


def btn(label, href='#', dark=True, extra=''):
    bg, fg = (INK, '#fff') if dark else ('#fff', INK)
    return f'<a href="{href}" class="yb-btn" style="display:block;text-align:center;background:{bg};color:{fg};{BODY};font-weight:700;font-size:18px;padding:18px;border-radius:999px;text-decoration:none;{extra}">{label}</a>'


def textlink(label, href='#', color=INK, size=16):
    return f'<a href="{href}" style="align-self:center;{BODY};font-weight:600;font-size:{size}px;color:{color};padding:10px;text-decoration:none">{label}</a>'


def subhead(title, back='HomeC.dc.html', right='', close=False):
    icon = chev(CLOSE, 20) if close else chev()
    lab = 'Close' if close else 'Back'
    return f'<div style="position:absolute;left:16px;right:16px;top:18px;height:44px;display:flex;align-items:center;justify-content:space-between"><a href="{back}" aria-label="{lab}" style="width:44px;height:44px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;color:{INK}">{icon}</a><span style="{BODY};font-weight:700;font-size:16px">{title}</span><span style="min-width:44px;display:flex;justify-content:flex-end">{right}</span></div>'


def big(t, sub='', top_=84, lr=24):
    s = f'<div style="{BODY};font-size:16px;line-height:1.4;color:{INK}">{sub}</div>' if sub else ''
    return f'<div style="position:absolute;left:{lr}px;right:{lr}px;top:{top_}px;display:flex;flex-direction:column;gap:8px"><h1 style="margin:0;{DISP};font-size:30px;line-height:1.05;font-weight:900">{t}</h1>{s}</div>'


def ptint(h, a=.2):
    h = h.lstrip('#'); r, g, b = [int(h[i:i+2], 16) for i in (0, 2, 4)]
    return '#%02X%02X%02X' % tuple(round(255 - (255 - v) * a) for v in (r, g, b))


def pchip(label, on=False, col='#A49DB5'):
    # same chip as "Make it yours": a small petal-colour dot, no icon
    dot = f'<span aria-hidden="true" style="width:9px;height:9px;border-radius:50%;flex:none;background:{col if on else "transparent"};box-shadow:inset 0 0 0 1.5px {col}"></span>'
    st = (f'background:{ptint(col)};color:{INK};font-weight:700;box-shadow:inset 0 0 0 1.5px {col}' if on
          else f'background:transparent;color:#5C5670;font-weight:500;box-shadow:inset 0 0 0 1px #DAD4E6')
    return f'<span style="display:inline-flex;align-items:center;gap:6px;height:36px;padding:0 14px 0 12px;border-radius:999px;{BODY};font-size:15px;white-space:nowrap;{st}">{dot}{label}</span>'


def chip(label, on=False, k=None, size=15):
    if k:
        return pchip(label, on, {c[0]: c[3] for c in CATS}[k])
    if on:
        return f'<span style="display:inline-flex;align-items:center;gap:6px;height:40px;padding:0 14px;border-radius:999px;background:{INK};color:#fff;{BODY};font-weight:700;font-size:{size}px;white-space:nowrap">{label}</span>'
    return f'<span style="display:inline-flex;align-items:center;gap:6px;height:40px;padding:0 14px;border-radius:999px;background:#fff;box-shadow:inset 0 0 0 1.5px {HAIR};{BODY};font-weight:600;font-size:{size}px;white-space:nowrap">{label}</span>'



def group(rows):
    out_ = ''
    for i, r in enumerate(rows):
        sep = '' if i == len(rows) - 1 else f'<span style="position:absolute;left:16px;right:0;bottom:0;height:1px;background:{HAIR}"></span>'
        out_ += f'<div style="position:relative">{r}{sep}</div>'
    return f'<div style="background:#fff;border-radius:22px;overflow:hidden">{out_}</div>'


def row(label, value='', href='#', danger=False, lead='', sub=''):
    c = '#C4123A' if danger else INK
    v = f'<span style="{BODY};font-size:15px;color:{GREY}">{value}</span>' if value else ''
    s = f'<span style="{BODY};font-size:14px;color:{GREY}">{sub}</span>' if sub else ''
    return f'<a href="{href}" style="display:flex;align-items:center;gap:12px;min-height:54px;padding:8px 14px 8px 16px;text-decoration:none;color:{c}">{lead}<span style="flex:1;display:flex;flex-direction:column;gap:1px"><span style="{BODY};font-weight:600;font-size:16px">{label}</span>{s}</span>{v}<span style="color:{GREY}">{chev(RIGHT,18)}</span></a>'


def toggle(on=True):
    return f'<span aria-hidden="true" style="width:46px;height:28px;border-radius:999px;background:{GRN if on else "#D9D5E2"};position:relative;flex:none"><span style="position:absolute;top:3px;{"right" if on else "left"}:3px;width:22px;height:22px;border-radius:50%;background:#fff;box-shadow:0 1px 2px rgba(0,0,0,.2)"></span></span>'


def trow(label, on=True, sub=''):
    s = f'<span style="{BODY};font-size:14px;color:{GREY}">{sub}</span>' if sub else ''
    return f'<div role="switch" aria-checked="{"true" if on else "false"}" style="display:flex;align-items:center;gap:12px;min-height:54px;padding:8px 14px 8px 16px"><span style="flex:1;display:flex;flex-direction:column;gap:1px"><span style="{BODY};font-weight:600;font-size:16px">{label}</span>{s}</span>{toggle(on)}</div>'


def sheet(inner, h=420, dim=True, under=''):
    d = f'<div style="position:absolute;inset:0;background:rgba(23,20,43,.32)"></div>' if dim else ''
    return f'{under}{d}<div class="yb-rise" style="position:absolute;left:0;right:0;bottom:0;height:{h}px;background:{PAPER};border-radius:30px 30px 0 0;padding:12px 24px 30px;box-sizing:border-box;display:flex;flex-direction:column;gap:14px"><span style="align-self:center;width:40px;height:5px;border-radius:999px;background:#D9D5E2"></span>{inner}</div>'


def mrow(k, text, meta, href='SeedEdit.dc.html', last=False):
    sep = '' if last else f'<span style="position:absolute;left:62px;right:0;bottom:0;height:1px;background:{HAIR}"></span>'
    return f'<a href="{href}" style="position:relative;display:flex;align-items:center;gap:14px;padding:10px 0;text-decoration:none;color:{INK}">{stk(k,size=44)}<span style="display:flex;flex-direction:column;gap:1px;min-width:0"><span style="{SERIF};font-style:italic;font-size:22px;line-height:1.15">{text}</span><span style="{BODY};font-weight:600;font-size:14px">{meta}</span></span>{sep}</a>'


def nrow(text, meta, href='SeedEdit.dc.html', last=False):
    """memory with no category: a small seed dot instead of a sticker"""
    sep = '' if last else f'<span style="position:absolute;left:62px;right:0;bottom:0;height:1px;background:{HAIR}"></span>'
    dot = f'<span style="width:44px;height:44px;flex:none;display:flex;align-items:center;justify-content:center"><span style="width:16px;height:22px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;background:#C9BFA8"></span></span>'
    return f'<a href="{href}" style="position:relative;display:flex;align-items:center;gap:14px;padding:10px 0;text-decoration:none;color:{INK}">{dot}<span style="display:flex;flex-direction:column;gap:1px;min-width:0"><span style="{SERIF};font-style:italic;font-size:22px;line-height:1.15">{text}</span><span style="{BODY};font-weight:600;font-size:14px">{meta}</span></span>{sep}</a>'


def month(m):
    return f'<div style="{BODY};font-weight:800;font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:{GREY};padding-top:6px">{m}</div>'


SPROUT = f'<svg viewBox="0 0 60 64" aria-hidden="true" style="width:46px;height:50px;overflow:visible"><path d="M30 62 Q29 46 30 34" stroke="#00A95C" stroke-width="3" fill="none" stroke-linecap="round"></path><path d="M30 50 q-12 -8 -18 -2 q8 8 18 2z" fill="#00A95C"></path><g class="yb-bud"><path d="M30 6 C42 14 42 30 30 36 C18 30 18 14 30 6z" fill="#FF48B0" style="mix-blend-mode:multiply"></path></g><path class="yb-twinkle" d="{IC["faith"]}" transform="translate(42 0) scale(.6)" fill="{YEL}"></path></svg>'


def empty(title, sub, cta=''):
    return f'<div style="display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px;padding:26px 10px">{SPROUT}<div style="{BODY};font-weight:800;font-size:18px">{title}</div><div style="{BODY};font-size:15px;line-height:1.4;color:{GREY};max-width:280px">{sub}</div>{cta}</div>'


def tab(active, links=COLLECT):
    return tabbar(active, links=links)


# ---------- Onboarding ----------
NAME_LOGIC = '''renderVals(){const s=this.state||{};const n=s.n==null?'':s.n;return {n:n,greet:n.trim()||'there',type:(e)=>this.setState({n:e.target.value}),ready:!!n.trim(),waiting:!n.trim()};}'''
for nm,ttl,back,dest,th,var,h1,bgc in [('Name','Name, Feb to Nov','WelcomeB','Petals','spring',0,'What’s blooming<br>or glooming?',PAPER),('NameDec','Name, December','DecWelcome','DecHome','winter',0,'Time to wrap<br>2026.','#F4F6FC'),('NameJan','Name, January','JanWelcome','JanHome','spring',1,'Hello,<br>2027.','#FBF8EC')]:
    prev = f'''<div style="position:absolute;left:24px;right:24px;top:300px;display:flex;flex-direction:column;gap:8px"><span style="{BODY};font-weight:700;font-size:13px;letter-spacing:.06em;color:{GREY}">HOW IT LOOKS ON HOME</span>
<div style="position:relative;height:200px;border-radius:26px;overflow:hidden;box-shadow:0 10px 30px rgba(60,50,110,.10)">{theme_bg(th,var,36)}{petals(PETALS[th],4,5)}<div style="position:absolute;right:14px;top:14px;width:92px" class="yb-breathe">{BQ}</div>
<div style="position:absolute;left:18px;top:22px;width:210px;display:flex;flex-direction:column;gap:6px"><div style="{SERIF};font-style:italic;font-size:22px;line-height:1">Hi {{{{ greet }}}},</div><div style="{DISP};font-size:19px;line-height:1.05;font-weight:900">{h1}</div></div></div></div>'''
    out(nm, ttl, f'''<div style="position:absolute;left:0;right:0;top:0;height:260px;overflow:hidden;-webkit-mask-image:linear-gradient(#000 30%,transparent);mask-image:linear-gradient(#000 30%,transparent)">{theme_bg(th,var,50)}</div>
{subhead('', back+'.dc.html')}
{big('What should we<br>call you?', 'You do you, change it anytime :)', 84)}
<div style="position:absolute;left:24px;right:24px;top:206px"><input type="text" value="{{{{ n }}}}" onChange="{{{{ type }}}}" placeholder="First name or nickname" aria-label="First name or nickname" style="all:unset;width:100%;{BODY};font-size:24px;font-weight:600;padding:8px 0 12px;border-bottom:2.5px solid {INK}"></div>
<div style="position:absolute;left:24px;right:24px;bottom:34px;display:flex;flex-direction:column;gap:6px"><sc-if value="{{{{ ready }}}}" hint-placeholder-val="{{{{ false }}}}"><a href="{dest}.dc.html" class="yb-btn" style="display:block;text-align:center;background:{INK};color:#fff;{BODY};font-weight:700;font-size:18px;padding:18px;border-radius:999px;text-decoration:none">Continue</a></sc-if><sc-if value="{{{{ waiting }}}}" hint-placeholder-val="{{{{ true }}}}"><div aria-disabled="true" style="text-align:center;background:#E7E3EF;color:rgba(23,20,43,.55);{BODY};font-weight:700;font-size:18px;padding:18px;border-radius:999px">Continue</div></sc-if></div>''', NAME_LOGIC, bgc)

# ---------- Home ----------
out('HomeEmpty', 'Home, first day', top('2026') + hero('spring', 'Hi Jun,', 'What’s<br>blooming or glooming?', 'The highs, the lows, the in-betweens.', BAR)
    + col(344, head('Lately') + empty('Your first seed goes here', 'A single word is enough. Today, yesterday or months ago.')) + tab('Home'), LOGIC)

saved_bar = BAR.replace('{{ editing }}" hint-placeholder-val="{{ true }}"', '{{ editing }}" hint-placeholder-val="{{ false }}"').replace('{{ done }}" hint-placeholder-val="{{ false }}"', '{{ done }}" hint-placeholder-val="{{ true }}"')
newseed = f'<div class="yb-pop" style="display:flex;align-items:center;gap:14px;background:#fff;border-radius:20px;padding:10px 14px 10px 10px;box-shadow:0 0 0 2px {YEL}"><span style="width:46px;height:46px;flex:none;display:flex;align-items:center;justify-content:center"><span style="width:18px;height:24px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;background:#C9BFA8"></span></span><span style="flex:1;display:flex;flex-direction:column;gap:1px"><span style="{SERIF};font-style:italic;font-size:23px;line-height:1.1">Bubble tea with Mum</span><span style="{BODY};font-weight:600;font-size:14px">Just now</span></span><a href="SeedEdit.dc.html" style="{BODY};font-weight:600;font-size:14px;color:{COB};text-decoration:none;white-space:nowrap">Add details</a></div>'
out('HomeSaved', 'Home, just saved', top('2026') + hero('spring', 'Hi Jun,', 'What’s<br>blooming or glooming?', 'The highs, the lows, the in-betweens.', saved_bar)
    + col(344, head('Lately', 'All seeds', 'Seeds.dc.html') + newseed + seed('makan', 'Penang food trip', 'Food · Oct', -1) + seed('work', 'Said yes to the new role', 'Work & study · Sep', 1) + seed('family', 'Ah Ma’s 90th birthday', 'Family · Aug', -1)) + tab('Home'),
    LOGIC.replace("const ph=s.ph||'';", "const ph=s.ph==null?'done':s.ph;"))

# ---------- Seeds ----------
seed_hdr = f'''<div style="position:absolute;left:24px;right:20px;top:20px;display:flex;align-items:center;gap:10px"><h1 style="margin:0;{DISP};font-size:28px;font-weight:900">Seeds</h1><span style="{BODY};font-size:15px;color:{GREY};margin-top:6px">2026</span><span style="margin-left:auto"></span><a href="CaptureA.dc.html" aria-label="Plant a seed" style="width:40px;height:40px;display:flex;align-items:center;justify-content:center;color:{INK}">{chev(PLUS,26,2.4)}</a>{avatar()}</div>'''


def searchbar(val='', active=False):
    t = f'<span style="{BODY};font-size:17px;font-weight:500;color:{INK}">{val}</span><span style="width:2px;height:20px;background:{COB}" class="yb-breathe"></span>' if val else f'<span style="{BODY};font-size:17px;color:{GREY}">Search your seeds</span>'
    x = f'<span style="margin-left:auto;color:{GREY}">{chev(CLOSE,18)}</span>' if val else ''
    ring = f'box-shadow:inset 0 0 0 2px {COB};' if active else ''
    return f'<div style="height:48px;border-radius:16px;background:#fff;{ring}display:flex;align-items:center;gap:10px;padding:0 14px;color:{GREY}">{chev(SEARCH,20,2)}{t}{x}</div>'


def chiprow(items):
    return f'<div style="display:flex;gap:8px;overflow:hidden;margin-right:-20px">{"".join(items)}</div>'


filters_all = chiprow([chip('All', True), chip('Food', k='makan'), chip('Work', k='work'), chip('Family', k='family'), chip('Friends', k='friends')])
out('Seeds', 'Seeds, populated', seed_hdr + col(70, searchbar() + filters_all + f'''<a href="Wheel.dc.html" style="display:flex;align-items:center;gap:6px;{BODY};font-weight:700;font-size:15px;color:{COB};text-decoration:none;padding:2px 0">See your seeds on the Wheel{chev(RIGHT,16,2.4)}</a><div style="display:flex;flex-direction:column">{month('October')}{mrow('makan','Penang food trip','Food · 12 Oct')}{nrow('Bubble tea with Mum','3 Oct',last=True)}
{month('September')}{mrow('work','Said yes to the new role','Work & study · 3 Sep')}{mrow('growth','Tough week, still standing','Personal growth · 1 Sep',last=True)}
{month('August')}{mrow('family','Ah Ma’s 90th birthday','Family · 24 Aug')}{mrow('friends','Supper with the old gang','Friends · 21 Aug',last=True)}</div>''', 8) + tab('Seeds'))

out('SeedsEmpty', 'Seeds, empty', seed_hdr + col(70, searchbar() + empty('No seeds yet', 'Plant one from Home whenever something stays with you. Big or small, high or low.', f'<a href="HomeEmpty.dc.html" style="{BODY};font-weight:700;font-size:16px;color:{COB};text-decoration:none;padding:8px">Plant your first seed</a>'), 12) + tab('Seeds'))

out('SeedsSearch', 'Seeds, search and filter', seed_hdr + col(70, searchbar('pen', True) + chiprow([chip('All'), chip('Food', True, 'makan'), chip('Work', k='work'), chip('Family', k='family'), chip('Friends', k='friends')]) + f'''<div style="{BODY};font-size:14px;color:{GREY};padding:2px 0">2 seeds in Food match “pen”</div>
<div style="display:flex;flex-direction:column">{mrow('makan','Penang food trip','Food · 12 Oct')}{mrow('makan','Char kway teow in Penang, again','Food · 13 Oct',last=True)}</div>
<div style="display:flex;gap:18px"><a href="WheelPetal.dc.html" style="{BODY};font-weight:700;font-size:15px;color:{COB};text-decoration:none;padding:6px 0">See Food on your Wheel</a><a href="Seeds.dc.html" style="{BODY};font-weight:600;font-size:15px;color:{GREY};text-decoration:none;padding:6px 0">Clear search</a></div>''', 8) + tab('Seeds'))

# ---------- Edit / date / delete ----------
cats8 = ['love', 'family', 'friends', 'health', 'work', 'money', 'growth', 'fun', 'makan']


def catchips(sel=None):
    names = {c[0]: c[1] for c in CATS}
    return '<div style="display:flex;flex-wrap:wrap;gap:8px">' + ''.join(chip(names[k], k == sel, k) for k in cats8) + pchip('Something else') + '</div>'


def editform(text='Penang food trip', date='12 Oct 2026', sel='makan'):
    return f'''{subhead('Edit seed','Seeds.dc.html')}
<div style="position:absolute;left:24px;right:24px;top:92px;display:flex;flex-direction:column;gap:20px">
<input type="text" value="{text}" aria-label="Your seed" style="all:unset;{SERIF};font-style:italic;font-size:32px;line-height:1.2;padding:6px 0 10px;border-bottom:2.5px solid {INK}">
<div style="display:flex;flex-direction:column;gap:10px"><div style="{BODY};font-weight:700;font-size:17px">When</div><a href="SeedDate.dc.html" style="align-self:flex-start;display:inline-flex;align-items:center;gap:8px;height:44px;padding:0 16px;border-radius:999px;background:{YEL};color:{INK};text-decoration:none;{BODY};font-weight:700;font-size:16px">{date}{chev('M7 10l5 5 5-5',16)}</a></div>
<div style="display:flex;flex-direction:column;gap:10px"><div style="{BODY};font-weight:700;font-size:17px">Part of life <span style="font-weight:500;color:{GREY}">Optional</span></div>{catchips(sel)}</div></div>
<div style="position:absolute;left:24px;right:24px;bottom:30px;display:flex;flex-direction:column;gap:4px">{btn('Save changes','Seeds.dc.html')}{textlink('Delete seed','SeedDelete.dc.html','#C4123A')}</div>'''


out('SeedEdit', 'Edit seed', editform())

days = ''
for wk in range(5):
    for d in range(7):
        n = wk * 7 + d - 2
        if 1 <= n <= 31:
            on = n == 12
            st = f'background:{INK};color:#fff;font-weight:800' if on else ('color:#B5AFC2' if n > 31 else '')
            days += f'<span style="height:38px;display:flex;align-items:center;justify-content:center;border-radius:50%;{BODY};font-size:15px;{st}">{n}</span>'
        else:
            days += '<span></span>'
cal = f'''<div style="display:flex;align-items:center;justify-content:space-between"><span style="{BODY};font-weight:800;font-size:18px">When did it happen?</span><a href="SeedEdit.dc.html" style="{BODY};font-weight:700;font-size:16px;color:{COB};text-decoration:none">Done</a></div>
<div style="display:flex;gap:8px">{chip('Today')}{chip('Yesterday')}{chip('Last week')}</div>
<div style="display:flex;align-items:center;justify-content:space-between;padding:4px 2px"><span style="color:{INK}">{chev()}</span><span style="{BODY};font-weight:700;font-size:16px">October 2026</span><span style="color:{INK}">{chev(RIGHT)}</span></div>
<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:2px;text-align:center">{''.join(f'<span style="{BODY};font-size:12px;font-weight:700;color:{GREY}">{d}</span>' for d in 'MTWTFSS')}{days}</div>
<div style="{BODY};font-size:14px;color:{GREY}">Not sure of the day? Pick roughly. It only sorts your seeds.</div>'''
out('SeedDate', 'Edit date (backdate)', sheet(cal, 520, True, editform()))

delc = f'''<div style="display:flex;flex-direction:column;gap:8px;padding-top:6px"><div style="{DISP};font-size:24px;font-weight:900">Delete this seed?</div><div style="{BODY};font-size:16px;line-height:1.4">“Penang food trip” will be gone from your year. A backup can bring it back.</div></div>
<a href="Seeds.dc.html" class="yb-btn" style="display:block;text-align:center;background:#C4123A;color:#fff;{BODY};font-weight:700;font-size:18px;padding:17px;border-radius:999px;text-decoration:none;margin-top:8px">Delete</a>{textlink('Keep it','SeedEdit.dc.html')}'''
out('SeedDelete', 'Delete confirmation', sheet(delc, 300, True, editform()))

# ---------- Wheel ----------
AREAS = [('love', 'Love'), ('family', 'Family'), ('friends', 'Friends'), ('health', 'Health'), ('work', 'Work & study'), ('money', 'Money'), ('growth', 'Personal growth'), ('fun', 'Fun & leisure'), ('makan', 'Food')]
COLS = {c[0]: c[3] for c in CATS}


SEEDN = {'love': 1, 'family': 3, 'friends': 3, 'health': 1, 'work': 2, 'money': 0, 'growth': 2, 'fun': 2, 'makan': 4}


def wheelsvg(levels=None, sel=None, size=300, counts=None):
    import math
    g = ''
    lab = ''
    n = len(AREAS)
    for i, (k, name) in enumerate(AREAS):
        a = i * 360 / n
        lv = levels[i] if levels else 0
        L = 40 + lv * 17 if levels else 108
        fill = COLS[k] if levels else 'none'
        stroke = INK if not levels else '#fff'
        dash = 'stroke-dasharray="3 6"' if not levels else ''
        op = '.92' if (sel is None or sel == k) else '.35'
        g += f'<a href="WheelPetal.dc.html" aria-label="{name}"><path d="M150 150 C {150-30} {150-L*.45}, {150-24} {150-L}, 150 {150-L-8} C {150+24} {150-L}, {150+30} {150-L*.45}, 150 150z" transform="rotate({a} 150 150)" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{1.6 if not levels else 2}" {dash} style="cursor:pointer"></path></a>'
        r = 160
        x = 150 + r * math.sin(math.radians(a))
        y = 150 - r * math.cos(math.radians(a))
        lab += f'<text x="{x:.0f}" y="{y+(0 if counts else 4):.0f}" text-anchor="middle" font-family="Archivo" font-weight="700" font-size="12.5" fill="{INK}">{name}</text>'
        if counts:
            c = counts.get(k, 0)
            lab += f'<text x="{x:.0f}" y="{y+15:.0f}" text-anchor="middle" font-family="Archivo" font-weight="500" font-size="11.5" fill="{GREY}">{c} seed{"" if c == 1 else "s"}</text>'
    return f'<svg viewBox="-40 -26 380 352" role="img" aria-label="Wheel of life, tap a petal" style="width:{size}px;height:{size*352/380:.0f}px;overflow:visible">{g}<circle cx="150" cy="150" r="14" fill="{YEL}"></circle>{lab}</svg>'


wheel_hdr = f'''<div style="position:absolute;left:24px;right:20px;top:20px;display:flex;align-items:center;gap:10px"><h1 style="margin:0;{DISP};font-size:28px;font-weight:900">Wheel</h1><span style="margin-left:auto"></span><a href="WheelAreas.dc.html" style="{BODY};font-weight:600;font-size:15px;color:{COB};text-decoration:none;margin-right:6px">Edit petals</a>{avatar()}</div>'''
ytype_row = lambda t, s, href: f'<a href="{href}" style="display:flex;align-items:center;gap:14px;background:#fff;border-radius:20px;padding:10px 14px 10px 10px;text-decoration:none;color:{INK}">{sticker("faith","tri",LIL,size=46)}<span style="flex:1;display:flex;flex-direction:column;gap:1px"><span style="{SERIF};font-style:italic;font-size:23px;line-height:1.1">{t}</span><span style="{BODY};font-weight:600;font-size:14px">{s}</span></span><span style="color:{GREY}">{chev(RIGHT,18)}</span></a>'
out('WheelEmpty', 'Wheel, empty', wheel_hdr + f'''<div style="position:absolute;left:24px;right:24px;top:68px;{BODY};font-size:16px;line-height:1.4">Give a seed a part of life and its petal starts to grow. Nothing to score, nothing to finish.</div>
<div style="position:absolute;left:30px;top:130px">{wheelsvg(size=330)}</div>''' + col(560, f'<div style="display:flex;gap:12px;align-items:flex-start;background:#fff;border-radius:20px;padding:14px 16px">{sticker("growth","burst",YEL,size=36)}<span style="{BODY};font-size:15px;line-height:1.4">Nothing to rate now. In December you’ll look back at each petal for your recap.</span></div>') + tab('Wheel'))

out('Wheel', 'Wheel, populated', wheel_hdr + f'''<div style="position:absolute;left:24px;right:24px;top:68px;{BODY};font-size:16px;line-height:1.4">Every seed you plant grows its petal. Tap one to see its seeds.</div>
<div style="position:absolute;left:30px;top:130px">{wheelsvg([SEEDN[k]+0.6 for k,_ in AREAS],size=330,counts=SEEDN)}</div>''' + col(560, f'<div style="display:flex;gap:12px;align-items:flex-start;background:#fff;border-radius:20px;padding:14px 16px">{sticker("growth","burst",YEL,size=36)}<span style="{BODY};font-size:15px;line-height:1.4">Nothing to rate now. In December you’ll look back at each petal for your recap.</span></div>') + tab('Wheel'))

weather = [('Stormy', '#8FA3C9'), ('Cloudy', '#C9CEDB'), ('Sunny', YEL), ('Rainbow', 'conic-gradient(#FF4FB0,#FFE14D,#18B26B,#4CC2FF,#B69CFF,#FF4FB0)')]
wchips = ''.join(f'<span style="flex:1;display:flex;flex-direction:column;align-items:center;gap:6px;padding:10px 0;border-radius:18px;{"background:#fff;box-shadow:inset 0 0 0 2px "+INK if n=="Sunny" else "background:#fff"}"><span style="width:30px;height:30px;border-radius:50%;background:{c}"></span><span style="{BODY};font-weight:{800 if n=="Sunny" else 600};font-size:14px">{n}</span></span>' for n, c in weather)
petal = f'''<div style="display:flex;align-items:center;gap:12px">{stk('makan',size=48)}<div style="display:flex;flex-direction:column"><span style="{DISP};font-size:24px;font-weight:900">Food</span><span style="{BODY};font-size:14px;color:{GREY}">4 seeds in 2026</span></div><a href="Wheel.dc.html" aria-label="Close" style="margin-left:auto;width:40px;height:40px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;color:{INK}">{chev(CLOSE,18)}</a></div>
<div style="display:flex;flex-direction:column;margin-top:-4px">{mrow('makan','Penang food trip','12 Oct')}{mrow('makan','Char kway teow in Penang, again','13 Oct')}{mrow('makan','First time making laksa','8 Mar',last=True)}</div>
<a href="SeedsSearch.dc.html" style="align-self:flex-start;{BODY};font-weight:700;font-size:16px;color:{COB};text-decoration:none;margin-top:-6px">See all 4 in Seeds</a>
<div style="margin-top:auto">{btn('Plant a Food seed','CaptureA.dc.html')}</div>'''
out('WheelPetal', 'Wheel, petal open', sheet(petal, 470, True, wheel_hdr + f'<div style="position:absolute;left:30px;top:100px">{wheelsvg([SEEDN[k]+0.6 for k,_ in AREAS],sel="makan",size=330,counts=SEEDN)}</div>'))

out('YearTypeReveal', 'Year type reveal', f'''{theme_bg('winter',1,50)}{petals(PETALS['winter'],8,3)}
{subhead('', 'DecWheel.dc.html', close=True)}
<div style="position:absolute;left:0;right:0;top:120px;display:flex;flex-direction:column;align-items:center;gap:16px;text-align:center;padding:0 30px">
<div class="yb-pop" style="position:relative">{sticker('faith','tri',LIL,size=150)}</div>
<div class="yb-rise" style="{BODY};font-weight:700;font-size:16px">Your 2026 year type</div>
<div class="yb-rise2" style="{DISP};font-size:36px;font-weight:900;line-height:1">The Free Spirit</div>
<div class="yb-rise3" style="{SERIF};font-style:italic;font-size:26px;line-height:1.2">You let the year unfold, and find beauty in the unfinished.</div>
<div class="yb-rise3" style="{BODY};font-size:15px;line-height:1.4;color:{GREY}">Not a label, just a lens. It can change every year.</div></div>
<div style="position:absolute;left:24px;right:24px;bottom:34px;display:flex;flex-direction:column;gap:4px">{btn('Add to my recap','DecPrompts.dc.html')}{textlink('Pick again','Questions.dc.html')}</div>''', bg='#FFF4FA')

# ---------- December flow ----------
def step(n, title, sub, body, nxt, back='DecHome.dc.html', theme='winter', skip=True):
    sk = f'<a href="{nxt}" style="{BODY};font-weight:600;font-size:16px;color:{INK};text-decoration:none">Skip</a>' if skip else ''
    return f'''<div style="position:absolute;left:0;right:0;top:0;height:300px;overflow:hidden;-webkit-mask-image:linear-gradient(#000 40%,transparent);mask-image:linear-gradient(#000 40%,transparent)">{theme_bg(theme,0,50)}</div>
{subhead(f'<span style="{BODY};font-weight:600;font-size:14px;color:{GREY}">Wrap 2026 · {n} of 4</span>', back, sk)}
{big(title, sub, 82)}
{body}'''


wsug = {'hi': ['Joyful', 'Brave', 'Proud', 'Full', 'Alive', 'Lucky', 'Free', 'Playful', 'Hopeful', 'Loved'],
        'lo': ['Heavy', 'Tired', 'Lonely', 'Messy', 'Stretched', 'Anxious', 'Lost', 'Raw', 'Stuck', 'Grieving'],
        'mid': ['Tender', 'Quiet', 'Growing', 'Unexpected', 'Healing', 'Restless', 'Grounded', 'Changing', 'Slow', 'Searching']}
WORDS_LOGIC = '''renderVals(){const s=this.state||{};const W=%s;const p=s.p||['Full','Tender'];
const tog=(w)=>{let n=p.includes(w)?p.filter(x=>x!==w):[...p,w];this.setState({p:n});};
const line=p.length?p.map((w,i)=>i?w.toLowerCase():w).join(', ')+'.':'…';
const mk=(L)=>L.map(w=>({w:w,bg:p.includes(w)?'#17142B':'#fff',fg:p.includes(w)?'#fff':'#17142B',on:p.includes(w),t:()=>tog(w)}));
return {line:line,hi:mk(W.hi),lo:mk(W.lo),mid:mk(W.mid)};}''' % json.dumps(wsug)
slot = lambda h: f'<span style="flex:1;height:58px;border-radius:18px;background:#fff;display:flex;align-items:center;justify-content:center;{SERIF};font-style:italic;font-size:24px">{{{{ {h} }}}}</span>'
out('DecWords', 'December, your words', step(1, '2026 felt…', 'Gather any words that hold it.', f'''
<div style="position:absolute;left:24px;right:24px;top:200px;min-height:66px;border-radius:20px;background:#fff;display:flex;align-items:center;padding:10px 18px;box-sizing:border-box;{SERIF};font-style:italic;font-size:26px;line-height:1.15">{{{{ line }}}}</div>
<div style="position:absolute;left:24px;right:24px;top:280px;height:48px;border-radius:16px;background:#fff;box-shadow:inset 0 0 0 1.5px {HAIR};display:flex;align-items:center;padding:0 16px;{BODY};font-size:16px;color:{GREY}">Add a word of your own</div>
<div style="position:absolute;left:24px;right:24px;top:342px;bottom:104px;overflow-y:auto;display:flex;flex-direction:column;gap:8px"><div style="{BODY};font-weight:700;font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:{GREY};margin-top:4px">The highs</div><div style="display:flex;flex-wrap:wrap;gap:6px"><sc-for list="{{{{ hi }}}}" as="c" hint-placeholder-count="10"><button type="button" onClick="{{{{ c.t }}}}" aria-pressed="{{{{ c.on }}}}" style="all:unset;cursor:pointer;height:36px;padding:0 13px;border-radius:999px;background:{{{{ c.bg }}}};color:{{{{ c.fg }}}};box-shadow:inset 0 0 0 1.5px {HAIR};{BODY};font-weight:600;font-size:15px;display:inline-flex;align-items:center">{{{{ c.w }}}}</button></sc-for></div><div style="{BODY};font-weight:700;font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:{GREY};margin-top:4px">The lows</div><div style="display:flex;flex-wrap:wrap;gap:6px"><sc-for list="{{{{ lo }}}}" as="c" hint-placeholder-count="10"><button type="button" onClick="{{{{ c.t }}}}" aria-pressed="{{{{ c.on }}}}" style="all:unset;cursor:pointer;height:36px;padding:0 13px;border-radius:999px;background:{{{{ c.bg }}}};color:{{{{ c.fg }}}};box-shadow:inset 0 0 0 1.5px {HAIR};{BODY};font-weight:600;font-size:15px;display:inline-flex;align-items:center">{{{{ c.w }}}}</button></sc-for></div><div style="{BODY};font-weight:700;font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:{GREY};margin-top:4px">The in-betweens</div><div style="display:flex;flex-wrap:wrap;gap:6px"><sc-for list="{{{{ mid }}}}" as="c" hint-placeholder-count="10"><button type="button" onClick="{{{{ c.t }}}}" aria-pressed="{{{{ c.on }}}}" style="all:unset;cursor:pointer;height:36px;padding:0 13px;border-radius:999px;background:{{{{ c.bg }}}};color:{{{{ c.fg }}}};box-shadow:inset 0 0 0 1.5px {HAIR};{BODY};font-weight:600;font-size:15px;display:inline-flex;align-items:center">{{{{ c.w }}}}</button></sc-for></div></div>
<div style="position:absolute;left:24px;right:24px;bottom:34px">{btn('Next','DecMoments.dc.html')}</div>''', 'DecMoments.dc.html'), WORDS_LOGIC, '#F4F6FC')

pick = lambda k, t, m, on: f'<div style="display:flex;align-items:center;gap:12px;padding:9px 0;border-bottom:1px solid {HAIR}">{stk(k,size=40)}<span style="flex:1;display:flex;flex-direction:column"><span style="{SERIF};font-style:italic;font-size:21px;line-height:1.15">{t}</span><span style="{BODY};font-weight:600;font-size:13px">{m}</span></span><span style="width:28px;height:28px;border-radius:50%;{"background:"+INK+";color:#fff" if on else "box-shadow:inset 0 0 0 2px #C9C3D6"};display:flex;align-items:center;justify-content:center">{chev("M6 12l4 4 8-8",16,2.6) if on else ""}</span></div>'
out('DecMoments', 'December, moments to remember', step(2, 'Seeds to<br>remember', 'Pick up to five for your recap.', col(236, f'''<div style="display:flex;flex-direction:column">{pick('makan','Penang food trip','Food · Oct',True)}{pick('work','Said yes to the new role','Work & study · Sep',True)}{pick('family','Ah Ma’s 90th birthday','Family · Aug',True)}{pick('growth','Tough week, still standing','Personal growth · Sep',False)}{pick('friends','Supper with the old gang','Friends · Aug',False)}</div>
<div style="height:50px;border-radius:16px;background:#fff;box-shadow:inset 0 0 0 1.5px {HAIR};display:flex;align-items:center;gap:10px;padding:0 16px;{BODY};font-size:16px;color:{GREY}">{chev(PLUS,20)}Add one you remember</div>''', 6, 24) + f'<div style="position:absolute;left:24px;right:24px;bottom:34px">{btn("Next · 3 picked","DecWheel.dc.html")}</div>', 'DecWheel.dc.html', 'DecWords.dc.html'), bg='#F4F6FC')

out('DecMomentsNew', 'December, moments (newcomer)', step(2, 'Seeds to<br>remember', 'No seeds yet? Jot a few you remember.<br>Or skip, your recap still works.', col(250, f'''<div style="height:56px;border-radius:18px;background:#fff;display:flex;align-items:center;padding:0 16px;{SERIF};font-style:italic;font-size:22px">Moved into our first flat</div>
<div style="height:56px;border-radius:18px;background:#fff;box-shadow:inset 0 0 0 2px {COB};display:flex;align-items:center;padding:0 16px;{SERIF};font-style:italic;font-size:22px;color:{GREY}">Another one…</div>
<div style="{BODY};font-weight:700;font-size:15px;padding-top:8px">Need a nudge?</div>
<div style="display:flex;flex-wrap:wrap;gap:8px">{chip('A first')}{chip('A trip')}{chip('A person')}{chip('A hard bit')}{chip('A small joy')}</div>''', 10, 24) + f'<div style="position:absolute;left:24px;right:24px;bottom:34px">{btn("Next","DecWheel.dc.html")}</div>', 'DecWheel.dc.html', 'DecWords.dc.html'), bg='#F4F6FC')

# ---------- December: your year in petals (rate only at the wrap) ----------
WSEED = {'love': ['Date night at Tiong Bahru'], 'family': ['Ah Ma’s 90th birthday', 'Dad learnt to video call', 'CNY at Aunty’s'], 'friends': ['Supper with the old gang', 'Jas’s wedding', 'Mahjong marathon'], 'health': ['First 5k, slowly'], 'work': ['Said yes to the new role', 'Survived the launch'], 'money': [], 'growth': ['Tough week, still standing', 'Started therapy'], 'fun': ['Pottery class with Jas', 'Taylor Swift, finally'], 'makan': ['Penang food trip', 'Char kway teow, again', 'First time making laksa', 'Omakase for Mum']}
WA = [{'k': k, 'n': n, 'c': COLS[k], 's': WSEED[k]} for k, n in AREAS]
WW = [{'n': n, 'c': c} for n, c in weather]
DW_LOGIC = """renderVals(){const s=this.state||{};const A=%s;const W=%s;const i=(s.i===undefined)?2:s.i;const r=s.r||{love:'Sunny',family:'Rainbow'};
const cur=A[i];const LEN={Stormy:50,Cloudy:62,Sunny:76,Rainbow:90};const names=W.map(w=>w.n);
const has=!!r[cur.k];const v=has?names.indexOf(r[cur.k]):1.5;
const setv=(e)=>{const n=Object.assign({},r,{[cur.k]:names[Math.round(+e.target.value)]});this.setState({r:n,i:i});};
const done=Object.keys(r).length;
return {name:cur.n,col:cur.c,pos:(i+1)+' of '+A.length,
seeds:cur.s.slice(0,3).map(t=>({t:t})),more:cur.s.length>3?('+'+(cur.s.length-3)+' more'):'',noSeeds:cur.s.length===0,hasSeeds:cur.s.length>0,
word:has?r[cur.k]:'Slide to choose',wordCol:has?'#17142B':'#8A8299',wordDot:has?W[names.indexOf(r[cur.k])].c:'transparent',
val:has?names.indexOf(r[cur.k]):1,thumbL:'calc('+(v/3*100)+'%% - '+(v/3*28)+'px)',thumbOp:has?1:.45,
rated:done+' of '+A.length+' petals',
petals:A.map((a,j)=>{const L=r[a.k]?LEN[r[a.k]]:44;return {t:'rotate('+(j*360/A.length)+' 100 100)',d:'M100 100 C 78 '+(100-L*.45)+' 82 '+(100-L)+' 100 '+(100-L-6)+' C 118 '+(100-L)+' 122 '+(100-L*.45)+' 100 100Z',fill:a.c,op:r[a.k]?1:(j===i?.6:.3),sw:j===i?2.5:0};}),
setv:setv,prev:()=>this.setState({i:(i+A.length-1)%%A.length}),next:()=>this.setState({i:(i+1)%%A.length})};}""" % (json.dumps(WA), json.dumps(WW))
arrow = lambda d, lab, h: f'<button type="button" onClick="{{{{ {h} }}}}" aria-label="{lab}" style="all:unset;cursor:pointer;width:40px;height:40px;border-radius:50%;background:#F3F0F8;display:flex;align-items:center;justify-content:center;flex:none">{chev(d,18,2.4)}</button>'
dw_body = f'''<div style="position:absolute;left:0;right:0;top:172px;display:flex;justify-content:center"><svg viewBox="0 0 200 200" role="img" aria-label="Your 2026 flower so far" style="width:244px;height:244px;overflow:visible"><sc-for list="{{{{ petals }}}}" as="p" hint-placeholder-count="9"><path d="{{{{ p.d }}}}" transform="{{{{ p.t }}}}" fill="{{{{ p.fill }}}}" fill-opacity="{{{{ p.op }}}}" stroke="{INK}" stroke-width="{{{{ p.sw }}}}"></path></sc-for><circle cx="100" cy="100" r="13" fill="{YEL}"></circle></svg></div>
<div style="position:absolute;left:20px;right:20px;top:432px;background:#fff;border-radius:28px;padding:16px 16px 20px;display:flex;flex-direction:column;gap:14px">
<div style="display:flex;align-items:center;gap:10px">{arrow('M15 6l-6 6 6 6','Previous petal','prev')}<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:2px;text-align:center"><span style="display:flex;align-items:center;gap:8px"><span style="width:12px;height:12px;border-radius:50%;background:{{{{ col }}}}"></span><span style="{DISP};font-size:22px;font-weight:900;line-height:1.1">{{{{ name }}}}</span></span></div>{arrow('M9 6l6 6-6 6','Next petal','next')}</div>
<sc-if value="{{{{ hasSeeds }}}}" hint-placeholder-val="{{{{ true }}}}"><div style="display:flex;flex-wrap:wrap;justify-content:center;gap:6px;margin-top:-4px"><sc-for list="{{{{ seeds }}}}" as="m" hint-placeholder-count="3"><a href="SeedEdit.dc.html" style="text-decoration:none;color:{INK};background:#F6F4FA;border-radius:999px;padding:5px 12px;{SERIF};font-style:italic;font-size:17px;line-height:1.2">{{{{ m.t }}}}</a></sc-for><a href="SeedsSearch.dc.html" style="text-decoration:none;{BODY};font-weight:700;font-size:14px;color:{COB};padding:6px 4px">{{{{ more }}}}</a></div></sc-if>
<sc-if value="{{{{ noSeeds }}}}" hint-placeholder-val="{{{{ false }}}}"><div style="text-align:center;{BODY};font-size:14px;color:{GREY};margin-top:-4px">No seeds here this year. Go with your gut.</div></sc-if>
<div style="display:flex;align-items:center;justify-content:center;gap:8px;{SERIF};font-style:italic;font-size:30px;line-height:1;color:{{{{ wordCol }}}}"><span style="width:16px;height:16px;border-radius:50%;background:{{{{ wordDot }}}}"></span>{{{{ word }}}}</div>
<div style="position:relative;height:28px;margin:0 6px">
<div style="position:absolute;left:0;right:0;top:9px;height:10px;border-radius:999px;background:linear-gradient(90deg,#8FA3C9,#C9CEDB 34%,{YEL} 66%,#FF4FB0)"></div>
<div style="position:absolute;top:0;left:{{{{ thumbL }}}};width:28px;height:28px;border-radius:50%;background:#fff;box-shadow:0 2px 8px rgba(23,20,43,.25),inset 0 0 0 2px {INK};opacity:{{{{ thumbOp }}}};transition:left .2s"></div>
<input type="range" min="0" max="3" step="1" value="{{{{ val }}}}" onChange="{{{{ setv }}}}" aria-label="How did this petal feel, from gloom to bloom" style="position:absolute;inset:0;width:100%;height:28px;margin:0;opacity:0;cursor:pointer"></div>
<div style="display:flex;justify-content:space-between;{BODY};font-weight:600;font-size:13px;color:{GREY};margin-top:-6px;padding:0 2px"><span>Gloom</span><span>Bloom</span></div></div>
<div style="position:absolute;left:24px;right:24px;bottom:96px;display:flex;justify-content:space-between;align-items:center"><a href="Questions.dc.html" style="display:flex;align-items:center;gap:8px;text-decoration:none;color:{INK};{BODY};font-weight:700;font-size:15px">{sticker('faith','tri',LIL,size=28)}Bonus: your year type</a><span style="{BODY};font-size:13px;color:{GREY}">{{{{ rated }}}}</span></div>
<div style="position:absolute;left:24px;right:24px;bottom:30px">{btn('Next','DecPrompts.dc.html')}</div>'''
out('DecWheel', 'December, your year in petals', step(3, 'Your year<br>in petals', 'Slide each petal from gloom to bloom. Skip any.', dw_body, 'DecPrompts.dc.html', 'DecMoments.dc.html'), DW_LOGIC, '#F4F6FC')

out('DecPrompts', 'December, reflection prompts', step(4, 'A few<br>questions', 'All optional. Answer one, all or none.', col(236, f'''<div style="background:#fff;border-radius:24px;padding:18px;display:flex;flex-direction:column;gap:12px"><div style="{BODY};font-weight:800;font-size:19px">What are you proud of?</div><div style="min-height:84px;{SERIF};font-style:italic;font-size:22px;line-height:1.3">Saying no to the wrong project, and yes to the right one.</div><div style="display:flex;justify-content:space-between;align-items:center"><span style="{BODY};font-size:14px;color:{GREY}">A line is enough</span><span style="{BODY};font-weight:700;font-size:15px;color:{COB}">Next question</span></div></div>
<div style="display:flex;justify-content:center;gap:6px;padding:4px">{''.join(f'<span style="width:8px;height:8px;border-radius:50%;background:{INK if i==0 else "#D3CEDD"}"></span>' for i in range(4))}</div>
<div style="{BODY};font-size:15px;line-height:1.4;color:{GREY}">Also here: What was hard? · Who made your year better? · If 2026 were a book, its title would be…</div>''', 10, 24) + f'<div style="position:absolute;left:24px;right:24px;bottom:34px">{btn("Next","PlantIntro.dc.html")}</div>', 'PlantIntro.dc.html', 'DecWheel.dc.html'), bg='#F4F6FC')

out('DecAhead', 'December, looking ahead', step(5, 'Looking ahead', 'One word to grow toward in 2027.', col(214, f'''<div style="height:64px;border-radius:20px;background:#fff;display:flex;align-items:center;padding:0 18px;{SERIF};font-style:italic;font-size:30px">rest</div>
<div style="display:flex;flex-wrap:wrap;gap:8px">{chip('rest',True)}{chip('courage')}{chip('roots')}{chip('play')}{chip('enough')}{chip('soft')}</div>
<div style="{BODY};font-weight:700;font-size:17px;padding-top:10px">A wish, if you like <span style="font-weight:500;color:{GREY}">Optional</span></div>
<div style="min-height:80px;border-radius:20px;background:#fff;padding:14px 16px;box-sizing:border-box;{SERIF};font-style:italic;font-size:21px;line-height:1.3;color:{GREY}">Next December, I hope I…</div>
<div style="{BODY};font-size:14px;color:{GREY}">You’ll see it again at the start of 2027.</div>''', 10, 24) + f'<div style="position:absolute;left:24px;right:24px;bottom:34px">{btn("Make my recap","RecapA.dc.html")}</div>', 'RecapA.dc.html', 'DecPrompts.dc.html'), bg='#F4F6FC')

card = lambda w=250, theme='winter': f'''<div style="position:relative;width:{w}px;height:{w*1.5:.0f}px;border-radius:26px;overflow:hidden;box-shadow:0 18px 40px rgba(60,50,110,.18)">{theme_bg(theme,0,30)}<div style="position:absolute;inset:0;padding:20px;display:flex;flex-direction:column;gap:6px"><span style="{BODY};font-weight:700;font-size:13px">Jun’s 2026</span><span style="{DISP};font-size:{w*.11:.0f}px;font-weight:900;line-height:1">Full, tender, brave.</span><div style="width:{w*.42:.0f}px;align-self:flex-end;margin-top:auto">{BQ}</div><span style="{SERIF};font-style:italic;font-size:{w*.07:.0f}px;line-height:1.15">Penang food trip · new role · Ah Ma’s 90th</span><span style="{BODY};font-size:12px;font-weight:600;display:{'block' if w>200 else 'none'}">The Free Spirit · 2027: rest</span></div></div>'''
share = f'''<div style="display:flex;align-items:center;justify-content:space-between"><span style="{BODY};font-weight:800;font-size:18px">Share your card</span><a href="RecapA.dc.html" style="{BODY};font-weight:700;font-size:16px;color:{COB};text-decoration:none">Done</a></div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:8px;text-align:center">{''.join(f'<span style="display:flex;flex-direction:column;align-items:center;gap:6px;{BODY};font-weight:600;font-size:13px"><span style="width:56px;height:56px;border-radius:18px;background:#fff;display:flex;align-items:center;justify-content:center;color:{INK}">{chev(d,24,2)}</span>{n}</span>' for n,d in [('Save card','M12 4v11M7 10l5 5 5-5M5 20h14'),('Story','M7 3h10v18H7zM10 18h4'),('Messages','M4 5h16v11H9l-5 4z'),('More','M6 12h.01M12 12h.01M18 12h.01')])}</div>
<div class="yb-pop" style="align-self:center;display:inline-flex;align-items:center;gap:8px;background:{INK};color:#fff;padding:10px 16px;border-radius:999px;{BODY};font-weight:700;font-size:15px">{chev("M6 12l4 4 8-8",16,2.6)}Saved to your photos</div>'''
out('RecapShare', 'Recap, save and share', f'<div style="position:absolute;inset:0;background:#E9EEFB"></div><div style="position:absolute;left:70px;top:40px">{card(250)}</div>' + sheet(share, 330, False), bg='#E9EEFB')

done_hero = f'''<div style="position:absolute;left:16px;right:16px;top:66px;height:380px;border-radius:30px;overflow:hidden">{theme_bg('winter',0,44)}{petals(PETALS['winter'],6,9)}
<div style="position:absolute;left:20px;top:20px;display:flex;flex-direction:column;gap:4px"><span style="{BODY};font-weight:700;font-size:14px">Wrapped on 14 Dec</span><h1 style="margin:0;{DISP};font-size:26px;font-weight:900;line-height:1.02">Your 2026,<br>in bloom.</h1></div>
<div style="position:absolute;left:50%;top:104px;margin-left:-75px;transform:rotate(-3deg)">{card(150)}</div></div>'''
out('RecapDone', 'Recap tab, December (done)', top('December', COB) + done_hero + col(460, f'''<div style="display:flex;gap:8px"><a href="RecapA.dc.html" class="yb-btn" style="flex:1;display:block;text-align:center;background:{INK};color:#fff;{BODY};font-weight:700;font-size:17px;padding:16px;border-radius:999px;text-decoration:none">Play again</a><a href="RecapShare.dc.html" class="yb-btn" style="flex:1;display:block;text-align:center;background:#fff;color:{INK};{BODY};font-weight:700;font-size:17px;padding:16px;border-radius:999px;text-decoration:none">Save card</a></div>
{group([row('Change words, seeds or colours','',"DecWords.dc.html"), row('Looking ahead','rest','DecAhead.dc.html'), row('Past years','2025','PastYears.dc.html')])}''', 12, 16) + tab('Recap', DEC), bg='#F4F6FC')

# ---------- January ----------
out('NewYearHome', 'Home, new year (2027)', top('2027', GRN) + hero('spring', 'Hi Jun,', 'What’s<br>blooming or glooming?', 'The highs, the lows, the in-betweens.', BAR, var=1)
    + col(344, head('Lately') + empty('A fresh year, new buds', 'Your 2026 seeds are safe in Recap. Plant the first seed of 2027 whenever you’re ready.')) + tab('Home', {**COLLECT, 'Home': 'NewYearHome.dc.html', 'Recap': 'PastYears.dc.html'}), LOGIC, '#FBF8EC')

yr = lambda y, s, theme, href, btn_='Play recap': f'<a href="{href}" style="display:flex;align-items:center;gap:14px;background:#fff;border-radius:22px;padding:10px 16px 10px 10px;text-decoration:none;color:{INK}"><span style="position:relative;width:58px;height:80px;border-radius:14px;overflow:hidden;flex:none">{theme_bg(theme,0,14,still=True)}<span style="position:absolute;left:8px;right:8px;bottom:6px">{BQ}</span></span><span style="flex:1;display:flex;flex-direction:column;gap:2px"><span style="{DISP};font-size:22px;font-weight:900">{y}</span><span style="{BODY};font-size:14px;color:{GREY}">{s}</span></span><span style="{BODY};font-weight:700;font-size:15px;color:{COB}">{btn_}</span></a>'
out('PastYears', 'Recap tab, January and past years', top('2027', GRN) + big('Your years', 'Every year stays here. No deadline to look back.', 74, 24)
    + col(176, yr('2026', 'Not wrapped yet · 24 seeds', 'winter', 'DecWords.dc.html', 'Wrap my year') + head('Earlier') + yr('2025', 'Wrapped · “Busy, brave, home”', 'autumn', 'RecapA.dc.html') + yr('2024', 'Imported from a backup', 'summer', 'RecapA.dc.html')
          + f'<div style="{BODY};font-size:15px;line-height:1.4;color:{GREY};padding-top:6px">Looking ahead to 2027: <span style="{SERIF};font-style:italic;font-size:20px;color:{INK}">rest</span>, carried from last December.</div>', 12)
    + tab('Recap', JAN), bg='#FBF8EC')

# ---------- Settings ----------
sw = ''.join(f'<span style="display:flex;flex-direction:column;align-items:center;gap:6px;{BODY};font-weight:{800 if k=="winter" else 600};font-size:13px"><span style="width:52px;height:52px;border-radius:50%;background:{theme_sw(k,0)};{"box-shadow:0 0 0 2.5px "+PAPER+",0 0 0 4.5px "+INK if k=="winter" else ""}"></span>{k.title()}</span>' for k in ['spring', 'summer', 'autumn', 'winter'])
out('Settings', 'Settings', subhead('Settings', 'HomeC.dc.html') + col(76, f'''
<div style="display:flex;align-items:center;gap:14px;padding:4px 4px 6px">{avatar().replace('width:36px;height:36px','width:56px;height:56px').replace('font-size:15px','font-size:22px')}<span style="display:flex;flex-direction:column"><span style="{DISP};font-size:22px;font-weight:900">Jun</span><span style="{BODY};font-size:14px;color:{GREY}">On this phone only · no account</span></span></div>
<div style="{BODY};font-weight:800;font-size:13px;letter-spacing:.06em;color:{GREY};padding:4px 6px 0">PERSONALISATION</div>
{group([row('Name','Jun','Name.dc.html'), row('Your petals','9','WheelAreas.dc.html')])}
<div style="{BODY};font-weight:800;font-size:13px;letter-spacing:.06em;color:{GREY};padding:4px 6px 0">APPEARANCE</div>
<a href="Appearance.dc.html" style="display:flex;justify-content:space-between;background:#fff;border-radius:22px;padding:14px 18px;text-decoration:none;color:{INK}">{sw}</a>
<div style="{BODY};font-weight:800;font-size:13px;letter-spacing:.06em;color:{GREY};padding:4px 6px 0">YOUR DATA</div>
{group([row('Backup and restore','Saved 2 Dec','Backup.dc.html'), row('Privacy and data','','Privacy.dc.html'), row('Help and about','','Help.dc.html')])}''', 10, 16))

seasons = f'''<div style="display:flex;background:#ECE8F2;border-radius:999px;padding:4px">{''.join(f'<span style="flex:1;text-align:center;padding:9px 0;border-radius:999px;{BODY};font-weight:{700 if i==0 else 600};font-size:14px;{"background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.08)" if i==0 else ""}">{t}</span>' for i,t in enumerate(['Automatic','Plant','Wrap','New year']))}</div>'''
APP_LOGIC = '''renderVals(){const s=this.state||{};const T=['spring','summer','autumn','winter'];const k=s.k||'winter';
return {t_spring:k==='spring',t_summer:k==='summer',t_autumn:k==='autumn',t_winter:k==='winter',
sw:T.map(t=>({n:t[0].toUpperCase()+t.slice(1),ring:t===k?'0 0 0 2.5px #FAF7F0,0 0 0 4.5px #17142B':'none',bg:%s[t],pick:()=>this.setState({k:t})}))};}''' % json.dumps({k: theme_sw(k, 0) for k in ['spring', 'summer', 'autumn', 'winter']})
prev = ''.join(f'<sc-if value="{{{{ t_{k} }}}}" hint-placeholder-val="{{{{ {"true" if k=="winter" else "false"} }}}}"><div class="yb-bloom" style="position:absolute;inset:0;animation-duration:.8s">{theme_bg(k,0,40)}{petals(PETALS[k],5,2)}</div></sc-if>' for k in ['spring', 'summer', 'autumn', 'winter'])
out('Appearance', 'Settings, appearance', subhead('Appearance', 'Settings.dc.html') + col(76, f'''
<div style="position:relative;height:200px;border-radius:26px;overflow:hidden">{prev}<div style="position:absolute;right:16px;top:14px;width:86px" class="yb-breathe">{BQ}</div><div style="position:absolute;left:18px;top:18px;{DISP};font-size:22px;font-weight:900;line-height:1.05">What’s<br>blooming?</div></div>
<div style="{BODY};font-weight:700;font-size:17px;padding-top:4px">Colour theme</div>
<div style="display:flex;justify-content:space-between;background:#fff;border-radius:22px;padding:14px 18px"><sc-for list="{{{{ sw }}}}" as="t" hint-placeholder-count="4"><button type="button" onClick="{{{{ t.pick }}}}" style="all:unset;cursor:pointer;display:flex;flex-direction:column;align-items:center;gap:6px;{BODY};font-weight:600;font-size:13px"><span style="width:52px;height:52px;border-radius:50%;background:{{{{ t.bg }}}};box-shadow:{{{{ t.ring }}}}"></span>{{{{ t.n }}}}</button></sc-for></div>
{group([trow('Follow the time of year', False, 'Spring look in March, Winter in December'), trow('Gentle motion', True, 'Petals and blooms move softly'), trow('Reduce motion', False)])}
<div style="{BODY};font-weight:700;font-size:17px;padding-top:4px">Season</div>{seasons}
<div style="{BODY};font-size:14px;color:{GREY}">Automatic follows the calendar. Pick another to visit any season.</div>''', 12, 16), APP_LOGIC)

out('Backup', 'Settings, backup and restore', subhead('Backup and restore', 'Settings.dc.html') + col(80, f'''
<div style="background:#fff;border-radius:24px;padding:18px;display:flex;gap:14px;align-items:flex-start">{SPROUT}<div style="display:flex;flex-direction:column;gap:4px"><span style="{BODY};font-weight:800;font-size:17px">Your year lives on this phone</span><span style="{BODY};font-size:15px;line-height:1.4;color:{GREY}">Save a backup now and then, so a new phone or a cleared browser doesn’t take it with it.</span></div></div>
{btn('Save a backup')}
<div style="{BODY};font-size:14px;color:{GREY};text-align:center">Last saved 2 Dec · 24 seeds, 2 years</div>
{group([row('Restore from a backup', 'Choose file'), row('Copy backup as text', '')])}
<div class="yb-pop" style="align-self:center;display:inline-flex;align-items:center;gap:8px;background:{INK};color:#fff;padding:10px 16px;border-radius:999px;{BODY};font-weight:700;font-size:15px;margin-top:8px">{chev("M6 12l4 4 8-8",16,2.6)}Backup saved to Downloads</div>''', 12, 16))

PRIV = (subhead('Privacy and data', 'Settings.dc.html') + col(80, f'''
<div style="display:flex;flex-direction:column;gap:10px;padding:0 6px">{''.join(f'<div style="display:flex;gap:12px;align-items:flex-start"><span style="margin-top:3px;width:22px;height:22px;border-radius:50%;background:{GRN};color:#fff;display:flex;align-items:center;justify-content:center;flex:none">{chev("M6 12l4 4 8-8",14,3)}</span><span style="{BODY};font-size:16px;line-height:1.4">{t}</span></div>' for t in ['No account. Nothing to sign up for.','Your seeds stay on this phone. We can’t see them.','No ads, no tracking, no streaks.'])}</div>
<div style="{BODY};font-weight:800;font-size:13px;letter-spacing:.06em;color:{GREY};padding:10px 6px 0">YOUR DATA</div>
{group([row('Download everything','.json file'), row('Clear one year','2025'), row('Clear everything','','PrivacyClear.dc.html',True)])}''', 12, 16))
out('Privacy', 'Settings, privacy and data', PRIV)

clr = f'''<div style="display:flex;flex-direction:column;gap:8px;padding-top:6px"><div style="{DISP};font-size:24px;font-weight:900">Clear everything?</div><div style="{BODY};font-size:16px;line-height:1.4">All seeds, wheels, recaps and settings leave this phone. You’ll start fresh at the welcome.</div></div>
<div style="{BODY};font-size:15px;color:{GREY}">Tip: save a backup first.</div>
<a href="WelcomeB.dc.html" class="yb-btn" style="display:block;text-align:center;background:#C4123A;color:#fff;{BODY};font-weight:700;font-size:18px;padding:17px;border-radius:999px;text-decoration:none">Clear everything</a>{textlink('Save a backup first','Backup.dc.html')}'''
out('PrivacyClear', 'Clear everything confirmation', sheet(clr, 360, True, PRIV))

faq = ['Is this a journal?', 'Do I need seeds to make a recap?', 'Can I add something from months ago?', 'What happens in January?', 'How do I move to a new phone?']
out('Help', 'Settings, help and about', subhead('Help and about', 'Settings.dc.html') + col(80, f'''
{group([row(q) for q in faq])}
<div style="display:flex;flex-direction:column;align-items:center;gap:8px;padding-top:18px;text-align:center"><div style="width:84px" class="yb-breathe">{BQ}</div>{wordmark()}<div style="{BODY};font-size:15px;line-height:1.4;color:{GREY};max-width:280px">A free memory companion. Plant seeds all year, see them bloom in December.</div><div style="{BODY};font-size:13px;color:{GREY}">Version 1.0 · Made in Singapore</div></div>''', 12, 16))

