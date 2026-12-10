"""Generate ElevenLabs voiceover clips for the K120 videos and mix them over the new strings soundtrack.

Usage: ELEVENLABS_API_KEY=... python3 make_vo.py [history|today ...] [--mix]
Clips are cached in clips/<name>/ so re-running only regenerates changed lines.
"""
import hashlib, json, os, subprocess, sys, urllib.request, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FFDIR = "/Users/alexcraiu/Desktop/Claude Playground/Remotion videos/trustflight-video-test/node_modules/@remotion/compositor-darwin-arm64"
FF = os.path.join(FFDIR, "ffmpeg")
ENV = dict(os.environ, DYLD_LIBRARY_PATH=FFDIR)
SR = 48000

VOICE_ID = "JBFqnCBsd6RMkjVDRZzb"  # George - warm, captivating British storyteller
MODEL = "eleven_multilingual_v2"
SETTINGS = {"stability": 0.6, "similarity_boost": 0.8, "style": 0.1, "use_speaker_boost": True, "speed": 0.92}
GAP = 0.1          # minimum pause between lines if one runs long
DUCK = 0.2         # music gain under narration (about -14 dB)
RAMP = 0.5         # seconds for the duck to fade in/out


def tts(text, prev_text, next_text, out_mp3, settings=SETTINGS, model=MODEL, seed=None):
    body = {"text": text, "model_id": model, "voice_settings": settings}
    if model != "eleven_v3":  # v3 takes its delivery from [tags] in the text instead of surrounding text
        body.update({"previous_text": prev_text or None, "next_text": next_text or None})
    if seed is not None:
        body["seed"] = seed
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}?output_format=mp3_44100_128",
        data=json.dumps(body).encode(), method="POST",
        headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
    with urllib.request.urlopen(req) as r, open(out_mp3, "wb") as f:
        f.write(r.read())


def decode(path, start=None, dur=None):
    cmd = [FF, "-v", "error"]
    if start is not None:
        cmd += ["-ss", str(start)]
    tmp = os.path.join(HERE, f"_decode_tmp_{os.getpid()}.wav")
    cmd += ["-i", path, "-vn", "-ac", "2", "-ar", str(SR), "-c:a", "pcm_s16le", "-y", tmp]
    subprocess.run(cmd, env=ENV, check=True)
    with wave.open(tmp) as w:
        raw = w.readframes(w.getnframes())
    os.remove(tmp)
    return (np.frombuffer(raw, dtype=np.int16).reshape(-1, 2) / 32768.0).astype(np.float32)


def words_for(mp3):
    """Word timings for a clip from ElevenLabs speech-to-text, cached next to the clip."""
    cache = mp3 + ".stt.json"
    if not os.path.exists(cache):
        boundary = "----k120vo"
        parts = []
        for k, v in (("model_id", "scribe_v1"), ("language_code", "en"), ("tag_audio_events", "true"),
                     ("timestamps_granularity", "word")):
            parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
        parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="clip.mp3"\r\n'
                     f'Content-Type: audio/mpeg\r\n\r\n'.encode() + open(mp3, "rb").read() + b"\r\n")
        parts.append(f"--{boundary}--\r\n".encode())
        req = urllib.request.Request("https://api.elevenlabs.io/v1/speech-to-text", data=b"".join(parts), method="POST",
                                     headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"],
                                              "Content-Type": f"multipart/form-data; boundary={boundary}"})
        with urllib.request.urlopen(req) as r:
            open(cache, "wb").write(r.read())
    data = json.load(open(cache))
    return [(w["start"], w["end"]) for w in data["words"] if w["type"] == "word"]


SILENCE_DB = -55   # below this a 10 ms window counts as silence
NEAR_WORD = 0.06   # a sound this close to a spoken word is part of it (consonant releases)
BREATH_MIN = 0.05  # a quiet sound in a pause lasting at least this long is a breath...
BREATH_MAX_DB = -35  # ...if it never gets louder than this (speech peaks around -15 to -25 dB)


def is_breathy(seg):
    """Breaths are unvoiced noise centred around 2-5.5 kHz. Sibilants (s, sh) sit higher, vowels are voiced."""
    sp = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))) + 1e-9
    centroid = (np.fft.rfftfreq(len(seg), 1 / SR) * sp).sum() / sp.sum()
    ac = np.correlate(seg, seg, "full")[len(seg) - 1:]
    voicing = (ac / (ac[0] + 1e-12))[int(SR / 300):int(SR / 70)].max()
    return centroid < 6000 and voicing < 0.3


