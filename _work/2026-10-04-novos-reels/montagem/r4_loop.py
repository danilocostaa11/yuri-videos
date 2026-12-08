#!/usr/bin/env python3
"""R4 "120" — o gesto em câmera lenta nativa (4K120), loop invisível, 10,7s.

Termina no MESMO quadro e na MESMA cartela em que começa (receita do reel 02
aprovado). 1x → 0,5x → 0,25x → reverso real de volta ao quadro de abertura.
"""
import os

from engine import RAIZ, TMP, Reel, camada_cartela, carrega, extrai, janela_zoom

G6075 = os.path.join(RAIZ, "midia/2026-08-13-loterias-caixa-internacional/IMG_6075.MOV")
OUT = os.path.join(RAIZ, "saidas/2026-10-04-novos-reels/reels/04_120fps_9x16.mp4")


def main():
    r = Reel("r4", "100M T72 · 13.08.2026", "IBIRAPUERA · SÃO PAULO")
    c1 = camada_cartela({"tipo": "numero", "l1": "120", "l2": "FOTOGRAMAS · SEGUNDO"})
    c2 = camada_cartela({"tipo": "duas", "l1": "CÂMERA LENTA", "l2": "DE VERDADE"})
    c3 = camada_cartela({"tipo": "duas", "l1": "OLHA", "l2": "O GESTO"})

    # t13.0 → 15.0 a 120fps nativos (240 quadros)
    fs = extrai(G6075, 13.0, 15.05, os.path.join(TMP, "r4", "g"),
                vf_extra="eq=contrast=1.05:saturation=1.08")

    def jan(i, w):
        return janela_zoom(carrega(fs[i]), 1080 - 20 * i / 240, 2000, w)

    # 1) congelado no quadro de abertura (que é também o de fecho) — cartela
    #    estática nas duas pontas para o loop da plataforma ser invisível
    for k in range(30):
        r.salva(jan(0, 1080), c1)

    # 2) 13.0 → 14.8 @0,5x (passo 2): 108 quadros
    for k, i in enumerate(range(0, 216, 2)):
        r.salva(jan(i, 1080 - 130 * k / 107), c2, k=k)

    # 3) 14.2 → 15.0 @0,25x (passo 1), recorte fechado: 96 quadros
    for k, i in enumerate(range(144, 240)):
        r.salva(jan(i, 950 - 190 * k / 95), c3, k=k)

    # 4) reverso real de 15.0 → 13.0 (passo 3): volta ao quadro inicial
    idxs = list(range(239, 0, -3))[:79] + [0]
    for k, i in enumerate(idxs):
        r.salva(jan(i, 760 + 320 * k / (len(idxs) - 1)), c1)

    r.exporta(OUT)


if __name__ == "__main__":
    main()
