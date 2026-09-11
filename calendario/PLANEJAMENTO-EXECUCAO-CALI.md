# Planejamento de execução — CARTAS PARA CALI

> **Documento de execução**, escrito em **11/09/2026**. O plano conceitual está
> em `PROJETO-CARTAS-PARA-CALI.md`; este aqui é o que eu faço, em que ordem,
> com que ferramenta, e o que acontece quando algo falha.
>
> **Yuri embarca em 12/09.** Resta **1 dia**.

---

## 1. Situação em 11/09

Os depoimentos chegaram na pasta recebida `depoimentos ` (com espaço no final)
e já foram normalizados em `midia/2026-cali-despedida/tratado/`. Há **21 vídeos
únicos**; dois arquivos repetidos foram identificados e ficaram fora da
sequência. Os nomes foram transcritos da folha de contato e a ordem aprovada
está em `DEPOIMENTOS-NOMES.csv` e `DEPOIMENTOS-ORDEM.md`.
Após a revisão solicitada, o primeiro corte usa **19 depoimentos**: os
identificadores 02 e 14 foram retirados. A abertura de Cali, com 6,47s, foi
adicionada antes da primeira fala para poder ser cortada depois, se necessário.
Na versão final de trabalho, a abertura foi ampliada para aproximadamente 9,7s
com o pôster enviado, imagens de Cali e fotos de treino. O encerramento tem
aproximadamente 34s, com fotos do Yuri e o trecho enviado de “Sonhar”. O arquivo
renderizado é `saidas/2026-cali-despedida/reels/REEL_cartas_para_cali_final_9x16.mp4`.
Uma revisão posterior acrescenta uma ponte em dissolve, entrada gradual da
música e três cartelas com efeito de máquina de escrever: “Cada abraço virou
coragem”, “Vai com fé, Yuri. Cali é o próximo capítulo” e “O Brasil está com
você”. O corte revisado está em
`saidas/2026-cali-despedida/reels/REEL_cartas_para_cali_final_textos_9x16.mp4`.

Isso inverte a natureza do projeto. Não é mais um plano de produção com margem —
é uma operação de um dia em que **a captação é o caminho crítico e tudo o mais
já está resolvido**. A consequência prática: o valor do meu tempo hoje não está
em melhorar o pipeline, está em não travar quando o material começar a cair.

| Frente | Estado |
|---|---|
| Toolkit de montagem multi-arquivo | Pronto e testado com 20 vídeos |
| Recepção e normalização | Pronta e testada com 20 vídeos |
| Bug de truncamento silencioso | Encontrado e corrigido em 10/09 |
| Identidade visual (cartelas, cor, fonte) | Já consolidada no projeto |
| Lista e identificação | Preenchida na folha de contato |
| **Depoimentos recebidos** | **21 vídeos únicos normalizados** |
| Ordem de montagem | **14 → 01 e 15 → 02; demais preservados** |

## 2. A decisão que assumo sozinho: montar com o que chegar

Não vou esperar os 20 para começar. A montagem é adaptativa por camadas, e o
modelo abaixo mostra que **mesmo 6 depoimentos rendem uma peça digna** —
encurtando o círculo e dando mais tempo ao núcleo.

| Chegam | Cenas | Duração | Estrutura |
|---|---|---|---|
| 6 | 12 | ~2m00 | núcleo 6 · coro 6 |
| 10 | 20 | ~2m13 | núcleo 4 · círculo 6 · coro 10 |
| 14 | 28 | ~2m33 | núcleo 5 · círculo 9 · coro 14 |
| **20** | **36** | **~2m50** | **núcleo 6 · círculo 10 · coro 20** |

O que muda com menos gente não é a estrutura, é a respiração: com poucos, cada
um fala mais tempo; com muitos, o coro final carrega a emoção. **Em nenhum
cenário o projeto é cancelado por falta de material.**

## 3. Sequência de execução em 12/09

Cada etapa tem um comando real e um tempo medido ontem, não estimado.

### Etapa 1 — Recepção (assim que os arquivos caírem)

```bash
python3 scripts/recebe_depoimentos.py midia/2026-cali-despedida/_bruto
```

Põe os celulares todos no mesmo padrão: 1080×1920, 30fps, áudio nivelado por
EBU R128. **~2,5s por vídeo** — 20 arquivos em menos de um minuto.

O relatório é o que importa: quem mandou **sem áudio** ou **acima de 20s**
aparece listado. Esses são os únicos casos em que preciso te avisar na hora,
porque só dá para resolver pedindo nova gravação — e amanhã isso tem hora para
acabar.

Rodo essa etapa **em lotes, conforme o material chega**, não uma vez só no fim.

### Etapa 2 — Seleção dos trechos

