#!/usr/bin/env python3
"""R1 "41 DIAS" — a temporada em três provas (07/08 → 17/09), 11,5s.

Fontes: IMG_0261 (Meeting, reta final inédita), IMG_6075 (o vão abrindo),
ea2429 (chegada de Cali, tracking do molde). Números das fichas oficiais.
"""
import os

from engine import (RAIZ, TMP, Reel, camada_cartela, carrega, extrai, janela_zoom,
                    rampa)

M261 = os.path.join(RAIZ, "midia/2026-08-07-meeting-sp/_bruto/IMG_0261.MOV")
G6075 = os.path.join(RAIZ, "midia/2026-08-13-loterias-caixa-internacional/IMG_6075.MOV")
EA = os.path.join(RAIZ, "midia/2026-09-19/ea2429e8-4d5b-4a73-9d2b-77f7d24f25c0.MP4")
EA_CROP = "crop=698:384:77:0"
OUT = os.path.join(RAIZ, "saidas/2026-10-04-novos-reels/reels/01_41-dias_9x16.mp4")
BRANCO = ((255, 255, 255), 0.6)
DOURADO = ((255, 211, 0), 0.4)

# chegada de Cali: tracking medido no molde aprovado
CTR = [(28.5, 263), (29.0, 298), (29.3, 330), (29.6, 363), (29.95, 405)]
LARG = [(28.5, 307), (29.3, 307), (29.95, 250)]
CYV = [(28.5, 192), (29.3, 192), (29.95, 200)]


def main():
    r = Reel("r1", "A TEMPORADA · 2026", "FRAME RUNNING T72")
    c1 = camada_cartela({"tipo": "duas", "l1": "07/08 → 17/09:", "l2": "CINCO OUROS"})
    c2 = camada_cartela({"tipo": "duas", "l1": "13/08 · IBIRAPUERA:", "l2": "DOIS OUROS."})
    # a filmagem abaixo é dos 100m — a cartela nomeia os 100m (ficha 13/08)
    c2b = camada_cartela({"tipo": "numero", "l1": "14.75", "l2": "100M · T72"})
    c3 = camada_cartela({"tipo": "duas", "l1": "17/09 · CALI:", "l2": "MAIS UM OURO"})
    c4 = camada_cartela({"tipo": "numero", "l1": "14.79", "l2": "OURO"})
    c5 = camada_cartela({"tipo": "final", "l1": "41 DIAS · 5 OUROS", "l2": "@yuri_caball"})

    # 1) Meeting — reta final dos 400m (inédito): janela larga com pan
    fs = extrai(M261, 58.0, 61.25, os.path.join(TMP, "r1", "m261"),
                vf_extra="eq=contrast=1.06:saturation=1.08")[::2][:96]
    cx = [(58.0, 1850), (61.2, 2450)]
    for k, f in enumerate(fs):
        c = carrega(f)
        t = 58.0 + 2 * k / 60
        jan = janela_zoom(c, rampa(t, cx), 1150, 2100 - 200 * k / 95)
        r.salva(jan, c1, k=k)

    # 2) Loterias — o vão abrindo (4K120, janela 1750px com o pelotão atrás)
    fs = extrai(G6075, 13.5, 16.5, os.path.join(TMP, "r1", "g6075"),
                vf_extra="eq=contrast=1.05:saturation=1.08")[::4][:90]
    cx = [(13.5, 900), (16.4, 980)]
    for k, f in enumerate(fs):
        t = 13.5 + 4 * k / 120
        c = carrega(f)
        jan = janela_zoom(c, rampa(t, cx), 1800, 1750 - 150 * k / 89)
        r.salva(jan, c2 if k < 54 else c2b, k=k if k < 54 else k - 54,
                flash=BRANCO if k < 2 else None)

    # 3) Cali — chegada (tracking do molde), 0,5x no fim
    fs = extrai(EA, 28.50, 29.97, os.path.join(TMP, "r1", "ea"),
                crop=EA_CROP,
                vf_extra="eq=contrast=1.08:brightness=0.03:saturation=1.12:gamma=1.05,"
                         "colorbalance=rm=-0.03:bm=-0.02")
    seq = [(i, 28.5 + i / 60) for i in range(0, 66, 2)]
    seq += [(i, 28.5 + i / 60) for i in range(66, 87)]
    for k, (i, t) in enumerate(seq):
        c = carrega(fs[min(i, len(fs) - 1)])
        jan = janela_zoom(c, rampa(t, CTR), rampa(t, CYV), rampa(t, LARG))
        r.salva(jan, c3, k=k, flash=BRANCO if k < 2 else None)

    # 4) congelado 29.95 — punch 250→228, o número tem seu tempo
    cong = carrega(fs[min(87, len(fs) - 1)])
    for k in range(84):
        jan = janela_zoom(cong, 405, 200, 250 - 22 * k / 83)
        r.salva(jan, c4 if k < 36 else c5, k=k if k < 36 else k - 36,
                flash=DOURADO if k < 2 else None)

    r.exporta(OUT)


if __name__ == "__main__":
    main()
