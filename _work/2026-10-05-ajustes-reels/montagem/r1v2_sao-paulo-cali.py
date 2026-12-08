#!/usr/bin/env python3
"""R1 v2 "SÃO PAULO → CALI" — temporada com desfecho nos 400m de Cali, 13,5s.

Mudanças pedidas pelo Danilo: o desfecho agora é o ouro nos 400m com o
Recorde das Américas (não o 14.79). Contagem "5 ouros/41 dias" saiu (a nova
conquista altera o total); topo virou arco geográfico.

Fontes e prova de cada bloco:
  B1 IMG_0261 t67.5-70.3  — Meeting 07/08, 400m (ficha); Yuri bib 398 aproximando
  B2 IMG_6075 t13.5-16.3  — 13/08, 100m (ficha); o vão abrindo
  B3 ea2429   t28.50-29.97 — 17/09 Cali, chegada documentada no molde aprovado
  B4/B5 ScreenRecording_09-18 (sr400) t10.0-12.6 — transmissão de Cali; o
        locutor anuncia "última recta para Yuri Eduardo Cabral" e, na meta,
        "nuevo récord de las Américas" (transcrição whisper, 05/10/2026).
        É a reta final dos 400m. Tempo 1:02.51 conforme publicação do
        próprio atleta (@yuri_caball).
  B6 foto do trio (mesmo dia, não é a corrida) — máscaras do molde.
"""
import os

from engine import (RAIZ, TMP, Reel, camada_cartela, carrega, extrai, janela_foto,
                    janela_zoom, rampa)
from fotos import TRIO, carrega_foto

M261 = os.path.join(RAIZ, "midia/2026-08-07-meeting-sp/_bruto/IMG_0261.MOV")
G6075 = os.path.join(RAIZ, "midia/2026-08-13-loterias-caixa-internacional/IMG_6075.MOV")
EA = os.path.join(RAIZ, "midia/2026-09-19/ea2429e8-4d5b-4a73-9d2b-77f7d24f25c0.MP4")
EA_CROP = "crop=698:384:77:0"
EA_EQ = ("eq=contrast=1.08:brightness=0.03:saturation=1.12:gamma=1.05,"
         "colorbalance=rm=-0.03:bm=-0.02")
SR400 = os.path.join(RAIZ, "midia/2026-09-19/ScreenRecording_09-18-2026 20-01-01_1.mov")
SR400_EQ = "eq=contrast=1.06:saturation=1.08"
OUT = os.path.join(RAIZ, "saidas/2026-10-05-ajustes-reels/reels/01_sao-paulo-cali_9x16.mp4")
BRANCO = ((255, 255, 255), 0.6)
DOURADO = ((255, 211, 0), 0.4)

# chegada de Cali: tracking medido no molde aprovado
CTR = [(28.5, 263), (29.0, 298), (29.3, 330), (29.6, 363), (29.95, 405)]
LARG = [(28.5, 307), (29.3, 307), (29.95, 250)]
CYV = [(28.5, 192), (29.3, 192), (29.95, 200)]


