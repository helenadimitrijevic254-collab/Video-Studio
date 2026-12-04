# Reels Studio – Anleitung

Vorlage für Storytime-/Thriller-Reels: **1080 × 1920 (Hochformat), 30 fps**,
Szenenbilder mit langsamem Zoom, eingebrannte Untertitel und Voiceover.

## 1. Einmalig: Node.js installieren

Lade **Node.js (LTS-Version)** von https://nodejs.org herunter und installiere es
wie ein normales Programm.

## 2. Projekt starten

1. ZIP entpacken, z. B. in deinen Dokumente-Ordner.
2. Ein Terminal im Ordner `reels-studio` öffnen:
   - **Mac:** Rechtsklick auf den Ordner → „Neues Terminal beim Ordner“
   - **Windows:** Ordner öffnen, oben in die Adresszeile `cmd` tippen, Enter
3. Einmalig eingeben (dauert 1–2 Minuten):
   ```
   npm install
   ```
4. Vorschau öffnen:
   ```
   npm start
   ```
   Im Browser öffnet sich das Remotion Studio. Dort siehst du dein Video und kannst es abspielen.

## 3. Eigenes Video bauen

Die Sprachzeilen stehen in **`src/zeilen.json`**. Pro Zeile: `text` (Untertitel),
optional `sprechtext` (was die Stimme sagt, z. B. „drei Uhr siebzehn“ statt „3:17“;
OmniVoice-Tags wie `[pause 500ms]`, `[slow]…[/slow]`, `[emphasis]…[/emphasis]` sind erlaubt
und tauchen nie in den Untertiteln auf),
`bild` (Szenenbild in `public/bilder/`) und Extras:
`tuerspion: true` (runder Türspion-Blick), `klopfen: true` (dreimal Klopfen davor),
`farbe` (Farbe des aktuellen Worts), `umfrage: true` (A/B/C-Umfrage am Ende).

Zu jeder Zeile gehört eine Sprachdatei in `public/audio/zeilen/` (01.wav, 02.wav …).
**Die Länge jeder Szene richtet sich automatisch nach der Sprachdatei.**
Frage und Antworten der Umfrage sowie die Hintergrundmusik stehen in `src/story.ts`.

### Eigene Stimme mit OmniVoice (VoiceStudio)

1. VoiceStudio starten (läuft auf http://localhost:3900).
2. Einmalig: `pip install openai`
3. Schlüssel nur im Terminal setzen:
   - Mac: `export OMNIVOICE_API_KEY="dein-schlüssel"`
   - Windows: `set OMNIVOICE_API_KEY=dein-schlüssel`
4. `python stimme_omnivoice.py` – erzeugt alle Zeilen neu.
5. `npm run render`

## 4. Video exportieren

```
npm run render
```
Das fertige Video liegt danach in `out/reel.mp4` und kann direkt hochgeladen werden.

## Aussehen anpassen

- **Untertitel** (Schrift, Größe, Farbe, Position): `src/bausteine/Untertitel.tsx`
  – z. B. `akzent` für die Farbe des aktuellen Worts, `abstandUnten` für die Höhe.
  Die Untertitel sitzen bewusst etwas höher, damit TikTok-/Reels-Buttons sie nicht verdecken.
- **Türspion, Klopfen, Umfrage:** `src/bausteine/Tuerspion.tsx`, `Klopfen.tsx`, `Umfrage.tsx`.
- **Zoom-Stärke & Vignette:** `src/bausteine/SzenenBild.tsx` (`staerke`, Standard 12 %).
- **Ton:** `src/bausteine/Tonspur.tsx`.

## Probleme?

- `npm` wird nicht gefunden → Node.js ist noch nicht installiert, Terminal danach neu öffnen.
- Bild oder Audio fehlt → Pfad in `zeilen.json` prüfen. Er beginnt **ohne** `public/`, also `"bilder/szene1.jpg"`.