Aqui entra o `xquads-storytelling` (Matthew Dicks, Story Chief). Assisto cada
depoimento e escolho a janela de 5 a 12 segundos que carrega o momento — não o
começo, que quase sempre é "oi, tudo bem, então…".

Saída: uma ficha `eventos/2026-cali-despedida.json` com as cenas, cada uma
apontando seu arquivo, seu `t` de início e sua `dur`. A ordem-base e os nomes
estão em `calendario/DEPOIMENTOS-NOMES.csv`; os trechos exatos ainda serão
selecionados ouvindo as transcrições e assistindo aos vídeos.

### Etapa 3 — Montagem

```bash
python3 -m yuri.build eventos/2026-cali-despedida.json --pecas reel
```

ffmpeg faz o trabalho, orquestrado pelo `yuri/pecas.py`: `xfade` nas
transições, `overlay` para o nome e o papel de cada pessoa, `loudnorm` já
aplicado na recepção, `boxblur` para quem gravou na horizontal.

**Atenção ao custo de montagem.** O `xfade` do ffmpeg reprocessa o vídeo
inteiro a cada emenda, então o tempo cresce mais que proporcionalmente ao
número de cenas. Medido nesta máquina:

| Cenas | Tempo |
|---|---|
| 4 | 20s |
| 8 | 65s |
| 12 | ~6min |

O cenário de 20 pessoas tem ~36 cenas. Por isso a montagem **não** é feita
repetidas vezes até acertar: monto primeiro só o núcleo (4 a 6 cenas, ~1min)
para você aprovar o tom, e depois rodo a peça completa **uma vez**. Trocar a
ordem dessas duas etapas custaria a tarde inteira do dia 12.

### Etapa 4 — Revisão e corte público

Você assiste a versão completa. Ajustes viram mudança de número na ficha e nova
montagem — não há retrabalho manual. O corte público para o Instagram sai por
subtração da versão íntima.

## 4. Ferramentas — e por que não as outras

**Montagem: `yuri/pecas.py` + ffmpeg.** Não por preferência: verifiquei as
skills de edição do catálogo (`chatcut-desktop:video-editing`,
`multicam-sync`, `talking-head-guide`, Higgsedit) e **nenhuma expõe
ferramenta callable nesta sessão** — são documentação de aplicativos que não
estão conectados. O Higgsfield está conectado com 75 ferramentas, mas todas
**geram** vídeo a partir de prompt; nenhuma corta ou emenda footage próprio.

Para um mosaico de depoimentos reais, geração é a capacidade errada. ffmpeg é a
capacidade certa, está instalado, e o pipeline já roda.

### Kinocut MCP — instalado em 11/09

Instalado a pedido do Danilo: `kinocut` 1.15.1 (Apache-2.0, KyaniteLabs),
registrado em `~/.codex/config.toml` como `[mcp_servers.kinocut]`. É o MCP de
edição que faltava — 196 ferramentas tipadas sobre ffmpeg, local e gratuito.

Validado de ponta a ponta ainda em 11/09: o servidor respondeu ao handshake MCP,
leu um depoimento real com `video_info` e **uniu dois depoimentos com fade via
`video_merge`**, gerando 32s em 1080×1920 corretos.

O que ele acrescenta ao projeto, além do merge com transição:

| Necessidade | Ferramenta |
|---|---|
| Juntar clipes com transição | `video_merge` (`transition`, `transition_duration`) |
| Nome e papel na tela | `video_add_text`, `video_text_animated` |
| Legenda queimada | `video_generate_subtitles`, `video_subtitles_styled` |
| Transcrição automática | `video_ai_transcribe` (precisa do extra `[transcribe]`) |
| Conferência antes de publicar | `video_release_checkpoint` |

**As ferramentas só ficam callable depois de reiniciar o Codex** — a sessão atual
carregou a lista de MCPs na inicialização. Por isso o pipeline próprio continua
sendo o caminho garantido para 12/09; o Kinocut entra onde for melhor, com o
`video_generate_subtitles` como ganho mais claro sobre o que já existe.

| Etapa | Ferramenta | Situação |
|---|---|---|
| Normalização | `scripts/recebe_depoimentos.py` | Testado com 20 arquivos |
| Escolha dos trechos e ordem | `xquads-storytelling` | Decisão, não execução |
| Cartelas e identidade | `yuri/brand.py` | Já consolidado |
| Cortes, transições, render | `yuri/pecas.py` + ffmpeg | Testado com 33 cenas |
| Orquestração e prazo | `aiox-master` | — |
| Abertura gerada (opcional) | `maestro` | Só com cotação e seu ok |

## 5. Riscos e o que faço em cada um

