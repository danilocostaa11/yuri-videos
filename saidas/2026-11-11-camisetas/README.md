# Projeto Camisetas — TIME YURI COSTA 🇧🇷👕

> Criado em 2026-11-11 · Perfil: Criação (Hermão Dexter) · Aprovado pelo Danilo

Projeto de estampas esportivas/comemorativas do Yuri Costa, com identidade Brasil
(verde, amarelo, azul) e o arquétipo de alta performance (T72, recordista brasileiro).

---

## 📁 Arquivos deste projeto

| # | Arquivo | Conceito | Status |
|---|---------|----------|--------|
| 00 | `mockup-original-danilo.png` | Mockup original do Danilo (frente "VAI Yuri!!!", costas "TIME YURI COSTA" + coroa + estrela) | Referência raiz |
| 01 | `mockup-yuri-branca.png` | Branca clássica — fiel ao mockup original, refinada (GPT Image 2) | Gerada 10/11 |
| 02 | `mockup-yuri-preta.png` | Black Edition — streetwear premium, neon sobre preto | Gerada 10/11 |
| 03 | `mockup-yuri-track-field-72.png` | Jersey Pro — número 72 nas costas, badge no peito, faixas de atletismo | Gerada 11/11 |
| 04 | `mockup-yuri-streetwear-racing.png` | Vintage Racing — pôster gráfico 90s, ilustração genérica do atleta | Gerada 11/11 |
| 05 | `mockup-yuri-real-photo-streetwear.png` | ⭐ Vintage Racing com FOTO REAL do Yuri (image-to-image) | Gerada 11/11 |
| 06 | `mockup-yuri-real-photo-branca.png` | ⭐ Edição Oficial Branca com FOTO REAL do Yuri + splash Brasil | Gerada 11/11 |

Fonte dos arquivos: `/docker/hermes/geracoes/yuri-camisetas_*.png` (originais brutos com timestamp).

## 📸 Foto campeã usada como referência real

- **Arquivo:** `../midia/2026-cali-convocacao/heroi_yuri.jpg`
- Por que: corpo inteiro, capacete nítido, frame runner verde-limão com destaque
  cromático, iluminação natural limpa (recorte facilitado, sem artefatos).
- Upload de referência (imgbb): https://i.ibb.co/JFpkQ5C4/45d89f48b857.jpg
- Alternativas ranqueadas:
  1. `../midia/2026-cali-convocacao/heroi_yuri.jpg` (campeã)
  2. `../midia/2026-08-13-loterias-caixa-internacional/heroi_yuri2.jpg` (close)
  3. `../midia/2026-09-17-cali/heroi_cali.jpg` (Cali noturna — usar estilizada/halftone)
- Descartadas: `cali_03_4k.jpg` (bastidor sem pose), `cali_12_trio_4k.jpg` (grupo).

## 🎨 Identidade da linha

- **Paleta:** verde Brasil, amarelo ouro, azul royal sobre branco/off-white/preto.
- **Assinaturas fixas:** `VAI YURI`, `TIME YURI COSTA`, coroa dourada, estrela,
  `YC · 14.37s` (recorde 100m), `CLASSE T72`, `RECORDISTA BRASILEIRO`.
- **Regras:** nada de vitimismo/coitadismo — sempre alta performance.

## 🔁 Como gerar novas variações

Modelo: `gpt-image-2` via skill **maestro** (kie.ai ~US$ 0,08/img; fal.ai está sem saldo):

```bash
python3 ~/.hermes/profiles/criacao/skills/creative/maestro/scripts/maestro.py gerar \
  --modelo gpt-image-2 \
  --ref "https://i.ibb.co/JFpkQ5C4/45d89f48b857.jpg" \
  --prompt "<descrição frente+costas>" \
  --desc "<nome>" --projeto "yuri-camisetas" --ok
```

- `--ref` com URL pública (kie.ai não aceita arquivo local; subir via imgbb se mudar a foto).
- QA visual: `ver-gemini.py <png> "<pergunta>"`.
- Cotação antes de gerar (regra do perfil): `--dry-run` mostra custo.

## 📌 Próximos passos sugeridos

1. Danilo escolhe a versão final (favoritas até aqui: 05 e 06 com foto real).
2. Arte-final para produção: separar frente/costas em PNG 300 DPI (fundo transparente)
   para silk/DTG — vetorização sob demanda.
3. Definir grade de tamanhos e confecção.
