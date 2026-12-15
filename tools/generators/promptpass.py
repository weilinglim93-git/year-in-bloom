#!/usr/bin/env python3
"""Wrap step 4 of 4 'A few questions': one question per screen with a big writing space (her ask 15 Dec 7:22pm:
typing in the small stacked boxes felt bad, and no room to write a lot). No scrolling page. Idempotent."""
import sys, re
P = sys.argv[1].rstrip('/') + '/'
f = P + 'DecPrompts.dc.html'
s = open(f, encoding='utf-8').read()
H = "font-family:'Archivo',sans-serif"
SER = "font-family:'Instrument Serif',serif;font-weight:400"
BACK = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 12H5M11 6l-6 6 6 6"></path></svg>'
Q = [("proud", "What are you proud of?", "A line is enough. Or write as much as you like."),
     ("hard", "What was hard?", "Only if you want to. It stays on this phone."),
     ("who", "Who made your year better?", "A name, or a few. Say why if you like."),
     ("book", "If 2026 were a book, its title would be…", "The Year I…")]

top = (f'<div style="position:absolute;left:16px;right:16px;top:18px;height:44px;display:flex;align-items:center;justify-content:space-between">'
       f'<sc-if value="{{{{ first }}}}" hint-placeholder-val="{{{{ true }}}}"><a href="WheelReflect.dc.html" aria-label="Back" style="width:44px;height:44px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;color:#17142B">{BACK}</a></sc-if>'
       f'<sc-if value="{{{{ notFirst }}}}" hint-placeholder-val="{{{{ false }}}}"><button type="button" onClick="{{{{ prev }}}}" aria-label="Previous question" style="all:unset;cursor:pointer;width:44px;height:44px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;color:#17142B">{BACK}</button></sc-if>'
       f'<span style="{H};font-weight:600;font-size:14px;color:#4A4560">Wrap 2026 · 4 of 4</span>'
       f'<span style="min-width:44px;display:flex;justify-content:flex-end"><a href="RecapA.dc.html" style="{H};font-weight:600;font-size:16px;color:#17142B;text-decoration:none">Skip</a></span></div>')
dashes = (f'<div style="position:absolute;left:24px;right:24px;top:80px;display:flex;align-items:center;gap:12px">'
          f'<div style="display:flex;gap:6px"><sc-for list="{{{{ dash }}}}" as="d" hint-placeholder-count="4"><button type="button" onClick="{{{{ d.go }}}}" aria-label="{{{{ d.label }}}}" style="all:unset;cursor:pointer;width:28px;height:24px;display:flex;align-items:center"><span style="display:block;width:28px;height:5px;border-radius:3px;background:{{{{ d.bg }}}}"></span></button></sc-for></div>'
          f'<span style="{H};font-weight:700;font-size:14px;color:#17142B">A few questions</span></div>')
qblocks = ''
for i, (k, q, ph) in enumerate(Q):
    extra = (f'<div style="{H};font-size:15px;line-height:1.4;color:#17142B">If this year feels heavy, talking helps. Samaritans of Singapore: call 1767, any time.</div>' if k == 'hard'
             else f'<div style="{H};font-size:15px;line-height:1.4;color:#17142B">All optional. Write a line, a lot, or nothing.</div>')
    qblocks += (f'<sc-if value="{{{{ q{i} }}}}" hint-placeholder-val="{{{{ {"true" if i == 0 else "false"} }}}}"><div class="yb-rise" style="position:absolute;left:20px;right:20px;top:118px;bottom:118px;display:flex;flex-direction:column;gap:14px">'
                f'<h1 style="margin:0 4px;{H};font-stretch:125%;font-weight:900;letter-spacing:-.02em;font-size:27px;line-height:1.08">{q.replace("{yr}", "{{ yr }}")}</h1>'
                f'<label style="flex:1;min-height:0;background:#fff;border-radius:26px;padding:18px 20px;display:flex;box-shadow:0 2px 0 rgba(23,20,43,.04)"><textarea data-yb-q="{k}" aria-label="{q.replace("{yr}", "{{ yr }}")}" value="{{{{ v_{k} }}}}" onChange="{{{{ t_{k} }}}}" placeholder="{ph}" style="all:unset;box-sizing:border-box;width:100%;height:100%;overflow-y:auto;{SER};font-style:italic;font-size:23px;line-height:1.35;color:#17142B;resize:none;white-space:pre-wrap"></textarea></label>'
                f'<div style="margin:0 6px">{extra}</div></div></sc-if>')
foot = (f'<div style="position:absolute;left:24px;right:24px;bottom:30px;display:flex;flex-direction:column;gap:6px">'
        f'<sc-if value="{{{{ notLast }}}}" hint-placeholder-val="{{{{ true }}}}"><button type="button" onClick="{{{{ next }}}}" class="yb-btn" style="all:unset;cursor:pointer;box-sizing:border-box;display:block;width:100%;text-align:center;background:#17142B;color:#fff;{H};font-weight:700;font-size:18px;padding:18px;border-radius:999px">Next question</button></sc-if>'
        f'<sc-if value="{{{{ last }}}}" hint-placeholder-val="{{{{ false }}}}"><a href="RecapA.dc.html" class="yb-btn" style="display:block;text-align:center;background:#17142B;color:#fff;{H};font-weight:700;font-size:18px;padding:18px;border-radius:999px;text-decoration:none">Play my recap</a></sc-if></div>')

start = s.find('<div style="position:absolute;left:16px;right:16px;top:18px;height:44px')
end = s.find('</div></div>\n', s.find('Play my recap'))
assert start > 0 and end > 0, (start, end)
if 'data-yb-q=' not in s:
    s = s[:start] + top + dashes + qblocks + foot + s[end + len('</div>'):]
JS = r"""renderVals(){const s=this.state||{};const G=(typeof YIB!=='undefined'&&YIB&&YIB.live)?YIB:null;const K=['proud','hard','who','book'];
const a=this._a||(this._a=Object.assign({},G?(G.prompts||{}):{proud:'Saying no to the wrong project, and yes to the right one.'}));
const qi=Math.max(0,Math.min(3,s.qi||0));const go=(n)=>this.setState({qi:n});
const o={first:qi===0,notFirst:qi>0,notLast:qi<3,last:qi===3,qn:qi+1,
prev:()=>go(qi-1),next:()=>go(qi+1),dash:K.map((k,j)=>({go:()=>go(j),label:'Question '+(j+1),bg:j===qi?'#17142B':((a[k]||'').trim()?'#2445FF':'rgba(23,20,43,.15)')}))};
K.forEach((k,j)=>{o['q'+j]=qi===j;o['v_'+k]=a[k]||'';o['t_'+k]=(e)=>{a[k]=e.target.value;if(G)G.prompts=Object.assign({},a);};});
return o;}"""
s = re.sub(r'renderVals\(\)\{.*?\n\}', JS + '\n}', s, count=1, flags=re.S)
open(f, 'w', encoding='utf-8').write(s)
print('prompts ok')
