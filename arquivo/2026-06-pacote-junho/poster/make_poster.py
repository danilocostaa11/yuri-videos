#!/usr/bin/env python3
"""Pôster esportivo do Yuri Costa — estilo 'card de craque' (4:5 feed + 9:16 story).
Reaproveitável: troque CUTOUT e os textos pra próximas provas."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops, ImageEnhance

_FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "assets", "fonts")

# ---------- config ----------
W, H = 1080, 1350
CUTOUT = "cutouts/yuri_solo.png"
OUT = "out/poster_yuri_ouro_4x5.png"
DIN = "/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf"
BRUSH = "/System/Library/Fonts/Supplemental/Brush Script.ttf"
IMPACT = "/System/Library/Fonts/Supplemental/Impact.ttf"
ARIAL = os.path.join(_FONTS, "yuri_bold.ttf")

GOLD = (255, 205, 4)
GOLD2 = (255, 223, 80)
GREEN = (0, 168, 89)
BLUE = (42, 92, 170)
WHITE = (255, 255, 255)

def f(p, s): return ImageFont.truetype(p, s)

# ---------- helpers ----------
def radial(size, cx, cy, radius, color, inner=1.0):
    """RGBA radial glow."""
    w, h = size
    yy, xx = np.ogrid[:h, :w]
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / radius
    a = np.clip(inner - d, 0, 1) ** 1.6
    img = np.zeros((h, w, 4), np.uint8)
    img[..., 0], img[..., 1], img[..., 2] = color
    img[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(img, "RGBA")

def sunburst(size, cx, cy, n=44, color=(255, 235, 150)):
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    R = max(size) * 1.3
    for i in range(n):
        a0 = (i / n) * 2 * np.pi
        a1 = a0 + (2 * np.pi / n) * 0.42
        p1 = (cx + R * np.cos(a0), cy + R * np.sin(a0))
        p2 = (cx + R * np.cos(a1), cy + R * np.sin(a1))
        d.polygon([(cx, cy), p1, p2], fill=color + (255,))
    layer = layer.filter(ImageFilter.GaussianBlur(9))
    return layer

def streak(size, x, y, w, h, angle, color, alpha):
    s = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ds = ImageDraw.Draw(s)
    ds.rectangle([0, 0, w, h], fill=color + (alpha,))
    s = s.filter(ImageFilter.GaussianBlur(18)).rotate(angle, expand=True)
    return s

def tint(im, color, strength=0.85):
    """Tint an RGBA cutout toward a color, keep alpha."""
    r, g, b, a = im.split()
    base = Image.new("RGB", im.size, color)
    gray = ImageEnhance.Brightness(im.convert("RGB")).enhance(1.0)
    mixed = Image.blend(gray, base, strength)
    mixed.putalpha(a)
    return mixed

def text_grad(draw_size, text, font, top, bot):
    """Render text with vertical gradient fill -> returns RGBA."""
    tmp = Image.new("L", draw_size, 0)
    ImageDraw.Draw(tmp).text((0, 0), text, font=font, fill=255)
    grad = np.zeros((draw_size[1], draw_size[0], 3), np.uint8)
    for c in range(3):
        grad[..., c] = np.linspace(top[c], bot[c], draw_size[1])[:, None]
    out = Image.fromarray(grad, "RGB").convert("RGBA")
    out.putalpha(tmp)
    return out

# ---------- background ----------
bg = Image.new("RGBA", (W, H), (8, 12, 20, 255))
bg.alpha_composite(radial((W, H), 760, 600, 720, (0, 70, 40), 1.0))      # green glow
bg.alpha_composite(radial((W, H), 250, 1050, 620, (12, 30, 90), 1.0))    # blue glow
bg.alpha_composite(radial((W, H), 640, 560, 540, (120, 95, 0), 1.0))     # warm behind athlete

# sunburst behind athlete
burst = sunburst((W, H), 700, 500)
burst.putalpha(burst.split()[3].point(lambda x: int(x * 0.55)))
bg.alpha_composite(burst)
bg.alpha_composite(radial((W, H), 700, 470, 360, (255, 200, 60), 1.0))   # bright core behind torso

# speed streaks
for (x, y, w, h, ang, al) in [(120, 300, 700, 30, -28, 70), (300, 980, 800, 26, -28, 55), (500, 180, 600, 22, -28, 50)]:
    s = streak((W, H), x, y, w, h, ang, GOLD2, al)
    bg.alpha_composite(s, (x, y))

# faint BRASIL watermark
bras = text_grad((W, 240), "BRASIL", f(IMPACT, 240), (255, 255, 255), (180, 180, 180))
bras.putalpha(bras.split()[3].point(lambda x: int(x * 0.06)))
bg.alpha_composite(bras, (-20, 30))

# ---------- athletes ----------
cut = Image.open(CUTOUT).convert("RGBA")
# main hero ~ 1080 tall
scale = 1080 / cut.height
main = cut.resize((int(cut.width * scale), 1080), Image.LANCZOS)
mx, my = 470, H - main.height + 40

# ghost duplicate (behind, tinted blue, large, low alpha)
gscale = 1.35 * main.height / cut.height
ghost = cut.resize((int(cut.width * gscale), int(cut.height * gscale)), Image.LANCZOS)
ghost = tint(ghost, BLUE, 0.8)
ghost.putalpha(ghost.split()[3].point(lambda x: int(x * 0.16)))
bg.alpha_composite(ghost, (-120, H - ghost.height + 60))

# rim glow behind main
glow = Image.new("RGBA", main.size, (0, 0, 0, 0))
glow.paste((255, 220, 120, 255), (0, 0), main.split()[3])
glow = glow.filter(ImageFilter.GaussianBlur(22))
bg.alpha_composite(glow, (mx, my))
bg.alpha_composite(main, (mx, my))

# bottom dark gradient for text legibility
shade = np.zeros((H, W, 4), np.uint8)
col = np.clip(np.linspace(-0.2, 1.0, H), 0, 1) ** 2
shade[..., 3] = (col * 230)[:, None]
bg.alpha_composite(Image.fromarray(shade, "RGBA"))

d = ImageDraw.Draw(bg)

# ---------- top branding ----------
d.text((W - 60, 56), "CIRCUITO PARALÍMPICO", font=f(DIN, 34), fill=GOLD, anchor="ra")
d.text((W - 60, 96), "LOTERIAS CAIXA", font=f(DIN, 44), fill=WHITE, anchor="ra")

# ---------- side keywords ----------
d.rectangle([60, 360, 69, 600], fill=GOLD)
kws = ["DEDICAÇÃO", "DISCIPLINA", "SUPERAÇÃO", "VELOCIDADE", "FOCO"]
for i, k in enumerate(kws):
    d.text((90, 360 + i * 50), k, font=f(DIN, 38), fill=(235, 235, 235))

# ---------- name + headline (coluna esquerda, fluxo vertical) ----------
y = 800
d.text((60, y), "YURI COSTA", font=f(DIN, 56), fill=GOLD, anchor="lt"); y += 66
d.text((62, y), "MEDALHA DE", font=f(DIN, 76), fill=WHITE, anchor="lt"); y += 88
# palavra focal em pincelada dourada
ouro = text_grad((620, 360), "Ouro", f(BRUSH, 300), GOLD2, GOLD)
bb = ouro.split()[3].getbbox(); ouro = ouro.crop(bb)
sh = Image.new("RGBA", ouro.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 180), (0, 0), ouro.split()[3])
sh = sh.filter(ImageFilter.GaussianBlur(6))
bg.alpha_composite(sh, (60, y + 6))
bg.alpha_composite(ouro, (54, y))
y += ouro.height + 26
d2 = ImageDraw.Draw(bg)
d2.text((66, y), "NOS 100 METROS", font=f(DIN, 64), fill=WHITE, anchor="lt"); y += 80

# ---------- footer ----------
d2.line([(66, y), (66 + 360, y)], fill=GOLD, width=4); y += 22
d2.text((66, y), "CATEGORIA T72  ·  FRAME RUNNING", font=f(DIN, 34), fill=GOLD, anchor="lt")
d2.text((W - 56, y + 4), "@yuri_caball", font=f(ARIAL, 34), fill=WHITE, anchor="ra")

bg.convert("RGB").save(OUT, quality=95)
print("✓", OUT, bg.size)
