---
type: doc
name: testing-strategy
description: Test frameworks, patterns, coverage requirements, and quality gates
category: testing
generated: 2026-07-23
status: filled
scaffoldVersion: "2.0.0"
---

# Estratégia de Verificação

Não há testes automatizados — a validação é **visual e manual**, própria de produção
de conteúdo.

## Checklist de QA por peça
- **Dimensões corretas**: Reels/Story 1080×1920; carrossel/pôster feed 1080×1350.
- **Contraste do texto**: nome, handle e assinatura legíveis sobre a imagem
  (conferir stroke/contorno preto dos overlays).
- **Assinatura correta**: *"2ª Fase · Circuito Paralímpico Loterias Caixa"* e handle
  `@yuri_caball` sem erro de acento (`CAMPEÃO`, `PARALÍMPICO`).
- **Enquadramento**: atleta centralizado; recorte (`cutout`) sem franjas de fundo.
- **Paleta**: dourado `#FFCD04` consistente entre peças.
- **Sequência narrativa** do carrossel/Reels: largada → liderança → reta final →
  celebração.

## Como "rodar"
Gerar as saídas (ver `development-workflow.md`) e revisar `overlays_*.png`,
`carrossel/*`, `reels/*.mp4` e `poster/out/*` a olho antes de publicar.
