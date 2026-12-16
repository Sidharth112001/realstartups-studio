# @therealstartups Creative Studio

Turns one `video_data.json` + one ElevenLabs `voice.mp3` into finished 9:16 (Shorts/Reels) and 4:5 (LinkedIn) videos, a thumbnail and captions — rendered by GitHub, not your laptop.

## Make an episode (the normal flow)

1. **Claude writes the episode.** Upload the reference image in Claude with the company-story-video skill. Claude adds `episodes/<company_slug>/script.txt` and `video_data.json` here (example: `episodes/balrampur_chini/`).
2. **Check it on your phone.** Open the preview page (see *Preview* below), pick the episode, scrub through, tap **Thumbnail**.
3. **Make the voice.** Paste `script.txt` into ElevenLabs (Eleven v3), download, rename to `voice.mp3`.
4. **Upload the voice.** On GitHub open `episodes/<company_slug>/` → **Add file → Upload files** → drop `voice.mp3` (and an optional `music.mp3`) → **Commit**.
5. **Wait about 5 minutes.** The upload starts **Actions → Render @therealstartups Episode** by itself.
6. **Download.** Open that run → **Artifacts → `<Name>-finals`**. Inside:
   - `<Name>_YouTube.mp4` (9:16) and `<Name>_LinkedIn.mp4` (4:5)
   - `<Name>_Thumbnail.jpg` / `.png`
   - `<Name>_Captions.srt` (upload to YouTube as subtitles)
   - `<Name>_QA.txt` + QA sheets (first 5 seconds, loop seam)

To re-render without a new voice: **Actions → Render @therealstartups Episode → Run workflow** and type the folder name.

### What happens in the render
- **Check:** `scripts/ci_validate.py` blocks the run if the script is over 110 words, has digits, the palette fails contrast, a scene is missing its data, or the beats aren't 38–42 s.
- **Voice sync:** `scripts/align_beats.py` listens to `voice.mp3` (faster-whisper) and moves every beat change to the exact moment its line starts. This needs **one beat per spoken line** in `script.txt`. If the counts differ it falls back to stretching the beats evenly. It also writes word-timed captions spelled exactly like your script.
- **Render:** `scripts/render.js` films `assets/video_shell.html` frame by frame (30 fps) for both formats.
- **Mix:** `scripts/mix_audio.py` — voice at −16 LUFS, music ducked under it, final −14 LUFS. Put a licensed bed in `music/default.mp3` to use it for every episode, or `music.mp3` in the episode folder for one.
- **QA:** `scripts/qa_frames.py` — size, fps, length, loudness; results show on the run's summary page.

## Preview (phone friendly)
Settings → Pages → *Deploy from a branch* → `main` / root. Then open `https://sidharth112001.github.io/realstartups-studio/` — it lists every folder in `episodes/`. Add `?ep=<folder>` to open one directly. The JSON box is live-editable; **Apply JSON** to try changes before committing them.

> Pages on a **private** repository needs a paid GitHub plan. On a free plan the repo must stay public for the preview to work; the render workflow works either way.

## Scenes you can use in `beats[]`
Add `"scene"` to a beat:
- `"mashup"` *(default)* — the floating mascot SVG.
- `"split"` — `"split": {"topLabel","top","bottomLabel","bottom"}` Myth vs Reality / Before vs After.
- `"stat"` — `"stat": {"left","right","label"}` X vs Y share-stat card.
- `"chart"` — `"chart": {"label","bars":[{"k","v","display","accent"}]}` animated bars.
- `"timeline"` — `"timeline": [{"year","text"}]` up to 3–4 steps.

Optional per beat: `"badge"` (small pill above the caption). Top-level `"style"`: `"neobrutal"` (default), `"editorial"`, `"blueprint"`. In `thumb_headline`, words with numbers or ₹ get the accent colour automatically.

## Other files
- `creative_matrix.json` — palette per weekday, hook formulas, debate-comment formulas, loop bridges (all palettes pass the contrast check).
- `scripts/simple_check.py` — plain-English check of a script; `--plain out.txt` writes a tag-free copy for non-ElevenLabs TTS.
- `scripts/stitch_hybrid.py` + `skills/make-the-film/` — optional: put a custom 4–6 s animated hook film in front of the template body.
- Run locally: `npm install && npx playwright install chromium`, `pip install -r requirements.txt`, then `npm run validate` / `npm run render:demo`.
