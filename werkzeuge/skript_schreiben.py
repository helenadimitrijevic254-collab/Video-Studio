"""Schreibt mit Google Gemini einen Skript-Entwurf für ein Storytime-Reel.

Aufruf (in GitHub Actions):
    python werkzeuge/skript_schreiben.py "Idee" [Anzahl Teile]

Braucht die Umgebungsvariable GEMINI_API_KEY (als GitHub-Secret hinterlegt).
Optional GEMINI_MODEL (Standard: gemini-3.6-flash).
Der Entwurf landet in skripte/entwuerfe/. Nichts wird veröffentlicht.
"""

import datetime
import json
import os
import pathlib
import re
import sys
import urllib.error
import urllib.request

ORDNER = pathlib.Path(__file__).resolve().parent.parent
BEISPIEL = ORDNER / "skripte" / "beispiele" / "der-aufzug-um-2311.md"

ANWEISUNG = """Du schreibst kurze deutsche Grusel- und Thriller-Geschichten für Storytime-Reels
(TikTok, Instagram Reels, YouTube Shorts, Hochformat).

Regeln:
- Ich-Erzählerin, Alltagssprache, kurze Sätze, gut vorlesbar.
- Ein Teil dauert gesprochen 45 bis 75 Sekunden (etwa 120 bis 190 Wörter).
- Starker erster Satz als Haken in den ersten 3 Sekunden.
- Höchstens 3 sprechende Figuren. Jede Zeile beginnt mit **Figur:**.
- Dialoge in „deutschen Anführungszeichen“.
- Mindestens ein Zettel, Schild oder eine Nachricht mit kurzem Blocktext als Story-Element.
- Bei mehreren Teilen: jeder Teil endet mit einem Cliffhanger, der letzte Teil mit einem klaren Ende.
- Keine echten Personen, Marken, Kanäle oder bekannten Geschichten nachmachen. Nichts Blutiges.

Gib genau dieses Format zurück (Markdown):
# Titel

Figuren: ... (mit kurzer Beschreibung und passender Stimme, z. B. Frau warm, Mann tief, Mädchen hell)

## Teil 1
**Figur:** Text
...

## Bildideen
1. kurze Szene für ein flaches 2D-Nachtbild
...

## Beschreibung für TikTok
Ein bis zwei Sätze plus 5 Hashtags.
"""


def gemini(prompt: str) -> str:
    schluessel = os.environ.get("GEMINI_API_KEY")
    if not schluessel:
        sys.exit("GEMINI_API_KEY fehlt. Bitte als GitHub-Secret hinterlegen.")
    modell = os.environ.get("GEMINI_MODEL") or "gemini-3.6-flash"
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{modell}:generateContent"
    daten = {
        "systemInstruction": {"parts": [{"text": ANWEISUNG}]},
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.9},
    }
    anfrage = urllib.request.Request(
        url,
        data=json.dumps(daten).encode(),
        headers={"Content-Type": "application/json", "x-goog-api-key": schluessel},
    )
    try:
        with urllib.request.urlopen(anfrage, timeout=180) as antwort:
            ergebnis = json.load(antwort)
    except urllib.error.HTTPError as fehler:
        sys.exit(f"Gemini-Fehler {fehler.code}: {fehler.read().decode()[:500]}")
    teile = ergebnis["candidates"][0]["content"]["parts"]
    return "".join(t.get("text", "") for t in teile).strip()


def dateiname(text: str) -> str:
    titel = next((z[2:] for z in text.splitlines() if z.startswith("# ")), "skript")
    for alt, neu in {"ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss"}.items():
        titel = titel.lower().replace(alt, neu)
    titel = re.sub(r"[^a-z0-9]+", "-", titel).strip("-")[:50] or "skript"
    return f"{datetime.date.today():%Y-%m-%d}-{titel}.md"


def main() -> None:
    idee = sys.argv[1] if len(sys.argv) > 1 else ""
    teile = sys.argv[2] if len(sys.argv) > 2 else "1"
    beispiel = BEISPIEL.read_text(encoding="utf-8")
    prompt = (
        f"Idee: {idee or 'Denk dir selbst eine neue unheimliche Alltagssituation aus.'}\n"
        f"Anzahl Teile: {teile}\n\n"
        "So klingt eine Geschichte, die gut ankam (nur als Stil-Beispiel, nicht kopieren):\n\n"
        f"{beispiel}"
    )
    text = gemini(prompt)
    ziel = ORDNER / "skripte" / "entwuerfe" / dateiname(text)
    ziel.write_text(text + "\n", encoding="utf-8")
    print(f"Entwurf gespeichert: {ziel.relative_to(ORDNER)}")
    zusammenfassung = os.environ.get("GITHUB_STEP_SUMMARY")
    if zusammenfassung:
        with open(zusammenfassung, "a", encoding="utf-8") as f:
            f.write(f"## Neuer Entwurf: `{ziel.relative_to(ORDNER)}`\n\n{text}\n")


if __name__ == "__main__":
    main()
