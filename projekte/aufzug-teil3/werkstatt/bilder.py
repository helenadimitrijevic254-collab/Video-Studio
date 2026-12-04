"""Szenenbilder im Erzähl-Stil: flache 2D-Vektorgrafik, gedämpfte Nacht-Blautöne,
warmes Lampenlicht, Gesichter mit halbseitigem Schatten.
Aufruf: python3 bilder.py <ausgabeordner>   (danach render.js für JPGs)
Hände: werden nie gezeichnet (verschränkte Arme, Ärmel, Taschen) -> nie mehr als fünf Finger.
"""
import os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
K = "#1b1d2b"   # feine Kontur
NACHT = "#262b45"
NACHT2 = "#1d2138"
WAND = "#3a4163"
WARM = "#f4d58d"


def svg(body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="1080" height="1920">
<defs>
 <radialGradient id="vig" cx="50%" cy="45%" r="78%"><stop offset="60%" stop-color="#000" stop-opacity="0"/><stop offset="100%" stop-color="#070812" stop-opacity="0.8"/></radialGradient>
 <radialGradient id="lampe" cx="50%" cy="0%" r="90%"><stop offset="0%" stop-color="#ffe2a3" stop-opacity="0.45"/><stop offset="100%" stop-color="#ffe2a3" stop-opacity="0"/></radialGradient>
 <linearGradient id="kegel" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#ffe7b0" stop-opacity="0.35"/><stop offset="100%" stop-color="#ffe7b0" stop-opacity="0"/></linearGradient>
 <linearGradient id="fensterlicht" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#f7dc98"/><stop offset="100%" stop-color="#e9b866"/></linearGradient>
 <linearGradient id="nachtsicht" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#8d9a92"/><stop offset="100%" stop-color="#4c5852"/></linearGradient>
 <radialGradient id="schein" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#cfd8ff" stop-opacity="0.35"/><stop offset="100%" stop-color="#cfd8ff" stop-opacity="0"/></radialGradient>
 <filter id="weich"><feGaussianBlur stdDeviation="6"/></filter>
 <filter id="sehrweich"><feGaussianBlur stdDeviation="30"/></filter>
</defs>
{body}
<rect width="1080" height="1920" fill="url(#vig)"/>
</svg>'''


# ---------- Figur ----------
def frau(x, y, s=1.0, blick=(0, 0), mund="o", traene=False, schatten_rechts=True, pulli="#c99a3a", id_="f", ausdruck="besorgt"):
    """ausdruck: neutral, freundlich, besorgt, angst. mund: -, o, laecheln, schrei."""
    """Junge Frau, Kopfmitte bei (x,y). Arme verschränkt, Hände unter den Ärmeln versteckt."""
    haut, haut_d = "#efd2c0", "#b9a3ad"
    haar, haar_d = "#6b3a2a", "#4a271d"
    p_d = "#8f6a26"
    bx, by = blick
    g = f'<g transform="translate({x},{y}) scale({s})">'
    # Pferdeschwanz hinten
    g += f'<path d="M70,-70 Q190,-40 170,160 Q160,260 120,330 Q150,200 110,40Z" fill="{haar_d}" stroke="{K}" stroke-width="3"/>'
    # Körper
    g += f'<path d="M-210,330 Q-230,260 -150,215 Q-80,185 0,185 Q80,185 150,215 Q230,260 210,330 L250,1100 L-250,1100Z" fill="{pulli}" stroke="{K}" stroke-width="3"/>'
    g += f'<path d="M0,185 Q80,185 150,215 Q230,260 210,330 L250,1100 L40,1100Z" fill="{p_d}" opacity="0.55"/>'
    # Rollkragen
    g += f'<path d="M-62,150 L-70,215 Q0,245 70,215 L62,150Z" fill="{pulli}" stroke="{K}" stroke-width="3"/>'
    g += f'<path d="M-66,190 Q0,215 66,190" fill="none" stroke="{p_d}" stroke-width="4"/>'
    # verschränkte Arme (Ärmel überdecken die Hände)
    g += f'<path d="M-215,330 Q-260,520 -170,600 L170,560 Q120,520 60,520 L-120,520 Q-150,450 -160,360Z" fill="{pulli}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>'
    g += f'<path d="M215,330 Q260,520 175,610 L-150,640 Q-180,600 -130,560 L120,520 Q150,450 160,360Z" fill="{pulli}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>'
    g += f'<path d="M215,330 Q260,520 175,610 L60,620 L120,520 Q150,450 160,360Z" fill="{p_d}" opacity="0.5"/>'
    g += f'<path d="M-150,640 Q-185,600 -130,560" fill="none" stroke="{p_d}" stroke-width="10" stroke-linecap="round"/>'
    g += f'<path d="M175,610 Q215,575 170,560" fill="none" stroke="{p_d}" stroke-width="10" stroke-linecap="round"/>'
    # Hals
    g += f'<rect x="-40" y="100" width="80" height="70" fill="{haut}" stroke="{K}" stroke-width="3"/>'
    # Kopf
    kopf = "M-118,-30 Q-122,95 -40,140 Q0,160 40,140 Q122,95 118,-30 Q115,-165 0,-170 Q-115,-165 -118,-30Z"
    g += f'<clipPath id="kc{id_}"><path d="{kopf}"/></clipPath>'
    g += f'<path d="{kopf}" fill="{haut}" stroke="{K}" stroke-width="3"/>'
    # Ohren
    g += f'<ellipse cx="-118" cy="10" rx="16" ry="26" fill="{haut}" stroke="{K}" stroke-width="3"/><ellipse cx="118" cy="10" rx="16" ry="26" fill="{haut_d}" stroke="{K}" stroke-width="3"/>'
    # Wangen
    g += '<ellipse cx="-70" cy="62" rx="28" ry="14" fill="#e88f97" opacity="0.45"/><ellipse cx="70" cy="62" rx="28" ry="14" fill="#e88f97" opacity="0.35"/>'
    # Augen
    for ex, sx in ((-48, -1), (48, 1)):
        ry = 31 if ausdruck == "angst" else 25
        iris, pup = (11, 5) if ausdruck == "angst" else (15, 8)
        g += f'<ellipse cx="{ex}" cy="5" rx="30" ry="{ry}" fill="#f5f3ee" stroke="{K}" stroke-width="3"/>'
        g += f'<circle cx="{ex+bx}" cy="{5+by}" r="{iris}" fill="#5e7a99"/><circle cx="{ex+bx}" cy="{5+by}" r="{pup}" fill="#141522"/>'
        g += f'<circle cx="{ex+bx+4}" cy="{by+1}" r="3.5" fill="#fff"/>'
        if ausdruck != "angst":
            g += f'<path d="M{ex-32},-2 Q{ex},-28 {ex+32},-2" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'
        else:
            g += f'<path d="M{ex-30},-12 Q{ex},-34 {ex+30},-12" fill="none" stroke="{K}" stroke-width="4" stroke-linecap="round"/>'
        g += f'<path d="M{ex-26},34 Q{ex},44 {ex+26},34" fill="none" stroke="#8d6f7a" stroke-width="3" opacity="0.6"/>'
        # Brauen je nach Ausdruck
        if ausdruck in ("neutral", "freundlich"):
            hoch = -66 if ausdruck == "freundlich" else -56
            g += f'<path d="M{ex-30},{hoch+8} Q{ex},{hoch-6} {ex+30},{hoch+8}" fill="none" stroke="{haar_d}" stroke-width="7" stroke-linecap="round"/>'
        elif ausdruck == "angst":
            if sx < 0:
                g += f'<path d="M{ex-32},-52 Q{ex-2},-70 {ex+26},-82" fill="none" stroke="{haar_d}" stroke-width="7" stroke-linecap="round"/>'
            else:
                g += f'<path d="M{ex-26},-82 Q{ex+2},-70 {ex+32},-52" fill="none" stroke="{haar_d}" stroke-width="7" stroke-linecap="round"/>'
        elif sx < 0:
            g += f'<path d="M{ex-30},-46 Q{ex},-58 {ex+28},-64" fill="none" stroke="{haar_d}" stroke-width="7" stroke-linecap="round"/>'
        else:
            g += f'<path d="M{ex-28},-64 Q{ex},-58 {ex+30},-46" fill="none" stroke="{haar_d}" stroke-width="7" stroke-linecap="round"/>'
    # Nase
    g += f'<path d="M4,20 Q-10,60 8,64" fill="none" stroke="#a7857f" stroke-width="4" stroke-linecap="round"/>'
    # Mund
    if mund == "o":
        g += f'<ellipse cx="0" cy="100" rx="14" ry="17" fill="#5a2a33" stroke="{K}" stroke-width="3"/><ellipse cx="0" cy="108" rx="8" ry="5" fill="#c86a73"/>'
    elif mund == "schrei":
        g += f'<path d="M-26,92 Q0,80 26,92 Q24,134 0,138 Q-24,134 -26,92Z" fill="#4a1f28" stroke="{K}" stroke-width="3"/><ellipse cx="0" cy="124" rx="12" ry="7" fill="#c86a73"/>'
    elif mund == "laecheln":
        g += f'<path d="M-30,96 Q0,124 30,96 Q0,110 -30,96Z" fill="#6a2a33" stroke="#7a3d45" stroke-width="4" stroke-linejoin="round"/>'
    else:
        g += f'<path d="M-24,102 Q0,94 24,102" fill="none" stroke="#7a3d45" stroke-width="5" stroke-linecap="round"/>'
    if ausdruck == "angst":
        g += f'<path d="M-140,-110 Q-122,-72 -126,-55 A20,20 0 1 1 -160,-64 Q-157,-82 -140,-110Z" fill="#9fd0ff" stroke="{K}" stroke-width="3"/>'
    if traene:
        g += '<path d="M-60,32 Q-66,70 -60,90" fill="none" stroke="#bfe0ff" stroke-width="7" stroke-linecap="round" opacity="0.9"/>'
    # Schatten auf einer Gesichtshälfte (typisch für den Stil)
    if schatten_rechts:
        g += f'<rect x="0" y="-200" width="200" height="400" fill="#3d3a66" opacity="0.32" clip-path="url(#kc{id_})"/>'
    # Haare vorne / Pony
    g += f'<path d="M-130,10 Q-150,-190 0,-192 Q150,-190 130,10 Q120,-80 70,-110 Q20,-70 -40,-115 Q-100,-80 -130,10Z" fill="{haar}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>'
    g += f'<path d="M0,-192 Q150,-190 130,10 Q120,-80 70,-110 Q40,-85 0,-100Z" fill="{haar_d}" opacity="0.6"/>'
    g += f'<path d="M-90,-150 Q-30,-180 30,-165" fill="none" stroke="#9a5a43" stroke-width="6" stroke-linecap="round" opacity="0.7"/>'
    g += '</g>'
    return g


def gestalt(x, y, s=1.0, augen=True):
    """Schwarze Schattengestalt, Kopfmitte bei (x,y). Keine Hände (Arme hängen in Ärmeln)."""
    c = "#0b0c14"
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += f'<path d="M-110,-20 Q-115,-170 0,-175 Q115,-170 110,-20 Q108,90 50,130 L60,170 Q200,200 230,300 L270,1150 L-270,1150 L-230,300 Q-200,200 -60,170 L-50,130 Q-108,90 -110,-20Z" fill="{c}"/>'
    g += f'<path d="M-230,300 L-280,900 Q-260,930 -230,900 L-190,420Z" fill="{c}"/><path d="M230,300 L280,900 Q260,930 230,900 L190,420Z" fill="{c}"/>'
    if augen:
        g += '<g filter="url(#weich)"><ellipse cx="-40" cy="-10" rx="16" ry="9" fill="#e9eefc"/><ellipse cx="40" cy="-10" rx="16" ry="9" fill="#e9eefc"/></g>'
        g += '<ellipse cx="-40" cy="-10" rx="9" ry="5" fill="#ffffff"/><ellipse cx="40" cy="-10" rx="9" ry="5" fill="#ffffff"/>'
    g += '</g>'
    return g


# ---------- Bausteine Umgebung ----------
def tuer(x, y, w, h, farbe="#5b4636", offen=0.0, innen="#07070c"):
    s = f'<rect x="{x-24}" y="{y-24}" width="{w+48}" height="{h+24}" fill="#2b2f48" stroke="{K}" stroke-width="3"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{innen}"/>'
    if offen < 1:
        bw = w * (1 - offen)
        s += f'<rect x="{x}" y="{y}" width="{bw}" height="{h}" fill="{farbe}" stroke="{K}" stroke-width="3"/>'
        s += f'<rect x="{x+bw*0.14}" y="{y+h*0.08}" width="{bw*0.72}" height="{h*0.36}" fill="none" stroke="#3d2f24" stroke-width="5" opacity="0.7"/>'
        s += f'<rect x="{x+bw*0.14}" y="{y+h*0.52}" width="{bw*0.72}" height="{h*0.38}" fill="none" stroke="#3d2f24" stroke-width="5" opacity="0.7"/>'
        s += f'<circle cx="{x+bw*0.86}" cy="{y+h*0.5}" r="13" fill="#d7b46a" stroke="{K}" stroke-width="3"/>'
        s += f'<circle cx="{x+bw/2}" cy="{y+h*0.3}" r="9" fill="#141522" stroke="#8b8b99" stroke-width="3"/>'
    return s


def boden(y, farbe="#2a2238"):
    s = f'<rect x="0" y="{y}" width="1080" height="{1920-y}" fill="{farbe}"/>'
    for i in range(0, 1080, 135):
        s += f'<line x1="{i}" y1="{y}" x2="{i-120}" y2="1920" stroke="#00000033" stroke-width="3"/>'
    return s


def deckenlampe(x, y, laenge=1200, breite=900):
    s = f'<polygon points="{x-40},{y} {x+40},{y} {x+breite/2},{y+laenge} {x-breite/2},{y+laenge}" fill="url(#kegel)"/>'
    s += f'<rect x="{x-6}" y="0" width="12" height="{y-30}" fill="{K}"/>'
    s += f'<path d="M{x-60},{y} L{x-30},{y-40} L{x+30},{y-40} L{x+60},{y}Z" fill="#d9c27e" stroke="{K}" stroke-width="3"/>'
    s += f'<ellipse cx="{x}" cy="{y+4}" rx="40" ry="10" fill="#fff3cf"/>'
    return s


def zettel_flach(x, y, w, h, rot=0):
    """leerer Zettel mit Klebeband (Text kommt im Video als Schild-Baustein darüber)."""
    return (f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#f2eee4" stroke="{K}" stroke-width="3"/>'
            f'<rect x="{x+w/2-40}" y="{y-16}" width="80" height="30" fill="#e8dcaa" opacity="0.85"/></g>')


# ---------- Szenen ----------
def s01_tuer_zettel():
    b = f'<rect width="1080" height="1920" fill="{WAND}"/>'
    b += '<rect x="0" y="0" width="1080" height="1920" fill="url(#lampe)"/>'
    b += f'<rect x="0" y="1500" width="1080" height="12" fill="#2b2f48"/>'
    b += boden(1512)
    b += tuer(300, 430, 480, 1080)
    # Zettel kommt im Video als Schild-Baustein (src/zeilen.json, Feld "schild")
    b += deckenlampe(540, 230, 1300, 1000)
    b += '<rect x="820" y="760" width="120" height="70" rx="8" fill="#2b2f48" stroke="#1b1d2b" stroke-width="3"/><text x="880" y="806" text-anchor="middle" font-family="Arial" font-weight="700" font-size="34" fill="#c9c9d6">14</text>'
    return svg(b)


def s02_frau_flur():
    b = f'<rect width="1080" height="1920" fill="{WAND}"/><rect width="1080" height="1920" fill="url(#lampe)"/>'
    b += tuer(-200, 300, 480, 1300, offen=0.0)
    b += f'<rect x="760" y="900" width="260" height="22" fill="#5b4636" stroke="{K}" stroke-width="3"/>'
    b += f'<rect x="820" y="790" width="70" height="112" rx="12" fill="#14151f" stroke="#555" stroke-width="4"/><circle cx="855" cy="812" r="10" fill="#2d3550" stroke="#777" stroke-width="2"/><circle cx="878" cy="810" r="4" fill="#ff3b4e"/>'
    b += frau(560, 820, 1.25, blick=(14, -2), mund="-", id_="a")
    return svg(b)


def s03_fenster_nacht():
    b = f'<rect width="1080" height="1920" fill="{NACHT2}"/>'
    for (fx, fy) in [(60, 120), (420, 120), (780, 120), (60, 1500), (780, 1500), (420, 1500)]:
        b += f'<rect x="{fx}" y="{fy}" width="240" height="300" fill="#141729" stroke="#30365a" stroke-width="10"/>'
    # großes erleuchtetes Fenster
    b += f'<rect x="130" y="520" width="820" height="900" fill="#2b3150"/>'
    b += f'<rect x="160" y="550" width="760" height="840" fill="url(#fensterlicht)"/>'
    for i in range(160, 920, 46):
        b += f'<rect x="{i}" y="550" width="16" height="840" fill="#e2b56a" opacity="0.5"/>'
    b += f'<rect x="620" y="610" width="150" height="110" fill="#c69a5a" stroke="#8a6438" stroke-width="6"/>'
    b += f'<path d="M230,600 L330,600 L310,680 L250,680Z" fill="#fff1c8" stroke="#a88648" stroke-width="3"/><rect x="276" y="680" width="8" height="560" fill="#8a6438"/>'
    b += '<clipPath id="fenster"><rect x="160" y="550" width="760" height="840"/></clipPath>'
    b += '<g clip-path="url(#fenster)">' + frau(740, 1060, 0.95, blick=(-14, 4), mund="-", id_="b", schatten_rechts=False) + '</g>'
    b += f'<rect x="160" y="1300" width="760" height="90" fill="#8a6438" opacity="0.0"/>'
    b += f'<rect x="130" y="1385" width="820" height="40" fill="#4a5175" stroke="{K}" stroke-width="3"/>'
    b += f'<rect x="530" y="520" width="20" height="900" fill="#2b3150"/>'
    b += f'<rect x="130" y="520" width="820" height="900" fill="#ffffff" opacity="0.06"/>'
    return svg(b)


def s04_handy_kamera():
    b = f'<rect width="1080" height="1920" fill="#1c1f33"/>'
    for i in range(0, 1920, 90):
        b += f'<path d="M0,{i} Q540,{i+40} 1080,{i}" fill="none" stroke="#262a44" stroke-width="20"/>'
    b += '<rect x="170" y="260" width="740" height="1400" rx="80" fill="#0e0f18" stroke="#3a3d55" stroke-width="8"/>'
    b += '<g><clipPath id="scr"><rect x="205" y="300" width="670" height="1320" rx="50"/></clipPath><g clip-path="url(#scr)">'
    b += '<rect x="205" y="300" width="670" height="1320" fill="url(#nachtsicht)"/>'
    b += '<polygon points="205,300 875,300 760,560 320,560" fill="#6f7c74"/><polygon points="320,1260 760,1260 875,1620 205,1620" fill="#3d4741"/>'
    b += '<polygon points="205,300 320,560 320,1260 205,1620" fill="#55625b"/><polygon points="875,300 760,560 760,1260 875,1620" fill="#4f5b54"/>'
    b += '<rect x="320" y="560" width="440" height="700" fill="#6a776f"/>'
    b += '<rect x="440" y="700" width="200" height="560" fill="#2d3430"/><rect x="440" y="700" width="120" height="560" fill="#59655e" stroke="#2d3430" stroke-width="3"/>'
    b += gestalt(600, 830, 0.42, augen=True)
    b += '<rect x="205" y="300" width="670" height="1320" fill="#000" opacity="0.08"/>'
    for i in range(300, 1620, 8):
        b += f'<rect x="205" y="{i}" width="670" height="2" fill="#000" opacity="0.08"/>'
    b += '<text x="245" y="390" font-family="Courier New, monospace" font-size="40" font-weight="700" fill="#e8f0ea">03:00:17</text>'
    b += '<circle cx="815" cy="376" r="13" fill="#ff3b4e"/><text x="775" y="390" text-anchor="end" font-family="Courier New, monospace" font-size="36" font-weight="700" fill="#e8f0ea">REC</text>'
    b += '<text x="245" y="1580" font-family="Courier New, monospace" font-size="30" fill="#d8e2db">FLUR · CAM 1</text>'
    b += '</g></g>'
    b += '<rect x="470" y="282" width="140" height="22" rx="11" fill="#0e0f18"/>'
    b += '<rect x="170" y="260" width="740" height="1400" rx="80" fill="url(#schein)" opacity="0.6"/>'
    return svg(b)


def s05_gestalt():
    b = f'<rect width="1080" height="1920" fill="#14162a"/>'
    b += '<rect x="290" y="420" width="500" height="1120" fill="#6f7bb0"/>'
    b += '<rect x="290" y="420" width="500" height="1120" fill="url(#schein)"/>'
    b += '<polygon points="290,1540 790,1540 1000,1920 80,1920" fill="#5560915a"/>'
    b += '<rect x="266" y="396" width="548" height="1144" fill="none" stroke="#262b45" stroke-width="40"/>'
    b += '<polygon points="790,420 960,350 960,1610 790,1540" fill="#4a3b31" stroke="#1b1d2b" stroke-width="3"/>'
    b += boden(1540, "#191a2c")
    b += '<polygon points="290,1540 790,1540 1000,1920 80,1920" fill="#7d89c2" opacity="0.18"/>'
    b += gestalt(540, 760, 1.1)
    return svg(b)


def s06_tuer_innen():
    b = f'<rect width="1080" height="1920" fill="#232741"/>'
    b += '<rect x="0" y="0" width="1080" height="1920" fill="url(#lampe)" opacity="0.5"/>'
    b += boden(1530, "#1e1a2b")
    b += tuer(300, 450, 480, 1080, farbe="#4b3a2e")
    b += '<rect x="700" y="1000" width="60" height="14" fill="#9a9aa8"/><rect x="730" y="980" width="24" height="54" rx="6" fill="#b0b0bd" stroke="#1b1d2b" stroke-width="3"/>'
    # Zettel kommt im Video als Schild-Baustein (src/zeilen.json, Feld "schild")
    b += f'<rect x="40" y="980" width="170" height="40" fill="#3a2f44" stroke="{K}" stroke-width="3"/>'
    for i, c in enumerate(["#7a4b52", "#4b6a7a", "#7a6a4b"]):
        b += f'<rect x="{60+i*42}" y="{1022}" width="30" height="120" rx="6" fill="{c}" stroke="{K}" stroke-width="3"/>'
    b += '<polygon points="300,1530 780,1530 860,1920 220,1920" fill="#000" opacity="0.25"/>'
    return svg(b)


def s07_frau_nah():
    b = f'<rect width="1080" height="1920" fill="{NACHT}"/>'
    for i in range(40, 1080, 120):
        b += f'<rect x="{i}" y="0" width="60" height="1920" fill="#2a3050"/>'
    b += '<rect x="0" y="0" width="1080" height="1920" fill="url(#lampe)" opacity="0.35"/>'
    b += gestalt(930, 640, 1.0, augen=False)
    b += frau(500, 820, 1.75, blick=(10, 6), mund="o", traene=True, id_="c")
    return svg(b)


SZENEN = {
    "01_tuer_zettel": s01_tuer_zettel,
    "02_frau_flur": s02_frau_flur,
    "03_fenster_nacht": s03_fenster_nacht,
    "04_handy_kamera": s04_handy_kamera,
    "05_gestalt": s05_gestalt,
    "06_tuer_innen": s06_tuer_innen,
    "07_frau_nah": s07_frau_nah,
}
if __name__ == "__main__":
  os.makedirs(OUT, exist_ok=True)
  for n, f in SZENEN.items():
    with open(os.path.join(OUT, n + ".svg"), "w") as fh:
        fh.write(f())
  print("ok", len(SZENEN))
