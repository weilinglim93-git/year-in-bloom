"""A share card worth posting, and the preview = the saved card (test round 3: Aisyah, Mei, Daniel).
Idempotent (marker data-yb-card). Boards RecapShare, RecapDone, RecapA.
- One card design everywhere: RecapShare's 250x375 card. RecapDone shows it at 60%, the recap's
  "Your card" slide at 68%, so what you edit is what you save.
- Card colours follow the recap's colour pick (G.cardTheme {k,v}); dreamy blobs keep the look.
- "On your card" adds My name (off = "My 2026") and My Wheel flower (your petals, longer = higher score)
  in place of the bouquet. A small wordmark sits at the foot of the card.
- Share sheet: Save card + Share (the phone's own share options), no fake app icons. The "Saved" toast
  only shows after a save.
"""
import sys, os, re
D = sys.argv[1]
A = "font-family:'Archivo',sans-serif"
MARK = 'data-yb-card="1"'

def block(t, start):
    """Return (i, j) of the balanced <div ...>...</div> that starts at index start."""
    i = start; depth = 0; k = start
    while True:
        a = t.find('<div', k); b = t.find('</div>', k)
        if a != -1 and a < b:
            depth += 1; k = a + 4
        else:
            depth -= 1; k = b + 6
            if depth == 0:
                return i, k

share_p = os.path.join(D, 'RecapShare.dc.html'); share = open(share_p).read()
if MARK in share:
    print('sharepass: already'); sys.exit(0)

home = open(os.path.join(D, 'HomeC.dc.html')).read()
wi = home.index('<div role="img" aria-label="Year in Bloom"'); wj = home.index('</div>', wi) + 6
WM = home[wi:wj].replace('font-size:16px;line-height:1', 'font-size:11px;line-height:1').replace('width:15px;height:15px', 'width:10.5px;height:10.5px')

cs = share.index('<div style="position:relative;width:250px;height:375px')
ci, cj = block(share, cs)
CARD = share[ci:cj]
assert '’s 2026' in CARD and 'Full, tender.' in CARD
# colours
CARD = CARD.replace('overflow:hidden;background:#F1F6FF">', 'overflow:hidden;background:{{ cb0 }}">', 1)
for n, c in enumerate(['#9EC5FF', '#CBB9FF', '#B4F0DD', '#FFD3E8'], 1):
    CARD = CARD.replace(f'background:{c};filter:blur', f'background:{{{{ cb{n} }}}};filter:blur', 1)
CARD = CARD.replace('<div style="position:relative;width:250px;height:375px', '<div ' + MARK + ' style="position:relative;width:250px;height:375px', 1)
# name
NAME = '<span style="font-family:\'Archivo\',sans-serif;font-weight:700;font-size:13px">Wei’s 2026</span>'
assert NAME in CARD
CARD = CARD.replace(NAME, '<sc-if value="{{ showName }}" hint-placeholder-val="{{ true }}">' + NAME + '</sc-if>'
                    '<sc-if value="{{ noName }}" hint-placeholder-val="{{ false }}"><span style="font-family:\'Archivo\',sans-serif;font-weight:700;font-size:13px">My 2026</span></sc-if>')
# art
bs = CARD.index('<div style="width:105px;align-self:flex-end;margin-top:auto">')
bi, bj = block(CARD, bs)
FLOWER = ('<sc-if value="{{ showFlower }}" hint-placeholder-val="{{ false }}"><div style="width:122px;align-self:flex-end;margin-top:auto;margin-right:-4px">'
          '<svg viewBox="-6 -6 212 212" role="img" aria-label="My Wheel of Life" style="display:block;width:100%;height:auto;overflow:visible">'
          '<sc-for list="{{ fp }}" as="p" hint-placeholder-count="9"><path d="{{ p.d }}" transform="{{ p.t }}" fill="{{ p.c }}" fill-opacity="{{ p.o }}" style="mix-blend-mode:multiply"></path></sc-for>'
          '<circle cx="100" cy="100" r="12" fill="#FFE14D" stroke="#17142B" stroke-width="1.6"></circle></svg></div></sc-if>')
CARD = CARD[:bi] + '<sc-if value="{{ showBouquet }}" hint-placeholder-val="{{ true }}">' + CARD[bi:bj] + '</sc-if>' + FLOWER + CARD[bj:]
# wordmark at the foot
TYPE = '<span style="font-family:\'Archivo\',sans-serif;font-size:12px;font-weight:600;display:block">The Free Spirit</span>'
assert TYPE in CARD
CARD = CARD.replace(TYPE, TYPE + '<div style="margin-top:6px;opacity:.85">' + WM + '</div>')

