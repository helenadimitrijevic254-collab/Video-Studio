  gemini-3.8-flash-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor y
erzaehlerin: 12 Zeilen mit Sulafat
hausmeister: 5 Zeilen mit Algenib
Stimme eingesetzt.
- OK aufzug-teil2: https://github.com/helenadimitrijevic254-collab/Video-Studio/releases/download/aufzug-teil2-stimme-2026-12-04-2054/aufzug-teil2-stimme.mp4
  gemini-3.8-flash-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor y
erzaehlerin: 15 Zeilen mit Sulafat
lotte: Sammelaufnahme klappte nicht (Schnitt unplausibel (18.6s für 62 Zeichen)), einzeln …
  gemini-3.8-flash-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor y
Traceback (most recent call last):
  File "/home/runner/work/Video-Studio/Video-Studio/werkzeuge/stimme_einsetzen.py", line 49, in <module>
    stuecke = [(pcm[a * 2:e * 2], rate) for a, e in p.aufteilen(pcm, rate, btexte)]
                                                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/Video-Studio/Video-Studio/werkzeuge/pipeline.py", line 390, in aufteilen
    raise RuntimeError(f"Schnitt unplausibel ({sek:.1f}s für {l} Zeichen)")
RuntimeError: Schnitt unplausibel (18.6s für 62 Zeichen)

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/runner/work/Video-Studio/Video-Studio/werkzeuge/stimme_einsetzen.py", line 54, in <module>
    pcm1, rate1 = p.tts([t], s["stimme"], rolle, s.get("art"))
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/Video-Studio/Video-Studio/werkzeuge/pipeline.py", line 317, in tts
    raise RuntimeError("Gemini hat keine Stimme geliefert")
RuntimeError: Gemini hat keine Stimme geliefert
- FEHLER bei aufzug-teil3 (Stimme)
erzaehlerin: 11 Zeilen mit Sulafat
  gemini-3.8-flash-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor y
oma: 5 Zeilen mit Gacrux
Traceback (most recent call last):
  File "/home/runner/work/Video-Studio/Video-Studio/werkzeuge/stimme_einsetzen.py", line 66, in <module>
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(d), "-af",
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/subprocess.py", line 548, in run
    with Popen(*popenargs, **kwargs) as process:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/subprocess.py", line 1026, in __init__
    self._execute_child(args, executable, preexec_fn, close_fds,
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/subprocess.py", line 1955, in _execute_child
    raise child_exception_type(errno_num, err_msg, err_filename)
FileNotFoundError: [Errno 2] No such file or directory: 'ffmpeg'
- FEHLER bei dachboden-teil2 (Stimme)
  gemini-3.8-flash-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor y
erzaehlerin: 15 Zeilen mit Sulafat
  gemini-3.8-flash-tts: HTTP 429 (kein/aufgebrauchtes Gratis-Kontingent): {
  "error": {
    "code": 429,
    "message": "You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor y
oma: 5 Zeilen mit Gacrux
Traceback (most recent call last):
  File "/home/runner/work/Video-Studio/Video-Studio/werkzeuge/stimme_einsetzen.py", line 66, in <module>
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(d), "-af",
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/subprocess.py", line 548, in run
    with Popen(*popenargs, **kwargs) as process:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/subprocess.py", line 1026, in __init__
    self._execute_child(args, executable, preexec_fn, close_fds,
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/subprocess.py", line 1955, in _execute_child
    raise child_exception_type(errno_num, err_msg, err_filename)
FileNotFoundError: [Errno 2] No such file or directory: 'ffmpeg'
- FEHLER bei dachboden-teil3 (Stimme)