| Risco | Probabilidade | O que faço |
|---|---|---|
| **Chegam poucos vídeos** | Alta | Monto com o que tem: a estrutura adapta (§2). Não peço cancelamento. |
| Alguém manda sem áudio | Média | O relatório da recepção pega. Aviso na hora para regravar. |
| Vídeo muito escuro / contraluz | Média | Ajuste de brilho no ffmpeg; se irrecuperável, a pessoa entra só no coro. |
| WhatsApp comprime demais | Média | Ainda serve para 9:16 em celular. Só é problema se ficar ilegível. |
| Cena pede mais tempo que o arquivo tem | **Resolvido** | Era o bug de truncamento; hoje o toolkit mede e avisa. |
| Legenda não dar tempo | Média | Corte público sai sem legenda queimada; entro com legenda depois do embarque. |

O risco que **não** tem plano B é ninguém gravar. Vídeo não se recupera depois
que o avião sai.

## 6. O que preciso de você

1. **Papel e camada** de cada pessoa, caso queira que os nomes entrem na edição
   com uma hierarquia específica.
2. **Quem é núcleo** — 5 ou 6 que sustentam 10 a 12 segundos sozinhos. Se não
   houver indicação, escolho depois de ouvir o material.
3. **Destino** — versão íntima para o Yuri, corte público, ou ambos.
4. **Material de arquivo** — foto de infância, vídeo antigo. Abriria o primeiro
   movimento com força que depoimento nenhum alcança.

Os vídeos já permitem iniciar a seleção e o primeiro corte; os itens acima só
refinam a edição e podem ser preenchidos durante a revisão.

## 7. Meu compromisso operacional para 12/09

- Rodo a recepção **em lote, a cada chegada**, não uma vez só no fim.
- Aviso **na hora** quando um arquivo precisa de regravação — é o único
  problema com prazo de validade.
- Entrego um **primeiro corte completo** assim que houver material do núcleo,
  mesmo incompleto, para você ver o tom antes do corte final.
- Não gasto tempo aprimorando o pipeline amanhã. Ele está pronto; amanhã é dia
  de usar.

## 8. Atualização final — novos depoimentos recebidos

Após a entrada de novos vídeos, a montagem final passou a ter **31
depoimentos**. O vídeo do treinador foi incluído imediatamente antes do núcleo
familiar final. A ordem obrigatória solicitada foi respeitada: **Danilo pai** é
o penúltimo depoimento e **Mirella mãe** é o último.

O encerramento começa depois da fala da mãe, com dissolve, trecho de “Sonhar”
e cartelas em efeito de máquina de escrever. A versão validada é:

`saidas/2026-cali-despedida/reels/REEL_cartas_para_cali_FINAL_31_DEPOIMENTOS_9x16.mp4`

Os novos vídeos foram normalizados para 1080×1920, 30 fps e áudio nivelado
antes da montagem. Os arquivos dos pais foram preservados integralmente por
serem mensagens finais; eles ultrapassam 20 segundos, conforme a duração
necessária para manter o sentido das falas.

Após auditoria detalhada solicitada em 11/09, foram corrigidos dois problemas
críticos que impediam o uso:

1. **Sincronização labial (lip-sync)**: Foi identificada a causa raiz do atraso
   progressivo de ~800ms. Cada clipe de depoimento possuía durações de áudio
   ligeiramente maiores que a quantidade de quadros de vídeo (padding AAC),
   além de clipes com canais mistos (mono/estéreo). Isso acumulava atraso a
   cada emenda. O bloco dos 31 depoimentos foi reestruturado isolando o áudio
   de cada tomada com contagem exata de amostras travada na duração exata de
   vídeo ($N / 30.0$ s) a 48 kHz estéreo. A sincronia foi validada por
   correlação cruzada de áudio: defasagem de 0,00 ms no pai, 3,3 ms na mãe e
   -3,3 ms no treinador (precisão sub-frame absoluta).

2. **Compatibilidade QuickTime, Finder e AirDrop**: O arquivo anterior em
   2160×3840 H.264 excedia o limite vertical de decodificação por hardware do
   iOS (altura máxima de 2160px em AVC), o que fazia o AirDrop falhar na
   importação para o rolo da câmera do iPhone. Além disso, o pixel format
   `yuvj420p` (full range) disparava o aviso de mídia incompatível no
   QuickTime, e o arquivo carregava atributo de quarentena do macOS. A versão
   final foi gerada no padrão universal para Reels e Apple: **1080×1920 (9:16)**,
   H.264 High Profile Level 4.1, `yuv420p`, `color_range tv`, espaço de cor
   `bt709`, AAC estéreo 48 kHz a 192 kbps, com `+faststart` e atributos de
   quarentena removidos. Abre instantaneamente no Finder, QuickTime e envia via
   AirDrop para qualquer iPhone sem erro.
