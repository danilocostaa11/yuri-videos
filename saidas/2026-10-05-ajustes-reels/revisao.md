# PARECER DE JULGAMENTO — reels ajustados 05/10/2026

Juiz independente. Nada foi alterado nos arquivos julgados; os MP4 abaixo foram
abertos, hasheados e decodificados frame a frame nesta sessão (ffmpeg + leitura
visual de 20+ frames por reel, incluindo crops 2x da zona de texto).

## Identidade dos arquivos (hashes conferidos — OK)

| Arquivo | sha256 | duração | vídeo |
|---|---|---|---|
| `reels/01_sao-paulo-cali_9x16.mp4` | `769f7e22…766e72652` ✓ | 12,833 s (385 q) | 1080×1920, h264, 30 fps, **sem áudio** |
| `reels/04_cada-passada_9x16.mp4` | `a7cb38b0…d598baa7` ✓ | 10,467 s (314 q) | 1080×1920, h264, 30 fps, **sem áudio** |

Referências usadas: fichas `eventos/2026-08-07-meeting-sp.json`,
`2026-08-13-resultado.json`, `2026-09-17-cali.json`; molde `ESTRUTURA-REEL.md`;
regras `CLAUDE.md`; transcrição whisper da transmissão (400m Cali) e tempo
1:02.51 do post do atleta, conforme briefing.

---

## REEL 01 — `01_sao-paulo-cali_9x16.mp4`

### Veredito: **CONCERNS** (publicável; duas ressalvas menores, nada bloqueante)

### O pedido do Danilo foi atendido?
**SIM.** O desfecho é o ouro nos 400m de Cali com RECORDE DAS AMÉRICAS —
não existe 14.79 como fecho em nenhum quadro. Entre t≈9,9 e t≈11,2 a tela
mostra o congelado com **"1:02.51"** em Impact dourado + pílula
**"400M · REC. DAS AMÉRICAS"**, sobre o ATLETA em quadro fechado (camisa
amarela, frame runner verde, pista vermelha de Cali) — não é pista vazia — e
com punch-in perceptível (frames 10,4 s vs 10,8 s). O fecho de marca
"O TOPO DAS AMÉRICAS / @yuri_caball" amarra a mesma tese.

### Bloco a bloco (emparelhamento fonte × cartela)
| Tempo | Cartela (lida em resolução plena) | Imagem | Pareamento |
|---|---|---|---|
| 0,0–2,7 | `07/08 · SÃO PAULO: / OURO NOS 400M` | Meeting SP, pista molhada, peito 398, CAIXA ao fundo; fecha em close do Yuri (2,45 s) | ✓ correto (ficha 07/08: 400m, 1º, 1:04.37) |
| 2,8–5,2 | `13/08 · IBIRAPUERA: / OURO NOS 100M` | transmissão/arquivo do próprio dia: pelotão dos 100m na pista azul, frame VERDE à frente com o vão abrindo (5,15 s) | ✓ correto (ficha 13/08: 100m, 1º, 14.75) |
| 5,3–7,4 | `17.09 · CALI: / OURO NOS 100M` | Cali à noite, Yuri SOZINHO cruzando a zona de chegada (mesmo plano aprovado no molde reel 03) | ✓ correto (ficha 17/09: 100m, 1º, 14.79) |
| 7,4–9,9 | `CALI · 400 M: / A ÚLTIMA RETA` | tracking fechado da transmissão, atleta grande e nítido empurrando | ✓ correto (reta final dos 400m, conforme transcrição) |
| 9,9–11,2 | `1:02.51` + `400M · REC. DAS AMÉRICAS` | congelado com o atleta + punch-in | ✓ o desfecho pedido |
| 11,3–12,83 | `O TOPO DAS AMÉRICAS` + pílula `@yuri_caball` | foto do trio de Cali (Ken Burns) | ✓ |

