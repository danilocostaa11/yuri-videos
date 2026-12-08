#!/usr/bin/env python3
"""Pôster do Yuri em 9:16 (Stories 1080x1920) — mesma identidade do 4:5."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

_FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "assets", "fonts")

W, H = 1080, 1920
CUTOUT = "cutouts/yuri_solo.png"
OUT = "out/poster_yuri_ouro_9x16.png"
DIN = "/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf"
BRUSH = "/System/Library/Fonts/Supplemental/Brush Script.ttf"
IMPACT = "/System/Library/Fonts/Supplemental/Impact.ttf"
ARIAL = os.path.join(_FONTS, "yuri_bold.ttf")
GOLD, GOLD2, BLUE, WHITE = (255, 205, 4), (255, 223, 80), (42, 92, 170), (255, 255, 255)

def f(p, s): return ImageFont.truetype(p, s)

def radial(size, cx, cy, radius, color, inner=1.0):
    w, h = size
    yy, xx = np.ogrid[:h, :w]
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / radius
    a = np.clip(inner - d, 0, 1) ** 1.6
    img = np.zeros((h, w, 4), np.uint8)
    img[..., 0], img[..., 1], img[..., 2] = color
    img[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(img, "RGBA")

def sunburst(size, cx, cy, n=44, color=(255, 235, 150)):
    layer = Image.new("RGBA", size, (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    R = max(size) * 1.3
    for i in range(n):
        a0 = (i / n) * 2 * np.pi; a1 = a0 + (2 * np.pi / n) * 0.42
        d.polygon([(cx, cy), (cx + R * np.cos(a0), cy + R * np.sin(a0)),
                   (cx + R * np.cos(a1), cy + R * np.sin(a1))], fill=color + (255,))
    return layer.filter(ImageFilter.GaussianBlur(10))

def streak(x, y, w, h, angle, color, alpha):
    s = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(s).rectangle([0, 0, w, h], fill=color + (alpha,))
    return s.filter(ImageFilter.GaussianBlur(18)).rotate(angle, expand=True)

def tint(im, color, strength=0.85):
    r, g, b, a = im.split()
    mixed = Image.blend(im.convert("RGB"), Image.new("RGB", im.size, color), strength)
    mixed.putalpha(a); return mixed

def text_grad(draw_size, text, font, top, bot):
    tmp = Image.new("L", draw_size, 0); ImageDraw.Draw(tmp).text((0, 0), text, font=font, fill=255)
    grad = np.zeros((draw_size[1], draw_size[0], 3), np.uint8)
    for c in range(3):
        grad[..., c] = np.linspace(top[c], bot[c], draw_size[1])[:, None]
    out = Image.fromarray(grad, "RGB").convert("RGBA"); out.putalpha(tmp); return out

# ---------- background ----------
bg = Image.new("RGBA", (W, H), (8, 12, 20, 255))
bg.alpha_composite(radial((W, H), 760, 980, 780, (0, 70, 40)))
bg.alpha_composite(radial((W, H), 250, 1500, 680, (12, 30, 90)))
bg.alpha_composite(radial((W, H), 700, 760, 520, (120, 95, 0)))
burst = sunburst((W, H), 700, 720); burst.putalpha(burst.split()[3].point(lambda x: int(x * 0.55)))
bg.alpha_composite(burst)
bg.alpha_composite(radial((W, H), 700, 700, 360, (255, 200, 60)))
for (x, y, w, h, ang, al) in [(120, 520, 760, 30, -28, 70), (260, 1300, 820, 26, -28, 55), (480, 360, 640, 22, -28, 50)]:
    bg.alpha_composite(streak(x, y, w, h, ang, GOLD2, al), (x, y))
bras = text_grad((W, 240), "BRASIL", f(IMPACT, 240), (255, 255, 255), (180, 180, 180))
bras.putalpha(bras.split()[3].point(lambda x: int(x * 0.06)))
bg.alpha_composite(bras, (-20, 60))

# ---------- athlete ----------
cut = Image.open(CUTOUT).convert("RGBA")
scale = 1500 / cut.height
main = cut.resize((int(cut.width * scale), 1500), Image.LANCZOS)
mx, my = 1080 - main.width - 30, H - main.height + 25
ghost = cut.resize((int(cut.width * scale * 1.3), int(1500 * 1.3)), Image.LANCZOS)
ghost = tint(ghost, BLUE, 0.8); ghost.putalpha(ghost.split()[3].point(lambda x: int(x * 0.15)))
bg.alpha_composite(ghost, (-160, H - ghost.height + 80))
glow = Image.new("RGBA", main.size, (0, 0, 0, 0)); glow.paste((255, 220, 120, 255), (0, 0), main.split()[3])
glow = glow.filter(ImageFilter.GaussianBlur(24))
bg.alpha_composite(glow, (mx, my)); bg.alpha_composite(main, (mx, my))

shade = np.zeros((H, W, 4), np.uint8)
shade[..., 3] = (np.clip(np.linspace(-0.45, 1.0, H), 0, 1) ** 2 * 235)[:, None]
bg.alpha_composite(Image.fromarray(shade, "RGBA"))

d = ImageDraw.Draw(bg)
# ---------- top branding ----------
d.text((W - 60, 70), "CIRCUITO PARALÍMPICO", font=f(DIN, 38), fill=GOLD, anchor="ra")
d.text((W - 60, 116), "LOTERIAS CAIXA", font=f(DIN, 50), fill=WHITE, anchor="ra")
# ---------- keywords ----------
d.rectangle([60, 560, 69, 820], fill=GOLD)
for i, k in enumerate(["DEDICAÇÃO", "DISCIPLINA", "SUPERAÇÃO", "VELOCIDADE", "FOCO"]):
    d.text((90, 560 + i * 52), k, font=f(DIN, 40), fill=(235, 235, 235))
# ---------- headline ----------
y = 1330
d.text((60, y), "YURI COSTA", font=f(DIN, 60), fill=GOLD, anchor="lt"); y += 70
d.text((62, y), "MEDALHA DE", font=f(DIN, 82), fill=WHITE, anchor="lt"); y += 96
ouro = text_grad((640, 380), "Ouro", f(BRUSH, 320), GOLD2, GOLD)
bb = ouro.split()[3].getbbox(); ouro = ouro.crop(bb)
sh = Image.new("RGBA", ouro.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 180), (0, 0), ouro.split()[3])
bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)), (60, y + 6))
bg.alpha_composite(ouro, (54, y)); y += ouro.height + 28
d2 = ImageDraw.Draw(bg)
d2.text((66, y), "NOS 100 METROS", font=f(DIN, 70), fill=WHITE, anchor="lt"); y += 88
d2.line([(66, y), (66 + 380, y)], fill=GOLD, width=4); y += 24
d2.text((66, y), "CATEGORIA T72  ·  FRAME RUNNING", font=f(DIN, 38), fill=GOLD, anchor="lt")
d2.text((W - 56, y + 4), "@yuri_caball", font=f(ARIAL, 38), fill=WHITE, anchor="ra")

bg.convert("RGB").save(OUT, quality=95)
print("✓", OUT, bg.size)
