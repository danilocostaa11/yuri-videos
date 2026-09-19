# Reel Cali v3 — build (2026-09-19)

Copy nova do xquads (hooks + legenda + cartelas StoryBrand).
Regras do Danilo: SEM comparação 15.28, SEM "disseram que ele não correria".
Sem locução — trilha original `musica_cali.wav` (royalty-free, `make_music.py`).

## Achado no build
O base `../reel-cali-video.mp4` tinha a legenda v1 QUEIMADA (texto duplo
na v2/v3 primeira tentativa). Base reconstruído do zero abaixo.

## Passo 1 — base limpo (corte 0→34.3s do original, 9:16 blur, SEM texto)
SRC=midia/2026-09-17-otica-cali/otica-cali-original.mp4 (848x384, 46.23s)
Corte confirmado por match de frames: início t=0, fim t=34.3.

ffmpeg -ss 0 -t 34.3 -i $SRC -filter_complex \
"[0:v]split[a][b];[a]scale=1080:1920,gblur=sigma=40,eq=brightness=-0.25:saturation=0.6[bg];[b]scale=1080:-1[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2" \
-c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -an base-limpo.mp4

## Passo 2 — queimar cartelas v3
ffmpeg -i base-limpo.mp4 -vf "ass=reel-cali-v3.ass:fontsdir=/docker/hermes/.fonts" \
-c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p -an reel-cali-v3-video.mp4

Cartelas (Inter, 2 linhas, amarelo+branco):
0.4-7.2 OURO PARA O / BRASIL | 7.5-11.9 YURI COSTA / PEITO 630 |
12.2-16.9 100M FRAME RUNNING / CALI — COLÔMBIA | 17.2-21.6 14.79 / OURO NOS 100M |
21.9-29.4 YURI É OURO / VAMOS CELEBRAR | 29.7-33.6 SALVE + COMPARTILHE / SIGA @yuri_caball

## Passo 3 — muxar trilha
ffmpeg -i reel-cali-v3-video.mp4 -i musica_cali.wav -map 0:v -map 1:a \
-af "volume=-2.5dB,alimiter=limit=0.87" -c:v copy -c:a aac -b:a 160k \
-ar 44100 -ac 2 -shortest -movflags +faststart reel-cali-v3-final.mp4

## QA
Visual (sheet_v3b.jpg): APROVADO — camada única, sem 15.28, sem vitimismo.
Áudio: mean -17.4 dB, max -1.8 dB, sem clipping.
Legenda: `legenda-v3.txt` (sem "mundial" — prova não confirmada como Mundial).
