import sys, json, re, numpy as np
sys.path.insert(0, "/Users/alexcraiu/Desktop/Claude Playground/ElevenLabs Output/K120/takes")
from measure import f0, m
TARGET="we know we are trusted with it and we guard that trust as closely as the people it belongs to"
for p in sys.argv[1:]:
    m.words_for(p); d=json.load(open(p+".stt.json")); w=[x for x in d["words"] if x["type"]=="word"]
    txt=re.sub(r"[^a-z ]","",d["text"].lower()).split()
    a=m.decode(p).mean(1); F=f0(a); t=np.arange(len(F))/100; ref=np.nanmedian(F)
    st=lambda v:12*np.log2(v/ref)
    def seg(x):
        s=(t>=x["start"])&(t<=x["end"]); v=F[s]; return v[~np.isnan(v)]
    b=seg(w[-2]); to=seg(w[-1])
    bpk=st(np.max(b)) if len(b) else np.nan; bend=st(b[-3:].mean()) if len(b)>3 else np.nan
    toend=st(to[-3:].mean()) if len(to)>2 else np.nan
    print(f"{p.split('/')[-1][:-4]:12s} dur {len(a)/m.SR:4.1f} ok {' '.join(txt)==TARGET} belongs peak {bpk:5.1f} end {bend:5.1f} | to n={len(to)} end {toend:5.1f}  | {d['text'][-40:]}")
