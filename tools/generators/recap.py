import os
"""Recap rebuilt from the live RecapA board: only the person's own words, seeds and answers.
Slides: title, words, seeds (or 'Your first seeds start now'), Wheel of Life, the hard bits, who made it better,
year type, your card. Empty answers skip their slide."""
import json, re
import app
from app import *
import ydata
from ydata import JS, PETS, SCORES, LAST, flower

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src', 'RecapA_orig.dc.html')
s = open(SRC).read()
H = lambda t: t.replace('[[', '{{ ').replace(']]', ' }}')

i0 = s.index('<sc-if value="{{ s0 }}"'); i1 = s.index('<sc-if value="{{ s1 }}"')
i2 = s.index('<sc-if value="{{ s2 }}"'); i3 = s.index('<sc-if value="{{ s3 }}"')
i4 = s.index('<sc-if value="{{ s4 }}"'); i5 = s.index('<sc-if value="{{ s5 }}"')
iend = s.index('<div style="position:absolute;left:16px;right:16px;top:14px;display:flex;gap:5px;z-index:2">')
head, title, seeds_old, ytype, card = s[:i0], s[i0:i1], s[i2:i3], s[i3:i4], s[i5:iend]
tail = s[iend:]
STK = re.search(r'<span class="yb-bob"[^>]*>(<svg.*?</svg>)</span>', seeds_old, re.S).group(1)

DSP = "font-family:'Archivo',sans-serif;font-stretch:125%;font-weight:800;letter-spacing:-.02em;font-weight:900"
SER = "font-family:'Instrument Serif',serif;font-weight:400;font-style:italic"
BOD = "font-family:'Archivo',sans-serif"
slide = lambda k, inner, hint='false': f'<sc-if value="[[s_{k}]]" hint-placeholder-val="[[{hint}]]"><div style="position:absolute;inset:0">{inner}</div></sc-if>'

words = slide('words', f'''<div style="position:absolute;left:28px;right:28px;top:200px;display:flex;flex-direction:column;gap:8px">
<div class="yb-rise" style="{SER};font-size:40px">2026 felt…</div>
<sc-for list="[[words]]" as="w" hint-placeholder-count="2"><div class="yb-rise2" style="{DSP};font-size:52px;line-height:1;color:[[w.c]]">[[w.t]]</div></sc-for></div>''')
seeds = slide('seeds', f'''<div style="position:absolute;left:28px;right:28px;top:70px"><div class="yb-rise" style="{DSP};font-size:34px;line-height:1">[[bloomed]]</div></div>
<sc-for list="[[seeds]]" as="m" hint-placeholder-count="3"><div class="yb-pop" style="position:absolute;width:170px;display:flex;flex-direction:column;align-items:flex-start;gap:4px;[[m.pos]]"><span class="yb-bob" style="display:inline-block">{STK}</span><span style="{SER};font-size:22px;line-height:1.05">[[m.t]]</span><sc-if value="[[m.hasM]]" hint-placeholder-val="[[true]]"><span style="{BOD};font-weight:700;font-size:13px;background:#17142B;color:#fff;padding:3px 8px;border-radius:999px">[[m.m]]</span></sc-if></div></sc-for>''')
noseeds = slide('noseeds', f'''<div style="position:absolute;left:28px;right:28px;top:210px;display:flex;flex-direction:column;gap:14px">
<span class="yb-bob" style="display:inline-block;width:64px">{STK}</span>
<div class="yb-rise" style="{DSP};font-size:40px;line-height:1">Your first seeds start now.</div>
<div class="yb-rise2" style="{SER};font-size:26px;line-height:1.2">Plant a seed whenever a moment feels worth keeping. Next December, they bloom here.</div></div>''')
wheel = slide('wheel', f'''<div style="position:absolute;left:24px;right:24px;top:64px;display:flex;flex-direction:column;align-items:center;gap:12px;text-align:center">
<div class="yb-rise" style="{DSP};font-size:30px;line-height:1">Your Wheel of Life</div>
<div style="width:250px;height:250px">{flower(250, extra='<polygon points="[[poly2]]" fill="none" stroke="#17142B" stroke-width="1.6" stroke-dasharray="4 4" stroke-linejoin="round" opacity=".6"></polygon>')}</div>
<sc-if value="[[hasLast]]" hint-placeholder-val="[[true]]"><div style="{BOD};font-size:13px;font-weight:600">Dotted line: last year’s shape</div></sc-if>
<sc-if value="[[hasHL]]" hint-placeholder-val="[[true]]"><div style="display:flex;gap:8px;flex-wrap:wrap;justify-content:center;{BOD};font-size:15px"><span style="background:rgba(255,255,255,.8);border-radius:999px;padding:6px 12px">Fullest: <b>[[fullest]]</b></span><span style="background:rgba(255,255,255,.8);border-radius:999px;padding:6px 12px">Thinnest: <b>[[lowest]]</b></span></div></sc-if>
<sc-if value="[[hasNotice]]" hint-placeholder-val="[[true]]"><div style="display:flex;flex-direction:column;gap:2px"><span style="{BOD};font-weight:700;font-size:14px">What you noticed</span><span style="{SER};font-size:24px;line-height:1.15">[[notice]]</span></div></sc-if>
<sc-if value="[[hasLift]]" hint-placeholder-val="[[true]]"><div style="{BOD};font-size:15px;background:rgba(255,255,255,.8);border-radius:16px;padding:8px 14px">The petal you want to lift: <b>[[lift]]</b></div></sc-if></div>''')
hard = slide('hard', f'''<div style="position:absolute;left:28px;right:28px;top:190px;display:flex;flex-direction:column;gap:14px">
<div class="yb-rise" style="{BOD};font-weight:700;font-size:16px">The hard bits</div>
<div class="yb-rise2" style="{SER};font-size:34px;line-height:1.15">[[hard]]</div>
<div class="yb-rise3" style="{BOD};font-size:16px;line-height:1.4">This was part of your year too.</div></div>''')
who = slide('who', f'''<div style="position:absolute;left:28px;right:28px;top:200px;display:flex;flex-direction:column;gap:14px">
<div class="yb-rise" style="{BOD};font-weight:700;font-size:16px">Who made your year better</div>
<div class="yb-rise2" style="{DSP};font-size:44px;line-height:1.05;color:#2445FF">[[who]]</div></div>''')
ytype2 = ytype.replace('{{ s3 }}', '{{ s_type }}')

