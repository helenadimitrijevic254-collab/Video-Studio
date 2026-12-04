"""Kostenlose Cartoon-Szenen im Dachboden-Stil (dicke Konturen, große runde Augen, Nacht-Lila-Blau).

zeichne(spec) -> SVG-Text (1080x1920). spec kommt von Gemini (siehe SZENEN_SCHEMA in pipeline.py):
{"ort": "...", "licht": "lampe|mond|handy|dunkel", "figuren": [{"typ": "frau|maedchen|oma|mann|gestalt",
 "ausdruck": "angst|neutral|grinsen", "handy": false, "position": "links|mitte|rechts", "nah": false, "geist": false}],
 "requisit": "keins|handy_anruf|zettel|tuer_spalt|augen_im_dunkeln|leiter|brief", "text": "kurzer Text für Handy/Zettel"}
"""
import html
import random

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

def frau(x, y, s=1.0, phone=False, mund="o", ausdruck="angst", haar="#2a1e2c", pulli="#3b3f6e"):
    """Hauptfigur (junge Frau), Kopf-Mittelpunkt bei (x,y)."""
    skin = "#e8c9b2"
    hood = pulli
    g = f'<g transform="translate({x},{y}) scale({s})">'
    # Körper (Hoodie)
    g += f'<path d="M-260,250 Q-290,600 -300,950 L300,950 Q290,600 260,250 Q180,180 0,180 Q-180,180 -260,250Z" fill="{hood}" stroke="{L}" stroke-width="{SW}"/>'
    g += f'<path d="M-60,200 Q0,260 60,200" fill="none" stroke="{L}" stroke-width="{SW}"/>'
    g += f'<line x1="-30" y1="235" x2="-38" y2="380" stroke="#e9e1d4" stroke-width="7"/><line x1="30" y1="235" x2="38" y2="380" stroke="#e9e1d4" stroke-width="7"/>'
    # Haare hinten
    g += f'<path d="M-185,-40 Q-200,-240 0,-245 Q200,-240 185,-40 L200,230 L-200,230Z" fill="{haar}" stroke="{L}" stroke-width="{SW}" stroke-linejoin="round"/>'
    # Hals + Kopf
    g += f'<rect x="-45" y="110" width="90" height="95" fill="{skin}" stroke="{L}" stroke-width="{SW}"/>'
    g += f'<path d="M-145,-40 Q-150,150 0,170 Q150,150 145,-40 Q145,-200 0,-205 Q-145,-200 -145,-40Z" fill="{skin}" stroke="{L}" stroke-width="{SW}"/>'
    # Pony
    g += f'<path d="M-155,-20 Q-170,-225 0,-228 Q170,-225 155,-20 Q140,-110 80,-140 Q40,-95 -20,-145 Q-80,-100 -155,-20Z" fill="{haar}" stroke="{L}" stroke-width="{SW}" stroke-linejoin="round"/>'
    # Augen groß, Pupillen klein (Angst), schauen nach oben
    if ausdruck == "neutral":
        g += eye(-60, -5, 48, 4, 6, 14) + eye(60, -5, 48, -4, 6, 14)
        g += f'<path d="M-105,-75 Q-62,-90 -22,-80" stroke="{L}" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M22,-80 Q62,-90 105,-75" stroke="{L}" stroke-width="10" fill="none" stroke-linecap="round"/>'
    else:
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
    if ausdruck != "neutral":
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


