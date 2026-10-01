#!/usr/bin/env python3
"""Reel 01 v7 — "LARGADA → CHEGADA" (Cali · Colômbia, 17.09.2026).

Estrutura pedida pelo treinador: flash do bloco de saída, largada, um pouco da
corrida com o Yuri na frente, chegada (câmera lenta nativa 60p no cruzamento),
congelado com o 14.79, chegada dos demais e cartela final.

REGRA 2 (não descrever o que a imagem não prova): o 14.79 só pode aparecer
enquanto o YURI está na tela. Ele entra na câmera lenta do cruzamento, segue no
congelado e SAI 0,4s antes do trecho dos outros atletas — que entra com corte
marcado e rótulo próprio ("OS DEMAIS / CHEGAM DEPOIS"). Nunca deixar o número
encavalar no trecho dos adversários: quem assiste leria a marca como sendo deles.

Pipeline:
  1. ffmpeg monta cada trecho em 1080x1920 (fundo desfocado + véu + janela 4:5
     1080x1350 em y=270..1620 + filete verde/dourado) -> _seg_*.mp4
  2. concat -> base.mp4
  3. Python/Pillow sobrepõe faixa fixa, cartelas (entrada 4 quadros) e flashes,
     desenha a cartela final e manda para o libx264 (sem áudio).

Uso: python3 _work/2026-09-17-cali/v7/make_reel01.py
"""
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, RAIZ)
from yuri import brand as B  # noqa: E402

SRC = os.path.join(RAIZ, "midia/2026-09-19/ea2429e8-4d5b-4a73-9d2b-77f7d24f25c0.MP4")
OUT = os.path.join(RAIZ, "saidas/2026-09-17-cali/reels/01_largada-chegada_9x16.mp4")
TMP = "/private/tmp/claude-502/cali-reel01"
os.makedirs(TMP, exist_ok=True)
os.makedirs(os.path.dirname(OUT), exist_ok=True)

W, H, FPS = 1080, 1920, 30
WIN_Y, WIN_H = 270, 1350            # janela 4:5; base em 1620 = H - SAFE_BOT
assert WIN_Y + WIN_H == H - B.SAFE_BOT["9x16"]
FF = ["nice", "-n", "10", "ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-threads", "4"]

COR_VIDEO = "eq=contrast=1.08:brightness=0.03:saturation=1.12:gamma=1.05"

# ---------------------------------------------------------------- trechos
# (nome, ini_src, fim_src, velocidade, keyframes X [(t_src, x)] no conteúdo 698px,
#  frames de saída, janela de corte (larg, alt, y) dentro do conteúdo 698x384)
# velocidade = segundos de fonte por segundo de saída (0.5 = câmera lenta nativa 60p)
# A janela padrão é 307x384 (amplia 3.5x até 1080x1350). C_curva usa 256x320
# (amplia 4.2x) porque naquele ponto o Yuri está longe da câmera — sem fechar,
# o atleta vira um ponto. Os X são a BORDA ESQUERDA do corte.
JAN = (307, 384, 0)
TRECHOS = [
    ("A_bloco",    2.50, 4.50, 1.0, [(2.5, 391), (2.9, 391), (4.5, 330)],             60, JAN),
    ("B_largada", 16.90, 19.40, 1.0, [(16.9, 95), (19.4, 175)],                        75, JAN),
    ("C_curva",   21.50, 23.50, 1.5, [(21.5, 258), (22.0, 238), (22.5, 216),
                                      (23.0, 194), (23.5, 194)],                       40, (256, 320, 46)),
    ("D_reta",    26.60, 27.90, 1.0, [(26.6, 235), (27.9, 235)],                       39, JAN),
    ("E1_chegada", 28.20, 29.60, 1.0, [(28.2, 100), (28.5, 110), (29.0, 145),
                                       (29.6, 210)],                                   42, JAN),
    ("E2_slow",   29.60, 29.95, 0.5, [(29.6, 210), (29.95, 260)],                      21, JAN),
    ("FZ_freeze", 29.95, None, 0.0, [(29.95, 260)],                                    45, JAN),
    ("F_demais",  39.30, 40.30, 1.0, [(39.3, 250), (40.3, 250)],                       30, JAN),
]
N_FINAL = 75   # cartela final 2.5s


