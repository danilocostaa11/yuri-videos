#!/usr/bin/env python3
"""Motor de montagem dos novos reels — adaptado de make_reel03.py (molde aprovado).

Mantém do molde: janela 4:5 1080x1350 em y=270, base respeitando SAFE_BOT 300,
cartelas y300-600 (tipos duas/numero/titulo/final), entrada de cartela em 4
quadros, flash branco/dourado de 2 quadros, fundo desfocado da própria imagem,
filete verde/dourado, faixa fixa no topo (parametrizável por reel), véu de topo,
UnsharpMask depois de ampliar, export libx264 crf18 sem áudio.
Cópia idêntica da engine aprovada de _work/2026-10-04-novos-reels/montagem/
(intermediários em JPEG q2 + limpeza pós-export para caber no disco).
"""
import glob
import os
import shutil
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
import sys

sys.path.insert(0, RAIZ)
from yuri import brand as B  # noqa: E402

W, H = 1080, 1920
FPS = 30
WIN_Y, WIN_H = 270, 1350
assert WIN_Y + WIN_H == H - B.SAFE_BOT["9x16"]

TMP = "/private/tmp/nreels"


def run(cmd):
    print("+", " ".join(cmd[:10]), "..." if len(cmd) > 10 else "", flush=True)
    subprocess.run(cmd, check=True)


# ---------- fundo / janelas ----------
def fundo_de(img_rgb):
    iw, ih = img_rgb.size
    s = max(W / iw, H / ih)
    bg = img_rgb.resize((int(iw * s) + 1, int(ih * s) + 1), Image.BILINEAR)
    l, t = (bg.width - W) // 2, (bg.height - H) // 2
    bg = bg.crop((l, t, l + W, t + H)).filter(ImageFilter.BoxBlur(30))
    bg = ImageEnhance.Brightness(bg).enhance(0.72)
    bg = ImageEnhance.Color(bg).enhance(0.7).convert("RGBA")
    bg.alpha_composite(Image.new("RGBA", (W, H), B.INK + (90,)))
    return bg


def janela_zoom(conteudo, cx, cy, w):
    """Recorte 4:5 de largura w (px do conteúdo) centrado em (cx, cy), com clamp."""
    iw, ih = conteudo.size
    w = min(w, iw)
    h = w * WIN_H / W
    if h > ih:
        h = ih
        w = h * W / WIN_H
    x0 = min(max(cx - w / 2, 0), iw - w)
    y0 = min(max(cy - h / 2, 0), ih - h)
    j = conteudo.resize((W, WIN_H), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h))
    return j.filter(ImageFilter.UnsharpMask(radius=2.5, percent=60, threshold=0))


def janela_foto(im, zoom, foco):
    """Foto → janela 4:5 com zoom em torno de foco (fx, fy em 0..1)."""
    iw, ih = im.size
    cw = iw / zoom
    ch = cw * WIN_H / W
    fx, fy = foco
    x0 = min(max(fx * iw - cw / 2, 0), iw - cw)
    y0 = min(max(fy * ih - ch / 2, 0), ih - ch)
    return im.resize((W, WIN_H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))


# ---------- tipografia / cartelas ----------
def sombra_texto(canvas, desenho):
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    desenho(ImageDraw.Draw(sh), B.INK + (190,))
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    canvas.alpha_composite(sh, (0, 5))
    desenho(ImageDraw.Draw(canvas), None)


def fonte_cabe(caminho, tam, texto, maxw=936, minimo=64):
    while tam > minimo:
        f = B.fonte(caminho, tam)
        b = f.getbbox(texto)
        if b[2] - b[0] <= maxw:
            return f
        tam -= 4
    return B.fonte(caminho, minimo)


def camada_cartela(c):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    tipo = c["tipo"]
    if tipo == "duas":
        f1 = B.fonte(B.DIN, 74)
        f2 = fonte_cabe(B.DIN, 128, c["l2"])
        d = lambda dr, fill: (
            dr.text((540, 352), c["l1"], font=f1, fill=fill or B.GOLD, anchor="mm"),
            dr.text((540, 462), c["l2"], font=f2, fill=fill or B.WHITE, anchor="mm"),
        )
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
        B.pilula(ImageDraw.Draw(lay), 540, 505, c["l2"], f2, pad=(34, 14),
                 bg=B.INK + (153,), fg=B.WHITE)
    return lay


