#!/usr/bin/env python3
"""Construtores de peças: carrossel, pôsteres e reel.

Cada peça é descrita por um dicionário na ficha do evento (eventos/*.json).
Nada aqui conhece um evento específico — só tipos de layout.
"""
import os
import subprocess
from PIL import Image, ImageDraw

from . import brand as B

FPS = 30


# =====================================================================
# blocos de layout reutilizados por carrossel e pôster
# =====================================================================
def _bloco_manchete(img, ev, fmt, c, escala=1.0):
    """kicker / palavra forte / palavra em pincelada / filete / linha de apoio.
    Empilha de baixo para cima: mede antes de desenhar, nunca toca o rodapé."""
    W, H = img.size
    base = B.base_bloco(H, fmt, escala, ev)
    hs = B.palavra_script(img, c["l2"], 0, 0, 180, escala, medir=True)
    altura = (64 + 118 + 42 + 24 + 56) * escala + hs
    y = base - altura
    d = ImageDraw.Draw(img)
    if c.get("kicker"):
        d.text((60 * escala, y), c["kicker"], font=B.fonte(B.DIN, 54, escala),
               fill=B.GOLD, anchor="lt")
    y += 64 * escala
    d.text((62 * escala, y), c["l1"], font=B.fonte(B.DIN, 108, escala),
           fill=B.WHITE, anchor="lt")
    y += 118 * escala
    B.palavra_script(img, c["l2"], int(54 * escala), int(y), 180, escala)
    y += hs + 42 * escala          # folga p/ os descendentes da Brush Script
    d = ImageDraw.Draw(img)
    d.line([(66 * escala, y), (66 * escala + 340 * escala, y)],
           fill=B.GOLD, width=int(5 * escala))
    y += 24 * escala
    d.text((66 * escala, y), c["sub"], font=B.fonte(B.DIN, 52, escala),
           fill=B.WHITE, anchor="lt")


def _bloco_frase(img, ev, fmt, c, escala=1.0):
    """Frase em linhas grandes, última em dourado."""
    W, H = img.size
    base = B.base_bloco(H, fmt, escala, ev)
    linhas = c["linhas"]
    d = ImageDraw.Draw(img)
    y = base - 96 * escala * len(linhas) - (58 * escala if c.get("sub") else 0)
    for i, ln in enumerate(linhas):
        cor = B.GOLD if i == len(linhas) - 1 else B.WHITE
        d.text((60 * escala, y), ln, font=B.fonte(B.DIN, 92, escala), fill=cor, anchor="lt")
        y += 96 * escala
    if c.get("sub"):
        d.text((62 * escala, y + 12 * escala), c["sub"],
               font=B.fonte(B.REG, 32, escala), fill=B.GRAY, anchor="lt")


