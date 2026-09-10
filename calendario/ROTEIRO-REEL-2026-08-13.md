# Roteiro — Reel 9:16 · 13/08/2026

**Evento:** Circuito Loterias Caixa — Fase Internacional
**Local:** Estádio do Ibirapuera, São Paulo · **Data:** 13/08/2026
**Território:** *O NÚMERO — e a conta por trás dele*
**Conflito:** luta por classificação justa. **Nunca** superação / inspiração.

---

## ⚠️ Descoberta que muda a peça — ler antes de tudo

`eventos/2026-08-13-resultado.json`, no campo `nota_midia`, afirma:

> "O footage do reel (IMG_6075.MOV, 4K120, 9:16 nativo) é plano aberto do
> estádio: serve de textura sob o véu, **NÃO é close da prova**."

**Isso está errado.** Amostragem densa do arquivo (1 fps no arquivo inteiro,
depois 4 fps na janela 11–21s, depois crops em resolução plena) mostra que
`IMG_6075.MOV` **contém a prova dos 100m T72 inteira**: os atletas parados na
linha, a largada, o pelotão junto, e o frame verde se descolando até abrir um
vão enorme.

Evidência que sustenta a identificação — quatro sinais convergentes:

1. **Horário do arquivo:** 10:55, o mesmo horário da largada dos 100m T72.
2. **Modalidade confirmada no crop em resolução plena** (t≈20s): frame de três
   rodas, sem pedais, com apoio peitoral e guidão — é Petra, não bicicleta.
   O atleta empurra com os pés no chão.
3. **Número de peito 212 no frame verde** — o mesmo 212 que aparece legível na
   captura da transmissão `IMG_6084.jpg`, onde o frame verde é o do Yuri.
4. **Comportamento de prova, não de aquecimento:** o pelotão sai junto de uma
   linha, corre em raias e se estica; um atleta abre vantagem progressiva.

> Esta é exatamente a armadilha que o `CLAUDE.md` já registra: *"Antes de
> descartar footage longo, amostrar denso. Já concluí errado que não havia
> filmagem de prova — havia."* Aconteceu de novo, com o mesmo arquivo.
> **Corrigir a `nota_midia` da ficha** antes de regerar qualquer peça.

**O que o vídeo NÃO prova, e portanto nenhuma cartela pode dizer:** o instante
exato do cruzamento da linha de chegada. A câmera é da arquibancada e faz uma
panorâmica longa; não há pórtico de chegada identificável no quadro. A imagem
da chegada com vantagem é a da transmissão (`IMG_6097.PNG`) — é ela que carrega
esse texto, não o vídeo.

---

## Trava factual

| Fato | Valor | Fonte |
|---|---|---|
| 100m T72 · 10:55 | **1º lugar · 14.75** · vento +0.7 | app "Resultados Oficiais", print 12:22 |
| 400m T72 · Série 7 | **1º lugar · 1:02.83** · vento −1.2 | placar LYNX, foto `IMG_6114.jpg` |
| 2º lugar nos 400m | André Cruz (URECE) · **1:14.01** | mesmo placar LYNX |
| **Vantagem nos 400m** | **11,18s** (1:14.01 − 1:02.83) | aritmética sobre o placar |
| Marca anterior dele nos 400m | 1:04.37 (07/08/2026) | Resultados Oficiais do Meeting |
| Intervalo entre as provas | 5h25 | 10:55 e 16:20 |

> 1. **NÃO houve recorde nos 100m.** O campo "Recorde" do app veio vazio. O
>    recorde brasileiro da prova segue 14.37 (01/12/2025) — do próprio Yuri.
>    Portanto **14.75 não é recorde nem pode ser sugerido como tal.**
> 2. **PROIBIDO "recorde brasileiro" nos 400m.** Homologação não confirmada.
> 3. O placar LYNX traz o cabeçalho **16:22** e o "Time: 1:02.77" (tempo bruto
>    do sistema). A peça usa **1:02.83**, que é o tempo oficial da linha do
>    Yuri, e **5h25** de intervalo, conforme já fixado nas legendas.
> 4. **Nenhuma cartela usa data relativa.** Nada de "hoje" / "ontem".

