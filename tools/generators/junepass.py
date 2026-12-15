"""junepass: her decision (15 Dec, with the council): the Wheel is scored in December, plus one gentle
June invite. Check in stays in the Wheel tab for when life changes; the every-3-months nudge is gone.
Idempotent (plain string swaps). Usage: python3 junepass.py <boards_dir>"""
import sys, os
D = sys.argv[1] if len(sys.argv) > 1 else 'stage/project'
SW = [
 ('Nudges', '>Check in on your Wheel of Life<', '>A mid-year Wheel check-in<'),
 ('Nudges', '>Every 3 months<', '>One invite, in June<'),
 ('HomeEmpty', '>Monthly for seeds. Every 3 months for your Wheel of Life.<', '>Monthly for seeds, and once in June for your Wheel of Life.<'),
 ('Wheel', '>No check-in yet. Score your petals any time to see your shape.<', '>No check-in yet. You score your petals in December, or check in any time life changes.<'),
 ('WheelEmpty', '>No check-in yet. Score your petals any time to see your shape.<', '>No check-in yet. You score your petals in December, or check in any time life changes.<'),
]
for b, old, new in SW:
    p = os.path.join(D, b + '.dc.html')
    if not os.path.exists(p): continue
    t = open(p).read()
    if old in t: t = t.replace(old, new); open(p, 'w').write(t); print(b, 'updated')
    else: print(b, 'already done' if new in t else 'NOT FOUND: ' + old[:40])
