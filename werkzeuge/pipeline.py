"""Vollautomatischer Ablauf für ein Storytime-Reel.

    python werkzeuge/pipeline.py vorbereiten [Idee]   Skript, Bilder, Stimme -> studio/
    python werkzeuge/pipeline.py posten <video.mp4>   Video zu Buffer, Post planen

Schlüssel kommen nur aus Umgebungsvariablen (GitHub-Secrets):
GEMINI_API_KEY, BUFFER_API_KEY. Einstellungen in config.json.
Jeder Lauf schreibt ein Protokoll nach laeufe/<lauf>/protokoll.md.
"""

from __future__ import annotations

import base64
import datetime as dt
import io
import json
import os
import pathlib
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import wave
from zoneinfo import ZoneInfo

ORDNER = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
STUDIO = ORDNER / "studio"
CONFIG = json.loads((ORDNER / "config.json").read_text(encoding="utf-8"))
LAUF = os.environ.get("LAUF_ID") or dt.datetime.now(ZoneInfo("Europe/Berlin")).strftime("%Y-%m-%d-%H%M")
LAUF_ORDNER = ORDNER / "laeufe" / LAUF
GEMINI = "https://generativelanguage.googleapis.com/v1beta/models/{}:generateContent"
EFFEKTE = ["papier", "knarzen", "schlag", "klopf", "klingel", "vibration", "ticken", "wind", "rauschen"]


# ---------------------------------------------------------------- Protokoll

def log(text: str) -> None:
    print(text, flush=True)
    LAUF_ORDNER.mkdir(parents=True, exist_ok=True)
    with open(LAUF_ORDNER / "protokoll.md", "a", encoding="utf-8") as f:
        f.write(f"- {dt.datetime.now(ZoneInfo('Europe/Berlin')):%H:%M:%S} {text}\n")
    zusammenfassung = os.environ.get("GITHUB_STEP_SUMMARY")
    if zusammenfassung:
        with open(zusammenfassung, "a", encoding="utf-8") as f:
            f.write(f"- {text}\n")


def abbruch(text: str) -> None:
    log(f"FEHLER: {text}")
    sys.exit(1)


# ---------------------------------------------------------------- HTTP

def http(url: str, daten=None, kopf=None, methode=None, roh: bytes | None = None, versuche: int = 4, zeit: int = 180):
    """JSON-Anfrage mit Wiederholung bei 429/5xx. Gibt (status, json|bytes) zurück."""
    kopf = dict(kopf or {})
    koerper = roh
    if daten is not None:
        koerper = json.dumps(daten).encode()
        kopf.setdefault("Content-Type", "application/json")
    warte = 20
    for versuch in range(versuche):
        anfrage = urllib.request.Request(url, data=koerper, headers=kopf, method=methode)
        try:
            with urllib.request.urlopen(anfrage, timeout=zeit) as antwort:
                inhalt = antwort.read()
                try:
                    return antwort.status, json.loads(inhalt)
                except ValueError:
                    return antwort.status, inhalt
        except urllib.error.HTTPError as fehler:
            text = fehler.read().decode(errors="replace")
            kein_kontingent = fehler.code == 429 and ("limit: 0" in text or "PerDay" in text or "per day" in text.lower())
            if kein_kontingent:
                raise RuntimeError(f"HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {text[:400]}") from None
            if fehler.code in (402, 429, 500, 502, 503, 504) and versuch < versuche - 1:
                m = re.search(r'"retryDelay":\s*"(\d+)', text) or re.search(r"[Rr]etry after (\d+)s", text)
                pause = int(m.group(1)) + 2 if m else warte
                print(f"  {fehler.code}, warte {pause}s …", flush=True)
                time.sleep(min(pause, 65))
                warte = min(warte * 2, 120)
                continue
            raise RuntimeError(f"HTTP {fehler.code}: {text[:600]}") from None
        except (urllib.error.URLError, TimeoutError) as fehler:
            if versuch < versuche - 1:
                time.sleep(warte)
                continue
            raise RuntimeError(f"Netzwerkfehler: {fehler}") from None
    raise RuntimeError("zu viele Versuche")


def gemini_key() -> str:
    k = os.environ.get("GEMINI_API_KEY")
    if not k:
        abbruch("GEMINI_API_KEY fehlt (GitHub-Secret).")
    return k


