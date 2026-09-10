---
type: doc
name: data-flow
description: How data moves through the system and external integrations
category: data-flow
generated: 2026-07-23
status: filled
scaffoldVersion: "2.0.0"
---

# Fluxo de Ativos (Data Flow)

O "dado" aqui são ativos de mídia (vídeo/imagem), não registros de banco.

## Cadeia principal
```
gravação da prova
  └─► clips/*.mp4            (4 cortes narrativos)
        └─► frames/frame_###.jpg   (extração de quadros p/ seleção)
              ├─► carrossel/limpo_*.jpg  → carrossel/4x5_*.jpg  (feed 4:5)
              └─► poster/src/*.jpg
        └─► overlays PNG (_make_overlays.py, _make_4x5.py)
              └─► reels/*.mp4  +  overlays_4x5.png sobre carrossel
```

## Integrações externas (pôster)
Diretório `poster/` guarda os payloads das chamadas de API de imagem:
- `input_rmbg.json` / `out_rmbg.json` — **remoção de fundo** (gera `cutouts/*.png`).
- `input_up.json` / `out_up.json` — **upscale** do recorte/foto.
- `input_sample.json` — payload de exemplo (`image`, `preserve_alpha`).

O recorte resultante (`cutouts/yuri_solo.png`) é o insumo central de
`make_poster.py` / `make_poster_story.py`.

## Convenções de nomenclatura
- `NN_slug_9x16.mp4` — Reels numerados por cena (`01_largada` … `04_celebracao`).
- `limpo_NN_slug.jpg` — still sem overlay; `4x5_NN_slug.jpg` — still enquadrado 4:5.
- `poster_yuri_ouro_{4x5|9x16}.png` — saídas de pôster.

## Formatos-alvo (sinks)
- Feed 4:5 → `1080×1350`
- Reels / Story 9:16 → `1080×1920`
