#!/usr/bin/env python3
"""Round 4 (keep first, share second). Idempotent.
- New board MyYear: the whole year on one page to keep and reread, Save as PDF.
- RecapDone: Open my 2026 first, Play again second, Send a card row.
- RecapShare: copy says send to someone or post, your call; hard bits never on a card.
Usage: keeppass.py <projdir>
"""
import sys, os, re, json

P = sys.argv[1].rstrip('/') + '/'
MARK = '/*yb-keep*/'

def rd(n): return open(P + n, encoding='utf-8').read()
def wr(n, t): open(P + n, 'w', encoding='utf-8').write(t)

ARROW = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"></path></svg>'
BACK = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 12H5M11 6l-6 6 6 6"></path></svg>'
LOCK = '<svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="11" width="14" height="9" rx="2"></rect><path d="M8 11V8a4 4 0 0 1 8 0v3"></path></svg>'

H = "font-family:'Archivo',sans-serif"
SER = "font-family:'Instrument Serif',serif;font-style:italic;font-weight:400"
LBL = H + ";font-weight:700;font-size:14px;color:#4A4560"
CARD = "background:#fff;border-radius:24px;padding:18px 18px 16px;display:flex;flex-direction:column;gap:10px"

PETALS = [
 {"k": "love", "n": "Love", "c": "#FF4FB0"}, {"k": "family", "n": "Family", "c": "#FF9A3C"},
 {"k": "friends", "n": "Friends", "c": "#4CC2FF"}, {"k": "health", "n": "Health", "c": "#FF7A66"},
 {"k": "work", "n": "Work & study", "c": "#2445FF"}, {"k": "money", "n": "Money", "c": "#FFE14D"},
 {"k": "growth", "n": "Personal growth", "c": "#18B26B"}, {"k": "fun", "n": "Fun & leisure", "c": "#B69CFF"},
 {"k": "makan", "n": "Food", "c": "#FF9A3C"}]
SEEDS = [
 ["CNY at Aunty’s", "family", "Feb"], ["First 5k, slowly", "health", "Mar"],
 ["Started therapy", "growth", "Apr"], ["Dad’s surgery went well", "family", "May"],
 ["Pottery class with Jas", "fun", "Jun"], ["Jas’s wedding", "friends", "Jul"],
 ["Ah Ma’s 90th birthday", "family", "Aug"], ["Said yes to the new role", "work", "Sep"],
 ["Penang food trip", "makan", "Oct"], ["Taylor Swift, finally", "fun", "Oct"],
 ["Survived the launch", "work", "Nov"], ["Supper with the old gang", "friends", "Dec"]]
SCS = {"love": 7, "family": 9, "friends": 8, "health": 4, "work": 6, "money": 3, "growth": 7, "fun": 8, "makan": 9}
LASTS = {"love": 6, "family": 8, "friends": 6, "health": 5, "work": 4, "money": 4, "growth": 5, "fun": 7, "makan": 8}
NOTES = {"family": "Ah Ma’s 90th, and Dad came through.", "money": "New role, but no plan yet.", "health": "Knee, and too many late nights."}
PR = {"proud": "Saying no to the wrong project, and yes to the right one.",
      "hard": "Dad’s surgery in May, and the weeks after.",
      "who": "Mum, Jas and the old gang", "book": "The Year I Said Yes"}

