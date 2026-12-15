"""sealhopes: her decision (15 Dec, with the council): planted hopes are sealed till the wrap.
During the year you can add one line per petal, "Since then...", and plant a hope on an empty petal.
- MyHopes: no "Edit my hopes"; each hope shows as sealed with a "+ Since then..." line; empty petals get "+ Plant a hope".
- WheelReflect: when that petal already has a hope, the button adds a since-then note instead of replacing it.
- DecWheelHopes: next December shows the hope and the note together.
Idempotent (marker data-yb-seal). Usage: python3 sealhopes.py <boards_dir>"""
import sys, os, re
D = sys.argv[1] if len(sys.argv) > 1 else 'stage/project'
A = "font-family:'Archivo',sans-serif"
S = "font-family:'Instrument Serif',serif;font-weight:400;font-style:italic"
PLUS = '<span aria-hidden="true" style="font-weight:700;margin-right:4px">+</span>'
def rd(b): return open(os.path.join(D, b + '.dc.html')).read()
def wr(b, t): open(os.path.join(D, b + '.dc.html'), 'w').write(t); print(b, 'sealed hopes')
def one(t, old, new, b):
    assert t.count(old) == 1, (b, old[:80]); return t.replace(old, new)

# ---------- MyHopes ----------
b = 'MyHopes'; t = rd(b)
if 'data-yb-seal' in t: print(b, 'already done')
else:
    i = t.index('<sc-if value="{{ has }}"'); j = t.index('</sc-if>', t.index('</sc-for>', i)) + len('</sc-if>')
    INPUT = ('<div style="display:flex;gap:8px;align-items:center;margin-top:6px"><input value="{{ h.val }}" onChange="{{ h.type }}" placeholder="{{ h.ph }}" '
             f'style="all:unset;flex:1;min-width:0;box-sizing:border-box;height:42px;border-radius:14px;background:#F6F4FA;padding:0 14px;{A};font-size:15px;color:#17142B">'
             f'<button type="button" onClick="{{{{ h.done }}}}" style="all:unset;cursor:pointer;height:42px;padding:0 14px;border-radius:999px;background:#17142B;color:#fff;{A};font-weight:700;font-size:14px">Done</button></div>')
    LIST = (f'<sc-if value="{{{{ has }}}}" hint-placeholder-val="{{{{ true }}}}"><div data-yb-seal="1" style="display:flex;align-items:center;gap:10px;background:#FFF2F7;border-radius:20px;padding:12px 14px">'
            '<span aria-hidden="true" style="width:30px;height:30px;border-radius:50%;flex:none;background:radial-gradient(circle at 35% 30%,#FF7CC6,#FF4FB0 55%,#D92E8D)"></span>'
            f'<span style="{A};font-size:14px;line-height:1.4"><b>Sealed till your {{{{ yr }}}} wrap.</b> {{{{ count }}}}. If life changes, add a line under it.</span></div>'
            '<div style="background:#fff;border-radius:24px;padding:4px 16px"><sc-for list="{{ list }}" as="h" hint-placeholder-count="6">'
            '<div style="display:flex;flex-direction:column;gap:4px;padding:12px 0;border-bottom:1px solid rgba(23,20,43,.08)">'
            f'<span style="display:flex;align-items:center;gap:8px;{A};font-weight:700;font-size:14px"><span style="width:10px;height:10px;border-radius:50%;background:{{{{ h.c }}}}"></span>{{{{ h.n }}}}</span>'
            f'<sc-if value="{{{{ h.has }}}}" hint-placeholder-val="{{{{ true }}}}"><span style="{S};font-size:21px;line-height:1.2">{{{{ h.h }}}}</span></sc-if>'
            f'<sc-if value="{{{{ h.empty }}}}" hint-placeholder-val="{{{{ false }}}}"><span style="{A};font-size:14px;color:#5C5670">No hope yet.</span></sc-if>'
            f'<sc-if value="{{{{ h.hasNote }}}}" hint-placeholder-val="{{{{ false }}}}"><button type="button" onClick="{{{{ h.open }}}}" style="all:unset;cursor:pointer;margin-top:2px;padding-left:10px;border-left:2px solid {{{{ h.c }}}};{A};font-size:14px;line-height:1.4;color:#3C3752"><b>Since then:</b> {{{{ h.note }}}}</button></sc-if>'
            f'<sc-if value="{{{{ h.canAdd }}}}" hint-placeholder-val="{{{{ true }}}}"><button type="button" onClick="{{{{ h.open }}}}" style="all:unset;cursor:pointer;align-self:flex-start;margin-top:2px;{A};font-weight:700;font-size:14px;color:#2445FF">{PLUS}{{{{ h.addLabel }}}}</button></sc-if>'
            f'<sc-if value="{{{{ h.editing }}}}" hint-placeholder-val="{{{{ false }}}}">{INPUT}</sc-if>'
            '</div></sc-for></div></sc-if>')
    t = t[:i] + LIST + t[j:]
    t = one(t, '<div style="position:absolute;left:0;right:0;top:76px;bottom:110px;', '<div style="position:absolute;left:0;right:0;top:76px;bottom:20px;', b)
    t = re.sub(r'<div style="position:absolute;left:24px;right:24px;bottom:30px"><a href="PlantHopes\.dc\.html"[^>]*>Edit my hopes</a></div>', '', t)
    assert 'Edit my hopes' not in t
    old = "const L=A.filter(a=>(HP[a.k]||'').trim()).map(a=>({n:a.n,c:a.c,h:HP[a.k]}));"
    new = ("const s=this.state||{};const SN=s.sn||(G?(G.since||{}):{\"health\":\"Hurt my knee in May, so long walks for now.\"});const NH=s.nh||{};"
           "const HP2=Object.assign({},HP,NH);"
           "const keep=(o)=>{const st=Object.assign({sn:SN,nh:NH,op:s.op||'',dr:s.dr||''},o);if(G){G.since=st.sn;G.hopes=Object.assign({},G.hopes||{},st.nh);}this.setState(st);};"
           "const L=A.map(a=>{const h=(HP2[a.k]||'').trim(),nt=(SN[a.k]||'').trim(),ed=s.op===a.k;"
           "return {n:a.n,c:a.c,h:h,has:!!h,empty:false,note:nt,hasNote:!!h&&!!nt&&!ed,canAdd:!ed&&!nt,addLabel:h?'Since then…':'Plant a hope',editing:ed,"
           "ph:h?'One line on what changed':'In '+(G?(G.year||2027):2027)+', I hope…',val:ed?(s.dr||''):'',"
           "open:()=>keep({op:a.k,dr:h?nt:''}),type:(e)=>keep({op:a.k,dr:e.target.value}),"
           "done:()=>{const v=(s.dr||'').trim();if(h)keep({op:'',dr:'',sn:Object.assign({},SN,{[a.k]:v})});else keep({op:'',dr:'',nh:Object.assign({},NH,v?{[a.k]:v}:{})});}};});"
           "const NHP=L.filter(x=>x.has).length;")
    t = one(t, old, new, b)
    t = one(t, "has:L.length>0,none:!L.length&&!w,", "has:NHP>0,none:!NHP&&!w,", b)
    t = one(t, "count:L.length+' of '+A.length+' petals have a hope'", "count:NHP+' of '+A.length+' petals have a hope'", b)
    wr(b, t)

