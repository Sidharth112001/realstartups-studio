# Working in realstartups-studio

This repo renders @therealstartups company-story videos in GitHub Actions. The script and facts rules live in the company-story-video skill; this file covers how an episode goes into the repo.

## Adding an episode
- Folder: `episodes/<company_slug>/` — lowercase, underscores (`balrampur_chini`). The workflow turns it into the file prefix `Balrampur_Chini`.
- Files Claude writes: `script.txt` (the ElevenLabs script exactly as delivered, music-bed line last), `video_data.json` (the VIDEO_DATA payload, pretty-printed), `fact_sheet.md` (the verified fact table with sources).
- The user adds `voice.mp3` (and optional `music.mp3`); that push starts the render. Never commit generated MP4s, PNGs or `dist/`.
- **One beat per spoken line.** Each non-empty line of `script.txt` (except the music line) is one beat in `video_data.json`, same order. This is what lets `align_beats.py` sync beat changes to the voice.
- Use `"scene"` on beats to vary the picture: the twist beat is `"stat"`; use `"split"` for myth-vs-reality, `"chart"` for growth numbers, `"timeline"` for 3-step mechanisms, `"mashup"` for hook and loop. Don't use the same scene twice in a row.
- No `"badge"` on beat 1 (frame 0 must be the hook, not a label).
- Pick the palette from `creative_matrix.json` (`themes_by_day`, today's weekday) unless the last episode used it.
- Run `python scripts/ci_validate.py episodes/<slug>` and `python scripts/simple_check.py episodes/<slug>/script.txt`; fix every error before committing.

## Don't
- Rewrite `assets/video_shell.html` per episode — only the episode JSON changes.
- Change the watermark, safe-zone or loudness targets without the user asking.
- Push to `main` without the user's go-ahead; use a branch and a pull request for changes to scripts, workflows or the template.
