from common import *
import json
DESC={'spring':'Floral pink, fresh green, lemon and lilac.','summer':'Coral, orange, sunshine and electric blue.','autumn':'Warm orange, olive, peach and nostalgic pink.','winter':'Icy blue, lavender, mint, pearl and soft pink.'}
NAMES={'spring':'Spring','summer':'Summer','autumn':'Autumn','winter':'Winter'}
prev=''
for k in THEMES:
    for v in (0,1):
        on='true' if (k,v)==('winter',0) else 'false'
        prev+=f'<sc-if value="{{{{ is_{k}{v} }}}}" hint-placeholder-val="{{{{ {on} }}}}"><div class="yb-bloom" style="position:absolute;inset:0;animation-duration:1s">{theme_bg(k,v,70)}{petals(PETALS[k],8,v+3)}</div></sc-if>'
data=[{'k':k,'name':NAMES[k],'desc':DESC[k],'vars':[{'n':THEMES[k][v][0],'sw':theme_sw(k,v),'cols':THEMES[k][v][2]+[THEMES[k][v][1]]} for v in (0,1)]} for k in THEMES]
body=f'''<div style="width:1200px;height:900px;box-sizing:border-box;padding:56px 64px;background:{PAPER};color:{INK};display:flex;gap:48px">
<div style="width:470px;display:flex;flex-direction:column;gap:20px">
<h1 style="margin:0;{DISP};font-size:44px;line-height:1">Themes</h1>
<p style="margin:0;{BODY};font-size:18px;line-height:26px">Four looks anyone can choose in any month, for the app or for their recap card. The calendar never picks for you. Two explorations of each; tap to preview.</p>
<div style="display:flex;flex-direction:column;gap:12px">
<sc-for list="{{{{ themes }}}}" as="t" hint-placeholder-count="4"><div style="background:#fff;border-radius:22px;padding:14px 16px;display:flex;align-items:center;gap:14px">
<div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:2px"><span style="{DISP};font-size:22px;font-weight:900">{{{{ t.name }}}}</span><span style="{BODY};font-size:15px;line-height:20px">{{{{ t.desc }}}}</span></div>
<sc-for list="{{{{ t.vars }}}}" as="v" hint-placeholder-count="2"><button type="button" onClick="{{{{ v.pick }}}}" aria-pressed="{{{{ v.on }}}}" style="all:unset;cursor:pointer;display:flex;flex-direction:column;align-items:center;gap:4px;width:84px;padding:6px 0;border-radius:16px;outline:{{{{ v.ring }}}};outline-offset:-2px"><span style="width:46px;height:46px;border-radius:50%;background:{{{{ v.sw }}}};border:2px solid #fff;box-shadow:0 0 0 1px rgba(23,20,43,.08)"></span><span style="{BODY};font-weight:600;font-size:14px">{{{{ v.n }}}}</span></button></sc-for>
</div></sc-for></div>
<div style="{BODY};font-size:15px;line-height:21px;margin-top:auto">Seasons of the app (collecting Feb–Nov, the December wrap, January's fresh start) stay as they are. Themes only change the look.</div>
</div>
<div style="position:relative;flex:1;border-radius:36px;overflow:hidden">{prev}
<div style="position:absolute;left:50%;top:70px;width:330px;height:330px;margin-left:-165px;border-radius:50%;background:rgba(255,255,255,.22);border:1.5px solid rgba(255,255,255,.95);box-shadow:inset 0 0 50px rgba(255,255,255,.65),0 20px 60px rgba(80,90,140,.12);backdrop-filter:blur(8px);display:flex;align-items:center;justify-content:center"><div class="yb-breathe" style="width:200px">{BQ}</div></div>
<div style="position:absolute;left:52px;top:96px" class="yb-bob">{stk('love',size=60,rot=-10)}</div>
<div style="position:absolute;right:56px;top:300px;animation-delay:-1.4s" class="yb-bob">{stk('growth',size=54,rot=8)}</div>
<div style="position:absolute;left:44px;right:44px;bottom:44px;display:flex;flex-direction:column;gap:14px">
<div><div style="{SERIF};font-style:italic;font-size:40px;line-height:1">{{{{ themeName }}}}</div><div style="{DISP};font-size:46px;font-weight:900;line-height:1">{{{{ varName }}}}</div></div>
<div style="display:flex;gap:8px;flex-wrap:wrap"><sc-for list="{{{{ cols }}}}" as="c" hint-placeholder-count="5"><span style="display:inline-flex;align-items:center;gap:6px;background:rgba(255,255,255,.72);padding:5px 10px 5px 5px;border-radius:999px;{BODY};font-weight:600;font-size:13px"><span style="width:20px;height:20px;border-radius:50%;background:{{{{ c.hex }}}}"></span>{{{{ c.hex }}}}</span></sc-for></div></div>
</div></div>'''
logic='''renderVals(){
const st=this.state||{};const k=st.k||'winter';const v=st.v||0;const T=%s;
const cur=T.find(t=>t.k===k);const r={};
T.forEach(t=>[0,1].forEach(i=>{r['is_'+t.k+i]=(t.k===k&&i===v);}));
return Object.assign(r,{themeName:cur.name,varName:cur.vars[v].n,cols:cur.vars[v].cols.map(h=>({hex:h})),
themes:T.map(t=>({...t,vars:t.vars.map((x,i)=>({...x,on:t.k===k&&i===v,ring:(t.k===k&&i===v)?'2px solid #17142B':'0px solid transparent',pick:()=>this.setState({k:t.k,v:i})}))}))});
}'''%json.dumps(data)
open('out/project/Themes.dc.html','w').write(page('Themes',body,logic=logic,w=1200,h=900))
