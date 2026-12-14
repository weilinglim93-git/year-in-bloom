from common import *
import json
def tint(h,a=.2):
    h=h.lstrip('#');r,g,b=[int(h[i:i+2],16) for i in (0,2,4)]
    return '#%02X%02X%02X'%tuple(round(255-(255-v)*a) for v in (r,g,b))
_byk={c[0]:c for c in CATS}
sel=[_byk[k] for k in ('love','family','friends','health','work','money','growth','fun','makan')]+[('other','Something else','blob','#B69CFF')]
data=json.dumps([{'k':k,'n':n,'shape':SH[s],'icon':IC.get(k,'M6 12h.01M12 12h.01M18 12h.01'),'col':c,'tint':tint(c),'fg':'#fff' if c in DARK else INK} for k,n,s,c in sel])
def svgh(p,size):return f'<svg viewBox="0 0 64 64" aria-hidden="true" style="width:{size}px;height:{size}px;flex:none;overflow:visible"><path d="{{{{ {p}.shape }}}}" fill="{{{{ {p}.col }}}}" stroke="#fff" stroke-width="{4 if size<40 else 3}"></path><g transform="translate(18.4 18.4) scale(1.13)" fill="none" stroke="{{{{ {p}.fg }}}}" stroke-width="{2.6 if size<40 else 2}" stroke-linecap="round" stroke-linejoin="round"><path d="{{{{ {p}.icon }}}}"></path></g></svg>'
star=lambda x,y,s,c,d:f'<svg viewBox="0 0 24 24" aria-hidden="true" class="yb-spark" style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;animation-delay:{d}s"><path d="{IC["faith"]}" fill="{c}"></path></svg>'
form=f'''<div style="position:absolute;inset:0;display:flex;flex-direction:column;padding:22px 24px 30px;box-sizing:border-box;gap:22px">
<div style="display:flex;align-items:center;justify-content:space-between"><a href="HomeC.dc.html" aria-label="Close" style="width:44px;height:44px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;color:{INK}"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"></path></svg></a><span style="{BODY};font-weight:700;font-size:16px">New seed</span><button type="button" onClick="{{{{ nextDate }}}}" aria-label="Change date, now {{{{ dateLabel }}}}" style="all:unset;cursor:pointer;{BODY};font-weight:600;font-size:15px;background:{YEL};padding:8px 12px;border-radius:999px">{{{{ dateLabel }}}} ▾</button></div>
<label style="display:flex;flex-direction:column;gap:12px;margin-top:8px"><span style="{DISP};font-size:30px;line-height:1.05;font-weight:900">Plant a moment</span>
<input type="text" value="{{{{ text }}}}" onChange="{{{{ type }}}}" placeholder="first swim of the year" aria-label="Your seed, in a few words" style="all:unset;{SERIF};font-style:italic;font-size:32px;line-height:1.2;padding:6px 0 10px;border-bottom:2.5px solid {INK}"></label>
<div style="{BODY};font-size:15px;margin-top:-10px">A single word is enough.</div>
<div style="display:flex;flex-direction:column;gap:12px"><div style="{BODY};font-weight:700;font-size:17px">Which part of life? <span style="font-weight:500;color:#4A4560">Optional</span></div>
<div style="display:flex;flex-wrap:wrap;gap:8px"><sc-for list="{{{{ chips }}}}" as="c" hint-placeholder-count="8"><button type="button" onClick="{{{{ c.pick }}}}" aria-pressed="{{{{ c.on }}}}" style="all:unset;cursor:pointer;box-sizing:border-box;display:inline-flex;align-items:center;gap:6px;height:36px;padding:0 14px 0 12px;border-radius:999px;{BODY};font-size:15px;white-space:nowrap;transition:background .2s,color .2s;background:{{{{ c.bg }}}};color:{{{{ c.tx }}}};font-weight:{{{{ c.fw }}}};box-shadow:{{{{ c.ring }}}}"><span aria-hidden="true" style="width:9px;height:9px;border-radius:50%;flex:none;background:{{{{ c.dot }}}};box-shadow:inset 0 0 0 1.5px {{{{ c.col }}}};transition:background .2s"></span>{{{{ c.n }}}}</button></sc-for></div></div>
<sc-if value="{{{{ ready }}}}" hint-placeholder-val="{{{{ false }}}}"><button type="button" class="yb-btn" onClick="{{{{ save }}}}" style="all:unset;cursor:pointer;margin-top:auto;text-align:center;background:{INK};color:#fff;{BODY};font-weight:700;font-size:18px;padding:18px;border-radius:999px">Plant it</button></sc-if><sc-if value="{{{{ waiting }}}}" hint-placeholder-val="{{{{ true }}}}"><div style="margin-top:auto;text-align:center;background:#E7E3EF;color:{INK};{BODY};font-weight:700;font-size:18px;padding:18px;border-radius:999px">Type a word or two first</div></sc-if></div>'''
done=f'''<div style="position:absolute;inset:0" class="yb-bloom">{grad('haze',50)}</div>
<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;padding:0 32px;text-align:center">
<div style="position:relative" class="yb-pop">{svgh('pickc',110)}{star(-20,-14,26,YEL,.3)}{star(104,-6,18,PINK,.4)}{star(96,96,20,COB,.5)}{star(-18,90,14,'#fff',.45)}</div>
<div class="yb-rise" style="{DISP};font-size:40px;font-weight:900">Planted.</div>
<div class="yb-rise2" style="{SERIF};font-style:italic;font-size:30px;line-height:1.15">{{{{ shown }}}}</div>
<div class="yb-rise3" style="{BODY};font-size:17px;line-height:24px">It joins your seeds and blooms in December.</div></div>
<div style="position:absolute;left:24px;right:24px;bottom:30px;display:flex;flex-direction:column;gap:10px;align-items:center">
<button type="button" onClick="{{{{ again }}}}" style="all:unset;cursor:pointer;align-self:stretch;text-align:center;background:{INK};color:#fff;{BODY};font-weight:700;font-size:18px;padding:18px;border-radius:999px">Plant another</button>
<a href="HomeC.dc.html" style="{BODY};font-weight:600;font-size:17px;color:{INK};padding:10px">Back to Home</a></div>'''
inner=f'''<sc-if value="{{{{ editing }}}}" hint-placeholder-val="{{{{ true }}}}">{form}</sc-if><sc-if value="{{{{ saved }}}}" hint-placeholder-val="{{{{ false }}}}">{done}</sc-if>'''
logic='''renderVals(){
const s=this.state||{};const C=%s;const pick=s.pick||null;
const pc=C.find(c=>c.k===pick)||C[C.length-1];const text=s.text==null?'':s.text;
const D=['Today, 14 Dec','Yesterday','12 Oct','Pick a date'];const d=s.d||0;const ok=!!text.trim();
return {dateLabel:D[d],nextDate:()=>this.setState({d:(d+1)%%4}),ready:ok,waiting:!ok,editing:!s.saved,saved:!!s.saved,text:text,shown:text.trim()||'supper with the old gang',pickc:pc,
type:(e)=>this.setState({text:e.target.value}),
save:()=>this.setState({saved:true}),again:()=>this.setState({saved:false,text:'',pick:null}),
chips:C.map(c=>{const on=c.k===pick;return {...c,on:on,bg:on?c.tint:'transparent',tx:on?'#17142B':'#5C5670',fw:on?'700':'500',ring:on?'inset 0 0 0 1.5px '+c.col:'inset 0 0 0 1px #DAD4E6',dot:on?c.col:'transparent',pick:()=>this.setState({pick:on?null:c.k})};})};
}'''%data
open('out/project/CaptureA.dc.html','w').write(page('Quick capture A',phone(inner),logic=logic))
