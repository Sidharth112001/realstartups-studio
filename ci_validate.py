"""Strict GitHub Actions guardrail validator for @therealstartups episodes.
Checks every episode folder under episodes/ (or a single path passed as sys.argv[1]):
  - script.txt: spoken word count <= 110 (excluding [audio tags]), no unspelled digits
  - video_data.json: valid JSON, thumb_headline 1-4 words, palette WCAG contrast >= 7.0
  - render_trigger.json (if present): valid JSON
Exits non-zero if any check fails so GitHub Actions flags the commit immediately.
"""
import glob, json, os, re, sys

def lum(hex_color):
    h = hex_color.lstrip('#')
    if len(h) == 3:
        h = ''.join(c * 2 for c in h)
    vals = []
    for i in (0, 2, 4):
        c = int(h[i:i+2], 16) / 255.0
        vals.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
    return vals[0] * 0.2126 + vals[1] * 0.7152 + vals[2] * 0.0722

def contrast(a, b):
    x, y = lum(a), lum(b)
    return (max(x, y) + 0.05) / (min(x, y) + 0.05)

errors = []
if len(sys.argv) > 1 and os.path.isdir(sys.argv[1]):
    episodes = [sys.argv[1]]
else:
    episodes = sorted(d for d in glob.glob("episodes/*") if os.path.isdir(d))

if not episodes:
    print("No episodes found under episodes/. Skipping.")
    sys.exit(0)

for ep in episodes:
    print(f"=== Validating {ep} ===")
    script_path = os.path.join(ep, "script.txt")
    data_path = os.path.join(ep, "video_data.json")
    trig_path = os.path.join(ep, "render_trigger.json")

    if os.path.exists(script_path):
        raw = open(script_path, encoding="utf-8").read()
        clean = re.sub(r"\[[^\]]*\]|<[^>]*>", "", raw)
        words = re.findall(r"[A-Za-z0-9'₹]+", clean)
        digits = re.findall(r"[₹$]?\d[\d,.%]*", clean)
        print(f"  script.txt: {len(words)} spoken words")
        if len(words) > 110:
            errors.append(f"{script_path}: {len(words)} words exceeds 110 cap")
        if digits:
            errors.append(f"{script_path}: unspelled digits found: {', '.join(digits)}")
    else:
        print("  script.txt: not present (skipped)")

    if os.path.exists(data_path):
        try:
            d = json.load(open(data_path, encoding="utf-8"))
        except Exception as e:
            errors.append(f"{data_path}: invalid JSON ({e})")
            continue
        thumb_words = len((d.get("thumb_headline") or "").split())
        if thumb_words == 0 or thumb_words > 4:
            errors.append(f"{data_path}: thumb_headline has {thumb_words} words (must be 1-4)")
        pal = d.get("palette", {})
        c_bg = contrast(pal["text"], pal["bg"])
        c_sf = contrast(pal["text"], pal["surface"])
        total_dur = sum(float(b.get("dur", 0)) for b in d.get("beats", []))
        print(f"  video_data.json: contrast bg={c_bg:.2f}:1, surface={c_sf:.2f}:1, beats_dur={total_dur:.1f}s")
        if c_bg < 7.0 or c_sf < 7.0:
            errors.append(f"{data_path}: contrast below 7:1 (bg={c_bg:.2f}, surface={c_sf:.2f})")
    else:
        errors.append(f"{ep}: missing video_data.json")

    if os.path.exists(trig_path):
        try:
            json.load(open(trig_path, encoding="utf-8"))
            print("  render_trigger.json: valid JSON")
        except Exception as e:
            errors.append(f"{trig_path}: invalid JSON ({e})")

if errors:
    print("\nVALIDATION FAILED:")
    for e in errors:
        print("  [X]", e)
    sys.exit(1)

print("\nALL EPISODES PASSED!")
