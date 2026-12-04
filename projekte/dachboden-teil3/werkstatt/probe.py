import sys, wave, numpy as np
from piper_tts.voice import PiperVoice
from piper_tts.config import SynthesisConfig
model, ls, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
v = PiperVoice.load(model)
saetze = ["Meine Oma hat mir verboten, den Dachboden zu öffnen.", "Gestern hat sie angerufen.", "Sie ist seit drei Jahren tot.",
          "Als Kind war ich jeden Sommer bei ihr, und jedes Mal hat sie dasselbe gesagt:", "Egal, was du hörst. Geh nie auf den Dachboden.",
          "Gestern Nacht klingelt mein Handy. Auf dem Display steht: Oma."]
pausen = [0.35, 0.3, 0.5, 0.3, 0.5, 0]
cfg = SynthesisConfig(length_scale=ls, noise_scale=0.667, noise_w_scale=float(__import__("os").environ.get("NW","0.8")))
parts = []
for s, p in zip(saetze, pausen):
    for i, c in enumerate(v.synthesize(s, cfg)):
        sr = c.sample_rate
        a = c.audio_float_array
        nz = np.where(np.abs(a) > 0.01)[0]
        a = a[max(0, nz[0] - int(0.02 * sr)): nz[-1] + int(0.04 * sr)]  # Rand-Stille kürzen
        if i: parts.append(np.zeros(int(0.22 * sr), np.float32))
        parts.append(a)
    parts.append(np.zeros(int(p * sr), np.float32))
x = np.concatenate(parts)
w = wave.open(out, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