def x_expr(kf, ini, vel, xmax):
    """Expressão ffmpeg do X do crop em função de t (saída), via t_src = ini + t*vel."""
    s = f"({ini}+t*{vel})"
    if len(kf) == 1:
        return str(kf[0][1])
    # piecewise linear, clamp nas pontas
    expr = str(kf[-1][1])
    for (t0, x0), (t1, x1) in reversed(list(zip(kf[:-1], kf[1:]))):
        seg = f"({x0}+({x1}-{x0})*({s}-{t0})/({t1}-{t0}))"
        expr = f"if(lt({s},{t1}),{seg},{expr})"
    expr = f"if(lt({s},{kf[0][0]}),{kf[0][1]},{expr})"
    return f"max(0,min({xmax},{expr}))"


def veu_png():
    """INK alpha 90 sobre o fundo + filete 6px (verde | dourado) no topo da janela."""
    p = os.path.join(TMP, "veu.png")
    im = Image.new("RGBA", (W, H), B.INK + (90,))
    d = ImageDraw.Draw(im)
    d.rectangle([0, WIN_Y - 6, W // 2 - 1, WIN_Y - 1], fill=B.GREEN + (255,))
    d.rectangle([W // 2, WIN_Y - 6, W - 1, WIN_Y - 1], fill=B.GOLD + (255,))
    im.save(p)
    return p


def render_trecho(nome, ini, fim, vel, kf, nfr, jan, veu):
    out = os.path.join(TMP, f"_seg_{nome}.mp4")
    cw, ch, cy = jan
    if vel == 0.0:  # congelado
        head = (f"[0:v]trim=start={ini}:end={ini + 0.017},setpts=PTS-STARTPTS,"
                f"tpad=stop_mode=clone:stop_duration={nfr / FPS + 0.5},fps={FPS}")
        xe = str(kf[0][1])
    else:
        head = (f"[0:v]trim=start={ini}:end={fim},setpts=(PTS-STARTPTS)/{vel},fps={FPS}")
        xe = x_expr(kf, ini, vel, 698 - cw)
    # janela mais fechada = mais upscale: compensa com denoise e unsharp maiores
    forte = cw < 307
    dn = "hqdn3d=2.5:2.5:5:5" if forte else "hqdn3d=1.5:1.5:3:3"
    us = "unsharp=5:5:1.0:5:5:0" if forte else "unsharp=5:5:0.6:5:5:0"
    fc = (
        f"{head},crop=698:384:77:0,{COR_VIDEO},split[a][b];"
        f"[a]crop={cw}:{ch}:'{xe}':{cy},{dn},"
        f"scale=1080:1350:flags=lanczos,{us}[w];"
        f"[b]scale=1080:1920:force_original_aspect_ratio=increase:flags=bicubic,crop=1080:1920,"
        f"boxblur=30:2,eq=brightness=-0.28:saturation=0.7[bg];"
        f"[bg][1:v]overlay=0:0[bv];[bv][w]overlay=0:{WIN_Y},format=yuv420p[v]"
    )
    cmd = FF + ["-i", SRC, "-loop", "1", "-i", veu, "-filter_complex", fc,
                "-map", "[v]", "-frames:v", str(nfr), "-r", str(FPS), "-an",
                "-c:v", "libx264", "-preset", "medium", "-crf", "10", out]
    subprocess.run(cmd, check=True)
    return out


# ---------------------------------------------------------------- texto
def sombra(layer):
    a = layer.split()[3]
    sh = Image.new("RGBA", layer.size, B.INK + (0,))
    sh.putalpha(a.point(lambda v: int(v * 190 / 255)))
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    out = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    out.alpha_composite(sh, (0, 5))
    out.alpha_composite(layer)
    return out


def texto_ajustado(d, txt, caminho, tam, tam_min, larg_max):
    while tam > tam_min:
        f = B.fonte(caminho, tam)
        b = d.textbbox((0, 0), txt, font=f)
        if b[2] - b[0] <= larg_max:
            return f
        tam -= 4
    return B.fonte(caminho, tam_min)


def camada(itens):
    """itens: lista de (tipo, texto, y, kw). Devolve layer RGBA com sombra."""
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    for tipo, txt, y, kw in itens:
        if tipo == "din":
            f = texto_ajustado(d, txt, B.DIN, kw.get("tam", 140), kw.get("min", 100), 936)
            d.text((540, y), txt, font=f, fill=kw.get("cor", B.WHITE) + (255,), anchor="mm")
        elif tipo == "impact":
            f = B.fonte(B.IMPACT, kw.get("tam", 220))
            d.text((540, y), txt, font=f, fill=kw.get("cor", B.GOLD) + (255,), anchor="mm")
        elif tipo == "arial":
            f = B.fonte(kw.get("fonte", B.BOLD), kw.get("tam", 48))
            d.text((540, y), txt, font=f, fill=kw.get("cor", B.WHITE) + (255,), anchor="mm")
        elif tipo == "pilula":
            f = B.fonte(B.DIN, kw.get("tam", 60))
            B.pilula(d, 540, y, txt, f, bg=kw.get("bg", B.GOLD) + (255,),
                     fg=kw.get("fg", B.INK) + (255,))
    return sombra(L) if not any(k.get("sem_sombra") for *_, k in itens) else L


def animar(layer, cy, k, n=4):
    """Entrada: escala 1.06 -> 1.0 e alpha 0 -> 1 em n quadros (k = 0..n-1)."""
    if k >= n:
        return layer
    p = (k + 1) / (n + 1)
    s = 1.06 - 0.06 * p
    big = layer.resize((int(W * s), int(H * s)), Image.BILINEAR)
    ox = int(540 - 540 * s)
    oy = int(cy - cy * s)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.alpha_composite(big, (0, 0), (-ox if ox < 0 else 0, -oy if oy < 0 else 0))
    a = out.split()[3].point(lambda v: int(v * p))
    out.putalpha(a)
    return out


def faixa_fixa():
    L = camada([
        ("din", "CALI · COLÔMBIA", 180, {"tam": 46, "min": 46, "cor": B.GOLD}),
        ("din", "FRAME RUNNING T72", 232, {"tam": 40, "min": 40, "cor": (215, 220, 228)}),
    ])
    # véu INK alpha 180 em y=270 -> 0 em y=700, sobre o topo da janela
    v = np.zeros((H, W, 4), np.uint8)
    v[..., 0], v[..., 1], v[..., 2] = B.INK
    ys = np.arange(H)
    alpha = np.clip((700 - ys) / (700 - 270), 0, 1) * 180
    alpha[ys < 270] = 0
    v[..., 3] = alpha.astype(np.uint8)[:, None]
    veu = Image.fromarray(v, "RGBA")
    veu.alpha_composite(L)
    return veu


def cartela_final():
    bg = B.fundo_escuro((W, H)).copy()
    # os raios claros comiam o "CALI · COLÔMBIA" em cinza: chapa escura + branco
    chapa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(chapa).rounded_rectangle([250, 1152, 830, 1300], radius=26,
                                            fill=B.INK + (165,))
    chapa = chapa.filter(ImageFilter.GaussianBlur(8))
    bg.alpha_composite(chapa)
    txt = camada([
        ("din", "O BRASIL NO TOPO", 420, {"tam": 120, "min": 100}),
        ("din", "OURO", 620, {"tam": 190, "min": 190, "cor": B.GOLD}),
        ("impact", "14.79", 860, {"tam": 230, "cor": B.WHITE}),
        ("pilula", "1º LUGAR", 1060, {"tam": 64}),
        ("din", "FRAME RUNNING T72", 1190, {"tam": 58, "min": 58}),
        ("arial", "CALI · COLÔMBIA", 1262, {"tam": 42, "fonte": B.BOLD, "cor": B.WHITE}),
        ("arial", "@yuri_caball", 1470, {"tam": 48}),
    ])
    return bg, txt


def main():
    veu = veu_png()
    segs = [render_trecho(*t, veu) for t in TRECHOS]
    # A lista leva só o nome do trecho: o concat resolve relativo à pasta da
    # lista e, sem "-safe 0", recusa qualquer caminho que saia dela.
    raiz_tmp = Path(TMP).resolve()
    linhas = []
    for s in segs:
        if Path(s).resolve().parent != raiz_tmp:
            raise ValueError(f"trecho fora de {TMP}: {s}")
        linhas.append(f"file '{Path(s).name}'\n")
    lista = raiz_tmp / "concat.txt"
    lista.write_text("".join(linhas))
    base = os.path.join(TMP, "base.mp4")
    subprocess.run(FF + ["-f", "concat", "-i", lista, "-c", "copy", base], check=True)

    # linha do tempo em quadros
    ini = {}
    f0 = 0
    for nome, *_r, nfr, _jan in TRECHOS:
        ini[nome] = (f0, f0 + nfr)
        f0 += nfr
    N_VID = f0
    N = N_VID + N_FINAL

    # cartelas (copy.reel01) — (quadro_ini, quadro_fim, layer, centro_y p/ anim)
    C = []
    a0, a1 = ini["A_bloco"]
    C.append((a0, a1, camada([
        ("din", "OLHA O FRAME", 375, {"tam": 130, "min": 110}),
        ("pilula", "VERDE", 505, {"tam": 72, "bg": B.GREEN, "fg": B.WHITE}),
    ]), 440))
    # "LARGOU!" sincronizado com o tiro (SRC ~17.2s), não com o início do trecho
    b0, b1 = ini["B_largada"]
    F_LARGOU = b0 + int(round((17.20 - TRECHOS[1][1]) * FPS))
    C.append((F_LARGOU, b1, camada([("din", "LARGOU!", 420, {"tam": 150, "min": 120})]), 420))
    c0, _ = ini["C_curva"]
    _, d1 = ini["D_reta"]
    C.append((c0, d1, camada([
        ("din", "SÓ ELE", 375, {"tam": 130, "min": 110}),
        ("din", "NA FRENTE", 495, {"tam": 130, "min": 110}),
    ]), 435))
    # O resultado entra SOBRE O YURI cruzando (câmera lenta) e segue no congelado.
    # Sai 12 quadros antes do fim do congelado: quando entram os outros atletas
    # não há número nenhum na tela — ninguém pode ler o 14.79 como sendo deles.
    e0, _ = ini["E2_slow"]
    z0, z1 = ini["FZ_freeze"]
    F_RES0, F_RES1 = e0, z1 - 12
    C.append((F_RES0, F_RES1, camada([
        ("impact", "14.79", 420, {"tam": 220, "cor": B.GOLD}),
        ("pilula", "OURO · 1º LUGAR", 562, {"tam": 60}),
    ]), 470))
    # trecho dos adversários: rotulado, para não sobrar dúvida de quem é quem
    g0, g1 = ini["F_demais"]
    C.append((g0, g1, camada([
        ("din", "OS DEMAIS", 378, {"tam": 100, "min": 90}),
        ("din", "CHEGAM DEPOIS", 468, {"tam": 100, "min": 90, "cor": B.GRAY}),
    ]), 423))

    fixa = faixa_fixa()
    fbg, ftxt = cartela_final()

    dec = subprocess.Popen(["nice", "-n", "10", "ffmpeg", "-hide_banner", "-loglevel", "error",
                            "-threads", "4", "-i", base, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           stdout=subprocess.PIPE)
    enc = subprocess.Popen(FF + ["-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                                 "-r", str(FPS), "-i", "-", "-an", "-c:v", "libx264",
                                 "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p",
                                 "-profile:v", "high", "-movflags", "+faststart", OUT],
                           stdin=subprocess.PIPE)
    fsz = W * H * 3
    for i in range(N):
        if i < N_VID:
            buf = dec.stdout.read(fsz)
            if len(buf) < fsz:
                raise SystemExit(f"base acabou no quadro {i}")
            fr = Image.frombuffer("RGB", (W, H), buf).convert("RGBA")
            fr.alpha_composite(fixa)
            for q0, q1, lay, cy in C:
                if q0 <= i < q1:
                    fr.alpha_composite(animar(lay, cy, i - q0))
            # flash branco 60% no quadro do tiro
            if F_LARGOU <= i < F_LARGOU + 2:
                fr.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, 153)))
            # flash dourado 40% quando o resultado entra, sobre o Yuri cruzando
            if F_RES0 <= i < F_RES0 + 2:
                fr.alpha_composite(Image.new("RGBA", (W, H), B.GOLD + (102,)))
            # corte marcado ao entrar o trecho dos adversários: o espectador
            # precisa registrar que mudou de tomada e que o 14.79 já saiu
            if g0 <= i < g0 + 3:
                fr.alpha_composite(Image.new("RGBA", (W, H), B.INK + ((215, 140, 70)[i - g0],)))
        else:
            k = i - N_VID
            fr = fbg.copy()
            fr.alpha_composite(animar(ftxt, 860, k, n=6))
        enc.stdin.write(fr.convert("RGB").tobytes())
    enc.stdin.close()
    enc.wait()
    dec.stdout.close()
    dec.wait()
    print(OUT, f"{N} quadros = {N / FPS:.2f}s")


if __name__ == "__main__":
    main()
