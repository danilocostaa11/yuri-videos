#!/usr/bin/env python3
"""R4 v2 "CADA PASSADA" — o gesto em câmera lenta nativa, loop invisível.

Ajuste pedido pelo Danilo: saiu o "120 fotogramas por segundo" (jargão
técnico); abertura/fecho agora é "CADA PASSADA / CONTA.". Enquadramentos,
ritmo e loop da v1 mantidos (aprovados na revisão de 04/10).
"""
import os

from engine import RAIZ, TMP, Reel, camada_cartela, carrega, extrai, janela_zoom

G6075 = os.path.join(RAIZ, "midia/2026-08-13-loterias-caixa-internacional/IMG_6075.MOV")
OUT = os.path.join(RAIZ, "saidas/2026-10-05-ajustes-reels/reels/04_cada-passada_9x16.mp4")


def main():
    r = Reel("r4v2", "100M T72 · 13.08.2026", "IBIRAPUERA · SÃO PAULO")
    c1 = camada_cartela({"tipo": "duas", "l1": "CADA PASSADA", "l2": "CONTA."})
    c2 = camada_cartela({"tipo": "duas", "l1": "CÂMERA LENTA", "l2": "DE VERDADE"})
    c3 = camada_cartela({"tipo": "duas", "l1": "OLHA", "l2": "O GESTO"})

    # t13.0 → 15.05 a 120fps nativos (mesmos parâmetros da v1 aprovada)
    fs = extrai(G6075, 13.0, 15.05, os.path.join(TMP, "r4v2", "g"),
                vf_extra="eq=contrast=1.05:saturation=1.08")

    def jan(i, w):
        return janela_zoom(carrega(fs[i]), 1080 - 20 * i / 240, 2000, w)

    # 1) congelado no quadro de abertura (que é também o de fecho)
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