def mann(x, y, s=1.0, ausdruck="neutral", geist=False):
    """Mann mit kurzen Haaren und Mantel, Hände in den Taschen."""
    skin = "#c9c3d6" if geist else "#dcb79c"
    mantel = "#4a4560" if geist else "#4b3b33"
    op = 'opacity="0.85"' if geist else ""
    g = f'<g transform="translate({x},{y}) scale({s})" {op}>'
    g += f'<path d="M-270,250 Q-300,600 -300,980 L300,980 Q300,600 270,250 Q190,180 0,180 Q-190,180 -270,250Z" fill="{mantel}" stroke="{L}" stroke-width="{SW}"/>'
    g += f'<path d="M-70,190 L0,330 L70,190" fill="#d9d2c4" stroke="{L}" stroke-width="{SW}" stroke-linejoin="round"/>'
    g += f'<path d="M-110,200 L0,420 L110,200" fill="none" stroke="{L}" stroke-width="{SW}"/>'
    g += f'<line x1="0" y1="420" x2="0" y2="980" stroke="{L}" stroke-width="{SW-2}"/>'
    for by in (500, 640, 780):
        g += f'<circle cx="-30" cy="{by}" r="14" fill="#2a2230" stroke="{L}" stroke-width="5"/>'
    g += f'<path d="M-200,620 h110 v20 h-110Z M90,620 h110 v20 h-110Z" fill="#2a2230" stroke="{L}" stroke-width="5"/>'
    g += f'<rect x="-50" y="110" width="100" height="95" fill="{skin}" stroke="{L}" stroke-width="{SW}"/>'
    g += f'<path d="M-150,-60 Q-155,150 0,180 Q155,150 150,-60 Q150,-210 0,-212 Q-150,-210 -150,-60Z" fill="{skin}" stroke="{L}" stroke-width="{SW}"/>'
    g += f'<path d="M-158,-30 Q-170,-230 0,-232 Q170,-230 158,-30 Q150,-130 90,-150 Q0,-120 -90,-150 Q-150,-130 -158,-30Z" fill="#3a2f2a" stroke="{L}" stroke-width="{SW}" stroke-linejoin="round"/>'
    g += f'<ellipse cx="-155" cy="30" rx="22" ry="38" fill="{skin}" stroke="{L}" stroke-width="{SW}"/><ellipse cx="155" cy="30" rx="22" ry="38" fill="{skin}" stroke="{L}" stroke-width="{SW}"/>'
    if ausdruck == "angst":
        g += eye(-62, -5, 50, 5, -14, 11) + eye(62, -5, 50, -5, -14, 11)
        g += f'<path d="M-110,-70 Q-62,-82 -22,-104" stroke="{L}" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M22,-104 Q62,-82 110,-70" stroke="{L}" stroke-width="12" fill="none" stroke-linecap="round"/>'
        g += f'<ellipse cx="0" cy="125" rx="24" ry="28" fill="#3a1d28" stroke="{L}" stroke-width="7"/>'
    elif ausdruck == "grinsen":
        g += eye(-62, -5, 46, 0, 0, 16) + eye(62, -5, 46, 0, 0, 16)
        g += f'<path d="M-112,-92 L-22,-62" stroke="{L}" stroke-width="12" stroke-linecap="round"/><path d="M22,-62 L112,-92" stroke="{L}" stroke-width="12" stroke-linecap="round"/>'
        g += f'<path d="M-85,105 Q0,170 85,105 Q0,125 -85,105Z" fill="#1a0f16" stroke="{L}" stroke-width="7"/>'
        g += f'<path d="M-62,112 L-58,126 M-34,119 L-32,134 M-8,122 L-8,138 M18,121 L16,136 M44,117 L41,131 M66,110 L61,124" stroke="#e8e4da" stroke-width="5"/>'
    else:
        g += eye(-62, -5, 46, 3, 6, 14) + eye(62, -5, 46, -3, 6, 14)
        g += f'<path d="M-110,-82 L-22,-74" stroke="{L}" stroke-width="12" stroke-linecap="round"/><path d="M22,-74 L110,-82" stroke="{L}" stroke-width="12" stroke-linecap="round"/>'
        g += f'<path d="M-45,128 Q0,118 45,128" fill="none" stroke="{L}" stroke-width="8" stroke-linecap="round"/>'
    g += f'<path d="M-6,40 Q-26,85 8,88" fill="none" stroke="{L}" stroke-width="7" stroke-linecap="round"/>'
    g += '</g>'
    return g


