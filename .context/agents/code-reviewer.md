---
type: agent
name: Code Reviewer
description: Review the Python media-generation scripts for correctness and consistency
agentType: code-reviewer
phases: [R, V]
generated: 2026-07-23
status: filled
scaffoldVersion: "2.0.0"
---

# Revisor dos scripts

Escopo: `_make_overlays.py`, `_make_4x5.py`, `poster/make_poster.py`,
`poster/make_poster_story.py` (Python + Pillow/numpy).

## Checklist
- **Dimensões de canvas** batem com o alvo: Reels/Story `1080×1920`, feed 4:5 `1080×1350`.
- **Paleta** usa as constantes (`GOLD #FFCD04`, `DARK #111`, `GREEN`, `BLUE`) — sem
  hex soltos divergentes.
- **Textos/acentos** corretos: `CAMPEÃO`, `PARALÍMPICO`, `@yuri_caball`, assinatura
  *"2ª Fase · Circuito Paralímpico Loterias Caixa"*.
- **Fontes** existem antes de rodar (`/tmp/yuri_bold.ttf`, `/tmp/yuri_reg.ttf`, fontes macOS).
- **Alfa preservado** nos recortes/overlays (modo RGBA, sem achatar em RGB).
- **Parametrização**: constantes no topo (CUTOUT, name, handle) para reaproveitar
  na próxima prova — evitar valores hardcoded no meio do código.
- **Saídas** salvam no caminho esperado (`overlays_*.png`, `poster/out/*`).

## Armadilhas comuns
- Blur/stroke que reduz legibilidade do texto sobre a imagem.
- Fonte ausente → `truetype` estoura; validar antes.
- Recorte com franja de fundo vinda do rmbg.

Skill de apoio: [code-review](./../skills/code-review/SKILL.md).