def gemini(modelle: list[str], daten: dict) -> tuple[str, dict]:
    letzter = ""
    for modell in modelle:
        try:
            _, antwort = http(GEMINI.format(modell), daten, {"x-goog-api-key": gemini_key()})
            if not antwort.get("candidates"):
                letzter = f"{modell}: keine Antwort ({json.dumps(antwort)[:300]})"
                continue
            return modell, antwort
        except RuntimeError as fehler:
            letzter = f"{modell}: {fehler}"
            print(f"  {letzter[:300]}", flush=True)
    raise RuntimeError(letzter)


def teile(antwort: dict) -> list[dict]:
    return antwort["candidates"][0].get("content", {}).get("parts", [])


# ---------------------------------------------------------------- 1. Skript

SKRIPT_ANWEISUNG = f"""Du schreibst kurze deutsche Grusel-/Thriller-Geschichten für Storytime-Reels (TikTok, Hochformat).
Regeln:
- Ich-Erzählerin, Alltagssprache, kurze Sätze, gut vorlesbar. Gesamt 120 bis 190 Wörter (45 bis 75 Sekunden).
- Erster Satz ist ein starker Haken. Klares, überraschendes Ende oder eine Frage an die Zuschauer.
- Höchstens 3 sprechende Figuren. Erzählerin hat immer die Rolle "erzaehlerin".
  Andere Rollen: "frau", "maedchen", "mann", "junge". Dialoge in „deutschen Anführungszeichen“.
- Eine Zeile = ein Satz oder Satzteil, höchstens 14 Wörter.
- Mindestens ein Zettel/Schild/Handy-Nachricht mit kurzem Blocktext (max. 4 Wörter, GROSS) als Feld "schild".
- 5 bis 8 Bilder. Jedes Bild wird von mehreren Zeilen hintereinander benutzt. Erstes Bild beim ersten Satz.
- Bilder werden aus einem Cartoon-Baukasten gezeichnet. Wähle je Bild: ort, licht, requisit und höchstens 2 figuren.
  Die Ich-Erzählerin ist immer typ "frau" (ausdruck meist "angst", bei ruhigen Momenten "neutral"; handy=true wenn sie telefoniert).
  Unheimliche Wesen: "gestalt" (Schatten mit leuchtenden Augen) oder geist=true. requisit "handy_anruf" (Anrufbildschirm, text = Name des
  Anrufers), "zettel"/"brief" (Nahaufnahme, der Text kommt dann als Schild), "tuer_spalt", "augen_im_dunkeln", "leiter". Abwechslung zwischen Nah und Weit.
  "hauptfigur_aussehen" darf leer sein.
- Wichtige Schlüsselwörter (1 bis 3 im ganzen Text) mit *Sternchen* markieren, z. B. *niemand*.
- effekt nur aus: {", ".join(EFFEKTE)} (oder leer). Sparsam, höchstens 4.
- Keine echten Personen, Marken, Kanäle, keine bekannten Geschichten nachmachen. Nichts Blutiges.
- beschreibung: TikTok-Text, 1 Satz mit Neugier-Haken (OHNE Titel, ohne Teil-Nummer, ohne Hashtags).
- hashtags: genau 5 passende Hashtags zur Geschichte (z. B. Ort/Figur + #gruselgeschichte #horrorstory), mit #.
"""

