"""shapekey: her comment (15 Dec 1:18pm) on "Your shape": she couldn't tell what the picture meant.
Council (15 Dec 1:40pm): 6 of 7 wanted a bigger flower with each petal's name and score on it, 6 of 7
wanted "Thinnest" gone (it reads as a verdict), 5 of 7 wanted the score list folded away.
Builds: plain subtitle with the reassurance first, a bigger labelled flower with faint rings at 5 and
10, kinder chips ("Most full" / "Most room to grow"), a kind line when a petal is 4 or below, and
"See all scores" folded. RecapA's chips get the same words.
Idempotent (marker data-yb-key). Usage: python3 shapekey.py <boards_dir>"""
import sys, os
D = sys.argv[1] if len(sys.argv) > 1 else 'stage/project'
A = "font-family:'Archivo',sans-serif"
def one(t, old, new):
    assert t.count(old) == 1, old[:70]; return t.replace(old, new)

p = os.path.join(D, 'RecapA.dc.html'); r = open(p).read()
if 'Thinnest: <b>' in r:
    r = one(r, '>Fullest: <b>{{ fullest }}</b>', '>Most full: <b>{{ fullest }}</b>')
    r = one(r, '>Thinnest: <b>{{ lowest }}</b>', '>Most room to grow: <b>{{ lowest }}</b>')
    open(p, 'w').write(r); print('RecapA: kinder chips')

p = os.path.join(D, 'WheelReflect.dc.html'); t = open(p).read()
if 'data-yb-key' in t: print('WheelReflect key already done')
else:
    t = one(t, '>Your shape is a starting point. What do you notice?</div>',
            '>The longer the petal, the higher your score. Most shapes are uneven, and that’s normal.</div>')
    OLD_SVG = '<div style="display:flex;justify-content:center"><svg viewBox="-6 -6 212 212" role="img" aria-label="Your Wheel of Life" style="width:190px;height:190px;overflow:visible">'
    RINGS = ('<circle cx="100" cy="100" r="94" fill="none" stroke="#17142B" stroke-opacity=".22" stroke-width="1" stroke-dasharray="2 4"></circle>'
             '<circle cx="100" cy="100" r="62.5" fill="none" stroke="#17142B" stroke-opacity=".14" stroke-width="1" stroke-dasharray="2 4"></circle>')
    NEW_SVG = ('<div data-yb-key="1" style="position:relative;flex:none;height:290px;margin:0 -10px">'
               '<svg viewBox="-6 -6 212 212" role="img" aria-label="Your Wheel of Life" style="position:absolute;left:50%;top:145px;width:200px;height:200px;transform:translate(-50%,-50%);overflow:visible">' + RINGS)
    t = one(t, OLD_SVG, NEW_SVG)
    t = one(t, '<polygon points="{{ poly }}" fill="rgba(255,255,255,.18)" stroke="#17142B" stroke-width="2" stroke-linejoin="round"></polygon>',
            '<polygon points="{{ poly }}" fill="rgba(255,255,255,.18)" stroke="#17142B" stroke-opacity=".7" stroke-width="1.6" stroke-linejoin="round"></polygon>')
    LABELS = ('<sc-for list="{{ labels }}" as="b" hint-placeholder-count="9"><span style="position:absolute;transform:translate(-50%,-50%);max-width:{{ b.mw }};text-align:center;'
              f'{A};font-size:{{{{ b.fs }}}};line-height:1.15;color:#17142B;background:rgba(255,255,255,.78);border-radius:10px;padding:2px 7px;{{{{ b.pos }}}}">'
              '{{ b.n }} <b style="font-variant-numeric:tabular-nums">{{ b.v }}</b></span></sc-for>')
    t = one(t, '<circle cx="100" cy="100" r="11" fill="#FFE14D" stroke="#17142B" stroke-width="1.5"></circle></svg></div>',
            '<circle cx="100" cy="100" r="11" fill="#FFE14D" stroke="#17142B" stroke-width="1.5"></circle></svg>' + LABELS + '</div>'
            f'<div style="text-align:center;{A};font-size:13px;color:#4A4560;margin-top:-6px">Dotted rings mark 5 and 10.</div>')
    t = one(t, '>Fullest: <b>{{ fullest }}</b>', '>Most full: <b>{{ fullest }}</b>')
    t = one(t, '>Thinnest: <b>{{ lowest }}</b>', '>Most room to grow: <b>{{ lowest }}</b>')
    KIND = (f'<sc-if value="{{{{ lowNote }}}}" hint-placeholder-val="{{{{ true }}}}"><div style="text-align:center;font-family:\'Instrument Serif\',serif;font-style:italic;font-size:19px;line-height:1.3;color:#3C3752;padding:0 8px">'
            'A short petal can mean a hard season, not a failing.</div></sc-if>')
    KEY = (KIND + '<div style="display:flex;flex-direction:column;align-items:center;gap:10px">'
           f'<button type="button" onClick="{{{{ toggleKey }}}}" aria-expanded="{{{{ keyOpen }}}}" style="all:unset;cursor:pointer;{A};font-weight:700;font-size:15px;color:#2445FF;padding:8px 12px">{{{{ keyLabel }}}}</button>'
           '<sc-if value="{{ keyOpen }}" hint-placeholder-val="{{ false }}"><div style="align-self:stretch;background:rgba(255,255,255,.8);border-radius:18px;padding:14px 16px;display:grid;grid-template-columns:1fr 1fr;column-gap:16px;row-gap:8px">'
           f'<sc-for list="{{{{ keyRows }}}}" as="r" hint-placeholder-count="9"><div style="display:flex;align-items:center;gap:8px;min-width:0;{A};font-size:15px;color:#17142B">'
           '<span aria-hidden="true" style="width:9px;height:9px;border-radius:50%;flex:none;{{ r.dot }}"></span>'
           '<span style="flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">{{ r.n }}</span>'
           '<b style="flex:none;font-variant-numeric:tabular-nums">{{ r.v }}</b></div></sc-for></div></sc-if></div>')
    anchor = '<label style="display:flex;flex-direction:column;gap:8px"><span style="font-family:\'Archivo\',sans-serif;font-weight:700;font-size:17px">What do you notice?'
    t = one(t, anchor, KEY + anchor)
    t = one(t, 'placeholder="A line is enough"', 'placeholder="Maybe a petal surprised you. A line is enough."')
    LOGIC = ("const keyOpen=!!s.ko;const nP=A.length;"
             "const labels=A.map((a,j)=>{const th=j*2*Math.PI/nP;const R=124;const x=R*Math.sin(th),y=145-R*Math.cos(th);"
             "return {n:a.n,v:sc[a.k]||'–',fs:nP>9?'11.5px':'12.5px',mw:nP>9?'74px':'86px',pos:'left:calc(50% + '+x.toFixed(1)+'px);top:'+y.toFixed(1)+'px'};});")
    t = one(t, 'return {petals:PET(A,sc,-1,false),',
            LOGIC + "return {labels:labels,keyOpen:keyOpen,keyLabel:keyOpen?'Hide scores':'See all scores',toggleKey:()=>this.setState({ko:!keyOpen}),"
            "lowNote:!!lo&&sc[lo.k]<=4&&sco.length>1,"
            "keyRows:sco.slice().sort((a,b)=>sc[b.k]-sc[a.k]).map(a=>({n:a.n,v:sc[a.k],dot:'background:'+a.c})),petals:PET(A,sc,-1,false),")
    open(p, 'w').write(t); print('WheelReflect: labelled flower + folded scores')

