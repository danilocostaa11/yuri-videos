# Lacunas técnicas — o que a estratégia promete e o toolkit ainda não faz

Levantado em 10/08/2026 lendo `yuri/pecas.py`, `yuri/brand.py` e `yuri/build.py`.

> **Por que este arquivo existe:** a oferta de patrocínio em `04-PATROCINIO.md`
> promete entregáveis concretos. Vender uma cota cujo entregável não pode ser
> produzido é o pior erro possível — quebra a relação no primeiro mês. Aqui
> está o que dá para vender **hoje** e o que precisa de código antes.

---

## O que o toolkit faz hoje

| Peça | Tipos de card | Formatos |
|---|---|---|
| `carrossel` | manchete · frase · numero · resumo · cta | 4:5 |
| `posters` | manchete · frase · numero | 4:5 e 9:16 |
| `reel` | cartelas numero · resumo · cta, sobre vídeo | 9:16 |

Comando: `python3 -m yuri.build eventos/<slug>.json [--pecas carrossel,posters,reel]`

A moldura comum (`brand.py:168`) escreve **cabeçalho** (evento + local) e
**rodapé** (classe + handle). Tudo em texto.

---

## ✅ RESOLVIDO em 11/08/2026

As duas lacunas que bloqueavam a venda foram implementadas e testadas.

### 1. Composição de logo — `brand.py`

- `carrega_logo(caminho, altura, inverter)` — redimensiona por altura preservando
  proporção; `inverter=True` (padrão) pinta a silhueta de branco usando só o
  alpha, que é o que salva logo escura sobre peça escura
- `logos(img, ev, fmt, escala, rotulo)` — desenha a faixa centralizada acima do
  rodapé, com rótulo "APOIO"; encolhe tudo proporcionalmente se não couber
- `reserva_logos(ev, fmt, escala)` — quanto a faixa ocupa
- `base_bloco(..., ev)` agora subtrai a reserva, então **o texto sobe sozinho** e
  não invade a faixa
- `moldura(..., marcas=True)` chama a faixa automaticamente

Na ficha do evento:
```json
"patrocinadores": [
  {"logo": "assets/logos/clinica.png", "altura": 52, "inverter": true}
]
```

### 2. Peça-espelho — `pecas.py`

`_bloco_espelho()`, disponível como `tipo: "espelho"` no carrossel e
`estilo: "espelho"` no pôster. A hierarquia inverte: logo do parceiro grande no
topo, chamada, "Yuri Costa" em pincelada, filete, o fato. A faixa de apoiadores
**não** é desenhada nessa peça — nela a marca já é o assunto.

```json
{"nome":"espelho_fisio","tipo":"espelho","foto":"acao_t72.6.jpg",
 "marca":{"logo":"assets/logos/clinica.png","altura":132},
 "l1":"ORGULHO DE APOIAR","l2":"Yuri Costa",
 "sub":"400 METROS T72 · 1:02.83 · RECORDE BRASILEIRO"}
```

### Verificação feita

| Checagem | 4:5 | 9:16 |
|---|---|---|
| Faixa acima do `SAFE_BOT` | ✅ | ✅ (1572 < 1620) |
| Cabe na largura útil | ✅ | ✅ |
| Texto não invade a faixa | ✅ | ✅ |
| Sem patrocinador → `base_bloco` inalterado | ✅ | ✅ |
| **Regressão: 18 peças reais byte a byte idênticas** | ✅ | ✅ |

Logos em `assets/logos/` — ver o README de lá.

---

## Histórico — o diagnóstico original

### 1. ~~Não existe composição de imagem de logo~~

`moldura()` só desenha texto com `d.text()`. **Não há nenhum caminho no código
que cole uma imagem** (PNG de logo) em cima da peça.

Isso bloqueia dois entregáveis já escritos na oferta:

- **Cota 2, item 4** — "Logo aplicada no rodapé das peças do pacote de prova"
- **Cota 2, item 5** — "logo em card de crédito no fim do reel"

**O que fazer:** adicionar campo `patrocinadores: [{nome, logo, altura}]` na
ficha do evento e uma função `brand.logos(img, ev, fmt, escala)` que faz
`alpha_composite` dos PNGs numa faixa acima do `SAFE_BOT`. Atenção ao 9:16: a
faixa tem de caber **acima** dos 300px reservados, não dentro deles.

### 2. Não existe o tipo de peça "peça-espelho"

A peça-espelho — a mesma arte remontada com a marca do patrocinador em primeiro
plano, para **ele** postar no perfil dele — é descrita em `04-PATROCINIO.md`
como "o coração comercial da oferta". Ela aparece nas três cotas.

Hoje não existe nenhum tipo de card com essa hierarquia (marca do parceiro
dominante, atleta em segundo plano).

**O que fazer:** novo tipo em `pecas.py`, algo como `tipo: "espelho"`, com o
bloco de marca do parceiro ocupando o terço superior. Depende do item 1.

---

## 🟡 Dá para vender já, mas é trabalho manual

| Entregável | Situação |
|---|---|
| Story com menção | Manual no app — nunca passou pelo toolkit |
| Destaque "Parceiros" no perfil | Manual, e **ainda não existe** — criar |
| Pôster 4:5 + 9:16 sem logo | ✅ Já sai do toolkit |
| Card em carrossel de prova | ✅ Já sai |
| Reel do pacote de prova | ✅ Já sai (lento: decodifica 4K HEVC) |
| Relatório mensal de 1 página | Manual. Sem gerador. |
| Mídia kit PDF | Manual. Sem gerador. |

---

## Consequência prática para a venda

**Vender hoje, sem escrever uma linha de código:** a Cota 1 (Parceiro de
Bancada) inteira, desde que a "peça-espelho" seja produzida à mão nesta fase —
o que é viável em volume baixo, com um parceiro só.

**Cota 2 e 3: ✅ destravadas em 11/08/2026.** Os entregáveis de logo e de
peça-espelho agora saem do toolkit.

**Continua manual:** story, destaque "Parceiros", relatório mensal e mídia kit.

⚠️ Ao mexer em `pecas.py`, respeitar o `SAFE_BOT` de 300px no 9:16 e rodar
ffmpeg com `nice -n 10 -threads 4` (regra da máquina).
