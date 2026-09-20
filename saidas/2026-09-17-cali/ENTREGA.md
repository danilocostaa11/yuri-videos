# Entrega — Cali · Colômbia · 17.09.2026

Para o Hermes. Produzido em 19/09/2026 na máquina do Danilo, com os squads do
xquads (roteiro/copy + design), 4 produtores em paralelo e um juiz validador,
mais 3 rodadas de correção pedidas na revisão final.

## O que está pronto para publicar

| Peça | Arquivo | Duração / formato |
|---|---|---|
| Reel 01 — largada → chegada | `reels/01_largada-chegada_9x16.mp4` | 14,2s · 1080×1920 · 30fps |
| Reel 02 — a chegada (loop) | `reels/02_chegada_9x16.mp4` | 6,2s · 1080×1920 · 30fps |
| Reel 03 — o trio (de dia / à noite) | `reels/03_trio_9x16.mp4` | 10,0s · 1080×1920 · 30fps |
| Capas dos reels | `capas/01..03_*.jpg` | 1080×1920 |
| Carrossel (7 slides) | `carrossel/01..07_*.jpg` | 1080×1350 |
| Legendas prontas | `legendas.md` | — |

Os três reels saem **sem áudio**: a trilha licenciada entra no app na hora de
publicar (CLAUDE.md, regra 6). Scripts que geram tudo: `_work/2026-09-17-cali/v7/`.

## Decisões de conteúdo (não reverter sem falar com o Danilo)

1. **Nenhuma peça diz "100m".** A distância não está confirmada por fonte
   oficial — o print do resultado não mostra a prova. A ficha
   `eventos/2026-09-17-cali.json` ainda traz "100 METROS · T72 (a confirmar)".
   Só entra no texto depois que o Danilo confirmar.
2. **Nada de 15.28, recorde, mundial, LA28 ou peito 630.** O número do peito
   aparece em `heroi_cali.jpg` e foi borrado nas peças que usam essa foto.
3. **Adversários**: nunca nomeados, nem o país. No reel 01 eles aparecem com
   rótulo próprio ("OS DEMAIS / CHEGAM DEPOIS") e corte marcado, para ninguém
   entender que o 14.79 é deles. No reel 02 foram removidos.
4. **Fotos do trio** são do mesmo dia, mas não da corrida: o texto diz "de dia"
   e nunca "a corrida" (regra 2).
5. **Descartado**: `ScreenRecording_09-18…` (corrida diurna, sem confirmação de
   ser a prova de 17/09), `IMG_7050.jpg` (story de terceiro) e os 3 reels
   antigos com texto queimado.

## Pendências para o Danilo

- Confirmar a distância da prova.
- Autorização de imagem do treinador e da atleta do frame rosa, que aparecem
  no reel 03 e no slide 01. Sem isso, desfocar os rostos ou recortar no Yuri.
- Marcação sugerida: **@jrparadesporto**. @brasilparalimpico e @caixaesportes
  só se a entidade ou a marca aparecer na peça.

## Mídia bruta

Entrou no Git em `midia/2026-09-19/` (vídeo da prova, fotos do trio e o
screen recording), conforme a regra nova do `AGENTS.md`: toda a mídia da prova
é versionada, com teto de 90 MB por arquivo.
