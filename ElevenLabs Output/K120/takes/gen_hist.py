import json, os, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
VOICE="JBFqnCBsd6RMkjVDRZzb"
cues=json.load(open("cues.json"))["history"]["cues"]
prev=" ".join(c[1] for c in cues[26:28])
v2={"stability":0.6,"similarity_boost":0.8,"style":0.1,"use_speaker_boost":True,"speed":0.92}
v3={"stability":0.5,"similarity_boost":0.8,"style":0.0,"use_speaker_boost":True}
jobs=[]
for r in range(6):
    jobs.append((f"h_most_{r}","eleven_multilingual_v2","A hundred and twenty years of being there when it matters most...",v2,400+r,prev,"The next chapter starts here."))
for r in range(10):
    jobs.append((f"h_next_{r}","eleven_v3","[with absolute conviction, deep chest voice, measured] The next chapter starts here.",v3,500+r,None,None))
def run(j):
    name,model,text,vs,seed,pt,nt=j; out=f"takes/{name}.mp3"
    if os.path.exists(out): return
    body={"text":text,"model_id":model,"voice_settings":vs,"seed":seed}
    if pt: body["previous_text"]=pt
    if nt: body["next_text"]=nt
    req=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128",data=json.dumps(body).encode(),method="POST",headers={"xi-api-key":os.environ["ELEVENLABS_API_KEY"],"Content-Type":"application/json"})
    try:
        with urllib.request.urlopen(req) as r: open(out,"wb").write(r.read())
    except urllib.error.HTTPError as e: print(name,e.code,e.read().decode()[:200])
with ThreadPoolExecutor(3) as ex: list(ex.map(run,jobs))