SKRIPT_SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "titel": {"type": "STRING"},
        "hauptfigur_aussehen": {"type": "STRING"},
        "beschreibung": {"type": "STRING"},
        "hashtags": {"type": "ARRAY", "items": {"type": "STRING"}},
        "bilder": {"type": "ARRAY", "items": {"type": "OBJECT", "properties": {
            "id": {"type": "STRING"},
            "ort": {"type": "STRING", "enum": ["zimmer", "schlafzimmer", "flur", "kueche", "treppenhaus", "dachboden", "haus_nacht", "strasse_nacht"]},
            "licht": {"type": "STRING", "enum": ["lampe", "mond", "handy", "dunkel"]},
            "requisit": {"type": "STRING", "enum": ["keins", "handy_anruf", "zettel", "brief", "tuer_spalt", "augen_im_dunkeln", "leiter"]},
            "text": {"type": "STRING"},
            "figuren": {"type": "ARRAY", "items": {"type": "OBJECT", "properties": {
                "typ": {"type": "STRING", "enum": ["frau", "maedchen", "oma", "mann", "gestalt"]},
                "ausdruck": {"type": "STRING", "enum": ["angst", "neutral", "grinsen"]},
                "handy": {"type": "BOOLEAN"},
                "position": {"type": "STRING", "enum": ["links", "mitte", "rechts"]},
                "nah": {"type": "BOOLEAN"},
                "geist": {"type": "BOOLEAN"}}, "required": ["typ", "ausdruck"]}},
        }, "required": ["id", "ort", "licht", "requisit", "figuren"]}},
        "zeilen": {"type": "ARRAY", "items": {"type": "OBJECT", "properties": {
            "rolle": {"type": "STRING"},
            "text": {"type": "STRING"},
            "bild": {"type": "STRING"},
            "kamera": {"type": "STRING", "enum": ["rein", "raus", "links", "rechts", "ruhig"]},
            "schild": {"type": "STRING"},
            "effekt": {"type": "STRING"},
        }, "required": ["rolle", "text", "bild"]}},
    },
    "required": ["titel", "hauptfigur_aussehen", "beschreibung", "bilder", "zeilen"],
}


def beschreibung_bauen(skript: dict) -> str:
    """Helenas Regel: Name der Geschichte + Teil X + Satz + genau 5 passende Hashtags."""
    teil = skript.get("teil", 1)
    satz = re.sub(r"#\S+", "", skript.get("beschreibung", "")).strip()
    tags = []
    for t in skript.get("hashtags", []) + ["#gruselgeschichte", "#horrorstory", "#storytime", "#gänsehaut", "#creepy"]:
        t = "#" + t.strip().lstrip("#").replace(" ", "")
        if len(t) > 1 and t.lower() not in [x.lower() for x in tags]:
            tags.append(t)
    return f"{skript['titel']} – Teil {teil}\n{satz}\n{' '.join(tags[:5])}"


def fruehere_titel() -> list[str]:
    titel = []
    for datei in sorted((ORDNER / "laeufe").glob("*/skript.json"))[-30:]:
        try:
            titel.append(json.loads(datei.read_text(encoding="utf-8"))["titel"])
        except (ValueError, KeyError):
            pass
    return titel


def skript_schreiben(idee: str) -> dict:
    beispiel = (ORDNER / "skripte" / "beispiele" / "der-aufzug-um-2311.md").read_text(encoding="utf-8")
    alt = fruehere_titel()
    prompt = (
        f"Idee: {idee or 'Denk dir selbst eine neue unheimliche Alltagssituation aus (nicht Aufzug).'}\n"
        + (f"Diese Titel gab es schon, mach etwas anderes: {', '.join(alt)}\n" if alt else "")
        + f"\nStil-Beispiel (nicht kopieren):\n{beispiel}"
    )
    modell, antwort = gemini(CONFIG["modelle"]["text"], {
        "systemInstruction": {"parts": [{"text": SKRIPT_ANWEISUNG}]},
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 1.0, "responseMimeType": "application/json",
                             "responseSchema": SKRIPT_SCHEMA},
    })
    skript = json.loads("".join(t.get("text", "") for t in teile(antwort)))
    pruefe_skript(skript)
    log(f"Skript „{skript['titel']}“ geschrieben ({modell}, {len(skript['zeilen'])} Zeilen, {len(skript['bilder'])} Bilder).")
    return skript


def pruefe_skript(s: dict) -> None:
    ids = {b["id"] for b in s["bilder"]}
    if not s["zeilen"] or not ids:
        raise RuntimeError("Skript ohne Zeilen oder Bilder")
    for z in s["zeilen"]:
        if z["bild"] not in ids:
            z["bild"] = s["zeilen"][0]["bild"] if s["zeilen"][0]["bild"] in ids else next(iter(ids))
        if z.get("rolle") not in CONFIG["stimmen"]:
            z["rolle"] = "erzaehlerin"
        if z.get("effekt") and z["effekt"].replace(".wav", "") not in EFFEKTE:
            z["effekt"] = ""
    woerter = sum(len(z["text"].split()) for z in s["zeilen"])
    if not 60 <= woerter <= 320:
        raise RuntimeError(f"Skript hat {woerter} Wörter, erwartet etwa 120 bis 190")


