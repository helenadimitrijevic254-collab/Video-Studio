"""Bilder für Teil 2 und 3 von „Der Aufzug um 23:11“. Aufruf: python3 teil23_bilder.py <ordner>"""
import os, sys
sys.argv = [sys.argv[0], sys.argv[1]] + ["--nix"]
OUT = sys.argv[1]
import aufzug_bilder as A  # schreibt beim Import die Teil-1-Bilder mit, das stört nicht
from bilder import svg, frau, gestalt, boden, deckenlampe, tuer, K, WAND, NACHT, NACHT2
os.makedirs(OUT, exist_ok=True)


def t2_haus_nacht():
    b = f'<rect width="1080" height="1920" fill="{NACHT2}"/>'
    b += '<circle cx="860" cy="220" r="70" fill="#e9e6d4" opacity="0.85"/>'
    b += '<rect x="170" y="380" width="740" height="1540" fill="#262b45" stroke="#1b1d2b" stroke-width="4"/>'
    for r in range(6):
        for c in range(4):
            x, y = 220 + c * 170, 450 + r * 230
            lit = (r, c) in ((1, 1),)
            b += f'<rect x="{x}" y="{y}" width="110" height="150" fill="{"#f4d58d" if lit else "#141729"}" stroke="#30365a" stroke-width="6"/>'
    # Aufzugschacht-Fenster mit kaltem Licht
    b += '<rect x="500" y="420" width="80" height="1400" fill="#30365a"/>'
    b += '<rect x="512" y="680" width="56" height="70" fill="#cfe3ef"/><rect x="480" y="640" width="120" height="150" fill="#cfe3ef" opacity="0.15" filter="url(#sehrweich)"/>'
    b += '<rect x="0" y="1780" width="1080" height="140" fill="#14162a"/>'
    for x in (90, 990):
        b += f'<rect x="{x-6}" y="1380" width="12" height="400" fill="#2b2f48"/><circle cx="{x}" cy="1380" r="24" fill="#ffe2a3"/><circle cx="{x}" cy="1380" r="110" fill="#ffe2a3" opacity="0.12"/>'
    return svg(b)


def t2_zeitung():
    b = '<rect width="1080" height="1920" fill="#3a3444"/>'
    b += '<rect width="1080" height="1920" fill="url(#lampe)" opacity="0.6"/>'
    b += '<g transform="rotate(-4 540 900)"><rect x="150" y="420" width="780" height="980" fill="#e8e1cf" stroke="#1b1d2b" stroke-width="4"/>'
    b += '<text x="540" y="520" text-anchor="middle" font-family="Georgia, serif" font-weight="700" font-size="44" fill="#2a2a2a">STADTANZEIGER</text>'
    b += '<line x1="190" y1="545" x2="890" y2="545" stroke="#2a2a2a" stroke-width="4"/>'
    b += '<text x="540" y="625" text-anchor="middle" font-family="Georgia, serif" font-weight="900" font-size="54" fill="#1a1a1a">Mann stirbt im</text>'
    b += '<text x="540" y="690" text-anchor="middle" font-family="Georgia, serif" font-weight="900" font-size="54" fill="#1a1a1a">steckengebliebenen Aufzug</text>'
    b += '<rect x="230" y="730" width="300" height="380" fill="#8c877c" stroke="#2a2a2a" stroke-width="3"/>'
    b += '<g opacity="0.85">' + gestalt(380, 860, 0.38, augen=False).replace("#0b0c14", "#4a4740") + '</g>'
    for i in range(12):
        b += f'<rect x="560" y="{740+i*30}" width="{330 - (i % 3) * 30}" height="12" fill="#9a9384"/>'
    for i in range(7):
        b += f'<rect x="230" y="{1140+i*30}" width="{660 - (i % 2) * 80}" height="12" fill="#9a9384"/>'
    b += '<text x="380" y="1135" text-anchor="middle" font-family="Georgia, serif" font-style="italic" font-size="26" fill="#2a2a2a">H. Albers, 4. Stock</text>'
    b += '</g>'
    return svg(b)


def t2_hausmeister_dunkel():
    b = '<rect width="1080" height="1920" fill="#22243a"/>'
    for y in (260, 330):
        b += f'<rect x="0" y="{y}" width="1080" height="34" fill="#3a3d53" stroke="{K}" stroke-width="3"/>'
    b += '<path d="M540,0 L540,300" stroke="#1b1d2b" stroke-width="6"/><circle cx="540" cy="330" r="30" fill="#ffe7a8" opacity="0.7"/>'
    b += '<rect width="1080" height="1920" fill="url(#lampe)" opacity="0.3"/>'
    b += A.hausmeister(540, 860, 1.4, id_="h5", ausdruck="ernst")
    b += '<rect width="1080" height="1920" fill="#0b0c18" opacity="0.25"/>'
    return svg(b)


def t2_tuer_vierter():
    b = f'<rect width="1080" height="1920" fill="{WAND}"/><rect width="1080" height="1920" fill="url(#lampe)" opacity="0.8"/>'
    b += boden(1512)
    b += tuer(300, 430, 480, 1080, farbe="#5b4636")
    b += deckenlampe(540, 230, 1300, 1000)
    b += '<rect x="820" y="760" width="140" height="70" rx="8" fill="#2b2f48" stroke="#1b1d2b" stroke-width="3"/><text x="890" y="806" text-anchor="middle" font-family="Arial" font-weight="700" font-size="32" fill="#c9c9d6">4. OG</text>'
    return svg(b)


