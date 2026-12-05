"""Spricht jede Zeile aus einer JSON-Liste mit edge-tts (kostenlos) und speichert die Wortzeiten.
Aufruf: stimmproben.py liste.json zielordner
Ergebnis je Zeile: <datei>.mp3 und <datei>.json ({"woerter": [[start_s, ende_s, wort], ...]})."""
import asyncio, json, sys, pathlib
import edge_tts

liste = json.load(open(sys.argv[1], encoding="utf-8"))
ziel = pathlib.Path(sys.argv[2])


async def eine(z):
    out = ziel / (z["datei"] + ".mp3")
    out.parent.mkdir(parents=True, exist_ok=True)
    for versuch in range(4):
        try:
            try:
                c = edge_tts.Communicate(z["text"], z["stimme"], rate=z.get("tempo", "+0%"), pitch=z.get("hoehe", "+0Hz"), boundary="WordBoundary")
            except TypeError:
                c = edge_tts.Communicate(z["text"], z["stimme"], rate=z.get("tempo", "+0%"), pitch=z.get("hoehe", "+0Hz"))
            audio, woerter = bytearray(), []
            async for ch in c.stream():
                if ch["type"] == "audio":
                    audio += ch["data"]
                elif ch["type"] == "WordBoundary":
                    woerter.append([ch["offset"] / 1e7, (ch["offset"] + ch["duration"]) / 1e7, ch["text"]])
            if len(audio) > 1000:
                out.write_bytes(bytes(audio))
                (ziel / (z["datei"] + ".json")).write_text(json.dumps({"woerter": woerter}, ensure_ascii=False))
                print("ok", z["datei"], len(woerter), "Wörter", flush=True)
                return True
        except Exception as e:
            print("nochmal", z["datei"], repr(e)[:200], flush=True)
        await asyncio.sleep(3)
    print("FEHLER", z["datei"], flush=True)
    return False


async def alle():
    fehler = 0
    for z in liste:
        if not await eine(z):
            fehler += 1
    print("fehler:", fehler)

asyncio.run(alle())
