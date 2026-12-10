"""Replace a stretch of one take with the same stretch from another take of the same plan, at a fixed
offset so the total length and everything after the exit stay put. Levels are matched at both joins and
each join is a 2 s equal-power crossfade, aligned to the sample by waveform correlation.
Usage: python3 fill.py main.wav fill_take out.wav entry_s exit_s offset_s"""
import sys, subprocess, numpy as np
sys.path.insert(0, "/Users/alexcraiu/Desktop/Claude Playground/ElevenLabs Output/K120")
import make_vo as m
main, fill, dst = m.decode(sys.argv[1]), m.decode(sys.argv[2]), sys.argv[3]
t_in, t_out, off = float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6])
SR = m.SR; xf = 2 * SR
def align(t):  # fine-tune the fill offset (+-20 ms) at a join
    p = int(t * SR); ref = main[p:p + SR // 10].mean(1)
    cands = range(int((t + off) * SR) - int(0.02 * SR), int((t + off) * SR) + int(0.02 * SR))
    return max(cands, key=lambda q: np.dot(ref, fill[q:q + len(ref)].mean(1)) / (np.linalg.norm(fill[q:q + len(ref)].mean(1)) + 1e-9)) - p
d_in, d_out = align(t_in), align(t_out - 2)
d = int(round((d_in + d_out) / 2))  # one offset for the whole fill, so the length is unchanged
rms = lambda x: np.sqrt(np.mean(x ** 2)) + 1e-9
p_in, p_out = int(t_in * SR), int(t_out * SR)
g_in = rms(main[p_in - 3 * SR:p_in]) / rms(fill[p_in + d - 3 * SR:p_in + d])
g_out = rms(main[p_out:p_out + 3 * SR]) / rms(fill[p_out + d:p_out + d + 3 * SR])
seg = fill[p_in + d - xf // 2:p_out + d + xf // 2].copy()
seg *= np.linspace(g_in, g_out, len(seg))[:, None]       # glide the level from one join to the other
out = main.copy()
fade = np.sin(np.linspace(0, np.pi / 2, xf))[:, None]
s0 = p_in - xf // 2
out[s0:s0 + xf] = main[s0:s0 + xf] * fade[::-1] + seg[:xf] * fade
out[s0 + xf:p_out - xf // 2] = seg[xf:p_out - xf // 2 - s0]
e0 = p_out - xf // 2
out[e0:e0 + xf] = seg[e0 - s0:e0 - s0 + xf] * fade[::-1] + main[e0:e0 + xf] * fade
out /= max(1.0, np.abs(out).max() / 0.95)
subprocess.run([m.FF, "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s16le", dst],
               input=out.astype(np.float32).tobytes(), env=m.ENV, check=True)
print(f"filled {t_in}-{t_out}s from offset {d / SR:+.3f}s, level x{g_in:.2f} -> x{g_out:.2f}")
