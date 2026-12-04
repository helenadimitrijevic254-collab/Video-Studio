"""
Erzeugt alle Sprachzeilen mit deiner lokalen OmniVoice/VoiceStudio-Stimme.

So geht's (im Ordner reels-studio):
  1. VoiceStudio starten (muss auf http://localhost:3900 laufen).
  2. Einmalig:   pip install openai
  3. Schlüssel nur im Terminal setzen, nirgends posten:
       Mac:      export OMNIVOICE_API_KEY="dein-schlüssel"
       Windows:  set OMNIVOICE_API_KEY=dein-schlüssel
  4. Starten:    python stimme_omnivoice.py
  5. Danach:     npm run render

Die Texte kommen aus src/zeilen.json (Feld "sprechtext", inklusive Tags wie
[pause 500ms], [slow]…[/slow], [emphasis]…[/emphasis] für Spannung), die Dateien landen in public/audio/zeilen/.
Das Video passt seine Länge automatisch an die neuen Aufnahmen an.
"""
import json
import os
import sys
from pathlib import Path

from openai import OpenAI

ORDNER = Path(__file__).resolve().parent
STIMME = os.environ.get("OMNIVOICE_VOICE", "default")

key = os.environ.get("OMNIVOICE_API_KEY")
if not key:
    sys.exit("Bitte zuerst OMNIVOICE_API_KEY setzen (siehe Anleitung oben in dieser Datei).")

client = OpenAI(base_url=os.environ.get("OMNIVOICE_URL", "http://localhost:3900/v1"), api_key=key)
zeilen = json.loads((ORDNER / "src" / "zeilen.json").read_text(encoding="utf-8"))
ziel = ORDNER / "public" / "audio" / "zeilen"
ziel.mkdir(parents=True, exist_ok=True)

for z in zeilen:
    text = (z.get("sprechtext") or z["text"]).replace("*", "")
    # Dialogzeilen langsamer sprechen lassen (falls nicht schon eigene Tags drinstehen)
    if z.get("dialog") and "[" not in text:
        text = f"[slow]{text}[/slow]"
    print(f"{z['datei']}: {text}")
    audio = client.audio.speech.create(model="omnivoice", voice=STIMME, input=text, response_format="wav")
    audio.write_to_file(ziel / z["datei"])

# Alte Wortzeiten der Cloud-Stimme passen nicht mehr zu den neuen Aufnahmen
alt = ziel / "timing.json"
if alt.exists():
    alt.unlink()

print(f"Fertig: {len(zeilen)} Sprachdateien in {ziel}")
