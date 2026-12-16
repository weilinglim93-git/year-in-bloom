# sheet.py out.png "Title" "Row title|img1,img2;cap1,cap2" ...
import sys
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(p, s):
    try: return ImageFont.truetype(p, s)
    except Exception: return ImageFont.load_default()
out, head, rows = sys.argv[1], sys.argv[2], sys.argv[3:]
W, H, G = 390, 844, 28
data = []
for r in rows:
    t, rest = r.split('|', 1); imgs, caps = rest.split(';', 1); data.append((t, imgs.split(','), caps.split(',')))
cols = max(len(d[1]) for d in data)
TW = G + cols*(W+G); TH = 110 + sum(80 + H + 60 for _ in data)
o = Image.new('RGB', (TW, TH), '#F4F1EA'); d = ImageDraw.Draw(o)
d.text((G, 30), head, fill='#17142B', font=font(F, 40)); y = 110
for t, imgs, caps in data:
    d.text((G, y + 20), t, fill='#17142B', font=font(F, 30)); x = G
    for im, cp in zip(imgs, caps):
        i = Image.open(im).convert('RGB')
        if i.size != (W, H): i = i.resize((W, int(i.height*W/i.width)))
        o.paste(i, (x, y + 80)); d.text((x, y + 80 + H + 14), cp.replace('~', ','), fill='#4A4560', font=font(FR, 22)); x += W + G
    y += 80 + H + 60
o.save(out); print(o.size)
