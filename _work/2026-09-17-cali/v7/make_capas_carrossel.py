#!/usr/bin/env python3
"""Cali 17/09/2026 — v7: capas 1080x1920 (3 reels) + carrossel 4:5 1080x1350.

Rodar da raiz do projeto:
    python3 _work/2026-09-17-cali/v7/make_capas_carrossel.py

Fonte dos números: midia/2026-09-17-cali/resultado-oficial.jpg (14,79 · 1º).
Sem distância, sem recorde, sem nome de terceiros, sem peito 630/69630.

Rodada 4 (correções medidas):
  1. DEGRAU DE LUZ — o véu das capas terminava em y=1589 (lim=JAN) e a janela
     acabava ali: salto de luminância de 36–46 por linha. Agora toda capa passa
     por fade_base(): desfoque progressivo + véu INK que segue até a base, sem
     nenhuma borda dura. Todo texto das capas termina acima de y=1400, para que
     a faixa 1400–1750 seja só gradiente (meta: delta entre linhas vizinhas < 8).
  2. CAPA 02 — a base vinha de frame 384p com o atleta pequeno e o fundo lavado.
     Passou a usar midia/2026-09-17-cali/heroi_cali.jpg (4K), recorte fechado no
     Yuri, com o peito borrado na origem.
  3. CARROSSEL — slide 07 passa a usar heroi_cali.jpg; slide 04 fecha o recorte
     (3,97x, era 3,52x) no instante em que a câmera está mais perto.
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, RAIZ)
from yuri import brand as B  # noqa: E402

SRC = os.path.join(RAIZ, "midia/2026-09-19/ea2429e8-4d5b-4a73-9d2b-77f7d24f25c0.MP4")
TRIO = os.path.join(RAIZ, "midia/2026-09-19/7567bed0-d187-46d9-bd0b-3b26b3cee3e9.JPG")
TRIO_B = os.path.join(RAIZ, "midia/2026-09-19/370b2af2-a2d9-4035-a433-aaab505b15de.JPG")
HEROI = os.path.join(RAIZ, "midia/2026-09-17-cali/heroi_cali.jpg")   # 3840x2739
PRINT = os.path.join(RAIZ, "midia/2026-09-17-cali/resultado-oficial.jpg")
OUT_CAPAS = os.path.join(RAIZ, "saidas/2026-09-17-cali/capas")
OUT_CAR = os.path.join(RAIZ, "saidas/2026-09-17-cali/carrossel")
TMP = "/private/tmp/claude-502/cali-capas"
for d in (OUT_CAPAS, OUT_CAR, TMP):
    os.makedirs(d, exist_ok=True)

W, H9, H45 = 1080, 1920, 1350
COR_NOITE = "eq=contrast=1.08:brightness=0.03:saturation=1.12:gamma=1.05,colorbalance=rm=-0.03:bm=-0.02"
FF = ["nice", "-n", "10", "ffmpeg", "-threads", "4", "-v", "error", "-y"]

# heroi_cali.jpg — coordenadas medidas na origem (3840x2739)
HEROI_PEITO = (2280, 810, 2500, 1020)   # número de peito no colete: sempre borrado
HEROI_CX = 2275                         # centro do Yuri em x
HEROI_TOPO = 192                        # topo da cabeça em y
HEROI_ALTURA = 2140                     # cabeça -> base das rodas


# ---------------------------------------------------------------- vídeo
def janela(t, x, w=307, h=384, y=0, nitidez=0.6, size=(1080, 1350)):
    """Recorte w x h (dentro do conteúdo 698x384) -> size, cadeia da spec."""
    out = os.path.join(TMP, f"jan_{t}_{x}_{w}_{h}_{y}_{nitidez}_{size[0]}x{size[1]}.png")
    vf = (f"crop=698:384:77:0,crop={w}:{h}:{x}:{y},hqdn3d=1.5:1.5:3:3,"
          f"scale={size[0]}:{size[1]}:flags=lanczos,unsharp=5:5:{nitidez}:5:5:0,{COR_NOITE}")
    subprocess.run(FF + ["-ss", str(t), "-i", SRC, "-frames:v", "1", "-vf", vf, out], check=True)
    return Image.open(out).convert("RGBA")


def fundo_video(t, x):
    """Conteúdo inteiro do mesmo instante ampliado p/ cobrir 1080x1920, GaussianBlur 30,
    véu INK 110 (rodada 2: o boxblur+eq -0.28+véu deixava as faixas pretas chapadas)."""
    # O próprio recorte da janela esticado p/ 1080x1920: as faixas mostram a continuação
    # borrada do que está na borda da janela (não a média escura do quadro inteiro).
    im = janela(t, x).convert("RGB").resize((W, H9), Image.LANCZOS)
    im = ImageEnhance.Brightness(im.filter(ImageFilter.GaussianBlur(30))).enhance(1.35)
    bg = im.convert("RGBA")
    bg.alpha_composite(Image.new("RGBA", bg.size, B.INK + (110,)))
    return bg


# ---------------------------------------------------------------- primitivas
def veu(size, y0, a0, y1, a1, lim=None):
    """Véu INK linear de alpha a0 em y0 até a1 em y1 (fora do intervalo: constante).
    lim=(ya, yb): zera o véu fora dessa faixa. ATENÇÃO: `lim` cria borda dura na
    linha do corte — só usar onde um grafismo (o filete) cobre a emenda."""
    w, h = size
    ys = np.arange(h)
    a = np.interp(ys, [y0, y1], [a0, a1])
    if lim:
        a[(ys < lim[0]) | (ys >= lim[1])] = 0
    arr = np.zeros((h, w, 4), np.uint8)
    arr[..., :3] = B.INK
    arr[..., 3] = a.astype(np.uint8)[:, None]
    return Image.fromarray(arr, "RGBA")


def fade_base(img, corte=(1000, 1400, 1770), alfas=(0, 155, 250),
              borrao=(1300, 1700), raio=26):
    """Base da capa 9:16: a imagem vira INK num gradiente longo (>700px) com
    desfoque progressivo por cima. É o que apaga QUALQUER borda no pé da peça —
    fim de véu, fim de janela, emenda de espelho. Antes disto o véu morria em
    y=1589 e dava um degrau de 36–46 de luminância por linha.

    Chamar SEMPRE antes de desenhar texto (o texto fica por cima, a 100%).
    """
    ys = np.arange(img.height)
    t = np.clip((ys - borrao[0]) / (borrao[1] - borrao[0]), 0, 1)
    m = (t * t * (3 - 2 * t) * 255).astype(np.uint8)          # suavestep: sem quina
    mask = Image.fromarray(np.repeat(m[:, None], img.width, 1), "L")
    out = Image.composite(img.filter(ImageFilter.GaussianBlur(raio)), img, mask)
    a = np.interp(ys, corte, alfas)
    arr = np.zeros((img.height, img.width, 4), np.uint8)
    arr[..., :3] = B.INK
    arr[..., 3] = a.astype(np.uint8)[:, None]
    out.alpha_composite(Image.fromarray(arr, "RGBA"))
    return out


def texto(img, cx, cy, s, caminho, tam, cor, larg_max=936, tam_min=None, sombra=True):
    """Texto centrado em (cx,cy) com sombra INK 190 / (0,5) / blur 10. Reduz se passar larg_max."""
    tam_min = tam_min or int(tam * 0.7)
    while True:
        f = B.fonte(caminho, tam)
        bb = ImageDraw.Draw(img).textbbox((0, 0), s, font=f)
        if bb[2] - bb[0] <= larg_max or tam <= tam_min:
            break
        tam -= 4
    if sombra:
        sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((cx, cy + 5), s, font=f, fill=B.INK + (190,), anchor="mm")
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    ImageDraw.Draw(img).text((cx, cy), s, font=f, fill=cor, anchor="mm")


def pilula(img, cx, cy, s, caminho, tam, bg=B.GOLD, fg=B.INK):
    d = ImageDraw.Draw(img)
    return B.pilula(d, cx, cy, s, B.fonte(caminho, tam), bg=bg, fg=fg)


def borra(img, caixa, r=14, pena=8):
    """Blur local com máscara ELÍPTICA de borda suave (sem remendo retangular).
    Borra uma área 2x maior que a caixa e aplica só dentro da elipse com feather."""
    x0, y0, x1, y1 = caixa
    m = max(x1 - x0, y1 - y0) // 2 + 2 * r
    X0, Y0 = max(0, x0 - m), max(0, y0 - m)
    X1, Y1 = min(img.width, x1 + m), min(img.height, y1 + m)
    reg = img.crop((X0, Y0, X1, Y1))
    bl = reg.filter(ImageFilter.GaussianBlur(r))
    mask = Image.new("L", reg.size, 0)
    ex = (x1 - x0) * 0.2
    ey = (y1 - y0) * 0.2
    ImageDraw.Draw(mask).ellipse([x0 - X0 - ex, y0 - Y0 - ey, x1 - X0 + ex, y1 - Y0 + ey], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(pena))
    img.paste(Image.composite(bl, reg, mask), (X0, Y0))


def filete(img, y):
    d = ImageDraw.Draw(img)
    d.rectangle([0, y - 6, W // 2, y - 1], fill=B.GREEN)
    d.rectangle([W // 2, y - 6, W, y - 1], fill=B.GOLD)


def cor_foto(im, contraste=1.05, saturacao=1.05):
    arr = np.asarray(im.convert("RGB")).astype(np.float32)
    m = arr.mean()
    arr = (arr - m) * contraste + m
    g = arr.mean(axis=2, keepdims=True)
    arr = g + (arr - g) * saturacao
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))


def salvar(img, caminho):
    img.convert("RGB").save(caminho, quality=93, subsampling=0)
    print("ok", os.path.relpath(caminho, RAIZ))


BIBS = {  # (peito 69630 no frame verde, etiqueta numerada do frame rosa) — medidos
    TRIO: [(505, 865, 545, 945), (885, 850, 930, 945)],
    TRIO_B: [(436, 895, 474, 965), (1048, 838, 1092, 928)],
}


def trio_foto(caminho=TRIO):
    """Foto do trio (1200x1600) com cor da spec e peito 69630 borrado."""
    im = Image.open(caminho).convert("RGB")
    for cx in BIBS[caminho]:
        borra(im, cx, r=9, pena=8)
    return cor_foto(im).convert("RGBA")


# ---------------------------------------------------------------- heroi_cali
def heroi_base(size, alt_yuri, y_cabeca, contraste=1.16, saturacao=0.86,
               brilho=0.94, nitidez=1.5):
    """heroi_cali.jpg (4K) recortado em cima do Yuri e colado em `size`.

    alt_yuri  = altura que o Yuri (cabeça -> base das rodas) deve ter na saída
    y_cabeca  = onde a cabeça dele cai na saída
    O que sobra acima/abaixo do bloco é preenchido por ESPELHO vertical — a
    emenda é contínua por construção, então não nasce degrau de luz ali.
    O número de peito é borrado na ORIGEM (antes de reduzir), com raio grande.
    """
    Wo, Ho = size
    im = Image.open(HEROI).convert("RGB")
    borra(im, HEROI_PEITO, r=44, pena=34)
    # a origem é uma captura de tela: sai magenta e lavada. Dessatura e fecha o
    # contraste p/ encostar no clima das outras peças.
    im = ImageEnhance.Brightness(cor_foto(im, contraste, saturacao)).enhance(brilho)
    esc = alt_yuri / HEROI_ALTURA
    cw = int(round(Wo / esc))
    x0 = int(round(HEROI_CX - cw / 2))
    x0 = max(0, min(im.width - cw, x0))
    bloco = im.crop((x0, 0, x0 + cw, im.height)).resize(
        (Wo, int(round(im.height * esc))), Image.LANCZOS)
    bloco = bloco.filter(ImageFilter.UnsharpMask(radius=2, percent=int(nitidez * 100), threshold=3))
    dy = int(round(y_cabeca - HEROI_TOPO * esc))
    base = Image.new("RGB", size, B.INK)
    base.paste(bloco, (0, dy))
    if dy > 0:                                   # céu = espelho do topo do bloco
        base.paste(bloco.crop((0, 0, Wo, dy)).transpose(Image.FLIP_TOP_BOTTOM), (0, 0))
    fim = dy + bloco.height
    if fim < Ho:                                 # chão = espelho da base do bloco
        falta = Ho - fim
        base.paste(bloco.crop((0, bloco.height - falta, Wo, bloco.height))
                        .transpose(Image.FLIP_TOP_BOTTOM), (0, fim))
    return base.convert("RGBA")


def suaviza_topo(img, y0, y1):
    """Desfoca a faixa de cima (espelho do céu) e solta em gradiente até y1."""
    ys = np.arange(img.height)
    t = np.clip((y1 - ys) / (y1 - y0), 0, 1)
    m = (t * t * (3 - 2 * t) * 255).astype(np.uint8)
    mask = Image.fromarray(np.repeat(m[:, None], img.width, 1), "L")
    return Image.composite(img.filter(ImageFilter.GaussianBlur(22)), img, mask)


# ================================================================ CAPAS 9:16
JAN = (240, 1590)   # janela 1080x1350 na capa 01


def capa01():
    """Bloco de saída, close noturno: t=3.6, X=370 (spec Capa B). Janela y 240–1590.

    O pé da peça agora é fade_base(): o véu não morre mais em 1589.
    O bloco 14.79/1º LUGAR subiu de y=1500 p/ 1335 — nada de texto na faixa
    1400–1750, que precisa ser puro gradiente.
    """
    img = fundo_video(3.6, 370)
    jan = janela(3.6, 370)
    a = np.full((jan.height,), 255.0)
    a[-160:] = np.linspace(255, 0, 160)          # janela se dissolve no fundo
    jan.putalpha(Image.fromarray(np.repeat(a[:, None], jan.width, 1).astype(np.uint8), "L"))
    img.alpha_composite(jan, (0, JAN[0]))
    img.alpha_composite(veu(img.size, 240, 200, 600, 0, lim=JAN))   # corte coberto pelo filete
    img = fade_base(img, corte=(980, 1400, 1770), alfas=(0, 160, 250), borrao=(1280, 1700))
    texto(img, 540, 345, "OURO EM CALI", B.DIN, 150, B.GOLD)
    texto(img, 540, 455, "FRAME RUNNING T72 · BRASIL", B.DIN, 50, B.WHITE)
    texto(img, 400, 1335, "14.79", B.IMPACT, 150, B.WHITE)
    pilula(img, 805, 1335, "1º LUGAR", B.DIN, 58)
    filete(img, JAN[0] + 6)   # depois de todos os véus/blurs: GREEN/GOLD puros em y240–245
    salvar(img, os.path.join(OUT_CAPAS, "01_largada-chegada.jpg"))


def capa02():
    """Rodada 4: saiu o frame 384p (fundo lavado, atleta pequeno). Base = heroi_cali
    em 4K, recorte fechado: o Yuri ocupa ~1060px de altura e ~520 de largura.
    Peito borrado na origem. Sem janela => sem borda => sem degrau."""
    img = heroi_base((W, H9), alt_yuri=1060, y_cabeca=540)
    img = suaviza_topo(img, 330, 500)
    img.alpha_composite(veu(img.size, 0, 215, 560, 0))
    img = fade_base(img, corte=(1120, 1440, 1780), alfas=(0, 150, 250), borrao=(1330, 1720))
    texto(img, 540, 330, "14.79", B.IMPACT, 200, B.GOLD)
    pilula(img, 540, 470, "OURO · CALI · COLÔMBIA", B.DIN, 54)
    texto(img, 540, 1345, "FRAME RUNNING T72", B.DIN, 62, B.WHITE)
    salvar(img, os.path.join(OUT_CAPAS, "02_chegada.jpg"))


def capa03():
    """Foto do trio 7567bed0 (risada). 0.9x -> 1080x1440 em y=240 (= recorte da grade)."""
    foto = trio_foto().resize((1080, 1440), Image.LANCZOS)
    nitida = Image.new("RGBA", (W, H9), B.INK + (255,))
    # céu 0–240 = espelho vertical do topo da foto (contínuo na emenda, sem degrau)
    ceu = foto.crop((0, 0, 1080, 240)).transpose(Image.FLIP_TOP_BOTTOM)
    nitida.alpha_composite(ceu, (0, 0))
    nitida.alpha_composite(foto, (0, 240))
    # base 1680–1920 = espelho vertical da base da foto (rodada 3: sem degrau p/ INK chapado)
    chao = foto.crop((0, 1440 - 240, 1080, 1440)).transpose(Image.FLIP_TOP_BOTTOM)
    nitida.alpha_composite(chao, (0, 1680))
    img = suaviza_topo(nitida, 180, 300)          # emenda do céu
    img.alpha_composite(veu(img.size, 0, 180, 620, 0))
    img = fade_base(img, corte=(900, 1390, 1780), alfas=(0, 185, 250), borrao=(1300, 1700))
    # topo: tudo dentro da grade (topo das letras ≥ y300); cabeça do Yuri em y≈553
    texto(img, 540, 352, "DE DIA, RISADA.", B.DIN, 100, B.WHITE)
    texto(img, 540, 452, "À NOITE, OURO.", B.DIN, 100, B.GOLD)
    # base: bloco subiu (era 1346/1474/1548) p/ deixar 1400–1750 livre de texto
    texto(img, 540, 1145, "14.79", B.IMPACT, 170, B.WHITE, larg_max=440)
    texto(img, 540, 1268, "FRAME RUNNING T72 · BRASIL", B.DIN, 44, B.WHITE)
    pilula(img, 540, 1345, "CALI · COLÔMBIA", B.DIN, 52)
    salvar(img, os.path.join(OUT_CAPAS, "03_trio.jpg"))


# ================================================================ CARROSSEL 4:5
BASE45 = H45 - B.SAFE_BOT["4x5"]      # 1276


def slide_video(t, x, n, nome, titulo, sub, cy_tit=150, **kw):
    img = janela(t, x, **kw)
    img.alpha_composite(veu(img.size, 0, 200, 470, 0))
    img.alpha_composite(veu(img.size, 1040, 0, BASE45, 190))
    if titulo[0].isdigit():
        texto(img, 540, cy_tit + 30, titulo, B.IMPACT, 200, B.GOLD)
    else:
        texto(img, 540, cy_tit, titulo, B.DIN, 110, B.WHITE)
    texto(img, 540, 1215, sub, B.BOLD, 40, B.WHITE, larg_max=900)
    salvar(img, os.path.join(OUT_CAR, f"{n:02d}_{nome}.jpg"))


def slide01():
    # rodada 2: heroi_cali (foto de tela, placas duplicadas, peito) saiu. Foto do trio
    # 370b2af2 (todos olhando p/ câmera, nítida). Texto não diz que é a corrida.
    foto = trio_foto(TRIO_B).resize((1080, 1440), Image.LANCZOS).crop((0, 70, 1080, 1420))
    img = foto.copy()
    img.alpha_composite(veu(img.size, 0, 185, 430, 0))
    img.alpha_composite(veu(img.size, 950, 0, BASE45, 225))
    texto(img, 540, 150, "OURO EM CALI", B.DIN, 130, B.GOLD)
    texto(img, 540, 1110, "14.79", B.IMPACT, 170, B.WHITE, larg_max=440)
    pilula(img, 540, 1225, "1º LUGAR · FRAME RUNNING T72", B.DIN, 50)
    salvar(img, os.path.join(OUT_CAR, "01_ouro-em-cali.jpg"))


def slide06():
    """Print oficial: sem os números de peito e sem os nomes dos outros dois."""
    p = Image.open(PRINT).convert("RGB")          # 2290x544
    d = ImageDraw.Draw(p)
    # números de peito (630/177/175) — coluna inteira
    d.rectangle([0, 60, 135, 290], fill=(255, 255, 255))
    # nomes das linhas 2 e 3 (atletas de terceiros)
    for y0, y1 in ((152, 222), (222, 290)):     # uma faixa clara por linha, sem canto pesado
        d.rectangle([150, y0 + 8, 860, y1 - 8], fill=(0xE6, 0xE6, 0xE6))
    # rodada 3: restos de descendentes logo abaixo da faixa da linha 3 -> branco
    d.rectangle([150, 282, 860, 299], fill=(255, 255, 255))
    p = p.crop((0, 50, 2290, 300))                  # só as 3 linhas
    p = p.resize((960, int(250 * 960 / 2290)), Image.LANCZOS)
    img = B.fundo_escuro((W, H45)).convert("RGBA")
    texto(img, 540, 250, "O RESULTADO OFICIAL", B.DIN, 110, B.WHITE)
    texto(img, 540, 350, "FRAME RUNNING T72 · CALI · COLÔMBIA", B.DIN, 44, B.GOLD)
    card = Image.new("RGBA", (p.width + 40, p.height + 40), (255, 255, 255, 255))
    card.paste(p, (20, 20))
    cy = 560
    img.alpha_composite(card, ((W - card.width) // 2, cy - card.height // 2))
    # destaque da linha do Yuri
    y_linha = cy - card.height // 2 + 20 + int((95 - 50) * 960 / 2290)
    ImageDraw.Draw(img).rectangle([60 - 14, y_linha - 26, 60 - 6, y_linha + 26], fill=B.GREEN)
    texto(img, 540, 800, "14.79", B.IMPACT, 220, B.GOLD)
    pilula(img, 540, 985, "1º LUGAR · BRASIL", B.DIN, 62)
    texto(img, 540, 1240, "Fonte: resultado oficial", B.REG, 26, B.GRAY, sombra=False)
    salvar(img, os.path.join(OUT_CAR, "06_resultado-oficial.jpg"))


def slide07():
    """Rodada 4: fecha o carrossel com heroi_cali (a melhor imagem do acervo, 4K),
    recorte fechado — o Yuri ocupa ~780px de altura no 1350. Peito borrado."""
    img = heroi_base((W, H45), alt_yuri=780, y_cabeca=320)
    img = suaviza_topo(img, 150, 300)
    img.alpha_composite(veu(img.size, 0, 200, 470, 0))
    img.alpha_composite(veu(img.size, 1000, 0, BASE45, 215))
    texto(img, 540, 150, "O BRASIL NO TOPO", B.DIN, 116, B.WHITE)
    texto(img, 540, 250, "CALI · COLÔMBIA", B.DIN, 48, B.GOLD)
    texto(img, 540, 1118, "Salva, compartilha e segue", B.BOLD, 40, B.WHITE)
    pilula(img, 540, 1205, "@yuri_caball", B.BOLD, 58)
    salvar(img, os.path.join(OUT_CAR, "07_o-brasil-no-topo.jpg"))


def main():
    capa01()
    capa02()
    capa03()
    slide01()
    # tempos do SRC (conteúdo 698px; X = coordenada dentro dele)
    slide_video(3.0, 391, 2, "bloco-de-saida", "BLOCO DE SAÍDA", "Cali · Colômbia, noite de 17 de setembro.")
    slide_video(17.4, 100, 3, "largou", "LARGOU!", "O frame verde sai forte.")
    # rodada 4: era t=23.0 em plano aberto (Yuri com 185px). Agora o instante em que
    # a câmera está mais perto (27.9) e recorte 272x340 => 3,97x: Yuri com ~535px.
    slide_video(27.9, 236, 4, "frame-verde-na-frente", "FRAME VERDE NA FRENTE",
                "Curva e reta com o Brasil liderando.", w=272, h=340, y=44, nitidez=0.95)
    slide_video(29.95, 260, 5, "14-79", "14.79", "Cruzou a linha em primeiro.")
    slide06()
    slide07()


if __name__ == "__main__":
    main()
