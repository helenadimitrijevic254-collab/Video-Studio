erzaehlerin: Sammelaufnahme klappte nicht (Schnitt unplausibel (14.7s für 59 Zeichen)), einzeln …
  gemini-3.8-flash-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor y
  gemini-3.8-flash-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor y
erzaehlerin: 15 Zeilen mit Sulafat
  429, warte 4s …
  429, warte 60s …
  gemini-3.8-flash-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor y
  gemini-3.1-flash-tts-preview: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To m
lotte: 2 Zeilen mit Leda
Stimme eingesetzt.
- OK aufzug-teil3: https://github.com/helenadimitrijevic254-collab/Video-Studio/releases/download/aufzug-teil3-stimme-2026-12-04-2059/aufzug-teil3-stimme.mp4
  gemini-3.8-flash-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor y
  gemini-3.1-flash-tts-preview: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To m
erzaehlerin: 11 Zeilen mit Sulafat
  gemini-3.8-flash-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor y
  gemini-3.1-flash-tts-preview: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To m
oma: Sammelaufnahme klappte nicht (nur 0 Pausen für 5 Zeilen), einzeln …
  gemini-3.8-flash-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor y
  gemini-3.8-flash-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor y
  gemini-3.1-flash-tts-preview: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To m
  gemini-3.8-flash-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor y
  gemini-3.1-flash-tts-preview: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To m
Traceback (most recent call last):
  File "/home/runner/work/Video-Studio/Video-Studio/werkzeuge/stimme_einsetzen.py", line 49, in <module>
    stuecke = [(pcm[a * 2:e * 2], rate) for a, e in p.aufteilen(pcm, rate, btexte)]
                                                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/Video-Studio/Video-Studio/werkzeuge/pipeline.py", line 350, in aufteilen
    raise RuntimeError(f"nur {len(pausen)} Pausen für {len(texte)} Zeilen")
RuntimeError: nur 0 Pausen für 5 Zeilen

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/runner/work/Video-Studio/Video-Studio/werkzeuge/stimme_einsetzen.py", line 54, in <module>
    pcm1, rate1 = p.tts([t], s["stimme"], rolle, s.get("art"))
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/Video-Studio/Video-Studio/werkzeuge/pipeline.py", line 317, in tts
    raise RuntimeError("Gemini hat keine Stimme geliefert")
RuntimeError: Gemini hat keine Stimme geliefert
- FEHLER bei dachboden-teil2 (Stimme)
  gemini-3.8-flash-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor y
  gemini-3.1-flash-tts-preview: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To m
  gemini-3.8-flash-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor y
  gemini-3.1-flash-tts-preview: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To m
erzaehlerin: Sammelaufnahme klappte nicht (Gemini hat keine Stimme geliefert), einzeln …
  gemini-3.8-flash-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor y
  gemini-3.1-flash-tts-preview: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To m
  gemini-3.8-flash-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor y
  gemini-3.1-flash-tts-preview: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To m
  gemini-3.8-flash-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor y
  gemini-3.1-flash-tts-preview: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To m
erzaehlerin: 15 Zeilen mit Sulafat
  gemini-3.8-flash-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor y
  gemini-3.1-flash-tts-preview: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To m
  gemini-2.5-flash-preview-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To m
oma: Sammelaufnahme klappte nicht (gemini-2.5-flash-preview-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your curr), einzeln …
  gemini-3.8-flash-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor y
  gemini-3.1-flash-tts-preview: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To m
  429, warte 23s …
  429, warte 60s …
  gemini-2.5-flash-preview-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To m
Traceback (most recent call last):
  File "/home/runner/work/Video-Studio/Video-Studio/werkzeuge/stimme_einsetzen.py", line 48, in <module>
    pcm, rate = p.tts(btexte, s["stimme"], rolle, s.get("art"))
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/Video-Studio/Video-Studio/werkzeuge/pipeline.py", line 302, in tts
    _, antwort = gemini(CONFIG["modelle"]["stimme"], {
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/Video-Studio/Video-Studio/werkzeuge/pipeline.py", line 114, in gemini
    raise RuntimeError(letzter)
RuntimeError: gemini-2.5-flash-preview-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor your current usage, head to: https://ai.dev/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 10, mode

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/runner/work/Video-Studio/Video-Studio/werkzeuge/stimme_einsetzen.py", line 54, in <module>
    pcm1, rate1 = p.tts([t], s["stimme"], rolle, s.get("art"))
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/Video-Studio/Video-Studio/werkzeuge/pipeline.py", line 302, in tts
    _, antwort = gemini(CONFIG["modelle"]["stimme"], {
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/Video-Studio/Video-Studio/werkzeuge/pipeline.py", line 114, in gemini
    raise RuntimeError(letzter)
RuntimeError: gemini-2.5-flash-preview-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor your current usage, head to: https://ai.dev/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 10, mode
- FEHLER bei dachboden-teil3 (Stimme)
