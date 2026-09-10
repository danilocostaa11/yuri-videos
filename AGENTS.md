# AGENTS.md — Yuri-videos

Fábrica de conteúdo social do atleta **Yuri Costa** (`@yuri_caball`) —
carrossel, pôster e reel a partir do material de cada prova.
**Python + Pillow + ffmpeg.** Não é projeto Node: não existe `package.json`,
`npm`, Jest nem `dist/`.

> Instruções completas, regras editoriais e armadilhas: **`CLAUDE.md`**.

## Ambiente

- Python 3 com **Pillow** e **numpy** — `pip install pillow numpy`
- **ffmpeg** / **ffprobe** no PATH (`/usr/local/bin`)
- Fontes já versionadas em `assets/fonts/` (Arial Bold / Arial).
  Fontes de sistema usadas: DIN Condensed Bold, Brush Script, Impact
  (`/System/Library/Fonts/Supplemental/`)
- Nada a instalar além disso. Sem build step.

## Comandos

```bash
python3 -m yuri.build --listar                       # fichas disponíveis
python3 -m yuri.build eventos/<slug>.json            # gera tudo
python3 -m yuri.build eventos/<slug>.json --pecas carrossel,posters
```

O reel decodifica 4K HEVC e leva alguns minutos — rodar em background.

## Verificação

Não há suíte de testes: a validação é **visual e factual**.

- **Visual** — abrir as saídas e conferir enquadramento, contraste do texto
  sobre a foto, e se nada colide com o rodapé. No 9:16, conferir que o conteúdo
  respeita os 300px livres na base.
- **Dimensional** — `python3 scripts/verifica_pecas.py saidas/<slug>/posters`
  mede formato, texto encostado na borda e invasão dos 300px do Story. Roda em
  segundos e pega o corte de tipo que passa despercebido na miniatura.
- **Factual** — todo número precisa bater com o resultado oficial citado em
  `fonte_dados` na ficha do evento.
- **Regressão** — ao mexer em `yuri/brand.py` ou `yuri/pecas.py`, regerar um
  evento conhecido e comparar com `saidas/<slug>/_aprovado-v1/` por pixel-diff.
  Mudança de layout é aceitável; mudança silenciosa não.

## Onde mexer

| Quero mudar | Arquivo |
|---|---|
| Texto, foto, tempo, ordem das peças | `eventos/<slug>.json` |
| Cor, fonte, moldura, gradiente | `yuri/brand.py` |
| Um layout novo (tipo de card / estilo de pôster) | `yuri/pecas.py` |
| Como o CLI monta e salva | `yuri/build.py` |
| Cadência e sequência de publicação | `calendario/PLANO.md` |

Criar prova nova = copiar uma ficha de `eventos/`, trocar os dados e apontar
`src` para a nova pasta em `midia/`. Não duplicar código de peça.

## Estrutura

```
yuri/           toolkit (brand / pecas / build)
eventos/        ficha JSON por prova
midia/<slug>/   fotos tratadas + _bruto/ original
saidas/<slug>/  peças geradas
calendario/     PLANO.md + publicados.csv
assets/fonts/   fontes vendorizadas
```

`carrossel/ clips/ frames/ gif/ poster/ reels/` na raiz são o pacote de
**junho/2026**, anterior ao toolkit. Arquivo histórico, não é modelo.

## Versionamento

O repo guarda o que **gera** a peça — toolkit, ficha, texto, fonte — e a peça
final leve. O acervo bruto de cada prova (2,2 GB em 4K, `.MOV` e `_bruto/`)
fica fora: o Git guarda cada versão de um binário por inteiro e o GitHub
recusa arquivo acima de 100 MB. Com isso o clone fica em ~150 MB.

A exceção são as fotos que as fichas apontam na chave `foto` — essas entram,
senão o build não roda num clone limpo. Ao criar uma prova nova, libere a foto
usada em `.gitignore` ou rode `git add -f midia/<slug>/<foto>.jpg`.

## Convenções

- Nomes de arquivo e de slug em minúsculo com hífen: `2026-08-07-meeting-sp`
- Peças numeradas na ordem de publicação: `01_capa.jpg`, `02_400m.jpg`…
- Formatos: `4x5` = 1080×1350 (feed), `9x16` = 1080×1920 (reel/story)
- Código e textos em português; sem acento em nome de arquivo
- Ao publicar, registrar em `calendario/publicados.csv`