# ---------- WheelReflect ----------
b = 'WheelReflect'; t = rd(b)
if 'data-yb-seal' in t: print(b, 'already done')
else:
    t = one(t, '</svg>Plant a hope for this petal</button>', '</svg><span data-yb-seal="1">{{ plantLabel }}</span></button>', b)
    t = one(t, 'Hope planted for <b>{{ liftName }}</b>. You’ll find it with your hopes for 2027.', '{{ plantedMsg }}', b)
    old = "plant:()=>{if(G&&L){G.hopes=Object.assign({},G.hopes||{},{[L.k]:step||(G.hopes||{})[L.k]||''});G.liftPlanted=true;}this.setState({p:true});}"
    new = ("plant:()=>{if(G&&L){if(sealedH){G.since=Object.assign({},G.since||{},{[L.k]:step||(G.since||{})[L.k]||''});}else{G.hopes=Object.assign({},G.hopes||{},{[L.k]:step||''});}G.liftPlanted=true;}this.setState({p:true});},"
           "plantLabel:sealedH?'Add it under my '+(L?L.n:'')+' hope':'Plant a hope for this petal',"
           "plantedMsg:sealedH?'Added under your '+(L?L.n:'')+' hope as a “Since then” line.':'Hope planted for '+(L?L.n:'')+'. You’ll find it with your hopes for 2027.'")
    t = one(t, old, new, b)
    # sealedH: this petal already has a sealed hope; defined right before the return object
    r = t.rindex('return {', 0, t.index('liftName:L?L.n'))
    t = t[:r] + "const sealedH=!!(G&&L&&G.planted&&((G.hopes||{})[L.k]||'').trim());" + t[r:]
    wr(b, t)

# ---------- DecWheelHopes ----------
b = 'DecWheelHopes'; t = rd(b)
if 'data-yb-seal' in t: print(b, 'already done')
else:
    old = '<span style="font-family:\'Instrument Serif\',serif;font-weight:400;font-style:italic;font-size:20px;line-height:1.2">{{ hope }}</span></div></sc-if>'
    new = ('<span style="font-family:\'Instrument Serif\',serif;font-weight:400;font-style:italic;font-size:20px;line-height:1.2">{{ hope }}</span>'
           f'<sc-if value="{{{{ hasSince }}}}" hint-placeholder-val="{{{{ false }}}}"><span data-yb-seal="1" style="margin-top:4px;padding-left:10px;border-left:2px solid #FF4FB0;{A};font-size:14px;line-height:1.4;color:#3C3752"><b>Since then:</b> {{{{ since }}}}</span></sc-if></div></sc-if>')
    t = one(t, old, new, b)
    t = one(t, "hope:HP[cur.k]||'',hasHope:!!HP[cur.k],",
            "hope:HP[cur.k]||'',hasHope:!!HP[cur.k],since:(SN[cur.k]||''),hasSince:!!HP[cur.k]&&!!(SN[cur.k]||'').trim(),", b)
    t = one(t, "const HP=(G&&G.hopes)?G.hopes:", "const SN=(G&&G.since)?G.since:{\"health\":\"Hurt my knee in May, so long walks for now.\"};const HP=(G&&G.hopes)?G.hopes:", b)
    wr(b, t)
