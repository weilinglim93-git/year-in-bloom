"""suggestpass: makes suggestion chips read as suggestions (her ask, 15 Dec):
the petal picker, and the hope ideas on PlantHopes (marker data-yb-hsugg).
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

# PlantHopes: the hope ideas under "In 2027, I hope..." get a label and a dashed "+ idea" look
p = os.path.join(D, 'PlantHopes.dc.html')
if os.path.exists(p):
    t = open(p).read()
    if 'data-yb-hsugg' in t: print('PlantHopes already done')
    else:
        old = ('<div style="display:flex;gap:6px;flex-wrap:wrap"><sc-for list="{{ sug }}" as="g" hint-placeholder-count="3">'
               '<button type="button" onClick="{{ g.pick }}" style="all:unset;flex:none;cursor:pointer;border-radius:999px;padding:6px 12px;'
               'background:{{ g.bg }};font-family:\'Archivo\',sans-serif;font-size:14px;font-weight:600;color:#17142B">{{ g.t }}</button>')
        new = ('<div data-yb-hsugg="1" style="display:flex;flex-direction:column;gap:6px;margin-top:-2px">'
               '<span style="font-family:\'Archivo\',sans-serif;font-size:13px;font-weight:600;color:#5C5670">Need an idea? Tap one to start, then make it yours.</span>'
               '<div class="yb-noscroll" style="display:flex;gap:6px;flex-wrap:nowrap;overflow-x:auto;margin:0 -16px;padding:0 16px 2px;scrollbar-width:none"><sc-for list="{{ sug }}" as="g" hint-placeholder-count="3">'
               '<button type="button" onClick="{{ g.pick }}" style="all:unset;flex:none;cursor:pointer;border-radius:999px;padding:5px 11px;'
               'border:1.5px dashed rgba(23,20,43,.28);background:{{ g.bg }};font-family:\'Archivo\',sans-serif;font-size:14px;font-weight:500;color:#3C3752">'
               '<span aria-hidden="true" style="color:#2445FF;font-weight:700;margin-right:4px">+</span>{{ g.t }}</button>')
        assert t.count(old) == 1, 'PlantHopes chips not found'
        i = t.index(old); j = t.index('</sc-for></div>', i) + len('</sc-for></div>')
        t = t[:i] + new + t[i + len(old):j] + '</div>' + t[j:]
        open(p, 'w').write(t); print('PlantHopes hope ideas labelled')
