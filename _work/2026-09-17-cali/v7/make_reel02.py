#!/usr/bin/env python3
"""Reel 02 v7 — "SÓ A CHEGADA" (loop) · Cali · Colômbia · 17.09.2026.

Saída: saidas/2026-09-17-cali/reels/02_chegada_9x16.mp4 (1080x1920, 30fps,
H.264 yuv420p, sem áudio). A trilha licenciada entra pelo app.

Estrutura (loop: começa e termina no MESMO quadro congelado com a MESMA
cartela, então a volta do loop é invisível):

  seg  origem SRC           vel      X do recorte (conteúdo 698px)   cartela
  F0   quadro 29.983        freeze   X=260  0.8s                     14.79 + OURO EM CALI
  D    26.7–27.9            1x       235 fixo  1.2s                  RETA FINAL (+ véu na base: placa da pista)
  E    28.5–30.4            1x       rampa 110→145→210→260→380  1.9s FRAME VERDE / NA FRENTE
  RW   29.55–30.35          -1x      260 fixo (REVERTIDO)  0.8s      1º LUGAR
  F1   29.60–30.00          0.5x     mesma rampa  0.8s               O BRASIL NO TOPO / FRAME RUNNING T72 + flash GOLD no cruzamento
  F2   quadro 29.983        freeze   X=260  0.7s                     14.79 + OURO EM CALI (= F0)

Total 6.2s (186 quadros a 30fps).

Rodada 3 (correções de revisão quadro a quadro):
  1. Saiu o trecho 39.2–40.4: eram os OUTROS atletas cruzando a linha, e com
     cartela por perto dava para achar que era o Yuri. Regra 2 do CLAUDE.md —
     não descrever o que a imagem não prova. Agora o reel só mostra o Yuri
     (verificado quadro a quadro: 29.4–30.6 ele está sozinho no enquadramento).
  2. O segmento do meio virou um rebobinar DE VERDADE (filtro `reverse`): a
     imagem anda para trás, de 30.35 de volta a 29.55, e só então o replay
     lento (F1) refaz o cruzamento para a frente. A cartela agora descreve o
     que está na tela ("1º LUGAR", copy aprovado) em vez de prometer um efeito
     que não acontecia.
  3. O congelado 14.79/OURO EM CALI passou de 1.0s para 1.5s somados na emenda
     do loop (F2 0.7 + F0 0.8), tempo de sobra para ler.

Freeze em 29.983 (quadro 1799 @60p): menos borrão que 29.95 e a roda da
frente em cima da linha. Janela mantida em 307px (3.52×): o spec proíbe >3.6×.

Evitados: dissolves 24.9–26.5 e 28.0–28.4; pista vazia 30.7–38.9.
Texto desenhado com Pillow (o ffmpeg desta máquina não tem drawtext/ass).
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

RAIZ = "/Users/danilo/WorkSpace/Yuri-videos"
sys.path.insert(0, RAIZ)
from yuri import brand as B  # noqa: E402

SRC = f"{RAIZ}/midia/2026-09-19/ea2429e8-4d5b-4a73-9d2b-77f7d24f25c0.MP4"
OUT = f"{RAIZ}/saidas/2026-09-17-cali/reels/02_chegada_9x16.mp4"
TMP = "/private/tmp/claude-502/cali-reel02"
os.makedirs(TMP, exist_ok=True)
os.makedirs(os.path.dirname(OUT), exist_ok=True)

W, H = 1080, 1920
FPS = 30
WIN_Y, WIN_H = 270, 1350          # janela 4:5 em y 270→1620 (1620 = 1920-SAFE_BOT)
SAFE_BOT = B.SAFE_BOT["9x16"]
assert WIN_Y + WIN_H == H - SAFE_BOT
FF = ["nice", "-n", "10", "ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-threads", "4"]

COR = "eq=contrast=1.08:brightness=0.03:saturation=1.12:gamma=1.05,colorbalance=rm=-0.03:bm=-0.02"
FREEZE_T = 29.983

# rampa do X na chegada (tempo absoluto no SRC → X no conteúdo de 698px)
RAMPA_E = [(28.5, 110), (29.0, 145), (29.6, 210), (29.95, 260), (30.4, 380), (30.6, 391)]


def expr_rampa(pontos, t0):
    """Expressão ffmpeg linear por partes; t do crop zera em t0 (início do trecho)."""
    pts = [(a - t0, x) for a, x in pontos]
    expr = str(pts[-1][1])
    for (ta, xa), (tb, xb) in reversed(list(zip(pts, pts[1:]))):
        expr = f"if(lt(t,{tb:.3f}),{xa}+({xb}-{xa})*(t-{ta:.3f})/{tb - ta:.3f},{expr})"
    return f"'max(0,min(391,{expr}))'"


def cadeia(xexpr, lento=False, reverso=False):
    """Fundo desfocado + janela 307x384 → 1080x1350 em y=270.

    `reverso` roda o trecho de trás para a frente (o rebobinar do miolo). O
    `reverse` vem depois do format=yuv420p: o filtro guarda o trecho inteiro na
    memória e assim são ~3MB por quadro em vez de ~8MB.
    """
    pts = ",setpts=2*PTS" if lento else ""
    rev = ",reverse,setpts=PTS-STARTPTS" if reverso else ""
    return (
        f"[0:v]setpts=PTS-STARTPTS,{COR},crop=698:384:77:0,split[a][b];"
        f"[a]crop=307:384:{xexpr}:0,hqdn3d=1.5:1.5:3:3,"
        f"scale=1080:1350:flags=lanczos,unsharp=5:5:0.6:5:5:0[win];"
        f"[b]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
        f"boxblur=30:2,eq=brightness=-0.28:saturation=0.7[bg];"
        f"[bg][win]overlay=0:{WIN_Y}{pts},fps={FPS},format=yuv420p{rev}[v]"
    )


def render_trecho(nome, ini, fim, xexpr, lento=False, reverso=False):
    out = f"{TMP}/{nome}.mp4"
    cmd = FF + ["-ss", f"{ini:.3f}", "-t", f"{fim - ini:.3f}", "-i", SRC,
                "-filter_complex", cadeia(xexpr, lento, reverso), "-map", "[v]", "-an",
                "-c:v", "libx264", "-preset", "medium", "-crf", "10", out]
    subprocess.run(cmd, check=True)
    return out


def render_freeze(nome, dur):
    png = f"{TMP}/freeze_base.png"
    if not os.path.exists(png):
        cmd = FF + ["-ss", f"{FREEZE_T:.3f}", "-i", SRC, "-frames:v", "1",
                    "-filter_complex", cadeia("260").replace(",format=yuv420p", ",format=rgb24"),
                    "-map", "[v]", png]
        subprocess.run(cmd, check=True)
    out = f"{TMP}/{nome}.mp4"
    cmd = FF + ["-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", png,
                "-vf", "format=yuv420p", "-an", "-c:v", "libx264", "-crf", "10", out]
    subprocess.run(cmd, check=True)
    return out


# ---------------- plano de corte ----------------
# F0 + F2 = 1.5s de 14.79/OURO EM CALI na emenda do loop (mínimo pedido: 1.2s).
F0_DUR = 0.8
F2_DUR = 0.7
PLANO = [
    # nome, função de render, duração no reel (s)
    ("F0", lambda: render_freeze("F0", F0_DUR), F0_DUR),
    ("D", lambda: render_trecho("D", 26.7, 27.9, "235"), 1.2),
    ("E", lambda: render_trecho("E", 28.5, 30.4, expr_rampa(RAMPA_E, 28.5)), 1.9),
    # rebobinar de verdade: 30.35 → 29.55 de trás para a frente.
    # X fixo em 260 (mesmo enquadramento do congelado): com o recorte parado, a
    # única coisa que se move é o Yuri, andando para trás por cima da linha —
    # com a rampa de X também revertida a panorâmica roubava a leitura.
    ("RW", lambda: render_trecho("RW", 29.55, 30.35, "260", reverso=True), 0.8),
    ("F1", lambda: render_trecho("F1", 29.60, 30.00, expr_rampa(RAMPA_E, 29.60), lento=True), 0.8),
    ("F2", lambda: render_freeze("F2", F2_DUR), F2_DUR),
]


# ---------------- camadas Pillow ----------------
def sombra_texto(camada_txt):
    """Sombra INK alpha 190, offset (0,5), blur 10, a partir do alfa do texto."""
    a = camada_txt.split()[3]
    sh = Image.new("RGBA", camada_txt.size, B.INK + (0,))
    sh.putalpha(a.point(lambda v: v * 190 // 255))
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    base = Image.new("RGBA", camada_txt.size, (0, 0, 0, 0))
    base.alpha_composite(sh, (0, 5))
    base.alpha_composite(camada_txt)
    return base


def texto_ajustado(d, texto, fonte_path, tam, tam_min, largura=936):
    while tam > tam_min:
        f = B.fonte(fonte_path, tam)
        b = d.textbbox((0, 0), texto, font=f)
        if b[2] - b[0] <= largura:
            return f
        tam -= 4
    return B.fonte(fonte_path, tam_min)


def fixo():
    """Véu do fundo, filete verde/ouro, gradiente da zona de cartela e faixa fixa."""
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    d.rectangle([0, 0, W, WIN_Y - 1], fill=B.INK + (90,))
    d.rectangle([0, WIN_Y + WIN_H, W, H], fill=B.INK + (90,))
    # gradiente INK 180 em y=270 → 0 em y=700 (chão para a cartela)
    g = np.zeros((430, W, 4), np.uint8)
    g[..., :3] = B.INK
    g[..., 3] = np.linspace(180, 0, 430).astype(np.uint8)[:, None]
    L.alpha_composite(Image.fromarray(g, "RGBA"), (0, WIN_Y))
    # filete 6px: metade verde, metade ouro
    d.rectangle([0, WIN_Y - 6, W // 2 - 1, WIN_Y - 1], fill=B.GREEN + (255,))
    d.rectangle([W // 2, WIN_Y - 6, W, WIN_Y - 1], fill=B.GOLD + (255,))
    # faixa superior fixa
    t = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dt = ImageDraw.Draw(t)
    dt.text((W // 2, 180), "CALI · COLÔMBIA", font=B.fonte(B.DIN, 46), fill=B.GOLD, anchor="mm")
    dt.text((W // 2, 232), "FRAME RUNNING T72", font=B.fonte(B.DIN, 40), fill=(215, 220, 228), anchor="mm")
    L.alpha_composite(sombra_texto(t))
    return L


def cartela_headline(linhas, tam=140):
    t = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(t)
    if len(linhas) == 1:
        f = texto_ajustado(d, linhas[0], B.DIN, tam, 110)
        d.text((W // 2, 420), linhas[0], font=f, fill=B.WHITE, anchor="mm")
    else:
        f = texto_ajustado(d, max(linhas, key=len), B.DIN, tam, 96)
        d.text((W // 2, 370), linhas[0], font=f, fill=B.WHITE, anchor="mm")
        d.text((W // 2, 370 + int(f.size * 0.95)), linhas[1], font=f, fill=B.GOLD, anchor="mm")
    return sombra_texto(t)


def cartela_numero(pilula="OURO EM CALI"):
    t = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(t)
    d.text((W // 2, 420), "14.79", font=B.fonte(B.IMPACT, 220), fill=B.GOLD, anchor="mm")
    t = sombra_texto(t)
    B.pilula(ImageDraw.Draw(t), W // 2, 552, pilula, B.fonte(B.DIN, 60), pad=(38, 16))
    return t


def cartela_topo():
    """Copy aprovado: 'O BRASIL NO TOPO' (headline) / 'FRAME RUNNING T72' (apoio GOLD)."""
    t = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(t)
    f = texto_ajustado(d, "O BRASIL NO TOPO", B.DIN, 120, 96)
    d.text((W // 2, 400), "O BRASIL NO TOPO", font=f, fill=B.WHITE, anchor="mm")
    d.text((W // 2, 505), "FRAME RUNNING T72", font=B.fonte(B.DIN, 64), fill=B.GOLD, anchor="mm")
    return sombra_texto(t)


def veu_base():
    """INK 0→210 na base da janela (y 1380→1620); o Yuri no trecho D fica em y<1300."""
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = np.zeros((240, W, 4), np.uint8)
    g[..., :3] = B.INK
    g[..., 3] = (np.linspace(0, 1, 240) ** 1.3 * 210).astype(np.uint8)[:, None]
    L.alpha_composite(Image.fromarray(g, "RGBA"), (0, 1380))
    return L


VEU = veu_base()
FIXO = fixo()
NUM = cartela_numero()
CARTELAS = {
    "F0": NUM,
    "D": cartela_headline(["RETA FINAL"]),
    "E": cartela_headline(["FRAME VERDE", "NA FRENTE"], 130),
    # o trecho anda para trás na tela; a cartela diz o que se vê, não o efeito
    "RW": cartela_headline(["1º LUGAR"]),
    "F1": cartela_topo(),
    "F2": NUM,
}
ANIMA = {"D", "E", "RW", "F1", "F2"}             # F0 não anima: é a continuação do loop
FLASH_GOLD = {"F1": (18, 20)}                    # 2 quadros GOLD 40% no cruzamento (SRC ≈29.90 no slow)
VEU_BASE = {"D"}                                 # escurece a base da janela (placa "DEPORTE Y…" truncada)


def entra(camada, k):
    """Entrada em 4 quadros: escala 1.06→1.0 e alpha 0→1, ancorada no centro da cartela."""
    if k >= 4:
        return camada
    s = 1.06 - 0.06 * k / 4
    a = (k + 1) / 5
    cx, cy = W // 2, 440
    big = camada.resize((int(W * s), int(H * s)), Image.BILINEAR)
    ox, oy = int(cx * s - cx), int(cy * s - cy)
    out = big.crop((ox, oy, ox + W, oy + H))
    out.putalpha(out.split()[3].point(lambda v: int(v * a)))
    return out


def main():
    trechos = []
    for nome, fn, dur in PLANO:
        trechos.append((nome, fn(), int(round(dur * FPS))))

    # decodifica os trechos em sequência, compõe a camada Pillow e codifica o final
    enc = subprocess.Popen(
        FF + ["-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
              "-an", "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p",
              "-profile:v", "high", "-movflags", "+faststart", OUT],
        stdin=subprocess.PIPE)
    total = 0
    for nome, arq, nq in trechos:
        dec = subprocess.Popen(FF + ["-i", arq, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                               stdout=subprocess.PIPE)
        ultimo = None
        for k in range(nq):
            buf = dec.stdout.read(W * H * 3)
            if len(buf) < W * H * 3:
                buf = ultimo            # trecho curto por arredondamento: repete o último quadro
            ultimo = buf
            fr = Image.frombytes("RGB", (W, H), buf).convert("RGBA")
            fr.alpha_composite(FIXO)
            c = CARTELAS[nome]
            if c is not None:
                fr.alpha_composite(entra(c, k) if nome in ANIMA else c)
            if nome in VEU_BASE:
                fr.alpha_composite(VEU)
            if nome in FLASH_GOLD and FLASH_GOLD[nome][0] <= k < FLASH_GOLD[nome][1]:
                fr.alpha_composite(Image.new("RGBA", (W, H), B.GOLD + (102,)))
            enc.stdin.write(fr.convert("RGB").tobytes())
        dec.stdout.close()
        dec.wait()
        total += nq
        print(f"{nome}: {nq} quadros ({nq / FPS:.2f}s)")
    enc.stdin.close()
    enc.wait()
    print(f"total {total} quadros = {total / FPS:.2f}s → {OUT}")


if __name__ == "__main__":
    main()
