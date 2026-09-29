# v7-molde — reel no molde do aprovado (opus 5-5)

9.97s · 1080×1920 · 30fps · música original sintetizada (numpy) · sem legenda de áudio.

## Beats (copiados do reel aprovado)
| t | Cartela | Vídeo |
|---|---|---|
| 0–2.2 | DE DIA: LEVEZA NA PISTA | bastidores (4 cortes dia, blur-bg) |
| 2.2–3.15 | A NOITE: BLOCO DE SAÍDA + contagem 5-4-3-2-1 | race14 bloco |
| 3.22–3.8 | LARGOU! (drop da música) | race14 largada |
| 3.85–5.85 | FRAME VERDE / NA FRENTE | segB (corrida) |
| 5.9–7.3 | 14.79 / OURO (boom na música) | freeze lastframe |
| 7.35–8.55 | 1º LUGAR / CALI · COLÔMBIA | freeze lastframe |
| 8.6–10.1 | O BRASIL NO TOPO / @yuri_caball | end card |

Header fixo topo: CALI · COLÔMBIA — FRAME RUNNING T72 (estilo transmissão).

## QA
- OCR por bandas: header TOPO em 100% dos frames, beats ALTO, números MEIO, SAFE-BOT (<1620px) vazio ✅
- Visão (vision_analyze/Gemini) FORA do ar (403/503) no build — QA visual humano pendente
- Reprovações: nenhuma (15.28 / "peito 630" / LA ausentes ✅)

## Bug encontrado e corrigido
Style ASS Header/Beat ficaram com Alignment=6 (meio-direita) por contagem errada de campos —
texto colidiu no meio da tela. Corrigido para 8 (topo-centro). Atenção: Alignment é o 19º campo
do Style; a linha tem 23 campos (Name..Encoding).

## Arquivos
- make_music_v7.py → musica_cali_v7.wav (10.1s, drop 3.22s = LARGOU!, hit 5.9s = 14.79)
- reel-cali-v7.ass → fonte das cartelas
- reel-cali-v7-final.mp4 → entregável
