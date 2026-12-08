#!/usr/bin/env python3
"""Gera overlays PNG (1080x1920, transparente) para os Reels do Yuri."""
import os
from PIL import Image, ImageDraw, ImageFont

_FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "fonts")

W, H = 1080, 1920
BOLD = os.path.join(_FONTS, "yuri_bold.ttf")
REG = os.path.join(_FONTS, "yuri_reg.ttf")
GOLD = (255, 205, 4, 255)
WHITE = (255, 255, 255, 255)
GRAY = (220, 220, 220, 255)
DARK = (17, 17, 17, 255)


def font(path, size):
    return ImageFont.truetype(path, size)


def ctext(d, xy, text, fnt, fill, stroke=0, scol=(0, 0, 0, 255), anchor="mm"):
    d.text(xy, text, font=fnt, fill=fill, anchor=anchor,
           stroke_width=stroke, stroke_fill=scol)


def pill(d, cx, cy, text, fnt, pad=(46, 20), bg=GOLD, fg=DARK):
    box = d.textbbox((0, 0), text, font=fnt)
    tw, th = box[2] - box[0], box[3] - box[1]
    w, h = tw + pad[0] * 2, th + pad[1] * 2
    x0, y0 = cx - w // 2, cy - h // 2
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=h // 2, fill=bg)
    d.text((cx, cy), text, font=fnt, fill=fg, anchor="mm")


def main_overlay(path, name="YURI COSTA", handle="@yuri_caball"):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # topo
    ctext(d, (W // 2, 150), name, font(BOLD, 96), WHITE, stroke=6)
    pill(d, W // 2, 268, "CAMPEAO  -  100m PARALIMPICO".replace("CAMPEAO", "CAMPEÃO").replace("PARALIMPICO", "PARALÍMPICO"), font(BOLD, 38))
    # rodape
    ctext(d, (W // 2, 1600), handle, font(BOLD, 60), WHITE, stroke=5)
    ctext(d, (W // 2, 1680), "2ª Fase · Circuito Paralímpico Loterias Caixa",
          font(REG, 34), GRAY, stroke=3)
    img.save(path)
    print("✓", path)


def cta_overlay(path, handle="@yuri_caball"):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 180))
    d = ImageDraw.Draw(img)
    ctext(d, (W // 2, 760), "ORGULHO!", font(BOLD, 120), GOLD, stroke=8)
    ctext(d, (W // 2, 920), "Acompanhe a trajetória do Yuri", font(REG, 48), WHITE, stroke=4)
    pill(d, W // 2, 1080, handle, font(BOLD, 64))
    img.save(path)
    print("✓", path)


def intro_overlay(path, name="YURI COSTA"):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 150))
    d = ImageDraw.Draw(img)
    ctext(d, (W // 2, 820), name, font(BOLD, 130), WHITE, stroke=9)
    pill(d, W // 2, 1000, "CAMPEÃO · 100m", font(BOLD, 56))
    img.save(path)
    print("✓", path)


main_overlay("overlays_main.png")
cta_overlay("overlays_cta.png")
intro_overlay("overlays_intro.png")
