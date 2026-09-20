#!/usr/bin/env python3
"""Reel 03 "De dia / à noite" — Cali · Colômbia, 17.09.2026 (v7).

Estrutura (10.0s, 1080x1920, 30fps, sem áudio) — rodada 2 (correções do juiz):
  0.00–3.00  stop-motion de 9 fotos do trio (de dia, NÃO é a corrida), zoom contínuo
  3.00–3.90  close no bloco de saída (SRC 3.40–4.30, X 372→334)
  3.90–4.40  flash da largada (SRC 17.10–17.60, X 101→117), flash branco 2 quadros
  4.40–6.20  chegada do Yuri (SRC 28.50–29.57 normal + 29.60–29.93 a 0.5x nativo 60p);
             de 29.30 em diante a janela aperta de 307 para 250px (3.52x → 4.32x),
             centrada no Yuri/poste
  6.20–8.60  congelado em SRC 29.95 (janela 250px centrada no poste), punch-in
             250→228px, flash GOLD. "14.79"+OURO (6.20–7.40), "1º LUGAR"/"CALI · COLÔMBIA"
             (7.40–8.60) — o 1º lugar fica sobre a imagem da prova, não sobre o trio
  8.60–10.00 foto 7567bed0 com Ken Burns: só "O BRASIL NO TOPO" + @yuri_caball

Janela 4:5 1080x1350 em y=270→1620 (base encosta no SAFE_BOT de 300px),
fundo desfocado, filete verde/dourado, faixa fixa "CALI · COLÔMBIA /
FRAME RUNNING T72" em y 150–255. Texto só na zona y 300–600.
Número de peito (69630) coberto com pixelate em todas as fotos usadas.

Rodar da raiz do projeto:  python3 _work/2026-09-17-cali/v7/make_reel03.py
"""
import os
import sys
import glob
import shutil
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, RAIZ)
from yuri import brand as B  # noqa: E402

SRC = os.path.join(RAIZ, "midia/2026-09-19/ea2429e8-4d5b-4a73-9d2b-77f7d24f25c0.MP4")
FOTOS = os.path.join(RAIZ, "midia/2026-09-19")
OUT = os.path.join(RAIZ, "saidas/2026-09-17-cali/reels/03_trio_9x16.mp4")
TMP = "/private/tmp/claude-502/cali-reel03"
FR = os.path.join(TMP, "frames")

W, H = 1080, 1920
FPS = 30
WIN_Y, WIN_H = 270, 1350          # janela 4:5 → base em 1620 = H - SAFE_BOT
assert WIN_Y + WIN_H == H - B.SAFE_BOT["9x16"]

# ---------- fotos do trio: ordem pose séria → risada ----------
# (arquivo, caixa do número de peito no arquivo 1200x1600, medida à mão)
TRIO = [
    ("370b2af2-a2d9-4035-a433-aaab505b15de.JPG", (440, 898, 473, 963)),
    ("c463b6f3-ffbb-4617-9225-ede81826047e.JPG", (456, 948, 485, 1012)),
    ("7e3bd600-5eae-4a67-a052-a901ca3fca8b.JPG", (476, 895, 505, 952)),
    ("992a1e05-3169-4935-94d9-4ec60609d647.JPG", (466, 888, 499, 949)),
    ("36d60207-12c6-4b3f-952f-587e95fe7b32.JPG", (476, 855, 505, 919)),
    ("1333f05a-fd1f-4540-884a-f4aca490c9d6.JPG", (482, 938, 515, 1005)),
    ("1b323d2b-a219-42cc-b3bd-016365716ee7.JPG", (469, 826, 502, 882)),
    ("bb1286bf-6712-4f51-b007-9c1cc86a7fca.JPG", (502, 870, 535, 932)),
    ("7567bed0-d187-46d9-bd0b-3b26b3cee3e9.JPG", (506, 870, 535, 935)),
]
FINAL = TRIO[-1]

