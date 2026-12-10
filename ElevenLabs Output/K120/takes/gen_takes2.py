import json, os, urllib.request, urllib.error
VOICE="JBFqnCBsd6RMkjVDRZzb"
prev="We know we are trusted with it, and we guard that trust as closely as the people it belongs to."
v3=lambda s: {"stability":s,"similarity_boost":0.8,"style":0.0,"use_speaker_boost":True}
v2={"stability":0.3,"similarity_boost":0.8,"style":0.6,"use_speaker_boost":True,"speed":0.85}
takes={
 "t2_v3_a":("eleven_v3","[emphatic, commanding] THIS... is the next chapter.",v3(0.5),11),
 "t2_v3_b":("eleven_v3","[emphatic, commanding] THIS... is the next chapter.",v3(0.0),12),
 "t2_v3_c":("eleven_v3","[with gravitas, emphasising the first word] THIS... [pause] is the next chapter.",v3(0.0),13),
 "t2_v3_d":("eleven_v3","[dramatic, authoritative] THIS... is the next chapter.",v3(0.0),14),
 "t2_v3_e":("eleven_v3","[confident, commanding] THIS. Is the next chapter.",v3(0.5),15),
 "t2_v3_f":("eleven_v3","[dramatic, authoritative] THIS... is the next chapter.",v3(0.0),16),
 "t2_v2_a":("eleven_multilingual_v2","THIS... is the next chapter.",v2,17),
 "t2_v2_b":("eleven_multilingual_v2","THIS... is the next chapter.",v2,18),
}
for name,(model,text,vs,seed) in takes.items():
    out=f"takes/{name}.mp3"
    if os.path.exists(out): continue
    body={"text":text,"model_id":model,"voice_settings":vs,"seed":seed}
    if model!="eleven_v3": body["previous_text"]=prev
    req=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128",data=json.dumps(body).encode(),method="POST",headers={"xi-api-key":os.environ["ELEVENLABS_API_KEY"],"Content-Type":"application/json"})
    try:
        with urllib.request.urlopen(req) as r: open(out,"wb").write(r.read()); print("ok",name)
    except urllib.error.HTTPError as e: print(name,e.code,e.read().decode()[:300])
