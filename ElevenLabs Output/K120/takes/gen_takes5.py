import json, os, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
VOICE="JBFqnCBsd6RMkjVDRZzb"
texts={"f":"[commanding, grave, slow and deliberate, deep voice] THIS is the next chapter.",
       "g":"[with absolute conviction, deep chest voice, measured] THIS is the next chapter.",
       "h":"[like a statesman closing a speech, firm and deep] THIS is the next chapter."}
jobs=[]; seed=200
for k,txt in texts.items():
    for rep in range(5):
        seed+=1; jobs.append((f"t5_{k}_{rep}",txt,seed))
def run(j):
    name,text,seed=j; out=f"takes/{name}.mp3"
    if os.path.exists(out): return
    body={"text":text,"model_id":"eleven_v3","voice_settings":{"stability":0.5,"similarity_boost":0.8,"style":0.0,"use_speaker_boost":True},"seed":seed}
    req=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128",data=json.dumps(body).encode(),method="POST",headers={"xi-api-key":os.environ["ELEVENLABS_API_KEY"],"Content-Type":"application/json"})
    try:
        with urllib.request.urlopen(req) as r: open(out,"wb").write(r.read())
    except urllib.error.HTTPError as e: print(name,e.code,e.read().decode()[:200])
with ThreadPoolExecutor(3) as ex: list(ex.map(run,jobs))