# Placas/adesivos do frame rosa (atleta terceira): pixelados por precaução até
# haver autorização de imagem. Caixas medidas à mão no arquivo 1200x1600.
EXTRA = {
    "370b2af2-a2d9-4035-a433-aaab505b15de.JPG": [(1050, 840, 1085, 925)],
    "c463b6f3-ffbb-4617-9225-ede81826047e.JPG": [(1055, 875, 1095, 970)],
    "7e3bd600-5eae-4a67-a052-a901ca3fca8b.JPG": [(778, 860, 815, 945), (962, 905, 985, 975)],
    "992a1e05-3169-4935-94d9-4ec60609d647.JPG": [(778, 855, 812, 945), (963, 900, 983, 965)],
    "36d60207-12c6-4b3f-952f-587e95fe7b32.JPG": [(785, 820, 822, 900), (972, 855, 990, 920)],
    "1333f05a-fd1f-4540-884a-f4aca490c9d6.JPG": [(1092, 895, 1125, 980)],
    "1b323d2b-a219-42cc-b3bd-016365716ee7.JPG": [(810, 805, 842, 900), (990, 850, 1005, 920)],
    "bb1286bf-6712-4f51-b007-9c1cc86a7fca.JPG": [(885, 830, 930, 955), (1090, 920, 1100, 980)],
    "7567bed0-d187-46d9-bd0b-3b26b3cee3e9.JPG": [(885, 835, 935, 950), (1095, 900, 1105, 970)],
}


# ---------- utilidades ----------
def run(cmd):
    print("+", " ".join(cmd[:12]), "..." if len(cmd) > 12 else "")
    subprocess.run(cmd, check=True)