JS = r"""const YBPAL={winter:['#F1F6FF','#9EC5FF','#CBB9FF','#B4F0DD','#FFD3E8'],spring:['#FFF3FA','#FF9CCB','#FFE45C','#C7A8FF','#B6F2C8'],summer:['#FFF6EC','#FF8A6E','#FFE14D','#7FB2FF','#FFB38A'],autumn:['#FFF3EA','#FF9A55','#FFC2A0','#F28DB2','#D9CF8A']};
const YBSOFT=(b,T,hw)=>{const Lp=b-T,h=hw*1.1,k=.26,f=(v)=>v.toFixed(2);const sd=(sg)=>{const qx=100+sg*2*h,qy=b-.55*Lp;const B=sg>0?[100,b]:[100,T],E=sg>0?[100,T]:[100,b];let c1=[B[0]+2/3*(qx-B[0]),B[1]+2/3*(qy-B[1])],c2=[E[0]+2/3*(qx-E[0]),E[1]+2/3*(qy-E[1])];const tc=[100+sg*1.05*h,b-.98*Lp];if(sg>0)c2=[c2[0]*(1-k)+tc[0]*k,c2[1]*(1-k)+tc[1]*k];else c1=[c1[0]*(1-k)+tc[0]*k,c1[1]*(1-k)+tc[1]*k];return `C${f(c1[0])} ${f(c1[1])} ${f(c2[0])} ${f(c2[1])} ${f(E[0])} ${f(E[1])}`;};return `M100 ${b}`+sd(1)+sd(-1)+'Z';};
const YBCARD=(G,C,th)=>{C=C||{};th=th||{k:'winter',v:0};const P0=YBPAL[th.k]||YBPAL.winter;const bl=P0.slice(1);const rot=th.v?bl.slice(1).concat(bl.slice(0,1)):bl;
const SP=[{k:'love',c:'#FF4FB0'},{k:'family',c:'#FF9A3C'},{k:'friends',c:'#4CC2FF'},{k:'health',c:'#FF7A66'},{k:'work',c:'#2445FF'},{k:'money',c:'#FFE14D'},{k:'growth',c:'#18B26B'},{k:'fun',c:'#B69CFF'},{k:'makan',c:'#FF9A3C'}];
const SS={love:9,family:8,friends:7,health:5,work:6,money:4,growth:7,fun:8,makan:9};
const A=(G&&G.petals&&G.petals.length)?G.petals:SP;const sc=G?(G.scores||{}):SS;const any=A.some(a=>sc[a.k]);
const fp=A.map((a,j)=>{const v=sc[a.k];const L=v?26+v*6.3:(any?30:70);return {t:'rotate('+(j*360/A.length).toFixed(2)+' 100 100)',d:YBSOFT(100,100-L-5,Math.min(13,6+L*.09)),c:a.c,o:v||!any?.9:.3};});
const nm=C.name!==false,fl=!!C.flower;
return {cb0:P0[0],cb1:rot[0],cb2:rot[1],cb3:rot[2],cb4:rot[3],showName:nm,noName:!nm,showFlower:fl,showBouquet:!fl,fp:fp};};
"""

def add_js(t, merge):
    t = t.replace('class Component extends DCLogic {', JS + 'class Component extends DCLogic {', 1)
    return merge(t)

# ---- RecapShare
share = share[:ci] + CARD + share[cj:]
gs = share.index('<div style="display:grid;grid-template-columns:repeat(4,1fr)')
gi, gj = block(share, gs)
ts = share.index('<div class="yb-pop" style="align-self:center;display:inline-flex', gj)
ti, tj = block(share, ts)
SHEET = ('<div style="display:flex;gap:10px">'
         f'<button type="button" class="yb-btn" onClick="{{{{ saveCard }}}}" style="all:unset;cursor:pointer;flex:1;text-align:center;background:#17142B;color:#fff;{A};font-weight:800;font-size:17px;padding:17px;border-radius:999px">Save card</button>'
         f'<button type="button" onClick="{{{{ shareCard }}}}" style="all:unset;cursor:pointer;flex:1;text-align:center;background:#fff;color:#17142B;{A};font-weight:800;font-size:17px;padding:17px;border-radius:999px;box-shadow:inset 0 0 0 1.5px rgba(23,20,43,.12)">Share</button></div>'
         f'<div style="{A};font-size:15px;line-height:1.4;color:#4A4560;text-align:center">Share opens your phone\'s own options, like Instagram, TikTok and WhatsApp.</div>'
         '<sc-if value="{{ toast }}" hint-placeholder-val="{{ false }}"><div class="yb-pop" role="status" style="align-self:center;display:inline-flex;align-items:center;gap:8px;background:#17142B;color:#fff;padding:11px 18px;border-radius:999px;'
         f'{A};font-weight:700;font-size:15px">✓ {{{{ toastTxt }}}}</div></sc-if>')
