# Adds a short "Why do it?" to WheelIntro and tightens the copy so it fits. Idempotent.
import sys,os
p=os.path.join(sys.argv[1],'WheelIntro.dc.html')
t=open(p).read()
if 'data-yb-why' in t and 'data-yb-fit' in t: print('whypass: already'); sys.exit()
H="<div style=\"display:flex;flex-direction:column;gap:4px\"><div style=\"font-family:'Archivo',sans-serif;font-weight:800;font-size:17px\">"
B="</div><div style=\"font-family:'Archivo',sans-serif;font-size:16px;line-height:1.45\">"
R=[("Rate how satisfied you feel with each, from 1 to 10. Join the dots and you see your shape: where life feels full and where it feels thin.</div>",
    "Rate how satisfied you feel with each, from 1 to 10, and you see your shape: what feels full, and what has room to grow.</div>\n"
    +H.replace('<div style="display:flex','<div data-yb-why style="display:flex',1)+"Why do it?"+B
    +"Busy weeks pull your attention to one or two things. Seeing every part side by side helps you notice what you’d like more of, and where to put a little care next.</div></div>"),
   ("Most people pick 8. Anywhere from 6 to 12 works. Choose the parts your life is made of.","Most people pick 8. Anywhere from 6 to 12 works."),
   ("Twice a year: in your December wrap, and once in June if you like. What you do with it matters more than how often.","Twice a year: in your December wrap, and once in June if you like.")]
if 'data-yb-why' in t: R=[]
# fit on one screen: flower sits beside the title
F=[("<h1 style=\"margin:0;","<div data-yb-fit style=\"display:flex;align-items:center;justify-content:space-between;gap:10px\"><h1 style=\"margin:0;"),
   ("of Life?</h1>\n<div style=\"display:flex;justify-content:center\"><svg","of Life?</h1>\n<div style=\"display:flex;justify-content:center;flex:none\"><svg"),
   ("style=\"width:170px;height:170px;overflow:visible\">","style=\"width:92px;height:92px;overflow:visible\">"),
   ("padding:0 26px 20px;display:flex;flex-direction:column;gap:18px","padding:0 26px 20px;display:flex;flex-direction:column;gap:16px")]
F.append(('stroke-width="1.5"></circle></svg></div>','stroke-width="1.5"></circle></svg></div></div>'))
if 'data-yb-fit' not in t: R=R+F
for a,b in R:
    assert t.count(a)==1,a[:40]
    t=t.replace(a,b)
open(p,'w').write(t); print('whypass: done')
