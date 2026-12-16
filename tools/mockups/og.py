import sys; sys.path.insert(0, '/root/yibgen/mock'); from kit import *
LOGO = b64('/mnt/project-files/yib-brand/Final logo/More versions/2 Logo with name/Logo with name, side by side, transparent, dark text.png')
seeds = ''.join(seed(1560 + x, GROUND - 2 + dy, r, c) for x, dy, r, c in [(10, 2, -20, COB), (40, -1, 30, PINK), (380, 3, -30, YEL)])
gard = (f'<svg viewBox="1530 150 450 330" width="600" height="440" style="position:absolute;right:30px;bottom:40px;overflow:visible">{DEFS}'
        f'<path d="M1500 {GROUND+4} C1650 {GROUND-10} 1800 {GROUND+2} 2000 {GROUND-6} V{GROUND+60} H1500Z" fill="url(#gwGr)"></path>'
        + ground().split('</defs>')[0] + '</defs>' + S4 + seeds + '</svg>')
glow = ''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:50%;background:{c};opacity:{o};filter:blur({b}px)"></div>'
               for x, y, s, c, o, b in ((820, -160, 520, YEL, .45, 70), (-120, 420, 360, '#FFD6EC', .55, 60), (1040, 360, 260, SKY, .25, 50), (520, -80, 200, LIL, .22, 40)))
html = f'''<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>body{{margin:0}}</style></head><body>
<div style="position:relative;width:1200px;height:630px;overflow:hidden;background:{PAPER}">{glow}{gard}<div style="position:absolute;left:500px;top:480px;width:200px;height:150px;background:linear-gradient(90deg,{PAPER},rgba(250,247,240,0))"></div>
<img src="{LOGO}" style="position:absolute;left:72px;top:72px;height:84px">
<div style="position:absolute;left:72px;top:200px;width:560px;{DISP};font-weight:900;font-size:50px;line-height:1.02;color:{INK}">By December, most of the year is a blur.</div>
<div style="position:absolute;left:72px;top:400px;width:520px;{SERIF};font-size:32px;line-height:1.18;color:{INK}">Plant each moment as a seed, and watch every part of your life grow.</div>
</div></body></html>'''
render(html, sys.argv[1], 1200, 630, 1)