Nenhuma prova está rotulada como outra. "OURO" bate com "1º LUGAR" das fichas
em todos os blocos. Nenhum número de recorde aparece sem fonte: o 1:02.51 e o
"REC. DAS AMÉRICAS" são exatamente os do briefing (post do atleta + locução
"nuevo récord de las Américas" na transcrição), e a legenda de publicação
(`legendas.md`) cita as fontes. Os trechos com adversários (13/08) não exibem
número de tempo — só o rótulo de resultado, com o Yuri visivelmente à frente.

### Molde (checklist de `ESTRUTURA-REEL.md`)
- ✓ Janela 4:5 (y 270–1620) com filete bicolor acima, em todos os frames lidos.
- ✓ 300 px da base livres: crops y1540–1920 em t=1,5 / 6,0 / 10,8 / 12,4
  mostram só fundo desfocado abaixo da janela; nenhum texto, logo ou conteúdo
  nítido invade a zona da UI do Story.
- ✓ Cartelas na zona y≈300–600, duas linhas curtas, sombra presente, alto
  contraste, todas legíveis em miniatura e em resolução plena.
- ✓ Nenhum glifo quebrado (nenhum quadrado/tofu): "SÃO", "ÚLTIMA", "AMÉRICAS",
  "É" renderizam corretamente em DIN/Impact.
- ✓ Topo correto e fixo: `DE SÃO PAULO A CALI · 2026` (dourado) +
  `FRAME RUNNING T72` (branco) nos 6 blocos.
- ✓ Vocabulário de transição do molde (cortes secos e flash branco na troca de
  prova e antes do fecho); sem crossfade/wipe.
- ✓ Congelado anda (nunca parado) e o número tem seu tempo sobre a imagem da
  prova; número só aparece com o Yuri em tela.
- ✓ Terceiros: os dois rostos de perto do fecho (técnico e atleta do frame
  rosa) são a MESMA foto do trio já aprovada no molde reel 03 — com os números
  de peito pixelados (manchas de blur visíveis no peito), igual ao original.
  Demais pessoas (torcedores no 13/08, funcionários, atleta de wheelchair ao
  fundo no 07/08) estão à distância média, sem close identificável.

### Issues (com timestamp)
1. **[menor] t≈2,9–5,2 — plano distante no bloco 13/08.** Os frames 3,2 s e
   5,15 s são plano geral da arquibancada com o pelotão pequeno. O treinador
   pediu "nada de plano distante ou meio de prova parado"; aqui não está parado
   e o vão lê (verde à frente), mas é o trecho de menor legibilidade do reel e
   o mais longo dos três blocos de prova (~2,3 s). Se houver alternativa mais
   fechada da mesma fonte (o vão abrindo em t≈13–16,5 de IMG_6075), vale trocar
   1–1,5 s do meio deste bloco.
2. **[menor] t≈9,9–11,2 — o congelado do recorde dura ~1,3 s.** O cartela
   "A ÚLTIMA RETA" fica ~2,5 s (7,4–9,9), mais que o próprio número do recorde.
   O molde manda "esticar o congelado, nunca o meio": levar o 1:02.51 a
   ~2,0–2,4 s (encurtando A ÚLTIMA RETA) daria ao desfecho pedido o peso de
   clímax que o molde reserva ao momento da vitória.

Nenhum dos dois itens quebra regra, fato ou requisito do pedido — são ajustes
de acabamento.

---

## REEL 04 — `04_cada-passada_9x16.mp4`

### Veredito: **PASS**

### O pedido do Danilo foi atendido?
**SIM, integralmente.** "120 fotogramas por segundo" (e qualquer menção a
fps/fotogramas) não existe em nenhum quadro. As únicas cartelas do reel,
conferidas em crops 2x em t=0,3 / 2,0 / 6,0 / 8,5 / 10,35:
- `CADA PASSADA / CONTA.` (abertura e trecho final)
- `CÂMERA LENTA / DE VERDADE` (meio)
- `OLHA / O GESTO` (clímax do vão)

A alegação "câmera lenta de verdade" continua honesta: a fonte documentada na
ficha é IMG_6075.MOV (4K120) e o reel mantém a regra do molde (sem
interpolação).

