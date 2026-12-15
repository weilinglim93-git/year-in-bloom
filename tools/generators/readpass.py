"""Bigger, darker text and bigger tap targets (test round 3, Mr Tan + Daniel).
Idempotent: marker /*yb-read*/ in each patched board's helmet style.
- tab labels 13px/500 -> 14px/600
- header (i) and gear 36px -> 44px
- greys rgba(23,20,43,.4-.6), #5C5670, #6B6680 used as text colour -> #4A4560
- 11/12px text -> 13px (not on the recap cards, whose text is a scaled-down card)
- 13px grey helper text -> 14px
- arch score numbers 17px -> 20px, scale ends 12px grey -> 14px ink-grey
- calm line on the check-in: thin serif italic -> plain sans
- empty petal line: "No Love seeds yet." -> "Love is waiting for its first seed."
"""
import re, sys, glob, os

D = sys.argv[1]
SKIP = re.compile(r'^(Logo|Inventory|Flow|Type|Colours|Controls|Stickers|Themes|Motion|Main|Home[ABDK]|HomeC[12]|CaptureB|RecapB|WelcomeA)')
CARDS = {'RecapA', 'RecapShare', 'RecapDone'}
MARK = '/*yb-read*/'
n = 0
for f in sorted(glob.glob(os.path.join(D, '*.dc.html'))):
    name = os.path.basename(f)[:-8]
    if SKIP.match(name):
        continue
    s = open(f).read()
    if MARK in s:
        continue
    t = s
    # tab labels
    t = re.sub(r'(gap:3px;text-decoration:none;color:#[0-9A-Fa-f]+;font-family:\'Archivo\',sans-serif;font-weight:)(500|600|700)(;font-size:)13px',
               lambda m: m.group(1) + ('700' if m.group(2) == '700' else '600') + m.group(3) + '14px', t)
    # header buttons
    def big(m):
        st = m.group(0).replace('width:36px;height:36px', 'width:44px;height:44px').replace('font-size:21px', 'font-size:25px')
        return st
    t = re.sub(r'<a href="HowItWorks\.dc\.html" aria-label="How it works" data-yb-info="1" style="[^"]*"', big, t)
    t = re.sub(r'<a href="Settings\.dc\.html" aria-label="Settings" data-yb-gear="1" style="[^"]*"><svg viewBox="0 0 24 24" width="20" height="20"',
               lambda m: big(m).replace('width="20" height="20"', 'width="23" height="23"'), t)
    # grey text colours (style attributes only, not fills)
    t = re.sub(r'((?<![-\w])color:\s*)(rgba\(23,20,43,\.(?:4|45|5|55|6)\)|#5C5670|#6B6680)', r'\1#4A4560', t)
    # tiny text
    if name not in CARDS:
        t = re.sub(r'font-size:1[12]px', 'font-size:13px', t)
    # 13px grey helper text -> 14px
    t = re.sub(r'style="[^"]*"', lambda m: m.group(0).replace('font-size:13px', 'font-size:14px')
               if 'font-size:13px' in m.group(0) and 'color:#4A4560' in m.group(0) and 'letter-spacing:.06em' not in m.group(0) else m.group(0), t)
    # arch numbers
    t = t.replace('font-weight:700;font-size:17px;transition:transform .2s', 'font-weight:800;font-size:20px;transition:transform .2s')
    # calm line: sans, not thin italic
    t = re.sub(r"font-family:'Instrument Serif',serif;font-weight:400;font-style:italic;font-size:17px;line-height:22px;color:#3C3752(;max-width:220px\">\{\{ calm \}\})",
               r"font-family:'Archivo',sans-serif;font-weight:500;font-size:15px;line-height:21px;color:#3C3752\1", t)
    # empty petal line
    t = t.replace('No {{ name }} seeds yet. A thought to start:', '{{ name }} is waiting for its first seed. A thought to start:')
    t = t.replace('</style>\n</helmet>', MARK + '</style>\n</helmet>', 1) if '</style>\n</helmet>' in t else t.replace('</style>', MARK + '</style>', 1)
    if t != s:
        open(f, 'w').write(t)
        n += 1
print('readpass: patched', n, 'boards')
