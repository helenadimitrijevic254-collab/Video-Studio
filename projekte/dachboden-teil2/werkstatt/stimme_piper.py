"""Spricht jede Zeile aus zeilen.json mit Piper und schreibt timing.json (Wortstarts)."""
import json, sys, wave, re
import numpy as np
from piper_tts.voice import PiperVoice
from piper_tts.config import SynthesisConfig
proj, model = sys.argv[1], sys.argv[2]
v_erz = PiperVoice.load(model, include_alignments=True)
v_oma = PiperVoice.load(sys.argv[3], include_alignments=True) if len(sys.argv) > 3 else v_erz
Z = json.load(open(f"{proj}/src/zeilen.json"))
timing = {}
for z in Z:
    if z.get("umfrage"):
        text = z["text"]
    text = re.sub(r"\[[^\]]*\]", " ", z.get("sprechtext") or z["text"]).replace("*", "")
    sprech = re.sub(r"[„“…]", "", text).strip()
    v = v_oma if z.get("sprecher") == "oma" else v_erz
    ls = float(__import__("os").environ.get("LS", "0.82")) * (z.get("stimmTempo") or 1.0)
    if z.get("gefuehl") == "angst": ls *= 0.95
    cfg = SynthesisConfig(length_scale=ls, noise_scale=0.8 if z.get("gefuehl") == "angst" else 0.667, noise_w_scale=float(__import__("os").environ.get("NW", "0.8")))
    sr = None; audio = []; starts = []; pos = 0; neues_wort = True
    for i, c in enumerate(v.synthesize(sprech, cfg, include_alignments=True)):
        sr = c.sample_rate
        if i > 0:
            sil = np.zeros(int(sr * 0.06), dtype=np.float32); audio.append(sil); pos += len(sil); neues_wort = True
        for a in c.phoneme_alignments or []:
            if a.phoneme == " ":
                neues_wort = True
            elif a.phoneme not in ("^", "$", "_") and not re.match(r"^[.,:;!?…]$", a.phoneme):
                if neues_wort:
                    starts.append(round(pos / sr, 3)); neues_wort = False
            pos += int(a.num_samples)
        audio.append(c.audio_float_array)
    x = np.concatenate(audio)
    with wave.open(f"{proj}/public/audio/zeilen/{z['datei']}", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
    dauer = round(len(x) / sr, 3)
    n = len(re.sub(r"\[[^\]]*\]", " ", z.get("sprechtext") or z["text"]).replace("*", "").split())
    print(z["datei"], dauer, len(starts), n, sprech)
    if len(starts) == n:
        timing[z["datei"]] = {"dauer": dauer, "woerter": starts}
json.dump(timing, open(f"{proj}/public/audio/zeilen/timing.json", "w"), indent=1)
