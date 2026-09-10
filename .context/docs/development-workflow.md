---
type: doc
name: development-workflow
description: Day-to-day engineering processes, branching, and contribution guidelines
category: workflow
generated: 2026-07-23
status: filled
scaffoldVersion: "2.0.0"
---

# Workflow de Produção

## Pré-requisitos
- Python 3 com **Pillow** e **numpy** (`pip install pillow numpy`).
- Fontes de trabalho em `/tmp/yuri_bold.ttf` e `/tmp/yuri_reg.ttf` (copiar antes de
  rodar os scripts de overlay). O pôster usa fontes do macOS em
  `/System/Library/Fonts/Supplemental/` (DIN Condensed Bold, Impact, Brush Script).
- `ffmpeg` para extrair frames dos `clips/` e montar os `reels/`.

## Gerar os overlays
```bash
python3 _make_overlays.py   # → overlays_main.png, overlays_cta.png, overlays_intro.png
python3 _make_4x5.py        # → overlays_4x5.png
```

## Gerar o pôster
```bash
cd poster
python3 make_poster.py         # → out/poster_yuri_ouro_4x5.png
python3 make_poster_story.py   # → out/poster_yuri_ouro_9x16.png
```

## Reaproveitar para a próxima prova
Os scripts são parametrizados por constantes no topo do arquivo:
1. Trocar o recorte: novo `cutouts/*.png` e atualizar `CUTOUT` em `make_poster.py`.
2. Ajustar textos: `name`, `handle`, assinatura da prova (ex.: em
   `_make_overlays.py` os defaults `YURI COSTA`, `@yuri_caball`).
3. Repetir a extração de frames → seleção → carrossel → reels.

## Observações
- Sem controle de versão git neste diretório; versione manualmente as saídas se
  precisar comparar entre provas.
- Não há testes automatizados — validação é visual (conferir enquadramento,
  contraste do texto sobre a imagem e a assinatura da prova).