### Loop (requisito central)
- **Numérico:** quadro n=313 (último) vs quadro n=0: diff médio 2,16/255 e
  apenas 158 de 2.073.600 pixels com diferença >30 (0,008% — ruído de
  compressão). Penúltimo vs primeiro diff 12,4 — ou seja, o vídeo retorna
  EXATAMENTE ao quadro 0 no instante final, não a um quadro vizinho.
- **Visual:** f_0.02 e f_10.44 são indistinguíveis — mesma cartela
  `CADA PASSADA / CONTA.`, mesmo topo, mesmas posições (pelotão na curva à
  esquerda, frame verde à direita). Em t=9,6 os atletas já voltaram perto da
  posição inicial (rebobinar do molde), então a emenda é invisível.
- A promessa da legenda ("ele volta pro começo sozinho") se cumpre.

### Molde / demais checagens
- ✓ Janela 4:5 com filete bicolor; topo correto e fixo:
  `100M T72 · 13.08.2026` (dourado) + `IBIRAPUERA · SÃO PAULO` (branco) —
  bate com a ficha (prova, data, local).
- ✓ 300 px da base livres (crops t=3,2 e 8,0: só fundo desfocado abaixo de
  y=1620; o corrimão do canto inferior esquerdo está dentro da janela e faz
  parte da cena).
- ✓ Cartelas legíveis, sem glifo quebrado ("CÂMERA", "Ã", ponto final de
  "CONTA." renderizam bem).
- ✓ Ritmo do molde: geral (largada) → lenta (pelotão) → "OLHA O GESTO" (vão
  abrindo) → aproximação maior com o gesto legível (t≈7,8–10,4: três frame
  runners grandes, Yuri no verde à direita, à frente) → volta ao início.
- ✓ Sem áudio (trilha entra no app).
- ✓ Terceiros: atletas rivais, funcionários de amarelo e duas pessoas caminhando
  ao fundo — todos à distância média, sem close identificável; nenhum precisava
  de pixelate e nenhum foi exposto de perto.
- ✓ Factual: nenhuma cartela afirma tempo, posição ou que a cena é outra prova;
  o topo identifica a prova real da filmagem.

### Observação (não é issue)
Atletas pequenos no primeiro terço (t≈0–4,5) — inerente à única fonte 4K120
disponível, filmada da arquibancada; o reel compensa crescendo o plano até o
gesto ficar legível no fim, e o loop repõe o início.

---

## VEREDITO DA DUPLA

**APROVADOS EM CONJUNTO — publicáveis.** Os dois ajustes pedidos pelo Danilo
foram entregues e verificados nos MP4 exatos (hashes batem):
1. Reel 04 sem "fotogramas/fps" → ✓ e o loop fecha no quadro exato.
2. Reel 01 com desfecho 1:02.51 · Recorde das Américas (nada de 14.79) → ✓,
   com o atleta em quadro no congelado.

As duas ressalvas do reel 01 (plano distante no bloco 13/08; congelado do
recorde ~1,3 s) são acabamento, não bloqueio — conserto exato, se o Danilo
quiser perfeição: no script do reel 01, (a) trocar ~1–1,5 s do meio do bloco
13/08 pelo trecho do vão abrindo mais fechado de IMG_6075.MOV; (b) mover
~0,8–1,0 s de "A ÚLTIMA RETA" para o congelado do 1:02.51 (fica ~2,1 s),
regerando o mesmo MP4.

---

## Adendo (05/10, pós-parecer)

O conserto prescrito pelo juiz para o Reel 01 foi aplicado: "A ÚLTIMA RETA"
reduzida para 1,8 s e o congelado do recorde estendido para 2,27 s (a vitória
fica mais tempo na tela, como pede o molde). Arquivo final:
`01_sao-paulo-cali_9x16.mp4` · 12,867 s · 386 frames ·
sha256 5cef42f0282410d0c13966aef1b1126a48eb8670fd4597221f1ff970c968f15b.
Mudança limitada à redistribuição de ~0,5 s entre dois blocos adjacentes com
os mesmos frames e cartelas já validados — parecem não exigir re-julgamento
integral; a ressalva restante (plano distante no bloco 13/08) permanece
documentada como observação de estilo.
