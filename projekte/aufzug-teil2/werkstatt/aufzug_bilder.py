"""Bilder für „Der Aufzug um 23:11“ im Erzähl-Stil.
Aufruf: python3 aufzug_bilder.py <ausgabeordner> [--vorschau]
--vorschau zeichnet den Zettel-Text direkt ins Bild (im Video kommt er als Schild-Baustein).
Hände werden nie gezeichnet: Hausmeister hat die Hände in den Taschen, Lotte hinter dem Rücken.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bilder import svg, frau, gestalt, boden, deckenlampe, tuer, K, WAND, NACHT, NACHT2

OUT = sys.argv[1]
VORSCHAU = "--vorschau" in sys.argv
os.makedirs(OUT, exist_ok=True)


def hausmeister(x, y, s=1.0, id_="h", ausdruck="ernst"):
    """Älterer Mann mit grauem Bart, Schirmmütze, Arbeitsjacke. Hände in den Taschen."""
    haut, haut_d = "#e6c3a6", "#b49a98"
    jacke, jacke_d = "#3f5a6b", "#2c4250"
    bart = "#c9c6c2"
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += f'<path d="M-230,340 Q-250,250 -160,215 Q-80,190 0,190 Q80,190 160,215 Q250,250 230,340 L270,1150 L-270,1150Z" fill="{jacke}" stroke="{K}" stroke-width="3"/>'
    g += f'<path d="M0,190 Q80,190 160,215 Q250,250 230,340 L270,1150 L40,1150Z" fill="{jacke_d}" opacity="0.6"/>'
    # Kragen + Hemd
    g += f'<path d="M-70,190 L0,300 L70,190Z" fill="#d9d4c7" stroke="{K}" stroke-width="3"/>'
    g += f'<path d="M-90,180 L-20,300 L-120,260Z" fill="{jacke_d}" stroke="{K}" stroke-width="3"/><path d="M90,180 L20,300 L120,260Z" fill="{jacke_d}" stroke="{K}" stroke-width="3"/>'
    g += f'<line x1="0" y1="300" x2="0" y2="1150" stroke="{K}" stroke-width="3"/>'
    for by in (420, 560, 700):
        g += f'<circle cx="-22" cy="{by}" r="9" fill="#9aa6ad" stroke="{K}" stroke-width="2"/>'
    # Arme hängen, Hände in den Taschen (nur Ärmel sichtbar)
    g += f'<path d="M-225,330 Q-275,560 -250,760 L-170,770 Q-175,560 -150,420Z" fill="{jacke}" stroke="{K}" stroke-width="3"/>'
    g += f'<path d="M225,330 Q275,560 250,760 L170,770 Q175,560 150,420Z" fill="{jacke_d}" stroke="{K}" stroke-width="3"/>'
    g += f'<path d="M-250,760 L-150,760 L-140,800 L-240,800Z" fill="#22323d" stroke="{K}" stroke-width="3"/><path d="M250,760 L150,760 L140,800 L240,800Z" fill="#1d2a33" stroke="{K}" stroke-width="3"/>'
    # Hals, Kopf
    g += f'<rect x="-42" y="100" width="84" height="90" fill="{haut}" stroke="{K}" stroke-width="3"/>'
    kopf = "M-115,-40 Q-122,95 -40,145 Q0,165 40,145 Q122,95 115,-40 Q112,-160 0,-165 Q-112,-160 -115,-40Z"
    g += f'<clipPath id="kc{id_}"><path d="{kopf}"/></clipPath>'
    g += f'<path d="{kopf}" fill="{haut}" stroke="{K}" stroke-width="3"/>'
    g += f'<ellipse cx="-115" cy="0" rx="16" ry="28" fill="{haut}" stroke="{K}" stroke-width="3"/><ellipse cx="115" cy="0" rx="16" ry="28" fill="{haut_d}" stroke="{K}" stroke-width="3"/>'
    # Bart
    g += f'<path d="M-112,10 Q-110,170 0,190 Q110,170 112,10 Q90,70 40,80 Q0,60 -40,80 Q-90,70 -112,10Z" fill="{bart}" stroke="{K}" stroke-width="3"/>'
    if ausdruck == "freundlich":
        g += f'<path d="M-44,84 Q0,124 44,84 Q0,100 -44,84Z" fill="#5a2a2a" stroke="{K}" stroke-width="3"/>'
    else:
        g += f'<path d="M-36,96 L36,96" stroke="#5a2a2a" stroke-width="7" stroke-linecap="round"/>'
    # Augen (kleiner, müde) + Brille
    for ex in (-45, 45):
        g += f'<ellipse cx="{ex}" cy="-10" rx="22" ry="17" fill="#f5f3ee" stroke="{K}" stroke-width="3"/>'
        g += f'<circle cx="{ex+4}" cy="-8" r="10" fill="#6b5a45"/><circle cx="{ex+4}" cy="-8" r="5" fill="#141522"/><circle cx="{ex+7}" cy="-12" r="3" fill="#fff"/>'
        g += f'<path d="M{ex-24},-14 Q{ex},-26 {ex+24},-14" fill="{haut}" stroke="{K}" stroke-width="3"/>'
        g += f'<rect x="{ex-36}" y="-38" width="72" height="56" rx="16" fill="#ffffff" fill-opacity="0.12" stroke="#3a3a44" stroke-width="5"/>'
        if ausdruck == "freundlich":
            g += f'<path d="M{ex-30},-60 Q{ex},-74 {ex+30},-60" fill="none" stroke="{bart}" stroke-width="12" stroke-linecap="round"/>'
        else:
            inn = 14 if ex < 0 else -14
            g += f'<path d="M{ex-30},{-62 + (0 if ex < 0 else 12)} L{ex+30},{-62 + (12 if ex < 0 else 0)}" stroke="{bart}" stroke-width="12" stroke-linecap="round"/>'
    g += f'<line x1="-9" y1="-12" x2="9" y2="-12" stroke="#3a3a44" stroke-width="5"/>'
    g += f'<path d="M2,5 Q-14,45 8,50" fill="none" stroke="#a7857f" stroke-width="4" stroke-linecap="round"/>'
    g += f'<path d="M-95,-75 Q-80,-60 -95,-45 M95,-75 Q80,-60 95,-45" stroke="#a7857f" stroke-width="3" fill="none" opacity="0.6"/>'
    g += f'<rect x="0" y="-200" width="200" height="420" fill="#3d3a66" opacity="0.3" clip-path="url(#kc{id_})"/>'
    # Mütze
    g += f'<path d="M-125,-70 Q-130,-200 0,-205 Q130,-200 125,-70Z" fill="#2c4250" stroke="{K}" stroke-width="3"/>'
    g += f'<path d="M-130,-72 Q0,-100 170,-62 Q150,-40 -130,-50Z" fill="#22323d" stroke="{K}" stroke-width="3"/>'
    g += '</g>'
    return g


def lotte(x, y, s=1.0, id_="l", ganz=True):
    """Mädchen (ca. 8) im weißen Nachthemd, barfuß, Hände hinter dem Rücken. Kopfmitte (x,y)."""
    haut = "#ecd3c4"
    haar, haar_d = "#2b2230", "#1b1620"
    g = f'<g transform="translate({x},{y}) scale({s})">'
    # Haare hinten (lang, glatt)
    g += f'<path d="M-130,-30 Q-140,-200 0,-205 Q140,-200 130,-30 L150,330 L-150,330Z" fill="{haar_d}" stroke="{K}" stroke-width="3"/>'
    # Nachthemd (Arme hinter dem Rücken: Schultern schmal, keine Hände)
    g += f'<path d="M-150,250 Q-150,180 -80,165 L80,165 Q150,180 150,250 L210,1000 L-210,1000Z" fill="#e8e6ee" stroke="{K}" stroke-width="3"/>'
    g += f'<path d="M0,165 L80,165 Q150,180 150,250 L210,1000 L30,1000Z" fill="#b9b8cf" opacity="0.55"/>'
    g += f'<path d="M-60,165 Q0,215 60,165" fill="none" stroke="#9b9ab3" stroke-width="5"/>'
    g += f'<path d="M-150,250 Q-170,420 -140,560 M150,250 Q170,420 140,560" fill="none" stroke="#9b9ab3" stroke-width="4"/>'
    if ganz:
        # nackte Füße (kleine Ovale, keine Zehen)
        g += f'<ellipse cx="-70" cy="1025" rx="48" ry="24" fill="{haut}" stroke="{K}" stroke-width="3"/><ellipse cx="70" cy="1025" rx="48" ry="24" fill="#cdb3ae" stroke="{K}" stroke-width="3"/>'
        g += f'<rect x="-92" y="985" width="44" height="40" fill="{haut}"/><rect x="48" y="985" width="44" height="40" fill="#cdb3ae"/>'
    g += f'<rect x="-34" y="100" width="68" height="70" fill="{haut}" stroke="{K}" stroke-width="3"/>'
    kopf = "M-105,-20 Q-108,95 -35,128 Q0,140 35,128 Q108,95 105,-20 Q102,-150 0,-155 Q-102,-150 -105,-20Z"
    g += f'<clipPath id="kc{id_}"><path d="{kopf}"/></clipPath>'
    g += f'<path d="{kopf}" fill="{haut}" stroke="{K}" stroke-width="3"/>'
    # große, starre Augen, Blick geradeaus
    for ex in (-42, 42):
        g += f'<ellipse cx="{ex}" cy="10" rx="28" ry="26" fill="#f5f3ee" stroke="{K}" stroke-width="3"/>'
        g += f'<circle cx="{ex}" cy="12" r="17" fill="#3d3550"/><circle cx="{ex}" cy="12" r="10" fill="#0d0d14"/><circle cx="{ex+6}" cy="5" r="4" fill="#fff"/>'
        g += f'<path d="M{ex-30},0 Q{ex},-22 {ex+30},0" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'
        g += f'<path d="M{ex-24},-42 L{ex+24},-42" stroke="{haar}" stroke-width="6" stroke-linecap="round"/>'
    g += f'<path d="M3,30 Q-8,58 7,60" fill="none" stroke="#a7857f" stroke-width="4" stroke-linecap="round"/>'
    g += f'<path d="M-18,92 L18,92" stroke="#7a3d45" stroke-width="5" stroke-linecap="round"/>'
    g += '<ellipse cx="-62" cy="62" rx="20" ry="10" fill="#e88f97" opacity="0.3"/>'
    g += f'<rect x="0" y="-200" width="200" height="400" fill="#3d3a66" opacity="0.35" clip-path="url(#kc{id_})"/>'
    # Pony gerade
    g += f'<path d="M-115,0 Q-125,-180 0,-182 Q125,-180 115,0 L105,-60 L-105,-60Z" fill="{haar}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>'
    g += '</g>'
    return g


def aufzug(x, y, w, h, offen=1.0, innen="", licht="#cfe3ef", etage="▲ 4"):
    """Aufzugtür (Edelstahl). offen 0..1. innen = SVG, das in der Kabine steht."""
    s = f'<rect x="{x-40}" y="{y-40}" width="{w+80}" height="{h+40}" fill="#59607a" stroke="{K}" stroke-width="3"/>'
    s += f'<clipPath id="kab{x}{y}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>'
    s += f'<g clip-path="url(#kab{x}{y})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{licht}"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="24" fill="#ffffff"/>'
    s += f'<polygon points="{x},{y+h} {x+w},{y+h} {x+w-60},{y+h-120} {x+60},{y+h-120}" fill="#9fb2bf"/>'
    s += f'<rect x="{x+60}" y="{y+40}" width="{w-120}" height="{h-160}" fill="#b7cbd8"/>'
    s += innen + '</g>'
    halb = w / 2 * (1 - offen)
    if halb > 0:
        s += f'<rect x="{x}" y="{y}" width="{halb}" height="{h}" fill="#a3a9b8" stroke="{K}" stroke-width="3"/>'
        s += f'<rect x="{x+w-halb}" y="{y}" width="{halb}" height="{h}" fill="#8e94a4" stroke="{K}" stroke-width="3"/>'
    s += f'<rect x="{x+w/2-90}" y="{y-120}" width="180" height="60" rx="8" fill="#101119" stroke="{K}" stroke-width="3"/>'
    s += f'<text x="{x+w/2}" y="{y-75}" text-anchor="middle" font-family="Courier New, monospace" font-weight="700" font-size="44" fill="#ff5a4e">{etage}</text>'
    s += f'<rect x="{x+w+60}" y="{y+h*0.45}" width="40" height="90" rx="8" fill="#a3a9b8" stroke="{K}" stroke-width="3"/><circle cx="{x+w+80}" cy="{y+h*0.45+45}" r="11" fill="#ffd27a"/>'
    return s


def uhr(x, y, zeit="23:11"):
    return (f'<rect x="{x}" y="{y}" width="230" height="96" rx="12" fill="#0d0e16" stroke="{K}" stroke-width="3"/>'
            f'<text x="{x+115}" y="{y+68}" text-anchor="middle" font-family="Courier New, monospace" font-weight="700" font-size="60" fill="#ff4d5e">{zeit}</text>')


def flur_hinten():
    b = f'<rect width="1080" height="1920" fill="{WAND}"/>'
    b += '<rect width="1080" height="1920" fill="url(#lampe)" opacity="0.6"/>'
    return b


def a01_aufzug_leer():
    b = flur_hinten()
    b += boden(1560)
    b += aufzug(290, 620, 500, 940, offen=1.0)
    b += '<polygon points="290,1560 790,1560 960,1920 120,1920" fill="#cfe3ef" opacity="0.18"/>'
    b += uhr(425, 300)
    return svg(b)


def a02_frau_aufzug():
    b = flur_hinten()
    b += aufzug(560, 520, 460, 900, offen=1.0)
    b += boden(1420)
    b += frau(420, 860, 1.15, blick=(16, 0), mund="-", id_="a2")
    return svg(b)


def a03_hausmeister():
    b = '<rect width="1080" height="1920" fill="#2f3148"/>'
    for y in (260, 330):
        b += f'<rect x="0" y="{y}" width="1080" height="34" fill="#4a4d63" stroke="{K}" stroke-width="3"/>'
    b += '<rect x="700" y="520" width="300" height="420" fill="#596079" stroke="#1b1d2b" stroke-width="3"/>'
    for i in range(4):
        b += f'<rect x="{730+i*68}" y="580" width="40" height="70" fill="#2c2f40"/><rect x="{738+i*68}" y="595" width="24" height="26" fill="#d9d4c7"/>'
    b += '<path d="M540,0 L540,300" stroke="#1b1d2b" stroke-width="6"/><circle cx="540" cy="330" r="34" fill="#ffe7a8"/><circle cx="540" cy="330" r="120" fill="#ffe7a8" opacity="0.15"/>'
    b += '<rect width="1080" height="1920" fill="url(#lampe)" opacity="0.5"/>'
    b += hausmeister(500, 900, 1.25)
    return svg(b)


def a04_lotte_flur():
    b = f'<rect width="1080" height="1920" fill="{NACHT2}"/>'
    # Fluchtpunkt-Flur
    b += '<polygon points="0,0 1080,0 700,700 380,700" fill="#2a2f4c"/><polygon points="0,1920 1080,1920 700,1250 380,1250" fill="#24203a"/>'
    b += '<polygon points="0,0 380,700 380,1250 0,1920" fill="#30365a"/><polygon points="1080,0 700,700 700,1250 1080,1920" fill="#2b3152"/>'
    b += '<rect x="380" y="700" width="320" height="550" fill="#12131f"/>'
    for (x1, x2, y1, y2) in ((70, 250, 260, 1700), (830, 1010, 260, 1700)):
        pass
    b += '<polygon points="90,250 250,520 250,1400 90,1680" fill="#4b3a2e" stroke="#1b1d2b" stroke-width="3"/>'
    b += '<polygon points="990,250 830,520 830,1400 990,1680" fill="#4b3a2e" stroke="#1b1d2b" stroke-width="3"/>'
    b += '<ellipse cx="540" cy="520" rx="60" ry="14" fill="#e6f0ff"/><polygon points="500,520 580,520 820,1500 260,1500" fill="#dfe8ff" opacity="0.12"/>'
    b += lotte(540, 860, 0.62)
    b += '<ellipse cx="540" cy="1520" rx="170" ry="26" fill="#000" opacity="0.35"/>'
    return svg(b)


def a05_lotte_nah():
    b = f'<rect width="1080" height="1920" fill="{NACHT}"/>'
    b += '<rect x="0" y="0" width="1080" height="1920" fill="url(#lampe)" opacity="0.35"/>'
    b += '<rect x="80" y="200" width="300" height="1100" fill="#4b3a2e" opacity="0.8"/>'
    b += lotte(540, 760, 1.7, ganz=False, id_="l2")
    return svg(b)


def a06_frau_gestalt():
    b = flur_hinten()
    b += aufzug(80, 380, 520, 980, offen=0.0)
    b += '<rect width="1080" height="1920" fill="#0b0c18" opacity="0.35"/>'
    b += gestalt(760, 560, 1.05, augen=True)
    b += frau(460, 860, 1.6, blick=(-14, 2), mund="o", traene=True, id_="a6")
    return svg(b)


def a07_treppe():
    b = '<rect width="1080" height="1920" fill="#1f2338"/>'
    for i in range(14):
        y = 300 + i * 115
        x = 120 + i * 40
        b += f'<rect x="{x}" y="{y}" width="{1080-x}" height="115" fill="{["#3a4163", "#333a5a"][i % 2]}" stroke="#1b1d2b" stroke-width="3"/>'
    b += '<path d="M60,200 L560,1920" stroke="#7a5a3e" stroke-width="22"/>'
    for i in range(14):
        b += f'<line x1="{80+i*36}" y1="{270+i*124}" x2="{80+i*36}" y2="{470+i*124}" stroke="#7a5a3e" stroke-width="8"/>'
    b += '<rect x="760" y="120" width="230" height="90" rx="10" fill="#2fbf71"/><text x="875" y="182" text-anchor="middle" font-family="Arial" font-weight="900" font-size="46" fill="#eafff2">EXIT</text>'
    b += '<rect x="700" y="80" width="360" height="200" fill="#2fbf71" opacity="0.12" filter="url(#sehrweich)"/>'
    # langer Schatten an der Wand
    b += '<g opacity="0.55">' + gestalt(880, 700, 0.9, augen=False) + '</g>'
    return svg(b)


def a08_zettel_eg():
    b = flur_hinten()
    b += boden(1560, "#262236")
    b += aufzug(290, 620, 500, 940, offen=0.0, etage="E")
    if VORSCHAU:
        b += ('<g transform="rotate(-3 540 1000)"><rect x="350" y="860" width="380" height="290" fill="#f4f1e8" stroke="#1b1d2b" stroke-width="4"/>'
              '<rect x="485" y="844" width="110" height="34" fill="#e8dcaa" opacity="0.9"/>'
              '<text text-anchor="middle" font-family="Montserrat, Arial Black, Arial" font-weight="900" font-size="54" fill="#1a1a22"><tspan x="540" y="945">NICHT</tspan><tspan x="540" y="1005">EINSTEIGEN.</tspan></text>'
              '<text x="540" y="1095" text-anchor="middle" font-family="Montserrat, Arial Black, Arial" font-weight="900" font-size="48" fill="#D7263D">ER FÄHRT MIT.</text></g>')
    b += '<rect x="290" y="1120" width="500" height="6" fill="#000" opacity="0.0"/>'
    return svg(b)


def a09_aufzug_gestalt():
    b = flur_hinten()
    b += '<rect width="1080" height="1920" fill="#0b0c18" opacity="0.3"/>'
    b += boden(1560, "#201c30")
    b += aufzug(290, 620, 500, 940, etage="E", offen=1.0, innen=gestalt(540, 900, 0.62, augen=True), licht="#bcd2e6")
    b += '<polygon points="290,1560 790,1560 960,1920 120,1920" fill="#cfe3ef" opacity="0.2"/>'
    b += uhr(425, 300)
    return svg(b)


def keller_wand(b=""):
    b += '<rect width="1080" height="1920" fill="#34374d"/>'
    for i in range(0, 1920, 120):
        b += f'<line x1="0" y1="{i}" x2="1080" y2="{i}" stroke="#2b2d40" stroke-width="4"/>'
    for y in (180, 240):
        b += f'<rect x="0" y="{y}" width="1080" height="30" fill="#5a5e75" stroke="{K}" stroke-width="3"/>'
    return b


def k1_kellerflur():
    """Sie geht morgens durch den Keller zum Hausmeister (Kamera fährt seitlich mit)."""
    b = keller_wand()
    b += '<rect width="1080" height="1920" fill="url(#lampe)" opacity="0.5"/>'
    b += boden(1500, "#2a2a38")
    b += tuer(640, 520, 360, 980, farbe="#6b6f80")
    b += '<rect x="660" y="430" width="320" height="64" rx="6" fill="#e9e4d4" stroke="#1b1d2b" stroke-width="3"/><text x="820" y="476" text-anchor="middle" font-family="Montserrat, Arial" font-weight="900" font-size="36" fill="#1b1d2b">HAUSMEISTER</text>'
    b += '<rect x="640" y="1100" width="360" height="400" fill="#ffd98a" opacity="0.0"/>'
    b += deckenlampe(820, 330, 1200, 700)
    b += frau(330, 860, 1.2, blick=(18, 0), mund="-", id_="k1", ausdruck="neutral")
    return svg(b)


def k2_hallo():
    """Werkstatt des Hausmeisters: sie kommt rein und grüßt freundlich."""
    b = keller_wand()
    b += '<path d="M540,0 L540,250" stroke="#1b1d2b" stroke-width="6"/><circle cx="540" cy="280" r="30" fill="#ffe7a8"/><circle cx="540" cy="280" r="160" fill="#ffe7a8" opacity="0.15"/>'
    b += '<rect width="1080" height="1920" fill="url(#lampe)" opacity="0.6"/>'
    # Werkzeugwand
    b += '<rect x="560" y="420" width="480" height="380" fill="#6b5a45" stroke="#1b1d2b" stroke-width="3"/>'
    for i, (x, h) in enumerate(((600, 160), (680, 220), (760, 140), (840, 200), (930, 170))):
        b += f'<rect x="{x}" y="460" width="34" height="{h}" rx="8" fill="{["#9aa6ad", "#c0544a", "#d7b46a", "#9aa6ad", "#4b6a7a"][i]}" stroke="#1b1d2b" stroke-width="3"/>'
    b += hausmeister(780, 980, 0.95, id_="h2", ausdruck="freundlich")
    b += frau(290, 1000, 0.95, blick=(18, 0), mund="laecheln", id_="k2", ausdruck="freundlich")
    b += '<rect x="0" y="1560" width="1080" height="360" fill="#5b4636" stroke="#1b1d2b" stroke-width="3"/>'
    return svg(b)


def k3_erzaehlt():
    """Sie erzählt dem Hausmeister vom Aufzug (besorgt)."""
    b = keller_wand()
    b += '<path d="M540,0 L540,250" stroke="#1b1d2b" stroke-width="6"/><circle cx="540" cy="280" r="30" fill="#ffe7a8"/><circle cx="540" cy="280" r="160" fill="#ffe7a8" opacity="0.15"/>'
    b += '<rect width="1080" height="1920" fill="url(#lampe)" opacity="0.6"/>'
    b += '<rect x="560" y="420" width="480" height="380" fill="#6b5a45" stroke="#1b1d2b" stroke-width="3"/>'
    b += hausmeister(860, 980, 0.85, id_="h3", ausdruck="ernst")
    b += frau(400, 860, 1.35, blick=(20, 2), mund="o", id_="k3", ausdruck="besorgt")
    return svg(b)


def k4_hausmeister_freundlich():
    b = '<rect width="1080" height="1920" fill="#2f3148"/>'
    for y in (260, 330):
        b += f'<rect x="0" y="{y}" width="1080" height="34" fill="#4a4d63" stroke="{K}" stroke-width="3"/>'
    b += '<path d="M540,0 L540,300" stroke="#1b1d2b" stroke-width="6"/><circle cx="540" cy="330" r="34" fill="#ffe7a8"/><circle cx="540" cy="330" r="120" fill="#ffe7a8" opacity="0.15"/>'
    b += '<rect width="1080" height="1920" fill="url(#lampe)" opacity="0.5"/>'
    b += hausmeister(500, 900, 1.25, id_="h4", ausdruck="freundlich")
    return svg(b)


def k5_frau_gaensehaut():
    b = keller_wand()
    b += '<rect width="1080" height="1920" fill="#0b0c18" opacity="0.3"/>'
    b += frau(540, 800, 1.75, blick=(0, 4), mund="o", id_="k5", ausdruck="angst")
    return svg(b)


def k6_frau_angst_flur():
    b = flur_hinten()
    b += '<rect width="1080" height="1920" fill="#0b0c18" opacity="0.35"/>'
    b += frau(540, 800, 1.75, blick=(-16, 2), mund="o", id_="k6", ausdruck="angst")
    return svg(b)


def k7_aufzug_eg_leer():
    b = flur_hinten()
    b += boden(1560, "#262236")
    b += aufzug(290, 620, 500, 940, offen=1.0, etage="E")
    b += '<polygon points="290,1560 790,1560 960,1920 120,1920" fill="#cfe3ef" opacity="0.18"/>'
    b += uhr(425, 300)
    return svg(b)


def k8_frau_gestalt_eg():
    b = flur_hinten()
    b += aufzug(80, 380, 520, 980, offen=1.0, etage="E")
    b += '<rect width="1080" height="1920" fill="#0b0c18" opacity="0.4"/>'
    b += gestalt(700, 500, 1.15, augen=True)
    b += frau(470, 860, 1.65, blick=(-18, 4), mund="schrei", traene=True, id_="k8", ausdruck="angst")
    return svg(b)


def k9_frau_aufzug_besorgt():
    b = flur_hinten()
    b += aufzug(560, 520, 460, 900, offen=1.0)
    b += boden(1420)
    b += frau(420, 860, 1.15, blick=(18, 0), mund="-", id_="k9", ausdruck="besorgt")
    return svg(b)


SZENEN = {
    "01_aufzug_leer": a01_aufzug_leer,
    "02_frau_aufzug": a02_frau_aufzug,
    "03_hausmeister": a03_hausmeister,
    "04_lotte_flur": a04_lotte_flur,
    "05_lotte_nah": a05_lotte_nah,
    "06_frau_gestalt": a06_frau_gestalt,
    "07_treppe": a07_treppe,
    "08_zettel_eg": a08_zettel_eg,
    "09_aufzug_gestalt": a09_aufzug_gestalt,
    "10_kellerflur": k1_kellerflur,
    "11_hallo": k2_hallo,
    "12_hausmeister_freundlich": k4_hausmeister_freundlich,
    "13_erzaehlt": k3_erzaehlt,
    "14_gaensehaut": k5_frau_gaensehaut,
    "15_angst_flur": k6_frau_angst_flur,
    "16_aufzug_eg_leer": k7_aufzug_eg_leer,
    "17_frau_gestalt_eg": k8_frau_gestalt_eg,
}
for n, f in SZENEN.items():
    with open(os.path.join(OUT, n + ".svg"), "w") as fh:
        fh.write(f())
print("ok", len(SZENEN))
