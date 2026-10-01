"""Gera as 6 vozes Murilo do reel Cali 17/09 via belt (inworld TTS-2)."""
import json, os, subprocess, sys, time, urllib.request

WORK = "/docker/hermes/projetos/yuri/yuri-videos/_work/2026-09-17-cali"
ENV = dict(os.environ, PATH=os.path.expanduser("~/.local/bin") + ":/docker/hermes/.local/bin:" + os.environ.get("PATH", ""))

CENAS = [
    ("capa", "Disseram que ele nunca ia correr. Cali, ontem: quatorze ponto setenta e nove, primeiro lugar, Brasil no topo."),
    ("s1", "Cali, Colômbia. Peito seiscentos e trinta. O Brasil na pista."),
    ("s2", "Cem metros. Tudo ou nada. Yuri Costa na frente, e ninguém alcança."),
    ("s3", "Quatorze ponto setenta e nove. Primeiro lugar. Novo melhor tempo."),
    ("s4", "De quinze ponto vinte e oito pra quatorze ponto setenta e nove. Ouro pro Brasil. Pro pai, pra família, pra quem acreditou."),
    ("cta", "Salva e compartilha. O limite é só o começo."),
]

def belt_tts(text, out_mp3):
    in_json = os.path.join(WORK, "in_tmp.json")
    out_json = os.path.join(WORK, "out_tmp.json")
    with open(in_json, "w", encoding="utf-8") as f:
        json.dump({"text": text, "voice_id": "Murilo", "language": "pt-BR",
                   "speaking_rate": 1.05, "audio_encoding": "MP3",
                   "sample_rate_hertz": 44100, "delivery_mode": "BALANCED"},
                  f, ensure_ascii=False)
    for tentativa in range(1, 5):
        r = subprocess.run(["belt", "app", "run", "inworld/text-to-speech-2",
                            "-f", "run", "-i", in_json, "-j", "--save", out_json],
                           capture_output=True, text=True, env=ENV, timeout=120)
        try:
            url = json.load(open(out_json))["output"]["audio"]
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=120) as resp, open(out_mp3, "wb") as f:
                f.write(resp.read())
            return True
        except Exception as e:
            print(f"  tentativa {tentativa} falhou: {e} | stderr: {r.stderr[:200]}", flush=True)
            time.sleep(4)
    return False

for nome, texto in CENAS:
    out = os.path.join(WORK, f"voz_{nome}.mp3")
    if os.path.exists(out) and os.path.getsize(out) > 1000:
        print(f"{nome}: já existe, pulando", flush=True)
        continue
    print(f"{nome}: gerando...", flush=True)
    if not belt_tts(texto, out):
        print(f"FALHOU: {nome}", flush=True)
        sys.exit(1)
    # duração
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "default=noprint_wrappers=1:nokey=1", out],
                       capture_output=True, text=True)
    print(f"{nome}: OK {r.stdout.strip()}s {os.path.getsize(out)//1024}KB", flush=True)
print("TUDO OK")