### Por que a vantagem de 11 segundos é o achado da peça

O placar do 400m estava na pasta desde 16:25 e ninguém tinha lido a **segunda
linha**. 1:02.83 sozinho é um número que o público não sabe avaliar — não tem
régua. `1:14.01` do segundo colocado dá a régua, e a conta aparece: **11
segundos**. É o número mais dramático do dia, é 100% oficial, e a prova dele
está numa única imagem que já temos. É ele que fecha o território: *o número é
o fim da conta.*

---

## Inventário de planos verificados

**Vídeo — `IMG_6075.MOV`** (26,20s · 4K · 120 fps · rotation −90 · 9:16 nativo ·
áudio AAC estéreo 48 kHz). Timecodes conferidos quadro a quadro:

| Janela | O que há de fato |
|---|---|
| 4,0 – 9,4 s | atletas parados na linha, staff em volta — plano aberto |
| 9,4 – 10,5 s | **a largada** — o pelotão sai |
| 10,5 – 13,0 s | pelotão junto, correndo |
| **13,0 – 16,5 s** | **o frame verde (212) se descola — o vão abre** ← núcleo |
| 16,5 – 19,0 s | sozinho, vão grande, perseguidores caindo para trás |
| 19,0 – 26,2 s | desaceleração e volta, sozinho, depois a área das tendas |

`IMG_6073.MOV` e `IMG_6074.MOV` (13,5s e 24,2s): panorâmicas da arquibancada com
a pista praticamente vazia. **Não entram no corte** — não têm prova nem ação.
Ficam de reserva para textura, se algum dia faltar cobertura.

**Stills** — as capturas da transmissão são **16:9 deitadas** e precisam de
tratamento para 9:16 (ver notas técnicas):

| Arquivo | Formato | O que mostra |
|---|---|---|
| `IMG_6096.PNG` | 16:9 | largada vista da transmissão, raias numeradas |
| `IMG_6084.jpg` / `IMG_6088.jpg` | 16:9 | quatro frames lado a lado, Yuri de verde, peito **212** |
| `IMG_6090/6091/6092.PNG` | 16:9 | closes do Yuri em esforço, camiseta vermelha |
| `IMG_6093/6094.PNG` | 16:9 | closes com a bandeira BRASIL PARALÍMPICO no quadro |
| `IMG_6097.PNG` | 16:9 | plano aberto — Yuri à frente, perseguidores atrás |
| `IMG_6114.jpg` | 16:9 | **placar oficial LYNX do 400m** |
| `IMG_6076/6077/6078.jpg` | 9:16 nativo | pós-prova 10:57, Yuri no frame verde, banner CPB |

---

## Estrutura narrativa — ABT (Park Howell)

O ABT é a espinha certa para 26 segundos: é a única estrutura que cabe num
Reel sem virar lista. As três batidas:

- **E (montagem):** ele vence os 100m — 14.75, primeiro lugar, 10:55.
- **MAS (virada):** entre aquela prova e a próxima existem 5h25 que ninguém
  filma — e é na segunda que está o número de verdade.
- **PORTANTO (resolução):** 1:02.83, com 11 segundos de vantagem. Aos 19 anos,
  na classe T72. O número é o fim da conta.

A escolha de território manda o número na frente e a emoção atrás. Por isso
nenhuma cartela adjetiva o atleta: **quem adjetiva é o cronômetro.** É também
o que mantém a peça fora do vocabulário capacitista — não se elogia o esforço,
se publica o resultado, como se faria com qualquer atleta.

---

# 1. REEL PRINCIPAL — 26,5 s

