# Projeto CARTAS PARA CALI — vídeo-mosaico de despedida

> **Squad convocado:** `aiox-master` (Orion, orquestração) · `xquads-storytelling`
> (Matthew Dicks, Kindra Hall, Story Chief) · `xquads-copy-squad` (perguntas de
> captação) · toolkit `yuri/` para cartelas, montagem e identidade.
>
> **Escrito em 10/09/2026, atualizado com o escopo real: ~20 pessoas**, família e
> amigos. Yuri embarca para Cali em **12/09** — restam **2 dias**.

---

## 1. O que muda com 20 pessoas

Vinte pessoas a 20 segundos cada dá **6min40 de material bruto**. Se cada uma
aparecesse por igual num corte sequencial, o vídeo teria quase sete minutos e
ninguém chegaria ao fim — nem o Yuri.

Por outro lado, 20 pessoas é exatamente o que torna a peça forte, desde que a
edição pare de tratá-las como iguais. A referência aqui é coral, não fila: uma
voz puxa, outras respondem, e no fim todas cantam juntas.

Isso exige uma decisão que não dá para adiar: **nem todo mundo tem o mesmo
tempo de tela.** Não por importância pessoal, mas por função narrativa. E o
recurso que resolve o problema político disso é o movimento final — lá **todo
mundo aparece**, sem exceção, em cortes rápidos. Ninguém fica de fora do vídeo;
o que varia é quanto tempo cada um sustenta sozinho.

| Cenário | Duração | Leitura |
|---|---|---|
| Sequencial, todos por igual | **6m50** | Ninguém assiste até o fim |
| **Versão Yuri (íntima, completa)** | **~3m15** | Para ele assistir, sozinho ou com a família |
| **Corte público (Instagram)** | **~1m45** | O que vai ao ar no perfil |
| Corte curto (Story/Reels) | ~1m00 | Chamada para o corte completo |

A recomendação é produzir a **versão Yuri** primeiro. O corte público sai dela
por subtração, e não o contrário — o material íntimo é que define o que vale
mostrar.

## 2. Arquitetura em três camadas

Cada pessoa entra em uma camada. A definição é sua, mas o critério sugerido é
**proximidade da história**, não afeto.

| Camada | Quantas | Tempo na tela | Quem tipicamente |
|---|---|---|---|
| **Núcleo** | 5 a 6 | 10 a 12s cada | Mãe, pai, irmãos, Diego (treinador), Sandro (reabilitação) |
| **Círculo** | 8 a 10 | 5 a 6s cada | Avós, tios, primos, colegas de treino, amigos próximos |
| **Coro** | **todos os 20** | 2 a 3s cada | Todo mundo, incluindo núcleo e círculo |

O coro é a chave. É onde as 20 pessoas aparecem em sequência rápida dizendo uma
frase curta — e é o trecho que provoca a reação mais forte, porque revela de
uma vez o tamanho da torcida. Ele fecha o vídeo.

### Os quatro movimentos

1. **De onde ele veio** (~25s) — família do núcleo. Quem conheceu o Yuri antes
   da pista. Se houver foto ou vídeo antigo, é aqui que entra.
2. **Quem construiu o atleta** (~30s) — Diego e Sandro. O ofício e a briga pela
   classificação justa, que é o conflito real da história dele.
3. **Quem corre junto** (~50s) — o círculo inteiro, em cortes de 5 a 6s.
   Pertencimento: o time por trás de um esporte individual.
4. **O coro** (~50s) — os 20, em cortes de 2 a 3s, cada um com uma frase.
   Fecha em cartela `RUMO A CALI` e silêncio.

## 3. Captação — dispara hoje

Com 20 pessoas, a captação deixa de ser detalhe e vira o gargalo. Duas
consequências práticas: mande as mensagens **todas de uma vez, hoje**, e conte
com uma taxa de resposta abaixo de 100% — é normal chegarem 14 ou 16.

### 3.1 Mensagem para enviar

> Oi, [nome]! Estamos fazendo um vídeo surpresa pro Yuri antes de ele embarcar
> pra Colômbia, dia 12. Você grava um vídeo curtinho pra ele?
>
> **Como gravar:**
> • Celular **na vertical**, na altura dos olhos
> • Perto de uma janela ou luz — **nunca com a luz atrás de você**
> • Lugar **silencioso**: som ruim atrapalha mais que imagem ruim
> • **Até 20 segundos**
> • Fala **direto pro Yuri**, de "você", como se ele estivesse na sua frente
>
> **São dois vídeos:**
> 1. [PERGUNTA ESPECÍFICA — tabela abaixo]
> 2. **Uma frase só:** o que você quer que ele lembre na hora da largada?
>
> Manda **hoje** se der, ou até amanhã cedo no máximo.

O segundo vídeo é obrigatório para todos — ele é a matéria-prima do coro. É o
pedido mais barato de atender e o de maior rendimento na edição.

### 3.2 A pergunta muda por pessoa

Pedir "manda um recado" produz vinte vezes o mesmo vídeo. Cada pessoa recebe
uma pergunta que só ela consegue responder:

