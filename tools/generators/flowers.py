"""Even-petal Wheel flowers (her pick, 16 Dec 9:45pm: the 8-petal flower on "Your year starts here" over the pinwheel).
petal(style, L, hw): one petal pointing up from (0,0). flower(...): radial, even angles; length can carry a score."""
STYLES = {
 'star':  ('Petal star', 'The flower you liked. Long pointed petals that overlap softly.'),
 'cosmos':('Cosmos', 'Round tips with small gaps. Calm and easy to read.'),
 'sakura':('Sakura', 'A little notch at each tip, like cherry blossom.'),
 'frangi':('Frangipani', 'Soft round petals that turn slightly, a gentle pinwheel.'),
 'lotus': ('Lotus', 'Slim petals with a fine centre line, neat and quiet.'),
}
def f(v): return f'{v:.1f}'
def petal(style, L, hw):
    if style == 'star':
        return f'M0 0 C{f(-hw)} {f(-L*.45)} {f(-hw*.8)} {f(-L)} 0 {f(-L-8)} C{f(hw*.8)} {f(-L)} {f(hw)} {f(-L*.45)} 0 0Z'
    if style == 'cosmos':
        r0 = 10
        return (f'M0 {-r0} C{f(-hw*.55)} {f(-L*.3)} {f(-hw*1.05)} {f(-L*.72)} {f(-hw*.62)} {f(-L*.94)} '
                f'Q0 {f(-L*1.08)} {f(hw*.62)} {f(-L*.94)} C{f(hw*1.05)} {f(-L*.72)} {f(hw*.55)} {f(-L*.3)} 0 {-r0}Z')
    if style == 'sakura':
        r0 = 9
        return (f'M0 {-r0} C{f(-hw*.9)} {f(-L*.3)} {f(-hw*1.1)} {f(-L*.82)} {f(-hw*.5)} {f(-L)} '
                f'Q{f(-hw*.15)} {f(-L*1.03)} 0 {f(-L*.93)} Q{f(hw*.15)} {f(-L*1.03)} {f(hw*.5)} {f(-L)} '
                f'C{f(hw*1.1)} {f(-L*.82)} {f(hw*.9)} {f(-L*.3)} 0 {-r0}Z')
    if style == 'frangi':
        return (f'M0 0 C{f(-hw*1.25)} {f(-L*.3)} {f(-hw*1.05)} {f(-L*.98)} {f(hw*.25)} {f(-L)} '
                f'C{f(hw*1.15)} {f(-L*.96)} {f(hw*.85)} {f(-L*.42)} 0 0Z')
    if style == 'lotus':
        r0 = 8
        return f'M0 {-r0} C{f(-hw*.75)} {f(-L*.35)} {f(-hw*.6)} {f(-L*.8)} 0 {f(-L)} C{f(hw*.6)} {f(-L*.8)} {f(hw*.75)} {f(-L*.35)} 0 {-r0}Z'
def flower(style, cx, cy, lens, cols, core='#FFE14D', ring='#fff', cls='', hw=None, coreR=None):
    n = len(lens); out = []
    H = hw or max(12, min(30, 260 / n)) * (max(lens) / 104)
    w = {'star': H, 'cosmos': H * .92, 'sakura': H * .98, 'frangi': H * 1.1, 'lotus': H * 1.0}[style]
    for i, (L, c) in enumerate(zip(lens, cols)):
        a = i * 360 / n
        extra = ' style="mix-blend-mode:multiply"' if style == 'star' else ''
        op = '.93' if style == 'star' else '1'
        out.append(f'<path d="{petal(style, L, w)}" fill="{c}" opacity="{op}" transform="rotate({a:.1f})"{extra}></path>')
        if style == 'lotus':
            out.append(f'<path d="M0 {-12} L0 {f(-L*.82)}" stroke="#fff" stroke-opacity=".7" stroke-width="1.4" stroke-linecap="round" transform="rotate({a:.1f})"></path>')
    r = coreR or max(10, max(lens) * .17)
    return (f'<g transform="translate({cx} {cy})"><g class="{cls}" style="isolation:isolate">{"".join(out)}'
            f'<circle r="{f(r)}" fill="{core}" stroke="{ring}" stroke-width="{f(r*.22)}"></circle></g></g>')
COLS8 = ['#FF4FB0', '#FF9A3C', '#4CC2FF', '#FF7A66', '#2445FF', '#FFE14D', '#18B26B', '#B69CFF']
