# Her ask (16 Dec 3:37pm): hope ideas should be more specific, and a tap shows more ideas, one at a time.
# PlantHopes: a bank of ~8 specific ideas per petal; 2 show first, "Another idea" adds one more (pops in),
# keeping at most 3 on screen (the oldest steps aside). Idempotent (marker /*yb-ideas*/).
import sys, os, json
d=sys.argv[1]; p=os.path.join(d,'PlantHopes.dc.html'); s=open(p).read()
if '/*yb-ideas*/' in s: print('hopeideas: already'); sys.exit()
BANK={
 'love':["Date night once a month","Phones away after 10pm","A weekend away, just us","A card for no reason","Cook their favourite dish","A Sunday walk together","Finally take the trip we planned","Say thank you for small things"],
 'family':["Monthly dinner with Ah Ma","Call home every Sunday","Record Ah Gong's stories","Learn one family recipe","Teach Mum one new app","See Grandma every fortnight","A short family trip","Breakfast with Dad on Saturdays"],
 'friends':["Host one supper a month","Weekly kopi with my best friend","Visit a friend who moved overseas","Remember every birthday","Reply within a day","Check in on a quiet friend","One trip with the gang","Make one new friend at a class"],
 'health':["Swim twice a week","In bed by midnight on weeknights","8,000 steps most days","Run a 10k, slowly","Book a full health check","Stretch 10 minutes before bed","Cook at home three nights a week","Two litres of water a day"],
 'work':["Leave on time on Fridays","Finish the course I started","Ask for the raise I deserve","Find a mentor","Take all my leave","No work chats after 9pm","Learn one skill that pays off","Build one thing I'm proud of"],
 'money':["Save S$300 every month","Six months of emergency savings","Track my spending for a month","Cancel subscriptions I don't use","Start investing, even a little","Pay my card in full each month","One no-spend weekend a month","Save up for one big trip"],
 'growth':["Read one book a month","Say no without guilt","Try therapy or a coach","Learn to drive","10 minutes of a new language daily","One solo trip","A day offline each month","Three lines before bed"],
 'fun':["Try a pottery class","A concert I'd usually skip","Monthly beach day at East Coast","Learn one song on guitar","Join a weekend sports group","Plan one staycation","Finish a 1,000-piece puzzle","A new hobby each season"],
 'makan':["Cook one new dish a month","Find the best chicken rice","Learn Ah Ma's laksa","Bake bread from scratch","Try every stall at one hawker centre","Pack lunch twice a week","Host a potluck","More greens at lunch"],
 'home':["Clear one cupboard a month","Plants on the window ledge","Fix the thing I keep ignoring","Make one corner I love","Sunday dinner at home"],
 'rest':["One lazy Sunday a month","A holiday with no laptop","Screens off an hour before bed","Sleep in once a week, no guilt","Nap when I need it"],
 'travel':["One new country","A long weekend in Malaysia","Take the trip I keep postponing","Travel solo once","A new corner of Singapore each month"],
 'pets':["Long walks on weekends","Teach one new trick","Vet check-up on time","Volunteer at a shelter"],
 'faith':["Ten quiet minutes each morning","Weekly service, even online","Join a small group","One retreat day"],
 'creativity':["Fill one sketchbook","Make something every week","Share one thing I made","A class in something new"],
 'hobby':["Fill one sketchbook","Make something every week","Share one thing I made","A class in something new"],
 'move':["Yoga twice a week","Cycle a park connector","A new class each month","Stretch every morning"],
 'community':["Volunteer once a month","Know my neighbours' names","Give blood twice","Join one community event"],
 'side':["Work on it one evening a week","Launch the first version","Get the first paying customer","Show it to ten people"],
}
GEN=["Ten minutes for it each week","One small habit to start","Something new to try","One thing to stop doing"]
a="const GEN=['More time for it','One small habit','Something new to try'];"
assert s.count(a)==1
s=s.replace(a,"/*yb-ideas*/const GEN="+json.dumps(GEN,ensure_ascii=False)+";const BANK="+json.dumps(BANK,ensure_ascii=False)+";")
start=s.index(' sug:(()=>{let r=1,x=0;'); end=s.index('})),',start)+4
s=s[:start]+(" sug:(()=>{const L=BANK[cur.k]||GEN;const t=((this.state||{}).it||{})[cur.k]||0;const n=Math.min(2+t,3),st=Math.max(0,2+t-3);const o=[];for(let q=0;q<Math.min(n,L.length);q++)o.push([L[(st+q)%L.length],t>0&&q===n-1?'1':'0']);return o})().map(([t,nw])=>({t:t,nw:nw,pick:()=>set(t),bg:H[cur.k]===t?cur.c+'33':'#F6F4FA'})),"
 " moreIdea:()=>{const it=Object.assign({},(this.state||{}).it||{});it[cur.k]=(it[cur.k]||0)+1;this.setState({it:it});},")+s[end:]
# template: mark the newest chip, and add the "Another idea" button after the chips
a='<sc-for list="{{ sug }}" as="g" hint-placeholder-count="3"><button type="button" onClick="{{ g.pick }}" style="all:unset;flex:none;'
assert s.count(a)==1
s=s.replace(a,'<sc-for list="{{ sug }}" as="g" hint-placeholder-count="3"><button type="button" data-yb-new="{{ g.nw }}" onClick="{{ g.pick }}" style="all:unset;flex:none;')
i=s.index('data-yb-new='); j=s.index('</sc-for>',i)+len('</sc-for>')
s=s[:j]+('<button type="button" data-yb-moreidea="1" onClick="{{ moreIdea }}" style="all:unset;flex:none;cursor:pointer;border-radius:999px;padding:5px 4px;'
 "font-family:'Archivo',sans-serif;font-size:14px;font-weight:700;color:#2445FF\">Another idea</button>")+s[j:]
# copy: one line that says what the chips are
s=s.replace('Need an idea? Tap one to start, then make it yours.','Need an idea? Tap one to start, then make it yours.')
open(p,'w').write(s); print('hopeideas: done')