share = share[:gi] + SHEET + share[gj:ti] + share[tj:]
share = share.replace('renderVals() { return {}; }',
                      "renderVals(){const s=this.state||{};const G=(typeof YIB!=='undefined'&&YIB&&YIB.live)?YIB:null;"
                      "return Object.assign(YBCARD(G,G?G.card:null,G?G.cardTheme:null),{toast:!!s.toast,toastTxt:s.toast||'',"
                      "saveCard:()=>this.setState({toast:'Saved to your photos'}),shareCard:()=>this.setState({toast:'Your phone\\'s share options open here'})});}", 1)
assert 'YBCARD(G' in share
share = share.replace('class Component extends DCLogic {', JS + 'class Component extends DCLogic {', 1)
open(share_p, 'w').write(share); print('RecapShare: card + sheet')

# ---- RecapDone
p = os.path.join(D, 'RecapDone.dc.html'); t = open(p).read()
s0 = t.index('<div style="position:relative;width:150px;height:225px')
i, j = block(t, s0)
t = t[:i] + '<div style="position:relative;width:150px;height:225px"><div style="position:absolute;left:0;top:0;transform:scale(.6);transform-origin:0 0">' + CARD + '</div></div>' + t[j:]
t = t.replace('renderVals() { return {}; }',
              "renderVals(){const G=(typeof YIB!=='undefined'&&YIB&&YIB.live)?YIB:null;return YBCARD(G,G?G.card:null,G?G.cardTheme:null);}", 1)
assert 'YBCARD(G' in t
t = t.replace('class Component extends DCLogic {', JS + 'class Component extends DCLogic {', 1)
open(p, 'w').write(t); print('RecapDone: same card')

# ---- RecapA "Your card" slide
p = os.path.join(D, 'RecapA.dc.html'); t = open(p).read()
s0 = t.index('<div style="width:236px;margin:0 auto;border-radius:26px;')
i, j = block(t, s0)
CA = CARD.replace('>Full, tender.<', '>{{ cardLine }}<')
CA = CA.replace('>Penang food trip · new role · Ah Ma’s 90th<', '>{{ cardSeeds }}<')
CA = CA.replace(TYPE, '<sc-if value="{{ on_type }}" hint-placeholder-val="{{ true }}"><sc-if value="{{ hasType }}" hint-placeholder-val="{{ true }}">'
                + TYPE.replace('The Free Spirit', '{{ typeName }}') + '</sc-if></sc-if>')
assert '{{ cardLine }}' in CA and '{{ cardSeeds }}' in CA and '{{ typeName }}' in CA
t = t[:i] + ('<div style="position:relative;width:170px;height:255px;margin:0 auto;flex:none"><div style="position:absolute;left:0;top:0;transform:scale(.68);transform-origin:0 0">'
             + CA + '</div></div>') + t[j:]
# parts: My name + My Wheel flower
old = "const P=[['words','Words'],['seeds','Seeds'],['type','Year type']].filter(([pk])=>pk!=='type'||type)"
assert old in t
t = t.replace(old, "const P=[['words','Words'],['seeds','Seeds'],['type','Year type'],['name','My name'],['flower','My Wheel flower']].filter(([pk])=>pk!=='flower'||A.some(a=>sc[a.k])).filter(([pk])=>pk!=='type'||type)")
old = "const sh=Object.assign({words:true,seeds:false,type:true},"
assert old in t
t = t.replace(old, "const sh=Object.assign({words:true,seeds:false,type:true,name:true,flower:false},")
old = "return Object.assign(r,{bloomed:"
assert old in t
t = t.replace(old, "if(G)G.cardTheme={k:k,v:v};const _cw=words.map((w,j)=>j?w.toLowerCase():(w.charAt(0).toUpperCase()+w.slice(1).toLowerCase()));"
                   "Object.assign(r,YBCARD(G,sh,{k:k,v:v}),{cardLine:sh.words&&_cw.length?_cw.join(', ')+'.':'In bloom.',cardSeeds:sh.seeds?seeds.slice(0,3).map(x=>x[0]).join(' · '):''});" + old)
t = t.replace('class Component extends DCLogic {', JS + 'class Component extends DCLogic {', 1)
open(p, 'w').write(t); print('RecapA: card slide = saved card')
