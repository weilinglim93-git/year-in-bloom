from common import *
GREY='#4A4560'
E,U,N='Exists','Update','New'
COLR={E:('#E3F6EA','#12733F'),U:('#FFF3CC','#8A5A00'),N:('#FFE1F0','#B0105F')}
INV=[
('Onboarding',[
 ('Welcome','WelcomeB, DecWelcome, JanWelcome',U,'Welcome and “Start planning” exist.','“The highs, the lows, the in-betweens.” Let’s begin. December and January versions are new.'),
 ('Name','Name, NameDec, NameJan',U,'“What should we call you?” exists.','Required, one field, nothing else on the screen.'),
 ('Make it yours (petals)','Petals',N,'Onboarding asks 5 questions instead.','8 essentials preselected, 10 optional, add, remove, rename. Live flower.'),
 ('Your flower reveal','PetalReveal',N,'Not in the app.','Petals gather into her flower. Explore my year, Edit my petals.'),
 ]),
('Home and Seeds',[
 ('Home, Feb to Nov','HomeEmpty, HomeC',U,'Home with step journey exists.','New hero, arrow input saves in one tap, no steps or progress.'),
 ('Save feedback','HomeSaved',N,'Saving goes through a form.','Arrow slide, “Seed planted”, seed appears in Lately with “Add details”.'),
 ('Add seed (full)','CaptureA',U,'“Add a moment”, part of life, date, photos.','Part of life optional, “Something else”, Food not Makan.'),
 ('Seeds list','Seeds, SeedsEmpty',U,'Seeds list and empty state exist.','Group by month, new look.'),
 ('Search and filter','SeedsSearch',U,'Filter by part of life exists.','Add text search.'),
 ('Edit seed','SeedEdit',E,'“Edit moment”, “Moment updated”.','Restyle only.'),
 ('Backdate','SeedDate',U,'Date field exists.','Calendar sheet with Today, Yesterday, Last week.'),
 ('Delete confirmation','SeedDelete',U,'Delete and “Moment deleted” exist.','Confirmation sheet.'),
]),
('Wheel of Life',[
 ('Wheel, empty and filled','WheelEmpty, Wheel',U,'Wheel with stormy to rainbow scale exists.','Feb to Nov it only grows: petals sized by seeds, nothing to rate. No year type here.'),
 ('Petal detail','WheelPetal',U,'Weather slider per area.','Seeds in that petal and a quick plant button. No rating until December.'),
 ('Customise life areas','WheelAreas',N,'Fixed areas (faith added by quiz).','Turn areas on or off, add your own.'),
 ]),
('December',[
 ('December home','DecHome',U,'Wrap-season home with 4 steps.','Hero “Time to wrap 2026”, capture still there, no checklist.'),
 ('Your year in words','DecWords',E,'“words for the year” with ideas.','Restyle, skippable. One word or many, no limit.'),
 ('Moments to remember','DecMoments, DecMomentsNew',U,'Pick one moment to relive.','Pick up to five. Newcomers jot a few or skip.'),
 ('Your year in petals','DecWheel',U,'Weather rating lived on the Wheel all year.','Rate each petal once, at the wrap. Its feel sets its length in your 2026 flower. Skip any.'),
 ('Year type (bonus)','Questions, YearTypeReveal',U,'5-question quiz and reveal exist.','One tap, optional, from the petals step. Shows in the recap.'),
 ('Reflection prompts','DecPrompts',U,'Proud, hard, who, book title, lesson.','One at a time, all optional.'),
 ('Looking ahead','DecAhead',U,'Word, wish, if-then plan, letter.','Word plus optional wish. Plan and letter: your call.'),
 ('Animated recap + themes','RecapA',U,'Recap slides play.','Four themes, choose what shows on the card.'),
 ('Save and share','RecapShare',E,'“Save card”, share, story card.','Restyle.'),
 ('Completed recap','RecapDone',N,'None.','Recap tab after wrapping: play again, save, edit.'),
]),
('January and past years',[
 ('Wrap last year or start new','JanHome',U,'Setup asks “Wrap 2026 / Start 2027”.','Lives on Home, no deadline.'),
 ('Fresh new-year home','NewYearHome',U,'“Start collecting 2027” archives the year.','Restyle, empty state with new buds.'),
 ('Past years and recaps','PastYears',U,'Years archived, import from backup.','A list of years to replay any time.'),
 ('Recap tab, Feb to Nov','RecapTab',U,'“Opens in December”.','Looking ahead and past years live here.'),
]),
('Settings',[
 ('Settings','Settings',U,'Season switch, backup, clear everything.','One grouped page from the avatar.'),
 ('Appearance','Appearance',N,'None.','Four themes, follow the time of year, motion.'),
 ('Backup and restore','Backup',E,'Save, restore, copy as text.','Restyle.'),
 ('Privacy and data','Privacy, PrivacyClear',U,'“Clear everything?” exists.','Privacy promises, download all, clear one year.'),
 ('Help and about','Help',N,'None.','FAQ and about.'),
]),
]
def pill(st):
    bg,fg=COLR[st];return f'<span style="display:inline-block;padding:3px 10px;border-radius:999px;background:{bg};color:{fg};{BODY};font-weight:700;font-size:13px">{st}</span>'
