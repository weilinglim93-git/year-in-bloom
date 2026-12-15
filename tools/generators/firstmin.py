#!/usr/bin/env python3
"""Prompt 1 of her 'next update' inspo doc (16 Dec): the first minute.
- SplashFirst: wordmark at the top, the one-line mark draws itself (stem 1.6s, ends at the pink heart),
  the heart pulses once, the five petals open from it; "Your year, in bloom." + one line + "Start my flower".
  Reduced motion = finished mark, no animation.
- Petals + DecPetals ("Make it yours."): start with NO petals, only the pink centre. Each tap springs a petal
  from the centre (0.5s, small overshoot), tapping again folds it away. Counter "0 of 6" ->
  "6 petals. That's a flower!" (Continue wakes up), max 12. "Pick 8 for me" opens 8 one by one.
  Bigger flower, centred under the title; "More ideas" folded.
Run after markpass (which writes SplashFirst), before readpass. Idempotent."""
import sys, re
P = sys.argv[1].rstrip('/') + '/'
MARK = '/*yb-first1*/'

# ---------- opening screen ----------
f = P + 'SplashFirst.dc.html'
s = open(f, encoding='utf-8').read()
if MARK not in s:
    css = (MARK + "@keyframes ybDraw{0%{stroke-dashoffset:1;opacity:0}2%{opacity:1}100%{stroke-dashoffset:0;opacity:1}}"
           "@keyframes ybDotIn{0%{transform:scale(0)}45%{transform:scale(1.7)}100%{transform:scale(1)}}"
           "@keyframes ybPetal{0%{transform:scale(0) rotate(-25deg);opacity:0}60%{transform:scale(1.08) rotate(3deg);opacity:1}100%{transform:none;opacity:1}}"
           "@keyframes ybFade{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}"
           ".yb-draw{stroke-dasharray:1 1;animation:ybDraw 1.6s cubic-bezier(.55,.1,.35,1) .3s both}"
           ".yb-draw2{stroke-dasharray:1 1;animation:ybDraw .5s ease-out .75s both}"
           ".yb-heart{transform-origin:62.5px 61px;animation:ybDotIn .55s cubic-bezier(.3,.7,.3,1) 1.85s both}"
           ".yb-pet{transform-origin:62.5px 61px;animation:ybPetal .55s cubic-bezier(.3,.7,.3,1) both}"
           ".yb-in{animation:ybFade .6s ease-out both}"
           "@media (prefers-reduced-motion:reduce){.yb-draw,.yb-draw2,.yb-heart,.yb-pet,.yb-in{animation:none}}")
    s = s.replace('/*yb-mark*/', '/*yb-mark*/' + css, 1)
    # wordmark (reuse the existing one, smaller)
    wm = re.search(r'<div role="img" aria-label="Year in Bloom".*?m</div>', s, re.S).group(0)
    wm = wm.replace('font-size:32px', 'font-size:22px').replace('width:30px;height:30px', 'width:21px;height:21px')
    # the mark, split so each part can move; viewBox carries the (optically centred) placement
    sw = 'fill="none" stroke="#FFF6E6" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"'
    pets = ['M58.6 61.7 Q51.0 56.0 43.7 64.2 Q53.3 69.5 58.6 61.7', 'M60.7 57.4 Q63.8 48.5 53.7 44.0 Q51.6 54.8 60.7 57.4',
            'M65.3 58.1 Q74.9 58.1 75.9 47.0 Q64.8 48.5 65.3 58.1', 'M66.0 62.9 Q68.7 72.5 80.0 70.4 Q75.5 59.9 66.0 62.9',
            'M61.8 64.9 Q53.9 70.2 59.2 79.9 Q67.5 72.6 61.8 64.9']
    order = [1, 2, 3, 4, 0]  # open clockwise from the top
    pp = ''.join(f'<path class="yb-pet" style="animation-delay:{2.15 + n * .09:.2f}s" d="{pets[i]}" {sw}></path>' for n, i in enumerate(order))
    mark = (f'<svg viewBox="0.212 -7.932 111.111 111.111" role="img" aria-label="Year in Bloom mark" style="width:210px;height:210px;display:block;overflow:visible">'
            f'<path class="yb-draw" pathLength="1" d="M35.5 7 C36.3 28 36.8 50 36.7 64 C36.6 76 42 79 59.7 63.8" {sw}></path>'
            f'<path class="yb-draw2" pathLength="1" d="M36.4 33 C40.5 24 47.5 15 57.5 7" {sw}></path>'
            f'{pp}<circle class="yb-heart" cx="62.5" cy="61" r="3.5" fill="#FF4FB0"></circle></svg>')
    a = s.find('<svg viewBox="26 4 48 50"')           # drop the drifting petals and the old centre block
    b = s.find('<a href="', a)
    e = s.find('</a></div>\n</x-dc>')
    new = (f'<div class="yb-in" style="position:absolute;left:0;right:0;top:66px;display:flex;justify-content:center;animation-delay:.1s">{wm}</div>'
           f'<div style="position:absolute;left:50%;top:214px;margin-left:-105px">{mark}</div>'
           f'<div style="position:absolute;left:32px;right:32px;top:470px;display:flex;flex-direction:column;align-items:center;gap:14px;text-align:center">'
           f'<h1 class="yb-in" style="margin:0;font-family:\'Instrument Serif\',serif;font-weight:400;font-size:44px;line-height:1.02;color:#FFF6E6;animation-delay:2.7s">Your year, <i>in bloom.</i></h1>'
           f'<p class="yb-in" style="margin:0;font-family:\'Archivo\',sans-serif;font-size:18px;line-height:1.4;color:#FFF4DE;max-width:300px;animation-delay:2.95s">Save small moments all year.<br>See them bloom in December.</p></div>'
           f'<a href="YearGlance.dc.html" data-yb-begin class="yb-in" style="position:absolute;left:50%;bottom:64px;margin-left:-118px;width:236px;height:58px;border-radius:999px;background:#FFF4DE;color:#2445FF;font-family:\'Archivo\',sans-serif;font-weight:800;font-size:18px;display:flex;align-items:center;justify-content:center;gap:10px;text-decoration:none;animation-delay:3.2s">Start my flower'
           f'<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"></path></svg>')
    s = s[:a] + new + s[e:]
    s = s.replace('<title>First open</title>', '<title>First open</title>')
    open(f, 'w', encoding='utf-8').write(s)

