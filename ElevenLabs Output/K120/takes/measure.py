import sys, json, numpy as np
sys.path.insert(0, "/Users/alexcraiu/Desktop/Claude Playground/ElevenLabs Output/K120")
import make_vo as m
def f0(x):
    hop, win = m.SR//100, int(0.04*m.SR); out=[]
    for i in range(0, len(x)-win, hop):
        s = x[i:i+win]*np.hanning(win)
        if np.sqrt(np.mean(s**2)) < 0.01: out.append(np.nan); continue
        ac = np.correlate(s, s, "full")[win-1:]; ac /= ac[0]+1e-9
        lo, hi = int(m.SR/300), int(m.SR/65); k = lo + np.argmax(ac[lo:hi])
        out.append(m.SR/k if ac[k] > 0.45 else np.nan)
    return np.array(out)
def measure(p, verbose=False):
    m.words_for(p); d=json.load(open(p+".stt.json")); w=[x for x in d["words"] if x["type"]=="word"]
    a=m.decode(p).mean(1); F=f0(a); t=np.arange(len(F))/100
    ref=np.nanmedian(F[(t>=w[1]["start"])&(t<=w[-1]["end"])])
    res={}
    for x in w:
        sel=(t>=x["start"])&(t<=x["end"]); v=F[sel]; v=v[~np.isnan(v)]
        res[x["text"].strip(".,!").lower()]=(12*np.log2(np.median(v)/ref) if len(v) else np.nan, 12*np.log2(v[-3:].mean()/ref) if len(v)>3 else np.nan)
    gaps=[round(b["start"]-a_["end"],2) for a_,b in zip(w,w[1:])]
    return res,gaps,d["text"]
if __name__=="__main__":
    for p in sys.argv[1:]:
        res,gaps,txt=measure(p)
        print(p.split("/")[-1][:-4], "| word pitch st (median/end):", {k:(round(a,1),round(b,1)) for k,(a,b) in res.items()}, "| gaps", gaps)
