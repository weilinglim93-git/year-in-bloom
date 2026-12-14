from common import *
def wheel(size):
    cols=[PINK,ORG,SKY,LIL,GRN,YEL,CORAL,COB];ln=[34,26,38,22,30,36,24,28]
    e=''.join(f'<ellipse cx="50" cy="{50-l/2-6}" rx="9" ry="{l/2}" fill="{c}" opacity=".92" transform="rotate({i*45} 50 50)"></ellipse>' for i,(c,l) in enumerate(zip(cols,ln)))
    return f'<svg viewBox="0 0 100 100" aria-hidden="true" class="yb-spin" style="width:{size}px;height:{size}px;animation-duration:24s">{e}<circle cx="50" cy="50" r="8" fill="{YEL}"></circle></svg>'
def seed(k,text,meta,rot):
    return f'<a href="#" style="display:flex;align-items:center;gap:14px;background:#fff;border-radius:20px;padding:10px 16px 10px 10px;transform:rotate({rot}deg);text-decoration:none;color:{INK}">{stk(k,size=46)}<span style="display:flex;flex-direction:column;gap:1px;min-width:0"><span style="{SERIF};font-style:italic;font-size:23px;line-height:1.1">{text}</span><span style="{BODY};font-weight:600;font-size:14px">{meta}</span></span></a>'
bud=f'''<svg viewBox="0 0 60 64" aria-hidden="true" style="width:54px;height:58px;overflow:visible"><path d="M30 62 Q29 46 30 34" stroke="#00A95C" stroke-width="3" fill="none" stroke-linecap="round"></path><path d="M30 50 q-12 -8 -18 -2 q8 8 18 2z" fill="#00A95C"></path><g class="yb-bud"><path d="M30 6 C42 14 42 30 30 36 C18 30 18 14 30 6z" fill="#FF48B0" style="mix-blend-mode:multiply"></path><path d="M30 12 C37 18 37 30 30 36 C25 30 24 20 30 12z" fill="#0078BF" opacity=".55" style="mix-blend-mode:multiply"></path></g><path class="yb-twinkle" d="{IC['faith']}" transform="translate(42 0) scale(.6)" fill="{YEL}"></path><path class="yb-twinkle" style="animation-delay:-1.2s" d="{IC['faith']}" transform="translate(4 16) scale(.45)" fill="{SKY}"></path></svg>'''
def stop(vis,lab,sub,dy,href='#'):
    return f'<a href="{href}" style="display:flex;flex-direction:column;align-items:center;gap:4px;text-decoration:none;color:{INK};margin-top:{dy}px;text-align:center"><span style="width:62px;height:62px;display:flex;align-items:center;justify-content:center">{vis}</span><span style="{BODY};font-weight:800;font-size:14px;line-height:1.15">{lab}</span><span style="{BODY};font-weight:500;font-size:13px;line-height:1.2">{sub}</span></a>'