# ---------- Make it yours ----------
PCSS = (MARK + "@keyframes ybSpring{0%{transform:scale(0)}55%{transform:scale(1.1)}78%{transform:scale(.96)}100%{transform:scale(1)}}"
        "@keyframes ybFold{from{transform:scale(1)}to{transform:scale(0)}}"
        "@keyframes ybTurn{from{transform:rotate(var(--a0))}to{transform:rotate(var(--a1))}}"
        "@keyframes ybWait{0%,100%{transform:scale(1)}50%{transform:scale(1.3)}}"
        ".yb-spring{animation:ybSpring .5s cubic-bezier(.3,.7,.3,1) both}.yb-fold{animation:ybFold .26s ease-in both}"
        ".yb-turn{animation:ybTurn .5s cubic-bezier(.2,.8,.2,1) both}.yb-wait{transform-origin:90px 90px;animation:ybWait 1.8s ease-in-out infinite}"
        "@media (prefers-reduced-motion:reduce){.yb-spring,.yb-fold,.yb-turn,.yb-wait{animation:none}}")
FLOWER = ('<div style="position:absolute;left:50%;margin-left:-90px;top:164px;width:180px;height:180px"><svg viewBox="0 0 180 180" role="img" aria-label="{{ flowerLabel }}" style="width:180px;height:180px;overflow:visible">'
          '<sc-for list="{{ fl }}" as="p" hint-placeholder-count="8"><g class="yb-turn" style="--a0:{{ p.a0 }}deg;--a1:{{ p.a }}deg;transform:rotate({{ p.a }}deg);transform-origin:90px 90px;animation-delay:{{ p.td }}ms">'
          '<g class="{{ p.cls }}" style="transform-origin:90px 90px;transform:{{ p.base }};animation-delay:{{ p.pd }}ms"><path d="{{ p.d }}" fill="#2445FF" opacity=".92"></path></g></g></sc-for>'
          '<circle class="{{ dotCls }}" cx="90" cy="90" r="10" fill="#FF4FB0"></circle></svg></div>'
          '<div aria-live="polite" style="position:absolute;left:20px;right:20px;top:350px;text-align:center;font-family:\'Archivo\',sans-serif;font-size:16px;line-height:22px;color:#17142B">'
          '<b>{{ counter }}</b><sc-if value="{{ showPick }}" hint-placeholder-val="{{ true }}"><span style="color:#4A4560"> · </span>'
          '<button type="button" data-yb-pick8="1" onClick="{{ pick8 }}" style="all:unset;cursor:pointer;color:#2445FF;font-weight:700;text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:1.5px">Pick 8 for me</button></sc-if></div>')
MOREBTN = ('<sc-if value="{{ noMore }}" hint-placeholder-val="{{ true }}"><button type="button" data-yb-more="1" onClick="{{ openMore }}" style="all:unset;cursor:pointer;box-sizing:border-box;display:inline-flex;align-self:flex-start;align-items:center;gap:6px;height:36px;padding:0 16px;border-radius:999px;border:1px dashed #A49DB5;font-family:\'Archivo\',sans-serif;font-size:15px;font-weight:600;color:#17142B">+ More ideas</button></sc-if>')
JS_TOGGLE = r"""const now=Date.now();const born=s.born||{};const closing=s.closing||{};const prevA=s.prevA||{};const chAt=s.chAt||0;
const angOf=(list)=>{const m={};list.forEach((k,i)=>{m[k]=15+i*360/Math.max(list.length,1)});return m;};
const orderK=(list)=>CAT.ess.concat(CAT.more,(this.state||{}).own||[]).filter(c=>list.includes(c.k)).map(c=>c.k);
const toggle=(k)=>{const S=this.state||{};const cur=S.sel||[];
 if(cur.includes(k)){if((S.closing||{})[k])return;this.setState({closing:Object.assign({},S.closing||{},{[k]:Date.now()}),full:false});
  setTimeout(()=>{const S2=this.state||{};const c0=S2.sel||[];const cl2=Object.assign({},S2.closing||{});delete cl2[k];this.setState({sel:c0.filter(x=>x!==k),closing:cl2,prevA:angOf(orderK(c0)),chAt:Date.now()});},260);return;}
 if(cur.length>=12){this.setState({full:true});return;}
 this.setState({sel:cur.concat([k]),full:false,born:Object.assign({},S.born||{},{[k]:Date.now()}),prevA:angOf(orderK(cur)),chAt:Date.now()});};"""