def remove_breaths(a, words, label=""):
    """Keep only sounds that belong to spoken words. Breaths, gasps and other non-word sounds are
    silenced, and the clip is trimmed to the first and last word."""
    hop = SR // 100
    mono = a.mean(axis=1)
    n = len(mono) // hop
    db = 20 * np.log10(np.sqrt((mono[: n * hop].reshape(n, hop) ** 2).mean(axis=1)) + 1e-7)
    loud = db > SILENCE_DB
    # contiguous sound blobs (in 10 ms frames), bridging gaps under 30 ms
    blobs, i = [], 0
    while i < n:
        if loud[i]:
            j = i
            while j < n and (loud[j] or loud[j:j + 3].any()):
                j += 1
            blobs.append((i / 100, j / 100))
            i = j
        else:
            i += 1
    keep, dropped = [], []
    for s, e in blobs:
        near = any(s < we + NEAR_WORD and e > ws - NEAR_WORD for ws, we in words)
        (keep if near else dropped).append((s, e))
    # breaths inside a pause between two words: quiet, sustained sound that is not part of either word
    for (_, e1), (s2, _) in zip(words, words[1:]):
        lo, hi = int((e1 + NEAR_WORD) * 100), int((s2 - NEAR_WORD) * 100)
        k = lo
        while k < hi:
            if loud[k]:
                j = k
                while j < hi and loud[j]:
                    j += 1
                if j - k >= BREATH_MIN * 100 and db[k:j].max() < BREATH_MAX_DB and is_breathy(mono[k * hop:j * hop]):
                    dropped.append((k / 100, j / 100))
                k = j
            else:
                k += 1
    out = a.copy()
    fade = int(0.01 * SR)
    for s, e in sorted(set(dropped)):
        si, ei = int(s * SR), min(int(e * SR), len(out))
        out[si:ei] = 0
        if si - fade > 0:  # soft edges so the cut is inaudible
            out[si - fade:si] *= np.linspace(1, 0, fade)[:, None]
        if ei + fade < len(out):
            out[ei:ei + fade] *= np.linspace(0, 1, fade)[:, None]
        pk = db[round(s * 100):max(round(e * 100), round(s * 100) + 1)].max()
        print(f"    removed non-word sound {label} at {s:.2f}-{e:.2f}s ({e - s:.2f}s, peak {pk:.0f} dB)")
    if not keep:
        return out
    s = max(int((keep[0][0] - 0.02) * SR), 0)
    e = min(int((keep[-1][1] + 0.04) * SR), len(out))
    out = out[s:e]
    tail = int(0.03 * SR)
    out[-tail:] *= np.linspace(1, 0, tail)[:, None]
    return out


def tighten(a, words, cap):
    """Shorten any pause between words to at most `cap` seconds, cutting from the middle of the
    pause with a short crossfade. Returns the new audio and the shifted word timings."""
    xf = int(0.01 * SR)
    pieces, new_words, pos, shift = [], [], 0, 0.0
    for k, (ws, we) in enumerate(words):
        new_words.append((ws - shift, we - shift))
        if k + 1 < len(words) and words[k + 1][0] - we > cap:
            cut_s = int((we + cap / 2) * SR)
            cut_e = int((words[k + 1][0] - cap / 2) * SR)
            seg = a[pos:cut_s + xf].copy()
            seg[-xf:] *= np.linspace(1, 0, xf)[:, None]
            seg[-xf:] += a[cut_e:cut_e + xf] * np.linspace(0, 1, xf)[:, None]
            pieces.append(seg)
            pos = cut_e + xf
            shift += (cut_e - cut_s) / SR
    pieces.append(a[pos:])
    return np.concatenate(pieces), new_words