| tempo (s) | plano (arquivo real) | ação na tela | texto na tela | ritmo / corte |
|---|---|---|---|---|
| **0,0 – 3,4** | `IMG_6075.MOV` t 13,0→14,7 @ **0,5×** | O frame verde se descola do pelotão. O vão abre no eixo horizontal, da esquerda para a direita. | **`14.75`** entra em 0,5s, corpo enorme, centro-alto.<br>Em 2,0s, embaixo dele: `100m T72 · 1º LUGAR` | **Abre em movimento. Sem logo, sem vinheta.** Primeiro quadro já é a corrida. |
| **3,4 – 6,0** | `IMG_6075.MOV` t 14,7→17,3 @ **1×** | Ele limpa o pelotão de vez; os perseguidores saem do quadro. | — (segura o `100m T72 · 1º LUGAR` mais 0,8s e sai) | **Rampa de velocidade, não corte.** O 0,5× acelera para 1× dentro do mesmo plano. |
| **6,0 – 8,2** | `IMG_6092.PNG` (close, 16:9 → corte 9:16 no atleta) | Close do Yuri em esforço, camiseta vermelha, frame verde. Push-in lento de 6%. | `10:55` (canto superior, discreto) | Corte seco. Começa o relógio. |
| **8,2 – 10,6** | Cartela preta (sem imagem) sobre o ambiente | Só tipografia, centralizada. | **`5h25 depois`** | Corte seco. **O respiro da peça** — o vazio na tela é o vazio do intervalo. |
| **10,6 – 13,6** | `IMG_6114.jpg` (placar LYNX) | Entra fechado na 1ª linha do placar — `1 · YURI COSTA · JR-SP · T72 · 1:02.83`. | **`1:02.83`** | Corte seco. A prova documental entra em cena. |
| **13,6 – 17,2** | `IMG_6114.jpg` (mesmo arquivo) | **Pull-back** revelando a 2ª linha — `2 · ANDRE CRUZ · 1:14.01`. O olho compara sozinho. | `2º lugar: 1:14.01`<br>em 15,4s: **`11 SEGUNDOS`** | Sem corte — o movimento de câmera *é* a revelação. Beat mais alto da peça. |
| **17,2 – 20,0** | `IMG_6097.PNG` (16:9 → corte 9:16) | Plano aberto: ele à frente, os perseguidores atrás. Push-in de 8%. | `19 ANOS · SUB20` | Corte seco. Volta do documento para o atleta. |
| **20,0 – 23,0** | `IMG_6078.jpg` (9:16 nativo) | Pós-prova, ele no frame verde junto ao banner do Comitê Paralímpico Brasileiro. Push-in muito lento. | `T72 · FRAME RUNNING`<br>menor, embaixo: `no Brasil, Petra` | Corte seco. Cai o ritmo, prepara o fecho. |
| **23,0 – 26,5** | Cartela final sobre `IMG_6076.jpg` escurecida a 55% | Imagem quase parada; a tipografia domina. | **`DOIS OUROS.`**<br>**`UM DIA.`**<br>rodapé: `YURI COSTA · T72 · @yuri_caball` | Fade curto (0,3s) para a cartela. **Fecha sem som.** |

### Onde está o slow motion e por quê

Uma só passagem, de propósito: **t 13,0→14,7 a 0,5×** (120 fps → reprodução a
60 fps).

Em velocidade real, vista da arquibancada, a separação dura menos de dois
segundos e o olho lê "um borrão passando". Em 0,5× o espectador **vê o vão
crescer** — a diferença entre "ele estava na frente" e "ele *ficou* na frente".
É a única imagem que temos que transforma um número de placar em algo que
acontece diante de quem assiste. Não é enfeite: é a montagem da conta que o
placar vai fechar aos 13,6s.

A **rampa de volta para 1×** aos 3,4s é igualmente proposital — o mundo volta à
velocidade normal e o corte para o close chega com energia, em vez de arrastar.

O resto da peça roda a 1×. Slow motion em tudo achataria o contraste e faria a
peça parecer publicidade, não resultado.

### Áudio

Ambiente da própria gravação. Leito contínuo extraído de `IMG_6075.MOV` a
**1× o tempo todo** (sugestão: `-ss 9 -t 26`), correndo por baixo da peça
inteira, a ~0,8 de volume, com fade-in de 0,4s e fade-out de 0,6s no final.