def t2_tuer_spalt():
    b = f'<rect width="1080" height="1920" fill="{WAND}"/><rect width="1080" height="1920" fill="url(#lampe)" opacity="0.5"/>'
    b += boden(1512)
    b += tuer(300, 430, 480, 1080, farbe="#5b4636", offen=0.22)
    # Augen im Spalt
    b += '<g filter="url(#weich)"><ellipse cx="702" cy="760" rx="12" ry="7" fill="#e9eefc"/><ellipse cx="748" cy="760" rx="12" ry="7" fill="#e9eefc"/></g>'
    b += '<ellipse cx="702" cy="760" rx="6" ry="4" fill="#fff"/><ellipse cx="748" cy="760" rx="6" ry="4" fill="#fff"/>'
    b += '<rect width="1080" height="1920" fill="#0b0c18" opacity="0.3"/>'
    return svg(b)


def t3_aufzug_2310():
    b = A.flur_hinten()
    b += boden(1560, "#262236")
    b += A.aufzug(290, 620, 500, 940, offen=0.0, etage="E")
    b += A.uhr(425, 300, "23:10")
    b += A.frau(540, 1180, 0.0001) if False else ""
    return svg(b)


def kabine(licht="#bcd2e6", waerme=0.0):
    b = f'<rect width="1080" height="1920" fill="{licht}"/>'
    b += '<polygon points="0,0 1080,0 900,260 180,260" fill="#ffffff" opacity="0.7"/>'
    b += '<polygon points="0,0 180,260 180,1600 0,1920" fill="#9fb2bf"/><polygon points="1080,0 900,260 900,1600 1080,1920" fill="#93a6b4"/>'
    b += '<rect x="180" y="260" width="720" height="1340" fill="#b7cbd8"/>'
    b += '<polygon points="0,1920 180,1600 900,1600 1080,1920" fill="#7d8f9c"/>'
    b += '<rect x="230" y="900" width="620" height="16" fill="#8a9aa6"/>'
    if waerme:
        b += f'<rect width="1080" height="1920" fill="#ffcf7a" opacity="{waerme}"/>'
    return b


def t3_in_kabine():
    b = kabine()
    b += '<rect x="940" y="700" width="90" height="300" rx="10" fill="#a3a9b8" stroke="#1b1d2b" stroke-width="3"/>'
    b += gestalt(700, 520, 1.1, augen=True)
    b += frau(450, 820, 1.55, blick=(10, 4), mund="o", id_="t3a", ausdruck="angst", traene=True)
    b += '<rect width="1080" height="1920" fill="#0b0c18" opacity="0.15"/>'
    return svg(b)


def t3_knopf():
    b = '<rect width="1080" height="1920" fill="#a3a9b8"/>'
    b += '<rect x="290" y="260" width="500" height="1400" rx="30" fill="#8e94a4" stroke="#1b1d2b" stroke-width="4"/>'
    for i, t in enumerate(["5", "4", "3", "2", "1", "E"]):
        y = 400 + i * 200
        an = t == "4"
        b += f'<circle cx="540" cy="{y}" r="70" fill="{"#ffd27a" if an else "#c7ccd6"}" stroke="#1b1d2b" stroke-width="4"/>'
        if an:
            b += f'<circle cx="540" cy="{y}" r="140" fill="#ffd27a" opacity="0.25" filter="url(#sehrweich)"/>'
        b += f'<text x="540" y="{y+24}" text-anchor="middle" font-family="Arial" font-weight="900" font-size="68" fill="#1b1d2b">{t}</text>'
    return svg(b)


def t3_kabine_warm():
    b = kabine(licht="#e9d3a8", waerme=0.18)
    b += '<g opacity="0.35">' + gestalt(700, 520, 1.1, augen=False) + '</g>'
    b += frau(450, 820, 1.55, blick=(-6, 0), mund="o", id_="t3b", ausdruck="besorgt")
    return svg(b)


def t3_aufzug_leer_warm():
    b = A.flur_hinten()
    b += '<rect width="1080" height="1920" fill="#ffcf7a" opacity="0.08"/>'
    b += boden(1560)
    b += A.aufzug(290, 620, 500, 940, offen=1.0, licht="#f3dca8")
    b += '<rect x="290" y="620" width="500" height="940" fill="#ffc870" opacity="0.35"/>'
    b += '<polygon points="290,1560 790,1560 960,1920 120,1920" fill="#ffe2a3" opacity="0.25"/>'
    return svg(b)


def t3_ende():
    b = '<rect width="1080" height="1920" fill="#0d0e18"/>'
    b += '<text x="540" y="930" text-anchor="middle" font-family="Montserrat, Arial Black, Arial" font-weight="900" font-size="150" fill="#f4f1e8" letter-spacing="12">ENDE</text>'
    b += '<text x="540" y="1010" text-anchor="middle" font-family="Montserrat, Arial" font-weight="700" font-size="40" fill="#8CCBFF">Der Aufzug um 23:11</text>'
    return svg(b)


SZ = {k: v for k, v in globals().items() if k.startswith(("t2_", "t3_")) and callable(v)}
for n, f in SZ.items():
    open(os.path.join(OUT, n + ".svg"), "w").write(f())
print("ok", len(SZ))