# ---------------------------------------------------------------- 2. Bilder

BILD_STIL = (
    "Single full-frame scene, one image only, no comic panels, no split screen. "
    "2D cartoon animation still in the style of German horror storytime cartoons: thick dark outlines, "
    "flat colors with simple soft shading, simple geometric characters with big round white eyes and small black pupils, "
    "expressive worried or scared faces, simple rooms with clear furniture. Night scene, muted dusty blue and purple palette, "
    "one warm yellow lamp or window light. Eerie, not gory. No text, no letters, no watermark. "
)


def bild_zuschneiden(roh: bytes, ziel: pathlib.Path, ersatz: bool = False) -> None:
    from PIL import Image
    bild = Image.open(io.BytesIO(roh)).convert("RGB")
    if ersatz:  # Wasserzeichen unten rechts abschneiden
        bild = bild.crop((0, 0, bild.size[0], int(bild.size[1] * 0.93)))
    b, h = bild.size
    soll = 1080 / 1920
    if b / h > soll:
        nb = int(h * soll)
        bild = bild.crop(((b - nb) // 2, 0, (b - nb) // 2 + nb, h))
    else:
        nh = int(b / soll)
        bild = bild.crop((0, (h - nh) // 2, b, (h - nh) // 2 + nh))
    bild.resize((1080, 1920), Image.LANCZOS).save(ziel, "JPEG", quality=90)


def bild_gemini(prompt: str, extra: list[bytes] | None = None) -> bytes:
    """Bild im Stil der Vorlagen aus stil/ (Helenas freigegebene Cartoon-Bilder)."""
    teile_ein = []
    for datei in sorted((ORDNER / "stil").glob("*.jpg"))[:3]:
        teile_ein.append({"inlineData": {"mimeType": "image/jpeg", "data": base64.b64encode(datei.read_bytes()).decode()}})
    for roh in extra or []:
        teile_ein.append({"inlineData": {"mimeType": "image/jpeg", "data": base64.b64encode(roh).decode()}})
    text = ("Draw a NEW image in exactly the same cartoon style as the reference images "
            "(same line thickness, flat colors, big round eyes, dark purple-blue night palette). "
            "Do not copy their scenes or characters unless asked. "
            + ("The last reference shows the main character: keep her look identical. " if extra else "")
            + prompt)
    _, antwort = gemini(CONFIG["modelle"]["bild"], {
        "contents": [{"role": "user", "parts": teile_ein + [{"text": text}]}],
        "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": "9:16"}},
    })
    for t in teile(antwort):
        daten = t.get("inlineData") or t.get("inline_data")
        if daten:
            return base64.b64decode(daten["data"])
    raise RuntimeError("Gemini hat kein Bild geliefert")


def bild_pollinations(prompt: str, nummer: int) -> bytes:
    url = ("https://image.pollinations.ai/prompt/" + urllib.parse.quote(prompt[:900])
           + f"?width=1080&height=1920&nologo=true&model=flux&seed={nummer + 7}")
    _, daten = http(url, kopf={"User-Agent": "video-studio"}, zeit=240, versuche=5)
    if not isinstance(daten, bytes) or len(daten) < 5000:
        raise RuntimeError("Pollinations hat kein Bild geliefert")
    return daten


def bilder_machen(skript: dict) -> dict[str, str]:
    """Kostenlose Cartoon-Bilder aus dem Baukasten (werkzeuge/szenen.py) im Dachboden-Stil."""
    import szenen
    ziel = STUDIO / "public" / "bilder"
    ziel.mkdir(parents=True, exist_ok=True)
    for alt in ziel.glob("*"):
        alt.unlink()
    pfade = {}
    for i, b in enumerate(skript["bilder"]):
        datei = ziel / f"{i + 1:02d}.svg"
        datei.write_text(szenen.zeichne(b), encoding="utf-8")
        pfade[b["id"]] = f"bilder/{datei.name}"
    log(f"{len(pfade)} Cartoon-Bilder gezeichnet (Baukasten, kostenlos).")
    return pfade


# ---------------------------------------------------------------- 3. Stimme

def ohne_sterne(t: str) -> str:
    return t.replace("*", "")


def tts(texte: list[str], stimme: str, rolle: str, art: str | None = None, nur_text: bool = False) -> tuple[bytes, int]:
    """Spricht mehrere Zeilen in EINER Anfrage (spart das Tageslimit). Gibt PCM-Daten (16 bit mono) und Rate."""
    art = art or {
        "erzaehlerin": "ruhig, flüssig, etwas geheimnisvoll, normales Erzähltempo",
        "erzaehler": "ruhig, tief, geheimnisvoll, normales Erzähltempo",
        "maedchen": "junges Mädchen, leise, etwas unheimlich, langsam",
        "junge": "Junge, unsicher, langsam",
        "mann": "tiefe Männerstimme, ernst, langsam",
        "frau": "Frau, besorgt, langsam",
    }.get(rolle, "ruhig, normales Tempo")
    absaetze = "\n\n".join(ohne_sterne(t) for t in texte)
    if nur_text:
        prompt = absaetze
    elif len(texte) == 1:
        prompt = f"Sprich {art}: {absaetze}"
    else:
        prompt = (f"Lies den folgenden deutschen Text vor ({art}). Mach nach jedem Absatz eine deutliche Pause "
                  f"von etwa einer Sekunde. Lies nur den Text, sonst nichts.\n\n{absaetze}")
    _, antwort = gemini(CONFIG["modelle"]["stimme"], {
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {
            "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": stimme}}}},
    })
    for t in teile(antwort):
        daten = t.get("inlineData") or t.get("inline_data")
        if daten:
            roh = base64.b64decode(daten["data"])
            mime = daten.get("mimeType", "")
            if roh[:4] == b"RIFF":
                with wave.open(io.BytesIO(roh)) as w:
                    return w.readframes(w.getnframes()), w.getframerate()
            m = re.search(r"rate=(\d+)", mime)
            return roh, int(m.group(1)) if m else 24000
    raise RuntimeError("Gemini hat keine Stimme geliefert")


