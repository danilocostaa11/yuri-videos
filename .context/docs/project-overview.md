---
type: doc
name: project-overview
description: High-level overview of the project, its purpose, and key components
category: overview
generated: 2026-07-23
status: filled
scaffoldVersion: "2.0.0"
---

# Project Overview — Yuri Costa (conteúdo social)

## Propósito
Produção de conteúdo para redes sociais do atleta **Yuri Costa** (`@yuri_caball`),
**campeão paralímpico dos 100m**. O material cobre a **2ª Fase do Circuito
Paralímpico Loterias Caixa**. A partir da filmagem de uma prova, o projeto gera os
entregáveis de feed e stories: Reels, carrossel e pôster.

## Entregáveis
- **Reels 9:16 (1080×1920)** — `reels/`: um highlight de ~28s + 4 cortes narrativos
  (largada, liderança, reta final, celebração).
- **Carrossel 4:5 (1080×1350)** — `carrossel/`: 6 stills (`limpo_*` sem overlay,
  `4x5_*` já enquadrados) das fases da prova.
- **Pôster "card de craque"** — `poster/out/`: versões 4:5 (feed) e 9:16 (story)
  com recorte do atleta, glow dourado e tipografia esportiva.
- **GIF** — `gif/`: recorte curto animado.

## Identidade visual
- Nome/handle: **YURI COSTA** · **@yuri_caball**
- Assinatura: *"2ª Fase · Circuito Paralímpico Loterias Caixa"*
- Paleta: dourado `#FFCD04` (destaque), branco, cinza, fundo escuro `#111`.
  Pôster acrescenta verde `#00A859` e azul `#2A5CAA`.
- Fontes de trabalho em `/tmp/yuri_bold.ttf` e `/tmp/yuri_reg.ttf`; o pôster também
  usa fontes do sistema macOS (DIN Condensed, Impact, Brush Script).

## Fluxo de alto nível
`clips/` (cortes brutos) → `frames/` (frames extraídos) → overlays PNG gerados por
Python/PIL → composição final em `reels/`, `carrossel/` e `poster/out/`.

## Reaproveitável para próximas provas
Os scripts são parametrizados: trocar o CUTOUT do atleta e os textos gera o pacote
da próxima competição. Ver `../docs/development-workflow.md`.