c = card.replace('{{ s5 }}', '{{ s_card }}').replace('>Make it yours</div>', '>Your card</div>')
c = re.sub(r'<div style="[^"]*font-size:20px;font-weight:900;line-height:1.05"><span style="color:#2445FF">brave,</span> <span style="color:#C8186F">full,</span> <span style="color:#5B3CC4">slow.</span></div>',
           f'<div style="{DSP};font-size:20px;line-height:1.05">[[cardWords]]</div>', c)
c = c.replace('<sc-if value="{{ on_words }}" hint-placeholder-val="{{ true }}">', '<sc-if value="{{ on_words }}" hint-placeholder-val="{{ true }}"><sc-if value="{{ hasWords }}" hint-placeholder-val="{{ true }}">', 1)
c = c.replace('</div></sc-if>\n<div style="display:flex;gap:5px;flex-wrap:wrap;justify-content:center">', '</div></sc-if></sc-if>\n<div style="display:flex;gap:5px;flex-wrap:wrap;justify-content:center">', 1)
c = c.replace('<sc-if value="{{ on_type }}" hint-placeholder-val="{{ true }}"><span', '<sc-if value="{{ on_type }}" hint-placeholder-val="{{ true }}"><sc-if value="{{ hasType }}" hint-placeholder-val="{{ true }}"><span', 1)
c = re.sub(r'(The Free Spirit</span>)</sc-if><sc-if value="\{\{ on_word \}\}" hint-placeholder-val="\{\{ true \}\}"><span[^>]*>2027: rest</span></sc-if>', r'[[typeName]]</span></sc-if></sc-if>', c)
c = c.replace('The Free Spirit[[typeName]]', '[[typeName]]')
c = c.replace('<sc-if value="{{ on_seeds }}" hint-placeholder-val="{{ true }}">', '<sc-if value="{{ on_seeds }}" hint-placeholder-val="{{ true }}"><sc-if value="{{ hasSeeds }}" hint-placeholder-val="{{ true }}">', 1)
c = re.sub(r'(<span style="display:inline-block"><svg.*?</svg></span>)+</div></sc-if>', lambda m: m.group(0)[:-len('</div></sc-if>')] + '</div></sc-if></sc-if>', c, count=1, flags=re.S)
c = c.replace('''<button type="button" onClick="{{ restart }}" style="all:unset;cursor:pointer;text-align:center;font-family:'Archivo',sans-serif;font-weight:600;font-size:16px;padding:2px">Play again</button>''',
              '''<div style="display:flex;justify-content:center;gap:20px"><button type="button" onClick="{{ restart }}" style="all:unset;cursor:pointer;text-align:center;font-family:'Archivo',sans-serif;font-weight:600;font-size:16px;padding:6px">Play again</button><sc-if value="{{ plantNext }}" hint-placeholder-val="{{ true }}"><a href="PlantIntro.dc.html" style="font-family:'Archivo',sans-serif;font-weight:700;font-size:16px;color:#2445FF;text-decoration:none;padding:6px">Now, plant 2027</a></sc-if></div>''')
