import json, sys, numpy as np
sys.path.insert(0,"/Users/alexcraiu/Desktop/Claude Playground/ElevenLabs Output/K120"); import make_vo as m
d="/Users/alexcraiu/Desktop/Claude Playground/ElevenLabs Output/K120/"
name=sys.argv[1]
plan=json.load(open(d+f"{name}_timing.json")); vo=m.decode(d+f"{name}_voiceover_only.wav").mean(1)
lv=[]
for p in plan:
    x=vo[int(p["start"]*m.SR):int(p["end"]*m.SR)]; x=x[np.abs(x)>0.003]; lv.append(20*np.log10(np.sqrt(np.mean(x**2))))
med=np.median(lv[:-2]) if name=="history" else np.median(lv[:-1])
print(name, "last lines vs median of the rest:", [f"{i}:{lv[i]-med:+.1f}" for i in range(len(lv)-3,len(lv))])
db=20*np.log10(np.sqrt((vo[:len(vo)//480*480].reshape(-1,480)**2).mean(1))+1e-9)
spans=[(p["start"],p["end"]) for p in plan]
print("sound outside lines:",[i/100 for i,x in enumerate(db) if x>-60 and not any(s-0.02<=i/100<=e+0.02 for s,e in spans)][:10] or "none")
