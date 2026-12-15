#!/usr/bin/env python3
"""RecapA Wheel slide: drop 'What you noticed' (her ask 15 Dec 6:54pm) and make the dotted line legend a visual key. Idempotent."""
import sys,re
P=sys.argv[1].rstrip('/')+'/'
f=P+'RecapA.dc.html'; s=open(f,encoding='utf-8').read()
s=re.sub(r'<sc-if value="\{\{ hasNotice \}\}"[^>]*>.*?</sc-if>','',s,count=1,flags=re.S)
old="Dotted line: last year’s shape</div>"
new='<span style="display:inline-block;width:22px;border-top:2px dashed #17142B;vertical-align:middle;margin-right:8px"></span>Last year’s shape</div>'
s=s.replace(old,new)
open(f,'w',encoding='utf-8').write(s)
print('notice ok', 'What you noticed' in s)