> **Não aplicar `atempo` no trecho em slow motion.** Áudio a 0,5× vira rosnado.
> A imagem desacelera, o som segue no tempo real — ninguém percebe, e é o que
> mantém a torcida e o PA com textura natural.

Nenhuma trilha de terceiro. Se o usuário quiser música, ela entra por cima no
app, com faixa licenciada.

---

# 2. VERSÃO STORIES — 15,0 s

Mesmo território, cortado no osso. Sai o beat do `19 anos` e sai o pós-prova;
fica a conta.

| tempo (s) | plano (arquivo real) | ação na tela | texto na tela | ritmo / corte |
|---|---|---|---|---|
| **0,0 – 3,0** | `IMG_6075.MOV` t 13,2→14,7 @ **0,5×** | O vão abre entre o frame verde e o pelotão. | **`14.75`** em 0,4s | Abre em movimento. Sem vinheta. |
| **3,0 – 5,4** | `IMG_6092.PNG` (corte 9:16) | Close em esforço. Push-in de 5%. | `100m T72 · 1º LUGAR` | Corte seco. |
| **5,4 – 7,4** | Cartela preta | Só tipografia. | **`5h25 depois`** | Corte seco. O respiro. |
| **7,4 – 11,2** | `IMG_6114.jpg` (placar LYNX) | Entra na 1ª linha e faz pull-back até mostrar a 2ª. | `1:02.83 · 1º` → em 9,6s: **`11s à frente`** | Sem corte; o pull-back revela. |
| **11,2 – 15,0** | Cartela final sobre `IMG_6078.jpg` escurecida a 55% | Tipografia sobre imagem quase parada. | **`DOIS OUROS.`**<br>**`UM DIA.`**<br>rodapé: `T72 · @yuri_caball` | Fade 0,3s. Fecha mudo. |

> Nos Stories a base de **300px** é ainda mais crítica: a barra de resposta e o
> "enviar mensagem" comem esse rodapé. O `@yuri_caball` do último card tem que
> ficar **acima** de y=1620, não colado na borda.

---

# 3. Dois ganchos de abertura

### Opção A — **O VÃO** *(recomendada)*

Primeiro quadro é `IMG_6075.MOV` t 13,0 em 0,5×: o frame verde descolando do
pelotão. `14.75` entra aos 0,5s.

- O quadro **se move** e a leitura é instantânea mesmo em miniatura e mudo:
  alguém está indo embora dos outros. Não exige ler nada para entender.
- O verde do frame contra o azul da pista é o maior contraste cromático da
  pasta inteira — sobrevive ao thumbnail.
- Dramaturgicamente, guarda o placar para o fim. **Prova é resolução, não
  abertura:** o número bate mais forte depois que a pessoa viu o que o produziu.
- O gesto de "abrir vantagem" é o argumento visual do território — a conta
  sendo feita na tela, antes do resultado.

### Opção B — **O PLACAR PRIMEIRO**

Primeiro quadro é `IMG_6114.jpg` fechado na 1ª linha, com pull-back imediato
revelando `1:14.01` do segundo colocado. Texto: `1º 1:02.83 / 2º 1:14.01`. Só
então corta para a corrida.

- Controle de enquadramento à la Klaff: entra pela evidência e força a pergunta
  "quem é esse cara?".
- Funciona bem para público que já é de atletismo e lê placar rápido.

### Qual eu recomendo, e por quê

**A.** Duas razões, uma de plataforma e uma de dramaturgia.

**Plataforma:** o Reel é julgado no primeiro segundo, mudo, num quadrado
pequeno. A Opção B começa com um *screenshot denso de texto azul* — que no
feed lê como "print administrativo" e perde o teste de rolagem. A Opção A
começa com movimento e cor.

