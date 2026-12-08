#!/usr/bin/env python3
"""R3 "OS RECADOS" — os depoimentos antes de Cali até o ouro, 14,1s.

Os clipes VIDEO-* de 2026-cali-despedida são depoimentos em selfie do projeto
das cartas (documentado por scripts/recebe_depoimentos.py) — a cartela diz
exatamente isso ("ANTES DE CALI: OS RECADOS"), nada de festa/pista que a
imagem não prova. Fecho: a chegada de Cali e a foto do trio.
"""
import os

from engine import (RAIZ, TMP, Reel, camada_cartela, carrega, extrai, janela_foto,
                    janela_zoom, rampa)
from fotos import TRIO, carrega_foto

DEP10 = os.path.join(RAIZ, "midia/2026-cali-despedida/VIDEO-2026-09-10-16-49-16.mp4")
DEP11 = os.path.join(RAIZ, "midia/2026-cali-despedida/VIDEO-2026-09-11-12-59-05.mp4")
EA = os.path.join(RAIZ, "midia/2026-09-19/ea2429e8-4d5b-4a73-9d2b-77f7d24f25c0.MP4")
EA_CROP = "crop=698:384:77:0"
EA_EQ = ("eq=contrast=1.08:brightness=0.03:saturation=1.12:gamma=1.05,"
         "colorbalance=rm=-0.03:bm=-0.02")
OUT = os.path.join(RAIZ, "saidas/2026-10-04-novos-reels/reels/03_recados_9x16.mp4")
BRANCO = ((255, 255, 255), 0.6)
DOURADO = ((255, 211, 0), 0.4)

CTR = [(28.5, 263), (29.0, 298), (29.3, 330), (29.6, 363), (29.95, 405)]
LARG = [(28.5, 307), (29.3, 307), (29.95, 250)]
CYV = [(28.5, 192), (29.3, 192), (29.95, 200)]


def main():
    r = Reel("r3", "RUMO A CALI · 2026", "FRAME RUNNING T72")
    c1 = camada_cartela({"tipo": "duas", "l1": "ANTES DE CALI:", "l2": "OS RECADOS"})
    c1b = camada_cartela({"tipo": "duas", "l1": "ANTES DE CALI:", "l2": "MUITA GENTE"})
    c3 = camada_cartela({"tipo": "duas", "l1": "17.09:", "l2": "CALI."})
    c4 = camada_cartela({"tipo": "numero", "l1": "14.79", "l2": "OURO"})
    c5 = camada_cartela({"tipo": "final", "l1": "VIROU OURO.", "l2": "@yuri_caball"})

    # 1) recado 1 — depoimento em selfie (projeto das cartas), janela aberta
    fs = extrai(DEP10, 1.5, 7.5, os.path.join(TMP, "r3", "dep1"), fps_max=30)
    for k, f in enumerate(fs[::2][:84]):
        jan = janela_zoom(carrega(f), 340 + 30 * k / 83, 290, 660)
        r.salva(jan, c1, k=k)

    # 2) recado 2 — continuidade: só a 2ª linha troca (trecho falando/sorrindo)
    fs = extrai(DEP11, 0.5, 6.5, os.path.join(TMP, "r3", "dep2"), fps_max=30)
    for k, f in enumerate(fs[::2][:84]):
        jan = janela_zoom(carrega(f), 360 + 20 * k / 83, 330, 640)
        r.salva(jan, c1b, k=99, flash=BRANCO if k < 2 else None)

    # 3) 17.09 — estádio de Cali, plano aberto das raias (inédito)
    fs = extrai(EA, 6.0, 8.05, os.path.join(TMP, "r3", "ea1"), crop=EA_CROP,
                vf_extra=EA_EQ)[::2][:60]
    for k, f in enumerate(fs):
        jan = janela_zoom(carrega(f), 349 + 40 * k / 59, 192, 698 - 60 * k / 59)
        r.salva(jan, c3, k=k, flash=BRANCO if k < 2 else None)

    # 4) a chegada — tracking do molde, slow no fim, flash dourado
    fs = extrai(EA, 28.50, 29.97, os.path.join(TMP, "r3", "ea2"), crop=EA_CROP,
                vf_extra=EA_EQ)
    seq = [(i, 28.5 + i / 60) for i in range(0, 66, 2)]
    seq += [(i, 28.5 + i / 60) for i in range(66, 87)]
    for k, (i, t) in enumerate(seq):
        c = carrega(fs[min(i, len(fs) - 1)])
        jan = janela_zoom(c, rampa(t, CTR), rampa(t, CYV), rampa(t, LARG))
        r.salva(jan, c4, k=k, flash=DOURADO if k < 2 else None)

    # 5) fecho — congelado → foto do trio
    cong = carrega(fs[min(87, len(fs) - 1)])
    for k in range(30):
        jan = janela_zoom(cong, 405, 200, 250 - 12 * k / 29)
        r.salva(jan, None)
    im = carrega_foto(*TRIO[-1])
    for k in range(78):
        z = 1.0 + 0.08 * k / 77
        jan = janela_foto(im, z, (0.40, 0.42))
        r.salva(jan, c5, k=k, flash=BRANCO if k < 2 else None)

    r.exporta(OUT)


if __name__ == "__main__":
    main()
