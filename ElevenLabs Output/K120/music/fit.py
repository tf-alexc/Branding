"""Fit an existing track to a re-cut video by adding or removing whole beats at a seamless point.
Usage: python3 fit.py in.wav out.wav beats search_from_s search_to_s total_len_s [beat_s]
beats > 0 repeats that many beats, beats < 0 removes them. The splice point is found by spectral
similarity, refined to the sample by waveform correlation, and joined with a 60 ms equal-power crossfade."""
import sys, subprocess, numpy as np
sys.path.insert(0, "/Users/alexcraiu/Desktop/Claude Playground/ElevenLabs Output/K120")
import make_vo as m
src, dst = sys.argv[1], sys.argv[2]
beats, t0, t1, total = int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6])
beat = float(sys.argv[7]) if len(sys.argv) > 7 else 0.911  # 66 bpm strings tracks
a = m.decode(src); SR = m.SR; mono = a.mean(1)
hop, win = 1024, 4096
n = (len(mono) - win) // hop
fr = np.stack([mono[i*hop:i*hop+win] * np.hanning(win) for i in range(n)])
S = np.log1p(np.abs(np.fft.rfft(fr))[:, :800]); S /= np.linalg.norm(S, axis=1, keepdims=True) + 1e-9
fps = SR / hop; ctx = int(0.4 * fps); span = abs(beats) * beat
best = (-1, 0, 0)
for p in range(int(t0 * fps), int(t1 * fps)):           # p: where we leave the music
    for L in range(int((span - 0.08) * fps), int((span + 0.08) * fps) + 1):
        q = p - L if beats > 0 else p + L               # q: where we rejoin it
        sim = (S[p-ctx:p+ctx] * S[q-ctx:q+ctx]).sum(1).mean()
        if sim > best[0]: best = (sim, p, q)
sim, p, q = best
pi, qi = int(p / fps * SR), int(q / fps * SR)
x = mono[pi:pi + int(0.05 * SR)]
qi = max(range(qi - int(0.015 * SR), qi + int(0.015 * SR)),
         key=lambda j: np.dot(x, mono[j:j + len(x)]) / (np.linalg.norm(mono[j:j + len(x)]) + 1e-9))
xf = int(0.06 * SR)
head, tail = a[:pi].copy(), a[qi:].copy()
head[-xf:] = head[-xf:] * np.linspace(1, 0, xf)[:, None] ** 0.5 + tail[:xf] * np.linspace(0, 1, xf)[:, None] ** 0.5
out = np.concatenate([head, tail[xf:]])
N = int(total * SR)
out = np.pad(out, ((0, max(N - len(out), 0)), (0, 0)))[:N]
subprocess.run([m.FF, "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s16le", dst],
               input=np.clip(out, -1, 1).astype(np.float32).tobytes(), env=m.ENV, check=True)
print(f"{'repeated' if beats > 0 else 'removed'} {abs(qi - pi) / SR:.3f}s at {pi / SR:.2f}s (similarity {sim:.3f}), length {len(out) / SR:.2f}s")
