---
type: doc
name: architecture
description: System architecture, layers, patterns, and design decisions
category: architecture
generated: 2026-07-23
status: filled
scaffoldVersion: "2.0.0"
---

# Arquitetura / Pipeline

Não é uma aplicação de software convencional: é um **pipeline de produção de mídia**
baseado em scripts Python (PIL/Pillow + numpy) e ativos de imagem/vídeo.

## Componentes

| Componente | Local | Responsabilidade |
|---|---|---|
| Cortes brutos | `clips/*.mp4` | 4 trechos narrativos da prova (fonte). |
| Frames | `frames/frame_###.jpg` | ~32 frames extraídos para seleção de stills. |
| Overlays Reels | `_make_overlays.py` → `overlays_*.png` | Camadas 1080×1920 transparentes: `main` (nome+assinatura), `cta` (ORGULHO!), `intro`. |
| Overlays carrossel | `_make_4x5.py` → `overlays_4x5.png` | Camada 1080×1350 para stills de feed. |
| Reels finais | `reels/*.mp4` | Vídeo 9:16 = corte + overlay (highlight de 28s + 4 cenas). |
| Carrossel | `carrossel/` | Stills `limpo_*` (sem overlay) e `4x5_*` (enquadrados). |
| Pôster | `poster/make_poster.py`, `make_poster_story.py` | "Card de craque" 4:5 e 9:16. |
| Contato/refs | `_contactsheet.jpg` | Folha de contato para seleção de frames. |

## Pipeline do pôster (`poster/`)
1. **src/** — fotos de origem (`hero.jpg`, quadros `yuri_55.x.jpg`).
2. **Remoção de fundo** — recorte do atleta salvo em `cutouts/` (`yuri_solo.png`,
   `yuri_cutout.png`). Os `input_*.json` / `out_*.json` são payloads/resultados das
   chamadas de rmbg (remove background) e upscale.
3. **Composição** (`make_poster.py`) — camadas geradas por código:
   `radial()` glow, `sunburst()` raios, `streak()` faixas de luz, `tint()` para
   colorir o recorte, sobre fundo escuro com a paleta da marca; tipografia
   esportiva (DIN/Impact/Brush).
4. **Saída** — `out/poster_yuri_ouro_4x5.png` (feed) e `_9x16.png` (story).

## Padrões de design (código)
- Funções puras PIL: `pill()` (rótulo arredondado dourado), `ctext()` (texto
  centralizado com contorno), helpers de glow/raios no pôster.
- Composição por camadas RGBA e blur gaussiano; alfa preservado nos recortes.
- Convenções de canvas: **Reels/Story 1080×1920**, **Feed 4:5 1080×1350**.

## Stack
Python 3 · Pillow (PIL) · numpy. Sem framework de app, sem backend, sem DB.
Serviços externos: rmbg/upscale (via payloads JSON no `poster/`).