def gestalt(x, y, s=1.0):
    """Schattengestalt ohne Gesicht, nur leuchtende Augen."""
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += '<ellipse cx="0" cy="300" rx="420" ry="700" fill="url(#ghost)" opacity="0.35"/>'
    g += f'<path d="M-150,-40 Q-160,-230 0,-235 Q160,-230 150,-40 Q150,120 90,190 Q270,260 290,980 L-290,980 Q-270,260 -90,190 Q-150,120 -150,-40Z" fill="#07060d" stroke="{L}" stroke-width="{SW}"/>'
    g += '<g filter="url(#soft)"><circle cx="-50" cy="-30" r="16" fill="#ffe6a0"/><circle cx="50" cy="-30" r="16" fill="#ffe6a0"/></g>'
    g += '<circle cx="-50" cy="-30" r="8" fill="#fff6d8"/><circle cx="50" cy="-30" r="8" fill="#fff6d8"/>'
    g += '</g>'
    return g


def fenster(x, y, w=330, h=420, mond=True):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#0d1030" stroke="{L}" stroke-width="{SW}"/>'
    if mond:
        s += f'<circle cx="{x + w * 0.7}" cy="{y + h * 0.26}" r="{w * 0.15}" fill="#e6e8f4"/>'
    s += f'<line x1="{x + w / 2}" y1="{y}" x2="{x + w / 2}" y2="{y + h}" stroke="{L}" stroke-width="{SW}"/>'
    s += f'<line x1="{x}" y1="{y + h / 2}" x2="{x + w}" y2="{y + h / 2}" stroke="{L}" stroke-width="{SW}"/>'
    return s


def tuer(x, y, w=300, h=620, spalt=False):
    s = f'<rect x="{x - 14}" y="{y - 14}" width="{w + 28}" height="{h + 14}" fill="#2b2540" stroke="{L}" stroke-width="{SW}"/>'
    if spalt:
        s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#05040a" stroke="{L}" stroke-width="{SW}"/>'
        s += f'<polygon points="{x},{y} {x + w * 0.72},{y + 30} {x + w * 0.72},{y + h - 20} {x},{y + h}" fill="#5a4a6e" stroke="{L}" stroke-width="{SW}" stroke-linejoin="round"/>'
        s += f'<g filter="url(#soft)"><circle cx="{x + w * 0.83}" cy="{y + h * 0.33}" r="9" fill="#ffe6a0"/><circle cx="{x + w * 0.92}" cy="{y + h * 0.33}" r="9" fill="#ffe6a0"/></g>'
    else:
        s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#5a4a6e" stroke="{L}" stroke-width="{SW}"/>'
        s += f'<rect x="{x + 40}" y="{y + 50}" width="{w - 80}" height="{h * 0.35}" fill="none" stroke="{L}" stroke-width="5" opacity="0.5"/>'
        s += f'<rect x="{x + 40}" y="{y + h * 0.5}" width="{w - 80}" height="{h * 0.4}" fill="none" stroke="{L}" stroke-width="5" opacity="0.5"/>'
    s += f'<circle cx="{x + w - 40}" cy="{y + h * 0.52}" r="14" fill="#d8b46a" stroke="{L}" stroke-width="5"/>'
    return s


def boden(y=1600, col="#2a2338"):
    return f'<rect y="{y}" width="1080" height="{1920 - y}" fill="{col}"/><line y1="{y}" x2="1080" y2="{y}" stroke="{L}" stroke-width="10"/>'


