# Projeto CARTAS PARA CALI — vídeo-mosaico de despedida

> **Squad convocado:** `aiox-master` (Orion, orquestração) · `xquads-storytelling`
> (Matthew Dicks, Kindra Hall, Story Chief) · `xquads-copy-squad` (direção das
> instruções de gravação) · `maestro` (elementos gerados, se necessário) ·
> toolkit `yuri/` para cartelas e montagem.
>
> **Escrito em 10/09/2026.** Yuri viaja para Cali dia **12/09** — restam
> **2 dias** até o embarque. Este documento é o plano de execução, não um
> exercício conceitual: a parte que trava tudo é a captação, e ela precisa
> começar **hoje**.

---

## 1. A decisão que define o projeto

O pedido é "20 segundos de cada pessoa importante, e no final uma edição". A
armadilha é tratar isso como uma colagem de depoimentos. Vinte segundos por
pessoa, com oito pessoas, dá 2m40 de gente falando — e depoimento sequencial
cansa por volta do terceiro. Ninguém assiste até o fim, inclusive o Yuri.

O que sustenta a peça é o oposto: **cada pessoa entrega UM momento, e a edição
constrói a escalada.** É o princípio do Matthew Dicks — a história não é o
evento, é o instante de cinco segundos em que alguém mudou. A mãe não fala
"estou orgulhosa"; ela conta o dia em que percebeu que ele ia conseguir. O
Diego não diz "ele é dedicado"; ele conta o momento em que viu que a classe
estava errada e resolveu brigar.

Os 20 segundos viram, então, **teto de captação, não meta**. Grava-se 20, usa-se
de 6 a 12 na edição final. É essa folga que permite escolher o melhor trecho de
cada um em vez de aceitar o que veio.

## 2. Arquitetura narrativa — quatro movimentos

Estrutura Normal → Explosão → Novo Normal (Kindra Hall), adaptada para o
mosaico. A ordem das pessoas **não** é hierárquica (quem é mais próximo
primeiro): é emocional.

| Movimento | Quem entra | Função | Duração alvo |
|---|---|---|---|
| **1. De onde ele veio** | Família — mãe, pai, irmãos | Ancorar. Quem conheceu o Yuri antes da pista. | ~20s |
| **2. Quem construiu o atleta** | Sandro (pilates/reabilitação), Diego (treinador) | O ofício. A briga pela classificação justa. | ~25s |
| **3. Quem corre junto** | Amigos, colegas de treino, clube JR-SP | Pertencimento. O time por trás do individual. | ~20s |
| **4. O que esperam de Cali** | Todos, em corte rápido | A escalada. Frases curtas, uma emenda na outra. | ~25s |

Fecho: cartela com `RUMO A CALI` no sistema gráfico que já existe, e o silêncio
depois da última voz. **Alvo total: 1min30 a 2min.**

O movimento 4 é o que transforma a peça. Em vez de cada pessoa ter seu bloco
fechado, todos voltam no final em cortes de 2 a 3 segundos. É o recurso que dá
sensação de coro — muita gente torcendo pela mesma coisa.

## 3. Captação — o que dispara hoje

Esta é a única parte com prazo real. Vídeo não se recupera depois do embarque.

### 3.1 A mensagem para enviar a cada pessoa

Copiar e colar, trocando só a pergunta:

> Oi, [nome]! Estamos fazendo um vídeo surpresa para o Yuri antes de ele
> embarcar para a Colômbia, dia 12. Você grava um vídeo curto pra ele?
>
> **Como gravar:**
> • Celular **na vertical**, na altura dos olhos
> • Perto de uma janela ou de uma luz, **nunca com a luz atrás de você**
> • Lugar **silencioso** — som ruim estraga mais que imagem ruim
> • **Até 20 segundos.** Pode falar menos, sem problema
> • Fala **direto pro Yuri**, com "você", como se ele estivesse na sua frente
>
> **O que falar:** [PERGUNTA ESPECÍFICA — ver 3.2]
>
> Se errar, grava de novo e manda as duas. Manda **hoje** se der, ou até amanhã
> de manhã, no máximo.

### 3.2 A pergunta muda por pessoa — e é isso que salva o material

Perguntar "manda um recado" produz o mesmo vídeo genérico oito vezes. Cada
pessoa recebe uma pergunta que só ela pode responder:

| Pessoa | Pergunta a enviar |
|---|---|
| **Mãe / pai** | "Qual foi o momento em que você percebeu que ele ia conseguir? Conta esse dia." |
| **Irmãos** | "O que você vê nele que as outras pessoas não veem?" |
| **Diego (treinador)** | "Conta o dia em que você viu que a classificação dele estava errada e resolveu brigar por isso." |
| **Sandro (pilates/reabilitação)** | "Como ele estava quando te conheceu, e como ele está agora?" |
| **Colegas de treino** | "O que ele faz no treino que ninguém vê?" |
| **Amigos** | "O que você vai estar fazendo no dia em que ele correr em Cali?" |
| **Todos (segunda pergunta curta)** | "Uma frase só: o que você quer que ele lembre quando estiver na linha de largada?" |

A última pergunta é a matéria-prima do movimento 4. Peça-a a **todo mundo**,
junto com a pergunta principal — são dois vídeos curtos por pessoa, não um.

