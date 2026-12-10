import json, os, sys, urllib.request, urllib.error
VOICE="JBFqnCBsd6RMkjVDRZzb"
prev="The names of those affected. The families waiting for news. We know we are trusted with it, and we guard that trust as closely as the people it belongs to."
takes={
 "v2_a": ("eleven_multilingual_v2","This is the next chapter.",{"stability":0.35,"similarity_boost":0.8,"style":0.45,"use_speaker_boost":True,"speed":0.88},1),
 "v2_b": ("eleven_multilingual_v2","This is the next chapter.",{"stability":0.35,"similarity_boost":0.8,"style":0.45,"use_speaker_boost":True,"speed":0.88},2),
 "v2_c": ("eleven_multilingual_v2","This is the next chapter.",{"stability":0.25,"similarity_boost":0.8,"style":0.65,"use_speaker_boost":True,"speed":0.86},3),
 "v2_d": ("eleven_multilingual_v2","This is the next chapter.",{"stability":0.25,"similarity_boost":0.8,"style":0.65,"use_speaker_boost":True,"speed":0.86},4),
 "v2_e": ("eleven_multilingual_v2","This is the next chapter!",{"stability":0.4,"similarity_boost":0.8,"style":0.4,"use_speaker_boost":True,"speed":0.9},5),
 "v3_a": ("eleven_v3","[confident, commanding] This is the next chapter.",{"stability":0.5,"similarity_boost":0.8,"style":0.0,"use_speaker_boost":True},6),
 "v3_b": ("eleven_v3","[authoritative, resolute] This is the next chapter.",{"stability":0.5,"similarity_boost":0.8,"style":0.0,"use_speaker_boost":True},7),
 "v3_c": ("eleven_v3","[proud, strong] This is the next chapter.",{"stability":0.0,"similarity_boost":0.8,"style":0.0,"use_speaker_boost":True},8),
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
