#!/usr/bin/env python3
"""Verificação dimensional de peças geradas — o que o olho deixa passar.

Checa três coisas em cada JPG de uma pasta:
  1. o formato bate com 1080x1350 (4:5) ou 1080x1920 (9:16);
  2. não há tipografia clara encostando nas bordas (sinal de texto cortado);
  3. no 9:16, os 300px inferiores estão livres — é onde a UI do Story cobre.

No 4:5 a base é margem de rodapé, não área coberta: ali só vale a regra de
borda. A reserva de 300px é exclusiva do 9:16.

Uso:
    python3 scripts/verifica_pecas.py saidas/<slug>/posters

Sai com código 1 se alguma peça reprovar, para poder entrar em automação.
"""
import glob
import os
import sys

import numpy as np
from PIL import Image

RESERVA_UI = {"9x16": 300}      # só o Story tem UI cobrindo a base
FORMATOS = {(1080, 1350): "4x5", (1080, 1920): "9x16"}
LIMITE_BORDA = 0.005      # fração de pixels claros na faixa de 10px da borda
LIMITE_BASE = 0.006       # idem, dentro da área reservada à UI


def verifica(caminho):
    im = Image.open(caminho)
    fmt = FORMATOS.get(im.size)
    if fmt is None:
        return False, f"formato inesperado {im.size[0]}x{im.size[1]}"
    a = np.asarray(im.convert("L"))
    H, _ = a.shape
    bordas = {
        "esquerda": (a[:, :10] > 215).mean(),
        "direita": (a[:, -10:] > 215).mean(),
        "topo": (a[:10, :] > 215).mean(),
        "base": (a[-10:, :] > 215).mean(),
    }
    falhas = [f"texto na borda {k}" for k, v in bordas.items() if v > LIMITE_BORDA]
    reserva = RESERVA_UI.get(fmt)
    if reserva and (a[H - reserva:, :] > 215).mean() > LIMITE_BASE:
        falhas.append(f"invade os {reserva}px da UI do Story")
    return (not falhas), "; ".join(falhas) or f"{fmt} limpo"


def main(pasta):
    arquivos = sorted(glob.glob(os.path.join(pasta, "*.jpg")))
    if not arquivos:
        print(f"nenhum .jpg em {pasta}")
        return 1
    reprovadas = 0
    for p in arquivos:
        ok, msg = verifica(p)
        if not ok:
            reprovadas += 1
        print(f"  {'ok ' if ok else 'X  '} {os.path.basename(p):26s} {msg}")
    print(f"\n{len(arquivos) - reprovadas}/{len(arquivos)} aprovadas")
    return 1 if reprovadas else 0


if __name__ == "__main__":
    alvo = sys.argv[1] if len(sys.argv) > 1 else "."
    sys.exit(main(alvo))