assert '[[cardWords]]' in c and '[[typeName]]' in c and 'Your card' in c, 'card patch failed'

tmpl = head + title.replace('{{ s0 }}', '{{ s_title }}') + H(words + seeds + noseeds + wheel + hard + who) + ytype2 + H(c) + tail

SAMPLE = {'words': ['Full', 'Tender'], 'seeds': [['Ah Ma’s 90th birthday', 'Aug'], ['Said yes to the new role', 'Sep'], ['Penang food trip', 'Oct']],
          'notice': 'Family and food carried me. Money needs a plan.', 'lift': 'money', 'hard': 'Dad’s surgery in May, and the weeks after.', 'who': 'Mum, Jas and the old gang', 'type': 'The Free Spirit'}
POS = ['left:28px;top:170px;transform:rotate(-4deg)', 'left:176px;top:265px;transform:rotate(3deg)', 'left:34px;top:390px;transform:rotate(2deg)',
       'left:190px;top:470px;transform:rotate(-3deg)', 'left:40px;top:580px;transform:rotate(-2deg)']
logic_old = s[s.index('renderVals(){'):s.index('</script>', s.index('renderVals(){'))]
SW = re.search(r'const SW=(\{.*?\});const S=', logic_old, re.S).group(1)
LOGIC = ('renderVals(){const st=this.state||{};' + JS + PETS +
 'const SMP=%s;const POS=%s;const LASTS=%s;const SCS=%s;' % (json.dumps(SAMPLE), json.dumps(POS), json.dumps(LAST), json.dumps(SCORES)) +
 "const P0=G?(G.prompts||{}):SMP;const words=G?(G.words||[]):SMP.words;"
 "const seeds=G?(G.seeds||[]).slice(0,5).map(x=>[x.t,x.m||'']):SMP.seeds;"
 "const sc=G?(G.scores||{}):SCS;const last=G?(G.lastScores||{}):LASTS;"
 "const notice=G?(G.notice||''):SMP.notice;const liftK=G?(G.lift||''):SMP.lift;const L=A.find(a=>a.k===liftK);"
 "const hard=(G?(P0.hard||''):SMP.hard).trim();const who=(G?(P0.who||''):SMP.who).trim();const type=G?(G.type||''):SMP.type;"
 "const scored=A.filter(a=>sc[a.k]);const hi=scored.slice().sort((a,b)=>sc[b.k]-sc[a.k])[0];const lo=scored.slice().sort((a,b)=>sc[a.k]-sc[b.k])[0];"
 "const keys=['title'];if(words.length)keys.push('words');keys.push(seeds.length?'seeds':'noseeds');if(scored.length>=3)keys.push('wheel');if(hard)keys.push('hard');if(who)keys.push('who');if(type)keys.push('type');keys.push('card');"
 "const N=keys.length;const i=Math.min(st.i||0,N-1);const k=st.k??(this.props||{}).theme??'winter';const v=st.v||0;"
 "const sh=Object.assign({words:true,seeds:false,type:true},(G&&G.card)||{},st.sh||{});"
 "const SW=" + SW + ";const S=[['spring','Spring'],['summer','Summer'],['autumn','Autumn'],['winter','Winter']];"
 "const P=[['words','Words'],['seeds','Seeds'],['type','Year type']].filter(([pk])=>pk!=='type'||type).filter(([pk])=>pk!=='words'||words.length).filter(([pk])=>pk!=='seeds'||seeds.length);"
 "const r={};S.forEach(([kk])=>[0,1].forEach(j=>{r['g_'+kk+j]=(kk===k&&j===v);}));"
 "['title','words','seeds','noseeds','wheel','hard','who','type','card'].forEach(x=>{r['s_'+x]=(keys[i]===x);});"
 "const COLS=['#2445FF','#C8186F','#5B3CC4','#0E8A52','#D2560F'];"
 "return Object.assign(r,{bloomed:seeds.length===1?'Your seed bloomed.':'Your seeds bloomed.',hasParts:P.length>0,more:i<N-1,on_words:sh.words,on_seeds:sh.seeds,on_type:sh.type,"
 "words:words.map((w,j)=>({t:w.toLowerCase()+(j===words.length-1?'.':','),c:COLS[j%5]})),hasWords:!!words.length,cardWords:words.map(w=>w.toLowerCase()).join(', ')+(words.length?'.':''),"
 "seeds:seeds.map((x,j)=>({t:x[0],m:x[1],hasM:!!x[1],pos:POS[j]})),hasSeeds:!!seeds.length,"
 "petals:PET(A,sc,-1,false),poly:POLY(A,sc),poly2:POLY(A,last),hasLast:!!POLY(A,last),fullest:hi?hi.n:'',lowest:lo?lo.n:'',hasHL:!!hi&&!!lo&&sc[hi.k]!==sc[lo.k],"
 "notice:notice,hasNotice:!!notice.trim(),lift:L?L.n:'',hasLift:!!L,hard:hard,who:who,typeName:type,hasType:!!type,plantNext:G?!G.planted:true,"
 "seasons:S.map(([kk,n])=>({n:n,sw:SW[kk][kk===k?v:0],on:kk===k,ring:kk===k?'2px solid #17142B':'0px solid transparent',pick:()=>this.setState({k:kk,v:0})})),"
 "parts:P.map(([pk,n])=>({n:n,on:sh[pk],icon:sh[pk]?'M5 12.5l4.5 4.5L19 7.5':'M12 6v12M6 12h12',bg:sh[pk]?'#17142B':'#FFFFFF',fg:sh[pk]?'#FFFFFF':'#17142B',pick:()=>{const nsh=Object.assign({},sh,{[pk]:!sh[pk]});if(G)G.card=nsh;this.setState({sh:nsh});},_old:()=>this.setState({sh:Object.assign({},sh,{[pk]:!sh[pk]})})})),"
 "flip:()=>this.setState({v:v?0:1}),bars:Array.from({length:N},(_,n)=>({bg:n<=i?'#17142B':'rgba(23,20,43,.2)'})),"
 "next:()=>this.setState({i:Math.min(N-1,i+1)}),back:()=>this.setState({i:Math.max(0,i-1)}),restart:()=>this.setState({i:0})});}")
a = tmpl.index('renderVals(){'); b = tmpl.index('</script>', a)
b = tmpl.rindex('}', a, b)  # keep the class's closing brace
tmpl = tmpl[:a] + LOGIC + '\n' + tmpl[b:]
_on='<div style="font-family:\'Archivo\',sans-serif;font-weight:800;font-size:16px">On your card</div>'
assert _on in tmpl
tmpl = tmpl.replace(_on, '<sc-if value="{{ hasParts }}" hint-placeholder-val="{{ true }}">'+_on+'</sc-if>')
_nx='<button type="button" aria-label="Next" onClick="{{ next }}" style="all:unset;cursor:pointer;position:absolute;right:0;top:0;bottom:0;width:70%;z-index:2">'
assert _nx in tmpl
tmpl = tmpl.replace(_nx, _nx+'<span aria-hidden="true" style="position:absolute;right:20px;bottom:34px;background:#17142B;color:#fff;border-radius:999px;padding:12px 22px;font-family:\'Archivo\',sans-serif;font-weight:700;font-size:17px">Next</span>')
open('out/project/RecapA.dc.html', 'w').write(tmpl)
print('recap ok', len(tmpl))
