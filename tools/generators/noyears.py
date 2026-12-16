#!/usr/bin/env python3
"""Her rule (15 Dec): no year numbers inside copy (not "Wrap 2027"). Swaps years in sentences, headers,
buttons, placeholders and screen-reader labels for words (your year, last year, the year ahead).
Kept on purpose as labels: the year chip on Home/Seeds/Recap headers, the Past years list, dates on seeds,
Backup/Privacy lists, and the keepsake recap card ("My 2026", the big "2026," opener).
Run after musicpass/gardenwalk, before readpass. Idempotent (plain replacements)."""
import sys
P=sys.argv[1].rstrip('/')+'/'
WRAP={'Wrap 2026 · 1 of 4':'Your wrap · 1 of 4','Wrap 2026 · 2 of 4':'Your wrap · 2 of 4','Wrap 2026 · 3 of 4':'Your wrap · 3 of 4',
      'Wrap 2027 · 3 of 4':'Your wrap · 3 of 4','Wrap 2026 · 4 of 4':'Your wrap · 4 of 4'}
R={
 'DecAhead':{'One word<br>for 2027':'One word for<br>the year ahead','Plant 2027 · 2 of 2':'Plant next year · 2 of 2',
   'It opens your 2027 recap.':'It opens at your next wrap.','2026 was a sprint.':'This year was a sprint.'},
 'DecHome':{'Ready to wrap<br>2026?':'Ready to wrap<br>your year?'},
 'DecHomeNew':{'Ready to wrap<br>2026?':'Ready to wrap<br>your year?','Or wrap 2026 from what you remember.':'Or wrap this year from what you remember.'},
 'DecMoments':WRAP,'DecMomentsNew':dict(WRAP,**{'A moment from 2026':'A moment from your year'}),'DecPetals':WRAP,
 'DecPrompts':dict(WRAP,**{'If 2026 were a book, its title would be…':'If your year were a book, its title would be…'}),
 'DecWelcome':{'Wrap</b> 2026 now':'Wrap</b> this year now'},
 'DecWheelHopes':WRAP,'DecWords':dict(WRAP,**{'>2026 felt…<':'>Your year felt…<'}),
 'HomeC':{'My 2026 hopes':'My hopes'},'HomeCue':{'My 2026 hopes':'My hopes'},'HomeJune':{'My 2026 hopes':'My hopes'},
 'HomeE':{'Your 2026 garden':'Your garden'},
 'JanHome':{'Hello,<br>2027.':'Hello,<br>new year.','You can wrap 2026 any time':'You can wrap last year any time','>End of 2026<':'>End of last year<'},
 'JanHomeNew':{'Hello,<br>2027.':'Hello,<br>new year.','Start fresh, set up 2027. You can wrap 2026 later.':'Start fresh, set up this year. You can wrap last year later.',
   'Wrap last year, 2026, from memory':'Wrap last year from memory','Wrap 2026 later.':'Wrap last year later.','Look back on 2026 first.':'Look back on last year first.'},
 'JanWelcome':{'Wrap</b> 2026 first':'Wrap</b> last year first'},
 'LetterSeal':{'Your hopes for 2027, kept safe.':'Your hopes for the year ahead, kept safe.','till your 2027 wrap.':'till your next wrap.'},
 'MyHopes':{'>My {{ yr }} hopes<':'>My hopes<','Sealed till your {{ yr }} wrap.':'Sealed till your next wrap.',
   "'In '+(G?(G.year||2027):2027)+', I hope…'":"'This year, I hope…'",'2026 was a sprint.':'Last year was a sprint.'},
 'NewYearHome':{'My 2027 hopes':'My hopes','Your first 2027 seed goes here':'Your first seed of the year goes here',
   'Your 2026 seeds are safe in Recap.':'Last year’s seeds are safe in Recap.'},
 'PastYears':{'Planted for 2027: ':'Planted for this year: '},
 'PlantHopes':{'Plant 2027 · 1 of 2':'Plant next year · 1 of 2','In 2027, I hope…':'In the year ahead, I hope…',
   "'In 2026':'Last check-in'":"'This year':'Last check-in'",'aria-label="Your 2027 flower"':'aria-label="Your flower for the year ahead"'},
 'PlantIntro':{'Now, plant <span style="font-style:italic">2027.</span>':'Now, plant <span style="font-style:italic">the year ahead.</span>','>2026, wrapped<':'>Your year, wrapped<',
   'aria-label="Your 2027 flower"':'aria-label="Your flower for the year ahead"'},
 'Questions':{'2026 was mostly about':'My year was mostly about','Your 2026 year type':'Your year type'},
 'YearTypeReveal':{'Your 2026 year type':'Your year type'},
 'RecapA':{"'Your card is next. Then plant a few hopes for '+(G.year||2027)+'.'":"'Your card is next. Then plant a few hopes for the year ahead.'",
   "' more in My '+((G?(G.year||2027):2027)-1)+'.'":"' more in Seeds.'","'All of them are in My '+((G?(G.year||2027):2027)-1)+'.'":"'All of them are in Seeds.'",
   '>Now, plant 2027<':'>Plant my hopes<','>2026 felt…<':'>My year felt…<'},
 'RecapDone':{'Your 2026,<br>in bloom.':'Your year,<br>in bloom.','>My 2027 hopes<':'>My hopes<','>Open my 2026<':'>Open my recap<'},
 'RecapTab':{'Your 2026<br>recap':'This year’s<br>recap','>My 2026 hopes<':'>My hopes<','>My 2026 so far<':'>My year so far<','>2025, wrapped<':'>Last year, wrapped<'},
 'WheelReflect':dict(WRAP,**{'when you plant 2027.':'when you plant hopes for the year ahead.','with your hopes for 2027.':'with your hopes for the year ahead.'}),
}
miss=[]
for b,m in R.items():
  f=P+b+'.dc.html'
  try: s=open(f).read()
  except FileNotFoundError: continue
  for a,z in m.items():
    if a in s: s=s.replace(a,z)
    elif z not in s and a not in WRAP: miss.append((b,a))
  open(f,'w').write(s)
print('noyears ok' if not miss else 'noyears: not found '+repr(miss))
