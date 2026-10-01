# Estrutura de reel — o molde aprovado

Molde tirado do **reel 03 "o trio" de Cali (17/09/2026)**, aprovado pelo
treinador e pela equipe. Referência executável:
`_work/2026-09-17-cali/v7/make_reel03.py` → `saidas/2026-09-17-cali/reels/03_trio_9x16.mp4`.

Todo reel novo começa por aqui: copiar o script para `_work/<slug>/`, trocar
fotos, trechos de vídeo e cartelas, e manter o que está abaixo.

## O que o treinador pediu (e o molde atende)

Três áudios de 19/09/2026 (`_work/2026-09-17-cali/v2/feedback-treinador*.txt`)
dizem a mesma coisa: **cortes rápidos, só o que importa** — bloco de saída,
um pouco da largada e **as chegadas**. Nada de pista vazia, plano distante ou
meio de prova parado.

## Linha do tempo (10,0 s · 300 quadros a 30 fps)

| Tempo | Quadros | Bloco | Material | Movimento | Entrada |
|---|---|---|---|---|---|
| 0,00–3,00 | 90 | **Gancho humano** | 9 fotos, 10 quadros cada (0,33 s) | zoom único 1,00→1,10 atravessando todas as fotos | cartela entra |
| 3,00–3,90 | 27 | **Bloco de saída** | vídeo, velocidade real | pan lateral lento | flash branco |
| 3,90–4,40 | 15 | **Largou** | vídeo, velocidade real | pan lateral | flash branco |
| 4,40–6,20 | 54 | **Chegada** | 1,1 s em 1x + 0,7 s em câmera lenta 0,5x | recorte segue o atleta e fecha nos últimos 0,65 s | corte seco |
| 6,20–8,60 | 72 | **Congelado da vitória** | 1 quadro do cruzamento | punch-in lento (nunca parado) | flash dourado |
| 8,60–10,00 | 42 | **Fecho** | foto do trio | Ken Burns 1,00→1,08 | corte seco |

### Por que funciona

1. **O ritmo acelera e depois freia no clímax.** Fotos a cada 0,33 s, vídeo
   em trechos de 0,9 s e 0,5 s, e aí a câmera lenta e o congelado de 2,4 s. O
   momento da vitória é o que fica mais tempo na tela — o resto é só caminho
   até ele.
2. **Nada fica parado.** Todo bloco tem movimento: zoom, pan, recorte que
   segue o atleta, punch-in no congelado, Ken Burns no fecho. Mesmo o
   congelado anda (largura 250→228 px), e é isso que o faz parecer vivo.
3. **O stop-motion é um plano só.** O zoom 1,00→1,10 é contínuo ao longo das
   9 fotos, não reinicia a cada foto. O olho lê como uma câmera avançando, e a
   troca de foto vira animação (pose séria → risada), não corte.
4. **Câmera lenta de verdade.** A fonte é 60p: em 1x usamos um quadro a cada
   dois; em 0,5x usamos todos. Nada de interpolação — a lentidão é nítida.
5. **O recorte persegue o atleta.** Na chegada, o centro da janela segue o
   Yuri por keyframes medidos à mão (x≈263→298→330→363→405) e a janela aperta
   de 307 para 250 px só no finzinho. É um push-in que termina exatamente no
   cruzamento — o congelado continua dali, sem salto.
6. **Abre e fecha com gente, o meio é a prova.** Risada do trio no começo, o
   mesmo trio no fim. O reel tem começo e fim emocionais e a performance no
   meio.

## Vocabulário de transição (só estes três)

| Transição | Quando | Receita |
|---|---|---|
| **Corte seco** | padrão | — |
| **Flash branco** | troca de fonte ou de momento (foto→vídeo, bloco→largada) | branco 60 %, 2 quadros |
| **Flash dourado** | a vitória, uma vez por reel | `B.GOLD` 40 %, 2 quadros |

Sem crossfade, sem wipe, sem efeito de pacote. A energia vem do corte e do
movimento dentro do plano.

## Cartelas (texto)

- **Entrada**: 4 quadros, escala 1,06→1,00 e alpha 0→1, ancorada na zona do
  texto. **Saída**: seca, no corte.
- **Sempre duas linhas curtas**: rótulo pequeno + afirmação grande
  ("DE DIA:" / "RISADA NA PISTA"). Linha grande com até 3 palavras.
