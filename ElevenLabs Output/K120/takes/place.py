"""Point a cue at a chosen take: set its overrides in cues.json and copy the take to the clip cache name
make_vo.py will look for. Usage: python3 place.py video_name cue_index take.mp3 'json overrides'"""
import json, hashlib, shutil, sys, os, re
d = "/Users/alexcraiu/Desktop/Claude Playground/ElevenLabs Output/K120/"
name, i, take, opts = sys.argv[1], int(sys.argv[2]), sys.argv[3], json.loads(sys.argv[4])
cfg = json.load(open(d + "cues.json"))
cues = cfg[name]["cues"]
cues[i] = [cues[i][0], cues[i][1], opts]
s = json.dumps(cfg, indent=2)
s = re.sub(r'\[\n\s+([\d.]+),\n\s+(".*?")(,\n\s+(\{.*?\}))?\n\s+\]',
           lambda mm: f'[{mm[1]}, {mm[2]}' + (', ' + json.dumps(json.loads(mm[4])) if mm[3] else '') + ']', s, flags=re.S)
open(d + "cues.json", "w").write(s)
src = open(d + "make_vo.py").read(); ns = {}
exec(src[src.index("VOICE_ID ="):src.index("GAP =")], ns)
o = dict(opts)
for k in ("max_pause", "gain_db", "set_gaps", "insert_silence"): o.pop(k, None)
model = o.pop("model", ns["MODEL"]); seed = o.pop("seed", None); text = cues[i][1]; tts_text = o.pop("tts_text", text)
settings = dict(ns["SETTINGS"], **o)
prev_text = " ".join(c[1] for c in cues[max(0, i - 2):i]); next_text = cues[i + 1][1] if i + 1 < len(cues) else ""
parts = [ns["VOICE_ID"], ns["MODEL"], settings, text, prev_text, next_text]
if model != ns["MODEL"] or seed is not None or tts_text != text: parts += [model, seed, tts_text]
key = hashlib.sha1(json.dumps(parts).encode()).hexdigest()[:10]
for ext in ("", ".stt.json"): shutil.copy(take + ext, d + f"clips/{name}/{i:02d}_{key}.mp3" + ext)
print("placed", take, "as", f"{i:02d}_{key}.mp3")
