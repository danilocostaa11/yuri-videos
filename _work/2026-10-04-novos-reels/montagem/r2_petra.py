#!/usr/bin/env python3
"""R2 "ISTO É UM PETRA" — educativo sobre o equipamento/modalidade, 14,6s.

Só o que a imagem mostra (3 rodas, sem pedal, suporte no peito) + o nome
documentado na ficha ("No Brasil, a gente chama de Petra") + classe T72.
"""
import os

from engine import (RAIZ, TMP, Reel, camada_cartela, carrega, extrai, janela_foto,
                    janela_zoom, rampa)
from fotos import TRIO, carrega_foto

EA = os.path.join(RAIZ, "midia/2026-09-19/ea2429e8-4d5b-4a73-9d2b-77f7d24f25c0.MP4")
EA_CROP = "crop=698:384:77:0"
EA_EQ = ("eq=contrast=1.08:brightness=0.03:saturation=1.12:gamma=1.05,"
         "colorbalance=rm=-0.03:bm=-0.02")
G6075 = os.path.join(RAIZ, "midia/2026-08-13-loterias-caixa-internacional/IMG_6075.MOV")
M261 = os.path.join(RAIZ, "midia/2026-08-07-meeting-sp/_bruto/IMG_0261.MOV")
OUT = os.path.join(RAIZ, "saidas/2026-10-04-novos-reels/reels/02_petra_9x16.mp4")
BRANCO = ((255, 255, 255), 0.6)


def main():
    r = Reel("r2", "FRAME RUNNING · T72", "O EQUIPAMENTO")
    c1 = camada_cartela({"tipo": "duas", "l1": "ISTO É UM", "l2": "PETRA."})
    c2 = camada_cartela({"tipo": "duas", "l1": "NO MUNDO,", "l2": "FRAME RUNNING."})
    c3 = camada_cartela({"tipo": "duas", "l1": "TRÊS RODAS", "l2": "SEM PEDAL."})
    c4 = camada_cartela({"tipo": "duas", "l1": "O SUPORTE", "l2": "SUSTENTA O PEITO"})
    c5 = camada_cartela({"tipo": "duas", "l1": "A CLASSE", "l2": "É T72."})
    c6 = camada_cartela({"tipo": "final", "l1": "ISTO É O PETRA.", "l2": "@yuri_caball"})

    # 1) hook — close no bloco de saída (inédito)
    fs = extrai(EA, 0.5, 3.3, os.path.join(TMP, "r2", "ea1"), crop=EA_CROP,
                vf_extra=EA_EQ)[::2][:84]
    for k, f in enumerate(fs):
        t = 0.5 + 2 * k / 60
        jan = janela_zoom(carrega(f), rampa(t, [(0.5, 345), (3.3, 300)]), 190,
                          400 - 50 * k / 83)
        r.salva(jan, c1, k=k)

    # 2) largada do pelotão @0,5x (120p nativo)
    fs = extrai(G6075, 10.3, 11.65, os.path.join(TMP, "r2", "g1"),
                vf_extra="eq=contrast=1.05:saturation=1.08")[1::2][:78]
    for k, f in enumerate(fs):
        jan = janela_zoom(carrega(f), 1000, 1700, 1900)
        r.salva(jan, c2, k=k, flash=BRANCO if k < 2 else None)

    # 3) detalhe do frame — rodas à vista para provar "TRÊS RODAS"
    fs = extrai(EA, 3.6, 5.25, os.path.join(TMP, "r2", "ea2"), crop=EA_CROP,
                vf_extra=EA_EQ)[::2][:48]
    for k, f in enumerate(fs):
        t = 3.6 + 2 * k / 60
        jan = janela_zoom(carrega(f), rampa(t, [(3.6, 330), (5.2, 310)]), 195,
                          600 - 120 * k / 47)
        r.salva(jan, c3, k=k, flash=BRANCO if k < 2 else None)

    # 4) ultra slow @0,25x — peito no suporte à vista
    fs = extrai(G6075, 14.2, 15.1, os.path.join(TMP, "r2", "g2"),
                vf_extra="eq=contrast=1.05:saturation=1.08")[:96]
    for k, f in enumerate(fs):
        jan = janela_zoom(carrega(f), 1030 - 40 * k / 95, 1720 + 60 * k / 95,
                          1000 - 140 * k / 95)
        r.salva(jan, c4, k=k, flash=BRANCO if k < 2 else None)

    # 5) a classe — prova em curso (Meeting, plano largo inédito)
    fs = extrai(M261, 59.0, 60.9, os.path.join(TMP, "r2", "m261"),
                vf_extra="eq=contrast=1.06:saturation=1.08")[::2][:57]
    for k, f in enumerate(fs):
        t = 59.0 + 2 * k / 60
        jan = janela_zoom(carrega(f), rampa(t, [(59.0, 1950), (60.9, 2250)]), 1150, 2300)
        r.salva(jan, c5, k=k, flash=BRANCO if k < 2 else None)

    # 6) fecho — foto do trio (risada), Ken Burns
    im = carrega_foto(*TRIO[-1])
    for k in range(81):
        z = 1.0 + 0.08 * k / 80
        jan = janela_foto(im, z, (0.40, 0.42))
        r.salva(jan, c6, k=k, flash=BRANCO if k < 2 else None)

    r.exporta(OUT)


if __name__ == "__main__":
    main()
