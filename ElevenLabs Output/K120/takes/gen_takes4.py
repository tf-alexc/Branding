import json, os, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
VOICE="JBFqnCBsd6RMkjVDRZzb"
texts={"c":"[firm, declarative, deep voice] THIS is the next chapter.",
       "d":"[firm, declarative, deep voice, voice drops at the end] THIS is the next chapter.",
       "e":"[firm, declarative, deep voice] THIS is the next chapter. [ends low and final]"}
jobs=[]
seed=100
for k,txt in texts.items():
    for rep in range(5):
        seed+=1; jobs.append((f"t4_{k}_{rep}",txt,seed))
def run(j):
    name,text,seed=j; out=f"takes/{name}.mp3"
    if os.path.exists(out): return
    body={"text":text,"model_id":"eleven_v3","voice_settings":{"stability":0.5,"similarity_boost":0.8,"style":0.0,"use_speaker_boost":True},"seed":seed}
    req=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128",data=json.dumps(body).encode(),method="POST",headers={"xi-api-key":os.environ["ELEVENLABS_API_KEY"],"Content-Type":"application/json"})
    try:
        with urllib.request.urlopen(req) as r: open(out,"wb").write(r.read())
    except urllib.error.HTTPError as e: print(name,e.code,e.read().decode()[:200])
with ThreadPoolExecutor(3) as ex: list(ex.map(run,jobs))