- **Continuidade**: de um corte para o seguinte, pode trocar só a segunda
  linha ("À NOITE:" fica, "BLOCO DE SAÍDA" vira "LARGOU!"). Amarra os dois
  planos numa frase só.
- **O número tem seu tempo**: "14.79 / OURO" por 1,2 s, depois
  "1º LUGAR / CALI · COLÔMBIA" por 1,2 s, os dois sobre o congelado da prova.
- **Fecho**: frase de marca + `@yuri_caball` em pílula INK 60 %.

| Tipo | Linha 1 | Linha 2 |
|---|---|---|
| `duas` | DIN 74, dourado, y=352 | DIN 128 (encolhe até caber em 936 px), branco, y=462 |
| `numero` | Impact 220, dourado, y=420 | pílula DIN 60, y=572 |
| `titulo` | DIN 150, branco, y=395 | DIN 68, dourado, y=505 |
| `final` | DIN 124, branco, y=390 | pílula DIN 64 branco sobre INK 60 %, y=505 |

Sombra em todo texto: INK a190, deslocada (0, 5), blur 10.

## Layout fixo 9:16

- **Janela 4:5** 1080×1350 em y=270→1620 — a base encosta nos 300 px livres
  do Story (`B.SAFE_BOT["9x16"]`; o script faz `assert`).
- **Fundo**: a própria imagem ampliada, BoxBlur 30, brilho 0,72, saturação
  0,7 e véu INK a90. Nunca barra preta.
- **Filete** de 6 px acima da janela: metade verde, metade dourada.
- **Faixa fixa** no topo (y 150–255): local em dourado + "FRAME RUNNING T72".
- **Véu** no topo da janela (INK a180 → 0 entre y=270 e 700) para o texto ler
  sobre céu claro.
- **Texto só na zona y 300–600.** O atleta fica no terço de baixo da janela.

## Tratamento de imagem

- **Vídeo**: recortar a área útil, `hqdn3d=1.5:1.5:3:3`, `eq` leve de
  contraste/saturação, e `UnsharpMask(2.5, 60)` **depois** de ampliar.
  Ampliação máxima ~4,3× — acima disso o atleta vira borrão.
- **Fotos**: contraste e cor +5 %.
- **Exportação**: quadros PNG → `libx264 -preset slow -crf 18 -pix_fmt yuv420p
  -r 30 -an -movflags +faststart`. Sem áudio (trilha licenciada entra no app).

## Regras editoriais que o molde carrega

- **O texto só diz o que a imagem prova.** As fotos do trio são do mesmo dia,
  mas não da corrida: por isso "DE DIA:" e "À NOITE:". O "1º LUGAR" fica sobre
  a imagem da prova, não sobre o trio.
- **O número só aparece com o Yuri na tela.** Se entrar trecho de
  adversários, o número sai antes e o trecho ganha rótulo próprio
  (reel 01: "OS DEMAIS / CHEGAM DEPOIS").
- **Número de peito pixelado** em todas as fotos; terceiros sem autorização
  de imagem também (caixas medidas à mão, pixelate 12 px + blur 3).
- Todo número bate com o resultado oficial da ficha (`fonte_dados`).

## Variações já testadas (mesma prova)

- **Reel 01 — largada → chegada (14,2 s)**: a narrativa completa na ordem
  do treinador, com trecho da curva em janela mais fechada (Yuri longe) e o
  rótulo separado para os demais.
- **Reel 02 — só a chegada, em loop (6,2 s)**: começa e termina no **mesmo
  quadro congelado com a mesma cartela**, então a volta do loop é invisível;
  no meio, rebobinar de verdade (filtro `reverse`) e o replay em 0,5x.

## Checklist de um reel novo

1. Separar: 6–10 fotos de gente (ordem séria → solta), o trecho do bloco, o
   da largada e o da chegada. Amostrar o vídeo denso antes de descartar.
2. Medir à mão, no vídeo, a posição x do atleta em 4–5 instantes da chegada e
   o quadro exato do cruzamento.
3. Medir as caixas do número de peito e de rostos/placas de terceiros.
4. Escrever as 6–7 cartelas; conferir cada uma contra a regra "o que a imagem
   prova".
5. Manter os 300 quadros e as proporções da linha do tempo; se o material
   pedir, esticar o congelado, nunca o meio.
6. Gerar a folha de contato para revisar:
   `ffmpeg -i reel.mp4 -vf "fps=3,scale=270:480,tile=10x3" -frames:v 1 sheet.png`
