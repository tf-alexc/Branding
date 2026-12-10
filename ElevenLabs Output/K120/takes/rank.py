import sys, json, glob, numpy as np
sys.path.insert(0,"/Users/alexcraiu/Desktop/Claude Playground/ElevenLabs Output/K120/takes"); from measure import f0
import make_vo as m
def stats(p):
    m.words_for(p); d=json.load(open(p+".stt.json")); w=[x for x in d["words"] if x["type"]=="word"]
    if [x["text"].strip(".!").lower() for x in w]!=["this","is","the","next","chapter"]: return None, d["text"]
    a=m.decode(p).mean(1); F=f0(a); t=np.arange(len(F))/100
    hz={};db={}
    for x in w:
        sel=(t>=x["start"])&(t<=x["end"]); v=F[sel]; v=v[~np.isnan(v)]; k=x["text"].strip(".!").lower()
        hz[k]=(np.median(v), v[-3:].mean()) if len(v)>3 else (np.nan,np.nan)
        seg=a[int(x["start"]*m.SR):int(x["end"]*m.SR)]; db[k]=20*np.log10(np.sqrt(np.mean(seg**2))+1e-9)
    rest=["is","the","next","chapter"]
    return dict(
        this_db=db["this"]-np.mean([db[k] for k in rest]),
        this_st=12*np.log2(hz["this"][0]/np.nanmedian([hz[k][0] for k in ["is","the","next"]])),
        ch_step=12*np.log2(hz["chapter"][0]/hz["next"][0]), ch_end=12*np.log2(hz["chapter"][1]/hz["next"][0]),
        nx_rise=12*np.log2(hz["next"][1]/hz["next"][0]),
        rest_hz=np.nanmedian([hz[k][0] for k in rest]),
        dur=w[-1]["end"]-w[0]["start"], gap=w[1]["start"]-w[0]["end"],
        spread=float(np.nanstd([12*np.log2(hz[k][0]) for k in rest]))), d["text"]
if __name__=="__main__":
    rows=[]
    for p in sys.argv[1:]:
        s,txt=stats(p)
        if s is None: print(p.split('/')[-1],"text:",txt); continue
        shape = s["this_db"]>=3 and s["this_st"]>=3 and s["ch_step"]<=0.5 and s["ch_end"]<=-1.5 and s["nx_rise"]<2 and s["gap"]<=0.2
        rows.append((shape, -s["rest_hz"]+8*s["dur"], p.split('/')[-1][:-4], {k:round(float(v),2) for k,v in s.items()}))
    rows.sort(key=lambda r:(r[0],r[1]),reverse=True)
    for r in rows: print(("SHAPE OK " if r[0] else "         ")+r[2], r[3])