| Pessoa | Pergunta |
|---|---|
| **Mãe / pai** | "Qual foi o momento em que você percebeu que ele ia conseguir? Conta esse dia." |
| **Irmãos** | "O que você vê nele que as outras pessoas não veem?" |
| **Diego (treinador)** | "Conta o dia em que você viu que a classificação dele estava errada e resolveu brigar." |
| **Sandro (reabilitação)** | "Como ele estava quando te conheceu, e como ele está hoje?" |
| **Avós** | "O que você lembra dele pequeno que ninguém mais lembra?" |
| **Tios e primos** | "Qual foi a primeira vez que você pensou 'esse menino é atleta'?" |
| **Colegas de treino** | "O que ele faz no treino que ninguém vê?" |
| **Amigos** | "O que você vai estar fazendo no dia em que ele correr em Cali?" |

### 3.3 Recepção — o script já existe e está testado

Vinte celulares diferentes produzem vinte padrões: retrato e paisagem, 720p e
4K, 24 a 60fps, áudio de sussurro a estouro. Montar isso direto dá um vídeo que
pula de enquadramento e de volume a cada corte.

```bash
python3 scripts/recebe_depoimentos.py midia/2026-cali-despedida/_bruto
```

O script põe tudo em 1080×1920, 30fps, com áudio nivelado por EBU R128, e
relata o que cada arquivo era. Quem gravou **na horizontal** é encaixado inteiro
sobre fundo desfocado, sem cortar o rosto. Quem mandou **sem áudio** ou passou
de 20s aparece no relatório para você cobrar nova gravação a tempo.

Nomeie os arquivos como `<papel>-<nome>.mp4` — `mae-ana.mp4`,
`treinador-diego.mp4`, `amigo-lucas.mp4`. O papel no nome é o que vira a
cartela na tela e o que organiza a edição.

## 4. Montagem

O `yuri/pecas.py` já monta reel 9:16 com cartelas, overlay, crossfade e áudio.
Ele foi escrito para recortar trechos de **uma** filmagem; o mosaico precisa de
um arquivo por pessoa. **Isso já foi implementado e testado**: cada cena aceita
`"arquivo"` e cai para o `footage` global quando ausente, então as fichas
antigas seguem funcionando — o reel de 13/08 regera idêntico, com os mesmos
19,4s.

O que a montagem acrescenta:

- **Cartela de nome** — nome e papel em faixa discreta a cada pessoa nova, no
  sistema gráfico do projeto.
- **Ritmo decrescente** — cortes longos no início, cada vez mais curtos até o
  coro. É o que cria sensação de aceleração sem efeito nenhum.
- **Legenda queimada** — áudio de celular falha e o vídeo será assistido sem
  som em algum momento. É o item mais custoso em tempo; no corte público é
  inegociável, na versão íntima é opcional.

## 5. Skills — quem faz o quê

| Etapa | Skill / agente | Papel concreto |
|---|---|---|
| Orquestração e prazo | `aiox-master` (Orion) | Ordem de execução, o que corta se atrasar |
| Arquitetura narrativa | `xquads-storytelling` — Matthew Dicks, Kindra Hall | Momento de cinco segundos; Normal→Explosão→Novo Normal |
| Perguntas de captação | `xquads-copy-squad` | Formulação que evita resposta genérica |
| Escolha dos trechos e ordem | `xquads-storytelling` — Story Chief | Qual corte de cada um, em que sequência |
| Recepção e normalização | `scripts/recebe_depoimentos.py` | 20 celulares → um padrão só |
| Cartelas e identidade | `yuri/brand.py` | Cor, fonte, moldura já consolidadas |
| Montagem e transições | `yuri/pecas.py` + ffmpeg | Cortes, crossfade, áudio, render |
| Elementos gerados | `maestro` | Só se necessário — ver §6 |

## 6. Sobre "elementos e transições"

Vale uma posição franca: numa peça cujo valor está inteiro na verdade dos
depoimentos, efeito visual chamativo trabalha contra. Fade simples, nome em
tipografia limpa e silêncio nos momentos certos valorizam. Partícula animada,
glitch e zoom agressivo transformam emoção em publicidade.

A proposta é usar o sistema gráfico que já existe — ouro, DIN condensada,
moldura discreta — e reservar o `maestro` no máximo para uma abertura.
Qualquer geração paga passa por cotação e aprovação explícita antes de rodar.

## 7. Cronograma

| Quando | O quê | Quem |
|---|---|---|
| **10/09 hoje** | Fechar a lista dos 20 e disparar todas as mensagens | Danilo |
| **11/09 manhã** | Rodar a recepção no que chegou; cobrar quem faltou | Ambos |
| **11/09 tarde** | Seleção de trechos, camadas, ordem, cartelas | Codex + Story Chief |
| **11/09 noite** | Primeiro corte da versão Yuri para você revisar | Codex |
| **12/09 manhã** | Ajustes, legendas, render final e corte público | Codex |
| **12/09** | Entrega antes do embarque | — |

**O risco é a captação, não a edição.** Se na manhã de 11/09 tiverem chegado
poucos vídeos, o plano se adapta sozinho: com 10 pessoas, o núcleo ganha mais
tempo e o coro encolhe, mantendo os quatro movimentos. O que não se recupera é
o vídeo que ninguém gravou.

## 8. O que ainda depende de você

1. **Destino** — versão íntima para o Yuri, corte público no Instagram, ou os
   dois. O corte público exige cuidado extra com o que a família expõe.
2. **A lista dos 20** — nome e papel de cada um, para eu montar a pergunta
   individual e já deixar a estrutura de camadas pronta.
3. **Quem é núcleo** — 5 ou 6 nomes que sustentam 10 a 12 segundos sozinhos.
4. **Material de arquivo** — foto de infância, vídeo antigo, imagem da adoção.
   Abriria o movimento 1 com uma força que depoimento nenhum alcança.

