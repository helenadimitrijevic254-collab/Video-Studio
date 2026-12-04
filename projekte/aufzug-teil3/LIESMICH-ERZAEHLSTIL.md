# Erzähl-Stil – so benutzt du die Vorlage

Stil: flache 2D-Zeichnungen in Nacht-Blau mit warmem Lampenlicht, ruhige Kamerafahrten,
harte Schnitte alle paar Sekunden, kleine Untertitel in normaler Schreibweise
(gerade gesprochenes Wort hellblau, Schlüsselwörter rot), Zettel/Schilder mit großem Blocktext.

## Deine Geschichte eintragen: `src/zeilen.json`
Ein Eintrag pro Satz (oder Satzteil):

```json
{ "datei": "01.wav", "text": "Die Gestalt kam aus *meiner* Wohnung.", "bild": "bilder/05_gestalt.jpg", "kamera": "rein" }
```

- `text`: Untertitel. `*Wort*` = bleibt rot.
- `bild`: Bild in `public/bilder/`. Mehrere Zeilen hintereinander mit demselben Bild = eine Einstellung.
- `kamera`: `rein`, `raus`, `links`, `rechts` oder `ruhig`.
- `schild`: Zettel mit großem Text, z. B. `{ "text": "LASS MICH\nIN RUHE", "x": 540, "y": 800, "breite": 400 }`
  (x/y = Mitte im Bild, `\n` = neue Zeile, `"farbe": "#D7263D"` für rote Schrift).
- `dialog: true`: Satz einer Figur, läuft langsamer, danach kurze Atempause.
- `tempo`: größer = diese Zeile bleibt länger stehen.
- `effekt`: Geräusch zu Beginn, z. B. `{ "datei": "schlag.wav", "lautstaerke": 0.6 }`.
- `pauseDanach`: Pause nach der Zeile in Sekunden.

## Mit deiner Stimme (OmniVoice)
1. VoiceStudio starten, dann im Ordner: `python stimme_omnivoice.py` (Anleitung oben in der Datei).
2. In `src/story.ts` `stimme: true` setzen.
3. `npm run render`. Jede Zeile dauert dann genau so lange wie deine Aufnahme.

Ohne Stimme (`stimme: false`) steht jede Zeile so lange, wie man sie zügig vorliest
(`sekundenProWort` in `src/story.ts`, Standard 0,3).

## Neue Bilder
`werkstatt/bilder.py` zeichnet die Beispielbilder (Figuren ohne sichtbare Hände).
`python3 werkstatt/bilder.py svg && node werkstatt/render.js svg public/bilder`.
Eigene Bilder (1080 × 1920, flacher Zeichenstil) einfach nach `public/bilder/` legen.

## Rendern
`npm install` (einmalig), `npm start` für die Vorschau, `npm run render` für das MP4 (`out/reel.mp4`).
