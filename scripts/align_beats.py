"""Sync the video to the real voice.

Listens to voice.mp3 with faster-whisper, finds when each script line starts, and
rewrites the beat durations so every beat changes exactly when its line is spoken.
Also writes word-timed captions (.srt) spelled exactly as in script.txt.

python scripts/align_beats.py --script script.txt --voice voice.mp3 --data video_data.json \
    --out-data timed_video_data.json --srt Name_Captions.srt [--model base.en]

If the line count and beat count differ, or the voice can't be matched, it keeps the
original beats and exits 0 with a warning, so render.js falls back to --fit.
Needs: pip install faster-whisper
"""
import argparse, difflib, json, re, sys

TAG = re.compile(r"\[[^\]]*\]|<[^>]*>")
NON_SPOKEN = re.compile(r"^\s*(music|bed|mood)\b|\bBPM\b", re.I)


def script_lines(raw):
    """Spoken lines of script.txt: drops blank lines and the music-bed note."""
    out = []
    for line in raw.splitlines():
        if not line.strip() or NON_SPOKEN.search(line):
            continue
        text = re.sub(r"\s*(\.\.\.|…)\s*", ", ", TAG.sub("", line)).strip(" ,")
        if re.search(r"[A-Za-z0-9]", text):
            out.append(text)
    return out


def norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def align(lines, heard, voice_dur):
    """lines: script lines. heard: [(word, start, end)] from the recogniser.
    Returns (line_starts, words) where words = [(original_word, start, end)]."""
    words, line_of = [], []
    for li, line in enumerate(lines):
        for w in line.split():
            if norm(w):
                words.append(w)
                line_of.append(li)
    a = [norm(w) for w in words]
    b = [norm(w) for w, _, _ in heard]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    t = [None] * len(a)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            _, s, e = heard[blk.b + k]
            t[blk.a + k] = (s, e)
    known = [i for i, x in enumerate(t) if x]
    if len(known) < max(3, len(a) * 0.4):
        return None, None  # the voice doesn't match the script well enough
    # fill unmatched words by linear interpolation between matched neighbours
    for i in range(len(t)):
        if t[i]:
            continue
        prev = max((k for k in known if k < i), default=None)
        nxt = min((k for k in known if k > i), default=None)
        lo = t[prev][1] if prev is not None else 0.0
        hi = t[nxt][0] if nxt is not None else voice_dur
        n0 = prev if prev is not None else -1
        n1 = nxt if nxt is not None else len(t)
        span = (hi - lo) / max(n1 - n0, 1)
        s = lo + span * (i - n0 - 1)
        t[i] = (s, s + span)
    starts = []
    for li in range(len(lines)):
        idx = [i for i, l in enumerate(line_of) if l == li]
        starts.append(t[idx[0]][0] if idx else None)
    return starts, [(words[i], t[i][0], t[i][1]) for i in range(len(words))]


def beat_durations(starts, n_beats, voice_dur, lead=0.08, min_dur=0.6):
    if len(starts) != n_beats or any(s is None for s in starts):
        return None
    cuts = [0.0] + [max(s - lead, 0.0) for s in starts[1:]] + [voice_dur]
    durs = [round(cuts[i + 1] - cuts[i], 3) for i in range(n_beats)]
    if any(d < min_dur for d in durs):
        return None
    durs[-1] = round(voice_dur - sum(durs[:-1]), 3)
    return durs


def srt_time(x):
    ms = int(round(x * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def to_srt(words, max_words=5, max_len=2.6):
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        if (len(cur) >= max_words or cur[-1][2] - cur[0][1] >= max_len
                or re.search(r"[.!?,;:—]$", w[0])):
            chunks.append(cur)
            cur = []
    if cur:
        chunks.append(cur)
    out = []
    for n, c in enumerate(chunks, 1):
        text = " ".join(w for w, _, _ in c)
        text = re.sub(r"\b([A-Z]{2,})\b", lambda m: m.group(1).capitalize() if len(m.group(1)) > 3 else m.group(1), text)
        end = c[-1][2] if n == len(chunks) else min(c[-1][2] + 0.25, chunks[n][0][1])
        out.append(f"{n}\n{srt_time(c[0][1])} --> {srt_time(end)}\n{text}\n")
    return "\n".join(out)


def transcribe(voice, model_name):
    from faster_whisper import WhisperModel
    model = WhisperModel(model_name, device="cpu", compute_type="int8")
    segs, info = model.transcribe(voice, language="en", word_timestamps=True, vad_filter=False)
    heard = [(w.word.strip(), w.start, w.end) for s in segs for w in (s.words or [])]
    return heard, info.duration


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--script", required=True)
    p.add_argument("--voice", required=True)
    p.add_argument("--data", required=True)
    p.add_argument("--out-data", required=True)
    p.add_argument("--srt")
    p.add_argument("--model", default="base.en")
    o = p.parse_args()

    data = json.load(open(o.data, encoding="utf-8"))
    lines = script_lines(open(o.script, encoding="utf-8").read())
    try:
        heard, voice_dur = transcribe(o.voice, o.model)
    except Exception as e:  # missing package or model download failed
        print(f"WARNING: could not listen to the voice ({e}); keeping original beats.")
        json.dump(data, open(o.out_data, "w", encoding="utf-8"), indent=2)
        return
    starts, words = align(lines, heard, voice_dur)
    if words and o.srt:
        open(o.srt, "w", encoding="utf-8").write(to_srt(words))
        print("wrote", o.srt)
    durs = beat_durations(starts, len(data["beats"]), voice_dur) if starts else None
    if durs:
        for b, d in zip(data["beats"], durs):
            b["dur"] = d
        data["voice_synced"] = True
        print("beats synced to voice:", ", ".join(f"{d:.2f}" for d in durs), f"= {voice_dur:.2f} s")
    else:
        print(f"WARNING: {len(lines)} spoken lines vs {len(data['beats'])} beats (or weak match); "
              "keeping original beats, render will stretch them with --fit.")
    json.dump(data, open(o.out_data, "w", encoding="utf-8"), indent=2)


if __name__ == "__main__":
    main()
