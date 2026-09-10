---
type: agent
name: Documentation Writer
description: Keep the .context docs accurate as the media project evolves
agentType: documentation-writer
phases: [P, C]
generated: 2026-07-23
status: filled
scaffoldVersion: "2.0.0"
---

# Documentação

Mantém `.context/docs/` fiel ao projeto de produção de mídia do Yuri Costa.

## Responsabilidades
- Atualizar `project-overview`, `architecture`, `data-flow`, `development-workflow`,
  `tooling`, `glossary` quando scripts, formatos ou o pipeline mudarem.
- A cada **nova prova**, registrar: mudanças de assinatura/textos, novos cortes/cenas,
  novos assets de pôster.
- Manter `docs/README.md` (índice) coerente com os arquivos existentes.

## Convenções
- Frontmatter com `status: filled` ao concluir.
- Português, direto, com tabelas para componentes/arquivos.
- Referenciar caminhos reais (`reels/`, `carrossel/`, `poster/`).

Skill de apoio: [documentation](./../skills/documentation/SKILL.md).