def _bloco_numero(img, ev, fmt, c, escala=1.0, cy=None):
    """Tempo gigante + 1º lugar + selo de recorde."""
    W, H = img.size
    if cy is None:
        cy = H * (0.60 if fmt == "4x5" else 0.58)
    d = ImageDraw.Draw(img)
    d.text((W // 2, cy - 190 * escala), c["prova"], font=B.fonte(B.DIN, 62, escala),
           fill=B.GOLD, anchor="mm")
    d.text((W // 2, cy), c["tempo"], font=B.fonte(B.IMPACT, 210, escala),
           fill=B.WHITE, anchor="mm", stroke_width=int(8 * escala), stroke_fill=(0, 0, 0))
    B.pilula(d, W // 2, cy + 130 * escala, c.get("posicao", "1º LUGAR"),
             B.fonte(B.DIN, 58, escala), escala, pad=(38, 16))
    d.text((W // 2, cy + 250 * escala), c["selo"], font=B.fonte(B.DIN, 74, escala),
           fill=B.GOLD, anchor="mm")


def _bloco_espelho(img, ev, fmt, c, escala=1.0):
    """Peça-espelho: a marca do parceiro em primeiro plano, o atleta em segundo.

    É a arte que o PATROCINADOR posta no perfil dele — por isso a hierarquia
    inverte. Ver estrategia/04-PATROCINIO.md §3.

    Campos: marca{logo,altura,inverter} · l1 (chamada) · l2 (nome em pincelada)
    · sub (o fato). A faixa de apoiadores não entra aqui: nesta peça a marca já
    é o assunto.
    """
    W, H = img.size
    base = B.base_bloco(H, fmt, escala)      # sem ev de propósito — sem faixa
    m = c.get("marca") or {}
    palavra = c.get("l2") or "Yuri Costa"

    hs = B.palavra_script(img, palavra, 0, 0, 150, escala, medir=True)
    h_l1, folga, h_sub = 62 * escala, 44 * escala, 54 * escala
    y = base - (h_l1 + hs + folga + h_sub)

    if m.get("logo"):
        caminho = m["logo"]
        if not os.path.isabs(caminho):
            caminho = os.path.join(ev.get("_raiz", ""), caminho)
        logo = B.carrega_logo(caminho, m.get("altura", 130) * escala,
                              m.get("inverter", True))
        img.alpha_composite(logo, ((W - logo.width) // 2,
                                   int(y - logo.height - 62 * escala)))

    d = ImageDraw.Draw(img)
    d.text((W // 2, y), c.get("l1", "ORGULHO DE APOIAR"),
           font=B.fonte(B.DIN, 54, escala), fill=B.WHITE, anchor="mt")
    y += h_l1
    B.palavra_script(img, palavra, 0, int(y), 150, escala, centrado=True)
    y += hs + folga                # folga p/ os descendentes da Brush Script
    d = ImageDraw.Draw(img)
    d.line([(W // 2 - 200 * escala, y), (W // 2 + 200 * escala, y)],
           fill=B.GOLD, width=int(4 * escala))
    y += 20 * escala
    if c.get("sub"):
        d.text((W // 2, y), c["sub"], font=B.fonte(B.DIN, 44, escala),
               fill=B.GOLD, anchor="mt")


def _superficie(ev, fmt, c, escala=1.0):
    """Foto full-bleed ou fundo escuro, conforme a peça pedir."""
    size = tuple(int(v * escala) for v in B.FORMATOS[fmt])
    if c.get("foto"):
        corte = c.get("corte", {}).get(fmt, c.get("corte_padrao", 0.15)) \
            if isinstance(c.get("corte"), dict) else c.get("corte", 0.15)
        img = B.fundo_foto(os.path.join(ev["_src"], c["foto"]), size,
                           corte, c.get("escurecer", 0.40))
        # véu: o padrão serve para a maioria; cada peça pode calibrar o seu.
        forte = c.get("estilo") == "numero"
        img.alpha_composite(B.gradiente(
            size, invertido=True, forca=c.get("veu_topo", 180)))
        img.alpha_composite(B.gradiente(
            size,
            inicio=c.get("veu_inicio", -0.30 if forte else 0.10),
            potencia=c.get("veu_potencia", 1.4 if forte else 1.8),
            forca=c.get("veu_forca", 200 if forte else 250)))
        return img
    return B.fundo_escuro(size, escala)


# =====================================================================
# CARROSSEL 4:5
# =====================================================================
def carrossel(ev, saida):
    os.makedirs(saida, exist_ok=True)
    feitos = []
    for i, c in enumerate(ev["pecas"]["carrossel"], 1):
        fmt = "4x5"
        img = _superficie(ev, fmt, c)
        tipo = c["tipo"]
        W, H = img.size

        if tipo == "manchete":
            _bloco_manchete(img, ev, fmt, c)
        elif tipo == "frase":
            _bloco_frase(img, ev, fmt, c)
        elif tipo == "numero":
            d = ImageDraw.Draw(img)
            B.pilula_vazada(d, W // 2, 300, c["prova"], B.fonte(B.DIN, 46))
            B.palavra_script(img, "Ouro", 0, 360, 150, centrado=True)
            d = ImageDraw.Draw(img)
            d.text((W // 2, 640), c["tempo"], font=B.fonte(B.IMPACT, 220 if len(c["tempo"]) <= 5 else 200),
                   fill=B.WHITE, anchor="mm", stroke_width=7, stroke_fill=(0, 0, 0))
            B.pilula(d, W // 2, 810, c.get("posicao", "1º LUGAR"), B.fonte(B.DIN, 62))
            d.text((W // 2, 950), c["selo"], font=B.fonte(B.DIN, 76), fill=B.GOLD, anchor="mm")
            d.text((W // 2, 1020), c.get("nota", ""), font=B.fonte(B.REG, 30), fill=B.GRAY, anchor="mm")
            d.line([(W // 2 - 190, 1078), (W // 2 + 190, 1078)], fill=B.GOLD, width=4)
            d.text((W // 2, 1130), c.get("rodape", ""), font=B.fonte(B.REG, 26), fill=B.DIM, anchor="mm")
        elif tipo == "resumo":
            d = ImageDraw.Draw(img)
            d.text((W // 2, 300), c["l1"], font=B.fonte(B.DIN, 118), fill=B.WHITE, anchor="mm")
            d.text((W // 2, 392), c["l2"], font=B.fonte(B.DIN, 74), fill=B.GOLD, anchor="mm")
            d.line([(W // 2 - 230, 458), (W // 2 + 230, 458)], fill=B.GOLD, width=4)
            provas = ev["provas"][:2]
            for cx, p in zip((300, 780), provas):
                d.text((cx, 560), p["curto"], font=B.fonte(B.DIN, 74), fill=B.GOLD, anchor="mm")
                d.text((cx, 668), p["tempo"], font=B.fonte(B.IMPACT, 92), fill=B.WHITE,
                       anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
                B.pilula(d, cx, 764, p["posicao"], B.fonte(B.DIN, 40), pad=(28, 12))
                for j, ln in enumerate(p["selo"].split()):
                    d.text((cx, 836 + j * 40), ln, font=B.fonte(B.DIN, 38), fill=B.GOLD, anchor="mm")
            d.line([(540, 540), (540, 880)], fill=(70, 80, 95), width=3)
            d.text((W // 2, 980), c["ficha"], font=B.fonte(B.DIN, 52), fill=B.WHITE, anchor="mm")
            d.text((W // 2, 1040), c["ficha2"], font=B.fonte(B.REG, 30), fill=B.GRAY, anchor="mm")
        elif tipo == "espelho":
            _bloco_espelho(img, ev, fmt, c)
        elif tipo == "cta":
            d = ImageDraw.Draw(img)
            d.text((W // 2, 470), c["l1"], font=B.fonte(B.DIN, 150), fill=B.GOLD,
                   anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))
            d.text((W // 2, 600), c["sub"], font=B.fonte(B.REG, 46), fill=B.WHITE, anchor="mm")
            B.pilula(d, W // 2, 730, ev["atleta"]["handle"], B.fonte(B.BOLD, 62), pad=(52, 22))
            d.line([(W // 2 - 250, 856), (W // 2 + 250, 856)], fill=(70, 80, 95), width=3)
            for j, ln in enumerate(ev["evento"].split(" · ")):
                d.text((W // 2, 920 + j * 50), ln, font=B.fonte(B.DIN, 48), fill=B.WHITE, anchor="mm")
            d.text((W // 2, 1040), ev["local"], font=B.fonte(B.REG, 30), fill=B.GRAY, anchor="mm")
        else:
            raise ValueError(f"tipo de card desconhecido: {tipo}")

        B.moldura(img, ev, fmt, marcas=(tipo != "espelho"))
        p = os.path.join(saida, f"{i:02d}_{c['nome']}.jpg")
        img.convert("RGB").save(p, quality=95)
        feitos.append(p)
        print("  ✓", os.path.basename(p))
    return feitos


# =====================================================================
# PÔSTERES (todos os formatos pedidos)
# =====================================================================
def posters(ev, saida):
    os.makedirs(saida, exist_ok=True)
    feitos = []
    for c in ev["pecas"]["posters"]:
        for fmt in c.get("formatos", ["4x5", "9x16"]):
            img = _superficie(ev, fmt, c)
            if c["estilo"] == "manchete":
                _bloco_manchete(img, ev, fmt, c)
            elif c["estilo"] == "frase":
                _bloco_frase(img, ev, fmt, c)
            elif c["estilo"] == "numero":
                _bloco_numero(img, ev, fmt, c)
            elif c["estilo"] == "espelho":
                _bloco_espelho(img, ev, fmt, c)
            else:
                raise ValueError(f"estilo de pôster desconhecido: {c['estilo']}")
            B.moldura(img, ev, fmt, marcas=(c["estilo"] != "espelho"))
            p = os.path.join(saida, f"{c['nome']}_{fmt}.jpg")
            img.convert("RGB").save(p, quality=94)
            feitos.append(p)
            print("  ✓", os.path.basename(p))
    return feitos


# =====================================================================
# REEL 9:16
# =====================================================================
ESCALA_CARTELA = 1.5     # cartelas renderizadas maiores p/ o Ken Burns não borrar


def _cartela_reel(ev, c):
    esc = ESCALA_CARTELA
    W, H = int(1080 * esc), int(1920 * esc)
    img = B.fundo_escuro((W, H), esc)
    d = ImageDraw.Draw(img)
    if c["tipo"] == "numero":
        d.text((W // 2, 560 * esc), c["prova"], font=B.fonte(B.DIN, 92, esc),
               fill=B.GOLD, anchor="mm")
        B.palavra_script(img, "Ouro", 0, int(730 * esc - 110 * esc), 150, esc, centrado=True)
        d = ImageDraw.Draw(img)
        d.text((W // 2, 1020 * esc), c["tempo"], font=B.fonte(B.IMPACT, 210, esc),
               fill=B.WHITE, anchor="mm", stroke_width=int(7 * esc), stroke_fill=(0, 0, 0))
        B.pilula(d, W // 2, 1210 * esc, c.get("posicao", "1º LUGAR"), B.fonte(B.DIN, 64, esc), esc)
        d.text((W // 2, 1370 * esc), c["selo"], font=B.fonte(B.DIN, 82, esc), fill=B.GOLD, anchor="mm")
        d.text((W // 2, 1450 * esc), c.get("nota", ""), font=B.fonte(B.REG, 32, esc),
               fill=B.GRAY, anchor="mm")
    elif c["tipo"] == "resumo":
        d.text((W // 2, 620 * esc), c["l1"], font=B.fonte(B.DIN, 148, esc), fill=B.WHITE, anchor="mm")
        d.text((W // 2, 750 * esc), c["l2"], font=B.fonte(B.DIN, 88, esc), fill=B.GOLD, anchor="mm")
        d.line([(W * .18, 840 * esc), (W * .82, 840 * esc)], fill=B.GOLD, width=int(5 * esc))
        for cx, p in zip((W * .28, W * .72), ev["provas"][:2]):
            d.text((cx, 960 * esc), p["curto"], font=B.fonte(B.DIN, 82, esc), fill=B.GOLD, anchor="mm")
            d.text((cx, 1090 * esc), p["tempo"], font=B.fonte(B.IMPACT, 96, esc), fill=B.WHITE,
                   anchor="mm", stroke_width=int(4 * esc), stroke_fill=(0, 0, 0))
            B.pilula(d, cx, 1200 * esc, p["posicao"], B.fonte(B.DIN, 42, esc), esc, pad=(26, 11))
            d.text((cx, 1290 * esc), p["selo_curto"], font=B.fonte(B.DIN, 40, esc),
                   fill=B.GOLD, anchor="mm")
        d.line([(W * .5, 920 * esc), (W * .5, 1320 * esc)], fill=(70, 80, 95), width=int(3 * esc))
        d.text((W // 2, 1440 * esc), c["ficha"], font=B.fonte(B.DIN, 58, esc), fill=B.WHITE, anchor="mm")
        d.text((W // 2, 1505 * esc), c["ficha2"], font=B.fonte(B.REG, 32, esc), fill=B.GRAY, anchor="mm")
    elif c["tipo"] == "cta":
        d.text((W // 2, 760 * esc), c["l1"], font=B.fonte(B.DIN, 190, esc), fill=B.GOLD,
               anchor="mm", stroke_width=int(6 * esc), stroke_fill=(0, 0, 0))
        d.text((W // 2, 930 * esc), c["sub"], font=B.fonte(B.REG, 50, esc), fill=B.WHITE, anchor="mm")
        B.pilula(d, W // 2, 1120 * esc, ev["atleta"]["handle"], B.fonte(B.BOLD, 70, esc), esc, pad=(54, 24))
        d.line([(W * .22, 1290 * esc), (W * .78, 1290 * esc)], fill=(70, 80, 95), width=int(3 * esc))
        for j, ln in enumerate(ev["evento"].split(" · ")):
            d.text((W // 2, (1380 + j * 65) * esc), ln, font=B.fonte(B.DIN, 56, esc),
                   fill=B.WHITE, anchor="mm")
        d.text((W // 2, 1520 * esc), ev["local"], font=B.fonte(B.REG, 32, esc), fill=B.GRAY, anchor="mm")
    B.moldura(img, ev, "9x16", esc, rodape=False)
    d = ImageDraw.Draw(img)
    if c["tipo"] != "cta":
        d.text((W // 2, 1810 * esc), ev["atleta"]["handle"], font=B.fonte(B.BOLD, 44, esc),
               fill=B.WHITE, anchor="mm", stroke_width=int(4 * esc), stroke_fill=(0, 0, 0))
    return img


def _overlay_reel(ev, c):
    """Camada transparente que vai por cima da filmagem."""
    W, H = 1080, 1920
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    img.alpha_composite(B.gradiente((W, H), invertido=True, forca=165))
    img.alpha_composite(B.gradiente((W, H), inicio=0.05, potencia=1.9, forca=235))
    d = ImageDraw.Draw(img)
    if c.get("kicker"):
        d.text((W // 2, 1235), c["kicker"], font=B.fonte(B.DIN, 46), fill=B.GOLD, anchor="mm")
    if c.get("l1"):
        d.text((W // 2, 1350), c["l1"], font=B.fonte(B.DIN, 120), fill=B.WHITE, anchor="mm",
               stroke_width=4, stroke_fill=(0, 0, 0))
    if c.get("l2"):
        h = B.palavra_script(img, c["l2"], 0, 0, 165, medir=True)
        B.palavra_script(img, c["l2"], 0, int(1500 - h / 2), 165, centrado=True)
    B.moldura(img, ev, "9x16", rodape=False)
    d = ImageDraw.Draw(img)
    d.text((W // 2, 1810), ev["atleta"]["handle"], font=B.fonte(B.BOLD, 44), fill=B.WHITE,
           anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
    return img


def _duracao(caminho):
    """Duração real de um arquivo, em segundos."""
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0:nk=1", caminho],
        capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


def reel(ev, saida, tmp):
    cfg = ev["pecas"]["reel"]
    os.makedirs(saida, exist_ok=True)
    os.makedirs(tmp, exist_ok=True)
    footage = os.path.join(ev["_raiz"], cfg["footage"]) if cfg.get("footage") else None

    segs = []
    for i, c in enumerate(cfg["cenas"]):
        seg = os.path.join(tmp, f"s{i:02d}.mp4")
        dur = c["dur"]
        if c["fonte"] == "video":
            # A cena pode trazer o próprio arquivo — é o que permite montar um
            # mosaico de depoimentos, cada um gravado por uma pessoa. Sem
            # "arquivo", cai no footage único da ficha, como sempre foi.
            fonte_video = (os.path.join(ev["_raiz"], c["arquivo"])
                           if c.get("arquivo") else footage)
            if not fonte_video:
                raise ValueError(
                    f'cena {i}: fonte "video" sem arquivo. Defina "arquivo" na '
                    f'cena ou "footage" no bloco reel da ficha.')
            ov = os.path.join(tmp, f"ov{i:02d}.png")
            _overlay_reel(ev, c).save(ov)
            subprocess.run([
                "ffmpeg", "-v", "error", "-y", "-ss", str(c.get("t", 0)), "-i", fonte_video, "-i", ov,
                "-t", str(dur), "-filter_complex",
                "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,"
                f"crop=1080:1920,fps={FPS}[v];[v][1:v]overlay=0:0",
                "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", str(FPS), seg], check=True)
            rotulo = os.path.basename(fonte_video) if c.get("arquivo") else "filmagem"
            print(f"  ✓ cena {i} — {rotulo} t={c.get('t', 0)}s ({dur}s)")
        else:
            png = os.path.join(tmp, f"c{i:02d}.png")
            _cartela_reel(ev, c).convert("RGB").save(png)
            n = int(dur * FPS)
            z = (f"zoompan=z='1.02+0.035*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
                 f":d={n}:s=1080x1920:fps={FPS}")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", png,
                            "-vf", z, "-t", str(dur), "-an", "-c:v", "libx264",
                            "-pix_fmt", "yuv420p", "-r", str(FPS), seg], check=True)
            print(f"  ✓ cena {i} — cartela ({dur}s)")
        # A duração real pode ser menor que a pedida: basta o trecho pedido
        # passar do fim do arquivo. Se o crossfade seguinte for calculado pela
        # duração pedida, o offset cai fora do vídeo e o ffmpeg trunca a
        # montagem inteira em silêncio — some tudo depois da primeira emenda.
        real = _duracao(seg)
        if real and abs(real - dur) > 0.12:
            print(f"      ⚠ cena {i}: pedido {dur}s, disponível {real:.1f}s — "
                  f"usando {real:.1f}s")
        segs.append((seg, real or dur))

    XF = cfg.get("crossfade", 0.35)
    cur, acc = segs[0]
    for i, (seg, dur) in enumerate(segs[1:], 1):
        nxt = os.path.join(tmp, f"_x{i}.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", cur, "-i", seg, "-filter_complex",
                        f"[0][1]xfade=transition=fade:duration={XF}:offset={acc - XF:.3f}",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", str(FPS), nxt], check=True)
        cur, acc = nxt, acc + dur - XF

    final = os.path.join(saida, cfg.get("nome", "REEL") + "_9x16.mp4")
    aud = cfg.get("audio")
    if aud and footage:
        subprocess.run([
            "ffmpeg", "-v", "error", "-y", "-i", cur, "-ss", str(aud["t"]), "-i", footage,
            "-filter_complex",
            f"[1:a]atrim=0:{acc},asetpts=PTS-STARTPTS,volume={aud.get('volume', 0.85)},"
            f"afade=t=in:st=0:d=0.8,afade=t=out:st={acc - 1.2:.2f}:d=1.2[a]",
            "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "slow", "-crf", "19",
            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
            "-movflags", "+faststart", "-t", str(acc), final], check=True)
    else:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", cur, "-c:v", "libx264",
                        "-preset", "slow", "-crf", "19", "-pix_fmt", "yuv420p",
                        "-movflags", "+faststart", final], check=True)
    print(f"  ✓ {os.path.basename(final)} ({acc:.1f}s)")
    return [final]
