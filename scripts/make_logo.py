"""Generate the MY HEALTH MASTER logo and Android launcher icons (PIL)."""
import math, os, sys
from PIL import Image, ImageDraw
OUT = sys.argv[1] if len(sys.argv) > 1 else 'assets'; RES = sys.argv[2] if len(sys.argv) > 2 else None
SS = 4
def heart_pts(cx, cy, s):
    pts = []
    for i in range(361):
        t = math.radians(i)
        x = 16*math.sin(t)**3; y = -(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))
        pts.append((cx+x*s, cy+y*s))
    return pts
def gradient(n, c1=(37,99,235), c2=(79,141,247)):
    g = Image.new('RGB', (n, n)); px = g.load()
    for y in range(n):
        for x in range(n):
            t = (x+y)/(2*n-2); px[x, y] = tuple(int(c1[i]+(c2[i]-c1[i])*t) for i in range(3))
    return g
def glyph(n, scale=1.0):
    """white heart + blue pulse line on transparent, n x n"""
    N = n*SS; im = Image.new('RGBA', (N, N), (0,0,0,0)); d = ImageDraw.Draw(im)
    s = N*0.0215*scale; d.polygon(heart_pts(N/2, N*0.485, s), fill=(255,255,255,255))
    w = int(N*0.034*scale); pts = [(0.27,0.50),(0.40,0.50),(0.455,0.35),(0.545,0.64),(0.60,0.47),(0.73,0.47)]
    pts = [(N/2+(x-0.5)*N*scale, N*0.485+(y-0.5)*N*scale) for x, y in pts]
    d.line(pts, fill=(37,99,235,255), width=w, joint='curve')
    for p in (pts[0], pts[-1]): d.ellipse([p[0]-w/2, p[1]-w/2, p[0]+w/2, p[1]+w/2], fill=(37,99,235,255))
    return im.resize((n, n), Image.LANCZOS)
def icon(n, radius=0.26, scale=1.0):
    N = n*SS; bg = gradient(N).convert('RGBA'); m = Image.new('L', (N, N), 0)
    ImageDraw.Draw(m).rounded_rectangle([0,0,N-1,N-1], radius=int(N*radius), fill=255); bg.putalpha(m)
    g = glyph(n, scale).resize((N, N), Image.LANCZOS); bg.alpha_composite(g)
    return bg.resize((n, n), Image.LANCZOS)
os.makedirs(OUT, exist_ok=True)
icon(1024).save(f'{OUT}/logo-1024.png'); icon(512).save(f'{OUT}/logo-512.png')
if RES:
    for d, n in {'mdpi':48,'hdpi':72,'xhdpi':96,'xxhdpi':144,'xxxhdpi':192}.items():
        os.makedirs(f'{RES}/mipmap-{d}', exist_ok=True); icon(n).save(f'{RES}/mipmap-{d}/ic_launcher.png')
    os.makedirs(f'{RES}/drawable-xxxhdpi', exist_ok=True)
    glyph(432, 0.62).save(f'{RES}/drawable-xxxhdpi/ic_launcher_fg.png')
print('logo ok')
