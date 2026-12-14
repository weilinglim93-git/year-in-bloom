import json,sys
D=sys.argv[1]; c=json.load(open(D+'/canvas.json')); b=c['boards']
def maxx(y): return max(v['x']+v.get('w',390) for v in b.values() if isinstance(v,dict) and v.get('y')==y)
ADD=[(5000,'WheelIntro','Wheel of Life: what it is (before the first score)'),(5000,'WheelCheckIn','Wheel of Life: check in any time (1 to 10)'),(5000,'WheelReflect','Wheel of Life: your shape, lift a petal'),
     (6250,'DecPetals','December, pick your petals (newcomer)'),(7500,'MyHopes','My 2027 hopes'),(8750,'Nudges','Settings, nudge me')]
for y,n,t in ADD:
    k=n+'.dc.html'
    if k in b: b[k]['title']=t; continue
    b[k]={'h':844,'w':390,'is_interactive':True,'x':maxx(y)+80,'y':y,'title':t}
    if 'order' in c and isinstance(c['order'],list) and k not in c['order']: c['order'].append(k)
for k,t in [('Backup.dc.html','Settings, download my year'),('DecWheel.dc.html','December, your Wheel of Life (1 to 10)'),('DecWheelNew.dc.html','December, your Wheel of Life (newcomer)'),('Wheel.dc.html','Wheel of Life, after a check-in'),('WheelEmpty.dc.html','Wheel of Life, before the first check-in'),('RecapA.dc.html','Recap: play it, then your card'),('DecPrompts.dc.html','December, prompts (proud, hard bits, who)')]:
    if k in b: b[k]['title']=t
json.dump(c,open(D+'/canvas.json','w'),ensure_ascii=False,separators=(',',':'))
print({n:b[n+'.dc.html']['x'] for _,n,_ in ADD})
print(type(c.get('order')), str(c.get('order'))[:200])
