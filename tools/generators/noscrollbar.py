"""noscrollbar: her rule (15 Dec 3:24pm): no visible scrollbars anywhere in the app. Scrolling still
works; the bars are hidden. Adds CSS to every board's <style>. Idempotent (marker yb-noscrollbar).
Usage: python3 noscrollbar.py <boards_dir>"""
import sys, os, glob
D = sys.argv[1] if len(sys.argv) > 1 else 'stage/project'
CSS = '/*yb-noscrollbar*/*{scrollbar-width:none;-ms-overflow-style:none}*::-webkit-scrollbar{display:none;width:0;height:0}'
n = 0
for p in glob.glob(os.path.join(D, '*.dc.html')):
    t = open(p).read()
    if 'yb-noscrollbar' in t or '</style>' not in t: continue
    i = t.index('</style>'); t = t[:i] + CSS + t[i:]
    open(p, 'w').write(t); n += 1
print('noscrollbar:', n, 'boards')