JS = ("renderVals(){const s=this.state||{};const G=(typeof YIB!=='undefined'&&YIB&&YIB.live)?YIB:null;"
 "const PA=" + json.dumps(PETALS) + ";const SD=" + json.dumps(SEEDS) + ";const SCS=" + json.dumps(SCS) + ";"
 "const LS=" + json.dumps(LASTS) + ";const NT=" + json.dumps(NOTES) + ";const PR=" + json.dumps(PR) + ";"
 "const WX=(v)=>v<=2?'Stormy':v<=4?'Rainy':v<=6?'Cloudy':v<=8?'Sunny':'Rainbow';"
 "const A=(G&&G.petals&&G.petals.length)?G.petals:PA;const col={};const nm={};A.forEach(a=>{col[a.k]=a.c;nm[a.k]=a.n});"
 "const yr=(G?(G.year||2027):2027)-1;"
 "const words=G?(G.words||[]):['Full','Tender'];"
 "const seeds=G?(G.seeds||[]).map(x=>[x.t,x.k||'',x.m||'']):SD;"
 "const MO=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];"
 "const FULL={Jan:'January',Feb:'February',Mar:'March',Apr:'April',May:'May',Jun:'June',Jul:'July',Aug:'August',Sep:'September',Oct:'October',Nov:'November',Dec:'December'};"
 "const groups=[];MO.forEach(m=>{const g=seeds.filter(x=>x[2]===m);if(g.length)groups.push({m:FULL[m],n:g.length,list:g.map(x=>({t:x[0],c:col[x[1]]||'#C9C3D6',p:nm[x[1]]||''}))})});"
 "const und=seeds.filter(x=>MO.indexOf(x[2])<0);if(und.length)groups.push({m:'From your wrap',n:und.length,list:und.map(x=>({t:x[0],c:col[x[1]]||'#C9C3D6',p:nm[x[1]]||''}))});"
 "const busy=groups.filter(g=>g.m!=='From your wrap').sort((a,b)=>b.n-a.n)[0];"
 "const sc=G?(G.scores||{}):SCS;const last=G?(G.lastScores||{}):LS;const notes=G?(G.notes||{}):NT;"
 "const sp=A.filter(a=>sc[a.k]).map(a=>{const v=sc[a.k],l=last[a.k],nt=(notes[a.k]||'').trim();return {n:a.n,c:a.c,v:String(v),w:WX(v),pct:(v*10)+'%',note:nt,hasNote:!!nt,was:l?('was '+l):'',hasWas:!!l,up:l&&v>l?'\\u2191':(l&&v<l?'\\u2193':'')}}).sort((a,b)=>b.v-a.v);"
 "const pr=G?(G.prompts||{}):PR;const nh=G?Object.values(G.hopes||{}).filter(x=>(x||'').trim()).length:6;const hw=G?(G.word||''):'rest';const hasLetter=G?!!(G.letter||'').trim():true;"
 "const notice=G?(G.notice||'').trim():'Family and food carried me. Money needs a plan.';"
 "const st=[];if(seeds.length)st.push(seeds.length+(seeds.length===1?' seed':' seeds'));if(sp.length)st.push(sp.length+' petals scored');if(busy&&busy.n>1)st.push('busiest in '+busy.m);"
 "const T=(k)=>(pr[k]||'').trim();"
 "return {yr:String(yr),title:'My '+yr,words:words.length?words.map((w,j)=>j?w.toLowerCase():w.charAt(0).toUpperCase()+w.slice(1).toLowerCase()).join(', ')+'.':'',hasWords:!!words.length,stats:st.join(' \\u00b7 '),"
 "groups:groups,hasSeeds:groups.length>0,noSeeds:!groups.length,petals:sp,hasPetals:sp.length>0,notice:notice,hasNotice:!!notice,"
 "proud:T('proud'),hasProud:!!T('proud'),hard:T('hard'),hasHard:!!T('hard'),who:T('who'),hasWho:!!T('who'),book:T('book'),hasBook:!!T('book'),"
 "hopeLine:(nh||hw)?((nh?nh+(nh===1?' hope':' hopes'):'Your word')+(hw?(nh?' and your word':'')+' \\u201c'+hw+'\\u201d':'')+'.'):'',letterLine:hasLetter?'A letter to December you.':'',hasLetter:hasLetter,ny:String(yr+1),"
 "saved:!!s.saved,save:()=>{this.setState({saved:true});clearTimeout(this._t);this._t=setTimeout(()=>this.setState({saved:false}),2600)}};}")

SEC = lambda title, body, extra='': (
 f'<div style="{CARD}"{extra}><span style="{LBL}">{title}</span>{body}</div>')