rows=''
for j,items in INV:
    rows+=f'<tr><td colspan="5" style="padding:22px 0 8px;{DISP};font-size:20px;font-weight:900">{j}</td></tr>'
    for n,b,st,ex,todo in items:
        links=', '.join(f'<a href="{x.strip()}.dc.html" style="color:{COB};text-decoration:none">{x.strip()}</a>' for x in b.split(','))
        rows+=f'<tr style="border-top:1px solid rgba(23,20,43,.08)"><td style="padding:10px 12px 10px 0;font-weight:700">{n}</td><td style="padding:10px 12px 10px 0">{links}</td><td style="padding:10px 12px 10px 0">{pill(st)}</td><td style="padding:10px 12px 10px 0;color:{GREY}">{ex}</td><td style="padding:10px 0">{todo}</td></tr>'
cnt={s:sum(1 for _,it in INV for x in it if x[2]==s) for s in (E,U,N)}
inv=f'''<div style="position:absolute;inset:0;background:{PAPER};padding:48px 56px;box-sizing:border-box;color:{INK}">
<div style="display:flex;align-items:flex-end;justify-content:space-between"><div><div style="{DISP};font-size:40px;font-weight:900">Screen inventory</div><div style="{BODY};font-size:17px;margin-top:6px">Every screen, what the working app already does, and what still needs building.</div></div>
<div style="display:flex;gap:10px;{BODY};font-size:15px">{pill(E)} {cnt[E]} restyle only {pill(U)} {cnt[U]} change {pill(N)} {cnt[N]} new</div></div>
<table style="width:100%;border-collapse:collapse;margin-top:12px;{BODY};font-size:15px;line-height:1.35;text-align:left;vertical-align:top">
<tr style="{BODY};font-weight:800;font-size:13px;letter-spacing:.05em;color:{GREY}"><th style="padding:8px 0;width:200px">SCREEN</th><th style="width:210px">BOARD</th><th style="width:90px">STATUS</th><th style="width:330px">IN THE WORKING APP TODAY</th><th>TO BUILD</th></tr>{rows}</table>
<div style="{BODY};font-size:14px;color:{GREY};margin-top:18px">“Working app” = the latest prototype copy with the approved fixes (your live link is older). Not in the new screens yet: photos on moments, the if-then plan and the letter to yourself. Keep or drop them?</div></div>'''
open('out/project/Inventory.dc.html','w').write(page('Screen inventory','<div style="position:relative;width:1500px;height:2200px">'+inv+'</div>',w=1500,h=2200))

# ---- flow ----
NODES={}
def n(id,x,y,label,board,col='#fff'):
    NODES[id]=(x,y,label,board,col)