**Dramaturgia:** a Opção B gasta a prova mais forte que temos antes de o
espectador ter motivo para se importar com ela. O número `1:14.01` só é
interessante depois que existe um personagem. A Opção A constrói o personagem
em 6 segundos e **depois** apresenta o documento — que aí funciona como
veredito, não como abertura.

> A Opção B não é desperdício: **ela é a versão certa para o Story avulso** de
> placar, publicado sozinho, para quem já acompanha. Guardar para esse uso.

---

## Notas técnicas de montagem

**Formato e zona segura.** Saída 1080×1920. `IMG_6075.MOV` tem `rotation=-90` e
o ffmpeg aplica a rotação sozinho — sai 2160×3840, é só escalar para 1080×1920,
sem `transpose`. **Os 300px de baixo ficam livres** (`SAFE_BOT`): nenhuma
tipografia abaixo de y=1620. No topo, deixar ~220px livres para o cabeçalho
do Reels. Faixa útil de texto: **y=260 a y=1600**.

**Os stills 16:9.** As capturas da transmissão são deitadas (2868×1320 e
1320×699). Duas saídas, escolher por plano:

- **Closes** (`IMG_6090/6092/6093/6094`): Yuri está centralizado — cortar
  9:16 direto no atleta, full-bleed. É o tratamento preferido; sem tarja.
- **Placar** (`IMG_6114`) **e planos abertos** (`IMG_6097`, `IMG_6096`): não
  sobrevivem ao corte 9:16 sem perder informação. Usar faixa central com o
  próprio quadro desfocado e ampliado ao fundo, e **movimento de câmera dentro
  da imagem** (push-in / pull-back) para não parecer um print colado.

**Velocidade.** Fonte a 120 fps. Para 0,5×: `setpts=2.0*PTS`, saída a 60 fps.
Para 0,25×, se algum dia for usado: `setpts=4.0*PTS`. A rampa dos 3,4s é uma
interpolação de `setpts` entre os dois trechos, ou dois cortes encostados com
crossfade de 2 quadros — o segundo é mais barato e ninguém nota.

**Máquina.** Vale a regra do projeto: `nice -n 10 ffmpeg -threads 4`. Decodificar
4K120 HEVC é o passo lento da peça — render dos stills primeiro, vídeo por
último. Ao concatenar, **re-encodar o áudio**.

**Ken Burns em tudo que é still.** Nenhuma imagem parada fica parada: 5% a 8%
de push-in ou pull-back ao longo do plano. Sem isso a peça morre nos beats 3 a 8.

---

## Antes de publicar

- [ ] Corrigir `nota_midia` em `eventos/2026-08-13-resultado.json` — `IMG_6075.MOV`
      **é** filmagem da prova dos 100m, não textura
- [ ] `14.75`, `1:02.83` e `1:14.01` conferidos contra os prints (12:22 e 16:25)
- [ ] A palavra "recorde" **não** aparece em nenhuma cartela
- [ ] Nenhuma cartela descreve o vídeo como "o instante da chegada"
- [ ] Nenhuma data relativa em cartela
- [ ] Tipografia toda acima de y=1620
- [ ] Áudio: só ambiente de `IMG_6075.MOV`, sem `atempo` no trecho lento
- [ ] Legenda do Reel: usar a do item 4 de `calendario/LEGENDAS-2026-08-13.md`
- [ ] Registrar em `calendario/publicados.csv`

---

## Legenda que acompanha esta peça

Já pronta em `calendario/LEGENDAS-2026-08-13.md` (item 4). Vale considerar a
atualização abaixo, agora que a vantagem de 11s está documentada:

```
14.75 nos 100. 1:02.83 nos 400. Os dois em primeiro, no Ibirapuera.
Nos 400, o segundo colocado cruzou em 1:14.01 — onze segundos depois.

No meio dos dois números, 5h25 que ninguém filma.
Segue aqui pra ver a conta por trás do próximo.
```

> Hashtags e marcações: bloco do item 2 de `LEGENDAS-2026-08-13.md`, no
> **primeiro comentário**. Marcações: `@brasilparalimpico` `@jrparadesporto`.
