# Prompt 3 bug 1: make the seed date picker work in the click-through (page.html). Idempotent (marker /*yb-dp*/).
import sys
p=sys.argv[1]; s=open(p).read()
if '/*yb-dp*/' in s: print('datepick: already'); sys.exit()
HELP=r'''/*yb-dp*/const MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],MONL=['January','February','March','April','May','June','July','August','September','October','November','December'];
let seedWhen={},dp=null;
function todayD(){if(ff)return new Date(2027,9,24);const p=person.date.split(' ');return new Date(+p[2],MON.indexOf(p[1]),+p[0])}
function sameD(a,b){return a&&b&&a.getFullYear()===b.getFullYear()&&a.getMonth()===b.getMonth()&&a.getDate()===b.getDate()}
function addD(d,n){const x=new Date(d);x.setDate(x.getDate()+n);return x}
function parseWhen(w){const t=todayD();w=(w||'').trim();if(!w||w==='Today'||w==='Just now')return t;if(w==='Yesterday')return addD(t,-1);if(w==='Last week')return addD(t,-7);const m=/^(\d{1,2}) ([A-Z][a-z]{2})(?: (\d{4}))?$/.exec(w);if(m&&MON.includes(m[2])){const d=new Date(m[3]?+m[3]:t.getFullYear(),MON.indexOf(m[2]),+m[1]);if(!m[3]&&d>t)d.setFullYear(d.getFullYear()-1);return d}return t}
function seedDate(){if(seedWhen[seedSel])return seedWhen[seedSel];const m=mine.find(x=>x.t===seedSel);if(m)return parseWhen(m.when);const t=todayD();const d=new Date(t.getFullYear(),9,12);if(d>t)d.setFullYear(d.getFullYear()-1);return d}
function whenLabel(d,full){const t=todayD();if(sameD(d,t))return 'Today';if(sameD(d,addD(t,-1)))return 'Yesterday';return d.getDate()+' '+MON[d.getMonth()]+((full||d.getFullYear()!==t.getFullYear())?' '+d.getFullYear():'')}
function datePicker(scr){
  if(!dp){const d=seedDate();dp={sel:d,y:d.getFullYear(),m:d.getMonth()}}
  if(dp.drawn)scr.querySelectorAll(".yb-rise,[class*=yb-fade]").forEach(x=>x.style.animation="none");dp.drawn=true;
  const t=todayD();
  const grid=[...scr.querySelectorAll('div')].find(x=>/repeat\(7/.test(x.getAttribute('style')||''));
  if(grid){const kids=[...grid.children];const head=kids.slice(0,7).map(x=>x.outerHTML).join('');
    const base="height:38px;width:38px;justify-self:center;display:flex;align-items:center;justify-content:center;border-radius:50%;font-family:'Archivo',sans-serif;font-size:15px;border:0;padding:0;margin:0;background:none;color:#17142B;cursor:pointer;-webkit-tap-highlight-color:transparent;";
    const off=(new Date(dp.y,dp.m,1).getDay()+6)%7,n=new Date(dp.y,dp.m+1,0).getDate();let h=head+'<span></span>'.repeat(off);
    for(let d=1;d<=n;d++){const dt=new Date(dp.y,dp.m,d),on=sameD(dt,dp.sel),fut=dt>t;
      h+='<button type="button" data-yb-day="'+d+'" aria-label="'+d+' '+MONL[dp.m]+' '+dp.y+'"'+(on?' aria-pressed="true"':'')+(fut?' disabled':'')+' style="'+base+(on?'background:#17142B;color:#fff;font-weight:800;':'')+(fut?'opacity:.3;cursor:default;':'')+'">'+d+'</button>'}
    grid.innerHTML=h}
  const lab=[...scr.querySelectorAll('span')].find(x=>!x.children.length&&/^[A-Z][a-z]+ \d{4}$/.test(x.textContent.trim()));
  if(lab){lab.textContent=MONL[dp.m]+' '+dp.y;const row=lab.parentElement;const a=row.firstElementChild,b=row.lastElementChild;
    const atEnd=dp.y>t.getFullYear()||(dp.y===t.getFullYear()&&dp.m>=t.getMonth()),atStart=(t.getFullYear()-dp.y)*12+t.getMonth()-dp.m>=24;
    [[a,-1,'Previous month',atStart],[b,1,'Next month',atEnd]].forEach(([el,v,l,dis])=>{if(!el||el===lab)return;el.setAttribute('role','button');el.setAttribute('tabindex','0');el.setAttribute('aria-label',l);el.dataset.ybMon=v;el.style.cssText+=';display:inline-flex;align-items:center;justify-content:center;width:44px;height:44px;margin:-11px;cursor:pointer;opacity:'+(dis?'.3':'1');if(dis)el.setAttribute('aria-disabled','true');else el.removeAttribute('aria-disabled')})}
  const Q={Today:t,Yesterday:addD(t,-1),'Last week':addD(t,-7)};
  [...scr.querySelectorAll('span')].filter(x=>Q[x.textContent.trim()]&&/border-radius:999px/.test(x.getAttribute('style')||'')).forEach(x=>{const k=x.textContent.trim(),on=sameD(Q[k],dp.sel);x.setAttribute('role','button');x.setAttribute('tabindex','0');x.dataset.ybQd=k;x.setAttribute('aria-pressed',on?'true':'false');x.style.cursor='pointer';x.style.background=on?'#17142B':'#fff';x.style.color=on?'#fff':'#17142B'});
  const ov=[...scr.querySelectorAll('div')].find(x=>/background:rgba\(23,20,43,\.32\)/.test(x.getAttribute('style')||''));if(ov)ov.dataset.ybClose='1';
}
function dateChips(scr){const d=seedDate();scr.querySelectorAll('a[href="SeedDate.dc.html"]').forEach(a=>{const tn=[...a.childNodes].find(x=>x.nodeType===3&&x.textContent.trim());if(tn)tn.textContent=whenLabel(d,true);a.setAttribute('aria-label','Date: '+whenLabel(d,true)+'. Change date')})}
function dpClose(save){if(save&&dp){seedWhen[seedSel]=dp.sel;const m=mine.find(x=>x.t===seedSel);if(m)m.when=whenLabel(dp.sel)}dp=null;if(hist.length&&hist[hist.length-1]==='SeedEdit')go(hist.pop(),false);else go('SeedEdit',false)}
function dpClick(e){if(cur!=='SeedDate')return false;const path=e.composedPath();const el=path.find(x=>x.dataset&&(x.dataset.ybDay||x.dataset.ybMon||x.dataset.ybQd||x.dataset.ybClose));
  const done=path.find(x=>x.localName==='a'&&(x.textContent||'').trim()==='Done');
  if(done){e.preventDefault();dpClose(true);return true}
  if(!el){const inSheet=path.some(x=>x.classList&&x.classList.contains('yb-rise'));if(inSheet){e.preventDefault();return true}return false}
  e.preventDefault();const t=todayD();
  if(el.dataset.ybClose){dpClose(false);return true}
  if(el.dataset.ybDay){if(el.disabled)return true;dp.sel=new Date(dp.y,dp.m,+el.dataset.ybDay)}
  else if(el.dataset.ybMon){if(el.getAttribute('aria-disabled')==='true')return true;const d=new Date(dp.y,dp.m+(+el.dataset.ybMon),1);dp.y=d.getFullYear();dp.m=d.getMonth()}
  else if(el.dataset.ybQd){const v={Today:t,Yesterday:addD(t,-1),'Last week':addD(t,-7)}[el.dataset.ybQd];dp.sel=v;dp.y=v.getFullYear();dp.m=v.getMonth()}
  render();return true}
'''
s=s.replace('function inject(){\n  const scr=sr.querySelector(\'.scr\');if(!scr)return;\n',HELP+'function inject(){\n  const scr=sr.querySelector(\'.scr\');if(!scr)return;\n  if(cur!==\'SeedDate\')dp=null;if(/^Seed(Edit|Date|Delete)$/.test(cur)&&seedSel)dateChips(scr);if(cur===\'SeedDate\')datePicker(scr);\n',1)
assert '/*yb-dp*/' in s
old="sr.addEventListener('click',e=>{\n  const path=e.composedPath();const a=path.find(x=>x.localName==='a'||x.localName==='button');if(!a)return;"
assert old in s
s=s.replace(old,"sr.addEventListener('click',e=>{\n  if(dpClick(e))return;\n  const path=e.composedPath();const a=path.find(x=>x.localName==='a'||x.localName==='button');if(!a)return;",1)
s=s.replace("function pick(p){person=p;","function pick(p){seedWhen={};dp=null;person=p;",1)
s=s.replace("sr.addEventListener('keydown',e=>{","sr.addEventListener('keydown',e=>{if(cur==='SeedDate'&&(e.key==='Enter'||e.key===' ')&&e.target.dataset&&(e.target.dataset.ybMon||e.target.dataset.ybQd)){e.preventDefault();e.target.click();return}",1)
open(p,'w').write(s); print('datepick: done')
