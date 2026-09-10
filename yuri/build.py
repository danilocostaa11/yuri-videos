#!/usr/bin/env python3
"""CLI de produção — gera as peças de um evento a partir da ficha JSON.

    python3 -m yuri.build eventos/2026-08-07-meeting-sp.json
    python3 -m yuri.build eventos/2026-08-07-meeting-sp.json --pecas carrossel,posters
    python3 -m yuri.build --listar

Saídas vão para saidas/<slug>/{carrossel,posters,reels}/.
"""
import argparse
import glob
import json
import os
import shutil
import sys

from . import pecas

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EVENTOS = os.path.join(RAIZ, "eventos")
SAIDAS = os.path.join(RAIZ, "saidas")


def carregar(caminho):
    if not os.path.isabs(caminho):
        caminho = os.path.join(RAIZ, caminho)
    with open(caminho, encoding="utf-8") as fh:
        ev = json.load(fh)
    ev["_raiz"] = RAIZ
    ev["_ficha"] = caminho
    ev["_src"] = os.path.join(RAIZ, ev["src"])
    if not os.path.isdir(ev["_src"]):
        sys.exit(f"erro: pasta de fotos não existe → {ev['_src']}")
    # selo curto para as colunas estreitas do resumo
    for p in ev["provas"]:
        p.setdefault("selo_curto", p["selo"].replace("RECORDE", "REC."))
    return ev


def listar():
    fichas = sorted(glob.glob(os.path.join(EVENTOS, "*.json")))
    if not fichas:
        print("nenhuma ficha em eventos/")
        return
    print(f"{'ficha':<40} {'evento':<46} peças")
    for f in fichas:
        ev = json.load(open(f, encoding="utf-8"))
        n = ", ".join(k for k in ("carrossel", "posters", "reel") if k in ev.get("pecas", {}))
        print(f"{os.path.relpath(f, RAIZ):<40} {ev['evento'][:44]:<46} {n}")


def main():
    ap = argparse.ArgumentParser(description="Gera as peças de um evento do Yuri.")
    ap.add_argument("ficha", nargs="?", help="eventos/<slug>.json")
    ap.add_argument("--pecas", default="carrossel,posters,reel",
                    help="quais gerar (padrão: todas)")
    ap.add_argument("--listar", action="store_true", help="lista as fichas disponíveis")
    a = ap.parse_args()

    if a.listar or not a.ficha:
        return listar()

    ev = carregar(a.ficha)
    quais = [p.strip() for p in a.pecas.split(",") if p.strip()]
    base = os.path.join(SAIDAS, ev["slug"])
    tmp = os.path.join(base, ".build")
    print(f"\n{ev['evento']}\n{ev['local']}\n→ {os.path.relpath(base, RAIZ)}\n")

    total = []
    if "carrossel" in quais and "carrossel" in ev["pecas"]:
        print("carrossel 4:5")
        total += pecas.carrossel(ev, os.path.join(base, "carrossel"))
    if "posters" in quais and "posters" in ev["pecas"]:
        print("pôsteres")
        total += pecas.posters(ev, os.path.join(base, "posters"))
    if "reel" in quais and "reel" in ev["pecas"]:
        print("reel 9:16")
        total += pecas.reel(ev, os.path.join(base, "reels"), tmp)
        shutil.rmtree(tmp, ignore_errors=True)

    print(f"\n{len(total)} arquivos em {os.path.relpath(base, RAIZ)}")
    print("Registre o que for publicado em calendario/publicados.csv")


if __name__ == "__main__":
    main()