JS_FL = r"""const A1=angOf(picked.map(c=>c.k));
const fl=picked.map((c,i)=>{const a1=A1[c.k];let a0=prevA[c.k]!=null?prevA[c.k]:a1;while(a0-a1>180)a0-=360;while(a1-a0>180)a0+=360;const cl=closing[c.k],bn=born[c.k];
 return {d:d,c:c.col,a:a1.toFixed(1),a0:a0.toFixed(1),td:Math.min(0,-(now-chAt)),cls:cl?'yb-fold':(bn?'yb-spring':''),base:cl?'scale(0)':'none',pd:cl?-(now-cl):(bn?-(now-bn):0)};});
const nLive=picked.filter(c=>!closing[c.k]).length;
const pick8=()=>{const step=()=>{const S=this.state||{};const cur=S.sel||[];const left=DEF.filter(k=>!cur.includes(k));if(cur.length>=8||cur.length>=12||!left.length)return;toggle(left[0]);setTimeout(step,170);};step();};
const moreKeys=CAT.more.map(c=>c.k);const showMore=!!s.more||sel.some(k=>moreKeys.includes(k)||/^own/.test(k));"""
JS_RET = ("counter:nLive<6?nLive+' of 6':(nLive>=12&&s.full?'12 petals. That’s the most.':nLive+' petals. That’s a flower!'),showPick:nLive<6,pick8:pick8,"
          "showMore:showMore,noMore:!showMore,openMore:()=>set({more:true}),dotCls:nLive?'':'yb-wait',")

for name in ('Petals', 'DecPetals'):
    f = P + name + '.dc.html'
    s = open(f, encoding='utf-8').read()
    if MARK in s:
        continue
    s = s.replace('</style>', PCSS + '</style>', 1)
    # header copy, wider now the flower moved
    s = re.sub(r'Pick the petals for your (<button[^>]*>Wheel of Life</button>): the parts your life is made of\.',
               r'Tap the parts of life you want to look back on. They make your \1.', s)
    s = s.replace('<div style="position:absolute;left:24px;right:150px;top:78px;', '<div style="position:absolute;left:24px;right:24px;top:78px;')
    # flower: centred, bigger, counter under it
    a = s.find('<div style="position:absolute;right:22px;top:70px;width:128px;height:128px">')
    b = s.find('</svg></div>', a) + len('</svg></div>')
    s = s[:a] + FLOWER + s[b:]
    s = s.replace('top:226px;bottom:136px;overflow-y:auto', 'top:390px;bottom:104px;overflow-y:auto')
    s = s.replace('position:absolute;left:0;right:0;bottom:128px;height:26px', 'position:absolute;left:0;right:0;bottom:96px;height:26px')
    s = re.sub(r'<div style="font-family:\'Archivo\',sans-serif;font-size:15px;text-align:center;color:#4A4560"><b style="color:#17142B">\{\{ countLine \}\}</b> Choose 6 to 12\.</div>\s*', '', s)
    s = s.replace('Our suggestions. Tap any to take it off.', 'Our suggestions. Tap to add.')
    # fold "A little more you" behind "+ More ideas"
    m0 = s.find('<div style="display:flex;flex-direction:column;gap:10px"><div style="display:flex;align-items:baseline;justify-content:space-between"><span style="font-family:\'Archivo\',sans-serif;font-weight:800;font-size:16px">A little more you</span>')
    m1 = s.find('\n<div style="position:absolute;left:0;right:0;bottom:96px;height:26px')
    m1 = s.rfind('</div>', m0, m1)  # closes the scroll container
    s = s[:m0] + '<sc-if value="{{ showMore }}" hint-placeholder-val="{{ false }}">' + s[m0:m1] + '</sc-if>' + MOREBTN + s[m1:]
    # logic
    s = s.replace('const sel=s.sel||DEF;', 'const sel=s.sel||[];')
    s = s.replace('hw=Math.max(6,Math.min(19,136/N))', 'hw=Math.max(6,Math.min(N<3?26:19,136/N))')
    t0 = s.find('const toggle=(k)=>{'); t1 = s.find('\n', t0)
    s = s[:t0] + JS_TOGGLE + s[t1:]
    f0 = s.find('const fl=picked.map('); f1 = s.find('\n', f0)
    s = s[:f0] + JS_FL + s[f1:]
    s = s.replace('return {wiOpen:!!s.wi,', 'return {' + JS_RET + 'wiOpen:!!s.wi,', 1)
    open(f, 'w', encoding='utf-8').write(s)
print('firstmin ok')
