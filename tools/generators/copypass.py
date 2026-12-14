# String patches on staged mirror boards (review point 9 + consistency)
import re,sys,os
D=sys.argv[1] if len(sys.argv)>1 else "stage/project"
def P(f,pairs,count_check=True):
    p=f"{D}/{f}.dc.html"; s=open(p).read(); o=s
    for a,b in pairs:
        if a not in s: print("MISSING",f,"::",a[:70]); continue
        s=s.replace(a,b)
    if s!=o: open(p,"w").write(s); print("patched",f)
CHEV='<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 6l6 6-6 6"></path></svg>'
# Name screens
for f in ["Name","NameDec","NameJan"]:
    P(f,[("You do you, change it anytime :)","You can change it anytime.")])
# Welcomes: one headline, same three points, only the season line changes, one button
for f in ["WelcomeB","JanWelcome","DecWelcome"]:
    P(f,[("Start planning","Let's go"),(">Wrap my year</a>",">Let's go</a>"),
         ("Your 2026, ","Your year, "),("Your 2027, ","Your year, ")])
P("WelcomeB",[("<b style=\"font-weight:800\">Plant</b> the highs, lows and in‑betweens","<b style=\"font-weight:800\">Plant</b> the highs, the lows, the in-betweens"),
              ("into a recap every December","your year every December")])
s=open(f"{D}/WelcomeB.dc.html").read()
m=re.search(r'<b style="font-weight: ?800">Bloom</b>',s)
if m: s=s.replace(m.group(0),'<b style="font-weight:800">Wrap</b>'); open(f"{D}/WelcomeB.dc.html","w").write(s); print("patched WelcomeB Bloom->Wrap")
def welcome_text(f):
    s=open(f"{D}/{f}.dc.html").read()
    return re.findall(r'<span><b style="font-weight: ?800">([^<]*)</b>([^<]*)</span>',s)
for f in ["WelcomeB","DecWelcome","JanWelcome"]: print(f,welcome_text(f))
# Same list on all three welcomes (copied from WelcomeB); only line 3 changes by season
def listblock(s):
    i=s.index("</h1>")+5; j=s.index('<a href="',i); return i,j
wb=open(f"{D}/WelcomeB.dc.html").read(); i,j=listblock(wb); LIST=wb[i:j]
assert "your year every December" in LIST
for f,line in [("DecWelcome","2026 now, from what you remember"),("JanWelcome","up 2026 first, or start fresh")]:
    s=open(f"{D}/{f}.dc.html").read(); a,b=listblock(s)
    s=s[:a]+LIST.replace("your year every December",line)+s[b:]
    open(f"{D}/{f}.dc.html","w").write(s); print("list",f)
# Part of life -> Petal
P("CaptureA",[("Which part of life? ","Which petal? ")])
for f in ["SeedDate","SeedDelete"]: P(f,[(">Part of life <",">Petal <")])
# Home header pill = the year, always
P("DecHome",[(">December</span>",">2026</span>")]); P("DecHomeNew",[(">December</span>",">2026</span>")])
P("JanHome",[(">January</span>",">2027</span>")]); P("JanHomeNew",[(">January</span>",">2027</span>")])
# Empty states: one title, a single word is enough, then the season part
P("NewYearHome",[("A fresh year, new buds","Your first 2027 seed goes here"),
   ("Your 2026 seeds are safe in Recap. Plant the first seed of 2027 whenever you’re ready.","A single word is enough. Your 2026 seeds are safe in Recap.")])
P("DecHomeNew",[("No seeds yet, and that’s fine","Your first seed goes here"),
   ("Wrap 2026 from what you remember, or plant one now. A single word is enough.","A single word is enough. Or wrap 2026 from what you remember.")])
P("SeedsEmpty",[("No seeds yet<","Your first seed goes here<")])
# Seal button on the logo board
P("LogoPlaces",[("Seal it and make my recap","Seal my hopes"),("The Free Spirit · 2027: rest","The Free Spirit"),("Full, tender, <i>brave.</i>","Full, <i>tender.</i>")])
# Recap card: words from the person, no 2027 word on the card
for f in ["RecapShare","RecapDone"]:
    P(f,[("Full, tender, brave.","Full, tender."),("The Free Spirit · 2027: rest","The Free Spirit")])
P("RecapShare",[('<a href="RecapA.dc.html" style="font-family:\'Archivo\',sans-serif;font-weight:700;font-size:16px;color:#2445FF;text-decoration:none">Done</a>',
                 '<a href="PlantIntro.dc.html" style="font-family:\'Archivo\',sans-serif;font-weight:700;font-size:16px;color:#2445FF;text-decoration:none">Done</a>')])
