"""Lots of words: sizes text to fit on the 2026 felt box, the recap slides and your card.
Idempotent (marker data-yb-fit). Usage: python3 fitpass.py <boards_dir>"""
import sys, os
D = sys.argv[1] if len(sys.argv) > 1 else 'stage/project'
def patch(name, pairs):
    p = os.path.join(D, name + '.dc.html'); s = open(p).read()
    if 'data-yb-fit' in s: return print(name, 'already done')
    for a, b in pairs:
        assert s.count(a) == 1, (name, a[:70], s.count(a)); s = s.replace(a, b)
    open(p, 'w').write(s); print(name, 'patched')

patch('DecWords', [
    ('<div style="min-height:62px;border-radius:20px;background:#fff;display:flex;align-items:center;padding:10px 18px;box-sizing:border-box;font-family:\'Instrument Serif\',serif;font-weight:400;font-style:italic;font-size:26px;line-height:1.15">{{ line }}</div>',
     '<div data-yb-fit="1" style="flex:none;min-height:62px;border-radius:20px;background:#fff;display:flex;align-items:center;padding:10px 18px;box-sizing:border-box;font-family:\'Instrument Serif\',serif;font-weight:400;font-style:italic;font-size:{{ lsz }}px;line-height:1.15">{{ line }}</div>'),
    ('return {line:line,', 'return {lsz:(p.length<=4?26:p.length<=8?22:19),line:line,'),
])

FIT = ("wsz:Math.min(words.length<=3?52:words.length<=5?44:words.length<=8?34:words.length<=12?28:22,Math.floor(330/(0.8*(1+Math.max(0,...words.map(w=>w.length)))))),"
       "wtop:words.length<=4?200:words.length<=8?170:130,"
       "wflow:words.length>5?'flex-direction:row;flex-wrap:wrap;column-gap:12px;row-gap:6px;align-items:baseline':'flex-direction:column;gap:8px',"
       "whoSz:who.length<=24?44:who.length<=50?34:who.length<=90?28:22,"
       "hardSz:hard.length<=40?34:hard.length<=90?28:22,"
       "cwSz:words.length<=4?20:words.length<=7?17:15,")
POS_OLD = 'const POS=["left:28px;top:170px;transform:rotate(-4deg)", "left:176px;top:265px;transform:rotate(3deg)", "left:34px;top:390px;transform:rotate(2deg)", "left:190px;top:470px;transform:rotate(-3deg)", "left:40px;top:580px;transform:rotate(-2deg)"];'
POS_NEW = 'const POS=["left:24px;top:160px;transform:rotate(-4deg)", "left:200px;top:250px;transform:rotate(3deg)", "left:28px;top:375px;transform:rotate(2deg)", "left:202px;top:465px;transform:rotate(-3deg)", "left:32px;top:580px;transform:rotate(-2deg)"];'
patch('RecapA', [
    ('top:200px;display:flex;flex-direction:column;gap:8px">\n<div class="yb-rise" style="font-family:\'Instrument Serif\',serif;font-weight:400;font-style:italic;font-size:40px">2026 felt…</div>',
     'top:{{ wtop }}px;display:flex;{{ wflow }}" data-yb-fit="1">\n<div class="yb-rise" style="width:100%;font-family:\'Instrument Serif\',serif;font-weight:400;font-style:italic;font-size:40px">2026 felt…</div>'),
    ('font-size:52px;line-height:1;color:{{ w.c }}">{{ w.t }}', 'font-size:{{ wsz }}px;line-height:1.02;color:{{ w.c }}">{{ w.t }}'),
    ('<div class="yb-pop" style="position:absolute;width:170px;', '<div class="yb-pop" style="position:absolute;width:160px;'),
    ('font-size:22px;line-height:1.05">{{ m.t }}', 'font-size:{{ m.sz }}px;line-height:1.08;display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden">{{ m.t }}'),
    (POS_OLD, POS_NEW),
    ("seeds:seeds.map((x,j)=>({t:x[0],", "seeds:seeds.map((x,j)=>({sz:x[0].length<=24?22:x[0].length<=48?19:17,t:x[0],"),
    ('font-size:44px;line-height:1.05;color:#2445FF">{{ who }}', 'font-size:{{ whoSz }}px;line-height:1.05;color:#2445FF">{{ who }}'),
    ('font-size:34px;line-height:1.15">{{ hard }}', 'font-size:{{ hardSz }}px;line-height:1.15">{{ hard }}'),
    ('font-size:20px;line-height:1.05">{{ cardWords }}', 'font-size:{{ cwSz }}px;line-height:1.05">{{ cardWords }}'),
    ('cardWords:words.map(', FIT + 'cardWords:words.map('),
])
