from common import *
import json
def sk(k):
    c=[x for x in CATS if x[0]==k][0]
    return {'shape':SH[c[2]],'icon':IC[k],'col':c[3],'fg':'#fff' if c[3] in DARK else INK}
NONE={'shape':SH['blob'],'icon':'M6 12h12','col':'#DCD3FF','fg':INK}
Q=[
 {'k':'good','q':'2026 was mostly about…','h':'One tap. It names your year type for the recap.','o':[['achieve','Getting things done','growth'],['people','Being close to my people','love'],['peace','Finding some peace','rest'],['adventure','Adventures and new places','travel'],['flow','Taking things as they come','faith']]},
]
for q in Q:
    q['o']=[{'v':v,'n':n,**(sk(s) if s else NONE)} for v,n,s in q['o']]
TYPES={'achieve':['The Achiever','You measure a good year in things made real.'],'people':['The Heart Keeper','Your year is counted in people, not plans.'],'peace':['The Gardener','You grow best when life has room to breathe.'],'adventure':['The Wanderer','You collect your year in places and firsts.'],'flow':['The Free Spirit','You let the year unfold, and find beauty in the unfinished.']}
mini='<svg viewBox="0 0 64 64" aria-hidden="true" style="width:40px;height:40px;flex:none;overflow:visible"><path d="{{ o.shape }}" fill="{{ o.col }}" stroke="#fff" stroke-width="3"></path><g transform="translate(18.4 18.4) scale(1.13)" fill="none" stroke="{{ o.fg }}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="{{ o.icon }}"></path></g></svg>'
top=f'''<div aria-hidden="true" style="position:absolute;left:0;right:0;top:0;height:360px;overflow:hidden;-webkit-mask-image:linear-gradient(#000 40%,transparent);mask-image:linear-gradient(#000 40%,transparent)">{theme_bg('winter',0,55)}{petals(PETALS['winter'],5,21)}</div>
<div style="position:absolute;left:16px;right:16px;top:18px;height:44px;display:flex;align-items:center;justify-content:space-between;z-index:2"><a href="DecWheel.dc.html" aria-label="Back" style="width:44px;height:44px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 6l-6 6 6 6"></path></svg></a><span style="{BODY};font-weight:600;font-size:14px;color:#5C5670">Bonus · just for fun</span><a href="DecPrompts.dc.html" style="{BODY};font-weight:600;font-size:16px;color:{INK};text-decoration:none;min-width:44px;text-align:right">Skip</a></div>'''
ask=f'''<div style="position:absolute;left:20px;right:20px;top:96px;bottom:24px;display:flex;flex-direction:column;gap:18px">
<div class="yb-rise" style="display:flex;flex-direction:column;gap:8px;padding:0 4px"><h1 style="margin:0;{DISP};font-weight:900;font-size:30px;line-height:1.05">{{{{ q.q }}}}</h1><p style="margin:0;{BODY};font-size:17px;line-height:24px">{{{{ q.h }}}}</p></div>
<div style="display:flex;flex-direction:column;gap:8px"><sc-for list="{{{{ opts }}}}" as="o" hint-placeholder-count="5"><button type="button" onClick="{{{{ o.pick }}}}" aria-pressed="{{{{ o.on }}}}" style="all:unset;cursor:pointer;display:flex;align-items:center;gap:14px;min-height:54px;padding:6px 16px 6px 10px;border-radius:20px;background:{{{{ o.bg }}}};outline:{{{{ o.ring }}}};outline-offset:-2px;box-shadow:0 1px 0 rgba(23,20,43,.06);transform:{{{{ o.tf }}}};transition:transform .25s cubic-bezier(.3,1.6,.5,1)">{mini}<span style="flex:1;{BODY};font-weight:600;font-size:18px;line-height:23px;color:{INK}">{{{{ o.n }}}}</span></button></sc-for></div></div>'''
reveal=f'''<div style="position:absolute;left:0;right:0;top:96px;display:flex;justify-content:center"><div class="yb-pop">{sticker('faith','tri',LIL,size=140)}</div></div>
<div style="position:absolute;left:24px;right:24px;top:270px;display:flex;flex-direction:column;gap:10px">
<div class="yb-rise" style="{BODY};font-weight:700;font-size:16px">Your 2026 year type</div>
<h1 class="yb-rise2" style="margin:0;{DISP};font-weight:900;font-size:36px;line-height:1">{{{{ typeName }}}}</h1>
<p class="yb-rise2" style="margin:0;{SERIF};font-style:italic;font-size:26px;line-height:1.15">{{{{ typeLine }}}}</p>
<div class="yb-rise3" style="{BODY};font-size:15px;line-height:1.4;color:#5C5670">Not a label, just a lens. It can change every year.</div></div>
<div style="position:absolute;left:20px;right:20px;bottom:30px;display:flex;flex-direction:column;gap:6px;align-items:center">
<a href="DecPrompts.dc.html" class="yb-btn" style="align-self:stretch;text-align:center;background:{INK};color:#fff;{BODY};font-weight:700;font-size:18px;padding:18px;border-radius:999px;text-decoration:none">Add to my recap</a>
<button type="button" onClick="{{{{ restart }}}}" style="all:unset;cursor:pointer;{BODY};font-weight:600;font-size:16px;padding:10px">Pick again</button></div>'''
inner=f'''{top}<sc-if value="{{{{ asking }}}}" hint-placeholder-val="{{{{ true }}}}">{ask}</sc-if><sc-if value="{{{{ isReveal }}}}" hint-placeholder-val="{{{{ false }}}}">{reveal}</sc-if>'''
logic='''renderVals(){
const s=this.state||{};const Q=%s;const T=%s;const st=s.st||0;const a=s.a||{};const q=Q[0];const cur=a[q.k]||null;
const pick=(v)=>{this.setState({a:Object.assign({},a,{[q.k]:v})});setTimeout(()=>this.setState({st:1}),300);};
const on=(v)=>cur===v;const ty=T[a.good||'flow'];
return {asking:st===0,isReveal:st===1,q:q,
opts:q.o.map(o=>({...o,on:on(o.v),bg:on(o.v)?'#FFFFFF':'rgba(255,255,255,.82)',ring:on(o.v)?'2.5px solid #17142B':'0px solid transparent',tf:on(o.v)?'scale(1.02)':'none',pick:()=>pick(o.v)})),
restart:()=>this.setState({st:0}),typeName:ty[0],typeLine:ty[1]};
}'''%(json.dumps(Q),json.dumps(TYPES))
open('out/project/Questions.dc.html','w').write(page('Your year type (bonus)',phone(inner),logic=logic))
