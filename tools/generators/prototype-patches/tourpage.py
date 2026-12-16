# Home tour (her ask 16 Dec 3:37pm): a short spotlight tour on the first Home with a plant box.
# 4 stops (plant box, your seeds, Wheel tab, Recap tab), Next / Skip tour, tap anywhere moves on, shows once
# (G.toured); "Show me around" on How it works replays it. Idempotent (/*yb-tour*/).
import sys
p=sys.argv[1]; s=open(p).read()
if '/*yb-tour*/' in s: print('tourpage: already'); sys.exit()
HELP=r'''/*yb-tour*/
const TOUR=[
 {f:scr=>scr.querySelector('input[type=text],input:not([type])'),t:'Plant a seed here.',l:'A few words about a moment. Today, yesterday or months ago.',pad:10},
 {f:scr=>{const h=[...scr.querySelectorAll('h2')].find(x=>/^(Lately|End of 2026|End of 2027|End of last year)$/.test(x.textContent.trim()));return h?h.parentElement.parentElement:tabEl(scr,'Seeds')},t:'Your seeds grow here.',l:'The newest show on Home. All of them live in Seeds.',pad:8},
 {f:scr=>tabEl(scr,'Wheel'),t:'Your flower lives here.',l:'Each petal is a part of your life. You score them in December.',pad:6},
 {f:scr=>tabEl(scr,'Recap'),t:'Your year, wrapped.',l:'Each December your seeds become a recap to keep. Past years stay here.',pad:6}];
function tabEl(scr,n){return [...scr.querySelectorAll('a')].find(a=>a.textContent.trim()===n&&/\.dc\.html$/.test(a.getAttribute('href')||''))}
function tourDraw(scr){
  if(!G||ff||window.__ybNoTour||!HOMES.includes(cur))return;
  if(G.tourStep===undefined){if(G.toured||!scr.querySelector('input[type=text],input:not([type])'))return;G.tourStep=0}
  if(G.tourStep===null)return;
  let i=G.tourStep,el=null;while(i<TOUR.length&&!(el=TOUR[i].f(scr)))i++;
  if(i>=TOUR.length){G.tourStep=null;G.toured=true;return}
  G.tourStep=i;const st=TOUR[i];const R=scr.getBoundingClientRect(),r=el.getBoundingClientRect();const k=R.width/390||1;
  const x=(r.left-R.left)/k-st.pad,y=(r.top-R.top)/k-st.pad,w=r.width/k+st.pad*2,h=r.height/k+st.pad*2;
  const below=y+h<480;const card=below?('top:'+Math.round(y+h+14)+'px'):('bottom:'+Math.round(844-y+14)+'px');
  const n=TOUR.length,last=i===n-1;
  const ov=document.createElement('div');ov.setAttribute('data-yb-tour','next');ov.setAttribute('role','dialog');ov.setAttribute('aria-label','Quick tour, '+(i+1)+' of '+n);
  ov.style.cssText='position:absolute;inset:0;z-index:60;cursor:pointer';
  ov.innerHTML='<div aria-hidden="true" style="position:absolute;left:'+x+'px;top:'+y+'px;width:'+w+'px;height:'+h+'px;border-radius:22px;box-shadow:0 0 0 2000px rgba(23,20,43,.55),0 0 0 3px #FAF7F0 inset;transition:all .35s cubic-bezier(.3,1,.4,1);pointer-events:none"></div>'+
   '<div style="position:absolute;left:20px;right:20px;'+card+';background:#FAF7F0;border-radius:22px;padding:18px 18px 14px;box-shadow:0 12px 32px rgba(23,20,43,.25);cursor:default" class="yb-rise">'+
   '<div style="font-family:Archivo,sans-serif;font-size:13px;font-weight:700;color:#4A4560;margin-bottom:6px">'+(i+1)+' of '+n+'</div>'+
   '<div style="font-family:Archivo,sans-serif;font-stretch:125%;font-weight:900;font-size:22px;line-height:1.1;color:#17142B;margin-bottom:6px">'+st.t+'</div>'+
   '<div style="font-family:\'Instrument Serif\',serif;font-size:19px;line-height:1.25;color:#17142B">'+st.l+'</div>'+
   '<div style="display:flex;justify-content:space-between;align-items:center;margin-top:12px">'+
   (last?'<span></span>':'<button type="button" data-yb-tour="skip" style="all:unset;cursor:pointer;font-family:Archivo,sans-serif;font-weight:700;font-size:15px;color:#4A4560;min-height:44px;display:flex;align-items:center">Skip tour</button>')+
   '<button type="button" data-yb-tour="next" style="all:unset;cursor:pointer;background:#17142B;color:#fff;font-family:Archivo,sans-serif;font-weight:700;font-size:16px;padding:12px 22px;border-radius:999px">'+(last?'Done':'Next')+'</button></div></div>';
  scr.appendChild(ov)}
function tourClick(e){if(!G||G.tourStep===undefined||G.tourStep===null)return false;const t=e.composedPath().find(x=>x.dataset&&x.dataset.ybTour);if(!t)return false;
  e.preventDefault();e.stopPropagation();if(t.dataset.ybTour==='skip'){G.tourStep=null;G.toured=true}else{G.tourStep++;if(G.tourStep>=TOUR.length){G.tourStep=null;G.toured=true}}render();return true}
'''
a="function inject(){\n  const scr=sr.querySelector('.scr');if(!scr)return;\n"
assert a in s
s=s.replace(a,HELP+a,1)
# draw at the very end of inject: find the inject function end is messy; draw from render() after inject()
a="  scr.__b=cur;\n  inject();\n"
assert a in s
s=s.replace(a,"  scr.__b=cur;\n  inject();\n  try{tourDraw(scr)}catch(err){console.error(err)}\n"+
  "  if(cur==='HowItWorks'&&G&&!ff&&!scr.querySelector('[data-yb-tourplay]')){const b=document.createElement('a');b.href='#';b.setAttribute('data-yb-tourplay','1');b.textContent='Show me around the app ›';b.style.cssText='display:flex;align-items:center;justify-content:center;min-height:44px;margin:6px auto 0;font-family:Archivo,sans-serif;font-weight:700;font-size:15px;color:#2445FF;text-decoration:none';const na=[...scr.querySelectorAll('p,div,span')].find(e=>e.children.length===0&&/^No account needed/.test(e.textContent.trim()));if(na)na.insertAdjacentElement('afterend',b);else{b.style.cssText+=';position:absolute;left:0;right:0;bottom:120px;z-index:5';scr.appendChild(b)}}\n",1)
a="sr.addEventListener('click',e=>{const M=window.__ybMusic;"
assert a in s
s=s.replace(a,"sr.addEventListener('click',e=>{if(tourClick(e))return;const tp=e.composedPath().find(x=>x.dataset&&x.dataset.ybTourplay);if(tp&&G){e.preventDefault();e.stopPropagation();G.tourStep=0;G.toured=false;go(home())}},true);\n"+a,1)
open(p,'w').write(s); print('tourpage: done')
