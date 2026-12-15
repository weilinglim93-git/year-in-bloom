"""Adds a way back on the end-of-wrap screens (recap slides, your card, share, Plant 2027).
Idempotent: boards already patched carry data-yb-back. Usage: python3 backpass.py <boards_dir>"""
import sys, os
D = sys.argv[1] if len(sys.argv) > 1 else 'stage/project'
SVG = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 6l-6 6 6 6"></path></svg>'
def circ(size, bg):
    return f'width:{size}px;height:{size}px;border-radius:50%;background:{bg};display:flex;align-items:center;justify-content:center;color:#17142B;text-decoration:none'
def patch(name, pairs):
    p = os.path.join(D, name + '.dc.html'); s = open(p).read()
    if 'data-yb-back' in s: return print(name, 'already done')
    for a, b in pairs:
        assert s.count(a) == 1, (name, a[:60], s.count(a)); s = s.replace(a, b)
    open(p, 'w').write(s); print(name, 'patched')

later = '''m</div><a href="RecapDone.dc.html" style="font-family:'Archivo',sans-serif;font-weight:600;font-size:16px;color:#17142B;text-decoration:none">Later</a>'''
patch('PlantIntro', [
    ('''top:28px;display:flex;justify-content:space-between;align-items:center"><div role="img" aria-label="Year in Bloom"''',
     f'''top:28px;display:flex;justify-content:space-between;align-items:center"><div data-yb-back="1" style="display:flex;align-items:center;gap:12px"><a href="RecapShare.dc.html" aria-label="Back" style="{circ(40,'rgba(255,255,255,.85)')}">{SVG}</a><div role="img" aria-label="Year in Bloom"'''),
    (later, later.replace('m</div><a', 'm</div></div><a', 1)),
])
title = '''<span style="font-family:'Archivo',sans-serif;font-weight:800;font-size:18px">Share your card</span>'''
patch('RecapShare', [
    (title, f'''<span data-yb-back="1" style="display:flex;align-items:center;gap:10px"><a href="RecapA.dc.html" aria-label="Back" style="{circ(36,'#F1EEF6')}">{SVG}</a>{title}</span>'''),
])
bars = '<div style="position:absolute;left:16px;right:16px;top:14px;display:flex;gap:5px;z-index:2">'
backs = (f'''<sc-if value="{{{{ first }}}}" hint-placeholder-val="{{{{ false }}}}"><a href="DecPrompts.dc.html" aria-label="Back" data-yb-back="1" style="position:absolute;left:12px;top:0;z-index:4;{circ(32,'rgba(255,255,255,.8)')}">{SVG}</a></sc-if>'''
         f'''<sc-if value="{{{{ notFirst }}}}" hint-placeholder-val="{{{{ true }}}}"><button type="button" aria-label="Previous slide" onClick="{{{{ back }}}}" style="all:unset;cursor:pointer;position:absolute;left:12px;top:0;z-index:4;{circ(32,'rgba(255,255,255,.8)')}">{SVG}</button></sc-if>''')
patch('RecapA', [
    ('const i=Math.min(st.i||0,N-1);', 'const i=Math.min(st.i??((G&&G.recapEnd)?N-1:0),N-1);'),
    (bars, backs + bars.replace('left:16px;right:16px', 'left:56px;right:16px')),
    ('<div style="position:absolute;left:20px;right:20px;top:34px;display:flex;flex-direction:column;gap:14px">', '<div style="position:absolute;left:20px;right:20px;top:48px;display:flex;flex-direction:column;gap:14px">'),
    ('restart:()=>this.setState({i:0})', 'restart:()=>this.setState({i:0}),first:i===0,notFirst:i>0'),
])
