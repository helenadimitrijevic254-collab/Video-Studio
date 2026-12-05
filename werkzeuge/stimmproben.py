"""Spricht jede Zeile aus einer JSON-Liste mit edge-tts. Aufruf: stimmproben.py liste.json zielordner"""
import json, subprocess, sys, pathlib, time
liste = json.load(open(sys.argv[1], encoding="utf-8"))
ziel = pathlib.Path(sys.argv[2]); ziel.mkdir(parents=True, exist_ok=True)
fehler = 0
for z in liste:
    out = ziel / (z["datei"] + ".mp3")
    for versuch in range(3):
        r = subprocess.run(["edge-tts", "--voice", z["stimme"], f"--rate={z.get('tempo', '+0%')}",
                            f"--pitch={z.get('hoehe', '+0Hz')}", "--text", z["text"], "--write-media", str(out)],
                           capture_output=True, text=True)
        if r.returncode == 0 and out.exists() and out.stat().st_size > 1000:
            print("ok", out.name); break
        print("nochmal", out.name, r.stderr[-200:]); time.sleep(3)
    else:
        fehler += 1
print("fehler:", fehler)
