# Spricht jeden Beat mit einer Edge-Stimme und speichert Satzgrenzen für die Untertitel.
import asyncio, json, os, hashlib, certifi
certifi.where = lambda: os.environ.get("SSL_CERT_FILE", "/root/.ccr/ca-bundle.crt")
import edge_tts
from drehbuch import SZENEN
STIMME, TEMPO = "de-DE-SeraphinaMultilingualNeural", "-7%"
os.makedirs("out/audio", exist_ok=True)

async def eins(text, sem):
    h = hashlib.md5((STIMME + TEMPO + text).encode()).hexdigest()[:12]
    mp3, js = f"out/audio/{h}.mp3", f"out/audio/{h}.json"
    if os.path.exists(js): return h
    async with sem:
        for versuch in range(4):
            try:
                sätze, audio = [], bytearray()
                async for c in edge_tts.Communicate(text, STIMME, rate=TEMPO, boundary="SentenceBoundary").stream():
                    if c["type"] == "audio": audio += c["data"]
                    elif c["type"] == "SentenceBoundary":
                        sätze.append(dict(start=c["offset"]/1e7, dauer=c["duration"]/1e7, text=c["text"]))
                open(mp3, "wb").write(audio); json.dump(sätze, open(js, "w"), ensure_ascii=False)
                return h
            except Exception as e:
                print("Wiederhole:", e); await asyncio.sleep(2 * (versuch + 1))
        raise RuntimeError(text[:40])

async def main():
    sem = asyncio.Semaphore(4)
    jobs = [eins(b[0], sem) for s in SZENEN for b in s["beats"]]
    ids = await asyncio.gather(*jobs)
    json.dump(ids, open("out/audio/ids.json", "w"))
    print(len(ids), "Beats vertont")
asyncio.run(main())
