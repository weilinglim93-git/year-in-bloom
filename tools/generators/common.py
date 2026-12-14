import os
CSS='../assets/yib.css'
CSS2='../assets/yib2.css'
FONTS='https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&family=Instrument+Serif:ital@0;1&family=Bricolage+Grotesque:opsz,wght@12..96,200..800&display=swap'
BQ=open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'design', 'assets', 'bq.svg')).read()
INK='#17142B';PAPER='#FAF7F0';COB='#2445FF';SKY='#4CC2FF';PINK='#FF4FB0';YEL='#FFE14D';GRN='#18B26B';LIL='#B69CFF';CORAL='#FF7A66';ORG='#FF9A3C'
DISP="font-family:'Archivo',sans-serif;font-stretch:125%;font-weight:800;letter-spacing:-.02em"
SERIF="font-family:'Instrument Serif',serif;font-weight:400"
BODY="font-family:'Archivo',sans-serif"
def page(title,body,props='{}',logic='renderVals() { return {}; }',w=390,h=844):
    from almond import almondize
    return almondize(_page(title,body,props,logic,w,h))
def _page(title,body,props='{}',logic='renderVals() { return {}; }',w=390,h=844):
    import json
    p=json.loads(props);p['$preview']={'width':w,'height':h}
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
<link rel="stylesheet" href="{CSS}">
<link rel="stylesheet" href="{CSS2}">
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="{FONTS}">
<style>
body{{margin:0;background:{PAPER}}}
a{{color:{COB}}}a:hover{{color:#1530c0}}
input::placeholder{{color:rgba(23,20,43,.38)}}
</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{json.dumps(p).replace("&","&amp;").replace("'","&#39;")}'>
class Component extends DCLogic {{
{logic}
}}
</script>
</body>
</html>
'''
GRADS={
 'meadow':('#A9CF8E',['#F27AB8','#F7D64A','#9C86EE','#6FBF73']),
 'haze':('#F4E6F0',['#F9A9CB','#8EC5FF','#FFC6A3','#C9B8FF']),
 'glow':('#1B1745',['#3A45F0','#E64FAE','#9B7BFF','#FF9F7A']),
 'dawn':('#FBF8EC',['#FFEB8A','#BDF0D2','#C9E2FF','#FFD1E6']),
 'spring':('#FFF3F8',['#FFA8D2','#B8F0CF','#FFF09A','#BFD8FF']),
 'summer':('#FFF7DA',['#FFD43B','#5CC8FF','#FF8A73','#FF9BD0']),
 'autumn':('#FFEEDF',['#FF9A3C','#FF6F61','#C3A6FF','#FFC94D']),
 'winter':('#EEF3FF',['#8FB8FF','#D2C2FF','#B5ECFF','#FFD6EC']),
}
def grad(k,blur=60,radius=0):
    b,c=GRADS[k]
    r=f'border-radius:{radius}px;' if radius else ''
    return f'''<div aria-hidden="true" style="position:absolute;inset:0;overflow:hidden;{r}background:{b}">
<div class="yb-blob yb-drift" style="width:80%;height:60%;left:-20%;top:-12%;background:{c[0]};filter:blur({blur}px)"></div>
<div class="yb-blob yb-drift2" style="width:70%;height:60%;right:-25%;top:12%;background:{c[1]};filter:blur({blur}px)"></div>
<div class="yb-blob yb-drift" style="width:85%;height:55%;left:-5%;bottom:-20%;background:{c[2]};filter:blur({blur}px)"></div>
<div class="yb-blob yb-drift2" style="width:45%;height:40%;left:30%;top:38%;background:{c[3]};filter:blur({blur}px);opacity:.85"></div>
<div class="yb-grain"></div>
</div>'''
def gflower(size='100%',core=YEL,op=.5,cls='yb-spin'):
    petals=''.join(f'<ellipse cx="100" cy="56" rx="30" ry="50" fill="rgba(255,255,255,{op})" stroke="rgba(255,255,255,.85)" stroke-width="1" transform="rotate({a} 100 100)"></ellipse>' for a in (0,72,144,216,288))
    return f'<svg viewBox="0 0 200 200" aria-hidden="true" class="{cls}" style="width:{size};height:auto;overflow:visible;display:block"><g style="filter:blur(.6px)">{petals}<circle cx="100" cy="100" r="15" fill="{core}" opacity=".95"></circle></g></svg>'
SH={
 'blob':'M32 4c15 0 27 10 27 25S48 61 31 60 4 50 5 34 17 4 32 4z',
 'burst':'M32 3l6 11 12-4-3 12 12 6-11 7 6 11-13-1-2 13-9-9-9 9-2-13-13 1 6-11-11-7 12-6-3-12 12 4z',
 'arch':'M9 60V31a23 23 0 0 1 46 0v29z',
 'clover':'M32 6a13 13 0 0 1 13 13 13 13 0 0 1 0 26 13 13 0 0 1-26 0 13 13 0 0 1 0-26A13 13 0 0 1 32 6z',
 'pill':'M20 8h24a16 16 0 0 1 16 16v16a16 16 0 0 1-16 16H20A16 16 0 0 1 4 40V24A16 16 0 0 1 20 8z',
 'tri':'M32 5c2 0 3 1 4 3l22 42c2 4 0 7-4 7H10c-4 0-6-3-4-7L28 8c1-2 2-3 4-3z',
 'moon':'M56 40A25 25 0 1 1 25 7a19 19 0 0 0 31 33z',
 'scallop':'M32 4l7 6 9-2 3 9 9 3-2 9 6 7-6 7 2 9-9 3-3 9-9-2-7 6-7-6-9 2-3-9-9-3 2-9-6-7 6-7-2-9 9-3 3-9 9 2z',
}
IC={'health':'M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10zM7.5 11.5h2.5l1.5-2.5 1.5 4.5 1.5-2h2','fun':'M4 20l4-11 7 7zM14.5 4v2.5M18 8.5h2.5M17.5 4.5l-1.8 1.8M10.5 7.5c1.2-1.2 1.2-2.4 0-3.5','community':'M9 11a3 3 0 1 0 0-6a3 3 0 1 0 0 6M3 19c0-3 2.7-5 6-5s6 2 6 5M16.5 10.5a2.5 2.5 0 1 0 0-5M17 13.5c2.4.3 4 2 4 4.5','side':'M9.5 18h5M10.5 21h3M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z',
 'love':'M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z',
 'family':'M5.5 8a2.5 2.5 0 1 0 5 0a2.5 2.5 0 1 0-5 0M3.5 19c0-3 2-5 4.5-5s4.5 2 4.5 5M14 10a2 2 0 1 0 4 0a2 2 0 1 0-4 0M13.5 19c0-2.4 1.2-4 2.5-4s2.5 1.6 2.5 4',
 'friends':'M4 5h10v7H8l-3 3v-3H4zM15 9h5v6h-1v2.5L16.5 15H12v-1',
 'rest':'M19 14.5A7.5 7.5 0 1 1 9.5 5a6 6 0 0 0 9.5 9.5z',
 'growth':'M12 20v-8M12 12c0-4-3-6-7-6 0 4 3 6 7 6zM12 14c0-3 2.5-5 6-5 0 3-2.5 5-6 5z',
 'money':'M4 12a8 8 0 1 0 16 0a8 8 0 1 0-16 0M14.5 9.5c-.5-1-1.4-1.5-2.5-1.5-1.4 0-2.5.8-2.5 2s1.1 1.6 2.5 2 2.5.8 2.5 2-1.1 2-2.5 2c-1.1 0-2-.5-2.5-1.5',
 'home':'M4 11l8-7 8 7v8.5h-6v-5h-4v5H4z',
 'work':'M4 8h16v11H4zM9 8V5h6v3M4 13h16',
 'move':'M13 3L5 14h6l-1 7 8-11h-6z',
 'travel':'M3 13l18-7-6 15-3-6zM12 15l3-3',
 'makan':'M4 11h16a8 8 0 0 1-16 0zM9 7.5c0-1 1-1.2 1-2.5M13 7.5c0-1 1-1.2 1-2.5',
 'pets':'M12 13c-3 0-5 3-5 5s2 2 5 2 5 0 5-2-2-5-5-5zM7 8.5a1.5 2 0 1 0 3 0a1.5 2 0 1 0-3 0M14 8.5a1.5 2 0 1 0 3 0a1.5 2 0 1 0-3 0M3.5 12.5a1.3 1.6 0 1 0 2.6 0a1.3 1.6 0 1 0-2.6 0M17.9 12.5a1.3 1.6 0 1 0 2.6 0a1.3 1.6 0 1 0-2.6 0',
 'giving':'M12 7.5a2.5 2.5 0 0 1 4 3l-4 4-4-4a2.5 2.5 0 0 1 4-3zM3 15l4 1 4 3h6l4-4',
 'faith':'M12 3c1 5 3 7 8 9-5 2-7 4-8 9-1-5-3-7-8-9 5-2 7-4 8-9z',
 'hobby':'M14 4l6 6-8 8H6v-6zM10 8l6 6',
 'study':'M4 5h6a2 2 0 0 1 2 2v12a2 2 0 0 0-2-2H4zM20 5h-6a2 2 0 0 0-2 2v12a2 2 0 0 1 2-2h6z',
}
CATS=[('love','Love','blob',PINK),('family','Family','arch',ORG),('friends','Friends','scallop',SKY),('rest','Rest','moon',LIL),
 ('growth','Personal growth','clover',GRN),('money','Money','pill',YEL),('home','Home','arch',CORAL),('work','Work & study','pill',COB),
 ('move','Fitness','burst',YEL),('travel','Travel','blob',SKY),('makan','Food','scallop',ORG),('pets','Pets','clover',CORAL),
 ('giving','Giving back','burst',PINK),('faith','Faith & spirituality','tri',LIL),('hobby','Creativity','tri',GRN),('study','Study','moon',COB),
 ('health','Health','burst',CORAL),('fun','Fun & leisure','scallop',LIL),('community','Community','arch',SKY),('side','Side projects','pill',ORG)]
DARK={COB,GRN}
def sticker(k,shape,col,size=56,eyes=False,rot=0,cls='yb-stk'):
    ink='#fff' if col in DARK else INK
    inner=(f'<circle cx="25" cy="31" r="3.4" fill="{ink}"></circle><circle cx="39" cy="31" r="3.4" fill="{ink}"></circle><path d="M27 40q5 4 10 0" fill="none" stroke="{ink}" stroke-width="2.4" stroke-linecap="round"></path>' if eyes
      else f'<g transform="translate(18.4 18.4) scale(1.13)" fill="none" stroke="{ink}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="{IC[k]}"></path></g>')
    return f'<svg viewBox="0 0 64 64" aria-hidden="true" class="{cls}" style="width:{size}px;height:{size}px;overflow:visible;transform:rotate({rot}deg)"><path d="{SH[shape]}" fill="{col}" stroke="#fff" stroke-width="3" stroke-linejoin="round"></path>{inner}</svg>'
def stk(k,**kw):
    c=[x for x in CATS if x[0]==k][0]
    return sticker(k,c[2],c[3],**kw)

def tabbar(active='Home',dark=False,links=None):
    links=links or {}
    items=[('Home','M4 11l8-7 8 7v8.5H4z'),('Seeds',IC['growth']),('Wheel','M12 3a9 9 0 1 0 0 18a9 9 0 1 0 0-18M12 3v18M3 12h18'),('Recap',IC['faith'])]
    fg='#fff' if dark else INK
    bg='rgba(23,20,43,.35)' if dark else 'rgba(255,255,255,.86)'
    out=''
    for n,d in items:
        on=n==active
        col=(YEL if dark else COB) if on else fg
        out+=f'<a href="{links.get(n,'#')}" aria-current="{"page" if on else "false"}" style="flex:1;display:flex;flex-direction:column;align-items:center;gap:3px;text-decoration:none;color:{col};{BODY};font-weight:{700 if on else 500};font-size:13px;padding:8px 0"><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="{2.2 if on else 1.8}" stroke-linecap="round" stroke-linejoin="round"><path d="{d}"></path></svg>{n}</a>'
    return f'<nav style="position:absolute;left:16px;right:16px;bottom:18px;height:64px;border-radius:24px;background:{bg};backdrop-filter:blur(14px);display:flex;align-items:center;padding:0 8px;box-shadow:0 1px 0 rgba(23,20,43,.06)">{out}</nav>'
def phone(inner,bg=PAPER):
    return f'<div style="width:390px;height:844px;position:relative;overflow:hidden;background:{bg};color:{INK}">{inner}</div>'
def wm_flower(size, col, rot=0, blend=True, m='0 .5px'):
    p = ''.join(f'<ellipse cx="50" cy="29" rx="15" ry="22" fill="{col}" opacity=".92" transform="rotate({a+rot} 50 50)"></ellipse>' for a in range(0, 360, 72))
    bl = ';mix-blend-mode:multiply' if blend else ''
    return f'<svg viewBox="0 0 100 100" aria-hidden="true" style="width:{size}px;height:{size}px;overflow:visible;flex:none;margin:{m}{bl}">{p}<circle cx="50" cy="50" r="11" fill="{YEL}"></circle></svg>'

def wordmark(col=INK):
    """Logo B: lowercase expanded wordmark, the o's in bloom are two little flowers."""
    bl = col == INK
    return (f'<div role="img" aria-label="Year in Bloom" style="{DISP};font-weight:900;font-size:16px;line-height:1;letter-spacing:-.035em;color:{col};display:flex;align-items:center;white-space:nowrap">'
            f'year in&nbsp;bl{wm_flower(15, PINK, 0, False, "0 -.08em 0 .01em")}{wm_flower(15, SKY, 36, False, "0 -.01em 0 -.08em")}m</div>')

def wordmark_old(col=INK):
    return f'<div style="{DISP};font-size:16px;font-weight:800;color:{col}">Year <span style="{SERIF};font-style:italic;font-stretch:100%;font-size:19px;font-weight:400">in</span> Bloom</div>'

# Four visual themes, two explorations each: (name, base, [big blobs], [translucent layer], iridescent stops)
THEMES={
 'spring':[('Blossom','#FFF2F7',['#FF8CC6','#9BE38F','#FFE45C','#C7A8FF'],['#FFFFFF','#FFC2E0'],'255,180,225|200,255,210|255,245,170|225,205,255'),
           ('Orchard','#F4FFF0',['#B6F27A','#FFB0D6','#FFF08A','#B9B2FF'],['#FFFFFF','#E3FFC9'],'220,255,190|255,200,230|250,255,190|210,210,255')],
 'summer':[('Lido','#FFF5E3',['#FF6F5E','#FFA62B','#FFE14D','#2F7BFF'],['#FFFFFF','#8FD3FF'],'255,170,150|255,225,140|160,215,255|255,200,120'),
           ('Sorbet','#FFF1EC',['#FF8A73','#FFD23F','#3EC6FF','#FF5FA8'],['#FFFFFF','#FFE3B0'],'255,190,170|255,240,160|170,230,255|255,180,215')],
 'autumn':[('Golden hour','#FFF1E4',['#FF8A3D','#A7AE3F','#FFC2A0','#F28DB2'],['#FFFFFF','#FFD9A8'],'255,200,150|230,235,160|255,215,200|250,190,215'),
           ('Persimmon','#FFEFE6',['#FF7A45','#C8C25A','#FFB38A','#E58BC9'],['#FFFFFF','#FFE2C2'],'255,185,150|240,235,170|255,210,185|240,190,230')],
 'winter':[('Frost','#F1F6FF',['#9EC5FF','#CBB9FF','#B4F0DD','#FFD3E8'],['#FFFFFF','#E3F3FF'],'190,220,255|225,210,255|200,255,235|255,220,240'),
           ('Pearl','#F8F8FF',['#D3E3FF','#E2D5FF','#C9F5EA','#FFDCEB'],['#FFFFFF','#FFFFFF'],'200,225,255|235,215,255|205,255,240|255,225,240')],
}
def theme_bg(k,v=0,blur=60,still=False):
    n,base,big,tr,iri=THEMES[k][v]
    st=iri.split('|');cg=','.join(f'rgba({c},.75)' for c in st+[st[0]])
    d1,d2=('','') if still else ('yb-drift','yb-drift2')
    return f'''<div aria-hidden="true" style="position:absolute;inset:0;overflow:hidden;background:{base}">
<div class="yb-blob {d1}" style="width:85%;height:58%;left:-22%;top:-10%;background:{big[0]};filter:blur({blur}px);opacity:.9"></div>
<div class="yb-blob {d2}" style="width:72%;height:55%;right:-26%;top:14%;background:{big[1]};filter:blur({blur}px);opacity:.85"></div>
<div class="yb-blob {d1}" style="width:90%;height:50%;left:-8%;bottom:-18%;background:{big[2]};filter:blur({blur}px);opacity:.85"></div>
<div class="yb-blob {d2}" style="width:50%;height:40%;left:28%;top:36%;background:{big[3]};filter:blur({int(blur*.8)}px);opacity:.75"></div>
<div class="yb-morph" style="width:46%;height:30%;left:8%;top:30%;background:{tr[1]};opacity:.45;filter:blur({int(blur*.3)}px)"></div>
<div class="yb-morph" style="width:38%;height:26%;right:6%;bottom:22%;background:{tr[0]};opacity:.4;filter:blur({int(blur*.25)}px);animation-delay:-5s"></div>
<div class="yb-iri" style="background:conic-gradient({cg})"></div>
<div class="yb-pearl" style="width:60%;height:40%;left:20%;top:8%"></div>
<div class="yb-grain"></div></div>'''
def theme_sw(k,v=0):
    n,base,big,tr,iri=THEMES[k][v]
    return f'radial-gradient(circle at 30% 30%,#fff 0,rgba(255,255,255,0) 35%),linear-gradient(135deg,{big[0]},{big[2]} 50%,{big[3]})'
def petals(cols,n=7,seed=1):
    import random;r=random.Random(seed);out=''
    for i in range(n):
        c=cols[i%len(cols)];x=r.randint(-5,90);d=-r.uniform(0,13);dur=r.uniform(10,16);sz=r.randint(10,18)
        out+=f'<svg viewBox="0 0 20 30" aria-hidden="true" class="yb-petal" style="left:{x}%;width:{sz}px;height:{int(sz*1.5)}px;animation-delay:{d:.1f}s;animation-duration:{dur:.1f}s"><path d="M10 1C16 8 18 18 10 29C2 18 4 8 10 1z" fill="{c}" opacity=".8"></path><path d="M10 4V26" stroke="#fff" stroke-width="1" opacity=".6"></path></svg>'
    return out
PETALS={'spring':['#FF8CC6','#FFFFFF','#C7A8FF'],'summer':['#FF6F5E','#FFE14D','#FFFFFF'],'autumn':['#FF8A3D','#F28DB2','#A7AE3F'],'winter':['#FFFFFF','#CBB9FF','#B4F0DD']}