seed_body = (
 '<sc-if value="{{ hasSeeds }}" hint-placeholder-val="{{ true }}"><div style="display:flex;flex-direction:column;gap:14px">'
 '<sc-for list="{{ groups }}" as="g" hint-placeholder-count="3"><div style="display:flex;flex-direction:column;gap:6px">'
 f'<div style="display:flex;align-items:baseline;justify-content:space-between"><span style="{H};font-weight:800;font-size:15px">{{{{ g.m }}}}</span><span style="{H};font-size:13px;color:#4A4560">{{{{ g.n }}}}</span></div>'
 '<sc-for list="{{ g.list }}" as="x" hint-placeholder-count="2"><div style="display:flex;align-items:flex-start;gap:10px">'
 '<span style="width:9px;height:9px;border-radius:50%;background:{{ x.c }};margin-top:8px;flex:none"></span>'
 f'<span style="{SER};font-size:20px;line-height:1.2">{{{{ x.t }}}}</span></div></sc-for></div></sc-for></div></sc-if>'
 f'<sc-if value="{{{{ noSeeds }}}}" hint-placeholder-val="{{{{ false }}}}"><span style="{H};font-size:15px;color:#4A4560;line-height:1.4">Your seeds will gather here, month by month.</span></sc-if>')

petal_body = (
 '<div style="display:flex;flex-direction:column;gap:12px"><sc-for list="{{ petals }}" as="p" hint-placeholder-count="4"><div style="display:flex;flex-direction:column;gap:4px">'
 f'<div style="display:flex;align-items:baseline;gap:8px"><span style="{H};font-weight:700;font-size:16px;flex:1">{{{{ p.n }}}}</span>'
 f'<sc-if value="{{{{ p.hasWas }}}}" hint-placeholder-val="{{{{ true }}}}"><span style="{H};font-size:13px;color:#4A4560">{{{{ p.up }}}} {{{{ p.was }}}}</span></sc-if>'
 f'<span style="{H};font-weight:800;font-size:18px">{{{{ p.v }}}}</span><span style="{SER};font-size:16px;color:#4A4560;min-width:56px">{{{{ p.w }}}}</span></div>'
 '<div style="height:6px;border-radius:99px;background:#F1EDF7;overflow:hidden"><div style="height:100%;width:{{ p.pct }};background:{{ p.c }};border-radius:99px"></div></div>'
 f'<sc-if value="{{{{ p.hasNote }}}}" hint-placeholder-val="{{{{ false }}}}"><span style="{SER};font-size:17px;line-height:1.25;color:#17142B">{{{{ p.note }}}}</span></sc-if>'
 '</div></sc-for></div>'
 f'<sc-if value="{{{{ hasNotice }}}}" hint-placeholder-val="{{{{ true }}}}"><div style="border-top:1px solid rgba(23,20,43,.08);padding-top:10px;display:flex;flex-direction:column;gap:2px"><span style="{LBL}">What I noticed</span><span style="{SER};font-size:20px;line-height:1.2">{{{{ notice }}}}</span></div></sc-if>')

def qa(flag, label, val, extra=''):
    return (f'<sc-if value="{{{{ {flag} }}}}" hint-placeholder-val="{{{{ true }}}}"><div style="display:flex;flex-direction:column;gap:2px">'
            f'<span style="{LBL};display:flex;align-items:center;gap:6px">{label}{extra}</span><span style="{SER};font-size:21px;line-height:1.22">{{{{ {val} }}}}</span></div></sc-if>')

prompts_body = ('<div style="display:flex;flex-direction:column;gap:14px">'
 + qa('hasProud', 'Proud of', 'proud')
 + qa('hasHard', 'The hard bits', 'hard', f'<span style="display:inline-flex;align-items:center;gap:4px;color:#4A4560;font-weight:600;font-size:13px">{LOCK} only here</span>')
 + qa('hasWho', 'Who made my year better', 'who')
 + qa('hasBook', 'If it were a book', 'book') + '</div>')