def hintergrund(ort: str, licht: str, requisit: str) -> str:
    rnd = random.Random(hash(ort) % 1000)
    if ort in ("haus_nacht", "strasse_nacht"):
        s = '<rect width="1080" height="1920" fill="#121430"/><circle cx="820" cy="380" r="95" fill="#e6e8f4"/>'
        s += '<circle cx="820" cy="380" r="200" fill="#e6e8f4" opacity="0.08"/>'
        for _ in range(40):
            s += f'<circle cx="{rnd.randint(20, 1060)}" cy="{rnd.randint(150, 900)}" r="{rnd.choice([2, 3, 4])}" fill="#cfd4f0" opacity="0.7"/>'
        if ort == "haus_nacht":
            s += f'<path d="M0,1500 Q300,1440 540,1480 T1080,1460 L1080,1920 L0,1920Z" fill="#1c1b33" stroke="{L}" stroke-width="{SW}"/>'
            s += f'<rect x="200" y="760" width="680" height="780" fill="#3a3456" stroke="{L}" stroke-width="{SW}"/>'
            s += f'<polygon points="160,780 540,430 920,780" fill="#2a2340" stroke="{L}" stroke-width="{SW}" stroke-linejoin="round"/>'
            for wx, wy, an in ((270, 860, True), (630, 860, False), (270, 1150, False), (630, 1150, False)):
                s += f'<rect x="{wx}" y="{wy}" width="180" height="200" fill="{"#f2d27a" if an else "#0d1030"}" stroke="{L}" stroke-width="{SW}"/>'
                s += f'<line x1="{wx + 90}" y1="{wy}" x2="{wx + 90}" y2="{wy + 200}" stroke="{L}" stroke-width="6"/>'
            s += f'<rect x="480" y="1300" width="120" height="240" fill="#4a3a5e" stroke="{L}" stroke-width="{SW}"/>'
        else:
            s += boden(1450, "#23213a")
            s += f'<rect x="150" y="700" width="22" height="760" fill="#2b2a3e" stroke="{L}" stroke-width="6"/>'
            s += f'<path d="M160,700 Q160,650 230,650 L300,650" fill="none" stroke="{L}" stroke-width="16"/>'
            s += '<ellipse cx="300" cy="690" rx="220" ry="400" fill="#ffe3a0" opacity="0.12"/>'
            s += f'<rect x="600" y="1050" width="380" height="380" fill="#2b2846" stroke="{L}" stroke-width="{SW}"/>'
            s += f'<rect x="640" y="1090" width="300" height="160" fill="#0d1030" stroke="{L}" stroke-width="6"/>'
        return s
    if ort == "treppenhaus":
        s = wall_planks(col="#2a2643")
        for i in range(7):
            y0 = 1000 + i * 130
            s += f'<polygon points="{80 + i * 60},{y0} 1080,{y0} 1080,{y0 + 130} {80 + i * 60},{y0 + 130}" fill="#3b3456" stroke="{L}" stroke-width="6"/>'
        s += f'<line x1="60" y1="900" x2="520" y2="1850" stroke="{L}" stroke-width="18"/>'
        s += '<rect width="1080" height="1920" fill="url(#lamp)" opacity="0.45"/>'
        return s
    if ort == "dachboden":
        s = '<rect width="1080" height="1920" fill="#1a1730"/>'
        s += f'<polygon points="0,0 1080,0 1080,760 0,760" fill="#28233f"/>'
        for xx in range(-400, 1500, 160):
            s += f'<line x1="{xx}" y1="0" x2="{540 + (xx - 540) * 0.55}" y2="760" stroke="{L}" stroke-width="5" opacity="0.4"/>'
        s += f'<line y1="760" x2="1080" y2="760" stroke="{L}" stroke-width="10"/>'
        s += hatch(300, 330, 480, 330, open_=requisit == "augen_im_dunkeln")
        s += wall_planks(760, 1920, "#221f3a")
        return s
    # Innenräume
    farbe = {"kueche": "#33304e", "flur": "#2c2948", "schlafzimmer": "#272444", "zimmer": "#2c2948"}.get(ort, "#2c2948")
    s = wall_planks(col=farbe)
    if ort == "kueche":
        s += '<rect y="0" width="1080" height="1920" fill="#3a3352" opacity="0.25"/>'
        for xx in range(0, 1080, 90):
            for yy in range(1050, 1320, 90):
                s += f'<rect x="{xx}" y="{yy}" width="90" height="90" fill="none" stroke="{L}" stroke-width="3" opacity="0.35"/>'
        s += f'<rect x="0" y="1320" width="1080" height="70" fill="#5a4636" stroke="{L}" stroke-width="{SW}"/>'
        s += f'<rect x="0" y="1390" width="1080" height="530" fill="#3d3150" stroke="{L}" stroke-width="{SW}"/>'
        for xx in (0, 360, 720):
            s += f'<rect x="{xx + 20}" y="1420" width="320" height="400" fill="none" stroke="{L}" stroke-width="6"/>'
        s += fenster(620, 240, 300, 360)
    elif ort == "flur":
        s += tuer(390, 760, 300, 840, spalt=requisit == "tuer_spalt")
        s += boden(1600)
    elif ort == "schlafzimmer":
        s += fenster(90, 250)
        s += boden(1500)
        s += f'<rect x="80" y="1300" width="920" height="360" rx="30" fill="#4a4370" stroke="{L}" stroke-width="{SW}"/>'
        s += f'<rect x="80" y="1260" width="300" height="120" rx="40" fill="#d9d4e8" stroke="{L}" stroke-width="{SW}"/>'
        s += f'<rect x="80" y="1650" width="40" height="120" fill="#2a2338" stroke="{L}" stroke-width="6"/><rect x="960" y="1650" width="40" height="120" fill="#2a2338" stroke="{L}" stroke-width="6"/>'
    else:  # zimmer
        s += fenster(90, 250)
        s += boden(1650)
        s += f'<rect x="760" y="560" width="200" height="250" fill="#6a5640" stroke="{L}" stroke-width="{SW}"/><rect x="790" y="590" width="140" height="190" fill="#8c8aa8" stroke="{L}" stroke-width="5"/>'
    return s


