"""suggestpass: makes the petal picker's chips read as suggestions (her ask, 15 Dec).
Adds a short line under "Consider starting with these" and "A little more you"
on Petals, DecPetals and WheelAreas. Idempotent (marker data-yb-sugg).
Usage: python3 suggestpass.py <boards_dir>"""
import sys, os, re
D = sys.argv[1] if len(sys.argv) > 1 else 'stage/project'
LINE = ('<span data-yb-sugg="1" style="margin-top:-4px;font-family:\'Archivo\',sans-serif;font-size:14px;'
        'line-height:1.35;color:#5C5670">{}</span>')
ESS = 'Our suggestions. Tap any to take it off.'
OLD_ESS = 'Our suggestions, not rules. Tap any to take it off.'
MORE = 'More ideas. Tap to add, or add your own.'
for b in ['Petals', 'DecPetals', 'WheelAreas']:
    p = os.path.join(D, b + '.dc.html')
    if not os.path.exists(p): continue
    t = open(p).read()
    if OLD_ESS in t: t = t.replace(OLD_ESS, ESS); open(p, 'w').write(t); print(b, 'wording updated')
    if 'data-yb-sugg' in t: print(b, 'already done'); continue
    a = re.search(r'>Consider starting with these</span><button[^>]*>\{\{ renLabel \}\}</button></div>', t)
    m = '>A little more you</span></div>'
    assert a and t.count(m) == 1, b
    t = t[:a.end()] + LINE.format(ESS) + t[a.end():]
    t = t.replace(m, m + LINE.format(MORE))
    open(p, 'w').write(t); print(b, 'suggestions labelled')