BOARD = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>My year, to keep</title>
<script src="./support.js"></script>
<link rel="stylesheet" href="/_blob/1d1515087925aa691153fe82ff4d3cd9">
<link rel="stylesheet" href="/_blob/57e3beb5402d265fa6ed392784ed1fb3">
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&family=Instrument+Serif:ital@0;1&family=Bricolage+Grotesque:opsz,wght@12..96,200..800&display=swap">
<style>
body{{margin:0;background:#FAF7F0}}
a{{color:#2445FF}}a:hover{{color:#1530c0}}
@keyframes ybToast{{from{{opacity:0;transform:translate(-50%,8px)}}to{{opacity:1;transform:translate(-50%,0)}}}}
{MARK}</style>
</helmet>
<div data-yb-myyear style="width:390px;height:844px;position:relative;overflow:hidden;background:#FAF7F0;color:#17142B">
<div style="position:absolute;inset:0 0 auto 0;height:300px;background:radial-gradient(120% 80% at 20% 0%,#DCE6FF 0%,rgba(220,230,255,0) 60%),radial-gradient(90% 70% at 100% 10%,#FFE0F1 0%,rgba(255,224,241,0) 60%)"></div>
<div style="position:absolute;left:16px;right:16px;top:18px;height:44px;display:flex;align-items:center;justify-content:space-between;z-index:2"><a href="RecapDone.dc.html" aria-label="Back" style="width:44px;height:44px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;color:#17142B">{BACK}</a><span style="{H};font-weight:700;font-size:16px">{{{{ title }}}}</span><span style="min-width:44px"></span></div>
<div style="position:absolute;left:0;right:0;top:72px;bottom:96px;overflow-y:auto;padding:6px 18px 24px;display:flex;flex-direction:column;gap:12px">
<div style="padding:6px 4px 10px;display:flex;flex-direction:column;gap:8px"><span style="{LBL}">Wei’s {{{{ yr }}}}, to keep</span>
<sc-if value="{{{{ hasWords }}}}" hint-placeholder-val="{{{{ true }}}}"><span style="{H};font-stretch:125%;font-weight:900;letter-spacing:-.02em;font-size:38px;line-height:1">{{{{ words }}}}</span></sc-if>
<span style="{H};font-size:15px;color:#4A4560">{{{{ stats }}}}</span></div>
{SEC('Seeds, month by month', seed_body)}
<sc-if value="{{{{ hasPetals }}}}" hint-placeholder-val="{{{{ true }}}}">{SEC('My Wheel of Life · out of 10', petal_body)}</sc-if>
{SEC('In my own words', prompts_body)}
<div style="{CARD};background:#F3EEFF"><span style="{LBL}">Planted for {{{{ ny }}}}</span><span style="{H};font-size:16px;line-height:1.4">{{{{ hopeLine }}}} <sc-if value="{{{{ hasLetter }}}}" hint-placeholder-val="{{{{ true }}}}">{{{{ letterLine }}}}</sc-if></span><span style="{H};font-size:14px;color:#4A4560">Sealed till your {{{{ ny }}}} wrap.</span></div>
<span style="{H};font-size:13px;color:#4A4560;text-align:center;padding:6px 10px 0;line-height:1.4">Only you see this page. Your hard bits never go on a card.</span>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;padding:12px 16px 26px;background:linear-gradient(rgba(250,247,240,0),#FAF7F0 30%);display:flex;gap:8px;z-index:2">
<button data-yb-pdf onclick="{{{{ save }}}}" style="flex:1.3;border:0;cursor:pointer;background:#17142B;color:#fff;{H};font-weight:700;font-size:17px;padding:16px;border-radius:999px">Save as PDF</button>
<a href="RecapShare.dc.html" style="flex:1;display:block;text-align:center;background:#fff;color:#17142B;{H};font-weight:700;font-size:17px;padding:16px;border-radius:999px;text-decoration:none">Send a card</a></div>
<sc-if value="{{{{ saved }}}}" hint-placeholder-val="{{{{ false }}}}"><div role="status" style="position:absolute;left:50%;bottom:104px;transform:translateX(-50%);background:#17142B;color:#fff;{H};font-weight:600;font-size:15px;padding:12px 18px;border-radius:999px;white-space:nowrap;animation:ybToast .25s ease-out;z-index:3">✓ Saved to Files · My {{{{ yr }}}}.pdf</div></sc-if>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview": {{"width": 390, "height": 844}}}}'>
class Component extends DCLogic {{
{JS}
}}
</script>
</body>
</html>
'''

def board():
    wr('MyYear.dc.html', BOARD)
    cj = json.load(open(P + 'canvas.json'))
    b = cj['boards']
    b['MyYear.dc.html'] = {"h": 844, "w": 390, "is_interactive": True, "x": 3510, "y": 7500, "title": "My year, to keep (save as PDF)"}
    if 'MyYear.dc.html' not in cj['order']:
        cj['order'].insert(cj['order'].index('MyHopes.dc.html') + 1, 'MyYear.dc.html')
    json.dump(cj, open(P + 'canvas.json', 'w'), ensure_ascii=False)

def recapdone():
    n = 'RecapDone.dc.html'; t = rd(n)
    if 'data-yb-openyear' in t: return
    btn = "flex:1;display:block;text-align:center;background:{bg};color:{fg};font-family:'Archivo',sans-serif;font-weight:700;font-size:17px;padding:16px;border-radius:999px;text-decoration:none"
    old = re.search(r'<a href="RecapA\.dc\.html" class="yb-btn"[^>]*>Play again</a><a href="RecapShare\.dc\.html" class="yb-btn"[^>]*>Save card</a>', t)
    assert old, 'RecapDone buttons'
    new = (f'<a href="MyYear.dc.html" data-yb-openyear class="yb-btn" style="{btn.format(bg="#17142B", fg="#fff")}">Open my 2026</a>'
           f'<a href="RecapA.dc.html" class="yb-btn" style="{btn.format(bg="#fff", fg="#17142B")}">Play again</a>')
    t = t[:old.start()] + new + t[old.end():]
    row = ('<div style="position:relative"><a href="RecapShare.dc.html" data-yb-sendcard style="display:flex;align-items:center;gap:12px;min-height:54px;padding:8px 14px 8px 16px;text-decoration:none;color:#17142B">'
           "<span style=\"flex:1;display:flex;flex-direction:column;gap:1px\"><span style=\"font-family:'Archivo',sans-serif;font-weight:600;font-size:16px\">Send a card</span></span>"
           "<span style=\"font-family:'Archivo',sans-serif;font-size:15px;color:#4A4560\">You pick what shows</span>"
           f'<span style="color:#4A4560">{ARROW}</span></a><span style="position:absolute;left:16px;right:0;bottom:0;height:1px;background:rgba(23,20,43,.08)"></span></div>')
    i = t.find('<div style="position:relative"><a href="DecWords.dc.html"')
    assert i > 0
    t = t[:i] + row + t[i:]
    wr(n, t)

def recapshare():
    n = 'RecapShare.dc.html'; t = rd(n)
    if MARK in t: return
    a = "Share opens your phone's own options, like Instagram, TikTok and WhatsApp."
    if a in t:
        t = t.replace(a, 'Send it to one person, a group chat, or post it. Your call. Your hard bits never go on a card.')
    t = t.replace('</style>', MARK + '</style>', 1)
    wr(n, t)


def recapa():
    n = 'RecapA.dc.html'; t = rd(n)
    if 'data-yb-seedstat' in t: return
    # fuller seeds slide: count, busiest month, month strip
    a = 'const seeds=G?(G.seeds||[]).slice(0,5)'
    assert a in t, 'RecapA seeds'
    calc = ("const _MO=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];"
            "const _hist=G?_MO.map(m=>(G.seeds||[]).filter(x=>x.m===m).length):[1,3,2,2,1,2,1,3,2,4,2,1];"
            "const _all=G?(G.seeds||[]).length:24;const _mx=Math.max(1,..._hist);const _bi=_hist.indexOf(Math.max(..._hist));"
            "const _FULL=['January','February','March','April','May','June','July','August','September','October','November','December'];"
            "const SEEDSTAT={seedLine:_all+(_all===1?' seed':' seeds')+(_hist[_bi]>1?' · busiest in '+_FULL[_bi]:''),"
            "seedMore:_all>5?'Plus '+(_all-5)+' more in My '+((G?(G.year||2027):2027)-1)+'.':'All of them are in My '+((G?(G.year||2027):2027)-1)+'.',"
            "hasStrip:_hist.some(v=>v>0),strip:_hist.map((v,j)=>({h:(v?6+Math.round(v/_mx*30):3)+'px',bg:v?'#17142B':'rgba(23,20,43,.15)',l:_MO[j].charAt(0)}))};")
    t = t.replace(a, calc + a, 1)
    b = 'return Object.assign(r,{bloomed:'
    assert b in t
    t = t.replace(b, 'return Object.assign(r,SEEDSTAT,{sendSlide:()=>{this.setState(Object.assign({},this.state||{},{sent:true}));clearTimeout(this._st);this._st=setTimeout(()=>this.setState(Object.assign({},this.state||{},{sent:false})),2400)},sent:!!(this.state||{}).sent,bloomed:', 1)
    strip = ('<div data-yb-seedstat="1" class="yb-rise3" style="position:absolute;left:28px;right:28px;top:648px;display:flex;flex-direction:column;gap:8px">'
             "<span style=\"font-family:'Archivo',sans-serif;font-weight:800;font-size:17px\">{{ seedLine }}</span>"
             '<sc-if value="{{ hasStrip }}" hint-placeholder-val="{{ true }}"><div style="display:flex;align-items:flex-end;gap:6px;height:36px"><sc-for list="{{ strip }}" as="b" hint-placeholder-count="12"><span style="flex:1;height:{{ b.h }};background:{{ b.bg }};border-radius:4px"></span></sc-for></div>'
             "<div style=\"display:flex;gap:6px\"><sc-for list=\"{{ strip }}\" as=\"b\" hint-placeholder-count=\"12\"><span style=\"flex:1;text-align:center;font-family:'Archivo',sans-serif;font-weight:600;font-size:13px;color:#4A4560\">{{ b.l }}</span></sc-for></div></sc-if>"
             "<span style=\"font-family:'Archivo',sans-serif;font-size:15px;color:#4A4560\">{{ seedMore }}</span></div>")
    c = '</div></sc-for></div></sc-if><sc-if value="{{ s_noseeds }}"'
    assert c in t, 'seeds end'
    t = t.replace(c, '</div></sc-for>' + strip + '</div></sc-if><sc-if value="{{ s_noseeds }}"', 1)
    # send one slide: who + words slides
    SEND = ('<button type="button" data-yb-send="1" aria-label="Send this slide" onClick="{{ sendSlide }}" style="all:unset;cursor:pointer;position:relative;z-index:6;align-self:flex-start;display:inline-flex;align-items:center;gap:8px;height:44px;padding:0 18px;border-radius:999px;background:rgba(255,255,255,.85);color:#17142B;'
            "font-family:'Archivo',sans-serif;font-weight:700;font-size:15px\">"
            '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 15V4M7 9l5-5 5 5M5 14v5h14v-5"></path></svg>{LBL}</button>'
            '<sc-if value="{{ sent }}" hint-placeholder-val="{{ false }}"><span role="status" style="font-family:\'Archivo\',sans-serif;font-size:14px;color:#4A4560">Your phone’s share options open here.</span></sc-if>')
    w = 'line-height:1.05;color:#2445FF">{{ who }}</div>'
    assert w in t, 'who slide'
    t = t.replace(w, w + SEND.replace('{LBL}', 'Send this to them'), 1)
    wr(n, t)

def sharewall():
    n = 'RecapShare.dc.html'; t = rd(n)
    if 'data-yb-size' in t: return
    a = '<div style="position:absolute;left:70px;top:40px"><div data-yb-card="1" style="position:relative;width:250px;height:375px;'
    assert a in t, 'card wrapper'
    t = t.replace(a, '<div style="position:absolute;left:{{ cl }};top:40px;transition:left .25s"><div data-yb-card="1" style="position:relative;width:{{ cw }};height:375px;transition:width .25s;', 1)
    t = t.replace('bottom:0;height:330px;background:#FAF7F0', 'bottom:0;height:384px;background:#FAF7F0', 1)
    seg = ('<div data-yb-size="1" role="tablist" style="display:flex;background:#EFEAF5;border-radius:999px;padding:4px">'
           '<button type="button" role="tab" onClick="{{ toCard }}" style="all:unset;cursor:pointer;flex:1;text-align:center;height:36px;line-height:36px;border-radius:999px;background:{{ cardBg }};font-family:\'Archivo\',sans-serif;font-weight:700;font-size:15px">Card</button>'
           '<button type="button" role="tab" onClick="{{ toWall }}" style="all:unset;cursor:pointer;flex:1;text-align:center;height:36px;line-height:36px;border-radius:999px;background:{{ wallBg }};font-family:\'Archivo\',sans-serif;font-weight:700;font-size:15px">Wallpaper</button></div>')
    b = '<div style="display:flex;gap:10px"><button type="button" class="yb-btn" onClick="{{ saveCard }}"'
    assert b in t, 'share buttons'
    t = t.replace(b, seg + b, 1)
    t = t.replace('>Save card</button>', '>{{ saveLbl }}</button>', 1)
    old = "return Object.assign(YBCARD(G,G?G.card:null,G?G.cardTheme:null),{toast:!!s.toast,toastTxt:s.toast||'',saveCard:()=>this.setState({toast:'Saved to your photos'}),"
    assert old in t, 'share js'
    new = ("const wp=!!s.wall;const C0=G?G.card:null;const C1=wp?Object.assign({},C0||{},{name:false}):C0;"
           "return Object.assign(YBCARD(G,C1,G?G.cardTheme:null),{cw:wp?'173px':'250px',cl:wp?'108px':'70px',cardBg:wp?'transparent':'#fff',wallBg:wp?'#fff':'transparent',"
           "toCard:()=>this.setState({wall:false,toast:''}),toWall:()=>this.setState({wall:true,toast:''}),saveLbl:wp?'Save wallpaper':'Save card',"
           "toast:!!s.toast,toastTxt:s.toast||'',saveCard:()=>this.setState({toast:wp?'Saved to your photos. No name on it.':'Saved to your photos'}),")
    t = t.replace(old, new, 1)
    wr(n, t)

def sealpdf():
    n = 'LetterSeal.dc.html'; t = rd(n)
    if 'data-yb-sealpdf' in t: return
    a = 'color:#4A4560">{{ copySub }}</span></span>'
    assert a in t, 'seal copysub'
    t = t.replace('font-size:16px">Keep a copy of your year?</span>', 'font-size:16px">Keep a copy?</span>', 1)
    t = t.replace(a, 'color:#4A4560">{{ copySub }}</span><a href="MyYear.dc.html" data-yb-sealpdf="1" style="font-family:\'Archivo\',sans-serif;font-weight:700;font-size:14px;color:#2445FF;text-decoration:none;padding-top:2px">Or save a PDF you can read</a></span>', 1)
    wr(n, t)

def shelf():
    for n in ['PastYears.dc.html', 'PastYearsNew.dc.html']:
        t = rd(n)
        t = t.replace('Every year stays here. No deadline to look back.', 'Every year stays here. Open one to reread it, or save it as a PDF.')
        t = t.replace('<a href="RecapA.dc.html" style="display:flex;align-items:center;gap:14px;background:#fff;border-radius:22px', '<a href="MyYear.dc.html" data-yb-shelf="1" style="display:flex;align-items:center;gap:14px;background:#fff;border-radius:22px')
        t = t.replace('>Play recap<', '>Open<')
        wr(n, t)
    n = 'RecapTab.dc.html'; t = rd(n)
    t = t.replace('>Play recap any time<', '>Open and reread any time<')
    t = re.sub(r'<a href="#"((?:(?!</a>).)*?>Open and reread any time<)', r'<a href="MyYear.dc.html"\1', t, flags=re.S)
    wr(n, t)
    n = 'RecapDone.dc.html'; t = rd(n)
    t = t.replace('font-size:16px">Past years</span>', 'font-size:16px">All my years</span>')
    wr(n, t)

board(); recapdone(); recapshare(); recapa(); sharewall(); sealpdf(); shelf()
print('keeppass ok')