L=[('Start',60),('Every day',220),('Seeds',380),('Wheel',540),('December',700),('January',860),('Settings',1020)]
n('wel',200,45,'Welcome','WelcomeB');n('dwel',200,95,'December welcome','DecWelcome');n('jwel',200,145,'January welcome','JanWelcome');n('name',400,95,'Name','Name');n('pick',590,95,'Make it yours','Petals');n('frev',790,95,'Your flower','PetalReveal',PINK)
n('home',640,220,'Home','HomeC',YEL);n('saved',900,190,'Saved: “Seed planted”','HomeSaved');n('add',900,250,'Add seed (full)','CaptureA')
n('seeds',640,380,'Seeds','Seeds',YEL);n('search',900,350,'Search and filter','SeedsSearch');n('edit',900,410,'Edit seed','SeedEdit');n('date',1150,380,'Change date','SeedDate');n('del',1150,440,'Delete?','SeedDelete')
n('wheel',640,540,'Wheel','Wheel',YEL);n('petal',900,495,'Petal','WheelPetal');n('areas',900,540,'Your petals','WheelAreas');
n('dhome',640,700,'December home','DecHome',YEL);n('words',820,700,'Your words','DecWords');n('mom',980,700,'Moments','DecMoments');n('wpet',1140,700,'Year in petals','DecWheel');n('quiz',1140,752,'Year type (bonus)','Questions');n('prom',1300,700,'Prompts','DecPrompts');n('ahead',1440,700,'Looking ahead','DecAhead');n('recap',1590,700,'Recap','RecapA',PINK);n('share',1725,665,'Save, share','RecapShare');n('done',1725,735,'Recap done','RecapDone')
n('jhome',640,860,'January home','JanHome',YEL);n('ny',900,825,'Fresh 2027 home','NewYearHome');n('past',1150,870,'Past years','PastYears');n('rtab',900,915,'Recap tab (Feb–Nov)','RecapTab')
n('set',640,1020,'Settings','Settings',YEL);n('app',900,966,'Appearance','Appearance');n('bak',900,1004,'Backup','Backup');n('pri',900,1042,'Privacy','Privacy');n('help',900,1080,'Help','Help');n('clr',1150,1042,'Clear everything?','PrivacyClear')
E_=[('wel','name'),('dwel','name'),('jwel','name'),('name','jhome'),('name','pick'),('pick','frev'),('frev','home'),('name','dhome'),('home','saved'),('home','add'),('seeds','search'),('seeds','edit'),('edit','date'),('edit','del'),('wheel','petal'),('wheel','areas'),
('dhome','words'),('words','mom'),('mom','wpet'),('wpet','quiz'),('wpet','prom'),('quiz','prom'),('prom','ahead'),('ahead','recap'),('recap','share'),('recap','done'),('jhome','ny'),('jhome','words'),('past','recap'),('rtab','past'),('jhome','past'),('set','app'),('set','bak'),('set','pri'),('pri','clr'),('set','help')]
W_=lambda lab:max(110,len(lab)*8.2+30)
svg=''
for a,b in E_:
    x1,y1,la=NODES[a][0],NODES[a][1],NODES[a][2];x2,y2,lb=NODES[b][0],NODES[b][1],NODES[b][2]
    sx=x1+W_(la)/2;ex=x2-W_(lb)/2
    if ex<sx: sx,ex=x1,x2
    dash='stroke-dasharray="6 6"' if (a,b) in [('jhome','words'),('past','recap'),('wpet','quiz'),('quiz','prom')] else ''
    svg+=f'<path d="M{sx} {y1} C {sx+60} {y1}, {ex-60} {y2}, {ex-8} {y2}" fill="none" stroke="#9C95AE" stroke-width="2" {dash} marker-end="url(#ar)"></path>'
nodes=''
for id,(x,y,lab,bd,c) in NODES.items():
    w=W_(lab);nodes+=f'<a href="{bd}.dc.html" style="position:absolute;left:{x-w/2:.0f}px;top:{y-17}px;width:{w:.0f}px;height:34px;border-radius:999px;background:{c};box-shadow:0 1px 3px rgba(23,20,43,.12);display:flex;align-items:center;justify-content:center;{BODY};font-weight:700;font-size:14px;color:{INK};text-decoration:none">{lab}</a>'
lanes=''.join(f'<div style="position:absolute;left:0;right:0;top:{y-70 if i else 0}px;height:{160 if i else 170}px;{"background:rgba(255,255,255,.45);" if i%2 else ""}"></div><div style="position:absolute;left:40px;top:{y-12}px;{DISP};font-size:18px;font-weight:900">{t}</div>' for i,(t,y) in enumerate(L))
flow=f'''<div style="position:absolute;inset:0;background:{PAPER};color:{INK};overflow:hidden">{lanes}
<svg style="position:absolute;inset:0;width:100%;height:100%"><defs><marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#9C95AE"></path></marker></defs>{svg}</svg>{nodes}
<div style="position:absolute;right:40px;top:40px;text-align:right;{BODY};font-size:15px;line-height:1.5;color:{GREY}"><div style="{DISP};font-size:32px;font-weight:900;color:{INK}">User flow</div>Yellow = the four tabs and the seasonal homes. Click any box to open it.<br>Dashed = optional or later. Every December step can be skipped.<br>Home follows the season: Feb–Nov capture, December wrap, January choose.</div></div>'''
open('out/project/Flow.dc.html','w').write(page('User flow','<div style="position:relative;width:1800px;height:1100px">'+flow+'</div>',w=1800,h=1100))
