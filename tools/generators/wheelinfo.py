#!/usr/bin/env python3
"""Petal picker: (i) + 'What's a Wheel of Life?' sheet (her ask, 15 Dec 6:40pm: felt too abrupt). Idempotent."""
import sys
P = sys.argv[1].rstrip('/') + '/'
H = "font-family:'Archivo',sans-serif"
SER = "font-family:'Instrument Serif',serif;font-weight:400"
I = (f'<button type="button" data-yb-wi="1" aria-label="What’s a Wheel of Life?" onClick="{{{{ openWI }}}}" style="all:unset;cursor:pointer;position:absolute;right:20px;top:20px;width:44px;height:44px;border-radius:50%;background:rgba(255,255,255,.8);display:flex;align-items:center;justify-content:center;color:#17142B;{SER};font-style:italic;font-size:24px;z-index:3">i</button>')
LINK = (f'<button type="button" onClick="{{{{ openWI }}}}" style="all:unset;cursor:pointer;font-weight:700;text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:1.5px">Wheel of Life</button>')
def sec(t, b):
    return (f'<div style="display:flex;flex-direction:column;gap:3px"><span style="{H};font-weight:800;font-size:16px">{t}</span>'
            f'<span style="{H};font-size:16px;line-height:1.4;color:#17142B">{b}</span></div>')
SHEET = ('<sc-if value="{{ wiOpen }}" hint-placeholder-val="{{ false }}"><div data-yb-wisheet="1" style="position:absolute;inset:0;z-index:20">'
         '<div onClick="{{ closeWI }}" style="position:absolute;inset:0;background:rgba(23,20,43,.35)"></div>'
         '<div class="yb-rise" role="dialog" aria-label="What’s a Wheel of Life?" style="position:absolute;left:0;right:0;bottom:0;background:#FAF7F0;border-radius:30px 30px 0 0;padding:12px 24px 30px;display:flex;flex-direction:column;gap:16px">'
         '<span style="align-self:center;width:40px;height:5px;border-radius:999px;background:#D9D5E2"></span>'
         f'<span style="{SER};font-size:34px;line-height:1">What’s a <i>Wheel of Life?</i></span>'
         + sec('Your life, in petals. Watch it bloom.', 'Each petal is one part of your life, like Love, Health or Work. Together they make your flower.')
         + sec('Why it helps', 'Busy weeks pull your attention to one or two things. Seeing every part side by side helps you notice what you’d like more of.')
         + sec('What happens next', 'Your seeds land on these petals all year. In December you rate each one from 1 to 10 and see your shape.')
         + f'<span style="{H};font-size:15px;color:#4A4560">You can change your petals any time.</span>'
         + f'<button type="button" onClick="{{{{ closeWI }}}}" style="all:unset;cursor:pointer;text-align:center;background:#17142B;color:#fff;{H};font-weight:700;font-size:17px;padding:16px;border-radius:999px">Got it</button>'
         '</div></div></sc-if>')
SUB = 'Pick the petals for your Wheel of Life: the parts your life is made of.'
for n in ['Petals', 'DecPetals']:
    f = P + n + '.dc.html'; t = open(f, encoding='utf-8').read()
    if 'data-yb-wi=' in t: continue
    assert SUB in t, n
    t = t.replace(SUB, 'Pick the petals for your ' + LINK + ': the parts your life is made of.', 1)
    a = 'return {ok:ok,'
    assert a in t, n
    t = t.replace(a, 'return {wiOpen:!!s.wi,openWI:()=>set({wi:true}),closeWI:()=>set({wi:false}),ok:ok,', 1)
    k = t.rfind('</div>\n</x-dc>')
    if k < 0: k = t.rfind('</div></x-dc>')
    assert k > 0, n + ' end'
    t = t[:k] + I + SHEET + t[k:]
    open(f, 'w', encoding='utf-8').write(t)
print('wheelinfo ok')