path='M20 52 C 70 10, 100 100, 155 60 S 240 10, 270 70 S 330 40, 345 30'
wander=f'''<div style="position:relative">
<div style="display:flex;justify-content:space-between;align-items:baseline;padding:0 4px 4px"><h2 style="margin:0;{BODY};font-weight:800;font-size:19px">Wander your year</h2><span style="{BODY};font-size:14px">Any time, any order</span></div>
<svg viewBox="0 0 358 130" aria-hidden="true" style="position:absolute;left:0;top:26px;width:358px;height:130px"><path d="{path}" stroke="{INK}" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-dasharray="0.5 9" opacity=".55"></path></svg>
<div style="position:relative;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:4px">
{stop(wheel(56),'Wheel of life','Check in',0)}
{stop(f'<span class="yb-bob" style="display:inline-block;--r:-6deg">{sticker("faith","tri",LIL,size=54)}</span>','Year type','The Free Spirit',26)}
{stop(f'<span class="yb-bob" style="display:inline-block;--r:8deg;animation-delay:-1.5s">{sticker("travel","blob",SKY,size=54)}</span>','Looking ahead','A word for 2027',0)}
{stop(bud,'Your bloom','Opens 1 Dec',22)}
</div></div>'''
inner=f'''<div style="position:absolute;left:24px;right:24px;top:24px;display:flex;justify-content:space-between;align-items:center">{wordmark()}<span style="{BODY};font-weight:700;font-size:13px;background:{INK};color:#fff;padding:5px 10px;border-radius:999px">2026</span></div>
<div style="position:absolute;left:16px;right:16px;top:62px;height:262px;border-radius:30px;overflow:hidden">{theme_bg('spring',0,44)}{petals(PETALS['spring'],6,9)}
<div style="position:absolute;right:14px;top:12px;width:104px" class="yb-breathe">{BQ}</div>
<div style="position:absolute;left:20px;top:22px;width:216px;display:flex;flex-direction:column;gap:6px"><div style="{SERIF};font-style:italic;font-size:24px;line-height:1">Hi Jun,</div><h1 style="margin:0;{DISP};font-size:26px;line-height:1.02;font-weight:900">What’s<br>blooming or glooming?</h1><div style="{BODY};font-weight:500;font-size:15px;line-height:1.3;margin-top:0;width:320px;white-space:nowrap">The highs, the lows, the in-betweens.</div></div>
<div style="position:absolute;left:14px;right:14px;bottom:14px;height:62px;display:flex;align-items:center;gap:4px;background:rgba(255,255,255,.92);border-radius:22px;padding:0 4px 0 18px;color:{INK}">
<sc-if value="{{{{ editing }}}}" hint-placeholder-val="{{{{ true }}}}"><div style="position:relative;flex:1;min-width:0;height:100%;display:flex;align-items:center">
<sc-if value="{{{{ empty }}}}" hint-placeholder-val="{{{{ true }}}}"><span aria-hidden="true" style="position:absolute;left:0;top:50%;transform:translateY(-50%);{SERIF};font-style:italic;font-size:22px;color:#4A4560;pointer-events:none">A few words…</span></sc-if>
<input type="text" value="{{{{ text }}}}" onChange="{{{{ type }}}}" aria-label="What's blooming or glooming? A few words" style="all:unset;position:relative;width:100%;height:100%;{BODY};font-size:19px;font-weight:500;color:{INK}"></div></sc-if>
<sc-if value="{{{{ done }}}}" hint-placeholder-val="{{{{ false }}}}"><div role="status" class="yb-pop" style="flex:1;display:flex;align-items:center;gap:10px;{BODY};font-weight:700;font-size:17px"><svg viewBox="0 0 60 64" aria-hidden="true" style="width:28px;height:30px;overflow:visible"><path d="M30 62 Q29 46 30 34" stroke="#00A95C" stroke-width="4" fill="none" stroke-linecap="round"></path><path d="M30 50 q-12 -8 -18 -2 q8 8 18 2z" fill="#00A95C"></path><path d="M30 6 C42 14 42 30 30 36 C18 30 18 14 30 6z" fill="{PINK}"></path></svg>Seed planted</div></sc-if>
<button type="button" onClick="{{{{ save }}}}" aria-label="Save seed" aria-disabled="{{{{ empty }}}}" style="all:unset;cursor:pointer;position:relative;width:56px;height:56px;flex:none;display:flex;align-items:center;justify-content:center;color:{INK}">
<sc-if value="{{{{ done }}}}" hint-placeholder-val="{{{{ false }}}}"><span aria-hidden="true" class="yb-spark" style="position:absolute;left:8px;top:6px;width:10px;height:10px;background:{YEL};clip-path:polygon(50% 0,62% 38%,100% 50%,62% 62%,50% 100%,38% 62%,0 50%,38% 38%)"></span><span aria-hidden="true" class="yb-spark" style="position:absolute;right:6px;top:12px;width:8px;height:8px;border-radius:50%;background:{PINK};animation-delay:.08s"></span><span aria-hidden="true" class="yb-spark" style="position:absolute;left:18px;bottom:6px;width:9px;height:9px;background:{SKY};clip-path:polygon(50% 0,62% 38%,100% 50%,62% 62%,50% 100%,38% 62%,0 50%,38% 38%);animation-delay:.15s"></span></sc-if>
<svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" style="{{{{ arrowStyle }}}}"><path d="M4 12h15M13 6l6 6-6 6"></path></svg></button></div></div>
<div style="position:absolute;left:20px;right:20px;top:340px;display:flex;flex-direction:column;gap:10px">
<div style="display:flex;justify-content:space-between;align-items:baseline"><h2 style="margin:0;{BODY};font-weight:800;font-size:19px">Lately</h2><a href="#" style="{BODY};font-weight:600;font-size:15px;color:{COB};text-decoration:none">All seeds</a></div>
{seed('makan','Penang food trip','Food · Oct',-1)}{seed('work','Said yes to the new role','Work & study · Sep',1)}</div>
<div style="position:absolute;left:16px;right:16px;top:540px">{wander}</div>
{tabbar('Home')}'''
LOGIC='''renderVals(){
const s=this.state||{};const t=s.text||'';const ph=s.ph||'';const empty=!t.trim();
const A={'':'transform:none;opacity:'+(empty?'.35':'1')+';transition:transform .2s cubic-bezier(.3,1.4,.5,1),opacity .2s',go:'transform:translateX(16px);opacity:0;transition:transform .22s ease-in,opacity .22s ease-in',done:'transform:translateX(-10px);opacity:0;transition:none'};
return {text:t,empty:empty&&ph!=='done',editing:ph!=='done',done:ph==='done',arrowStyle:A[ph],
type:(e)=>this.setState({text:e.target.value}),
save:()=>{if(empty||ph)return;this.setState({ph:'go'});setTimeout(()=>this.setState({ph:'done',text:''}),230);setTimeout(()=>this.setState({ph:''}),1700);}};
}'''
open('out/project/HomeC.dc.html','w').write(page('Home C',phone(inner),logic=LOGIC))
