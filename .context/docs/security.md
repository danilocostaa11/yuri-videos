---
type: doc
name: security
description: Security policies, authentication, secrets management, and compliance requirements
category: security
generated: 2026-07-23
status: filled
scaffoldVersion: "2.0.0"
---

# Segurança & Conformidade

Projeto de produção de mídia, sem servidor/autenticação/banco. Riscos são de
**ativos e direitos**, não de aplicação.

## Pontos de atenção
- **Chaves de API** (serviço de rmbg/upscale): não commitar tokens nos
  `poster/input_*.json` nem em variáveis versionadas. Guardar fora do repositório.
- **Direito de imagem**: uso da imagem do atleta Yuri Costa e das marcas
  (Loterias Caixa, Circuito Paralímpico) deve respeitar autorização/patrocínio.
- **Fontes**: DIN/Impact/Brush são fontes do sistema macOS; confirmar licença antes
  de redistribuir arquivos derivados.
- **Ativos brutos**: `clips/`, `frames/`, `src/` podem conter material não publicado;
  tratar como confidencial até a divulgação oficial.

## Não aplicável
Autenticação, autorização, gestão de sessão, criptografia em trânsito/repouso —
sem componentes de runtime que os exijam.
