"""Vertont Zeilen mit Gemini-TTS (Gratis-Kontingent): pro Geschichte und Rolle EINE Anfrage, dann an den Pausen schneiden.
Aufruf: gemini_zeilen.py liste.json zielordner
Liste: [{"datei": "babyphone/01", "rolle": "erz", "text": "..."}]. Ergebnis: <datei>.wav, bei Schnittproblemen block-*.wav."""
import json, pathlib, sys, collections
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import pipeline as p

STIMME = {
    "doku": ("Sulafat", "eine junge Frau erzählt Geschichte für ein kurzes Video, sehr spannend und mit Gefühl, dramatisch, mit Betonung, natürlich und flüssig wie ein Mensch, normales Tempo, kleine Pausen zwischen den Sätzen"),
    "ff": ("Orus", "ein Mann mit tiefer Stimme, empört und wütend, laut und aufgebracht, aber deutlich"),
    "wilhelm": ("Charon", "ein Kaiser mit tiefer, kräftiger Männerstimme, stolz, laut und entschlossen"),
    "serbien": ("Iapetus", "ein älterer Mann mit tiefer Stimme, ernst, ruhig und bestimmt"),
    "clara": ("Gacrux", "eine ältere Frau hält eine leidenschaftliche Rede, kräftig, entschlossen und mitreißend"),
    "heldin": ("Kore", "eine junge Frau ruft mutig und begeistert auf einer Demonstration, laut, voller Energie"),
    "chamberlain": ("Algenib", "ein älterer britischer Politiker, erleichtert und feierlich, ruhig und tief"),
    "funker": ("Puck", "ein junger Funker liest eine dringende Warnung vor, angespannt und schnell"),
    "fleet": ("Orus", "ein Matrose schreit panisch und laut eine Warnung, voller Angst"),
    "sophie": ("Kore", "eine Frau, liebevoll, ruhig und entschlossen, sanft"),
    "erz": ("Sulafat", "eine junge Frau erzählt eine Gruselgeschichte, warm, natürlich und flüssig wie ein Mensch, normales Tempo, leise Spannung, kleine Pausen zwischen den Sätzen"),
    "erz_angst": ("Sulafat", "eine junge Frau erzählt mit hörbarer Angst in der Stimme, leise, etwas zitternd und atemlos, aber flüssig und natürlich, normales Tempo"),
    "alt_ernst": ("Gacrux", "eine alte Frau erzählt ernst, leise und geheimnisvoll, mit langsamen, warnenden Worten"),
    "maed": ("Leda", "ein Teenager-Mädchen erzählt leise und ängstlich, natürlich und flüssig, normales Tempo"),
    "kind": ("Leda", "ein kleines Kind flüstert langsam und unheimlich, ganz leise"),
    "alt": ("Gacrux", "eine alte Frau, langsam, ruhig und geheimnisvoll"),
    "lena": ("Zephyr", "eine junge Frau, locker und beruhigend, natürlich"),
    "felix": ("Puck", "ein Junge flüstert langsam und unheimlich"),
    "fmama": ("Achernar", "eine Mutter, zu süß und zu ruhig, unheimlich freundlich, langsam"),
    "mama": ("Kore", "eine Mutter am Telefon, besorgt und eindringlich, leise"),
    "fahrer": ("Algenib", "ein Mann mit tiefer, rauer Stimme, ruhig, langsam und unheimlich"),
    "polizei": ("Orus", "ein Polizist, tiefe ruhige Männerstimme, sachlich"),
    "schrank": ("Algenib", "ein Mann flüstert tief, langsam und unheimlich"),
    "zukunft": ("Sulafat", "dieselbe junge Frau schreit panisch und atemlos, voller Angst"),
    "tuer": ("Sulafat", "dieselbe junge Frau, aber unnatürlich ruhig und langsam, leicht unheimlich"),
}

liste = json.load(open(sys.argv[1], encoding="utf-8"))
ziel = pathlib.Path(sys.argv[2])
gruppen = collections.OrderedDict()
for z in liste:
    gruppen.setdefault((z["datei"].split("/")[0], z["rolle"]), []).append(z)
fehler = 0
for (geschichte, rolle), zeilen in gruppen.items():
    stimme, art = STIMME[rolle]
    texte = [z["text"] for z in zeilen]
    (ziel / geschichte).mkdir(parents=True, exist_ok=True)
    try:
        pcm, rate = p.tts(texte, stimme, rolle, art)
    except Exception as e:
        print(f"FEHLER {geschichte}/{rolle}: {str(e)[:300]}", flush=True); fehler += 1; continue
    p.wav_schreiben(ziel / geschichte / f"block-{rolle}.wav", pcm, rate)
    try:
        stuecke = p.aufteilen(pcm, rate, texte)
        for z, (a, e) in zip(zeilen, stuecke):
            p.wav_schreiben(ziel / (z["datei"] + ".wav"), pcm[a * 2:e * 2], rate)
        print(f"ok {geschichte}/{rolle}: {len(texte)} Zeilen", flush=True)
    except Exception as e:
        print(f"SCHNITT {geschichte}/{rolle}: {e} (Block gespeichert)", flush=True)
print("fehler:", fehler)
