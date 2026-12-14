# Baut das Lernvideo: Timeline aus den Sprach-Beats, animierte HTML-Szenen, Frames per Playwright, Ton per ffmpeg.
import json, os, subprocess, sys, wave, math
import numpy as np
from drehbuch import SZENEN

FPS = 25
W, H, SCALE = 1280, 720, 1.5
VORLAUF, PAUSE, NACHLAUF = 0.9, 0.45, 1.0
SR = 24000
OUT = "out"
TEILE = {"A": ("Teil A · Gründung", "#f6c453"), "B": ("Teil B · Recht", "#5ec8c0"), "C": ("Teil C · Rechtsformen", "#9db4ff"), "": ("TF 12.9", "#9db4ff")}

ids = json.load(open(f"{OUT}/audio/ids.json"))

def dauer(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))

# ---------------------------------------------------------------- Timeline
plan, i, t_global = [], 0, 0.0
for n, s in enumerate(SZENEN):
    cur, beats, subs = VORLAUF, [], []
    for say, show in s["beats"]:
        h = ids[i]; i += 1
        d = dauer(f"{OUT}/audio/{h}.mp3")
        beats.append(dict(t=cur, d=d, show=show, id=h))
        for sz in json.load(open(f"{OUT}/audio/{h}.json")):
            subs.append(dict(a=cur + sz["start"], e=cur + sz["start"] + sz["dauer"], text=sz["text"]))
        cur += d + PAUSE
    länge = cur - PAUSE + NACHLAUF
    plan.append(dict(n=n, s=s, beats=beats, subs=subs, len=länge, start=t_global))
    t_global += länge
print(f"Gesamtlänge: {t_global/60:.1f} min, {len(plan)} Szenen")

# ---------------------------------------------------------------- HTML
CSS = open("szene.css").read()
JS = open("szene.js").read()

def szene_html(p):
    s = p["s"]; teil, farbe = TEILE[s["teil"]]
    main, merke = [], []
    for k, b in enumerate(p["beats"]):
        if not b["show"]: continue
        frag = b["show"].replace("<div class=\"", f"<div data-t=\"{b['t']:.3f}\" data-k=\"{k}\" class=\"anim ", 1)
        (merke if 'class="merke' in b["show"] or "anim merke" in frag else main).append(frag)
    lay = s["layout"]
    inner = "".join(main)
    if lay == "tbl":
        cols = s.get("cols", 2)
        head = '<div class="tr th">' + "".join(f"<div>{c}</div>" for c in s["head"]) + "</div>"
        inner = f'<div class="tbl cols{cols}">{head}{inner}</div>'
    else:
        inner = f'<div class="{lay}">{inner}</div>'
    titel = f'<h2 class="titel">{s["titel"]}</h2>' if s["titel"] else ""
    codes = f'<div class="codes">{s["codes"]}</div>' if s["codes"] else ""
    dots = "".join(f'<i class="{"on" if q["n"]==p["n"] else ("done" if q["n"]<p["n"] else "")}"></i>' for q in plan)
    beatk = [dict(t=b["t"], e=b["t"] + b["d"]) for b in p["beats"]]
    daten = json.dumps(dict(subs=p["subs"], beats=beatk, len=p["len"]), ensure_ascii=False)
    return f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><style>:root{{--akz:{farbe}}}{CSS}</style></head><body>
<div id="stage" class="lay-{lay.split()[0]}">
<div class="top"><span class="badge">{teil}</span><div class="dots">{dots}</div>{codes}</div>
{titel}<div class="inhalt">{inner}</div><div class="merkslot">{"".join(merke)}</div>
<div id="sub"></div></div>
<script>const D={daten};{JS}</script></body></html>'''

os.makedirs(f"{OUT}/szenen", exist_ok=True)
for p in plan:
    open(f"{OUT}/szenen/s{p['n']:02d}.html", "w").write(szene_html(p))

# ---------------------------------------------------------------- Ton
def pcm(h):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", f"{OUT}/audio/{h}.mp3", "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"])
    return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768

N = int(math.ceil(t_global * SR)) + SR
stimme = np.zeros(N, np.float32)
for p in plan:
    for b in p["beats"]:
        a = pcm(b["id"]); o = int((p["start"] + b["t"]) * SR)
        stimme[o:o + len(a)] += a

# ruhiger Klangteppich: weiche Akkorde mit langsamem Ein- und Ausblenden
t = np.arange(N) / SR
akkorde = [[130.81, 196.00, 246.94, 329.63], [110.00, 164.81, 261.63, 329.63], [87.31, 174.61, 220.00, 329.63], [98.00, 146.83, 246.94, 293.66]]
teppich = np.zeros(N, np.float32); L = 9.0
for k in range(int(t_global / L) + 2):
    a0 = int(k * L * SR); a1 = min(N, int((k * L + L + 3) * SR))
    if a0 >= N: break
    tt = t[a0:a1] - k * L
    env = np.clip(tt / 3, 0, 1) * np.clip((L + 3 - tt) / 3, 0, 1)
    for f in akkorde[k % 4]:
        teppich[a0:a1] += (np.sin(2 * np.pi * f * tt) + 0.25 * np.sin(4 * np.pi * f * tt)) * env * (1 + 0.15 * np.sin(2 * np.pi * 0.2 * tt))
teppich *= 0.012
mix = stimme * 0.95 + teppich
fade = int(2 * SR); mix[-fade:] *= np.linspace(1, 0, fade)
mix = np.clip(mix, -1, 1)
with wave.open(f"{OUT}/ton.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())

json.dump([dict(n=p["n"], len=p["len"], start=p["start"], titel=p["s"]["titel"] or p["s"]["teil"],
                fenster=[[0, 1.3]] + [[b["t"], b["t"] + 0.9] for b in p["beats"]] + [[p["len"] - 0.6, p["len"]]],
                subs=[[x["a"], x["e"]] for x in p["subs"]]) for p in plan], open(f"{OUT}/plan.json", "w"))
print("Szenen und Ton fertig")
