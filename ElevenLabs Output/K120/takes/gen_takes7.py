import json, os, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
VOICE="JBFqnCBsd6RMkjVDRZzb"
LINE="We know we are trusted with it, and we guard that trust as closely as the people it belongs to."
PREV="A crisis produces the most sensitive information an organisation will ever hold. The names of those affected. The families waiting for news."
S2={"stability":0.6,"similarity_boost":0.8,"style":0.1,"use_speaker_boost":True,"speed":0.92}
S3={"stability":0.5,"similarity_boost":0.8,"style":0.0,"use_speaker_boost":True,"speed":1.0}
jobs=[]
for k in range(8):   # v2, same voice settings as the other lines, no next_text so the sentence closes
    jobs.append((f"t7_v2_{k}",{"text":LINE,"model_id":"eleven_multilingual_v2","voice_settings":S2,"previous_text":PREV,"seed":700+k}))
for k in range(6):
    jobs.append((f"t7_v3_{k}",{"text":"[calm, settled, closing the thought, voice falling to rest] "+LINE,"model_id":"eleven_v3","voice_settings":S3,"seed":800+k}))
def run(j):
    name,body=j; out=f"takes/{name}.mp3"
    if os.path.exists(out): return
    req=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128",data=json.dumps(body).encode(),method="POST",headers={"xi-api-key":os.environ["ELEVENLABS_API_KEY"],"Content-Type":"application/json"})
    try:
        with urllib.request.urlopen(req) as r: open(out,"wb").write(r.read())
    except urllib.error.HTTPError as e: print(name,e.code,e.read().decode()[:200])
with ThreadPoolExecutor(3) as ex: list(ex.map(run,jobs))
