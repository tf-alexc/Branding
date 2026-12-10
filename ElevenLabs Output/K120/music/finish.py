"""Add a light hall reverb to the ending of a generated track so the last chord rings out to the end of the video.
Usage: python3 finish.py in.mp3 out.wav ending_start_s video_len_s"""
import sys, subprocess, numpy as np
sys.path.insert(0, "/Users/alexcraiu/Desktop/Claude Playground/ElevenLabs Output/K120")
import make_vo as m
src, dst, t0, vlen = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
a = m.decode(src)
n = int(vlen * m.SR)
a = np.pad(a, ((0, max(n - len(a), 0)), (0, 0)))[:n]
# synthetic hall impulse response: decorrelated noise per channel, RT60 6 s, darkened with a one-pole low-pass
rng = np.random.default_rng(7)
L = int(6 * m.SR); t = np.arange(L) / m.SR
ir = rng.standard_normal((L, 2)) * np.exp(-6.9 * t / 6)[:, None]
for ch in range(2):  # one-pole low-pass around 4 kHz, run in blocks via lfilter-free recursion on a decimated copy
    x = ir[:, ch]; y = np.empty_like(x); c = np.exp(-2 * np.pi * 4000 / m.SR); acc = 0.0
    for i in range(L):
        acc = (1 - c) * x[i] + c * acc; y[i] = acc
    ir[:, ch] = y
ir[: int(0.02 * m.SR)] = 0  # 20 ms pre-delay
ir /= np.sqrt((ir ** 2).sum(axis=0))
s = int(t0 * m.SR)
seg = a[s:]
wet = np.zeros_like(seg)
nfft = 1 << int(np.ceil(np.log2(len(seg) + L)))
for ch in range(2):
    wet[:, ch] = np.fft.irfft(np.fft.rfft(seg[:, ch], nfft) * np.fft.rfft(ir[:, ch], nfft), nfft)[: len(seg)]
# wet level matched to the dry signal, brought in over 4 s, about -9 dB under the dry ending
dry_rms = np.sqrt(np.mean(seg[np.abs(seg).max(1) > 0.003] ** 2)); wet *= dry_rms / (np.sqrt(np.mean(wet ** 2)) + 1e-9) * 0.45
ramp = np.clip(np.arange(len(seg)) / (4 * m.SR), 0, 1)[:, None]
a[s:] = seg + wet * ramp
f = int(1.0 * m.SR); a[-f:] *= np.linspace(1, 0, f)[:, None] ** 2  # final 1 s fade so nothing is cut off
a /= max(1.0, np.abs(a).max() / 0.95)
subprocess.run([m.FF, "-v", "error", "-y", "-f", "f32le", "-ar", str(m.SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s16le", dst],
               input=a.astype(np.float32).tobytes(), env=m.ENV, check=True)
b = a.mean(1)
print(dst.split("/")[-1], " ".join(f"{x}:{20*np.log10(np.sqrt(np.mean(b[x*m.SR:(x+1)*m.SR]**2))+1e-7):.0f}" for x in range(int(t0), int(vlen))))
