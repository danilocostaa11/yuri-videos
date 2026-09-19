"""Capa 9:16 da vitória — reel Cali v5. Foto real do trio + tipografia."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
FONTS = "/docker/hermes/.fonts"
f_small = ImageFont.truetype(f"{FONTS}/Inter.ttf", 54)
f_mid = ImageFont.truetype(f"{FONTS}/Inter.ttf", 84)
f_big = ImageFont.truetype(f"{FONTS}/Inter.ttf", 120)
f_num = ImageFont.truetype(f"{FONTS}/Inter.ttf", 300)

img = Image.open(
    "/docker/hermes/projetos/yuri/yuri-videos/midia/2026-09-17-cali/4k/cali_12_trio_4k.jpg"
).convert("RGB")
# cover 1080x1920 com crop central
s = max(W / img.width, H / img.height)
img = img.resize((round(img.width * s) + 1, round(img.height * s) + 1))
x = (img.width - W) // 2
y = (img.height - H) // 2
img = img.crop((x, y, x + W, y + H))

# gradientes topo e base
ov = Image.new("L", (1, H), 0)
px = ov.load()
for i in range(H):
    t = i / H
    top = max(0, 1 - i / 620)            # escuro no topo
    bot = max(0, (i - (H - 980)) / 980)  # escuro na base
    px[0, i] = round(255 * min(1, top * 0.92 + bot * 0.96) ** 0.8)
grad = Image.new("RGB", (W, H), (4, 8, 4))
img = Image.composite(grad, img, ov.resize((W, H)))

d = ImageDraw.Draw(img)
YEL = (255, 214, 64)
WHT = (255, 255, 255)
GRN = (0, 200, 120)


def ct(y, text, font, fill):
    bb = d.textbbox((0, 0), text, font=font, stroke_width=0)
    d.text(((W - (bb[2] - bb[0])) / 2 - bb[0], y), text, font=font, fill=fill,
           stroke_width=3, stroke_fill=(0, 0, 0))


ct(150, "CALI  •  COLÔMBIA", f_small, YEL)
ct(230, "OURO NOS 100M", f_big, WHT)
ct(370, "FRAME RUNNING T72", f_mid, YEL)
ct(880, "14.79", f_num, WHT)
ct(1210, "YURI COSTA  •  PEITO 630", f_small, YEL)
# barra verde-amarela
d.rectangle([140, 1330, W - 140, 1342], fill=GRN)
d.rectangle([140, 1342, W - 140, 1350], fill=YEL)
ct(1390, "RUMO A LOS ANGELES 2028", f_small, WHT)
ct(1700, "@YURI_CABALL", f_mid, YEL)

img.save("/docker/hermes/projetos/yuri/yuri-videos/_work/2026-09-17-cali/v2/capa-vitoria.png")
print("ok", img.size)