def aufteilen(pcm: bytes, rate: int, texte: list[str]) -> list[tuple[int, int]]:
    """Schneidet eine Aufnahme mit mehreren Absätzen an den passenden Pausen in len(texte) Stücke."""
    import numpy as np
    s = np.frombuffer(pcm, dtype=np.int16).astype(np.float32)
    fenster = int(rate * 0.02)
    n = len(s) // fenster
    rms = np.sqrt((s[: n * fenster].reshape(n, fenster) ** 2).mean(axis=1) + 1e-9)
    db = 20 * np.log10(rms + 1e-9)
    still = db < (np.percentile(db, 95) - 32)
    laut = np.where(~still)[0]
    if not len(laut):
        raise RuntimeError("Aufnahme ist stumm")
    anfang, ende = laut[0], laut[-1] + 1
    if len(texte) == 1:
        sek = (ende - anfang) * 0.02
        if sek > len(ohne_sterne(texte[0])) * 0.11 + 2.0:
            raise RuntimeError(f"Aufnahme zu lang ({sek:.1f}s für {len(texte[0])} Zeichen), vermutlich Anweisung mitgelesen")
        return [(anfang * fenster, ende * fenster)]
    # Pausen (Folgen stiller Fenster) innerhalb der Sprache
    pausen = []
    i = anfang
    while i < ende:
        if still[i]:
            j = i
            while j < ende and still[j]:
                j += 1
            if (j - i) * 0.02 >= 0.18:
                pausen.append((i, j))
            i = j
        else:
            i += 1
    k = len(texte) - 1
    if len(pausen) < k:
        raise RuntimeError(f"nur {len(pausen)} Pausen für {len(texte)} Zeilen")
    gesamt = ende - anfang
    laengen = [max(1, len(ohne_sterne(t))) for t in texte]
    soll = [sum(laengen[: m + 1]) / sum(laengen) * gesamt + anfang for m in range(k)]
    mitte = [(a + b) / 2 for a, b in pausen]
    dauer = [(b - a) * 0.02 for a, b in pausen]
    # DP: k Pausen in Reihenfolge wählen, nah an der erwarteten Stelle und möglichst lang
    unend = float("inf")
    P = len(pausen)
    kosten = [[unend] * P for _ in range(k)]
    vor = [[-1] * P for _ in range(k)]
    for m in range(k):
        for p in range(P):
            eigen = ((mitte[p] - soll[m]) / gesamt) ** 2 * 40 - min(dauer[p], 1.2)
            if m == 0:
                kosten[m][p] = eigen
            else:
                beste = min(range(p), key=lambda q: kosten[m - 1][q], default=None)
                if beste is not None and kosten[m - 1][beste] < unend:
                    kosten[m][p] = kosten[m - 1][beste] + eigen
                    vor[m][p] = beste
    p = min(range(P), key=lambda q: kosten[k - 1][q])
    if kosten[k - 1][p] == unend:
        raise RuntimeError("Schnitt nicht möglich")
    wahl = []
    for m in range(k - 1, -1, -1):
        wahl.append(p)
        p = vor[m][p]
    wahl.reverse()
    stuecke = []
    start = anfang
    for p in wahl:
        a, b = pausen[p]
        stuecke.append((start * fenster, a * fenster))
        start = b
    stuecke.append((start * fenster, ende * fenster))
    # Plausibel? Jedes Stück muss grob zur Textlänge passen.
    for (a, b), l in zip(stuecke, laengen):
        sek = (b - a) / rate
        if sek < 0.25 or sek > l * 0.2 + 2.5:
            raise RuntimeError(f"Schnitt unplausibel ({sek:.1f}s für {l} Zeichen)")
    return stuecke


