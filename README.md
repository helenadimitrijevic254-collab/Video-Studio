# Video-Studio

Helenas Storytime-Reels: Skripte, Automatisierung und fertige Videos.

## So läuft es automatisch

Jeden Tag um 08:00 Uhr (Berlin) startet „Video automatisch“:

1. **Skript:** Gemini schreibt eine neue Grusel-Story (Stil wie `skripte/beispiele/`).
2. **Bilder:** Gemini zeichnet 5 bis 8 Bilder im flachen Nacht-Stil (Ersatz: Pollinations).
3. **Stimme:** Gemini spricht jede Figur mit eigener Stimme (kostenlos, keine ElevenLabs-Kosten).
4. **Video:** Remotion baut das Hochformat-Video mit Untertiteln (`studio/`).
5. **Lager:** Das Video wird als Release hier abgelegt.
6. **Buffer:** Das Video wird hochgeladen und zur Zeit aus `config.json` auf TikTok geplant.

Protokoll und Skript jedes Laufs: `laeufe/<datum>/`.

## Einstellungen (`config.json`)

- `buffer.postzeiten` – Uhrzeiten zum Posten, z. B. `["18:00"]`
- `buffer.automatisch_hochladen` – `false` = Video wartet auf Helenas Freigabe im Chat, Claude plant es danach in Buffer ein
- `buffer.als_entwurf` – `true` = Video landet als Entwurf in Buffer, `false` = wird automatisch gepostet
- `stimmen` – Gemini-Stimme je Rolle

## Schlüssel

Nur unter Settings → Secrets → Actions, nie in Dateien:
- `GEMINI_API_KEY` – Google AI Studio
- `BUFFER_API_KEY` – Buffer → Settings → API
