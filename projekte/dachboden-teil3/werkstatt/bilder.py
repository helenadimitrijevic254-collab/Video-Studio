"""Probebilder Dachboden-Oma: flacher Cartoon-Look, dunkle blau-violette Nacht."""
import os, sys

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
L = "#16131f"  # Kontur
SW = 8

def svg(body, extra_defs=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="1080" height="1920">
<defs>
 <radialGradient id="vig" cx="50%" cy="45%" r="75%"><stop offset="55%" stop-color="#000" stop-opacity="0"/><stop offset="100%" stop-color="#05030c" stop-opacity="0.85"/></radialGradient>
 <radialGradient id="lamp" cx="50%" cy="0%" r="80%"><stop offset="0%" stop-color="#ffe3a0" stop-opacity="0.55"/><stop offset="100%" stop-color="#ffe3a0" stop-opacity="0"/></radialGradient>
 <radialGradient id="screenglow" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#9fb4ff" stop-opacity="0.55"/><stop offset="100%" stop-color="#9fb4ff" stop-opacity="0"/></radialGradient>
 <radialGradient id="ghost" cx="50%" cy="40%" r="60%"><stop offset="0%" stop-color="#bcd0ff" stop-opacity="0.45"/><stop offset="100%" stop-color="#bcd0ff" stop-opacity="0"/></radialGradient>
 <filter id="blur"><feGaussianBlur stdDeviation="18"/></filter>
 <filter id="soft"><feGaussianBlur stdDeviation="4"/></filter>
 {extra_defs}
</defs>
{body}
<rect width="1080" height="1920" fill="url(#vig)"/>
</svg>'''

def eye(cx, cy, r, px=0, py=0, pr=None, lid=None):
    pr = pr or r * 0.22
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#f4f1ea" stroke="{L}" stroke-width="{SW}"/>'
    s += f'<circle cx="{cx+px}" cy="{cy+py}" r="{pr}" fill="{L}"/>'
    if lid:  # schwere Lider (Oma)
        s += f'<path d="M{cx-r-4},{cy-r*0.15} Q{cx},{cy-r*0.75} {cx+r+4},{cy-r*0.15} L{cx+r+4},{cy-r-8} L{cx-r-4},{cy-r-8}Z" fill="{lid}" stroke="{L}" stroke-width="{SW}"/>'
    return s

def oma(x, y, s=1.0, ghost=False, smile=False, mund="zu"):
    """Oma, Kopf-Mittelpunkt bei (x,y). Hände in den Ärmeln versteckt."""
    skin = "#cfc7d8" if ghost else "#e2c6b0"
    cardi = "#5a4f86" if ghost else "#6b4a7a"
    hair = "#d9dbe8" if ghost else "#c9c6cf"
    op = 'opacity="0.88"' if ghost else ""
    g = f'<g transform="translate({x},{y}) scale({s})" {op}>'
    # Körper / Strickjacke
    g += f'<path d="M-230,260 Q-250,520 -260,900 L260,900 Q250,520 230,260 Q160,190 0,190 Q-160,190 -230,260Z" fill="{cardi}" stroke="{L}" stroke-width="{SW}"/>'
    g += f'<path d="M-60,195 L0,320 L60,195" fill="#e9e1d4" stroke="{L}" stroke-width="{SW}" stroke-linejoin="round"/>'
    g += f'<line x1="0" y1="320" x2="0" y2="900" stroke="{L}" stroke-width="{SW-2}"/>'
    for by in (400, 520, 640, 760):
        g += f'<circle cx="28" cy="{by}" r="13" fill="#d8b46a" stroke="{L}" stroke-width="5"/>'
    # Arme vor dem Bauch verschränkt, Hände in den Ärmeln
    g += f'<path d="M-235,300 Q-260,520 -150,600 L150,600 Q260,520 235,300" fill="none" stroke="{L}" stroke-width="{SW}"/>'
    g += f'<path d="M-170,540 Q0,640 170,540 L175,620 Q0,700 -175,620Z" fill="{cardi}" stroke="{L}" stroke-width="{SW}" stroke-linejoin="round"/>'
    g += f'<path d="M-120,575 Q0,630 120,575" fill="none" stroke="{L}" stroke-width="4" opacity="0.5"/>'
    # Hals + Kopf
    g += f'<rect x="-45" y="120" width="90" height="90" fill="{skin}" stroke="{L}" stroke-width="{SW}"/>'
    g += f'<path d="M-150,-40 Q-160,150 0,175 Q160,150 150,-40 Q150,-200 0,-205 Q-150,-200 -150,-40Z" fill="{skin}" stroke="{L}" stroke-width="{SW}"/>'
    # Haar + Dutt
    g += f'<circle cx="0" cy="-235" r="62" fill="{hair}" stroke="{L}" stroke-width="{SW}"/>'
    g += f'<path d="M-160,-10 Q-175,-215 0,-218 Q175,-215 160,-10 Q130,-120 60,-150 Q0,-125 -60,-150 Q-130,-120 -160,-10Z" fill="{hair}" stroke="{L}" stroke-width="{SW}" stroke-linejoin="round"/>'
    # Ohren-Ohrringe
    g += f'<circle cx="-152" cy="40" r="11" fill="#d8b46a" stroke="{L}" stroke-width="4"/><circle cx="152" cy="40" r="11" fill="#d8b46a" stroke="{L}" stroke-width="4"/>'
    # Augen (groß, rund) + Brille
    lid = skin
    g += eye(-62, -20, 46, 4, 8, 12, lid=None if smile else lid)
    g += eye(62, -20, 46, -4, 8, 12, lid=None if smile else lid)
    g += f'<circle cx="-62" cy="-20" r="62" fill="none" stroke="{L}" stroke-width="6"/><circle cx="62" cy="-20" r="62" fill="none" stroke="{L}" stroke-width="6"/>'
    g += f'<line x1="0" y1="-22" x2="0" y2="-22" stroke="{L}"/><path d="M-1,-24 Q0,-34 1,-24" stroke="{L}" stroke-width="6" fill="none"/>'
    # Brauen
    if smile:
        g += f'<path d="M-110,-95 Q-62,-110 -20,-92" stroke="{L}" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M20,-92 Q62,-110 110,-95" stroke="{L}" stroke-width="9" fill="none" stroke-linecap="round"/>'
    else:
        g += f'<path d="M-112,-100 L-22,-80" stroke="{L}" stroke-width="10" stroke-linecap="round"/><path d="M22,-80 L112,-100" stroke="{L}" stroke-width="10" stroke-linecap="round"/>'
    # Nase
    g += f'<path d="M-8,40 Q-24,78 4,82" fill="none" stroke="{L}" stroke-width="6" stroke-linecap="round"/>'
    # Falten
    g += f'<path d="M-120,70 Q-105,95 -110,120" stroke="{L}" stroke-width="4" fill="none" opacity="0.5"/><path d="M120,70 Q105,95 110,120" stroke="{L}" stroke-width="4" fill="none" opacity="0.5"/>'
    # Mund
    if smile and mund == "offen":
        g += f'<path d="M-78,108 Q0,195 78,108 Q0,128 -78,108Z" fill="#1a0f16" stroke="{L}" stroke-width="7"/>'
        g += f'<path d="M-60,116 L-55,130 M-35,122 L-32,137 M-10,125 L-10,141 M15,125 L14,141 M40,121 L37,136 M62,115 L57,129" stroke="#e8e4da" stroke-width="5"/>'
    elif smile:
        g += f'<path d="M-75,112 Q0,160 75,112" fill="#2a1a24" stroke="{L}" stroke-width="7"/>'
        g += f'<path d="M-60,120 L-55,134 M-35,128 L-32,143 M-10,131 L-10,147 M15,131 L14,147 M40,127 L37,142 M62,119 L57,133" stroke="#e8e4da" stroke-width="5"/>'
    elif mund == "offen":
        g += f'<ellipse cx="0" cy="128" rx="34" ry="22" fill="#3a1d28" stroke="{L}" stroke-width="7"/>'
    else:
        g += f'<path d="M-50,128 Q0,112 50,128" fill="none" stroke="{L}" stroke-width="8" stroke-linecap="round"/>'
    g += '</g>'
    return g

def frau(x, y, s=1.0, phone=False, mund="o"):
    """Hauptfigur (junge Frau), Kopf-Mittelpunkt bei (x,y)."""
    skin = "#e8c9b2"
    hood = "#3b3f6e"
    g = f'<g transform="translate({x},{y}) scale({s})">'
    # Körper (Hoodie)
    g += f'<path d="M-260,250 Q-290,600 -300,950 L300,950 Q290,600 260,250 Q180,180 0,180 Q-180,180 -260,250Z" fill="{hood}" stroke="{L}" stroke-width="{SW}"/>'
    g += f'<path d="M-60,200 Q0,260 60,200" fill="none" stroke="{L}" stroke-width="{SW}"/>'
    g += f'<line x1="-30" y1="235" x2="-38" y2="380" stroke="#e9e1d4" stroke-width="7"/><line x1="30" y1="235" x2="38" y2="380" stroke="#e9e1d4" stroke-width="7"/>'
    # Haare hinten
    g += f'<path d="M-185,-40 Q-200,-240 0,-245 Q200,-240 185,-40 L200,230 L-200,230Z" fill="#2a1e2c" stroke="{L}" stroke-width="{SW}" stroke-linejoin="round"/>'
    # Hals + Kopf
    g += f'<rect x="-45" y="110" width="90" height="95" fill="{skin}" stroke="{L}" stroke-width="{SW}"/>'
    g += f'<path d="M-145,-40 Q-150,150 0,170 Q150,150 145,-40 Q145,-200 0,-205 Q-145,-200 -145,-40Z" fill="{skin}" stroke="{L}" stroke-width="{SW}"/>'
    # Pony
    g += f'<path d="M-155,-20 Q-170,-225 0,-228 Q170,-225 155,-20 Q140,-110 80,-140 Q40,-95 -20,-145 Q-80,-100 -155,-20Z" fill="#2a1e2c" stroke="{L}" stroke-width="{SW}" stroke-linejoin="round"/>'
    # Augen groß, Pupillen klein (Angst), schauen nach oben
    g += eye(-60, -5, 52, 6, -16, 11)
    g += eye(60, -5, 52, -6, -16, 11)
    # Angst-Brauen: innen hochgezogen
    g += f'<path d="M-108,-68 Q-62,-80 -20,-104" stroke="{L}" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M20,-104 Q62,-80 108,-68" stroke="{L}" stroke-width="10" fill="none" stroke-linecap="round"/>'
    g += f'<path d="M-12,-118 q12,-8 24,0" stroke="{L}" stroke-width="4" fill="none" opacity="0.5"/>'
    g += f'<path d="M-4,45 Q-18,75 6,78" fill="none" stroke="{L}" stroke-width="6" stroke-linecap="round"/>'
    if mund == "zu":
        g += f'<path d="M-34,120 q8.5,-9 17,0 q8.5,9 17,0 q8.5,-9 17,0 q8.5,9 17,0" fill="none" stroke="{L}" stroke-width="7" stroke-linecap="round"/>'
    elif mund == "offen":
        g += f'<path d="M-30,104 Q0,92 30,104 Q34,150 0,156 Q-34,150 -30,104Z" fill="#3a1d28" stroke="{L}" stroke-width="7"/>'
        g += f'<path d="M-22,104 Q0,98 22,104 L20,112 Q0,107 -20,112Z" fill="#f4f1ea"/>'
    else:
        g += f'<ellipse cx="0" cy="118" rx="22" ry="28" fill="#3a1d28" stroke="{L}" stroke-width="7"/>'
    # Schweißtropfen
    g += f'<path d="M-150,-120 Q-130,-80 -135,-60 A22,22 0 1 1 -172,-70 Q-168,-90 -150,-120Z" fill="#8fc6ff" stroke="{L}" stroke-width="6"/>'
    if phone:
        # Handy am rechten Ohr, Hand als Faust: 4 Fingerglieder sichtbar, Daumen verdeckt (= 5)
        g += f'<path d="M230,260 Q300,180 250,90" fill="none" stroke="{L}" stroke-width="{SW+60}" stroke-linecap="round"/>'
        g += f'<path d="M230,260 Q300,180 250,90" fill="none" stroke="{hood}" stroke-width="58" stroke-linecap="round"/>'
        g += f'<rect x="150" y="-90" width="70" height="150" rx="14" fill="#1d1d2b" stroke="{L}" stroke-width="{SW}" transform="rotate(-12 185 -15)"/>'
        g += f'<path d="M170,0 Q160,-60 205,-70 L265,-60 Q290,-10 270,60 Q230,90 185,70Z" fill="{skin}" stroke="{L}" stroke-width="{SW}" stroke-linejoin="round"/>'
        for fy in (-40, -10, 20, 48):
            g += f'<path d="M200,{fy} Q235,{fy-8} 262,{fy+2}" fill="none" stroke="{L}" stroke-width="5" stroke-linecap="round"/>'
    g += '</g>'
    return g

def kind(x, y, s=1.0):
    """Hauptfigur als Kind, Hände hinter dem Rücken."""
    skin = "#e8c9b2"
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += f'<path d="M-150,180 Q-170,400 -170,620 L170,620 Q170,400 150,180 Q100,140 0,140 Q-100,140 -150,180Z" fill="#c0546a" stroke="{L}" stroke-width="{SW}"/>'
    g += f'<path d="M-140,-30 Q-210,60 -170,170 L-110,120Z" fill="#2a1e2c" stroke="{L}" stroke-width="{SW}" stroke-linejoin="round"/>'
    g += f'<path d="M140,-30 Q210,60 170,170 L110,120Z" fill="#2a1e2c" stroke="{L}" stroke-width="{SW}" stroke-linejoin="round"/>'
    g += f'<path d="M-130,-20 Q-135,135 0,150 Q135,135 130,-20 Q130,-170 0,-175 Q-130,-170 -130,-20Z" fill="{skin}" stroke="{L}" stroke-width="{SW}"/>'
    g += f'<path d="M-140,0 Q-150,-195 0,-198 Q150,-195 140,0 Q120,-90 60,-110 Q20,-70 -30,-115 Q-90,-80 -140,0Z" fill="#2a1e2c" stroke="{L}" stroke-width="{SW}" stroke-linejoin="round"/>'
    g += eye(-50, 10, 42, 10, -12, 10) + eye(50, 10, 42, 2, -12, 10)
    g += f'<path d="M-4,55 Q-14,78 5,80" fill="none" stroke="{L}" stroke-width="5" stroke-linecap="round"/>'
    g += f'<ellipse cx="0" cy="108" rx="14" ry="17" fill="#3a1d28" stroke="{L}" stroke-width="6"/>'
    g += '</g>'
    return g

def hatch(x, y, w, h, open_=False):
    """Dachbodenklappe in der Decke (perspektivisch von unten)."""
    s = f'<rect x="{x-18}" y="{y-18}" width="{w+36}" height="{h+36}" fill="#3b3456" stroke="{L}" stroke-width="{SW}"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#0a0812" stroke="{L}" stroke-width="{SW}"/>'
    if open_:
        gap = 70
        s += f'<g filter="url(#soft)"><circle cx="{x+w*0.42}" cy="{y+h-gap/2-2}" r="14" fill="#ffe6a0"/><circle cx="{x+w*0.58}" cy="{y+h-gap/2-2}" r="14" fill="#ffe6a0"/></g>'
        s += f'<circle cx="{x+w*0.42}" cy="{y+h-gap/2-2}" r="8" fill="#fff6d8"/><circle cx="{x+w*0.58}" cy="{y+h-gap/2-2}" r="8" fill="#fff6d8"/>'
        s += f'<polygon points="{x},{y} {x+w},{y} {x+w+40},{y+h-gap-40} {x-40},{y+h-gap-40}" fill="#5a4f7c" stroke="{L}" stroke-width="{SW}" stroke-linejoin="round"/>'
        s += f'<line x1="{x+w/2}" y1="{y+30}" x2="{x+w/2}" y2="{y+h-gap-70}" stroke="{L}" stroke-width="5" opacity="0.6"/>'
        s += f'<circle cx="{x+w/2}" cy="{y+h-gap-75}" r="14" fill="#a8a2c4" stroke="{L}" stroke-width="5"/>'
    else:
        s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#5a4f7c" stroke="{L}" stroke-width="{SW}"/>'
        for i in range(1, 4):
            s += f'<line x1="{x+w*i/4}" y1="{y}" x2="{x+w*i/4}" y2="{y+h}" stroke="{L}" stroke-width="4" opacity="0.45"/>'
        s += f'<circle cx="{x+w/2}" cy="{y+h-40}" r="14" fill="#a8a2c4" stroke="{L}" stroke-width="5"/>'
        # Vorhängeschloss
        s += f'<path d="M{x+w/2-22},{y+h-10} v-20 a22,22 0 0 1 44,0 v20" fill="none" stroke="{L}" stroke-width="7"/>'
        s += f'<rect x="{x+w/2-34}" y="{y+h-12}" width="68" height="56" rx="8" fill="#c9a35a" stroke="{L}" stroke-width="{SW}"/>'
    return s

def wall_planks(y0=0, y1=1920, col="#2c2948"):
    s = f'<rect y="{y0}" width="1080" height="{y1-y0}" fill="{col}"/>'
    for yy in range(y0 + 90, y1, 110):
        s += f'<line x1="0" y1="{yy}" x2="1080" y2="{yy}" stroke="{L}" stroke-width="4" opacity="0.35"/>'
    return s

# ---------- Szene 1: Erinnerung, Oma warnt ----------
s1 = wall_planks(col="#3a3352")
s1 += '<rect width="1080" height="430" fill="#2a2440"/><line x1="0" y1="430" x2="1080" y2="430" stroke="#16131f" stroke-width="10"/>'
s1 += hatch(380, 235, 320, 170)
s1 += '<rect width="1080" height="1920" fill="url(#lamp)" opacity="0.7"/>'
# Bilderrahmen
s1 += f'<rect x="80" y="560" width="200" height="250" fill="#6a5640" stroke="{L}" stroke-width="{SW}"/><rect x="110" y="590" width="140" height="190" fill="#8c8aa8" stroke="{L}" stroke-width="5"/>'
s1 += f'<circle cx="180" cy="660" r="35" fill="#cfc7d8" stroke="{L}" stroke-width="5"/>'
s1 += f'<rect y="1650" width="1080" height="270" fill="#2a2338"/><line y1="1650" x2="1080" y2="1650" stroke="{L}" stroke-width="10"/>'
s1 += oma(640, 820, 1.05)
s1 += kind(250, 900, 0.95)

# ---------- Szene 2: Handy klingelt, "Oma" ----------
s2 = '<rect width="1080" height="1920" fill="#14132a"/>'
s2 += f'<rect x="0" y="1300" width="1080" height="620" fill="#2b2848"/><line y1="1300" x2="1080" y2="1300" stroke="{L}" stroke-width="10"/>'
s2 += f'<path d="M0,1320 Q300,1280 560,1330 T1080,1310" fill="none" stroke="#3a3660" stroke-width="14"/>'
s2 += '<ellipse cx="540" cy="1000" rx="520" ry="620" fill="url(#screenglow)"/>'
s2 += f'<g transform="translate(0,-170) rotate(-6 540 960) translate(540 980) scale(0.9) translate(-540 -980)">'
s2 += f'<rect x="250" y="420" width="580" height="1120" rx="70" fill="#1b1b28" stroke="{L}" stroke-width="12"/>'
s2 += f'<rect x="280" y="455" width="520" height="1050" rx="48" fill="#1f2a55"/>'
s2 += f'<rect x="470" y="475" width="140" height="34" rx="17" fill="#0c0c14"/>'
s2 += '<text x="540" y="600" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="44" fill="#c9d3ff">03:03</text>'
s2 += '<text x="540" y="680" text-anchor="middle" font-family="Montserrat" font-weight="600" font-size="34" fill="#8e9ad0">eingehender Anruf</text>'
s2 += f'<circle cx="540" cy="860" r="110" fill="#6b4a7a" stroke="#c9d3ff" stroke-width="6"/>'
s2 += f'<circle cx="540" cy="830" r="44" fill="#c9c6cf"/><path d="M465,935 Q540,860 615,935" fill="#c9c6cf"/>'
s2 += '<text x="540" y="1060" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="96" fill="#ffffff">Oma</text>'
s2 += '<text x="540" y="1115" text-anchor="middle" font-family="Montserrat" font-weight="600" font-size="32" fill="#8e9ad0">Mobil</text>'
s2 += f'<circle cx="400" cy="1360" r="70" fill="#e0424f"/><circle cx="680" cy="1360" r="70" fill="#35c060"/>'
s2 += '<rect x="365" y="1350" width="70" height="20" rx="10" fill="#fff"/>'
s2 += '<path d="M650,1345 q30,-25 60,0" stroke="#fff" stroke-width="18" fill="none" stroke-linecap="round"/>'
s2 += '</g>'
# Vibrationsstriche
for dx in (-1, 1):
    s2 += f'<path d="M{540+dx*360},880 q{dx*30},40 0,80 q{-dx*30},40 0,80" stroke="#c9d3ff" stroke-width="9" fill="none" stroke-linecap="round" opacity="0.8"/>'

# ---------- Szene 3: Sie geht ran, Angst ----------
s3 = wall_planks(col="#272444")
s3 += f'<rect x="90" y="250" width="330" height="420" fill="#0d1030" stroke="{L}" stroke-width="{SW}"/>'
s3 += f'<circle cx="320" cy="360" r="48" fill="#e6e8f4"/>'
s3 += f'<line x1="255" y1="250" x2="255" y2="670" stroke="{L}" stroke-width="{SW}"/><line x1="90" y1="460" x2="420" y2="460" stroke="{L}" stroke-width="{SW}"/>'
s3 += '<ellipse cx="760" cy="760" rx="380" ry="420" fill="url(#screenglow)" opacity="0.6"/>'
s3 += frau(540, 900, 1.15, phone=True)

# ---------- Szene 4: Geister-Oma am Telefon ----------
s4 = '<rect width="1080" height="1920" fill="#0e0d1c"/>'
s4 += wall_planks(col="#1b1930")
s4 += '<rect width="1080" height="1920" fill="#0e0d1c" opacity="0.5"/>'
s4 += '<ellipse cx="540" cy="900" rx="520" ry="700" fill="url(#ghost)"/>'
s4 += oma(540, 760, 1.15, ghost=True, smile=True)
# Rausch-Streifen
for i, yy in enumerate(range(120, 1920, 140)):
    s4 += f'<rect x="0" y="{yy}" width="1080" height="{6 + (i % 3) * 4}" fill="#cfd8ff" opacity="{0.05 + (i % 4) * 0.025}"/>'

# ---------- Szene 5: Klappe steht offen ----------
s5 = '<rect width="1080" height="1920" fill="#1a1730"/>'
# Decke perspektivisch
s5 += f'<polygon points="0,0 1080,0 1080,760 0,760" fill="#28233f"/>'
for xx in range(-400, 1500, 160):
    s5 += f'<line x1="{xx}" y1="0" x2="{540 + (xx-540)*0.55}" y2="760" stroke="{L}" stroke-width="5" opacity="0.4"/>'
s5 += f'<line y1="760" x2="1080" y2="760" stroke="{L}" stroke-width="10"/>'
s5 += hatch(300, 330, 480, 360, open_=True)
# Lichtstrahl vom Flur
s5 += '<polygon points="380,760 700,760 1000,1920 80,1920" fill="#e8d8a8" opacity="0.07"/>'
s5 += wall_planks(760, 1920, "#221f3a")
s5 += '<rect y="760" width="1080" height="1160" fill="#120f22" opacity="0.35"/>'
# Leiter-Schatten nach unten (eingeklappt, hängt)
s5 += f'<rect x="505" y="660" width="20" height="100" fill="#3b3456" stroke="{L}" stroke-width="5"/><rect x="555" y="660" width="20" height="100" fill="#3b3456" stroke="{L}" stroke-width="5"/>'

scenes = [("01_oma_warnt", s1), ("02_handy_oma", s2), ("03_sie_geht_ran", s3), ("04_geister_oma", s4), ("05_klappe_offen", s5)]
for name, body in scenes:
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(svg(body))

# ---------- Haus bei Nacht ----------
s6 = '<rect width="1080" height="1920" fill="#121430"/>'
s6 += '<circle cx="820" cy="380" r="95" fill="#e6e8f4"/><circle cx="820" cy="380" r="200" fill="#e6e8f4" opacity="0.08"/>'
import random
random.seed(3)
for _ in range(40):
    s6 += f'<circle cx="{random.randint(20,1060)}" cy="{random.randint(200,900)}" r="{random.choice([2,3,4])}" fill="#cfd4f0" opacity="0.7"/>'
s6 += f'<path d="M0,1500 Q300,1440 540,1480 T1080,1460 L1080,1920 L0,1920Z" fill="#1c1b33" stroke="{L}" stroke-width="{SW}"/>'
# Baum links
s6 += f'<path d="M120,1500 L150,1000 L110,880 M150,1000 L230,860 M140,1150 L60,1060 M200,920 L260,880" stroke="{L}" stroke-width="26" fill="none" stroke-linecap="round"/>'
# Haus
s6 += f'<rect x="270" y="900" width="560" height="640" fill="#3a3456" stroke="{L}" stroke-width="{SW}"/>'
s6 += f'<polygon points="230,920 550,560 870,920" fill="#2a2340" stroke="{L}" stroke-width="{SW}" stroke-linejoin="round"/>'
for yy in range(980, 1540, 60):
    s6 += f'<line x1="270" y1="{yy}" x2="830" y2="{yy}" stroke="{L}" stroke-width="4" opacity="0.35"/>'
# Dachbodenfenster rund, schwaches Licht + Augen
s6 += f'<circle cx="550" cy="790" r="78" fill="#0a0812" stroke="{L}" stroke-width="{SW}"/>'
s6 += f'<circle cx="550" cy="790" r="70" fill="#f2d27a" opacity="0.12"/>'
s6 += f'<line x1="550" y1="712" x2="550" y2="868" stroke="{L}" stroke-width="7"/><line x1="472" y1="790" x2="628" y2="790" stroke="{L}" stroke-width="7"/>'
s6 += '<g filter="url(#soft)"><circle cx="527" cy="812" r="9" fill="#ffe6a0"/><circle cx="573" cy="812" r="9" fill="#ffe6a0"/></g><circle cx="527" cy="812" r="5" fill="#fff6d8"/><circle cx="573" cy="812" r="5" fill="#fff6d8"/>'
# Fenster unten dunkel + Tür
for wx in (330, 650):
    s6 += f'<rect x="{wx}" y="1020" width="120" height="150" fill="#0d1030" stroke="{L}" stroke-width="{SW}"/><line x1="{wx+60}" y1="1020" x2="{wx+60}" y2="1170" stroke="{L}" stroke-width="6"/>'
s6 += f'<rect x="490" y="1280" width="120" height="260" fill="#4a3a5e" stroke="{L}" stroke-width="{SW}"/><circle cx="590" cy="1420" r="9" fill="#d8b46a"/>'
# ---------- Grab ----------
s7 = '<rect width="1080" height="1920" fill="#15172f"/>'
s7 += '<circle cx="220" cy="330" r="70" fill="#e6e8f4" opacity="0.9"/>'
s7 += f'<path d="M0,1380 Q540,1300 1080,1380 L1080,1920 L0,1920Z" fill="#1f2a2e" stroke="{L}" stroke-width="{SW}"/>'
for gx, gy, sc in ((150, 1240, 0.5), (930, 1250, 0.45)):
    s7 += f'<path d="M{gx-80*sc*2},{gy+160*sc*2} L{gx-80*sc*2},{gy} Q{gx},{gy-90*sc*2} {gx+80*sc*2},{gy} L{gx+80*sc*2},{gy+160*sc*2}Z" fill="#3c3a52" stroke="{L}" stroke-width="{SW}"/>'
s7 += f'<path d="M330,1500 L330,880 Q540,700 750,880 L750,1500Z" fill="#6b6882" stroke="{L}" stroke-width="{SW}"/>'
s7 += f'<path d="M360,1480 L360,900 Q540,750 720,900" fill="none" stroke="#8a87a3" stroke-width="10" opacity="0.6"/>'
s7 += '<text x="540" y="1040" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="84" fill="#2c2a3e">OMA</text>'
s7 += f'<line x1="440" y1="1100" x2="640" y2="1100" stroke="#2c2a3e" stroke-width="7"/>'
s7 += f'<path d="M540,1140 v90 M505,1170 h70" stroke="#2c2a3e" stroke-width="12" stroke-linecap="round"/>'
s7 += f'<path d="M560,1250 l25,40" stroke="#2c2a3e" stroke-width="5"/>'
# Blumen + Grablicht
for fx, col in ((380, "#b04a6a"), (430, "#d8b46a"), (650, "#b04a6a"), (700, "#8a6ab0")):
    s7 += f'<line x1="{fx}" y1="1530" x2="{fx}" y2="1450" stroke="#3a5a3a" stroke-width="8"/><circle cx="{fx}" cy="1440" r="22" fill="{col}" stroke="{L}" stroke-width="6"/>'
s7 += f'<rect x="510" y="1440" width="60" height="90" rx="8" fill="#b0303c" stroke="{L}" stroke-width="{SW}"/>'
s7 += '<g filter="url(#soft)"><ellipse cx="540" cy="1418" rx="12" ry="22" fill="#ffd27a"/></g><ellipse cx="540" cy="1420" rx="7" ry="14" fill="#fff2c0"/>'
s7 += '<circle cx="540" cy="1420" r="160" fill="#ffd27a" opacity="0.08"/>'
s7 += f'<rect x="280" y="1500" width="520" height="60" fill="#2e2a40" stroke="{L}" stroke-width="{SW}"/>'
# Nebel
s7 += '<ellipse cx="300" cy="1600" rx="500" ry="70" fill="#9aa4c8" opacity="0.10"/><ellipse cx="800" cy="1660" rx="500" ry="80" fill="#9aa4c8" opacity="0.08"/>'

# ---------- Oma nah ----------
s8 = wall_planks(col="#3a3352")
s8 += '<rect width="1080" height="1920" fill="url(#lamp)" opacity="0.6"/>'
s8 += oma(540, 900, 1.75)

# ---------- Decke knarrt ----------
s9 = '<rect width="1080" height="1920" fill="#1a1730"/>'
s9 += f'<polygon points="0,0 1080,0 1080,760 0,760" fill="#28233f"/>'
for xx in range(-400, 1500, 160):
    s9 += f'<line x1="{xx}" y1="0" x2="{540 + (xx-540)*0.55}" y2="760" stroke="{L}" stroke-width="5" opacity="0.4"/>'
s9 += f'<line y1="760" x2="1080" y2="760" stroke="{L}" stroke-width="10"/>'
s9 += hatch(300, 330, 480, 300)
# Risse / Knarz-Striche
s9 += f'<path d="M180,140 l40,50 l-20,40 l35,45" stroke="{L}" stroke-width="7" fill="none"/><path d="M880,160 l-30,60 l25,30 l-20,50" stroke="{L}" stroke-width="7" fill="none"/>'
for x1, y1, x2, y2 in ((230, 300, 170, 270), (240, 330, 175, 340), (850, 300, 915, 275), (845, 335, 910, 345)):
    s9 += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#e6e0ff" stroke-width="9" stroke-linecap="round" opacity="0.8"/>'
random.seed(7)
for _ in range(45):
    s9 += f'<circle cx="{random.randint(280,800)}" cy="{random.randint(660,1500)}" r="{random.choice([3,4,5,6])}" fill="#d8d0f0" opacity="{random.choice([0.35,0.5,0.7])}"/>'
s9 += wall_planks(760, 1920, "#221f3a")
s9 += '<rect y="760" width="1080" height="1160" fill="#120f22" opacity="0.35"/>'
random.seed(7)
for _ in range(45):
    s9 += f'<circle cx="{random.randint(280,800)}" cy="{random.randint(800,1500)}" r="{random.choice([3,4,5])}" fill="#d8d0f0" opacity="{random.choice([0.3,0.45,0.6])}"/>'

scenes = [("06_haus_nacht", s6), ("07_grab", s7), ("08_oma_nah", s8), ("09_decke_knarrt", s9)]
for name, body in scenes:
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(svg(body))

# ---------- Varianten mit Mund zu/offen (Lippenbewegung beim Sprechen) ----------
def s3v(m):
    b = wall_planks(col="#272444")
    b += f'<rect x="90" y="250" width="330" height="420" fill="#0d1030" stroke="{L}" stroke-width="{SW}"/>'
    b += f'<circle cx="320" cy="360" r="48" fill="#e6e8f4"/>'
    b += f'<line x1="255" y1="250" x2="255" y2="670" stroke="{L}" stroke-width="{SW}"/><line x1="90" y1="460" x2="420" y2="460" stroke="{L}" stroke-width="{SW}"/>'
    b += '<ellipse cx="760" cy="760" rx="380" ry="420" fill="url(#screenglow)" opacity="0.6"/>'
    return b + frau(540, 900, 1.15, phone=True, mund=m)
def s10v(m):
    b = wall_planks(col="#221f3a")
    b += '<rect width="1080" height="1920" fill="#120f22" opacity="0.35"/>'
    b += '<ellipse cx="540" cy="300" rx="500" ry="400" fill="#e6e0ff" opacity="0.05"/>'
    return b + frau(540, 860, 1.75, mund=m)
def s4v(m):
    b = '<rect width="1080" height="1920" fill="#0e0d1c"/>' + wall_planks(col="#1b1930")
    b += '<rect width="1080" height="1920" fill="#0e0d1c" opacity="0.5"/><ellipse cx="540" cy="900" rx="520" ry="700" fill="url(#ghost)"/>'
    b += oma(540, 760, 1.15, ghost=True, smile=True, mund=m)
    for i, yy in enumerate(range(120, 1920, 140)):
        b += f'<rect x="0" y="{yy}" width="1080" height="{6 + (i % 3) * 4}" fill="#cfd8ff" opacity="{0.05 + (i % 4) * 0.025}"/>'
    return b
def s8v(m):
    return wall_planks(col="#3a3352") + '<rect width="1080" height="1920" fill="url(#lamp)" opacity="0.6"/>' + oma(540, 900, 1.75, mund=m)
scenes = [("03_sie_geht_ran", s3v("zu")), ("03_sie_geht_ran_offen", s3v("offen")),
          ("10_frau_angst", s10v("zu")), ("10_frau_angst_offen", s10v("offen")),
          ("04_geister_oma", s4v("zu")), ("04_geister_oma_offen", s4v("offen")),
          ("08_oma_nah", s8v("zu")), ("08_oma_nah_offen", s8v("offen"))]
for name, body in scenes:
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(svg(body))

print("ok")
