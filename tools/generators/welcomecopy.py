#!/usr/bin/env python3
"""Welcome copy, her pick 15 Dec (UX copywriter + my blend). Idempotent."""
import sys
P = sys.argv[1].rstrip('/') + '/'
B = '<b style="font-weight:800">'
FOOT = 'Free, and all yours. Your year lives on this phone.'  # her pick, 15 Dec 6:38pm
R = [(B + 'Plant</b> the highs, the lows, the in‑betweens', B + 'Plant</b> a moment in a few words'),
     (B + 'Explore</b> your Wheel of Life', B + 'Notice</b> what feels full, and what needs care'),
     (B + 'Wrap</b> your year every December', B + 'Wrap</b> it into a recap each December'),
     (B + 'Wrap</b> up 2026 first, or start fresh', B + 'Wrap</b> 2026 first, or start fresh'),
     ('Free. No sign-up. Stays on your phone.', FOOT),
     ('Free, with no account. Everything is saved on your phone.', FOOT)]
for n in ['WelcomeB', 'DecWelcome', 'JanWelcome']:
    f = P + n + '.dc.html'; t = open(f, encoding='utf-8').read()
    for a, b in R: t = t.replace(a, b)
    assert 'Plant</b> a moment' in t and 'Notice</b>' in t, n
    open(f, 'w', encoding='utf-8').write(t)
print('welcomecopy ok')