# ---- her ask (15 Dec 1:41pm): instead of lifting one petal, pick up to 3 petals to work on in the
# next 6 months, and for each say what +1 looks like. Marker data-yb-plus.
t = open(p).read()
if 'data-yb-plus' not in t:
    i = t.index('<div style="display:flex;flex-direction:column;gap:8px"><span style="font-family:\'Archivo\',sans-serif;font-weight:700;font-size:17px">Which petal would you most like to lift?')
    j = t.index('\n</div>\n<div style="position:absolute;left:24px;right:24px;bottom:30px">', i)
    PLUS = ('<div data-yb-plus="1" style="display:flex;flex-direction:column;gap:10px">'
            f'<div style="display:flex;flex-direction:column;gap:4px"><span style="{A};font-weight:700;font-size:17px">The next 6 months <span style="font-weight:500;color:#4A4560">· optional</span></span>'
            f'<span style="{A};font-size:15px;line-height:1.4;color:#4A4560">Pick up to 3 petals you want to work on. For each, think one point up, not ten.</span></div>'
            '<div style="display:flex;flex-wrap:wrap;gap:6px"><sc-for list="{{ chips }}" as="c" hint-placeholder-count="9">'
            '<button type="button" onClick="{{ c.pick }}" aria-pressed="{{ c.on }}" style="all:unset;cursor:pointer;display:inline-flex;align-items:center;gap:6px;height:38px;padding:0 14px 0 12px;border-radius:999px;'
            f'{A};font-size:15px;white-space:nowrap;{{{{ c.st }}}}"><span aria-hidden="true" style="width:9px;height:9px;border-radius:50%;flex:none;{{{{ c.dot }}}}"></span>{{{{ c.n }}}}</button></sc-for></div>'
            '<sc-for list="{{ plus }}" as="q" hint-placeholder-count="2"><label style="display:flex;flex-direction:column;gap:8px;background:rgba(255,255,255,.85);border-radius:18px;padding:14px">'
            f'<span style="display:flex;align-items:center;gap:8px;{A};font-size:14px;color:#4A4560"><span aria-hidden="true" style="width:9px;height:9px;border-radius:50%;flex:none;{{{{ q.dot }}}}"></span><b style="color:#17142B">{{{{ q.n }}}}</b> · now {{{{ q.v }}}}</span>'
            f'<span style="{A};font-weight:700;font-size:16px">{{{{ q.ask }}}}</span>'
            '<textarea rows="2" value="{{ q.text }}" onChange="{{ q.type }}" placeholder="{{ q.ph }}" style="all:unset;box-sizing:border-box;width:100%;border-radius:14px;background:#fff;padding:10px 14px;'
            f'{A};font-size:16px;line-height:1.4;color:#17142B;box-shadow:inset 0 0 0 1px #E6E1EF;resize:none;min-height:60px"></textarea></label></sc-for>'
            f'<sc-if value="{{{{ hasPlus }}}}" hint-placeholder-val="{{{{ true }}}}"><span style="{A};font-size:14px;line-height:1.4;color:#4A4560">{{{{ plusNote }}}}</span></sc-if></div>')
    t = t[:i] + PLUS + t[j:]
    LOG = ("const PH={love:'One proper date a month',family:'Sunday dinner, phones down',friends:'One catch-up a month',health:'A walk twice a week, in bed by 12',work:'Leaving on time twice a week',"
           "money:'Putting a little aside each month',growth:'Ten minutes of reading before bed',fun:'One new thing a month',makan:'Cooking at home once a week',rest:'One slow Sunday a month'};"
           "const work=s.w!==undefined?s.w:(G?(G.work||(G.lift?[G.lift]:[])):['health','money']);"
           "const plusT=s.pt!==undefined?s.pt:(G?(G.plus||{}):{health:'Swim once a week, even a short one'});"
           "const sealedAll=!!(G&&G.planted);"
           "const savePlus=(k,v)=>{const pt=Object.assign({},plusT,{[k]:v});if(G){const old=(G.plus||{})[k]||'';G.plus=pt;"
           "const hasHope=((G.hopes||{})[k]||'').trim();if(sealedAll&&hasHope){const sn=(G.since||{})[k]||'';if(!sn||sn===old)G.since=Object.assign({},G.since||{},{[k]:v});}"
           "else{if(!hasHope||G.hopes[k]===old)G.hopes=Object.assign({},G.hopes||{},{[k]:v});}}this.setState({pt:pt});};"
           "const pickW=(k)=>{let w=work.slice();if(w.includes(k))w=w.filter(x=>x!==k);else if(w.length<3)w.push(k);else return;if(G){G.work=w;G.lift=w[0]||'';}this.setState({w:w});};")
    RET = ("chips:A.map(a=>{const on=work.includes(a.k);const full=!on&&work.length>=3;return {n:a.n,on:on,pick:()=>pickW(a.k),"
           "st:on?'background:'+a.c+'33;color:#17142B;font-weight:700;box-shadow:inset 0 0 0 1.5px '+a.c:'background:transparent;color:#5C5670;font-weight:500;box-shadow:inset 0 0 0 1px #DAD4E6'+(full?';opacity:.4;cursor:default':''),"
           "dot:on?'background:'+a.c:'box-shadow:inset 0 0 0 1.5px '+a.c};}),"
           "plus:work.map(k=>A.find(a=>a.k===k)).filter(Boolean).map(a=>{const v=sc[a.k];return {n:a.n,v:v||'–',dot:'background:'+a.c,"
           "ask:!v?'What would a little better look like?':v>=10?'What would keeping it at 10 look like?':'What would a '+(v+1)+' look like?',"
           "ph:PH[a.k]||'Something small you’d notice',text:plusT[a.k]||'',type:(e)=>savePlus(a.k,e.target.value)};}),"
           "hasPlus:work.length>0,plusNote:sealedAll?'These go under your hopes as “Since then” lines, or become a hope on an empty petal.':'These become the first hopes on those petals when you plant 2027. You can change them there.',")
    t = one(t, "return {labels:labels,", LOG + "return {" + RET + "labels:labels,")
    # the old single-petal chips key is now overridden: drop it
    t = one(t, "chips:A.map(a=>({n:a.n,pick:()=>{const v=lift===a.k?'':a.k;if(G){G.lift=v;G.liftPlanted=false;}this.setState({l:v,p:false});},", "oldChips:A.map(a=>({n:a.n,pick:()=>{},")
    open(p, 'w').write(t); print('WheelReflect: next 6 months, +1 per petal')
