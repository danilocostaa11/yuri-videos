# Pacote — 4 novos reels · 04/10/2026

Produção com o molde aprovado (`ESTRUTURA-REEL.md`), via Xquads/Storytelling.
1080×1920 · 30 fps · sem áudio (trilha licenciada entra no app) · base com os
300 px livres do Story. Roteiros: `_work/2026-10-04-novos-reels/roteiros.md`.
Inventário e fontes: `_work/2026-10-04-novos-reels/inventario.md`.
Scripts de montagem (re-geráveis): `_work/2026-10-04-novos-reels/montagem/`.

| Reel | Arquivo | Duração | Fontes (trecho) |
|---|---|---|---|
| 01 · 41 DIAS | `reels/01_41-dias_9x16.mp4` | 10,8 s | IMG_0261 t58–61,2 (inédito) · IMG_6075 t13,5–16,5 · ea2429 t28,5–29,97 |
| 02 · PETRA | `reels/02_petra_9x16.mp4` | 14,8 s | ea2429 t0,5–5,2 (bloco, inédito) · IMG_6075 t10,3–11,6 @0,5x e t14,2–15,1 @0,25x · IMG_0261 t59–60,9 (inédito) · foto do trio |
| 03 · OS RECADOS | `reels/03_recados_9x16.mp4` | 13,0 s | depoimentos do projeto das cartas (10 e 11/09) · ea2429 t6–8 (inédito) e t28,5–29,97 · foto do trio |
| 04 · 120 FPS | `reels/04_120fps_9x16.mp4` | 10,5 s | IMG_6075 t13,0–15,0 a 120 fps nativos (1x → 0,5x → 0,25x → reverso real) |

Legendas para publicação: `legendas.md`.

## Proveniência factual (cada número tem fonte na ficha)

- 1:04.37 · 15.28 · "dois ouros" 07/08 — `eventos/2026-08-07-meeting-sp.json` (resultados oficiais).
- 1:02.83 recorde brasileiro homologado · 14.75 · 13/08 — `eventos/2026-08-13-resultado.json`.
- 14.79 · 1º lugar Cali 17/09 — `eventos/2026-09-17-cali.json` (print de resultado).
- 41 dias = 07/08→17/09; 5 ouros = 2+2+1 (fichas).
- "No Brasil, a gente chama de Petra" e classe T72 — peça educativa da ficha 13/08.
- Despedida 10–11/09 — projeto das cartas (`scripts/recebe_depoimentos.py`, pastas datadas).

## Verificação

- `ffmpeg -i` em cada mp4: 1080×1920, 30 fps, sem faixa de áudio.
- Folha de contato de cada reel para revisão visual (cartela × imagem, safe area).
- Revisão independente (juiz) registrada em `revisao.md`.
