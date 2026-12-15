"""Wheel tab = the labelled flower from Your shape (her pick, 15 Dec): names + scores round the
flower, Most full / Most room to grow, tap a petal's label to see its seeds. Replaces the chip list.
Board: Wheel. Idempotent."""
import sys, os
D = sys.argv[1]
A = "font-family:'Archivo',sans-serif"
def one(t, a, b):
    assert t.count(a) == 1, (a[:70], t.count(a)); return t.replace(a, b)
for B in ('Wheel', 'WheelEmpty'):
  p = os.path.join(D, B + '.dc.html'); t = open(p).read()
  if 'data-yb-wtab' in t: print(B, 'already'); continue
  a = t.index('<div style="display:flex;justify-content:center"><svg viewBox="-6 -6 212 212" role="img" aria-label="Your Wheel of Life"')
  z = t.index('</sc-for></div>', t.index('{{ legend }}')) + len('</sc-for></div>')
  NEW = ('<div data-yb-wtab="1" style="position:relative;flex:none;height:320px;margin:0 -12px">'
         '<svg viewBox="-6 -6 212 212" role="img" aria-label="Your Wheel of Life" style="position:absolute;left:50%;top:160px;width:220px;height:220px;transform:translate(-50%,-50%);overflow:visible">'
         '<sc-for list="{{ petals }}" as="p" hint-placeholder-count="9"><path d="{{ p.d }}" transform="{{ p.t }}" fill="{{ p.fill }}" fill-opacity="{{ p.fo }}" stroke="{{ p.st }}" stroke-width="{{ p.sw }}" stroke-dasharray="{{ p.dash }}"></path></sc-for>'
         '<polygon points="{{ poly }}" fill="rgba(255,255,255,.18)" stroke="#17142B" stroke-opacity=".7" stroke-width="1.6" stroke-linejoin="round"></polygon>'
         '<circle cx="100" cy="100" r="11" fill="#FFE14D" stroke="#17142B" stroke-width="1.5"></circle></svg>'
         '<sc-for list="{{ labels }}" as="b" hint-placeholder-count="9"><a href="WheelPetal.dc.html" onClick="{{ b.pick }}" style="position:absolute;transform:translate(-50%,-50%);max-width:{{ b.mw }};text-align:center;'
         f'{A};font-size:{{{{ b.fs }}}};line-height:1.15;color:#17142B;text-decoration:none;background:rgba(255,255,255,.85);border-radius:10px;padding:3px 8px;box-shadow:0 1px 0 rgba(23,20,43,.06);{{{{ b.pos }}}}">'
         '{{ b.n }} <b style="font-variant-numeric:tabular-nums">{{ b.v }}</b></a></sc-for></div>'
         f'<sc-if value="{{{{ hasHL }}}}" hint-placeholder-val="{{{{ true }}}}"><div style="display:flex;justify-content:center;gap:8px;flex-wrap:wrap;{A};font-size:14px"><span style="background:#fff;border-radius:999px;padding:6px 12px">Most full: <b>{{{{ fullest }}}}</b></span><span style="background:#fff;border-radius:999px;padding:6px 12px">Most room to grow: <b>{{{{ lowest }}}}</b></span></div></sc-if>'
         f'<div style="text-align:center;{A};font-size:14px;color:#6B6680">Tap a petal’s name to see its seeds</div>')
  t = t[:a] + NEW + t[z:]
  LOG = ("const nP=A.length;const sco=A.filter(a=>sc[a.k]);const hi=sco.slice().sort((a,b)=>sc[b.k]-sc[a.k])[0];const lo=sco.slice().sort((a,b)=>sc[a.k]-sc[b.k])[0];"
         "const labels=A.map((a,j)=>{const th=j*2*Math.PI/nP;const R=134;const x=R*Math.sin(th),y=160-R*Math.cos(th);"
         "return {n:a.n,v:sc[a.k]||'',fs:nP>9?'11.5px':'12.5px',mw:nP>9?'76px':'88px',pos:'left:calc(50% + '+x.toFixed(1)+'px);top:'+y.toFixed(1)+'px',pick:()=>{if(G)G.sel=a.k;}};});")
  t = one(t, "const any=A.some(a=>sc[a.k]);return {", "const any=A.some(a=>sc[a.k]);" + LOG + "return {labels:labels,hasHL:!!hi&&!!lo&&sco.length>1&&sc[hi.k]!==sc[lo.k],fullest:hi?hi.n:'',lowest:lo?lo.n:'',")
  open(p, 'w').write(t); print(B, ': labelled flower')