def requisiten(art: str, text: str) -> str:
    t = html.escape((text or "").strip()[:40])
    if art == "handy_anruf":
        s = '<rect width="1080" height="1920" fill="#0e0d1c" opacity="0.55"/>'
        s += '<ellipse cx="540" cy="1000" rx="520" ry="620" fill="url(#screenglow)"/>'
        s += '<g transform="rotate(-6 540 960)">'
        s += f'<rect x="250" y="330" width="580" height="1120" rx="70" fill="#1b1b28" stroke="{L}" stroke-width="12"/>'
        s += '<rect x="280" y="365" width="520" height="1050" rx="48" fill="#1f2a55"/><rect x="470" y="385" width="140" height="34" rx="17" fill="#0c0c14"/>'
        s += '<text x="540" y="520" text-anchor="middle" font-family="Montserrat, Arial, sans-serif" font-weight="700" font-size="44" fill="#c9d3ff">03:00</text>'
        s += '<text x="540" y="590" text-anchor="middle" font-family="Montserrat, Arial, sans-serif" font-weight="600" font-size="34" fill="#8e9ad0">eingehend</text>'
        s += '<circle cx="540" cy="770" r="110" fill="#6b4a7a" stroke="#c9d3ff" stroke-width="6"/><circle cx="540" cy="740" r="44" fill="#c9c6cf"/><path d="M465,845 Q540,770 615,845" fill="#c9c6cf"/>'
        s += f'<text x="540" y="975" text-anchor="middle" font-family="Montserrat, Arial, sans-serif" font-weight="900" font-size="{72 if len(t) < 12 else 52}" fill="#ffffff">{t or "Unbekannt"}</text>'
        s += '<circle cx="400" cy="1270" r="70" fill="#e0424f"/><circle cx="680" cy="1270" r="70" fill="#35c060"/></g>'
        for dx in (-1, 1):
            s += f'<path d="M{540 + dx * 360},800 q{dx * 30},40 0,80 q{-dx * 30},40 0,80" stroke="#c9d3ff" stroke-width="9" fill="none" stroke-linecap="round" opacity="0.8"/>'
        return s
    if art in ("zettel", "brief"):
        s = '<g transform="rotate(-4 540 900)">'
        s += f'<rect x="250" y="560" width="580" height="680" fill="#efe8d8" stroke="{L}" stroke-width="{SW}"/>'
        if art == "brief":
            for yy in range(680, 1180, 60):
                s += f'<line x1="300" y1="{yy}" x2="{780 - (yy % 120)}" y2="{yy}" stroke="#8a8090" stroke-width="8" stroke-linecap="round"/>'
        s += f'<rect x="490" y="535" width="100" height="45" fill="#d8c79a" opacity="0.85"/></g>'
        return s
    if art == "augen_im_dunkeln":
        s = '<rect width="1080" height="1920" fill="#05040a" opacity="0.55"/>'
        s += '<g filter="url(#soft)"><circle cx="470" cy="760" r="16" fill="#ffe6a0"/><circle cx="610" cy="760" r="16" fill="#ffe6a0"/></g>'
        return s + '<circle cx="470" cy="760" r="8" fill="#fff6d8"/><circle cx="610" cy="760" r="8" fill="#fff6d8"/>'
    if art == "leiter":
        s = ''
        for xx in (430, 650):
            s += f'<rect x="{xx}" y="600" width="26" height="1320" fill="#7a5a3a" stroke="{L}" stroke-width="6"/>'
        for yy in range(700, 1920, 150):
            s += f'<rect x="430" y="{yy}" width="246" height="22" fill="#7a5a3a" stroke="{L}" stroke-width="6"/>'
        return s
    return ""