### 3.3 Recepção

Tudo cai em `midia/2026-cali-despedida/_bruto/`, com nome
`<papel>-<nome>.mp4` — `mae-ana.mp4`, `treinador-diego.mp4`. WhatsApp comprime
vídeo: peça para enviarem **como documento/arquivo** quando possível, ou por
AirDrop se for presencial. Se vier comprimido, ainda serve — o vídeo é vertical
e vai para o Instagram ou para uma tela de celular.

## 4. Montagem — o que o toolkit já faz e o que falta

O `yuri/pecas.py` já monta reel 9:16 com cartelas, overlay sobre filmagem,
crossfade e trilha de áudio ambiente, via ffmpeg. Ele foi escrito para um caso
diferente — recortar trechos de **um** arquivo de footage por tempo (`t` e
`dur`) — e o mosaico precisa de **vários arquivos**, um por pessoa.

**A lacuna concreta:** `reel()` lê `cfg["footage"]` como caminho único. Para
este projeto, cada cena precisa apontar seu próprio arquivo. É uma mudança
pequena e localizada: aceitar `c["arquivo"]` na cena e cair para o
`footage` global quando ausente. Mantém tudo que já funciona e destrava o
mosaico. **Estimativa: 30 a 40 minutos**, com o resto do pipeline intacto.

Também entram:

- **Normalização** — celulares diferentes geram resolução, rotação e volume
  diferentes. Padronizar em 1080×1920, 30fps, e normalizar o áudio (`loudnorm`
  do ffmpeg) para ninguém sair mais alto que os outros.
- **Cartela de nome** — a cada pessoa nova, o nome e o papel entram em faixa
  discreta sobre a imagem, no sistema gráfico do projeto. Reaproveita
  `_overlay_reel()`.
- **Legenda queimada** — áudio de celular falha; legenda garante compreensão e
  permite assistir sem som. Este é o item mais custoso em tempo.
- **Respeito à base** — se for para Story, os 300px inferiores continuam
  reservados. `scripts/verifica_pecas.py` não cobre vídeo ainda; a checagem
  aqui é visual.

## 5. Skills — quem faz o quê

| Etapa | Skill / agente | Papel concreto |
|---|---|---|
| Orquestração e sequência | `aiox-master` (Orion) | Mantém o prazo e a ordem de execução |
| Arquitetura narrativa | `xquads-storytelling` — Matthew Dicks, Kindra Hall | Momento de cinco segundos; Normal→Explosão→Novo Normal |
| Perguntas de captação | `xquads-copy-squad` | Formulação que evita resposta genérica |
| Seleção dos melhores trechos | `xquads-storytelling` — Story Chief | Escolhe o corte de cada depoimento e a ordem |
| Cartelas e identidade | toolkit `yuri/brand.py` | Cor, fonte, moldura já consolidadas |
| Montagem e transição | toolkit `yuri/pecas.py` + ffmpeg | Cortes, crossfade, áudio, render final |
| Elementos gerados | `maestro` | **Só se necessário** — ver §6 |
| Verificação | `scripts/verifica_pecas.py` + revisão visual | Formato e área segura |

## 6. Uma ressalva sobre "elementos"

O pedido menciona elementos e transições. Vale uma posição franca: numa peça
cujo valor inteiro está na verdade dos depoimentos, efeito visual chamativo
**trabalha contra**. Transição de fade simples, nome em tipografia limpa,
silêncio nos momentos certos — isso valoriza. Partícula animada, glitch e
zoom agressivo transformam emoção em publicidade.

A proposta é usar o sistema gráfico que já existe (ouro, DIN condensada,
moldura discreta) e reservar o `maestro` para no máximo uma peça de abertura.
Qualquer geração paga passa por cotação e aprovação explícita antes de rodar.

## 7. Cronograma até o embarque

| Quando | O quê | Quem |
|---|---|---|
| **10/09, hoje** | Fechar a lista de pessoas e disparar as mensagens | Danilo |
| **10/09, noite** | Ajuste no toolkit para múltiplos arquivos por cena | Codex |
| **11/09, manhã** | Recepção e normalização do que chegou; cobrar quem faltou | Ambos |
| **11/09, tarde** | Seleção dos trechos, ordem final, cartelas | Codex + Story Chief |
| **11/09, noite** | Primeiro corte completo para você revisar | Codex |
| **12/09, manhã** | Ajustes, legendas, render final | Codex |
| **12/09** | Entrega antes do embarque | — |

**O risco real é a captação, não a edição.** Se até a manhã de 11/09 tiverem
chegado poucos vídeos, o plano se adapta: menos pessoas com mais tempo cada,
mantendo os quatro movimentos. O que não se recupera é o vídeo que ninguém
gravou.

## 8. Decisões que dependem de você

1. **Destino da peça** — vídeo íntimo para o Yuri assistir, conteúdo público no
   Instagram, ou os dois (o corte público exige cuidado extra com o que a
   família expõe).
2. **Lista de pessoas** — nomes e papéis, para eu preparar a pergunta de cada um.
3. **Formato de gravação** — celular de cada um à distância, ou você grava
   presencialmente.
4. **Se há material de arquivo** — foto de infância, vídeo antigo, imagem da
   adoção. Isso abriria o movimento 1 com força que depoimento nenhum alcança.

