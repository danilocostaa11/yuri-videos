#!/usr/bin/env python3
"""Reel v9 — Ângulo 'A Máquina e a Pista' (Multi-eventos: SP, Loterias Caixa e Cali)
Design X Squad (janela 4:5 + véu escuro + filete verde/dourado) + ritmo do v7-molde (10.07s).
Destaque factual: Recorde das Américas nos 400 metros T72 em Cali (1:02.51).

Fontes:
- close_heroi.jpg (Loterias Caixa / foco esportivo no atleta)
- acao_sp.jpg (Meeting SP / inclinação e arranque no tartã)
- largada_cali.jpg (Cali 4K / bloco de saída e contagem)
- acao_chegada.jpg (Loterias Caixa / velocidade pura e finalização)
- trio_campeoes.jpg (Cali 4K / celebração de ouro)
"""
import os
import subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "src")
OUT = os.path.join(BASE, "cards")
os.makedirs(OUT, exist_ok=True)

W, H = 1080, 1920
WIN_Y, WIN_H = 270, 1350          # janela 4:5 padrão X Squad
GOLD = (255, 205, 4)
GOLD2 = (255, 223, 80)
GREEN = (0, 168, 89)
WHITE = (255, 255, 255)
INK = (8, 12, 20)
FONT = "/docker/hermes/projetos/yuri/yuri-videos/assets/fonts/yuri_bold.ttf"
AUDIO = "/docker/hermes/projetos/yuri/yuri-videos/_work/2026-09-17-cali/v7-molde/musica_cali_v7.wav"

HEADER = "FRAME RUNNING T72 · BRASIL"


def ImageFont(path, tam):
    from PIL import ImageFont as IF
    return IF.truetype(path, tam)


def tela(src, zoom=1.0):
    """bg desfocado + véu INK + janela 4:5 centralizada + filete verde/dourado."""
    im = Image.open(os.path.join(SRC, src)).convert("RGB")
    # fundo: cobrir 1080x1920, escurecer
    bg = im.copy()
    bg.thumbnail((int(W * 1.2 * zoom), int(H * 1.2 * zoom)))
    bg = bg.resize((W, H))
    bg = bg.filter(ImageFilter.GaussianBlur(28))
    bg = ImageEnhance.Brightness(bg).enhance(0.50)
    bg = ImageEnhance.Color(bg).enhance(0.7)
    veil = Image.new("RGBA", (W, H), INK + (90,))
    bg = Image.alpha_composite(bg.convert("RGBA"), veil)

    # janela 4:5
    win = im.copy()
    scale = max(W / win.width, WIN_H / win.height) * zoom
    new_w, new_h = int(win.width * scale), int(win.height * scale)
    win = win.resize((new_w, new_h), Image.Resampling.LANCZOS)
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


def card(src, name, linha=None, numero=None, sub=None, cta=False, zoom=1.0):
    im = tela(src, zoom)
    d = ImageDraw.Draw(im)
    # header fixo
    sombra_texto(d, (W // 2, 150), HEADER, ImageFont(FONT, 42), GOLD2, stroke=6)
    if numero:
        if len(numero) <= 2:
            f = ImageFont(FONT, 300)
            sombra_texto(d, (W // 2, 820), numero, f, WHITE, stroke=14)
        else:
            f = ImageFont(FONT, 180)
            sombra_texto(d, (W // 2, 940), numero, f, WHITE, stroke=14)
    if linha:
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


# ---- Beats alinhados ao tempo do áudio v7 (Total: 10.07s) ----
CARDS = [
    # (arquivo fonte, nome, duração, linha, numero, sub, cta, zoom)
    ("close_heroi.jpg",   "c1", 1.10, "ISSO NÃO É SUPORTE.", None, None, False, 1.02),
    ("acao_sp.jpg",       "c2", 1.10, "É VELOCIDADE PURA.", None, None, False, 1.05),
]
# contagem 5-4-3-2-1 no bloco de partida (0.204s cada = 1.02s)
for n in "54321":
    CARDS.append(("largada_cali.jpg", f"cnt{n}", 0.204, "TRÊS RODAS. UMA PISTA.", n, None, False, 1.03))

CARDS += [
    ("acao_chegada.jpg",  "c3", 1.20, "NENHUMA FOLGA NA PASSADA.", None, None, False, 1.04),
    ("acao_chegada.jpg",  "c4", 1.60, "SPRINT ATÉ O FIM.", None, None, False, 1.08),
    ("trio_campeoes.jpg", "c5", 1.50, "CALI · COLÔMBIA", "1:02.51", "RECORDISTA DAS AMÉRICAS · 400M T72", False, 1.02),
    ("close_heroi.jpg",   "c6", 1.10, "YURI DONADELLI · BRASIL", None, None, False, 1.05),
    ("trio_campeoes.jpg", "c7", 1.45, "O BRASIL NO TOPO.", None, None, True, 1.08),
]


def build():
    clips = []
    print(f"Renderizando {len(CARDS)} cards...")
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
                        "-c:v", "libx264", "-preset", "ultrafast", "-crf", "18", out], check=True)
        clips.append(out)

    lst = os.path.join(OUT, "lista.txt")
    with open(lst, "w") as f:
        for c in clips:
            f.write(f"file '{c}'\n")

    raw = os.path.join(BASE, "v9-nolegenda.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
                    "-i", lst, "-c", "copy", raw], check=True)

    final_mp4 = os.path.join(BASE, "reel-yuri-v9-maquina-pista.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-i", AUDIO,
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-shortest", final_mp4], check=True)

    print(f"Reel v9 montado com sucesso: {final_mp4}")


if __name__ == "__main__":
    build()
