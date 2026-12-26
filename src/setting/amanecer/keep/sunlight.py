import sys, math
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageFont
import numpy as np

def light(src, sun, out):
    im = Image.open(src).convert('RGB')
    W, H = im.size
    a = np.asarray(im).astype(np.float32) / 255
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    sx, sy = sun
    # 1) warm light from the sun: strength falls off with distance
    d = np.sqrt((xx - sx) ** 2 + (yy - sy) ** 2) / W
    glow = np.clip(1.15 - d * 1.1, 0, 1) ** 1.6
    warm = np.array([1.0, 0.78, 0.45], np.float32)
    lit = a * (1 + warm * glow[..., None] * 0.55)  # brighten, keep darks
    # 2) shadow on the far (left) side
    sh = np.clip((0.55 - xx / W) / 0.55, 0, 1) ** 1.3
    tint = np.array([0.72, 0.52, 0.48], np.float32)
    mul = 1 - sh[..., None] * (1 - tint) * 0.6
    lit = lit * mul
    # 3) light rays from the sun toward the left
    rays = Image.new('L', (W, H), 0)
    dr = ImageDraw.Draw(rays)
    for ang, wdt in [(188, 2.2), (196, 1.4), (203, 2.8), (211, 1.6), (219, 2.0), (176, 1.5), (168, 2.4)]:
        r = W * 1.6
        a1 = math.radians(ang - wdt / 2); a2 = math.radians(ang + wdt / 2)
        dr.polygon([(sx, sy), (sx + r * math.cos(a1), sy + r * math.sin(a1)),
                    (sx + r * math.cos(a2), sy + r * math.sin(a2))], fill=255)
    rays = rays.filter(ImageFilter.GaussianBlur(18))
    rv = np.asarray(rays).astype(np.float32) / 255 * np.clip(1.2 - d, 0, 1)
    lit = lit + np.array([1, 0.8, 0.5], np.float32) * rv[..., None] * 0.10
    Image.fromarray((np.clip(lit, 0, 1) * 255).astype(np.uint8)).save(out, quality=92)

def sheet(pairs, out):
    f = ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc', 30)
    w, h = 1000, 625
    S = Image.new('RGB', (w * 2 + 30, (h + 50) * len(pairs) + 10), (24, 18, 16))
    d = ImageDraw.Draw(S)
    for i, (a, b, la, lb) in enumerate(pairs):
        y = i * (h + 50) + 50
        for j, (p, lab) in enumerate([(a, la), (b, lb)]):
            x = 10 + j * (w + 10)
            S.paste(Image.open(p).convert('RGB').resize((w, h), Image.LANCZOS), (x, y))
            d.text((x + 4, y - 42), lab, font=f, fill=(255, 220, 170))
    S.save(out, quality=88)

if __name__ == '__main__':
    k = '/home/user/spherise/src/setting/amanecer/keep/'
    o = sys.argv[1]
    light(k + 'ashera3_v3.png', (1750, 560), o + 'v3_lit.jpg')
    light(k + 'ashera3_v4.png', (1690, 565), o + 'v4_lit.jpg')
    sheet([(k + 'ashera3_v3.png', o + 'v3_lit.jpg', '3枚目　そのまま', '3枚目　光を足した'),
           (k + 'ashera3_v4.png', o + 'v4_lit.jpg', '4枚目　そのまま', '4枚目　光を足した')], o + 'compare.jpg')