def aplica_cartela(canvas, lay, k):
    if k >= 4:
        canvas.alpha_composite(lay)
        return
    p = (k + 1) / 4
    s = 1.06 - 0.06 * p
    big = lay.resize((int(W * s), int(H * s)), Image.BILINEAR)
    l, t = (big.width - W) // 2, int((big.height - H) * 480 / H)
    big = big.crop((l, t, l + W, t + H))
    a = big.split()[3].point(lambda v: int(v * p))
    big.putalpha(a)
    canvas.alpha_composite(big)


# ---------- moldura ----------
def moldura(l1, l2):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rectangle([0, WIN_Y - 6, W // 2 - 1, WIN_Y - 1], fill=B.GREEN + (255,))
    d.rectangle([W // 2, WIN_Y - 6, W - 1, WIN_Y - 1], fill=B.GOLD + (255,))
    fa, fb = B.fonte(B.DIN, 46), B.fonte(B.DIN, 40)

    def txt(dr, fill):
        dr.text((540, 180), l1, font=fa, fill=fill or B.GOLD, anchor="mm")
        dr.text((540, 232), l2, font=fb, fill=fill or (215, 220, 228), anchor="mm")
    sombra_texto(lay, txt)
    return lay


def veu_topo():
    a = np.zeros((H, W), np.uint8)
    ys = np.arange(WIN_Y, 700)
    a[WIN_Y:700] = (180 * (1 - (ys - WIN_Y) / (700 - WIN_Y)))[:, None].astype(np.uint8)
    lay = Image.new("RGBA", (W, H), B.INK + (0,))
    lay.putalpha(Image.fromarray(a, "L"))
    return lay


class Reel:
    def __init__(self, nome, topo1, topo2):
        self.nome = nome
        self.fr = os.path.join(TMP, nome, "frames")
        shutil.rmtree(self.fr, ignore_errors=True)
        os.makedirs(self.fr)
        self.moldura = moldura(topo1, topo2)
        self.veu = veu_topo()
        self.n = 0

    def salva(self, janela_rgb, cartela=None, k=99, flash=None):
        cv = fundo_de(janela_rgb)
        cv.paste(janela_rgb.convert("RGBA"), (0, WIN_Y))
        cv.alpha_composite(self.veu)
        cv.alpha_composite(self.moldura)
        if cartela is not None:
            aplica_cartela(cv, cartela, k)
        if flash:
            cor, alpha = flash
            cv.alpha_composite(Image.new("RGBA", (W, H), cor + (int(255 * alpha),)))
        self.n += 1
        cv.convert("RGB").save(os.path.join(self.fr, f"{self.n:05d}.png"), compress_level=1)
        if self.n % 60 == 0:
            print(f"  [{self.nome}] {self.n} quadros", flush=True)

    def exporta(self, saida):
        os.makedirs(os.path.dirname(saida), exist_ok=True)
        run(["nice", "-n", "10", "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
             "-threads", "4", "-framerate", str(FPS), "-i", os.path.join(self.fr, "%05d.png"),
             "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p",
             "-r", str(FPS), "-an", "-movflags", "+faststart", saida])
        print(f"OK {saida} — {self.n} quadros = {self.n / FPS:.2f}s", flush=True)
        # libera disco: intermediários deste reel não servem mais
        shutil.rmtree(os.path.join(TMP, self.nome), ignore_errors=True)


# ---------- extração ----------
def extrai(src, ini, fim, pasta, crop=None, vf_extra="", fps_max=None):
    """Quadros JPEG de src[ini:fim] com crop opcional (sintaxe ffmpeg).

    Atenção: as coordenadas de crop são pós-rotação (display). O ffmpeg aplica
    o display matrix antes dos filtros.
    """
    shutil.rmtree(pasta, ignore_errors=True)
    os.makedirs(pasta)
    vf = []
    if crop:
        vf.append(crop)
    vf.append("hqdn3d=1.5:1.5:3:3")
    if vf_extra:
        vf.append(vf_extra)
    fps_args = []
    if fps_max:
        fps_args = ["-vf", ",".join(vf + [f"fps={fps_max}"])]
    else:
        fps_args = ["-vf", ",".join(vf), "-fps_mode", "passthrough"]
    # JPEG q2 nos intermediários: 4K em PNG estouraria o disco (12 GiB livres)
    run(["nice", "-n", "10", "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
         "-threads", "4", "-ss", f"{ini:.3f}", "-i", src, "-t", f"{fim - ini:.3f}",
         *fps_args, "-q:v", "2", os.path.join(pasta, "%04d.jpg")])
    return sorted(glob.glob(os.path.join(pasta, "*.jpg")))


def carrega(path):
    return Image.open(path).convert("RGB")


def rampa(t, pts):
    ts, xs = zip(*pts)
    return float(np.interp(t, ts, xs))
