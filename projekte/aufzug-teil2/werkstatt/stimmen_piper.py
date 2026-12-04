"""Erzeugt alle Sprachzeilen mit Piper (sherpa-onnx), eine Stimme pro Figur,
und misst die Wortzeiten (für Untertitel genau zur Stimme).

Voraussetzungen: pip install "sherpa-onnx<2" numpy, Modelle (vits-piper-de_DE-...) im Ordner MODELLE.
Aufruf: python3 werkstatt/stimmen_piper.py <modell-ordner>
"""
import glob, json, os, re, subprocess, sys, wave
import numpy as np
import sherpa_onnx

ORDNER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELLE = sys.argv[1]
ZIEL = os.path.join(ORDNER, "public", "audio", "zeilen")
os.makedirs(ZIEL, exist_ok=True)

# Figur -> (Piper-Modell, Sprechtempo, Tonhöhe)
STIMMEN = {
    "erzaehlerin": ("de_DE-ramona-low", 0.65, 1.0),
    "hausmeister": ("de_DE-thorsten-medium", 0.68, 1.0),
    "lotte": ("de_DE-eva_k-x_low", 0.72, 1.0),
}
_cache = {}


def tts(modell, noise_w):
    k = (modell, noise_w)
    if k not in _cache:
        d = os.path.join(MODELLE, "vits-piper-" + modell)
        cfg = sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(
            vits=sherpa_onnx.OfflineTtsVitsModelConfig(model=glob.glob(d + "/*.onnx")[0], tokens=d + "/tokens.txt",
                                                      data_dir=d + "/espeak-ng-data", noise_scale=0.6, noise_scale_w=noise_w),
            num_threads=4))
        _cache[k] = sherpa_onnx.OfflineTts(cfg)
    return _cache[k]


def sprich(modell, speed, text, noise_w):
    a = tts(modell, noise_w).generate(text, sid=0, speed=speed)
    return np.array(a.samples, dtype=np.float32), a.sample_rate


def sprechende(x, sr):
    """Zeitpunkt, an dem das Sprechen endet (ohne Stille am Ende)."""
    hop = int(sr * 0.01)
    rms = np.array([np.sqrt((x[i:i + hop] ** 2).mean()) for i in range(0, len(x) - hop, hop)])
    laut = np.where(rms > 0.02 * rms.max())[0]
    return (laut[-1] + 1) * hop / sr if len(laut) else len(x) / sr


def stille_vorn(x, sr):
    hop = int(sr * 0.01)
    rms = np.array([np.sqrt((x[i:i + hop] ** 2).mean()) for i in range(0, len(x) - hop, hop)])
    laut = np.where(rms > 0.02 * rms.max())[0]
    return laut[0] * hop / sr if len(laut) else 0.0


def speichern(pfad, x, sr):
    x = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    w = wave.open(pfad, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(x.tobytes()); w.close()


zeilen = json.load(open(os.path.join(ORDNER, "src", "zeilen.json"), encoding="utf-8"))
SATZPAUSE = 0.38  # Sekunden Pause zwischen zwei Sätzen in einer Zeile
timing = {}
for z in zeilen:
    modell, speed, pitch = STIMMEN[z.get("stimme", "erzaehlerin")]
    text = (z.get("sprechtext") or z["text"]).replace("*", "").replace("„", "").replace("“", "")
    saetze = [t for t in re.split(r"(?<=[.!?…])\s+", text) if t.strip()]
    teile, starts, t0, sr = [], [], 0.0, 22050
    for satz in saetze:
        x, sr = sprich(modell, speed, satz, 0.4)
        a, e = stille_vorn(x, sr), sprechende(x, sr)
        x = x[max(0, int((a - 0.03) * sr)): int((e + 0.06) * sr)]
        laenge = len(x) / sr
        # Wortzeiten im Satz: Satzanfang bis Wort n einzeln erzeugen und messen, auf echte Länge skalieren
        w = satz.split()
        ref, _ = sprich(modell, speed, satz, 0.0)
        ra, re_ = stille_vorn(ref, sr), sprechende(ref, sr)
        st = [0.0]
        for n in range(1, len(w)):
            pfx, _ = sprich(modell, speed, " ".join(w[:n]), 0.0)
            st.append(max(st[-1], sprechende(pfx, sr) - ra))
        f = (laenge - 0.09) / max(0.1, re_ - ra)
        starts += [0.05 + t0 + v * f for v in st]
        teile.append(x)
        t0 += laenge
        if satz is not saetze[-1]:
            teile.append(np.zeros(int(SATZPAUSE * sr), dtype=np.float32))
            t0 += SATZPAUSE
    x = np.concatenate(teile)
    x = np.concatenate([np.zeros(int(0.05 * sr), dtype=np.float32), x])
    roh = os.path.join(ZIEL, "_roh.wav")
    pfad = os.path.join(ZIEL, z["datei"])
    speichern(roh, x, sr)
    filt = "loudnorm=I=-16:TP=-1.5"
    if pitch != 1.0:
        filt = f"rubberband=pitch={pitch}:formant=preserved," + filt
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", roh, "-af", filt, "-ar", "44100", pfad], check=True)
    os.remove(roh)
    dauer = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", pfad],
                                 capture_output=True, text=True).stdout)
    timing[z["datei"]] = {"dauer": round(dauer, 3), "woerter": [round(v, 3) for v in starts]}
    print(z["datei"], z.get("stimme"), f"{dauer:.2f}s", text)

json.dump(timing, open(os.path.join(ZIEL, "timing.json"), "w"), indent=1)
print("fertig")
