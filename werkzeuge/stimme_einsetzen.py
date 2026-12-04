"""Setzt in ein fertiges Remotion-Projekt (projekte/<name>) nur die Gemini-Stimme ein.
Bilder, Untertitel, Effekte bleiben unverändert.

    python werkzeuge/stimme_einsetzen.py projekte/<name>

Rollen je Zeile aus src/zeilen.json: Feld "stimme" oder "sprecher", sonst "erzaehlerin".
Stimmen je Rolle in projekte/<name>/stimmen.json: {"rolle": {"stimme": "Sulafat", "art": "…"}}.
"""

import json
import math
import pathlib
import re
import struct
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pipeline as p  # noqa: E402

projekt = pathlib.Path(sys.argv[1]).resolve()
zeilen = json.loads((projekt / "src" / "zeilen.json").read_text(encoding="utf-8"))
stimmen = json.loads((projekt / "stimmen.json").read_text(encoding="utf-8"))
ziel = projekt / "public" / "audio" / "zeilen"
ziel.mkdir(parents=True, exist_ok=True)
for alt in ziel.glob("*"):
    alt.unlink()


def sprechtext(z: dict) -> str:
    t = z.get("sprechtext") or z["text"]
    return re.sub(r"\s+", " ", re.sub(r"\[[^\]]*\]", " ", t).replace("*", "")).strip()


rollen: dict[str, list[int]] = {}
for i, z in enumerate(zeilen):
    rolle = z.get("stimme") or z.get("sprecher") or "erzaehlerin"
    if rolle not in stimmen:
        rolle = "erzaehlerin"
    rollen.setdefault(rolle, []).append(i)

for rolle, nummern in rollen.items():
    s = stimmen[rolle]
    texte = [sprechtext(zeilen[i]) for i in nummern]
    for b in range(0, len(nummern), 12):
        block, btexte = nummern[b:b + 12], texte[b:b + 12]
        try:
            pcm, rate = p.tts(btexte, s["stimme"], rolle, s.get("art"))
            stuecke = [(pcm[a * 2:e * 2], rate) for a, e in p.aufteilen(pcm, rate, btexte)]
        except RuntimeError as fehler:
            print(f"{rolle}: Sammelaufnahme klappte nicht ({str(fehler)[:150]}), einzeln …", flush=True)
            stuecke = []
            for t in btexte:
                pcm1, rate1 = p.tts([t], s["stimme"], rolle, s.get("art"))
                (a, e), = p.aufteilen(pcm1, rate1, [t])
                stuecke.append((pcm1[a * 2:e * 2], rate1))
        for i, (stueck, rate) in zip(block, stuecke):
            p.wav_schreiben(ziel / zeilen[i]["datei"], stueck, rate)
    print(f"{rolle}: {len(nummern)} Zeilen mit {s['stimme']}", flush=True)

# Telefon-Klang für Anruf-Zeilen
for z in zeilen:
    if z.get("telefon"):
        d = ziel / z["datei"]
        tmp = d.with_suffix(".tmp.wav")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(d), "-af",
                        "highpass=f=300,lowpass=f=3400,volume=1.3", str(tmp)], check=True)
        tmp.replace(d)

# Mundbewegung (30 fps) nach Lautstärke, wie stimme_elevenlabs.py
import wave  # noqa: E402
mund = {}
for z in zeilen:
    with wave.open(str(ziel / z["datei"])) as w:
        rate = w.getframerate()
        werte = struct.unpack(f"<{w.getnframes()}h", w.readframes(w.getnframes()))
    hop = rate // 30
    rms = [math.sqrt(sum(v * v for v in werte[i:i + hop]) / max(1, len(werte[i:i + hop]))) for i in range(0, len(werte), hop)]
    grenze = 0.22 * (max(rms) or 1)
    mund[z["datei"]] = [0 if (i % 4 == 3) else int(x > grenze) for i, x in enumerate(rms)]
(ziel / "mund.json").write_text(json.dumps(mund), encoding="utf-8")
print("Stimme eingesetzt.")
