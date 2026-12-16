import sys, importlib.util as iu
sp = iu.spec_from_file_location('flowers', '/root/yibgen/flowers.py'); FL = iu.module_from_spec(sp); sp.loader.exec_module(FL)
SC = [8, 6, 9, 4, 7, 5, 8, 6]
LBL = ['Love', 'Family', 'Friends', 'Health', 'Work', 'Money', 'Growth', 'Fun']
def tile(style, scored):
    Lmax = 104
    lens = [Lmax * (.3 + .7 * s / 10) for s in SC] if scored else [Lmax] * 8
    ring = f'<circle cx="130" cy="130" r="{Lmax+6}" fill="none" stroke="#17142B" stroke-opacity=".28" stroke-width="2" stroke-linecap="round" stroke-dasharray="0.1 8"></circle>' if scored else ''
    return (f'<div class="tile"><svg viewBox="0 0 260 260" width="250" height="250">{ring}{FL.flower(style, 130, 130, lens, FL.COLS8, hw=26 if style!="lotus" else 26, coreR=17)}</svg>'
            f'<span>{"Scored, like your Wheel" if scored else "Even, a full ten"}</span></div>')
cards = ''.join(f'<div class="card"><div class="n">{i+1}. {FL.STYLES[k][0]}</div><div class="l">{FL.STYLES[k][1]}</div><div class="row">{tile(k, False)}{tile(k, True)}</div></div>'
                for i, k in enumerate(FL.STYLES))
html = f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&family=Instrument+Serif:ital@0;1&display=swap">
<style>body{{margin:0;background:#FAF7F0;font-family:Archivo,sans-serif;color:#17142B;width:1800px}}
.wrap{{padding:56px}}h1{{font-stretch:125%;font-weight:900;font-size:44px;letter-spacing:-.02em;margin:0 0 6px}}.sub{{font-family:'Instrument Serif',serif;font-size:26px;margin:0 0 30px}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}}.card{{background:#fff;border-radius:28px;padding:24px 24px 18px}}
.n{{font-stretch:125%;font-weight:900;font-size:26px}}.l{{font-size:17px;color:#4A4560;margin:4px 0 14px;min-height:22px}}
.row{{display:flex;gap:12px}}.tile{{flex:1;border-radius:22px;display:flex;flex-direction:column;align-items:center;padding:8px 0 12px;
background:radial-gradient(60% 60% at 20% 10%,#E9F7B0 0%,rgba(233,247,176,0) 70%),radial-gradient(60% 60% at 90% 90%,#FFD3E8 0%,rgba(255,211,232,0) 70%),#FBFAF4}}
.tile svg{{width:220px;height:220px}}.tile span{{font-size:14px;font-weight:700;color:#4A4560}}
.note{{background:#17142B;color:#fff;border-radius:28px;padding:28px;display:flex;flex-direction:column;gap:10px;font-size:18px;line-height:1.45}}.note b{{font-stretch:125%;font-size:24px}}</style></head>
<body><div class="wrap"><h1>Pick your flower</h1><p class="sub">Every option has even petals, so the length of each petal still shows its score.</p>
<div class="grid">{cards}<div class="note"><b>How it could work</b><span>After you pick your petals, you choose your flower. You can change it any time in Settings, under Appearance.</span><span>Your Wheel, your recap and your garden all use the flower you chose.</span><span>Petals: Love, Family, Friends, Health, Work, Money, Growth, Fun.</span></div></div></div></body></html>'''
open('/tmp/pickflower.html', 'w').write(html)