def cobre_peito(im, caixa, pad=10):
    """Pixelate 12px na placa do peito (mais margem)."""
    x0, y0, x1, y1 = caixa
    x0, y0, x1, y1 = x0 - pad, y0 - pad, x1 + pad, y1 + pad
    reg = im.crop((x0, y0, x1, y1))
    pw, ph = max(1, (x1 - x0) // 12), max(1, (y1 - y0) // 12)
    reg = reg.resize((pw, ph), Image.BILINEAR).resize((x1 - x0, y1 - y0), Image.NEAREST)
    reg = reg.filter(ImageFilter.GaussianBlur(3))
    im.paste(reg, (x0, y0))
    return im


def carrega_foto(nome, caixa):
    im = Image.open(os.path.join(FOTOS, nome)).convert("RGB")
    im = cobre_peito(im, caixa)
    for cx in EXTRA.get(nome, []):
        im = cobre_peito(im, cx, pad=8)
    im = ImageEnhance.Contrast(im).enhance(1.05)
    im = ImageEnhance.Color(im).enhance(1.05)
    return im


def fundo_de(img_rgb):
    """Fundo 1080x1920 desfocado a partir da própria imagem + véu INK 90."""
    iw, ih = img_rgb.size
    s = max(W / iw, H / ih)
    bg = img_rgb.resize((int(iw * s) + 1, int(ih * s) + 1), Image.BILINEAR)
    l, t = (bg.width - W) // 2, (bg.height - H) // 2
    bg = bg.crop((l, t, l + W, t + H)).filter(ImageFilter.BoxBlur(30))
    bg = ImageEnhance.Brightness(bg).enhance(0.72)
    bg = ImageEnhance.Color(bg).enhance(0.7).convert("RGBA")
    bg.alpha_composite(Image.new("RGBA", (W, H), B.INK + (90,)))
    return bg


def janela_foto(im, zoom, foco):
    """Foto 3:4 → janela 1080x1350 com zoom em torno de foco (fx, fy em 0..1)."""
    iw, ih = im.size                       # 1200x1600
    cw = iw / zoom
    ch = cw * WIN_H / W                    # 4:5
    fx, fy = foco
    x0 = min(max(fx * iw - cw / 2, 0), iw - cw)
    y0 = min(max(fy * ih - ch / 2, 0), ih - ch)
    return im.resize((W, WIN_H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))


# ---------- tipografia ----------
def sombra_texto(canvas, desenho):
    """desenho(draw, fill) desenha o texto; aplica sombra INK a190, (0,5), blur 10."""
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    desenho(ImageDraw.Draw(sh), B.INK + (190,))
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    canvas.alpha_composite(sh, (0, 5))
    desenho(ImageDraw.Draw(canvas), None)


def fonte_cabe(caminho, tam, texto, maxw=936, minimo=90):
    while tam > minimo:
        f = B.fonte(caminho, tam)
        b = f.getbbox(texto)
        if b[2] - b[0] <= maxw:
            return f
        tam -= 4
    return B.fonte(caminho, minimo)


def camada_cartela(c):
    """Camada RGBA 1080x1920 de uma cartela."""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    tipo = c["tipo"]
    if tipo == "duas":
        f1 = B.fonte(B.DIN, 74)
        f2 = fonte_cabe(B.DIN, 128, c["l2"])

        def d(dr, fill):
            dr.text((540, 352), c["l1"], font=f1, fill=fill or B.GOLD, anchor="mm")
            dr.text((540, 462), c["l2"], font=f2, fill=fill or B.WHITE, anchor="mm")
        sombra_texto(lay, d)
    elif tipo == "numero":
        fn = B.fonte(B.IMPACT, 220)

        def d(dr, fill):
            dr.text((540, 420), c["l1"], font=fn, fill=fill or B.GOLD, anchor="mm")
        sombra_texto(lay, d)
        B.pilula(ImageDraw.Draw(lay), 540, 572, c["l2"], B.fonte(B.DIN, 60))
    elif tipo == "titulo":
        f1 = fonte_cabe(B.DIN, 150, c["l1"])
        f2 = B.fonte(B.DIN, 68)

        def d(dr, fill):
            dr.text((540, 395), c["l1"], font=f1, fill=fill or B.WHITE, anchor="mm")
            dr.text((540, 505), c["l2"], font=f2, fill=fill or B.GOLD, anchor="mm")
        sombra_texto(lay, d)
    elif tipo == "final":
        f1 = fonte_cabe(B.DIN, 124, c["l1"])
        f2 = B.fonte(B.DIN, 64)

        def d(dr, fill):
            dr.text((540, 390), c["l1"], font=f1, fill=fill or B.WHITE, anchor="mm")
        sombra_texto(lay, d)
        # @handle: DIN 64 branco sobre pílula INK 60% (antes: fino, GOLD sobre céu)
        B.pilula(ImageDraw.Draw(lay), 540, 505, c["l2"], f2, pad=(34, 14),
                 bg=B.INK + (153,), fg=B.WHITE)
    return lay


def aplica_cartela(canvas, lay, k):
    """Entrada em 4 quadros: escala 1.06→1.0, alpha 0→1. Saída seca."""
    if k >= 4:
        canvas.alpha_composite(lay)
        return
    p = (k + 1) / 4
    s = 1.06 - 0.06 * p
    big = lay.resize((int(W * s), int(H * s)), Image.BILINEAR)
    l, t = (big.width - W) // 2, int((big.height - H) * 480 / H)   # ancora na zona do texto
    big = big.crop((l, t, l + W, t + H))
    a = big.split()[3].point(lambda v: int(v * p))
    big.putalpha(a)
    canvas.alpha_composite(big)


# ---------- moldura fixa ----------
def moldura():
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rectangle([0, WIN_Y - 6, W // 2 - 1, WIN_Y - 1], fill=B.GREEN + (255,))
    d.rectangle([W // 2, WIN_Y - 6, W - 1, WIN_Y - 1], fill=B.GOLD + (255,))
    fa, fb = B.fonte(B.DIN, 46), B.fonte(B.DIN, 40)

    def txt(dr, fill):
        dr.text((540, 180), "CALI · COLÔMBIA", font=fa, fill=fill or B.GOLD, anchor="mm")
        dr.text((540, 232), "FRAME RUNNING T72", font=fb, fill=fill or (215, 220, 228), anchor="mm")
    sombra_texto(lay, txt)
    return lay


def veu_topo():
    """Véu INK a180 em y=270 → 0 em y=700, só dentro da janela."""
    a = np.zeros((H, W), np.uint8)
    ys = np.arange(WIN_Y, 700)
    a[WIN_Y:700] = (180 * (1 - (ys - WIN_Y) / (700 - WIN_Y)))[:, None].astype(np.uint8)
    lay = Image.new("RGBA", (W, H), B.INK + (0,))
    lay.putalpha(Image.fromarray(a, "L"))
    return lay


MOLDURA = None
VEU = None


def compoe(janela_rgb, fundo_rgba, cartela=None, k=99, flash=None):
    cv = fundo_rgba.copy()
    cv.paste(janela_rgb.convert("RGBA"), (0, WIN_Y))
    cv.alpha_composite(VEU)
    cv.alpha_composite(MOLDURA)
    if cartela is not None:
        aplica_cartela(cv, cartela, k)
    if flash:
        cor, alpha = flash
        cv.alpha_composite(Image.new("RGBA", (W, H), cor + (int(255 * alpha),)))
    return cv.convert("RGB")


# ---------- vídeo da prova ----------
def extrai(ini, fim, pasta):
    """Conteúdo útil (crop 698x384+77) a 60fps nativo, denoise + cor noturna."""
    shutil.rmtree(pasta, ignore_errors=True)
    os.makedirs(pasta)
    run(["nice", "-n", "10", "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
         "-threads", "4", "-ss", f"{ini:.3f}", "-i", SRC, "-t", f"{fim - ini:.3f}",
         "-vf", "crop=698:384:77:0,hqdn3d=1.5:1.5:3:3,"
                "eq=contrast=1.08:brightness=0.03:saturation=1.12:gamma=1.05,"
                "colorbalance=rm=-0.03:bm=-0.02",
         "-fps_mode", "passthrough", os.path.join(pasta, "%04d.png")])
    fs = sorted(glob.glob(os.path.join(pasta, "*.png")))
    return fs


def janela_video(conteudo, x):
    x = int(round(min(max(x, 0), 391)))
    j = conteudo.crop((x, 0, x + 307, 384)).resize((W, WIN_H), Image.LANCZOS)
    return j.filter(ImageFilter.UnsharpMask(radius=2.5, percent=60, threshold=0))


def janela_zoom(conteudo, cx, cy, w):
    """Recorte 4:5 de largura w (px do conteúdo) centrado em (cx, cy), com clamp."""
    h = w * WIN_H / W
    x0 = min(max(cx - w / 2, 0), 698 - w)
    y0 = min(max(cy - h / 2, 0), 384 - h)
    j = conteudo.resize((W, WIN_H), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h))
    return j.filter(ImageFilter.UnsharpMask(radius=2.5, percent=60, threshold=0))


def rampa(t, pts):
    ts, xs = zip(*pts)
    return float(np.interp(t, ts, xs))


# ---------- montagem ----------
def main():
    global MOLDURA, VEU
    shutil.rmtree(FR, ignore_errors=True)
    os.makedirs(FR)
    MOLDURA, VEU = moldura(), veu_topo()

    cart = {
        "c1": camada_cartela({"tipo": "duas", "l1": "DE DIA:", "l2": "RISADA NA PISTA"}),
        "c2": camada_cartela({"tipo": "duas", "l1": "À NOITE:", "l2": "BLOCO DE SAÍDA"}),
        "c2b": camada_cartela({"tipo": "duas", "l1": "À NOITE:", "l2": "LARGOU!"}),
        "c3": camada_cartela({"tipo": "duas", "l1": "FRAME VERDE", "l2": "NA FRENTE"}),
        "c4": camada_cartela({"tipo": "numero", "l1": "14.79", "l2": "OURO"}),
        "c5": camada_cartela({"tipo": "titulo", "l1": "1º LUGAR", "l2": "CALI · COLÔMBIA"}),
        "c6": camada_cartela({"tipo": "final", "l1": "O BRASIL NO TOPO", "l2": "@yuri_caball"}),
    }
    n = 0

    def salva(img):
        nonlocal n
        n += 1
        img.save(os.path.join(FR, f"{n:05d}.png"), compress_level=1)

    # 1) stop-motion: 9 fotos × 10 quadros (0.333s) = 3.00s, zoom contínuo 1.00→1.10
    fotos = [carrega_foto(a, c) for a, c in TRIO]
    total = 10 * len(fotos)
    for i, im in enumerate(fotos):
        bg = fundo_de(im)
        for q in range(10):
            g = i * 10 + q
            z = 1.0 + 0.10 * g / (total - 1)
            jan = janela_foto(im, z, (0.42, 0.44))
            salva(compoe(jan, bg, cart["c1"], g))
    print("fotos:", n)

    # 2) bloco de saída: SRC 3.40–4.30 (0.9s, 27 quadros), X 391-61*(ts-2.9)/1.6
    fs = extrai(3.40, 4.32, os.path.join(TMP, "src_bloco"))[::2][:27]
    for k, f in enumerate(fs):
        ts = 3.40 + k / FPS
        c = Image.open(f).convert("RGB")
        jan = janela_video(c, 391 - 61 * (ts - 2.9) / 1.6)
        fl = ((255, 255, 255), 0.6) if k < 2 else None
        salva(compoe(jan, fundo_de(c), cart["c2"], k, fl))
    print("bloco:", n)

    # 3) flash da largada: SRC 17.10–17.60 (0.5s, 15 quadros), X 95+80*min((ts-16.9)/2.5,1)
    #    "À NOITE:" continua; só a 2ª linha troca para LARGOU! (corte seco)
    fs = extrai(17.10, 17.62, os.path.join(TMP, "src_larg"))[::2][:15]
    for k, f in enumerate(fs):
        ts = 17.10 + k / FPS
        c = Image.open(f).convert("RGB")
        jan = janela_video(c, 95 + 80 * min((ts - 16.9) / 2.5, 1))
        fl = ((255, 255, 255), 0.6) if k < 2 else None
        salva(compoe(jan, fundo_de(c), cart["c2b"], 99, fl))
    print("largada:", n)

    # 4) chegada: SRC 28.50–29.57 normal (33 quadros) + 29.60–29.93 slow 0.5x (21 quadros)
    #    Centro do recorte segue o Yuri (medido: x≈263@28.5, 330@29.3, 363@29.6,
    #    poste/Yuri 405@29.95). Largura 307 até 29.30, depois aperta até 250 em 29.95.
    fs = extrai(28.50, 29.97, os.path.join(TMP, "src_cheg"))
    ctr = [(28.5, 263), (29.0, 298), (29.3, 330), (29.6, 363), (29.95, 405)]
    larg = [(28.5, 307), (29.3, 307), (29.95, 250)]
    cyv = [(28.5, 192), (29.3, 192), (29.95, 200)]
    seq = [(i, 28.5 + i / 60) for i in range(0, 66, 2)]                # normal
    seq += [(i, 28.5 + i / 60) for i in range(66, 87)]                 # 29.60→29.93 a 0.5x
    for k, (i, ts) in enumerate(seq):
        c = Image.open(fs[min(i, len(fs) - 1)]).convert("RGB")
        jan = janela_zoom(c, rampa(ts, ctr), rampa(ts, cyv), rampa(ts, larg))
        salva(compoe(jan, fundo_de(c), cart["c3"], k))
    print("chegada:", n)

    # 5) congelado em 29.95: 2.4s, punch-in 250→228px, flash GOLD 40% nos 2 primeiros
    c = Image.open(fs[min(87, len(fs) - 1)]).convert("RGB")
    bg = fundo_de(c)
    for k in range(72):
        w = 250 - 22 * k / 71
        jan = janela_zoom(c, 405, 200, w)
        fl = (B.GOLD, 0.4) if k < 2 else None
        if k < 36:
            salva(compoe(jan, bg, cart["c4"], k, fl))
        else:
            salva(compoe(jan, bg, cart["c5"], k - 36))
    print("freeze:", n)

    # 6) final: foto 7567bed0 com Ken Burns 1.00→1.08, 1.4s — só O BRASIL NO TOPO
    im = carrega_foto(*FINAL)
    bg = fundo_de(im)
    for k in range(42):
        z = 1.0 + 0.08 * k / 41
        jan = janela_foto(im, z, (0.40, 0.42))
        salva(compoe(jan, bg, cart["c6"], k))
    print("final:", n, "quadros =", n / FPS, "s")

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    run(["nice", "-n", "10", "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
         "-threads", "4", "-framerate", str(FPS), "-i", os.path.join(FR, "%05d.png"),
         "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p",
         "-r", str(FPS), "-an", "-movflags", "+faststart", OUT])
    print("OK", OUT)


if __name__ == "__main__":
    main()
