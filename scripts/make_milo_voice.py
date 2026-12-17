"""Generate Milo's voice clips with ElevenLabs (voice: Matilda).

Reads every line Milo says from index.html, asks ElevenLabs for audio plus
per-character timings, and writes milo/<step>.mp3 and milo/<step>.json.
The site plays these clips and types each line in step with the voice.

Run (key stays in your environment, never in a file):
    ELEVENLABS_API_KEY=your_key python3 scripts/make_milo_voice.py
Only steps whose text changed are regenerated.
"""
import base64, json, os, re, sys, urllib.request

VOICE_ID = "XrExE9yKIg1WjnnlVkGX"  # Matilda
MODEL = "eleven_multilingual_v2"
SETTINGS = {"stability": 0.6, "similarity_boost": 0.75, "style": 0.15, "use_speaker_boost": True}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "milo")


def spoken(t):
    t = t.replace("$120M+", "hundred-and-twenty-million-dollar")
    t = t.replace("PMP", "P.M.P.").replace("SKUs", "S.K.U.s")
    return re.sub(r"\bAI\b", "A.I.", t)


def lines():
    html = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    block = html[html.index("window.MILO_SCRIPT={"):]
    block = block[: block.index("\n};")]
    found = re.findall(r'\n (\w+):\{say:"((?:[^"\\]|\\.)*)"', block)
    return {k: json.loads('"' + v + '"') for k, v in found}


def tts(text, key):
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}/with-timestamps?output_format=mp3_44100_128",
        data=json.dumps({"text": text, "model_id": MODEL, "voice_settings": SETTINGS}).encode(),
        headers={"xi-api-key": key, "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)


def main():
    key = os.environ.get("ELEVENLABS_API_KEY")
    if not key:
        sys.exit("Set ELEVENLABS_API_KEY first.")
    os.makedirs(OUT, exist_ok=True)
    for step, text in lines().items():
        jpath = os.path.join(OUT, step + ".json")
        if os.path.exists(jpath) and json.load(open(jpath)).get("text") == text:
            print("unchanged", step)
            continue
        sp = spoken(text)
        res = tts(sp, key)
        open(os.path.join(OUT, step + ".mp3"), "wb").write(base64.b64decode(res["audio_base64"]))
        al = res.get("normalized_alignment") or res["alignment"]
        json.dump({"node": step, "text": text, "spoken": sp, "starts": al["character_start_times_seconds"],
                   "ends": al["character_end_times_seconds"], "audio": f"milo/{step}.mp3",
                   "voice": VOICE_ID, "model": MODEL}, open(jpath, "w"))
        print("made", step, f"{len(sp)} chars")


if __name__ == "__main__":
    main()
