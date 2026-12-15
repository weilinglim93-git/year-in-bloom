"""Designer polish round (15 Dec 4:40pm, her asks): lighter new-user homes, nudge asked once after the
first seed (no nudge cards on homes), ink year chip on every home, gear icon instead of the initial
avatar, "Wrap 2026 later." Idempotent (marker data-yb-polish)."""
import sys, os, re
D = sys.argv[1]
A = "font-family:'Archivo',sans-serif"
ARROW = lambda w, c='currentColor', sw='2.2': f'<svg viewBox="0 0 24 24" width="{w}" height="{w}" aria-hidden="true" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"></path></svg>'
GEAR = ('<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M12.22 2h-.44a2 2 0 0 0-2 2v.18a2 2 0 0 1-1 1.73l-.43.25a2 2 0 0 1-2 0l-.15-.08a2 2 0 0 0-2.73.73l-.22.38a2 2 0 0 0 .73 2.73l.15.1a2 2 0 0 1 1 1.72v.51a2 2 0 0 1-1 1.74l-.15.09a2 2 0 0 0-.73 2.73l.22.38a2 2 0 0 0 2.73.73l.15-.08a2 2 0 0 1 2 0l.43.25a2 2 0 0 1 1 1.73V20a2 2 0 0 0 2 2h.44a2 2 0 0 0 2-2v-.18a2 2 0 0 1 1-1.73l.43-.25a2 2 0 0 1 2 0l.15.08a2 2 0 0 0 2.73-.73l.22-.39a2 2 0 0 0-.73-2.73l-.15-.08a2 2 0 0 1-1-1.74v-.5a2 2 0 0 1 1-1.74l.15-.09a2 2 0 0 0 .73-2.73l-.22-.38a2 2 0 0 0-2.73-.73l-.15.08a2 2 0 0 1-2 0l-.43-.25a2 2 0 0 1-1-1.73V4a2 2 0 0 0-2-2z"></path>'
        '<circle cx="12" cy="12" r="3"></circle></svg>')
GEAR_A = ('<a href="Settings.dc.html" aria-label="Settings" data-yb-gear="1" style="width:36px;height:36px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:none;'
          'background:rgba(255,255,255,.85);color:#17142B;text-decoration:none;box-shadow:inset 0 0 0 1px rgba(23,20,43,.1)">' + GEAR + '</a>')
def drop_el(t, start):
    """remove the balanced <div> element that starts at index start"""
    i = start; depth = 0
    for m in re.finditer(r'<(/?)div\b', t[start:]):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            end = start + t[start + m.start():].index('>') + m.start() + 1
            return t[:start] + t[end:]
    raise ValueError('unbalanced')
NUDGE_ASK = ('<div data-yb="nudge" style="height:56px;box-sizing:border-box;display:flex;align-items:center;gap:4px;background:rgba(36,69,255,.07);border-radius:18px;padding:0 8px 0 20px">'
             f'<span style="flex:1;{A};font-weight:600;font-size:15px;color:#17142B;white-space:nowrap">Nudge me each month?</span>'
             f'<a href="#" data-yb="nudge-off" style="height:40px;display:flex;align-items:center;padding:0 12px;{A};font-weight:600;font-size:15px;color:#17142B;text-decoration:none">Not now</a>'
             f'<a href="Nudges.dc.html" data-yb="nudge-yes" style="height:36px;display:flex;align-items:center;padding:0 16px;border-radius:999px;background:#2445FF;color:#fff;{A};font-weight:700;font-size:15px;text-decoration:none">Yes</a></div>')
n = 0
for f in sorted(os.listdir(D)):
    if not f.endswith('.dc.html'): continue
    p = os.path.join(D, f); t = open(p).read(); o = t
    if 'data-yb-polish' in t: continue
    # gear instead of the initial avatar
    t = re.sub(r'<a href="Settings.dc.html" aria-label="Settings" style="width:36px;height:36px;border-radius:50%;[^"]*conic-gradient[^"]*">[^<]*</a>', GEAR_A, t)
    # ink year chip
    t = re.sub(r'(<span style="margin-left:auto;font-family:\'Archivo\',sans-serif;font-weight:700;font-size:13px;)background:#[0-9A-Fa-f]{6};(color:#fff;padding:5px 10px;border-radius:999px">20\d\d</span>)', r'\1background:#17142B;\2', t)
    # no nudge cards on homes (asked once after the first seed instead)
    while '<div data-yb="nudge"' in t:
        t = drop_el(t, t.index('<div data-yb="nudge"'))
    if f == 'JanHomeNew.dc.html':
        a = t.index('<a href="Petals.dc.html" class="yb-btn" data-yb-slot="nudge"'); z = t.index('</a>', a) + 4
        t = t[:a] + ('<a href="Petals.dc.html" class="yb-btn" data-yb-slot="nudge" aria-label="Start fresh, set up 2027. You can wrap 2026 later." style="height:64px;box-sizing:border-box;display:flex;align-items:center;gap:12px;background:#fff;border-radius:20px;padding:0 16px 0 20px;text-decoration:none;color:#17142B;box-shadow:inset 0 0 0 1px rgba(23,20,43,.06)">'
                     f'<span style="flex:1;display:flex;flex-direction:column;gap:2px"><span style="{A};font-weight:700;font-size:16px;line-height:1.2">Start fresh</span><span style="{A};font-size:14px;color:#4A4560">Wrap 2026 later.</span></span>'
                     + ARROW(20) + '</a>') + t[z:]
        t = t.replace('left:20px;right:20px;top:344px;display:flex;flex-direction:column;gap:16px', 'left:16px;right:16px;top:344px;display:flex;flex-direction:column;gap:8px', 1)
    if f == 'DecHomeNew.dc.html':
        t = t.replace('style="position:absolute;left:14px;right:14px;bottom:14px;height:62px;display:flex;align-items:center;justify-content:space-between;background:rgba(255,255,255,.92);border-radius:22px;padding:0 18px 0 18px;color:#17142B;text-decoration:none;font-family:\'Archivo\',sans-serif;font-weight:700;font-size:18px">Wrap my year',
                      'style="position:absolute;left:14px;right:14px;bottom:14px;height:62px;display:flex;align-items:center;justify-content:space-between;background:#17142B;border-radius:22px;padding:0 18px 0 20px;color:#fff;text-decoration:none;font-family:\'Archivo\',sans-serif;font-weight:700;font-size:17px">Wrap my year', 1)
        t = t.replace('<div style="position:absolute;left:20px;right:20px;top:344px;box-shadow:0 1px 0 rgba(23,20,43,.06);height:62px;display:flex;align-items:center;gap:4px;background:#fff;border-radius:22px;',
                      '<div style="position:absolute;left:16px;right:16px;top:344px;box-shadow:inset 0 0 0 1px rgba(23,20,43,.06);height:56px;display:flex;align-items:center;gap:4px;background:#fff;border-radius:20px;', 1)
    if f == 'HomeSaved.dc.html':
        # canvas example of the one-time ask, right after the first seed
        i = t.find('<div style="position:absolute;left:20px;right:20px;top:344px;display:flex;flex-direction:column;gap:10px">')
        if i >= 0:
            j = i + len('<div style="position:absolute;left:20px;right:20px;top:344px;display:flex;flex-direction:column;gap:10px">')
            t = t[:j] + NUDGE_ASK + t[j:]
    if t != o:
        t = t.replace('</style>', '/*data-yb-polish*/</style>', 1)
        open(p, 'w').write(t); n += 1; print(f, ': polished')
print('polishpass:', n)
