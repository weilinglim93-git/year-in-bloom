"""One arrow everywhere (her ask, 15 Dec): the Home save arrow (shaft + open head, round caps).
Forward chevrons become this arrow; back chevrons become its mirror. Idempotent."""
import sys, os
D = sys.argv[1]
SW = [('d="M9 6l6 6-6 6"', 'd="M4 12h15M13 6l6 6-6 6"'),
      ('d="M15 6l-6 6 6 6"', 'd="M20 12H5M11 6l-6 6 6 6"'),
      ('d="M5 12h14M13 6l6 6-6 6"', 'd="M4 12h15M13 6l6 6-6 6"')]
n = 0
for f in sorted(os.listdir(D)):
    if not f.endswith('.dc.html'): continue
    p = os.path.join(D, f); t = open(p).read(); o = t
    for a, b in SW: t = t.replace(a, b)
    if t != o: open(p, 'w').write(t); n += 1
print('arrowpass:', n, 'boards')
