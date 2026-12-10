"""Generate a strings soundtrack from a composition plan with the ElevenLabs music API.
Usage: python3 gen_music.py plan.json out.mp3"""
import json, os, sys, urllib.request, urllib.error
plan = json.load(open(sys.argv[1]))
body = {"composition_plan": plan, "model_id": "music_v1", "respect_sections_durations": True}
req = urllib.request.Request("https://api.elevenlabs.io/v1/music?output_format=mp3_44100_192",
                             data=json.dumps(body).encode(), method="POST",
                             headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
try:
    with urllib.request.urlopen(req, timeout=600) as r, open(sys.argv[2], "wb") as f:
        f.write(r.read())
    print("wrote", sys.argv[2])
except urllib.error.HTTPError as e:
    print(e.code, e.read().decode()[:1500]); sys.exit(1)
