"""junehome: board HomeJune = Home (Feb to Nov) in June, with the one gentle mid-year Wheel invite
(her decision, 15 Dec). Built from HomeC; adds it to canvas.json after HomeSaved. Idempotent.
Usage: python3 junehome.py <boards_dir>"""
import sys, os, json
D = sys.argv[1] if len(sys.argv) > 1 else 'stage/project'
A = "font-family:'Archivo',sans-serif"
t = open(os.path.join(D, 'HomeC.dc.html')).read()
FL = ''.join(f'<path d="M20 20C23 14 23 8 20 3C17 8 17 14 20 20Z" fill="#2445FF" transform="rotate({r} 20 20)"></path>' for r in range(0, 360, 60))
CARD = ('<div data-yb="june" style="background:#fff;border-radius:18px;padding:12px 14px;display:flex;align-items:center;gap:12px">'
        f'<svg viewBox="0 0 40 40" width="36" height="36" aria-hidden="true" style="flex:none">{FL}<circle cx="20" cy="20" r="3.6" fill="#FF4FB0"></circle></svg>'
        '<span style="flex:1;display:flex;flex-direction:column;gap:2px">'
        f'<span style="{A};font-weight:800;font-size:16px">Halfway there</span>'
        f'<span style="{A};font-size:14px;line-height:1.35;color:#4A4560">How does each part of life feel right now? A quick snapshot, no right answers.</span></span>'
        '<span style="flex:none;display:flex;flex-direction:column;align-items:center;gap:4px">'
        f'<a href="WheelIntro.dc.html" style="background:#2445FF;color:#fff;border-radius:999px;padding:9px 14px;{A};font-weight:700;font-size:15px;text-decoration:none">Check in</a>'
        f'<a href="HomeC.dc.html" style="{A};font-weight:600;font-size:14px;color:#2445FF;text-decoration:none;padding:2px 6px">Not now</a></span></div>')
anchor = '<div style="position:absolute;left:20px;right:20px;top:344px;display:flex;flex-direction:column;gap:10px">'
assert t.count(anchor) == 1
t = t.replace(anchor, anchor + CARD)
for a, b in [('· Oct<', '· Jun<'), ('· Sep<', '· May<'), ('· Aug<', '· Apr<'), ('· Jul<', '· Mar<')]:
    t = t.replace(a, b)  # seeds dated before June
t = t.replace('<title>Home, Feb to Nov</title>', '<title>Home, June: mid-year invite</title>')
open(os.path.join(D, 'HomeJune.dc.html'), 'w').write(t); print('HomeJune written')
cj = os.path.join(D, 'canvas.json'); c = json.load(open(cj))
if 'HomeJune.dc.html' not in c['boards']:
    hc = c['boards']['HomeC.dc.html']; nb = dict(hc); nb['title'] = 'Home, June: mid-year invite'
    nb['x'] = max(v['x'] for v in c['boards'].values() if v.get('y') == hc['y']) + 470
    c['boards']['HomeJune.dc.html'] = nb
    o = c['order']; o.insert(o.index('HomeSaved.dc.html') + 1 if 'HomeSaved.dc.html' in o else len(o), 'HomeJune.dc.html')
    json.dump(c, open(cj, 'w'), separators=(',', ':'), ensure_ascii=False); print('canvas.json: added HomeJune at x', nb['x'])
# the check-in now opens only from the June invite (and the December wrap)
c = json.load(open(cj))
if c['boards']['WheelCheckIn.dc.html'].get('title') != 'Wheel of Life: June check-in (1 to 10)':
    c['boards']['WheelCheckIn.dc.html']['title'] = 'Wheel of Life: June check-in (1 to 10)'
    json.dump(c, open(cj, 'w'), separators=(',', ':'), ensure_ascii=False); print('canvas.json: WheelCheckIn retitled')
