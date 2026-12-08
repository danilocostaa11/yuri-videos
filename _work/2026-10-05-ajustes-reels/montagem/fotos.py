"""Fotos do trio (mesmo dia, não é a corrida) + máscaras do número de peito.

Cópia idêntica do fotos.py aprovado de _work/2026-10-04-novos-reels/montagem/.
Caixas herdadas do script aprovado (_work/2026-09-17-cali/v7/make_reel03.py),
medidas à mão nos arquivos 1200x1600.
"""
import os

from PIL import Image, ImageEnhance, ImageFilter

from engine import RAIZ

FOTOS = os.path.join(RAIZ, "midia/2026-09-19")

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


def cobre_peito(im, caixa, pad=10):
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
