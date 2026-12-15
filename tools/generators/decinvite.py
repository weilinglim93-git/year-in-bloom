"""December invites, not orders (test round 3: Daniel, Mr Tan). Boards DecHome, DecHomeNew.
"Time to wrap 2026." -> "Ready to wrap 2026?" + "About 10 minutes. Stop any time." + a
"Remind me on 26 Dec" link (data-yb="remind"; the prototype swaps the date and confirms).
Idempotent (data-yb="remind")."""
import sys, os
D = sys.argv[1]
A = "font-family:'Archivo',sans-serif"
OLD_T = 'font-size:26px;line-height:1.02;font-weight:900">Time to wrap<br>2026.</h1>'
NEW_T = 'font-size:24px;line-height:1.04;font-weight:900;white-space:nowrap">Ready to wrap<br>2026?</h1>'
OLD_S = '<div style="font-family:\'Archivo\',sans-serif;font-weight:500;font-size:15px;line-height:1.3;width:320px;white-space:nowrap">Your words, your seeds, one recap.</div>'
NEW_S = ('<div data-yb="decsub" style="font-family:\'Archivo\',sans-serif;font-weight:500;font-size:15px;line-height:1.3;width:320px;white-space:nowrap">About 10 minutes. Stop any time.</div>'
         f'<a href="#" data-yb="remind" style="align-self:flex-start;margin-top:2px;{A};font-weight:700;font-size:15px;line-height:1.3;color:#2445FF;text-decoration:none;white-space:nowrap;padding:2px 0">Remind me on 26 Dec</a>')
for B in ('DecHome', 'DecHomeNew'):
    p = os.path.join(D, B + '.dc.html'); t = open(p).read()
    if 'data-yb="remind"' in t:
        print(B, 'already'); continue
    assert OLD_T in t and OLD_S in t, B
    t = t.replace(OLD_T, NEW_T).replace(OLD_S, NEW_S)
    open(p, 'w').write(t); print(B, ': invite')
