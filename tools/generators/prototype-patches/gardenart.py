# Garden journey art (16 Dec, from the Instagram thread): three painted styles for the GardenJourney stops,
# switchable in the click-through (Soft focus default, Picture book, One line, or the drawn garden).
# Art files: garden/soft.jpg, garden/book.jpg, garden/line.jpg (each "Whole path.jpg", 5000x1100, 5 stops of 1000).
# Patches page.html. Idempotent (/*yb-gart*/).
import sys
p = sys.argv[1]; s = open(p).read()
if '/*yb-gart*/' in s: print('gardenart: already'); sys.exit()
# 1) morph keeps nodes we add on purpose
a = "  const ac=[...a.childNodes],bc=[...b.childNodes];"
assert a in s
s = s.replace(a, "  const ac=[...a.childNodes].filter(n=>!n.__keep),bc=[...b.childNodes];/*yb-gart*/", 1)
# 2) the switch, under the Back / Start over row
a = '<ul class="tips" id="tips"></ul>'
assert a in s
s = s.replace(a, '<div class="row" id="gstyle" hidden><small style="width:100%;margin:6px 0 -2px">Garden pictures</small>'
              '<button type="button" data-g="soft" class="pri">Soft focus</button><button type="button" data-g="book">Picture book</button>'
              '<button type="button" data-g="line">One line</button><button type="button" data-g="drawn">Drawn</button></div>\n      ' + a, 1)
a = '.row button[hidden]{display:none}'
assert a in s
s = s.replace(a, '.row button[hidden],#gstyle[hidden]{display:none}#gstyle{flex-wrap:wrap}', 1)
# 3) after each render, lay the picture under the garden stop
a = "  try{tourDraw(scr)}catch(err){console.error(err)}"
assert a in s
s = s.replace(a, a + "\n  try{gardenArt(scr)}catch(err){console.error(err)}", 1)
fn = r"""
/*yb-gart*/
window.__ybGStyle=window.__ybGStyle||'soft';
function gardenArt(scr){
  const gs=document.getElementById('gstyle');if(gs)gs.hidden=cur!=='GardenJourney';
  const st=window.__ybGStyle;
  if(cur!=='GardenJourney'){delete scr.dataset.gstyle;return}
  if(!sr.querySelector('style[data-gart]')){const css=document.createElement('style');css.setAttribute('data-gart','1');
    css.textContent='.scr[data-gstyle] [data-yb-gwscene],.scr[data-gstyle] .yb-gw-light{display:none!important}[data-yb-gart]{position:absolute;left:0;top:0;width:390px;height:530px;background-repeat:no-repeat;background-size:2409px 530px;transition:background-position .8s cubic-bezier(.45,.05,.2,1)}[data-yb-gart]::after{content:"";position:absolute;left:0;right:0;bottom:0;height:70px;background:linear-gradient(rgba(250,247,240,0),#FAF7F0)}@media(prefers-reduced-motion:reduce){[data-yb-gart]{transition:none}}';
    sr.appendChild(css)}
  const root=scr.querySelector('[data-yb-garden]');if(!root)return;
  let art=root.querySelector(':scope>[data-yb-gart]');
  if(st==='drawn'){delete scr.dataset.gstyle;if(art)art.remove();return}
  scr.dataset.gstyle=st;
  const sc=root.querySelector('[data-yb-gwscene]');const m=sc&&/yb-gw-s(\d)/.exec(sc.getAttribute('class')||'');const c=m?+m[1]:0;
  if(!art){art=document.createElement('div');art.setAttribute('data-yb-gart','1');art.setAttribute('aria-hidden','true');art.__keep=true;root.insertBefore(art,root.firstChild)}
  const url='garden/'+st+'.jpg';if(art.dataset.u!==url){art.style.backgroundImage='url("'+url+'")';art.dataset.u=url}
  art.style.backgroundPosition=(-(c*481.8+45.9)).toFixed(1)+'px 0';
}
document.getElementById('gstyle').addEventListener('click',e=>{const b=e.target.closest('button[data-g]');if(!b)return;window.__ybGStyle=b.dataset.g;
  document.querySelectorAll('#gstyle button').forEach(x=>x.classList.toggle('pri',x===b));render()});
"""
a = "function render(){"
s = s.replace(a, fn + a, 1)
open(p, 'w').write(s); print('gardenart: done')
