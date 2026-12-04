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

EDGE = {  # kostenlose, natürliche Microsoft-Stimmen (ohne Schlüssel)
    "erzaehlerin": ("de-DE-SeraphinaMultilingualNeural", "+0%", "+0Hz"),
    "hausmeister": ("de-DE-ConradNeural", "-8%", "-4Hz"),
    "mann": ("de-DE-ConradNeural", "-8%", "-4Hz"),
    "lotte": ("de-DE-GiselaNeural", "-10%", "+0Hz"),
    "maedchen": ("de-DE-GiselaNeural", "-10%", "+0Hz"),
    "oma": ("de-DE-KatjaNeural", "-18%", "-14Hz"),
}
ERSATZ = ["de-DE-SeraphinaMultilingualNeural", "de-DE-KatjaNeural", "de-DE-AmalaNeural"]


def edge(text: str, rolle: str):
    import tempfile
    stimme, tempo, hoehe = EDGE.get(rolle, EDGE["erzaehlerin"])
    for versuch in [stimme] + ERSATZ:
        with tempfile.TemporaryDirectory() as d:
            mp3, wav = f"{d}/a.mp3", f"{d}/a.wav"
            r = subprocess.run(["edge-tts", "--voice", versuch, f"--rate={tempo}", f"--pitch={hoehe}",
                                "--text", text, "--write-media", mp3], capture_output=True, text=True)
            if r.returncode != 0 or not pathlib.Path(mp3).exists() or pathlib.Path(mp3).stat().st_size < 1000:
                print(f"  edge {versuch}: {r.stderr[-200:]}", flush=True)
                continue
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", mp3, "-ac", "1", "-ar", "24000",
                            "-sample_fmt", "s16", wav], check=True)
            with wave.open(wav) as w:
                pcm, rate = w.readframes(w.getnframes()), w.getframerate()
            (a, e), = p.aufteilen(pcm, rate, [text]) if len(text) > 3 else [(0, len(pcm) // 2)]
            return pcm[a * 2:e * 2], rate
    raise RuntimeError(f"Edge-Stimme ging nicht für: {text[:40]}")


DIENST = json.loads((pathlib.Path(__file__).resolve().parent.parent / "config.json").read_text(encoding="utf-8")).get("stimme_dienst", "gemini")
import wave  # noqa: E402

for rolle, nummern in rollen.items():
    s = stimmen[rolle]
    if DIENST == "edge":
        for i in nummern:
            stueck, rate = edge(sprechtext(zeilen[i]), rolle)
            p.wav_schreiben(ziel / zeilen[i]["datei"], stueck, rate)
        print(f"{rolle}: {len(nummern)} Zeilen mit Edge {EDGE.get(rolle, EDGE['erzaehlerin'])[0]}", flush=True)
        continue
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
                pcm1, rate1, (a, e) = p.einzeln(t, s["stimme"], rolle, s.get("art"))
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
