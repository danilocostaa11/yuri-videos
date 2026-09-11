#!/usr/bin/env python3
"""Cria os quadros verticais da abertura de Cali a partir de fotos reais."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps


ROOT = Path(__file__).resolve().parents[1]
OUT = Path("/tmp/kino-cali-20260911/intro-slides")
OUT_FINAL = Path("/tmp/kino-cali-20260911/final-slides")
W, H = 1080, 1920
FONT_BOLD = ROOT / "assets/fonts/yuri_bold.ttf"
FONT_REG = ROOT / "assets/fonts/yuri_reg.ttf"


def fonte(path: Path, size: int):
    return ImageFont.truetype(str(path), size)


def texto_com_sombra(draw, xy, texto, font, fill=(255, 255, 255, 255), anchor="mm"):
    x, y = xy
    draw.text((x + 4, y + 5), texto, font=font, fill=(0, 0, 0, 150), anchor=anchor)
    draw.text((x, y), texto, font=font, fill=fill, anchor=anchor)


def quadro(foto: Path, titulo: str = "", subtitulo: str = "", linha=True):
    img = Image.open(foto).convert("RGB")
    base = ImageOps.fit(img, (W, H), method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))
    base = base.convert("RGBA")
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pix = overlay.load()
    for y in range(H):
        alpha = int(150 * max(0, 1 - y / 620)) + int(70 * max(0, (y - 1250) / 670))
        alpha = max(0, min(160, alpha))
        for x in range(W):
            pix[x, y] = (8, 14, 32, alpha)
    base.alpha_composite(overlay)
    draw = ImageDraw.Draw(base)
    if titulo:
        texto_com_sombra(draw, (W // 2, 250), titulo, fonte(FONT_BOLD, 82))
    if subtitulo:
        texto_com_sombra(draw, (W // 2, 355), subtitulo, fonte(FONT_REG, 38), anchor="mm")
    if linha:
        draw.rectangle((70, H - 245, 1010, H - 241), fill=(255, 211, 0, 255))
    return base.convert("RGB")


def main():
    fontes = ROOT / "midia/2026-cali-despedida/intro/fontes"
    treino = ROOT / "midia/2026-08-07-meeting-sp"
    despedida = ROOT / "midia/2026-cali-despedida"
    convocacao = ROOT / "midia/2026-cali-convocacao"
    internacional = ROOT / "midia/2026-08-13-loterias-caixa-internacional"
    OUT.mkdir(parents=True, exist_ok=True)
    OUT_FINAL.mkdir(parents=True, exist_ok=True)
    cenas = [
        (despedida / "f799c94b-91c8-4d16-8a99-35e815b1f10c.JPG", "", ""),
        (despedida / "colom.jpg", "COLÔMBIA", "Grand Prix Cali"),
        (despedida / "colombia.jpg", "CALI, COLÔMBIA", "um novo desafio começa"),
        (fontes / "cali-skyline.jpg", "CALI, COLÔMBIA", "um novo desafio começa"),
        (fontes / "cali-centro.jpg", "RUMO A CALI", "a torcida vai com você"),
        (treino / "acao_t72.0.jpg", "TREINO E CAMINHO", "cada passada conta"),
        (prova / "IMG_5911.jpg", "VAI, YURI!", "o Brasil está na torcida"),
    ]
    for i, (foto, titulo, subtitulo) in enumerate(cenas, 1):
        quadro(foto, titulo, subtitulo).save(OUT / f"{i:02d}.jpg", quality=94)
    finais = [
        (convocacao / "heroi_yuri.jpg", "SONHAR", "nunca desistir"),
        (treino / "acao_t72.0.jpg", "", ""),
        (treino / "acao_t72.6.jpg", "", ""),
        (treino / "IMG_5911.jpg", "", ""),
        (internacional / "IMG_6077.jpg", "", ""),
        (internacional / "IMG_6078.jpg", "RUMO A CALI", "Yuri, o Brasil está com você"),
    ]
    for i, (foto, titulo, subtitulo) in enumerate(finais, 1):
        quadro(foto, titulo, subtitulo, linha=False).save(OUT_FINAL / f"{i:02d}.jpg", quality=94)
    print(f"{len(cenas)} quadros de abertura criados em {OUT}")
    print(f"{len(finais)} quadros de encerramento criados em {OUT_FINAL}")


if __name__ == "__main__":
    main()
