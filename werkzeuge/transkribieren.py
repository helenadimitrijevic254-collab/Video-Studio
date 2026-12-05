"""Transkribiert alle block-*.wav unter einem Ordner mit Wortzeiten (faster-whisper, lokal auf dem Runner).
Aufruf: transkribieren.py ordner  ->  neben jeder WAV eine .woerter.json [[start, ende, wort], ...]"""
import json, pathlib, sys, wave
import numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")
for wav in sorted(pathlib.Path(sys.argv[1]).rglob("block-*.wav")):
    with wave.open(str(wav)) as w:
        rate = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    t = np.arange(0, len(x) / rate, 1 / 16000)
    x16 = np.interp(t, np.arange(len(x)) / rate, x).astype(np.float32)
    segs, _ = m.transcribe(x16, language="de", word_timestamps=True, vad_filter=False, beam_size=5)
    woerter = [[round(w.start, 3), round(w.end, 3), w.word.strip()] for s in segs for w in s.words]
    wav.with_suffix(".woerter.json").write_text(json.dumps(woerter, ensure_ascii=False))
    print(wav, " ".join(w[2] for w in woerter), flush=True)
