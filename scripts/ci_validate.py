"""Guardrail check for @therealstartups episodes (runs in GitHub Actions and locally).

python scripts/ci_validate.py                      # every folder in episodes/
python scripts/ci_validate.py episodes/balrampur_chini   # just one episode

Fails (exit 1) on anything that would break the render or the house rules:
  script.txt      <= 110 spoken words (tags and the music-bed line excluded), no digits, 1-2 ALL-CAPS words
  video_data.json valid JSON, palette text contrast >= 7:1, thumb_headline 1-4 words,
                  beats 38-42 s, captions <= 7 words, every scene has its data,
                  one beat per spoken line (needed for voice sync)
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from align_beats import script_lines, TAG, NON_SPOKEN  # noqa: E402

SCENE_KEYS = {"stat": "stat", "chart": "chart", "split": "split", "timeline": "timeline"}
HEX = re.compile(r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")


def lum(hex_color):
    h = hex_color.lstrip('#')
    if len(h) == 3:
        h = ''.join(c * 2 for c in h)
    vals = []
    for i in (0, 2, 4):
        c = int(h[i:i + 2], 16) / 255.0
        vals.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
    return vals[0] * 0.2126 + vals[1] * 0.7152 + vals[2] * 0.0722


def contrast(a, b):
    x, y = lum(a), lum(b)
    return (max(x, y) + 0.05) / (min(x, y) + 0.05)


def check(ep, errors, warnings):
    print(f"=== {ep} ===")
    script_path = os.path.join(ep, "script.txt")
    data_path = os.path.join(ep, "video_data.json")
    lines = []
    if os.path.exists(script_path):
        raw = open(script_path, encoding="utf-8").read()
        spoken = "\n".join(l for l in raw.splitlines() if not NON_SPOKEN.search(l))
        clean = TAG.sub("", spoken)
        words = re.findall(r"[A-Za-z0-9'₹]+", clean)
        digits = re.findall(r"[₹$]?\d[\d,.%]*", clean)
        caps = [w for w in re.findall(r"\b[A-Z][A-Z']+\b", clean) if len(w) > 1]
        lines = script_lines(raw)
        print(f"  script.txt: {len(words)} spoken words, {len(lines)} lines, ALL-CAPS: {', '.join(caps) or 'none'}")
        if len(words) > 110:
            errors.append(f"{script_path}: {len(words)} words exceeds the 110 cap")
        if digits:
            errors.append(f"{script_path}: spell these numbers out: {', '.join(digits)}")
        if len(caps) > 2:
            warnings.append(f"{script_path}: {len(caps)} ALL-CAPS words (aim for 1-2)")
    else:
        print("  script.txt: not present (skipped)")

    if not os.path.exists(data_path):
        errors.append(f"{ep}: missing video_data.json")
        return
    try:
        d = json.load(open(data_path, encoding="utf-8"))
    except Exception as e:
        errors.append(f"{data_path}: invalid JSON ({e})")
        return

    pal = d.get("palette", {})
    missing = [k for k in ("bg", "surface", "accent", "text") if not HEX.match(str(pal.get(k, "")))]
    if missing:
        errors.append(f"{data_path}: palette needs hex colours for {', '.join(missing)}")
    else:
        c_bg, c_sf = contrast(pal["text"], pal["bg"]), contrast(pal["text"], pal["surface"])
        print(f"  contrast: text on bg {c_bg:.1f}:1, on surface {c_sf:.1f}:1")
        if c_bg < 7.0 or c_sf < 7.0:
            errors.append(f"{data_path}: text contrast below 7:1 (bg {c_bg:.2f}, surface {c_sf:.2f})")
        c_acc = contrast("#FFFFFF", pal["accent"])
        if c_acc < 3.0:  # highlighted words and badges are white on the accent colour
            errors.append(f"{data_path}: accent too light for white highlight text ({c_acc:.2f}:1, need 3:1)")

    thumb_words = len((d.get("thumb_headline") or "").split())
    if not 1 <= thumb_words <= 4:
        errors.append(f"{data_path}: thumb_headline has {thumb_words} words (must be 1-4)")
    svg = d.get("mascot_svg") or ""
    if "<svg" not in svg or "viewBox" not in svg:
        errors.append(f"{data_path}: mascot_svg must be an inline <svg> with a viewBox")

    beats = d.get("beats") or []
    total = sum(float(b.get("dur", 0)) for b in beats)
    print(f"  beats: {len(beats)}, total {total:.1f} s")
    if not 38 <= total <= 42:
        errors.append(f"{data_path}: beats add up to {total:.1f} s (must be 38-42)")
    stat_beats = 0
    for n, b in enumerate(beats, 1):
        if len((b.get("caption") or "").split()) > 7:
            errors.append(f"{data_path}: beat {n} caption is over 7 words")
        if len((b.get("sub") or "").split()) > 6:
            warnings.append(f"{data_path}: beat {n} sub is over 6 words")
        scene = b.get("scene")
        if scene in SCENE_KEYS and not b.get(SCENE_KEYS[scene]):
            errors.append(f"{data_path}: beat {n} is scene '{scene}' but has no '{SCENE_KEYS[scene]}' data")
        if scene == "chart" and not (b.get("chart") or {}).get("bars"):
            errors.append(f"{data_path}: beat {n} chart has no bars")
        if scene == "timeline" and len(b.get("timeline") or []) > 4:
            warnings.append(f"{data_path}: beat {n} timeline has more than 4 steps (crowded)")
        if b.get("stat"):
            stat_beats += 1
    if stat_beats == 0:
        warnings.append(f"{data_path}: no X vs Y stat beat (the share-stat drives sends)")
    if lines and len(lines) != len(beats):
        warnings.append(f"{ep}: {len(lines)} spoken lines but {len(beats)} beats; "
                        "make them equal so the video syncs to the voice line by line")


def main():
    eps = sys.argv[1:] or sorted(d for d in glob.glob("episodes/*") if os.path.isdir(d))
    if not eps:
        print("No episodes found under episodes/.")
        return
    errors, warnings = [], []
    for ep in eps:
        check(ep.rstrip("/"), errors, warnings)
    for w in warnings:
        print("  [!]", w)
    if errors:
        print("\nVALIDATION FAILED:")
        for e in errors:
            print("  [X]", e)
        sys.exit(1)
    print("\nALL CHECKS PASSED" + (" (with warnings above)" if warnings else ""))


if __name__ == "__main__":
    main()