POS = {"links": 300, "mitte": 540, "rechts": 780}


def zeichne(spec: dict) -> str:
    ort = spec.get("ort", "zimmer")
    licht = spec.get("licht", "lampe")
    req = spec.get("requisit", "keins")
    body = hintergrund(ort, licht, req)
    if licht == "lampe":
        body += '<rect width="1080" height="1920" fill="url(#lamp)" opacity="0.6"/>'
    elif licht == "handy":
        body += '<ellipse cx="640" cy="900" rx="420" ry="460" fill="url(#screenglow)" opacity="0.7"/>'
    elif licht == "dunkel":
        body += '<rect width="1080" height="1920" fill="#05040a" opacity="0.35"/>'
    figuren = (spec.get("figuren") or [])[:2]
    if req in ("handy_anruf", "zettel", "brief"):
        figuren = []  # Nahaufnahme des Gegenstands
    for i, f in enumerate(figuren):
        pos = f.get("position") or (["mitte"] if len(figuren) == 1 else ["links", "rechts"])[min(i, 1)]
        x = POS.get(pos, 540)
        nah = f.get("nah") and len(figuren) == 1
        sc = 1.7 if nah else (1.05 if len(figuren) > 1 else 1.2)
        y = 900 if nah else 880
        typ = f.get("typ", "frau")
        aus = f.get("ausdruck", "angst")
        if typ == "oma":
            body += oma(x, y - 60, sc * 0.95, ghost=bool(f.get("geist")), smile=aus == "grinsen")
            if f.get("geist"):
                body += '<ellipse cx="540" cy="900" rx="520" ry="700" fill="url(#ghost)"/>'
        elif typ == "maedchen":
            body += kind(x, y + 120, sc * 0.95)
        elif typ == "mann":
            body += mann(x, y - 40, sc, aus, geist=bool(f.get("geist")))
        elif typ == "gestalt":
            body += gestalt(x, y, sc)
        else:
            body += frau(x, y, sc, phone=bool(f.get("handy")), mund="o" if aus == "angst" else "zu", ausdruck="neutral" if aus == "neutral" else "angst")
    body += requisiten(req, spec.get("text", ""))
    return svg(body)
