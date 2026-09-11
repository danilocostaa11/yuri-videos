#!/usr/bin/env python3
"""Recepção dos depoimentos — normaliza o que vem de 20 celulares diferentes.

Vinte pessoas gravando no próprio aparelho produz vinte padrões: retrato e
paisagem, 720p e 4K, 24 a 60fps, áudio de sussurro a estouro. Montar direto
esse material dá um vídeo que pula de tamanho e de volume a cada corte.

Este script põe tudo no padrão do projeto — 1080x1920, 30fps, áudio nivelado
por EBU R128 — e relata o que cada arquivo era antes. Vídeo horizontal é
encaixado com fundo desfocado em vez de cortado, para não decapitar ninguém.

Uso:
    python3 scripts/recebe_depoimentos.py midia/2026-cali-despedida/_bruto
    python3 scripts/recebe_depoimentos.py <pasta> --saida <pasta_tratada>
"""
import argparse
import json
import os
import subprocess
import sys

W, H, FPS = 1080, 1920, 30
EXTS = (".mp4", ".mov", ".m4v", ".3gp", ".avi", ".mkv")


def sonda(caminho):
    """Lê dimensão, rotação, duração e presença de áudio."""
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-print_format", "json",
         "-show_streams", "-show_format", caminho],
        capture_output=True, text=True)
    if out.returncode != 0:
        return None
    d = json.loads(out.stdout)
    v = next((s for s in d["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in d["streams"] if s["codec_type"] == "audio"), None)
    if not v:
        return None
    larg, alt = int(v["width"]), int(v["height"])
    # rotação em metadados: o iPhone grava paisagem e marca "gire 90"
    rot = 0
    for lado in (v.get("side_data_list") or []):
        if "rotation" in lado:
            rot = abs(int(lado["rotation"]))
    if rot in (90, 270):
        larg, alt = alt, larg
    return {
        "larg": larg, "alt": alt, "vertical": alt >= larg,
        "dur": float(d["format"].get("duration", 0) or 0),
        "audio": a is not None,
        "fps": v.get("r_frame_rate", "?"),
    }


def trata(entrada, saida):
    info = sonda(entrada)
    if info is None:
        return None, "não é vídeo legível"
    if not info["audio"]:
        return None, "sem faixa de áudio — depoimento mudo não serve"

    if info["vertical"]:
        vf = (f"scale={W}:{H}:force_original_aspect_ratio=increase,"
              f"crop={W}:{H},fps={FPS}")
    else:
        # horizontal: encaixa inteiro sobre fundo borrado, sem cortar rosto
        vf = (f"split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,"
              f"crop={W}:{H},boxblur=28:2[bg];"
              f"[b]scale={W}:-2:force_original_aspect_ratio=decrease[fg];"
              f"[bg][fg]overlay=(W-w)/2:(H-h)/2,fps={FPS}")

    cmd = ["ffmpeg", "-v", "error", "-y", "-i", entrada,
           "-vf" if info["vertical"] else "-filter_complex", vf,
           "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
           "-c:v", "libx264", "-preset", "medium", "-crf", "20",
           "-pix_fmt", "yuv420p", "-r", str(FPS),
           "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", saida]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        return None, r.stderr.strip().split("\n")[-1][:90]
    return info, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pasta", help="pasta com o material bruto recebido")
    ap.add_argument("--saida", default=None, help="destino (padrão: ../tratado)")
    args = ap.parse_args()

    if not os.path.isdir(args.pasta):
        print(f"pasta não encontrada: {args.pasta}")
        return 1
    saida = args.saida or os.path.join(os.path.dirname(args.pasta.rstrip("/")), "tratado")
    os.makedirs(saida, exist_ok=True)

    arquivos = sorted(f for f in os.listdir(args.pasta)
                      if f.lower().endswith(EXTS) and not f.startswith("."))
    if not arquivos:
        print(f"nenhum vídeo em {args.pasta}")
        return 1

    ok, falhas, total_dur = 0, [], 0.0
    print(f"{len(arquivos)} arquivos em {args.pasta}\n", flush=True)
    for f in arquivos:
        base = os.path.splitext(f)[0]
        destino = os.path.join(saida, base + ".mp4")
        info, erro = trata(os.path.join(args.pasta, f), destino)
        if erro:
            falhas.append((f, erro))
            print(f"  X   {base:28s} {erro}", flush=True)
            continue
        ok += 1
        total_dur += info["dur"]
        orient = "vertical" if info["vertical"] else "HORIZONTAL (encaixado)"
        alerta = "  ⚠ passou de 20s" if info["dur"] > 21 else ""
        print(f"  ok  {base:28s} {info['dur']:5.1f}s  {info['larg']}x{info['alt']}  {orient}{alerta}",
              flush=True)

    print(f"\n{ok}/{len(arquivos)} tratados em {saida}")
    print(f"material bruto: {total_dur/60:.1f} min")
    if falhas:
        print("\nprecisam de nova gravação:")
        for f, e in falhas:
            print(f"  · {f} — {e}")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
