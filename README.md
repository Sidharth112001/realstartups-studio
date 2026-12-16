# @therealstartups GitHub Creative Studio

Modular multi-scene motion engine, GitHub Pages live mobile previewer, and GitHub Actions automated render pipeline for `@therealstartups` short-form company story videos (9:16 & 4:5).

## Quick Setup on GitHub (3 Minutes)
1. Create a new **private** repository on GitHub (e.g., `therealstartups-studio`).
2. Upload all files from this folder (or `git push`).
3. Enable **GitHub Pages** (`Settings → Pages → Source: Deploy from a branch → main / root`) to preview videos and dark-mode thumbnails straight on your phone.
4. For any new episode:
   - Create `episodes/<company_slug>/video_data.json` and `script.txt`.
   - Drop in your ElevenLabs `voice.mp3` (and optional `music.mp3`).
   - Push to GitHub (or open the **Actions → Render @therealstartups Episode** tab and click **Run workflow**).
   - Download your finished `_YouTube.mp4`, `_LinkedIn.mp4`, thumbnails, and QA sheets from the workflow **Artifacts**.

## Available Creative Scenes in `video_data.json`
Add `"scene"` to any beat in `beats[]`:
- `"mashup"` *(default)* — Two-object visual mashup SVG with deterministic stroke draw-in on Beat 0.
- `"split"` — Myth vs. Reality / Before vs. After stacked card slam.
- `"stat"` — High-contrast `X vs Y` comparison card.
- `"chart"` — Animated vertical bar chart.
- `"timeline"` — Sequential 3-step milestone cards.

Set top-level `"style"` to `"neobrutal"`, `"editorial"`, or `"blueprint"` to switch visual themes per episode.
