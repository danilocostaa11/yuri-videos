#!/usr/bin/env python3
"""Reel aleatório (fotos/frames do repo) — design X Squad (janela 4:5 + véu +
filete verde/dourado) + copy X Squad + estrutura do v7-molde (7 beats, 10.1s).

Fontes sorteadas (seed 20260929, QA Gemini 2.5): f_trio, f_trio2, f_fim,
v_bastidor_10.4/19.0, v_otica_19.6/21.3.
"""
import os
import subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "src")
OUT = os.path.join(BASE, "cards")
os.makedirs(OUT, exist_ok=True)

W, H = 1080, 1920
WIN_Y, WIN_H = 270, 1350          # janela 4:5 (brand / X Squad)
GOLD = (255, 205, 4)
GOLD2 = (255, 223, 80)
GREEN = (0, 168, 89)
WHITE = (255, 255, 255)
INK = (8, 12, 20)
FONT = "/docker/hermes/projetos/yuri/yuri-videos/assets/fonts/yuri_bold.ttf"

HEADER = "CALI · COLOMBIA / FRAME RUNNING T72"


def tela(src, zoom=1.0):
    """bg desfocado + véu INK + janela 4:5 nítida + filete verde/dourado."""
    im = Image.open(os.path.join(SRC, src)).convert("RGB")
    # fundo: cobrir 1080x1920, escurecer
    bg = im.copy()
    bg.thumbnail((int(W * 1.2 * zoom), int(H * 1.2 * zoom)))
    bg = bg.resize((W, H))
    bg = bg.filter(ImageFilter.GaussianBlur(28))
    bg = ImageEnhance.Brightness(bg).enhance(0.55)
    bg = ImageEnhance.Color(bg).enhance(0.7)
    veil = Image.new("RGBA", (W, H), INK + (90,))
    bg = Image.alpha_composite(bg.convert("RGBA"), veil)
    # janela 4:5
    win = im.copy()
    win = win.resize((int(W * zoom), int(int(W * zoom) * 1.25)))
    x0 = (win.width - W) // 2
    y0 = (win.height - WIN_H) // 2
    win = win.crop((x0, y0, x0 + W, y0 + WIN_H))
    bg.paste(win, (0, WIN_Y))
    # filete 6px no topo da janela: verde | dourado
    d = ImageDraw.Draw(bg)
    d.rectangle([0, WIN_Y - 6, W // 2 - 1, WIN_Y - 1], fill=GREEN)
    d.rectangle([W // 2, WIN_Y - 6, W - 1, WIN_Y - 1], fill=GOLD)
    return bg


def sombra_texto(d, xy, txt, font, fill, anchor="mm", stroke=8):
    x, y = xy
    d.text((x, y + 5), txt, font=font, fill=(0, 0, 0, 190), anchor=anchor,
           stroke_width=stroke, stroke_fill=(0, 0, 0, 190))
    d.text(xy, txt, font=font, fill=fill, anchor=anchor,
           stroke_width=stroke, stroke_fill=INK)


def fit_font(txt, tam, larg_max):
    while tam > 24:
        f = ImageFont(FONT, tam)
        if f.getbbox(txt)[2] <= larg_max:
            return f
        tam -= 4
    return ImageFont(FONT, tam)


def ImageFont(path, tam):
    from PIL import ImageFont as IF
    return IF.truetype(path, tam)


def card(src, name, linha=None, numero=None, sub=None, cta=False, zoom=1.0):
    im = tela(src, zoom)
    d = ImageDraw.Draw(im)
    # header fixo (topo)
    sombra_texto(d, (W // 2, 150), HEADER, ImageFont(FONT, 42), GOLD2, stroke=6)
    if numero:                        # números grandes (contagem / 14.79)
        f = ImageFont(FONT, 300 if len(numero) <= 2 else 190)
        sombra_texto(d, (W // 2, 820), numero, f, WHITE, stroke=14)
    if linha:                         # beat (dentro da janela, base)
        f = fit_font(linha, 64, W - 140)
        sombra_texto(d, (W // 2, 1430), linha, f, WHITE, stroke=10)
    if sub:
        sombra_texto(d, (W // 2, 1545), sub, ImageFont(FONT, 44), GOLD2, stroke=6)
    if cta:
        sombra_texto(d, (W // 2, 1560), "@yuri_caball · SALVA E COMPARTILHA",
                     ImageFont(FONT, 40), GREEN, stroke=6)
    p = os.path.join(OUT, name + ".png")
    im.save(p)
    return p


# ---- beats (mesma timeline do v7-molde: DROP 3.22, total 10.1s) ----
CARDS = [
    # (arquivo fonte, nome, duração, linha, numero, sub, cta, zoom)
    ("f_trio.JPG",        "c1", 0.75, "DE DIA, RISADA NA PISTA.", None, None, False, 1.02),
    ("f_trio2.jpg",       "c2", 0.70, "DE DIA, RISADA NA PISTA.", None, None, False, 1.06),
    ("f_fim.JPG",         "c3", 0.75, "DE DIA, RISADA NA PISTA.", None, None, False, 1.10),
]
# bloco + contagem 5-4-3-2-1 (0.204s cada)
for i, n in enumerate("54321"):
    CARDS.append(("v_otica_19.6.png", f"cnt{n}", 0.204, "À NOITE, BLOCO DE SAÍDA.", n, None, False, 1.03))
CARDS += [
    ("v_otica_21.3.png",  "c5", 0.98, "LARGOU. NINGUÉM ALCANÇOU.", None, None, False, 1.04),
    ("v_bastidor_10.4.png", "c6", 1.65, "CORRER LEVE TAMBÉM É CORRER FORTE.", None, None, False, 1.05),
    ("v_bastidor_19.0.png", "c7", 1.40, None, "14.79", "OURO", False, 1.0),
    ("f_trio.JPG",        "c8", 1.20, "1º LUGAR. CALI · COLOMBIA.", None, None, False, 1.08),
    ("f_fim.JPG",         "c9", 1.65, "O BRASIL NO TOPO.", None, None, True, 1.12),
]

clips = []
for src, name, dur, linha, numero, sub, cta, zoom in CARDS:
    card(src, name, linha, numero, sub, cta, zoom)
    out = os.path.join(OUT, name + ".mp4")
    nfr = round(dur * 30)
    z = 1 + (zoom - 1)
    fc = (f"zoompan=z='min({z + 0.04:.3f},{z:.3f}+0.0004*on)':x='iw/2-(iw/zoom/2)':"
          f"y='ih/2-(ih/zoom/2)':d={nfr}:s=1080x1920:fps=30,format=yuv420p")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-i",
                    os.path.join(OUT, name + ".png"), "-vf", fc,
                    "-frames:v", str(nfr), "-r", "30", "-an",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "12", out], check=True)
    clips.append(out)

lst = os.path.join(OUT, "lista.txt")
with open(lst, "w") as f:
    for c in clips:
        f.write(f"file '{c}'\n")
raw = os.path.join(BASE, "v8-nolegenda.mp4")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
                "-i", lst, "-c", "copy", raw], check=True)
print("concat ok")
