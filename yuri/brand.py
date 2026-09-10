#!/usr/bin/env python3
"""Identidade visual do Yuri Costa — cores, fontes e primitivas de desenho.

Tudo que é aparência mora aqui. As peças (carrossel, pôster, reel) só compõem
estas primitivas, então mudar a marca num lugar muda em todas as peças.
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTES = os.path.join(RAIZ, "assets", "fonts")

# ---------- fontes ----------
# yuri_bold/reg foram vendorizados em assets/fonts (são Arial Bold / Arial).
# Nunca voltar a apontar para /tmp: some a cada reboot.
DIN = "/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf"
BRUSH = "/System/Library/Fonts/Supplemental/Brush Script.ttf"
IMPACT = "/System/Library/Fonts/Supplemental/Impact.ttf"
BOLD = os.path.join(FONTES, "yuri_bold.ttf")
REG = os.path.join(FONTES, "yuri_reg.ttf")

# ---------- cores ----------
GOLD = (255, 205, 4)
GOLD2 = (255, 223, 80)
GREEN = (0, 168, 89)
BLUE = (42, 92, 170)
WHITE = (255, 255, 255)
GRAY = (205, 210, 218)
DIM = (150, 158, 168)
INK = (8, 12, 20)

# ---------- formatos ----------
FORMATOS = {
    "4x5": (1080, 1350),    # feed
    "9x16": (1080, 1920),   # reel / story
    "1x1": (1080, 1080),    # grid
}
# margem inferior reservada: no 9:16 a UI do Story cobre a base
SAFE_BOT = {"4x5": 74, "9x16": 300, "1x1": 70}


def fonte(caminho, tam, escala=1.0):
    return ImageFont.truetype(caminho, int(tam * escala))


# ---------- gradientes e luz ----------
def gradiente(size, invertido=False, inicio=0.0, potencia=2.0, forca=245):
    """Véu escuro que desce (ou sobe, se invertido) — dá chão pro texto."""
    w, h = size
    rampa = np.linspace(1.0, -0.35, h) if invertido else np.linspace(inicio, 1.0, h)
    sh = np.zeros((h, w, 4), np.uint8)
    sh[..., 3] = (np.clip(rampa, 0, 1) ** potencia * forca)[:, None]
    return Image.fromarray(sh, "RGBA")


def radial(size, cx, cy, raio, cor, inner=1.0):
    w, h = size
    yy, xx = np.ogrid[:h, :w]
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / raio
    a = np.clip(inner - d, 0, 1) ** 1.6
    img = np.zeros((h, w, 4), np.uint8)
    img[..., 0], img[..., 1], img[..., 2] = cor
    img[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(img, "RGBA")


def sunburst(size, cx, cy, escala=1.0, n=44, cor=(255, 235, 150), forca=0.30):
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    R = max(size) * 1.4
    for i in range(n):
        a0 = (i / n) * 2 * np.pi
        a1 = a0 + (2 * np.pi / n) * 0.42
        d.polygon([(cx, cy),
                   (cx + R * np.cos(a0), cy + R * np.sin(a0)),
                   (cx + R * np.cos(a1), cy + R * np.sin(a1))], fill=cor + (255,))
    layer = layer.filter(ImageFilter.GaussianBlur(int(9 * escala)))
    layer.putalpha(layer.split()[3].point(lambda x: int(x * forca)))
    return layer


def fundo_escuro(size, escala=1.0):
    """Fundo de cartela: verde/azul/dourado + raios. Usado quando não há foto.

    As frações vêm do carrossel 4:5 original (1080x1350) — mantê-las é o que
    faz cartela de carrossel e de reel terem o mesmo fundo.
    """
    W, H = size
    bg = Image.new("RGBA", size, INK + (255,))
    bg.alpha_composite(radial(size, W * .7222, H * .2815, W * .6481, (0, 70, 40)))
    bg.alpha_composite(radial(size, W * .2037, H * .7852, W * .5741, (12, 30, 90)))
    bg.alpha_composite(radial(size, W * .5000, H * .3852, W * .4815, (110, 88, 0)))
    bg.alpha_composite(sunburst(size, W * .5, H * .3481, escala))
    bg.alpha_composite(radial(size, W * .5, H * .3481, W * .3148, (255, 200, 60), 0.9))
    return bg


# ---------- foto ----------
def fundo_foto(caminho, size, corte_topo=0.15, escurecer=0.40):
    """Foto full-bleed cortada no formato pedido.

    corte_topo: 0.0 = alinha no topo da foto, 1.0 = na base. Ajuste por foto —
    é o parâmetro que decide se a cabeça do atleta fica no quadro.
    """
    W, H = size
    im = Image.open(caminho).convert("RGB")
    tw = im.width
    th = int(tw * H / W)
    if th > im.height:
        th = im.height
        tw = int(th * W / H)
    topo = int((im.height - th) * corte_topo)
    esq = (im.width - tw) // 2
    im = im.crop((esq, topo, esq + tw, topo + th)).resize((W, H), Image.LANCZOS).convert("RGBA")
    im.alpha_composite(Image.new("RGBA", size, (5, 8, 14, int(255 * escurecer))))
    return im


# ---------- tipografia ----------
def pilula(d, cx, cy, texto, fnt, escala=1.0, pad=(38, 16), bg=GOLD, fg=INK):
    b = d.textbbox((0, 0), texto, font=fnt)
    w = (b[2] - b[0]) + pad[0] * 2 * escala
    h = (b[3] - b[1]) + pad[1] * 2 * escala
    d.rounded_rectangle([cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2],
                        radius=h // 2, fill=bg)
    d.text((cx, cy), texto, font=fnt, fill=fg, anchor="mm")
    return h


def pilula_vazada(d, cx, cy, texto, fnt, escala=1.0, pad=(34, 14), cor=GOLD, larg=3):
    b = d.textbbox((0, 0), texto, font=fnt)
    w = (b[2] - b[0]) + pad[0] * 2 * escala
    h = (b[3] - b[1]) + pad[1] * 2 * escala
    d.rounded_rectangle([cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2],
                        radius=h // 2, outline=cor, width=int(larg * escala))
    d.text((cx, cy), texto, font=fnt, fill=cor, anchor="mm")


def palavra_script(img, palavra, x, y, tam, escala=1.0, medir=False, centrado=False):
    """Palavra em pincelada dourada com sombra — o gesto da marca.

    medir=True devolve só a altura, para empilhar o bloco antes de desenhar.
    ATENÇÃO: a Brush Script tem descendentes longos; deixe ~40px de folga
    abaixo antes de desenhar um filete, ou a linha corta o rabo das letras.
    """
    caixa = (int(tam * 3.6 * escala), int(tam * 1.7 * escala))
    tmp = Image.new("L", caixa, 0)
    ImageDraw.Draw(tmp).text((10, 0), palavra, font=fonte(BRUSH, tam, escala), fill=255)
    if medir:
        bb = tmp.getbbox()
        return bb[3] - bb[1]
    g = np.zeros((caixa[1], caixa[0], 3), np.uint8)
    for c in range(3):
        g[..., c] = np.linspace(GOLD2[c], GOLD[c], caixa[1])[:, None]
    layer = Image.fromarray(g, "RGB").convert("RGBA")
    layer.putalpha(tmp)
    layer = layer.crop(layer.split()[3].getbbox())
    px = (img.width - layer.width) // 2 if centrado else x
    sh = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    sh.paste((0, 0, 0, 180), (0, 0), layer.split()[3])
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(int(7 * escala))), (px + 5, y + 6))
    img.alpha_composite(layer, (px, y))
    return layer.height


# ---------- logos de patrocinador ----------
def carrega_logo(caminho, altura, inverter=False):
    """PNG de logo redimensionado por altura, preservando proporção.

    inverter=True descarta a cor e pinta a silhueta de branco, usando só o alpha
    do arquivo. É o que salva logo escura sobre peça escura — que é o caso da
    maioria das peças aqui.
    """
    im = Image.open(caminho).convert("RGBA")
    alt = max(1, int(altura))
    larg = max(1, int(im.width * alt / im.height))
    im = im.resize((larg, alt), Image.LANCZOS)
    if inverter:
        chapa = Image.new("RGBA", im.size, WHITE + (255,))
        chapa.putalpha(im.split()[3])
        im = chapa
    return im


FOLGA_LOGOS = 48        # entre a faixa e o rodapé
ROTULO_LOGOS = 38       # espaço do rótulo "APOIO" acima da faixa


def _layout_logos(ev, W, escala=1.0):
    """Resolve as imagens e a largura da faixa. Devolve (peças, larg, maxh)."""
    patros = ev.get("patrocinadores") or []
    if not patros:
        return [], 0, 0
    raiz = ev.get("_raiz", "")
    gap = int(40 * escala)
    peças = []
    for p in patros:
        caminho = p["logo"]
        if not os.path.isabs(caminho):
            caminho = os.path.join(raiz, caminho)
        peças.append(carrega_logo(caminho, p.get("altura", 52) * escala,
                                  p.get("inverter", True)))
    # cabe na largura útil? se não, encolhe tudo proporcionalmente
    util = W - int(120 * escala)
    soma = sum(p.width for p in peças)
    larg = soma + gap * (len(peças) - 1)
    if larg > util:
        f = max(0.05, (util - gap * (len(peças) - 1)) / max(1, soma))
        peças = [p.resize((max(1, int(p.width * f)), max(1, int(p.height * f))),
                          Image.LANCZOS) for p in peças]
        larg = sum(p.width for p in peças) + gap * (len(peças) - 1)
    return peças, larg, max(p.height for p in peças)


def reserva_logos(ev, fmt, escala=1.0):
    """Altura que a faixa de logos ocupa — 0 se não houver patrocinador.

    Usada por base_bloco() para que o texto nunca invada a faixa.
    """
    if not (ev.get("patrocinadores") or []):
        return 0
    W = FORMATOS[fmt][0] * escala
    _, _, maxh = _layout_logos(ev, W, escala)
    return maxh + (FOLGA_LOGOS + ROTULO_LOGOS) * escala


def logos(img, ev, fmt, escala=1.0, rotulo="APOIO"):
    """Faixa de logos de patrocinador, acima do rodapé.

    Lê ev["patrocinadores"] = [{"logo": "...", "altura": 54, "inverter": true}].
    Caminho relativo resolve contra a raiz do projeto (ev["_raiz"]).
    Devolve a altura ocupada — 0 quando não há patrocinador.

    ATENÇÃO 9:16: a faixa fica ACIMA de SAFE_BOT, nunca dentro dos 300px que a
    UI do Story cobre.
    """
    W, H = img.size
    peças, larg, maxh = _layout_logos(ev, W, escala)
    if not peças:
        return 0
    gap = int(40 * escala)
    fundo = H - SAFE_BOT[fmt] * escala - FOLGA_LOGOS * escala   # acima do rodapé
    topo = int(fundo - maxh)
    x = (W - larg) // 2
    for p in peças:
        img.alpha_composite(p, (int(x), topo + (maxh - p.height) // 2))
        x += p.width + gap
    if rotulo:
        d = ImageDraw.Draw(img)
        d.text((W // 2, topo - int(14 * escala)), rotulo,
               font=fonte(DIN, 24, escala), fill=DIM, anchor="mb")
    return maxh + (FOLGA_LOGOS + ROTULO_LOGOS) * escala


# ---------- moldura ----------
def moldura(img, ev, fmt, escala=1.0, rodape=True, marcas=True):
    """Cabeçalho (evento/local) e rodapé (classe/handle) — comuns a toda peça.

    marcas=True desenha também a faixa de patrocinadores, quando a ficha do
    evento tiver o campo `patrocinadores`.
    """
    W, H = img.size
    d = ImageDraw.Draw(img)
    d.text((60 * escala, 62 * escala), ev["evento"], font=fonte(DIN, 30, escala),
           fill=GOLD, anchor="lt")
    d.text((60 * escala, 100 * escala), ev["local"], font=fonte(DIN, 27, escala),
           fill=(215, 220, 228), anchor="lt")
    if rodape:
        yb = H - SAFE_BOT[fmt] * escala
        d.text((60 * escala, yb), ev["atleta"]["classe"], font=fonte(DIN, 30, escala),
               fill=GOLD, anchor="lt")
        d.text((W - 58 * escala, yb - 2), ev["atleta"]["handle"],
               font=fonte(BOLD, 31, escala), fill=WHITE, anchor="ra")
    if marcas:
        logos(img, ev, fmt, escala)
    return d


def base_bloco(H, fmt, escala=1.0, ev=None):
    """Linha onde um bloco de texto inferior deve terminar sem tocar o rodapé.

    Passe `ev` para que a faixa de patrocinadores também seja respeitada — sem
    isso o texto desce por cima dos logos.
    """
    reserva = reserva_logos(ev, fmt, escala) if ev else 0
    return H - SAFE_BOT[fmt] * escala - 56 * escala - reserva
