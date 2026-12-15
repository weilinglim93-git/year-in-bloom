"""junepass: her decisions (15 Dec, with the council + research): the Wheel is scored in December, plus one
gentle June invite (HomeJune). The every-3-months nudge is gone, and so is the always-there Check in on the
Wheel tab (mid-year changes go in words: a "Since then" line or a seed).
Idempotent (plain string swaps). Usage: python3 junepass.py <boards_dir>"""
import sys, os
D = sys.argv[1] if len(sys.argv) > 1 else 'stage/project'
SW = [
 ('Nudges', '>Check in on your Wheel of Life<', '>A mid-year Wheel check-in<'),
 ('Nudges', '>Every 3 months<', '>One invite, in June<'),
 ('HomeEmpty', '>Monthly for seeds. Every 3 months for your Wheel of Life.<', '>Monthly for seeds, and once in June for your Wheel of Life.<'),
 ('Wheel', '>No check-in yet. Score your petals any time to see your shape.<', '>No scores yet. Your petals get their scores in your December wrap, plus one optional check-in in June.<'),
 ('WheelEmpty', '>No check-in yet. Score your petals any time to see your shape.<', '>No scores yet. Your petals get their scores in your December wrap, plus one optional check-in in June.<'),
 # earlier wording from the same day
 ('Wheel', '>No check-in yet. You score your petals in December, or check in any time life changes.<', '>No scores yet. Your petals get their scores in your December wrap, plus one optional check-in in June.<'),
 ('WheelEmpty', '>No check-in yet. You score your petals in December, or check in any time life changes.<', '>No scores yet. Your petals get their scores in your December wrap, plus one optional check-in in June.<'),
 ('WheelIntro', '>Whenever life shifts, or every few months. What you do with it matters more than how often.<', '>Twice a year: in your December wrap, and once in June if you like. What you do with it matters more than how often.<'),
 # no always-there Check in on the Wheel tab
 ('Wheel', '<a href="WheelIntro.dc.html" class="yb-btn" style="display:block;text-align:center;background:#17142B;color:#fff;font-family:\'Archivo\',sans-serif;font-weight:700;font-size:18px;padding:18px;border-radius:999px;text-decoration:none;">Check in</a>\n', ''),
 ('WheelEmpty', '<a href="WheelIntro.dc.html" class="yb-btn" style="display:block;text-align:center;background:#17142B;color:#fff;font-family:\'Archivo\',sans-serif;font-weight:700;font-size:18px;padding:18px;border-radius:999px;text-decoration:none;">Check in</a>\n', ''),
]
for b, old, new in SW:
    p = os.path.join(D, b + '.dc.html')
    if not os.path.exists(p): continue
    t = open(p).read()
    if old in t: t = t.replace(old, new); open(p, 'w').write(t); print(b, 'updated')
    else: print(b, 'already done' if (new and new in t) or not new else 'NOT FOUND: ' + old[:40])
