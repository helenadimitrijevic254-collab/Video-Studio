# Video-Studio

Helenas Storytime-Reels: Skripte, Automatisierung und fertige Videos.

## So läuft ein neues Video

1. **Skript:** Unter „Actions“ → „Skript schreiben (Gemini)“ → „Run workflow“ eine Idee eintippen.
   Der Entwurf landet nach etwa einer Minute in `skripte/entwuerfe/`.
2. **Freigabe:** Erst wenn Helena Geschichte, Bilder und Stimmen okay findet, wird das Video gebaut.
   Freigegebene Skripte kommen nach `skripte/freigegeben/`.
3. **Video ablegen:** Fertige, freigegebene Videos kommen als „Release“ ins Lager (nicht in den normalen Ordner,
   weil MP4-Dateien zu groß sind). So haben sie einen öffentlichen Link, den Buffer abholen kann.
4. **Posten:** Buffer postet das Video zur festen Zeit auf TikTok.

## Ordner

- `skripte/beispiele/` – Geschichten, die gut ankamen (Stil-Vorbild für Gemini)
- `skripte/entwuerfe/` – neue Entwürfe von Gemini, noch nicht freigegeben
- `skripte/freigegeben/` – von Helena freigegebene Skripte
- `werkzeuge/` – kleine Programme für den Ablauf

## Schlüssel

Schlüssel stehen nie in Dateien, nur unter Settings → Secrets → Actions:
- `GEMINI_API_KEY` – Google AI Studio
