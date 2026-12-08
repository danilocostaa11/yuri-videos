#!/usr/bin/env python3
"""Overlay 4:5 (1080x1350) para stills de carrossel do Yuri."""
import os
from PIL import Image, ImageDraw, ImageFont

_FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "fonts")

W, H = 1080, 1350
BOLD = os.path.join(_FONTS, "yuri_bold.ttf")
REG = os.path.join(_FONTS, "yuri_reg.ttf")
GOLD, WHITE, GRAY, DARK = (255, 205, 4, 255), (255, 255, 255, 255), (225, 225, 225, 255), (17, 17, 17, 255)


def f(p, s):
    return ImageFont.truetype(p, s)


def pill(d, cx, cy, text, fnt, pad=(40, 16)):
    b = d.textbbox((0, 0), text, font=fnt)
    tw, th = b[2] - b[0], b[3] - b[1]
    w, h = tw + pad[0] * 2, th + pad[1] * 2
    x0, y0 = cx - w // 2, cy - h // 2
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=h // 2, fill=GOLD)
    d.text((cx, cy), text, font=fnt, fill=DARK, anchor="mm")


img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
d.text((W // 2, 110), "YURI COSTA", font=f(BOLD, 88), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0, 255))
pill(d, W // 2, 210, "CAMPEÃO · 100m PARALÍMPICO", f(BOLD, 34))
d.text((W // 2, 1250), "@yuri_caball", font=f(BOLD, 52), fill=WHITE, anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0, 255))
d.text((W // 2, 1315), "2ª Fase · Circuito Paralímpico Loterias Caixa", font=f(REG, 30), fill=GRAY, anchor="mm", stroke_width=2, stroke_fill=(0, 0, 0, 255))
img.save("overlays_4x5.png")
print("✓ overlays_4x5.png")
