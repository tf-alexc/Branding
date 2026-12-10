import json, os, urllib.request, urllib.error
VOICE="JBFqnCBsd6RMkjVDRZzb"
v3=lambda s: {"stability":s,"similarity_boost":0.8,"style":0.0,"use_speaker_boost":True}
takes={}
texts={"a":"[authoritative, measured] THIS is the next chapter.",
       "b":"[emphatic on the first word, then calm and steady] THIS is the next chapter.",
       "c":"[firm, declarative, deep voice] THIS is the next chapter."}
seed=30
for k,txt in texts.items():
    for stab in (0.5,1.0):
        for rep in range(2):
            seed+=1; takes[f"t3_{k}_{int(stab*10)}_{rep}"]=(txt,v3(stab),seed)
for name,(text,vs,seed) in takes.items():
    out=f"takes/{name}.mp3"
    if os.path.exists(out): continue
    body={"text":text,"model_id":"eleven_v3","voice_settings":vs,"seed":seed}
    req=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128",data=json.dumps(body).encode(),method="POST",headers={"xi-api-key":os.environ["ELEVENLABS_API_KEY"],"Content-Type":"application/json"})
    try:
        with urllib.request.urlopen(req) as r: open(out,"wb").write(r.read())
    except urllib.error.HTTPError as e: print(name,e.code,e.read().decode()[:300])