def set_gap(a, words, k, gap):
    """Make the pause after word k exactly `gap` seconds, by adding silence or cutting from the middle
    of the existing pause, with 10 ms fades. Returns the new audio and shifted word timings."""
    we, ns = words[k][1], words[k + 1][0]
    mid = int((we + ns) / 2 * SR)
    delta = gap - (ns - we)
    f = int(0.01 * SR)
    if delta >= 0:
        head, tail = a[:mid].copy(), a[mid:].copy()
        head[-f:] *= np.linspace(1, 0, f)[:, None]; tail[:f] *= np.linspace(0, 1, f)[:, None]
        a = np.concatenate([head, np.zeros((int(delta * SR), a.shape[1]), a.dtype), tail])
    else:
        cut = int(-delta * SR)
        head, tail = a[:mid - cut // 2].copy(), a[mid + cut - cut // 2:].copy()
        head[-f:] *= np.linspace(1, 0, f)[:, None]; tail[:f] *= np.linspace(0, 1, f)[:, None]
        a = np.concatenate([head, tail])
    return a, [w if j <= k else (w[0] + delta, w[1] + delta) for j, w in enumerate(words)]


def insert_silence(a, words, at, secs):
    """Insert `secs` of silence at time `at` (seconds into the take), e.g. a dramatic pause placed exactly
    where the previous word ends. Words after the point shift later; a word whose speech-to-text start
    falls after the point but whose sound begins before it (an opening "s") starts at the insert."""
    i, f = int(at * SR), int(0.015 * SR)
    head, tail = a[:i].copy(), a[i:].copy()
    head[-f:] *= np.linspace(1, 0, f)[:, None]
    tail[:f] *= np.linspace(0, 1, f)[:, None]
    out = np.concatenate([head, np.zeros((int(secs * SR), a.shape[1]), a.dtype), tail])
    new = []
    for ws, we in words:
        if we <= at:
            new.append((ws, we))
        else:
            new.append((max(ws, at) + secs, we + secs))
    # the first word after the point owns the sound from the insert onwards (its opening consonant)
    for j, (ws, we) in enumerate(new):
        if words[j][1] > at:
            new[j] = (at + secs, we); break
    return out, new


def build(name, cfg, mix):
    clipdir = os.path.join(HERE, "clips", name)
    os.makedirs(clipdir, exist_ok=True)
    cues = cfg["cues"]
    clips, plan, t_end = [], [], 0.0
    for i, (cue, text, *extra) in enumerate(cues):
        # optional third item per cue: voice setting overrides for that line, e.g. {"speed": 1.0}
        opts = dict(extra[0]) if extra else {}
        max_pause = opts.pop("max_pause", None)  # optional cap on pauses inside the line, in seconds
        model = opts.pop("model", MODEL)         # e.g. "eleven_v3" with a [tag] for a line that needs more delivery
        seed = opts.pop("seed", None)
        tts_text = opts.pop("tts_text", text)
        gain_db = opts.pop("gain_db", 0.0)       # level trim for a line read louder or quieter than the rest
        gaps = opts.pop("set_gaps", {})          # exact pause after a word, e.g. {"2": 0.5} = 0.5 s after the 3rd word
        inserts = opts.pop("insert_silence", []) # [[time_in_take_s, seconds], ...]: pauses placed at an exact point    # text sent to TTS when it differs from the caption (v3 tags)
        settings = dict(SETTINGS, **opts)
        prev_text = " ".join(c[1] for c in cues[max(0, i - 2):i])
        next_text = cues[i + 1][1] if i + 1 < len(cues) else ""
        key_parts = [VOICE_ID, MODEL, settings, text, prev_text, next_text]
        if model != MODEL or seed is not None or tts_text != text:
            key_parts += [model, seed, tts_text]
        key = hashlib.sha1(json.dumps(key_parts).encode()).hexdigest()[:10]
        mp3 = os.path.join(clipdir, f"{i:02d}_{key}.mp3")
        if not os.path.exists(mp3):
            tts(tts_text, prev_text, next_text, mp3, settings, model, seed)
        a, words = decode(mp3), words_for(mp3)
        if max_pause:
            a, words = tighten(a, words, max_pause)
        for k, g in sorted(gaps.items(), key=lambda kv: int(kv[0])):
            a, words = set_gap(a, words, int(k), g)
        for at, secs in sorted(inserts, reverse=True):  # latest first so earlier times stay valid
            a, words = insert_silence(a, words, at, secs)
        a = remove_breaths(a, words, f"{name} {i:02d}") * 10 ** (gain_db / 20)
        dur = len(a) / SR
        start = max(cue, t_end + GAP if i else cue)
        nxt = cues[i + 1][0] if i + 1 < len(cues) else None
        late = start - cue
        flag = ""
        if late > 0.05:
            flag += f"  LATE by {late:.1f}s"
        if nxt is not None and start + dur > nxt:
            flag += f"  overruns next cue by {start + dur - nxt:.1f}s"
        print(f"{name} {i:02d} cue {cue:6.1f} start {start:6.1f} dur {dur:4.1f} end {start + dur:6.1f}{flag}")
        clips.append((start, a))
        plan.append({"i": i, "cue": cue, "start": round(start, 2), "end": round(start + dur, 2), "text": text})
        t_end = start + dur
    with open(os.path.join(HERE, f"{name}_timing.json"), "w") as f:
        json.dump(plan, f, indent=1)
    if not mix:
        return

    # The videos' original music is no longer used (Alex, 2026-11-21): mix only over the new strings track.
    if not cfg.get("new_music"):
        sys.exit(f"{name}: set new_music in cues.json; the original video music is not used any more")
    base = os.path.splitext(os.path.basename(cfg["video"]))[0]
    music = decode(cfg["new_music"])
    n_vid = len(decode(cfg["video"]))
    music = np.pad(music, ((0, max(n_vid - len(music), 0)), (0, 0)))[:n_vid]
    mix_over(name, cfg["video"], music, clips, f"{base} - Voiceover.mp4", write_vo=True, duck_gain=cfg.get("duck", DUCK))


def mix_over(name, video, music, clips, out_name, write_vo=False, duck_gain=DUCK):
    n = len(music)
    vo = np.zeros_like(music)
    env = np.zeros(n, dtype=np.float32)
    for start, a in clips:
        s = int(start * SR)
        e = min(s + len(a), n)
        vo[s:e] += a[: e - s]
        env[max(s - int(0.3 * SR), 0):min(e + int(0.6 * SR), n)] = 1.0
    # smooth the duck envelope so the music eases down and back up
    k = int(RAMP * SR)
    kernel = np.ones(k, dtype=np.float32) / k
    env = np.convolve(env, kernel, mode="same")
    gain = 1.0 - (1.0 - duck_gain) * np.clip(env, 0, 1)

    def rms(x):
        x = x[np.abs(x).max(axis=1) > 0.003]
        return float(np.sqrt(np.mean(x ** 2))) if len(x) else 0.0

    music_rms, vo_rms = rms(music), rms(vo)
    vo_peak = float(np.abs(vo).max())
    vo *= min(music_rms * 1.6 / vo_rms, 0.75 / vo_peak)
    bed = music * gain[:, None]
    out = bed + vo
    # gentle soft limit above 0.85 so only rare peaks are touched, never the whole track
    over = np.abs(out) > 0.85
    out[over] = np.sign(out[over]) * (0.85 + 0.12 * np.tanh((np.abs(out[over]) - 0.85) / 0.12))
    speaking = np.abs(vo).max(axis=1) > 0.01
    ratio = 20 * np.log10(np.sqrt(np.mean(vo[speaking] ** 2)) / np.sqrt(np.mean(bed[speaking] ** 2)))
    print(f"{name}: narration sits {ratio:.1f} dB above the ducked music; peak {np.abs(out).max():.2f}; "
          f"limited samples {over.any(axis=1).mean() * 100:.3f}%")

    wav = os.path.join(HERE, "_mix_tmp.wav")
    vo_only = os.path.join(HERE, f"{name}_voiceover_only.wav")
    for path, data in ((wav, out), (vo_only, vo)) if write_vo else ((wav, out),):
        subprocess.run([FF, "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                        "-c:a", "pcm_s16le", path], input=np.clip(data, -1, 1).astype(np.float32).tobytes(),
                       env=ENV, check=True)
    mp4 = os.path.join(HERE, out_name)
    subprocess.run([FF, "-v", "error", "-y", "-i", video, "-i", wav, "-map", "0:v:0", "-map", "1:a:0",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4],
                   env=ENV, check=True)
    os.remove(wav)
    print("wrote", mp4)


if __name__ == "__main__":
    cfg = json.load(open(os.path.join(HERE, "cues.json")))
    names = [a for a in sys.argv[1:] if not a.startswith("--")] or list(cfg)
    for nm in names:
        build(nm, cfg[nm], "--mix" in sys.argv)
