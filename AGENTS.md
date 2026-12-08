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
| Cortes, ritmo e transições de um reel novo | `ESTRUTURA-REEL.md` (molde aprovado) |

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

`arquivo/2026-06-pacote-junho/` (e `clips/ frames/ gif/ reels/`, só no disco) são o pacote de
**junho/2026**, anterior ao toolkit. Arquivo histórico, não é modelo.

## Versionamento

Desde 19/09/2026, **toda a mídia de uma prova entra no Git**: fotos, versões
4K, `_bruto/` e vídeos em `midia/<slug>/`. "Salvar no repo" significa isto —
não só a foto da ficha.

Ao receber mídia de uma prova:

1. Fotos: tudo em `.jpg`/`.png`. HEIC/DNG → converter para `.jpg` (o original
   HEIC continua ignorado).
2. Vídeos: entram se tiverem **menos de 90 MB** (o GitHub recusa > 100 MB).
   Acima disso, gerar uma cópia H.264 1080p que caiba
   (`nice -n 10 ffmpeg -threads 4 -i orig.MOV -vf scale=-2:1920 -c:v libx264
   -crf 23 -c:a aac <nome>_1080.mp4`), versionar a cópia e acrescentar o
   original na seção "originais grandes" do `.gitignore`.
3. `git add midia/<slug>` — sem `-f`; o `.gitignore` já libera.
4. Depois do push, conferir com `git ls-files midia/<slug>` e reportar a
   lista. Não dizer "salvo" sem essa conferência.

Continuam fora: vídeos fora de `midia/` (reels renderizados em `saidas/` são
re-geráveis), intermediários `midia/*/_reel/`, `_superado-*/` e HEIC/DNG.

O hook `.githooks/pre-commit` barra qualquer arquivo ≥ 90 MB. Ele só roda se
o clone estiver configurado — em cada máquina nova, rodar uma vez:
`git config core.hooksPath .githooks`.

## Convenções

- Nomes de arquivo e de slug em minúsculo com hífen: `2026-08-07-meeting-sp`
- Peças numeradas na ordem de publicação: `01_capa.jpg`, `02_400m.jpg`…
- Formatos: `4x5` = 1080×1350 (feed), `9x16` = 1080×1920 (reel/story)
- Código e textos em português; sem acento em nome de arquivo
- Ao publicar, registrar em `calendario/publicados.csv`
