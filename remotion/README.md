# remotion/ — vídeos animados do Yuri

Projeto Remotion separado do toolkit Python (`yuri/`). O `package.json` mora
**só aqui dentro**, a raiz do repositório continua sem npm.

## Composições

| id | formato | duração | saída publicada |
|----|---------|---------|-----------------|
| `RecordeReel` | 1080×1920, 30 fps | 39s | `saidas/2026-11-12-record/reels/REEL-recorde-mundial-remotion-39s_9x16.mp4` |
| `Temporada` | 1080×1920, 30 fps | 44s | `saidas/2026-11-12-record/reels/REEL-temporada-ate-o-recorde-mundial-44s_9x16.mp4` (capa: frame 0) |
| `RecordeStory` | 1080×1920, 30 fps | 16s | `saidas/2026-11-12-record/reels/STORY-recorde-mundial-remotion-15s_9x16.mp4` |

## Rodar

```bash
cd remotion
./preparar_midia.sh     # gera os .mp4 de public/ a partir de midia/ (não versionados)
npm ci
npm run studio          # pré-visualização no navegador
npm run render:reel     # out/reel.mp4
npm run render:story    # out/story.mp4
```

Em máquina sem o Chrome Headless Shell do Remotion, passe
`--browser-executable=/caminho/do/chrome`.

## Render em 4K

`npx remotion render src/index.ts Temporada out/4k.mp4 --scale=2 --crf=15` gera 2160×3840.
Para o Instagram, a versão 1080 sai melhor reduzida do 4K (`scale=1080:1920:flags=lanczos`) do que renderizada direto em 1080.
`prova60.mp4` em 4K: `preparar_midia.sh` gera 1080. Para 4K, use `scale=2160:3840` + `hqdn3d` + `unsharp` (a fonte da corrida é 464×832).

## Mídia em `public/`

Tudo tratado para 1080×1920. Fotos e áudios são versionados aqui. Os `.mp4` são gerados por `preparar_midia.sh`:

- `aquec.mp4`: aquecimento antes da prova. Vem de `midia/2026-11-12-record-mundial/aquecimento-pre-prova_1080p.mp4`,
  proxy do `IMG_9619.mov` original (4K, 119 MB, acima do limite do GitHub, por isso só o proxy).
- `prova60.mp4`: corrida dos 100m (de `_bruto/corrida-100m-t72.mov`), 60 fps (permite a câmera lenta com
  `playbackRate`). Cortado antes do placar de pista (14.44, que não é o tempo oficial).
- `pista.mp4`: ambiência do estádio (de `_bruto/pista-ambiencia.mp4`), usada como trilha de fundo (áudio próprio).
- `boom.wav` / `whoosh.wav`: efeitos **sintetizados com ffmpeg**, sem direito de terceiros.
- Fotos: entrevista (`ent1`, `ent2`), largada, torcida/família, `shaka`.
- `anton.woff2`: fonte Anton (OFL), via @fontsource/anton.

## Regras que valem aqui também

- Os números nas cartelas (14.49, 1º, Recorde Mundial, 2º 15.27, 3º 15.55) vêm do
  resultado oficial. Fonte em `saidas/2026-11-12-record/README.md`.
- Sem música embutida: só ambiente. A trilha licenciada entra no app.
- Texto fica acima dos 300px de baixo (área da UI do Story).
