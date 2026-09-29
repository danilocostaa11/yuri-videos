# Reel v8 — aleatório (fotos/frames do repo) — design + copy X Squad

Pedido do Danilo (29/09/2026): novo reel com fotos/frames aleatórios do repo,
**copy e design do X Squad**, **estrutura do último reel (v7-molde)**.

## Fontes (sorteio seed 20260929, QA Gemini 2.5 → 8 aprovados de 20)
- fotos: `midia/2026-09-19/992a1e05…JPG` (trio), `midia/2026-09-17-cali/_bruto/cali_14_trio.jpg`,
  `midia/2026-09-19/f2ecce14…JPG` (fim)
- frames: `cali-bastidor-original.mp4` t10.4/t19.0, `otica-cali-original.mp4` t19.6/t21.3
- descartados pelo QA: banners, falas sem Yuri, frames escuros/borrados

## Design (X Squad — `yuri/brand.py` + make_reel01.py)
- janela 4:5 1080×1350 em y=270 (base 1620 = SAFE_BOT 9x16)
- fundo: foto desfocada + véu INK 90
- filete 6px verde (esq.) / dourado (dir.) no topo da janela
- header fixo dourado: `CALI · COLOMBIA / FRAME RUNNING T72`

## Estrutura (v7-molde — mesma timeline, DROP música em 3.22s)
1. 0.0–2.2 dia (3 cortes: trio/trio2/fim) — "DE DIA, RISADA NA PISTA."
2. 2.2–3.2 bloco + contagem 5-4-3-2-1 — "À NOITE, BLOCO DE SAÍDA."
3. 3.2–4.2 largada — "LARGOU. NINGUÉM ALCANÇOU."
4. 4.2–5.9 reta — "CORRER LEVE TAMBÉM É CORRER FORTE."
5. 5.9–7.3 freeze — "14.79 / OURO"
6. 7.3–8.5 trio — "1º LUGAR. CALI · COLOMBIA."
7. 8.5–10.1 end — "O BRASIL NO TOPO." + `@yuri_caball · SALVA E COMPARTILHA`
- copy: frases do `saidas/2026-09-17-cali/legendas.md` (X Squad)
- música: `musica_cali_v7.wav` reaproveitada (mesma timeline)

## QA
- Gemini 2.5 Flash: aprovado pra Instagram — textos 100% legíveis, 14.79 ok,
  filete verde/dourado em todos os frames
- sem peito 630, sem 15.28, sem LA28, sem "100m", sem adversários nomeados ✅

## Render
`make_v8.py` (cards em PIL → zoompan por beat → concat → mux música).
Build pesado (~7 min); c6.mp4 corrompeu no timeout do 1º run — re-renderizar
clipes isolados quando isso acontecer (o concat só acusa erro no demux).
