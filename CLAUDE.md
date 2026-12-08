# CLAUDE.md — Yuri-videos

Produção de conteúdo social do atleta **Yuri Costa** (`@yuri_costa_t72`, antes `@yuri_caball`).
Não é um projeto de software: é uma fábrica de peças gráficas e vídeo.
Python + Pillow + ffmpeg. **Não há `package.json`, npm, Jest nem `dist/`.**

## O atleta (dados fixos)

Yuri Eduardo Cabral Donadelli da Costa · nasc. 25/06/2007 · categoria **Sub20**
· classe **T72 (frame running)** · clube **JR-SP** · São Paulo.
Instagram atual: **@yuri_costa_t72** (renomeado em nov/2026; não usar mais @yuri_caball em peças novas).
Reconhecível pelo **frame runner verde** e pelo suporte peitoral **CATAPULTA**.

## Como se produz uma prova nova

1. Jogar o material bruto em `midia/<slug>/_bruto/`
2. Extrair as fotos boas (e frames de vídeo) para `midia/<slug>/`
3. Escrever a ficha `eventos/<slug>.json`
4. `python3 -m yuri.build eventos/<slug>.json`
5. Saídas em `saidas/<slug>/{carrossel,posters,reels}/`
6. Registrar o que foi publicado em `calendario/publicados.csv`

`python3 -m yuri.build --listar` mostra as fichas existentes.
`--pecas carrossel,posters` gera só parte (o reel é lento: decodifica 4K HEVC).

## Estrutura

```
yuri/           toolkit — brand.py (identidade), pecas.py (layouts), build.py (CLI)
eventos/        uma ficha JSON por prova — é aqui que se edita conteúdo
midia/<slug>/   fotos tratadas + _bruto/ com o material original
saidas/<slug>/  peças geradas
calendario/     PLANO.md (cadência) e publicados.csv (log)
assets/fonts/   yuri_bold.ttf = Arial Bold, yuri_reg.ttf = Arial
```

O pacote da prova de **junho/2026** (`carrossel/ poster/`, overlays e scripts
`_make_*`) foi para `arquivo/2026-06-pacote-junho/`; `clips/ frames/ gif/ reels/`
ficaram só no disco. É a convenção antiga, de antes do toolkit.
Não é modelo a seguir; serve de arquivo.

## Vídeos animados (Remotion)

Para reels com tipografia animada há um projeto Remotion em `remotion/`, com
`package.json` próprio **só lá dentro**: a raiz continua sem npm.
`cd remotion && npm ci && npm run render:reel`. Detalhes em `remotion/README.md`.

## Regras que não se quebram

1. **Todo número vem de resultado oficial.** Anotar a origem em `fonte_dados`
   na ficha. Nunca inferir marca anterior, ranking ou recorde que a fonte não
   diga. Já aconteceu de escrever "marca anterior superada hoje" sem fonte —
   não repetir.
2. **Não descrever o que a imagem não prova.** Se a filmagem não mostra que é a
   prova, é imagem de ação, não "a corrida do recorde".
3. **Foto de arquivo pode, desde que o texto não sugira que é de hoje.**
4. **Fontes moram em `assets/fonts/`.** Nunca voltar a apontar para `/tmp` —
   some a cada reboot e quebra tudo.
5. **9:16 deixa 300px livres na base** (`SAFE_BOT`), onde a UI do Story cobre.
6. **Áudio**: ambiente da própria gravação, ou nada (o usuário põe trilha
   licenciada no app). Nunca embutir música de terceiro.

## Armadilhas já pagas

- **HEIC do iPhone**: `sips` nem sempre aplica a orientação. Conferir se a foto
  saiu deitada e girar (`Image.rotate(-90, expand=True)`).
- **Vídeo do iPhone**: 4K60 HEVC com `rotation=-90` → exibe 2160×3840, 9:16
  nativo. O ffmpeg aplica a rotação sozinho ao extrair/escalar.
- **Antes de descartar footage longo, amostrar denso** (`fps=0.5`, não 12
  frames em 80s). Já concluí errado que não havia filmagem de prova — havia.
- **Brush Script tem descendentes longos**: deixar ~42px antes de desenhar um
  filete abaixo, ou a linha corta o rabo das letras.
- **Sem remoção de fundo local** nesta máquina (sem rembg/torch/onnxruntime).
  O recorte antigo (`arquivo/2026-06-pacote-junho/poster/cutouts/yuri_solo.png`, só no disco) veio da inference.sh e é de
  junho/2026, com uniforme diferente. Por isso os pôsteres novos são
  foto full-bleed, que dispensa recorte.

## Skills

`.claude/skills/` tem 38 guias da inference.sh (design, vídeo, social, escrita).
São referência de ofício. Os comandos `belt` que aparecem neles **não rodam** —
o CLI não está instalado e a geração de mídia deste projeto não passa por lá.
