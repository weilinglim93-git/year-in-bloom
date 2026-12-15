"""Small word swaps she asked for. Idempotent. 15 Dec: "no streaks" -> "no stress"."""
import sys, os
D = sys.argv[1]
SW = [('No ads, no tracking, no streaks.', 'No ads, no tracking, no stress.'),
      ('Saving a seed. Any day you like, no streaks.', 'Saving a seed. Any day you like, no stress.')]
for f in sorted(os.listdir(D)):
    if not f.endswith('.dc.html'): continue
    p = os.path.join(D, f); t = open(p).read(); o = t
    for a, b in SW: t = t.replace(a, b)
    if t != o: open(p, 'w').write(t); print(f, ': words')
