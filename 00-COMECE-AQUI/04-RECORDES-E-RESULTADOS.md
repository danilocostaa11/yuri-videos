# Recordes e resultados

Regra número 1 do perfil: **todo número vem de resultado oficial**. Esta é a
tabela de referência. Se uma marca não está aqui, ela não vai para o post.

Fontes possíveis, da mais forte para a mais fraca:

1. **App de Recordes Brasileiros**: o único que confirma homologação de
   recorde brasileiro.
2. **App de Resultados Oficiais** do evento: confirma marca, colocação, vento
   e o selo que o próprio app registrar (ex.: "Recorde Mundial").
3. Placar da transmissão (LYNX): confirma marca e colocação, **nunca** recorde.
4. Relato, matéria de imprensa ou post: só com a ressalva, nunca sozinho.

Os prints de resultado estão guardados junto da mídia de cada prova (ver
coluna "Prova documental").

## Recordes vigentes

| Prova | Marca | O que é | Data e local | Fonte | Prova documental |
|---|---|---|---|---|---|
| 100m T72 | **14.49** | ouro, **"Recorde Mundial"** registrado no resultado oficial | 12/11/2026, Ibirapuera, SP | app Resultados Oficiais + matéria do CPB | `midia/2026-11-12-record-mundial/fotos/resultado-oficial-app-print.jpg`, `.../materia-cpb-print.jpg`, `midia/2026-11-13/resultados-oficiais/` |
| 100m T72 | **14.37** | **recorde brasileiro** | 01/12/2025, SP | app de Recordes Brasileiros | print `IMG_6030.PNG` de 11/08/2026, transcrito em `estrategia/00-BRIEFING.md` |
| 400m T72 | **1:02.83** | **recorde brasileiro** (homologado) | 13/08/2026, SP | app de Recordes Brasileiros | ficha `eventos/2026-08-13-resultado.json` |
| 400m T72 | **1:02.69** | ouro, **"Recorde das Américas"** registrado no resultado oficial | 13/11/2026, Ibirapuera, SP | app Resultados Oficiais | `midia/2026-11-13/resultados-oficiais/2026-11-13_400m-T72_1o_1-02.69_recorde-americas.jpg` |
| 100m T72 | 15.28 | **recorde Sub20** (nunca "brasileiro") | 07/08/2026, SP | Resultados Oficiais | `midia/2026-08-07-meeting-sp/_bruto/` |

## Todos os resultados de 2026

| Data | Evento | Prova | Marca | Colocação | Observação |
|---|---|---|---|---|---|
| 07/08 | Meeting Paralímpico Loterias Caixa, SP | 400m T72 | 1:04.37 | 1º | recorde brasileiro na época, depois superado por ele mesmo |
| 07/08 | idem | 100m T72 | 15.28 | 1º | recorde Sub20 |
| 13/08 | Circuito Loterias Caixa, Fase Internacional, Ibirapuera | 100m T72 | 14.75 | 1º | vento +0.7; o app **não** marcou recorde |
| 13/08 | idem | 400m T72 | 1:02.83 | 1º | recorde brasileiro homologado |
| 17/09 | Grand Prix de Cali, Colômbia | 100m T72 | 14.79 | 1º | print do resultado; distância confirmada pelo Danilo em 16/11 |
| 17/09 | idem | 400m T72 | 1:02.51 | 1º | ⚠️ narrador da transmissão anuncia "nuevo récord de las Américas"; tempo vem de post do atleta e de imprensa. **Falta o resultado oficial** |
| 12/11 | Campeonato Brasileiro Loterias Caixa, Ibirapuera | 100m T72 | 14.49 | 1º, ouro | vento +0.1; "Recorde Mundial" no resultado oficial |
| 13/11 | idem | 400m T72 | 1:02.69 | 1º, ouro | "Recorde das Américas" no resultado oficial |
| 13/11 | idem | arremesso de peso F33 | 8.06 | 3º, bronze | sem recorde |

Resultado do Brasileiro em uma linha: **dois ouros e um bronze**, com T72 na
pista e F33 no campo.

## Como escrever (e como não escrever)

| Pode | Não pode |
|---|---|
| "O resultado oficial registrou recorde mundial nos 100m T72: 14.49." | "Recorde mundial homologado", "ratificado", "pela World Para Athletics" |
| "Recorde brasileiro dos 400m T72: 1:02.83." | "Novo recorde brasileiro" para o 1:02.69 (o app não marcou) |
| "15.28, recorde Sub20." | "15.28, recorde brasileiro" |
| "Ouro nos 400m T72: 1:02.69." | Tempos ou marcas de adversários |
| "Em 2025, 14.37 virou recorde brasileiro." | Colocar 14.37 e 14.49 lado a lado como progressão (ver pendências) |
| 15.34 e 15.07 como lembrança do Yuri, com essa moldura | 15.34 e 15.07 como dado oficial (não há fonte) |

Dois números que aparecem em vídeos e **não** são a marca oficial: o "14.44" no
placar ao fim do vídeo da corrida de 12/11, e o "1:02.77" no canto do placar de
13/08 (relógio do sistema).

Para conferir qualquer número: a ficha do evento em `eventos/<data>.json`, campo
`fonte_dados`, diz de onde ele veio.
