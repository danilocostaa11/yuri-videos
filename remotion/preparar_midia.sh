#!/usr/bin/env bash
# Gera os vídeos de remotion/public/ a partir de midia/ (os .mp4 de public/ não são versionados).
set -euo pipefail
cd "$(dirname "$0")"
M=../midia/2026-11-12-record-mundial
cp "$M/aquecimento-pre-prova_1080p.mp4" public/aquec.mp4
ffmpeg -v error -y -i "$M/_bruto/pista-ambiencia.mp4" -vf fps=30 -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac public/pista.mp4
ffmpeg -v error -y -t 14.2 -i "$M/_bruto/corrida-100m-t72.mov" \
  -vf "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,unsharp=5:5:0.6,eq=contrast=1.06:saturation=1.15" \
  -r 60 -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac public/prova60.mp4
echo "ok: public/ pronto"