def einzeln(text: str, stimme: str, rolle: str, art: str | None = None):
    """Eine Zeile sprechen; bei zu langer Aufnahme erneut, zuletzt ohne Stil-Anweisung."""
    letzter = None
    for versuch in range(3):
        pcm, rate = tts([text], stimme, rolle, art, nur_text=versuch == 2)
        try:
            (a, e), = aufteilen(pcm, rate, [text])
            return pcm, rate, (a, e)
        except RuntimeError as fehler:
            letzter = fehler
            print(f"  Zeile neu ({fehler})", flush=True)
    raise RuntimeError(str(letzter))


def wav_schreiben(datei: pathlib.Path, pcm: bytes, rate: int) -> float:
    rand = b"\x00\x00" * int(rate * 0.06)
    with wave.open(str(datei), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(rand + pcm + rand)
    return (len(pcm) + 2 * len(rand)) / 2 / rate


def stimmen_machen(skript: dict) -> list[str]:
    ziel = STUDIO / "public" / "audio" / "zeilen"
    ziel.mkdir(parents=True, exist_ok=True)
    for alt in ziel.glob("*"):
        alt.unlink()
    zeilen = skript["zeilen"]
    dateien = [f"{i + 1:02d}.wav" for i in range(len(zeilen))]
    rollen = {}
    for i, z in enumerate(zeilen):
        rollen.setdefault(z["rolle"], []).append(i)
    for rolle, nummern in rollen.items():
        stimme = CONFIG["stimmen"][rolle]
        texte = [zeilen[i]["text"] for i in nummern]
        # in Blöcken zu höchstens 12 Zeilen, damit eine Antwort nicht zu lang wird
        for b in range(0, len(nummern), 12):
            block, btexte = nummern[b:b + 12], texte[b:b + 12]
            try:
                pcm, rate = tts(btexte, stimme, rolle)
                stuecke = aufteilen(pcm, rate, btexte)
            except RuntimeError as fehler:
                log(f"Stimme {rolle}: Sammel-Aufnahme klappte nicht ({str(fehler)[:150]}), einzeln …")
                stuecke = None
            if stuecke:
                for i, (a, e) in zip(block, stuecke):
                    wav_schreiben(ziel / dateien[i], pcm[a * 2:e * 2], rate)
            else:
                for i, t in zip(block, btexte):
                    pcm1, rate1, (a, e) = einzeln(t, stimme, rolle)
                    wav_schreiben(ziel / dateien[i], pcm1[a * 2:e * 2], rate1)
                    time.sleep(4)
        log(f"Stimme „{stimme}“ für {rolle}: {len(nummern)} Zeilen.")
    return dateien


# ---------------------------------------------------------------- Zusammenbauen

def studio_fuellen(skript: dict, bildpfade: dict, dateien: list[str]) -> None:
    zeilen = []
    letztes_bild = None
    for z, datei in zip(skript["zeilen"], dateien):
        e = {"datei": datei, "text": z["text"], "bild": bildpfade[z["bild"]]}
        neu = z["bild"] != letztes_bild
        if neu:
            e["kamera"] = z.get("kamera") or "rein"
        if z["rolle"] != "erzaehlerin" and z["rolle"] != "erzaehler":
            e["dialog"] = True
        if z.get("schild"):
            w = z["schild"].upper().replace(" / ", " ").split()
            schild_text = "\n".join([" ".join(w[: (len(w) + 1) // 2]), " ".join(w[(len(w) + 1) // 2:])]) if len(w) > 2 else " ".join(w)
            e["schild"] = {"text": schild_text, "x": 540, "y": 820, "breite": 460,
                           "farbe": "#D7263D" if any(w in z["schild"].lower() for w in ("nicht", "lauf", "hilfe", "tot")) else "#1a1a1a"}
        if z.get("effekt"):
            e["effekt"] = {"datei": z["effekt"].replace(".wav", "") + ".wav", "lautstaerke": 0.55}
        e["pauseDanach"] = 0.45 if e.get("dialog") else 0.3
        letztes_bild = z["bild"]
        zeilen.append(e)
    # Szenenwechsel bekommt etwas mehr Luft
    for a, b in zip(zeilen, zeilen[1:]):
        if a["bild"] != b["bild"]:
            a["pauseDanach"] = max(a["pauseDanach"], 0.6)
    (STUDIO / "src" / "zeilen.json").write_text(json.dumps(zeilen, ensure_ascii=False, indent=1), encoding="utf-8")


def vorbereiten(idee: str) -> None:
    LAUF_ORDNER.mkdir(parents=True, exist_ok=True)
    log(f"Lauf {LAUF} startet. Idee: {idee or '(frei)'}")
    try:
        skript = skript_schreiben(idee)
    except RuntimeError as fehler:
        abbruch(f"Skript: {fehler}")
    (LAUF_ORDNER / "skript.json").write_text(json.dumps(skript, ensure_ascii=False, indent=1), encoding="utf-8")
    try:
        bildpfade = bilder_machen(skript)
    except RuntimeError as fehler:
        abbruch(f"Bilder: {fehler}")
    try:
        dateien = stimmen_machen(skript)
    except RuntimeError as fehler:
        abbruch(f"Stimme: {fehler}")
    studio_fuellen(skript, bildpfade, dateien)
    log("Alles für das Video vorbereitet.")


# ---------------------------------------------------------------- 4. Buffer

BUFFER_GQL = "https://api.buffer.com"


def buffer_key() -> str:
    k = os.environ.get("BUFFER_API_KEY")
    if not k:
        abbruch("BUFFER_API_KEY fehlt (GitHub-Secret).")
    return k


def buffer_gql(abfrage: str) -> dict:
    _, antwort = http(BUFFER_GQL, {"query": abfrage}, {"Authorization": f"Bearer {buffer_key()}"}, versuche=3)
    if antwort.get("errors"):
        raise RuntimeError(json.dumps(antwort["errors"])[:600])
    return antwort["data"]


def buffer_hochladen(video: pathlib.Path) -> str:
    org = CONFIG["buffer"]["organisation_id"]
    b64 = lambda t: base64.b64encode(t.encode()).decode()
    daten = video.read_bytes()
    status, antwort = http("https://uploads.buffer.com/uploads", kopf={
        "Authorization": f"Bearer {buffer_key()}",
        "Tus-Resumable": "1.0.0",
        "Content-Type": "application/offset+octet-stream",
        "Upload-Length": str(len(daten)),
        "Upload-Metadata": f"filename {b64(video.name)},organizationId {b64(org)}",
    }, methode="POST", roh=daten, versuche=3, zeit=600)
    if not isinstance(antwort, dict) or "id" not in antwort:
        raise RuntimeError(f"Upload-Antwort unerwartet ({status}): {str(antwort)[:300]}")
    asset = antwort["id"]
    for _ in range(40):
        if antwort.get("status") == "ready":
            return asset
        time.sleep(15)
        d = buffer_gql(f'query {{ assets(input: {{organizationId: "{org}", ids: ["{asset}"]}}) {{ edges {{ node {{ id status }} }} }} }}')
        antwort = d["assets"]["edges"][0]["node"]
    raise RuntimeError("Buffer hat das Video nicht fertig verarbeitet")


def naechste_postzeit() -> dt.datetime:
    zone = ZoneInfo(CONFIG["buffer"]["zeitzone"])
    jetzt = dt.datetime.now(zone)
    kandidaten = []
    for tag in range(0, 8):
        datum = (jetzt + dt.timedelta(days=tag)).date()
        for z in CONFIG["buffer"]["postzeiten"]:
            h, m = map(int, z.split(":"))
            t = dt.datetime(datum.year, datum.month, datum.day, h, m, tzinfo=zone)
            if t > jetzt + dt.timedelta(minutes=30):
                kandidaten.append(t)
    belegt = set()
    for datei in (ORDNER / "laeufe").glob("*/post.json"):
        try:
            belegt.add(json.loads(datei.read_text(encoding="utf-8"))["zeit"])
        except (ValueError, KeyError):
            pass
    for t in sorted(kandidaten):
        if t.isoformat() not in belegt:
            return t
    return sorted(kandidaten)[0]


def gql_text(t: str) -> str:
    return json.dumps(t, ensure_ascii=False)


def posten(video_pfad: str) -> None:
    video = pathlib.Path(video_pfad)
    if not CONFIG["buffer"].get("automatisch_hochladen", False):
        log("Video liegt im Lager und wartet auf Helenas Freigabe im Chat. Noch nicht bei Buffer.")
        return
    skript = json.loads((LAUF_ORDNER / "skript.json").read_text(encoding="utf-8"))
    try:
        asset = buffer_hochladen(video)
    except RuntimeError as fehler:
        abbruch(f"Buffer-Upload: {fehler}")
    log("Video zu Buffer hochgeladen.")
    zeit = naechste_postzeit()
    entwurf = CONFIG["buffer"].get("als_entwurf", False)
    text = beschreibung_bauen(skript)
    tiktok = f'metadata: {{ tiktok: {{ title: {gql_text(skript["titel"][:90])}, isAiGenerated: true }} }}' \
        if CONFIG["buffer"].get("ki_kennzeichnung", True) else ""

    def mutation(meta: str) -> str:
        return f"""mutation {{ createPost(input: {{
            text: {gql_text(text)}
            channelId: "{CONFIG['buffer']['kanal_id']}"
            schedulingType: automatic
            mode: customScheduled
            dueAt: "{zeit.isoformat()}"
            {"saveToDraft: true" if entwurf else ""}
            assets: [{{ video: {{ id: "{asset}", metadata: {{ thumbnailOffset: 1500 }} }} }}]
            {meta}
        }}) {{ ... on PostActionSuccess {{ post {{ id dueAt }} }} ... on MutationError {{ message }} }} }}"""

    try:
        d = buffer_gql(mutation(tiktok))
    except RuntimeError as fehler:
        log(f"Post mit TikTok-Zusatzfeldern abgelehnt ({str(fehler)[:200]}), ohne erneut …")
        d = buffer_gql(mutation(""))
    ergebnis = d["createPost"]
    if "message" in ergebnis and "post" not in ergebnis:
        if tiktok:
            d = buffer_gql(mutation(""))
            ergebnis = d["createPost"]
        if "post" not in ergebnis:
            abbruch(f"Buffer: {ergebnis.get('message')}")
    art = "als Entwurf gespeichert" if entwurf else "geplant"
    log(f"TikTok-Post {art} für {zeit:%d.%m.%Y %H:%M} Uhr (Buffer-Post {ergebnis['post']['id']}).")
    (LAUF_ORDNER / "post.json").write_text(json.dumps({"zeit": zeit.isoformat(), "post": ergebnis["post"]}, indent=1),
                                           encoding="utf-8")


if __name__ == "__main__":
    befehl = sys.argv[1] if len(sys.argv) > 1 else ""
    if befehl == "vorbereiten":
        vorbereiten(sys.argv[2] if len(sys.argv) > 2 else "")
    elif befehl == "posten":
        posten(sys.argv[2])
    else:
        sys.exit(__doc__)
