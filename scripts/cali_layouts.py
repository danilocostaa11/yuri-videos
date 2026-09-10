#!/usr/bin/env python3
"""Layouts Cali 2026 — sistemas gráficos novos (direção Maestro), foto real.

Não usa pecas.py (manchete/frase/numero). Quatro designers distintos.

Regra dura: nada de texto dentro dos 300px inferiores no 9:16 (UI do Story) e
nenhuma linha pode estourar a largura do quadro. Toda tipografia grande passa
por `ajusta()`, que reduz o corpo até caber na caixa útil.
"""
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from yuri import brand as B

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(RAIZ, "midia", "2026-cali-convocacao")
OUT = os.path.join(RAIZ, "saidas", "2026-cali-convocacao", "posters")
HANDLE = "@yuri_caball"
MARGEM = 60          # margem lateral padrão das peças


def foto(nome, fmt, corte, escurecer):
    size = B.FORMATOS[fmt]
    return B.fundo_foto(os.path.join(SRC, nome), size, corte, escurecer)


def ajusta(d, texto, caminho, tam, larg_max):
    """Devolve a maior fonte <= tam cuja linha caiba em larg_max."""
    t = tam
    while t > 12:
        f = B.fonte(caminho, t)
        bb = d.textbbox((0, 0), texto, font=f)
        if bb[2] - bb[0] <= larg_max:
            return f
        t -= 2
    return B.fonte(caminho, 12)


def veus(img, topo=180, inicio=0.12, pot=1.8, forca=252):
    img.alpha_composite(B.gradiente(img.size, invertido=True, forca=topo))
    img.alpha_composite(B.gradiente(img.size, inicio=inicio, potencia=pot, forca=forca))
    return img


def salvar(img, nome):
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, nome)
    img.convert("RGB").save(p, quality=95)
    print("  ✓", os.path.relpath(p, RAIZ))
    return p


def rodape_minimo(img, fmt, classe="CATEGORIA T72  ·  FRAME RUNNING"):
    W, H = img.size
    d = ImageDraw.Draw(img)
    # âncora "ls": a linha de base fica ACIMA de SAFE_BOT, então nada do rodapé
    # entra nos 300px que a UI do Story cobre no 9:16.
    yb = H - B.SAFE_BOT[fmt] - 12
    d.text((60, yb), classe, font=B.fonte(B.DIN, 28), fill=B.GOLD, anchor="ls")
    d.text((W - 58, yb), HANDLE, font=B.fonte(B.BOLD, 30), fill=B.WHITE, anchor="rs")


def poster_1_rumo(fmt):
    """Swiss editorial: trilho amarelo à esquerda, RUMO / A CALI embaixo."""
    corte = 0.06 if fmt == "4x5" else 0.0
    img = veus(foto("heroi_yuri.jpg", fmt, corte, 0.20), 120, 0.24, 2.0, 240)
    W, H = img.size
    d = ImageDraw.Draw(img)
    base = B.base_bloco(H, fmt)
    x = 78
    util = W - x - MARGEM
    f_sub = ajusta(d, "100m T72  ·  400m T72", B.DIN, 52, util)
    f_tit = min([ajusta(d, t, B.DIN, 168, util)
                 for t in ("A CALI", "RUMO")], key=lambda f: f.size)
    # trilho
    d.rectangle([48, int(H * 0.42), 56, base - 8], fill=B.GOLD)
    y = base - 96
    d.text((x, y), "100m T72  ·  400m T72", font=f_sub, fill=B.GOLD, anchor="lt")
    y -= 30
    d.text((x, y), "A CALI", font=f_tit, fill=B.WHITE, anchor="lb")
    y -= int(f_tit.size * 0.98)
    d.text((x, y), "RUMO", font=f_tit, fill=B.WHITE, anchor="lb")
    rodape_minimo(img, fmt)
    return salvar(img, f"01_rumo_a_cali_{fmt}.jpg")


