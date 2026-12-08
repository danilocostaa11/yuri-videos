# Revisão — 4 novos reels (04/10/2026)

**Quem revisou:** revisão executada na própria sessão de produção com o
checklist de juiz, após os dois agentes independentes convocados caírem por
limite de cota do provedor (gpt-6-astra em cooldown; segundo tentativa,
limite de 5h até 21:25). **Recomendação: reconvocar o juiz independente
depois das 21:25 antes de publicar** — a aprovação abaixo é do mesmo time
que produziu, não de um agente independente.

## Iterações

- v1 (03:40–04:40): três problemas encontrados na revisão → corrigidos.
- v2 (12:30): R1 e R2 aprovados; R3 com janelas de depoimento fechadas demais.
- v3 (12:55): R3 com janelas abertas; 2º recado com trecho de olhos baixos.
- v4 (13:10): R3 final — trecho do 2º recado trocado para t0,5–6,5.

## Problemas v1 → correção

1. **R1 — cartela "1:02.83 · 400M T72" sobre filmagem dos 100m** (IMG_6075 é
   a prova de 100m): exatamente o que a nota da ficha 13/08 proíbe. Corrigido:
   a cartela agora diz "14.75 / 100M · T72" (bate com a filmagem); o
   1:02.83 fica apenas na legenda de texto, com a data.
2. **R2 — texto além da imagem**: janelas de "TRÊS RODAS" (430px) e
   "SUSTENTA O PEITO" (940px, cy baixo) não permitiam contar as rodas nem ver
   o suporte. Corrigido: 600→480px e 1000→860px com cy subido para o tronco.
3. **R3 — rótulo falso (grave)**: os clipes "VIDEO-*" da despedida são
   depoimentos em selfie do projeto das cartas, e não filmagem de festa/pista.
   Cartelas "A DESPEDIDA"/"A PISTA" descreviam o que a imagem não prova
   (regra 2 do CLAUDE.md). Corrigido: reel virou "OS RECADOS" — cartelas
   "ANTES DE CALI: OS RECADOS / MUITA GENTE" → "17.09: CALI." → chegada →
   "VIROU OURO.".

## Veredito por reel (v final)

| Reel | Veredito | Observações |
|---|---|---|
| 01 · 41 DIAS | **PASS** | 4:5 ok, base livre, cartelas y300–600. Cada número tem fonte na ficha (14.75/100M sobre filmagem dos 100m ✓; 14.79/OURO sobre a chegada de Cali ✓; 41 dias = 07/08→17/09 ✓; 5 ouros = 2+2+1 ✓). Frame verde visível na reta do Meeting. |
| 02 · PETRA | **PASS** | Afirmações limitadas ao visível: bloco de saída (hook), pelotão, rodas à prova na janela, peito no suporte na janela, classe T72 (ficha). "No Brasil chama de Petra" vem da peça educativa aprovada da ficha 13/08. Foto do trio com máscaras de peito reutilizadas do molde. |
| 03 · OS RECADOS | **PASS com ressalva humana** | Rótulos agora verdadeiros. ⚠️ Os dois depoimentos mostram rostos de terceiros em close. Essas pessoas gravaram-se voluntariamente para o projeto das cartas (publicadas em REEL_cartas_para_cali), mas o Danilo deve confirmar que os dois escolhidos (homem de capa amarela 10/09, rapaz 11/09) estão entre os já publicados; se não, trocar o clipe ou pedir autorização antes de publicar. |
| 04 · 120 FPS | **PASS** | Loop verificado por construção + pixel-diff (diferença residual = ruído de reconstrução do x264, 0,8% dos pixels, invisível; teste de codec puro = 3 pixels). Slow-mo nativo 120fps real, sem interpolação. Topo identifica prova e local. |

## Coleção

- Quatro formatos efetivamente distintos: retrospecto numérico (R1),
  educativo (R2), humano/depoimentos (R3), técnico em loop (R4) — nenhum
  repete os três reels de Cali aprovados nem os dois reels de agosto.
- Sem música embutida (trilha entra no app), sem fala sintética, sem
  narrativa de pena, sem número sem fonte.
- Ferramenta: roteamento Xquads→Storytelling + montagem conforme
  ESTRUTURA-REEL.md; roteiros/inventário em `_work/2026-10-04-novos-reels/`.
