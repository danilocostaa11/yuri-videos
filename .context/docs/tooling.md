---
type: doc
name: tooling
description: Scripts, IDE settings, automation, and developer productivity tips
category: tooling
generated: 2026-07-23
status: filled
scaffoldVersion: "2.0.0"
---

# Ferramentas

## Scripts do projeto
| Script | Saída | Uso |
|---|---|---|
| `_make_overlays.py` | `overlays_main/cta/intro.png` | Camadas 9:16 dos Reels. |
| `_make_4x5.py` | `overlays_4x5.png` | Camada 4:5 do carrossel. |
| `poster/make_poster.py` | `poster/out/poster_yuri_ouro_4x5.png` | Pôster de feed. |
| `poster/make_poster_story.py` | `poster/out/poster_yuri_ouro_9x16.png` | Pôster de story. |

## Bibliotecas
- **Pillow (PIL)** — desenho, texto, blur, composição RGBA.
- **numpy** — grids para glow radial e efeitos do pôster.

## Assets de fonte
- `/tmp/yuri_bold.ttf`, `/tmp/yuri_reg.ttf` — precisam existir antes de rodar.
- Fontes macOS: `DIN Condensed Bold.ttf`, `Impact.ttf`, `Brush Script.ttf`.

## Externo
- Serviço de **remove-background** e **upscale** (payloads `poster/input_*.json`,
  resultados `poster/out_*.json`).
- **ffmpeg** (extração de frames / montagem de vídeo — usado fora dos scripts .py).

## Paleta (constantes)
`GOLD #FFCD04`, `WHITE`, `GRAY`, `DARK #111`; pôster: `GREEN #00A859`, `BLUE #2A5CAA`.