def poster_2_regua(fmt):
    """Brutalista: tipo no TOPO, TAMANHO no bloco ouro."""
    corte = 0.40 if fmt == "4x5" else 0.10
    img = veus(foto("IMG_6077.jpg", fmt, corte, 0.16), 150, 0.60, 1.4, 140)
    # véu extra no topo para o tipo
    img.alpha_composite(B.gradiente(img.size, invertido=True, forca=170))
    W, H = img.size
    d = ImageDraw.Draw(img)
    x, y = 56, 70 if fmt == "4x5" else 86
    util = W - x - MARGEM
    fnt = min([ajusta(d, t, B.DIN, 132, util)
               for t in ("A RÉGUA", "MUDOU DE", "TAMANHO")], key=lambda f: f.size)
    passo = int(fnt.size * 1.06)
    d.text((x, y), "A RÉGUA", font=fnt, fill=B.WHITE, anchor="lt")
    y += passo
    d.text((x, y), "MUDOU DE", font=fnt, fill=B.WHITE, anchor="lt")
    y += passo + 6
    bb = d.textbbox((0, 0), "TAMANHO", font=fnt)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    pad_x, pad_y = 18, 10
    d.rectangle([x - 8, y - pad_y, x + tw + pad_x, y + th + pad_y + 8], fill=B.GOLD)
    d.text((x, y), "TAMANHO", font=fnt, fill=B.INK, anchor="lt")
    y += th + 36
    d.text((x, y), "100m e 400m  ·  T72",
           font=ajusta(d, "100m e 400m  ·  T72", B.DIN, 48, util),
           fill=B.WHITE, anchor="lt")
    rodape_minimo(img, fmt)
    return salvar(img, f"02_regua_{fmt}.jpg")


def poster_3_400m(fmt):
    """Número herói no centro. Sem pílula, sem manchete."""
    corte = 0.08 if fmt == "4x5" else 0.0
    img = veus(foto("heroi_yuri.jpg", fmt, corte, 0.34), 150, -0.15, 1.5, 200)
    W, H = img.size
    d = ImageDraw.Draw(img)
    cy = int(H * (0.48 if fmt == "4x5" else 0.50))
    util = W - 2 * MARGEM
    f_num = ajusta(d, "1:02.83", B.IMPACT, 300, util)
    salto = int(f_num.size * 0.86)
    d.text((W // 2, cy - salto), "400m T72",
           font=ajusta(d, "400m T72", B.DIN, 64, util), fill=B.GOLD, anchor="mm")
    d.text((W // 2, cy), "1:02.83", font=f_num,
           fill=B.WHITE, anchor="mm", stroke_width=7, stroke_fill=(0, 0, 0))
    d.text((W // 2, cy + salto), "RECORDE BRASILEIRO",
           font=ajusta(d, "RECORDE BRASILEIRO", B.DIN, 66, util),
           fill=B.GOLD, anchor="mm")
    rodape_minimo(img, fmt)
    return salvar(img, f"03_400m_{fmt}.jpg")


def poster_4_proxima():
    """Story 9:16 — só a frase embaixo, sem cabeçalho."""
    fmt = "9x16"
    img = veus(foto("heroi_yuri.jpg", fmt, 0.0, 0.20), 120, 0.28, 1.9, 248)
    W, H = img.size
    d = ImageDraw.Draw(img)
    base = B.base_bloco(H, fmt)
    x = 60
    util = W - x - MARGEM
    f_sub = ajusta(d, "100m e 400m  ·  T72", B.DIN, 44, util)
    f_cali = ajusta(d, "CALI", B.DIN, 190, util)
    f_lin = min([ajusta(d, t, B.DIN, 132, util)
                 for t in ("PARADA", "PRÓXIMA")], key=lambda f: f.size)
    y = base - 56
    d.text((x, y), "100m e 400m  ·  T72", font=f_sub, fill=B.GRAY, anchor="lt")
    y -= 26
    d.text((x, y), "CALI", font=f_cali, fill=B.GOLD, anchor="lb")
    y -= int(f_cali.size * 0.94)
    d.text((x, y), "PARADA", font=f_lin, fill=B.WHITE, anchor="lb")
    y -= int(f_lin.size * 0.98)
    d.text((x, y), "PRÓXIMA", font=f_lin, fill=B.WHITE, anchor="lb")
    rodape_minimo(img, fmt)
    return salvar(img, "04_proxima_9x16.jpg")


def main():
    print("layouts cali — foto real + direção Maestro")
    poster_1_rumo("4x5")
    poster_1_rumo("9x16")
    poster_2_regua("4x5")
    poster_2_regua("9x16")
    poster_3_400m("4x5")
    poster_3_400m("9x16")
    poster_4_proxima()


if __name__ == "__main__":
    main()
