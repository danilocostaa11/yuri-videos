"""Cria cartelas de encerramento com efeito de máquina de escrever."""

from pathlib import Path
import shutil

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps


ROOT = Path(__file__).resolve().parents[1]
TMP = Path("/tmp/kino-cali-20260911")
OUT = TMP / "text-final-frames"
W, H = 1080, 1920
FPS = 30
TYPE_SECONDS = 3.0
FONT = "/System/Library/Fonts/Supplemental/Courier New.ttf"
FONT_BOLD = "/System/Library/Fonts/Supplemental/Courier New Bold.ttf"


def font(path: str, size: int):
    return ImageFont.truetype(path, size)


def base_from(source: Path | None, blur: int = 0) -> Image.Image:
    if source:
        image = Image.open(source).convert("RGB")
        image = ImageOps.fit(image, (W, H), method=Image.Resampling.LANCZOS)
        if blur:
            image = image.filter(ImageFilter.GaussianBlur(blur))
    else:
        image = Image.new("RGB", (W, H), (7, 19, 38))
    image = image.convert("RGBA")
    overlay = Image.new("RGBA", (W, H), (4, 15, 32, 160 if source else 235))
    image.alpha_composite(overlay)
    return image


def draw_card(source: Path | None, text: str, visible: int, blur: int = 0):
    image = base_from(source, blur)
    draw = ImageDraw.Draw(image)
    gold = (255, 211, 0, 255)
    white = (248, 248, 244, 255)
    draw.rectangle((70, 210, 1010, 214), fill=gold)
    draw.text((70, 255), "CARTAS PARA CALI", font=font(FONT_BOLD, 28), fill=gold)

    partial = text[:visible]
    if visible < len(text):
        partial += "|"
    lines = partial.split("\n")
    title_font = font(FONT_BOLD, 68)
    line_height = 92
    total_height = line_height * len(lines)
    y = (H - total_height) // 2
    for line in lines:
        box = draw.textbbox((0, 0), line, font=title_font)
        x = (W - (box[2] - box[0])) // 2
        draw.text((x + 3, y + 3), line, font=title_font, fill=(0, 0, 0, 210))
        draw.text((x, y), line, font=title_font, fill=white)
        y += line_height

    draw.rectangle((70, H - 245, 1010, H - 241), fill=gold)
    return image.convert("RGB")


def make_frames(name: str, source: Path | None, text: str, seconds: float, blur: int = 0):
    folder = OUT / name
    folder.mkdir(parents=True, exist_ok=True)
    total = round(seconds * FPS)
    type_frames = round(TYPE_SECONDS * FPS)
    chars = len(text)
    for index in range(total):
        if index < type_frames - 1:
            visible = round(chars * index / (type_frames - 1))
        else:
            visible = chars
        draw_card(source, text, visible, blur).save(folder / f"{index:04d}.jpg", quality=92)
    return folder


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    last = TMP / "last-depo.jpg"
    make_frames("01-ponte", last, "DE CADA PALAVRA,\nUMA FORÇA.", 5.0, blur=7)
    make_frames("02-cada-abraco", None, "CADA ABRAÇO\nVIROU CORAGEM.", 4.5)
    make_frames("03-proximo-capitulo", None, "VAI COM FÉ, YURI.\nCALI É O PRÓXIMO\nCAPÍTULO.", 5.5)
    make_frames("04-brasil", None, "O BRASIL ESTÁ\nCOM VOCÊ.", 7.0)
    print(f"Cartelas criadas em {OUT}")


if __name__ == "__main__":
    main()
