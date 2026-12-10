import sys, numpy as np
sys.path.insert(0, "/Users/alexcraiu/Desktop/Claude Playground/ElevenLabs Output/K120")
import make_vo as m
for p in sys.argv[1:]:
    a = m.decode(p).mean(1); step = m.SR * 4
    print(p.split("/")[-1], f"{len(a)/m.SR:.1f}s")
    out = []
    for i in range(0, len(a), step):
        x = a[i:i+step]; db = 20*np.log10(np.sqrt(np.mean(x**2))+1e-7)
        sp = np.abs(np.fft.rfft(x[:65536]))+1e-9; f = np.fft.rfftfreq(len(x[:65536]), 1/m.SR)
        out.append(f"{i//m.SR}:{db:.0f}dB/{(f*sp).sum()/sp.sum():.0f}Hz")
    print(" ".join(out))