P("RecapDone",[('<a href="DecAhead.dc.html"','<a href="MyHopes.dc.html"'),(">Planted for 2027<",">My 2027 hopes<"),(">rest · 6 hopes<",">6 hopes · rest<")])
# Recap tab: hopes now live on Home and in My hopes
s=open(f"{D}/RecapTab.dc.html").read()
i=s.find(">Plant 2027</h2>")
if i>0:
    j=s.find('<a href="#"',i); s=s[:j]+'<a href="MyHopes.dc.html"'+s[j+len('<a href="#"'):]
    s=s.replace(">Plant 2027</h2>",">Hopes</h2>").replace("Hopes for 2027","My 2026 hopes").replace("Opens in December, after your wrap","A hope for any petal. Change it any time.")
    open(f"{D}/RecapTab.dc.html","w").write(s); print("patched RecapTab")
# Settings: Nudge me + Download my year
s=open(f"{D}/Settings.dc.html").read()
row=lambda href,label,val:('<div style="position:relative"><a href="%s" style="display:flex;align-items:center;gap:12px;min-height:54px;padding:8px 14px 8px 16px;text-decoration:none;color:#17142B"><span style="flex:1;display:flex;flex-direction:column;gap:1px"><span style="font-family:\'Archivo\',sans-serif;font-weight:600;font-size:16px">%s</span></span><span style="font-family:\'Archivo\',sans-serif;font-size:15px;color:#4A4560">%s</span><span style="color:#4A4560">%s</span></a><span style="position:absolute;left:16px;right:0;bottom:0;height:1px;background:rgba(23,20,43,.08)"></span></div>'%(href,label,val,CHEV))
if "Nudges.dc.html" not in s:
    k=s.find('<div style="position:relative"><a href="WheelAreas.dc.html"')
    s=s[:k]+row("Nudges.dc.html","Nudge me","Off")+s[k:]
s=s.replace(">Backup and restore<",">Download my year<").replace(">Saved 2 Dec<",">Last 2 Dec<")
open(f"{D}/Settings.dc.html","w").write(s); print("patched Settings")
# Home cards: My hopes (planted) and a one-time nudge card for newcomers
HOPES=lambda yr,sub:('<a data-yb="hopes" href="MyHopes.dc.html" style="display:flex;align-items:center;gap:12px;background:#fff;border-radius:18px;padding:8px 14px 8px 10px;text-decoration:none;color:#17142B"><svg viewBox="0 0 40 40" width="32" height="32" aria-hidden="true"><path d="M20 3C28 11 28 27 20 37C12 27 12 11 20 3Z" fill="#FF4FB0"></path><circle cx="20" cy="21" r="3.2" fill="#FFE14D"></circle></svg><span style="flex:1;display:flex;flex-direction:column;gap:1px"><span style="font-family:\'Archivo\',sans-serif;font-weight:800;font-size:16px">My %s hopes</span><span data-yb="hopes-sub" style="font-family:\'Archivo\',sans-serif;font-size:14px;color:#4A4560">%s</span></span><span style="color:#4A4560">%s</span></a>'%(yr,sub,CHEV))
NUDGE=('<div data-yb="nudge" style="background:#fff;border-radius:18px;padding:12px 14px;display:flex;align-items:center;gap:12px"><span style="flex:1;display:flex;flex-direction:column;gap:2px"><span style="font-family:\'Archivo\',sans-serif;font-weight:800;font-size:16px">Want a gentle nudge?</span><span style="font-family:\'Archivo\',sans-serif;font-size:14px;line-height:1.35;color:#4A4560">Monthly for seeds. Every 3 months for your Wheel of Life.</span></span><span style="flex:none;display:flex;flex-direction:column;align-items:center;gap:4px"><a href="Nudges.dc.html" style="background:#2445FF;color:#fff;border-radius:999px;padding:9px 14px;font-family:\'Archivo\',sans-serif;font-weight:700;font-size:15px;text-decoration:none">Nudge me</a><a href="#" data-yb="nudge-off" style="font-family:\'Archivo\',sans-serif;font-weight:600;font-size:14px;color:#2445FF;text-decoration:none;padding:2px 6px">Not now</a></span></div>')
LATELY='<div style="display:flex;justify-content:space-between;align-items:baseline"><h2 style="margin:0;font-family:\'Archivo\',sans-serif;font-weight:800;font-size:19px">Lately</h2>'
def addcard(f,card):
    s=open(f"{D}/{f}.dc.html").read()
    if 'data-yb="%s"'%card[9:card.index('"',9)] in s: return
    k=s.find(LATELY)
    if k<0: print("NO LATELY",f); return
    open(f"{D}/{f}.dc.html","w").write(s[:k]+card+s[k:]); print("card",f)
addcard("HomeC",HOPES("2026","6 hopes · rest"))
addcard("NewYearHome",HOPES("2027","6 hopes · rest"))
addcard("HomeEmpty",NUDGE)
P("RecapDone",[('padding:5px 10px;border-radius:999px">December</span>','padding:5px 10px;border-radius:999px">2026</span>')])
for f in ["WelcomeB","DecWelcome","JanWelcome"]:
    P(f,[("the highs, the lows, the in-betweens</span>","the highs, the lows, the in‑betweens</span>")])
# council fixes
P("Backup",[("in case you change phones or clear your browser.","in case you change or reset your phone.")])
for f in ["DecHome","DecHomeNew"]: P(f,[(">Anything else to plant?<",">A few words…<")])