def main():
    r = Reel("r1v2", "DE SÃO PAULO A CALI · 2026", "FRAME RUNNING T72")
    c1 = camada_cartela({"tipo": "duas", "l1": "07/08 · SÃO PAULO:", "l2": "OURO NOS 400M"})
    c2 = camada_cartela({"tipo": "duas", "l1": "13/08 · IBIRAPUERA:", "l2": "OURO NOS 100M"})
    c3 = camada_cartela({"tipo": "duas", "l1": "17.09 · CALI:", "l2": "OURO NOS 100M"})
    c4 = camada_cartela({"tipo": "duas", "l1": "CALI · 400 M:", "l2": "A ÚLTIMA RETA"})
    c5 = camada_cartela({"tipo": "numero", "l1": "1:02.51", "l2": "400M · REC. DAS AMÉRICAS"})
    c6 = camada_cartela({"tipo": "final", "l1": "O TOPO DAS AMÉRICAS", "l2": "@yuri_caball"})

    # B1 — Meeting: Yuri aproxima da câmera (display 2160x3840, medido t67.5-70.5)
    fs = extrai(M261, 67.5, 70.3, os.path.join(TMP, "r1v2", "m261"),
                vf_extra="eq=contrast=1.06:saturation=1.08")[::2][:84]
    ctr = [(67.5, 990), (68.5, 950), (69.5, 910), (70.3, 870)]
    cyv = [(67.5, 1720), (69.5, 1840), (70.3, 1900)]
    wv = [(67.5, 1220), (70.3, 830)]
    for k, f in enumerate(fs):
        t = 67.5 + 2 * k / 60
        jan = janela_zoom(carrega(f), rampa(t, ctr), rampa(t, cyv), rampa(t, wv))
        r.salva(jan, c1, k=k)

    # B2 — Ibirapuera: o vão abrindo (4K120)
    fs = extrai(G6075, 13.5, 16.3, os.path.join(TMP, "r1v2", "g6075"),
                vf_extra="eq=contrast=1.05:saturation=1.08")[::4][:84]
    cx = [(13.5, 900), (16.2, 990)]
    for k, f in enumerate(fs):
        t = 13.5 + 4 * k / 120
        jan = janela_zoom(carrega(f), rampa(t, cx), 1800, 1750 - 160 * k / 83)
        r.salva(jan, c2, k=k, flash=BRANCO if k < 2 else None)

    # B3 — Cali: chegada documentada (tracking do molde, slow no fim)
    fs = extrai(EA, 28.50, 29.97, os.path.join(TMP, "r1v2", "ea"), crop=EA_CROP,
                vf_extra=EA_EQ)
    seq = [(i, 28.5 + i / 60) for i in range(0, 66, 2)][:46]
    seq += [(i, 28.5 + i / 60) for i in range(66, 87)]
    for k, (i, t) in enumerate(seq):
        c = carrega(fs[min(i, len(fs) - 1)])
        jan = janela_zoom(c, rampa(t, CTR), rampa(t, CYV), rampa(t, LARG))
        r.salva(jan, c3, k=k, flash=BRANCO if k < 2 else None)

    # B4 — a última reta dos 400m (transmissão de Cali, confirmada por áudio).
    # O corte da transmissão para o plano vazio está em ~12.45 — extrair até 12.42.
    fs = extrai(SR400, 10.0, 12.45, os.path.join(TMP, "r1v2", "sr"),
                vf_extra=SR400_EQ)[::2][:74]
    ctr = [(10.0, 1090), (11.0, 1340), (12.0, 1430), (12.4, 1510)]
    cyv = [(10.0, 800), (11.0, 700), (12.4, 780)]
    for k, f in enumerate(fs[:54]):          # 1,8s de reta (juiz: dar mais tempo ao congelado)
        t = 10.0 + 2 * k / 60
        jan = janela_zoom(carrega(f), rampa(t, ctr), rampa(t, cyv), 900)
        r.salva(jan, c4, k=k, flash=BRANCO if k < 2 else None)

    # B5 — congelado no último frame do close (12.4, passada completa)
    cong = carrega(fs[-1])
    for k in range(68):                       # 2,27s: o número fica mais tempo que a reta
        jan = janela_zoom(cong, 1510, 780, 900 - 80 * k / 67)
        r.salva(jan, c5, k=k, flash=DOURADO if k < 2 else None)

    # B6 — fecho: foto do trio, Ken Burns
    im = carrega_foto(*TRIO[-1])
    for k in range(42):
        z = 1.0 + 0.08 * k / 41
        jan = janela_foto(im, z, (0.40, 0.42))
        r.salva(jan, c6, k=k, flash=BRANCO if k < 2 else None)

    r.exporta(OUT)


if __name__ == "__main__":
    main()
