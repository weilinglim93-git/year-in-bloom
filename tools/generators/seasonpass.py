#!/usr/bin/env python3
"""Appearance (her yes, 15 Dec 7:50pm): no Season switch for users (the app follows the date), 'Colour theme' -> 'Colours',
and no 'Follow the time of year' (so colours don't read as seasons). Idempotent."""
import sys, re
P = sys.argv[1].rstrip('/') + '/'
f = P + 'Appearance.dc.html'
s = open(f, encoding='utf-8').read()
i = s.find('<div style="font-family:\'Archivo\',sans-serif;font-weight:700;font-size:17px;padding-top:4px">Season</div>')
if i > 0:
    j = s.find('Pick another to visit any season.</div>', i)
    s = s[:i] + s[j + len('Pick another to visit any season.</div>'):]
s = s.replace('padding-top:4px">Colour theme</div>', 'padding-top:4px">Colours</div>')
k = s.find('>Follow the time of year<')
if k > 0:
    a = s.rfind('<div style="position:relative"><div role="switch"', 0, k)
    b = s.find('<div style="position:relative"><div role="switch"', k)
    s = s[:a] + s[b:]
open(f, 'w', encoding='utf-8').write(s)
print('season ok')
