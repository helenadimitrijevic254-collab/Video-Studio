"""
Spricht alle Zeilen des Dachboden-Videos mit deinen ElevenLabs-Stimmen.

  Mädchen (Erzählerin): Lola  (N6qqKFFNwjlxdW6BXD71)
  Oma:                  Maya  (MGG5Irb57ATHvyIeTEYo)

So geht's (im Ordner reels-studio):
  1. Einmalig:   pip install requests
  2. Schlüssel nur im Terminal setzen, nirgends posten:
       Mac:      export ELEVENLABS_API_KEY="dein-schlüssel"
       Windows:  set ELEVENLABS_API_KEY=dein-schlüssel
  3. Starten:    python stimme_elevenlabs.py
  4. Danach:     npm install   (nur beim ersten Mal)
                 npm run render   → fertiges Video in out/reel.mp4

Das Skript schreibt public/audio/zeilen/01.wav … 22.wav, dazu timing.json
(Untertitel genau auf die Wörter) und mund.json (Mundbewegung).
"""
import base64
import json
import math
import os
import re
import struct
import sys
import wave
from pathlib import Path

import requests

LOLA = "N6qqKFFNwjlxdW6BXD71"
MAYA = "MGG5Irb57ATHvyIeTEYo"
MODELL = "eleven_multilingual_v2"
RATE = 24000  # pcm_24000 geht in allen ElevenLabs-Tarifen

ORDNER = Path(__file__).resolve().parent
ZIEL = ORDNER / "public" / "audio" / "zeilen"
ZIEL.mkdir(parents=True, exist_ok=True)

key = os.environ.get("ELEVENLABS_API_KEY")
if not key:
    sys.exit("Bitte zuerst ELEVENLABS_API_KEY setzen (siehe Anleitung oben in dieser Datei).")

zeilen = json.loads((ORDNER / "src" / "zeilen.json").read_text(encoding="utf-8"))


def einstellungen(z):
    """Ängstliche Zeilen: weniger Stabilität = mehr Gefühl. Oma: ruhig und langsam."""
    if z.get("sprecher") == "oma":
        return {"stability": 0.55, "similarity_boost": 0.8, "style": 0.3, "use_speaker_boost": True, "speed": 0.85}
    if z.get("gefuehl") == "angst":
        return {"stability": 0.3, "similarity_boost": 0.8, "style": 0.55, "use_speaker_boost": True, "speed": 1.0}
    return {"stability": 0.45, "similarity_boost": 0.8, "style": 0.35, "use_speaker_boost": True, "speed": 1.0}


timing, mund = {}, {}
for z in zeilen:
    roh = re.sub(r"\[[^\]]*\]", " ", z.get("sprechtext") or z["text"]).replace("*", "")
    text = re.sub(r"[„“]", "", roh).strip()
    stimme = MAYA if z.get("sprecher") == "oma" else LOLA
    print(f"{z['datei']} ({'Oma' if stimme == MAYA else 'Mädchen'}): {text}")
    r = requests.post(
        f"https://api.elevenlabs.io/v1/text-to-speech/{stimme}/with-timestamps",
        params={"output_format": f"pcm_{RATE}"},
        headers={"xi-api-key": key, "Content-Type": "application/json"},
        json={"text": text, "model_id": MODELL, "language_code": "de", "voice_settings": einstellungen(z)},
        timeout=120,
    )
    if r.status_code != 200:
        sys.exit(f"Fehler {r.status_code}: {r.text[:300]}")
    antwort = r.json()
    pcm = base64.b64decode(antwort["audio_base64"])
    if z.get("leise"):
        werte = struct.unpack(f"<{len(pcm) // 2}h", pcm)
        pcm = struct.pack(f"<{len(werte)}h", *[int(v * 0.7) for v in werte])
    with wave.open(str(ZIEL / z["datei"]), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(pcm)
    dauer = len(pcm) / 2 / RATE

    # Wortstarts aus den Zeichen-Zeiten
    al = antwort.get("alignment") or {}
    zeichen, starts = al.get("characters", []), al.get("character_start_times_seconds", [])
    woerter, neu = [], True
    for c, t in zip(zeichen, starts):
        if c.isspace():
            neu = True
        elif neu and re.match(r"\w", c):
            woerter.append(round(t, 3))
            neu = False
    if len(woerter) == len(roh.split()):
        timing[z["datei"]] = {"dauer": round(dauer, 3), "woerter": woerter}

    # Mund auf/zu je Videobild (30 fps) nach Lautstärke
    werte = struct.unpack(f"<{len(pcm) // 2}h", pcm)
    hop = RATE // 30
    rms = [math.sqrt(sum(v * v for v in werte[i:i + hop]) / max(1, len(werte[i:i + hop]))) for i in range(0, len(werte), hop)]
    grenze = 0.22 * (max(rms) or 1)
    mund[z["datei"]] = [0 if (i % 4 == 3) else int(x > grenze) for i, x in enumerate(rms)]

(ZIEL / "timing.json").write_text(json.dumps(timing, indent=1), encoding="utf-8")
(ZIEL / "mund.json").write_text(json.dumps(mund), encoding="utf-8")
print(f"Fertig: {len(zeilen)} Zeilen. Jetzt: npm run render")
