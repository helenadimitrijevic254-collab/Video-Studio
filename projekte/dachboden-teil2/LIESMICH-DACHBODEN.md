# Dachboden-Oma – Projekt

- Video ohne Stimme: in `src/story.ts` steht `stimme: false`. Jede Zeile bleibt so lange stehen, wie man zum Lesen braucht (`tempo` in `src/zeilen.json` macht eine Zeile länger).
- Untertitel-Text: `src/zeilen.json`, Feld `text`. Wörter in `*Sternchen*` werden rot (oder in der Farbe aus `farbe`).
- Geräusche pro Zeile: Feld `effekt` (Dateien in `public/audio/effekte/`). Hintergrund: Drone + Wind in `src/story.ts`.
- Uhr oben: `hud` in `src/story.ts`.
- Später mit deiner Stimme: `python stimme_omnivoice.py` (siehe Datei), dann in `src/story.ts` `stimme: true` setzen. Stimmbeschreibung in `stimme-omnivoice.md`, deine Aufnahme als Referenz in `meine-stimme-referenz.m4a`.
- Rendern: `npm install`, dann `npm run render`.

## v4 mit Stimme
- `stimme: true` in `src/story.ts`. Erzählerin (Mädchen, v5) = Piper „ramona-low“, LS=0.76, danach Tonhöhe ×1.12 (v4: Mann „thorsten-high“), Oma = Piper „kerstin-low“, etwas tiefer; Omas Anrufzeilen (`telefon: true`) klingen wie durchs Telefon.
- Neu sprechen lassen: `python werkstatt/stimme_piper.py . <erzähler.onnx> <oma.onnx>` (schreibt auch `timing.json` für die Untertitel). `stimmTempo` in `zeilen.json` = langsamer.

## v7 (Stimme I)
- Erzählerin: Piper „kerstin-low“, LS=0.97, NW=0.5, dunkler EQ (Bass +2,5 dB, Höhen −3 dB).
- Oma: Piper „ramona-low“, Tonhöhe ×0.84, Zittern (vibrato 5,5 Hz + tremolo 6 Hz), dünner Klang; beim Anruf zusätzlich Telefonfilter. Achtung: EQ/Filter VOR vibrato setzen, danach kommt in ffmpeg Stille heraus.
- Aufruf: `LS=0.97 NW=0.5 python werkstatt/stimme_piper.py . kerstin-low.onnx ramona-low.onnx`

## v8 (Gefühl + Lippen)
- `mundBild` in zeilen.json = Bild mit offenem Mund; beim Sprechen wechselt es nach `public/audio/zeilen/mund.json` (wird beim Stimmerzeugen aus der Lautstärke berechnet).
- `gefuehl: "angst"` = Stimme etwas höher, zittriger, schneller; Bild wackelt leicht, wenn die Figur selbst spricht. `leise: true` = leiser.

## ElevenLabs (Lola = Mädchen, Maya = Oma)
`python stimme_elevenlabs.py` (Anleitung oben in der Datei), danach `npm run render`. Ersetzt alle Sprachdateien, timing.json und mund.json.
