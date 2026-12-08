---
name: "company-story-video"
description: Use when the user uploads a reference image (with or without a company name) and wants a short company story video for @therealstartups, says "follow the master file", or asks to change or plan the posting of one of these videos. One-shot, low-token engine - verified facts, a 110-word-max plain-English voiceover script tagged for ElevenLabs v3/v4, and a VIDEO_DATA JSON payload for the bundled video_shell.html, rendered locally to 9:16 and 4:5 with the moving @therealstartups watermark, plus thumbnail, YouTube title and a pinned debate comment, filed in D:\eleven Labs.
---

# @therealstartups Autonomous One-Shot Video Engine (v9.1)

When the user uploads a reference image (with or without a company name), do ALL of the steps below in ONE response, without asking for approval. Stop only if the image is unreadable (or no company can be identified from it) or the company is in an active legal dispute or competitor/client conflict. The skill is built to run on Sonnet (Default); the reusable code lives in `assets/` and `scripts/`, so a reply never rewrites it.

## Non-negotiable rules (built for views and low credits)
1. **Language:** English only, never mixed.
2. **Length:** 38–42 seconds. **Hard cap: 110 spoken words** (about 160 words a minute), counted with audio tags removed and numbers spelled out; never over 50 s.
3. **Audience:** universal curiosity; never narrow the script to one audience segment.
4. **Plain words for a cold viewer.** Write for someone who has never heard of the company, place or industry, including the everyday Indian viewer: short sentences (12 words or fewer), everyday words a Class 10 student understands, no jargon or insider shorthand. Name the event plainly ("a price war", "an IPO"), say what the company does early, introduce every person, place or term in a few words, and answer every "why" (cause, then effect). Rupees, lakh and crore when the story is Indian.
5. **Audio:** an ElevenLabs v3/v4 voiceover that the user generates from `script.txt` (Claude does not call ElevenLabs, so the chat itself spends no ElevenLabs credits), plus a subtle royalty-free music bed.
6. **No boilerplate:** never rewrite `assets/video_shell.html`, its watermark CSS or the scripts. The reply carries only the payload.
7. **Truth and tone:** verify every claim from the image with live search and tag script beats with `F#`. The company or product is the hero. Banned words: `visionary`, `legend`, `game-changer`. No real human faces and no verbatim brand logos or mascots. Include sourced failures or criticism neutrally. No investment advice or predictions.

## Internal workflow (run silently, output only the final package)

### Step 1: Audit and verify
- Extract the image's claims (`P1`, `P2`…) and verify them against live sources on today's date (`F1`, `F2`…). Stamp "now" facts with the date.
- Classify the company as `HOUSEHOLD` (everyday consumer brand) or `B2B` (industrial or niche name).
- If `D:\eleven Labs` is connected, glance at the last row of `Content_Library_Index.md` so this video's palette and mascot differ from the last one.

### Step 2: Write the high-retention script (110 words max)
| Time | Beat | Words |
|---|---|---|
| 0–2 s | **Anti-swipe hook:** start mid-conflict at 0.0 s, no backstory, no fade-in | 6–8 |
| 2–12 s | **Stakes:** a concrete problem and high tension; say what the company does | 20–25 |
| 12–18 s | **Mid-video twist + share stat:** the sharpest reversal plus one send-worthy `X vs Y` stat | 15–20 |
| 18–35 s | **Proof / mechanism:** how the product or business model actually worked | 35–40 |
| 35–40 s | **Hard loop ending:** no spoken subscribe CTA, no closing card; the last words lead back into 0.0 s | 8–12 |
- `HOUSEHOLD`: the brand name in words 1–4, with a myth-busting hook.
- `B2B`: no company name in seconds 0–3. Open with the everyday object, money figure or conflict; reveal the name at seconds 4–6.
- Banned openers: "This is the story of…", "In 19XX…", "Meet…", "Have you ever wondered…".
- Write it as it will be spoken, in the ElevenLabs v3/v4 format of output 2: subtle audio tags, ellipses for micro-pauses, ALL CAPS on 1–2 emphasis words, every number and year spelled out.
- Where a shell is available, run `python scripts/simple_check.py script.txt`. It counts spoken words without the tags and lists long sentences, hard words, digits not yet spelled out, ALL-CAPS words and the tags used; fix each before replying.

### Step 3: Visual, thumbnail and payload rules
- **Bright, high contrast only.** No muddy dark brown or black backgrounds. A bright, vibrant palette that pops in YouTube dark mode, with `text` at least 7:1 against both `bg` and `surface` (render.js prints the ratios).
- **Frame 0 and thumbnail:** one custom inline SVG mascot or object plus at most 4 oversized headline words (`thumb_headline`, shown at 132 px by `?thumb=1`), all inside the central 1080x1350 4:5 crop. Frame 0 shows beat 1 instantly, with no pop or fade.
- **Beats:** one beat per spoken line, in order. `dur` = the line's words ÷ 2.67 (160 words a minute), rounded to 0.1 s; the beats add up to 38–42 s (render.js stretches them to the real voice length later). `caption` = the line's key words in capitals, ideally 5 or fewer (7 at most). `sub` = optional, 6 words or fewer. `stat` = only on the 12–18 s twist beat: `{"left","right","label"}`, each 2 or 3 words.
- **Mascot SVG:** `viewBox='0 0 300 300'`, single quotes inside the SVG, flat shapes, original (never a real face or the company's own mascot or logo), and the plain namespace `xmlns='http://www.w3.org/2000/svg'`.

### Step 4: Self-check before replying (fix any fail silently)
- [ ] Spoken script is 110 words or fewer (tags excluded) and every beat is verified (`F#`).
- [ ] ElevenLabs format: subtle tags only, at most one per beat; ellipses for micro-pauses; 1–2 ALL-CAPS words in the whole script; no digits left.
- [ ] The hook has a number, a conflict or a myth-bust in its first 6 words.
- [ ] One concrete `X vs Y` stat sits in 12–18 s.
- [ ] No spoken subscribe CTA and no outro card.
- [ ] YouTube title under 45 characters with zero hashtags in it.
- [ ] One ready-to-pin `Yes/No` or `A vs B` debate comment.
- [ ] Cold-viewer read: no line needs outside knowledge; no sentence over 12 words or hard word.
- [ ] Palette text contrast at least 7:1; payload is valid JSON.

## Required final output (compact, copy-paste ready)
1. **Verified fact table:** `ID | Verified Fact | Source`.
2. **Voiceover script (`script.txt`):** plain English text (110 words max) formatted directly for ElevenLabs v3/v4: subtle bracketed audio tags (`[curious]`, `[intrigued]`, `[surprised]`, `[warmly]`) placed before the line they colour, at most one per beat; ellipses (`...`) for micro-pauses before reveals; ALL CAPS on 1–2 emphasis words in the whole script; all years and numbers spelled out cleanly for speech ("nineteen fifty-two", "fourteen days", "five thousand crore rupees"). No other stage directions. Then one line with the music bed's mood and BPM. On-screen captions in `VIDEO_DATA` keep digits ("14 DAYS").
3. **`VIDEO_DATA` payload:** only this valid JSON, to paste between the markers in `video_shell.html` (or save as `video_data.json` for render.js):
```json
{
  "company": "",
  "palette": {"bg": "#...", "surface": "#...", "accent": "#...", "text": "#..."},
  "thumb_headline": "MAX 4 WORDS",
  "mascot_svg": "<svg viewBox='0 0 300 300' xmlns='http://www.w3.org/2000/svg'>...</svg>",
  "beats": [
    {"dur": 2.5, "caption": "", "sub": "", "stat": null},
    {"dur": 4.0, "caption": "", "sub": "", "stat": {"left": "14 DAYS", "right": "6 DAYS", "label": "FARMER PAYOUT"}}
  ]
}
```
4. **Posting copy:** the YouTube title (under 45 characters, no hashtags, character count shown), the pinned debate comment, and a two-line description ending with: "Independent retelling from public sources. Not affiliated with [Company]. Voiceover uses AI text-to-speech." plus 3 hashtags including `#therealstartups`. Remind the user to switch on the platform's AI or synthetic-voice label.

## After the reply: file it (no extra writing)
If `D:\eleven Labs` is connected (`get_device_info`; ask once with `device_request_folder_access` if not), save with `device_commit_files`, listing each folder first and never overwriting (save `_v2`, `_v3` instead):
- `Scripts\<Project>\<Project_Name>_Script.txt` · `Project Files\<Project>\<Project_Name>_Video_Data.json` · `Research\<Project>\<Project_Name>_Fact_Sheet.md`
- add one row to `Content_Library_Index.md`: date, project, HOUSEHOLD or B2B, hook, palette, mascot, title.
Folders use the company name with spaces ("Balrampur Chini"); file names join it with underscores ("Balrampur_Chini"). Do not send file cards. If the library can't be reached, say so in one line.

## Local render (zero Claude tokens; the voice comes from ElevenLabs)
The user runs these on their computer (one-time setup: Node.js with `npm i playwright` and `npx playwright install chromium`, Python, and ffmpeg on PATH; copy `assets/` and `scripts/` into `D:\eleven Labs\Tools\`). If the user attaches the voice file here instead, Claude can run steps 3 to 6 itself in its workspace.
1. **Voice:** paste `script.txt` into ElevenLabs with the Eleven v3 (or v4) model and a warm young female voice, generate, and download it as `voice.mp3`. To use another free TTS tool instead (Kokoro, Edge-TTS), first write a tag-free copy with `python scripts/simple_check.py script.txt --plain script_plain.txt`, because other tools would read the tags aloud.
2. **Measure:** `ffprobe -v error -show_entries format=duration -of csv=p=0 voice.mp3`.
3. **Render:** `node scripts/render.js --shell assets/video_shell.html --data video_data.json --name <Project_Name> --fit <voice seconds> --out <folder>` → `<Project_Name>_9x16_silent.mp4`, `<Project_Name>_4x5_silent.mp4` (watermark kept inside the 4:5 crop), `<Project_Name>_Thumbnail.png/.jpg`, and the palette contrast report. About 15 frames a second on 2 CPUs.
4. **Mix:** `python scripts/mix_audio.py --video <Project_Name>_9x16_silent.mp4 --voice voice.mp3 --music <bed>.mp3 --out <Project_Name>_YouTube.mp4` (same for the 4:5 file → `_LinkedIn.mp4`). Voice -16 LUFS, bed about 14 dB under it and ducked further while she speaks, final -14 LUFS, true peak under -1.5 dB. Use beds from `Music\` with their licence file.
5. **Captions:** run `faster-whisper` on `voice.mp3` (or use the caption export of the TTS tool, where it has one) and rename it `<Project_Name>_Captions.srt`.
6. **QA:** `python scripts/qa_frames.py <Project_Name>_YouTube.mp4` checks size, 30 fps, 38–50 s, one audio stream and loudness, and writes the muted 5-second / 25% squint sheet and the loop sheet (last frame next to frame 0).
Finals go in `Final Videos\<Project>\` (videos, thumbnail, .srt).

## On request only (kept out of the default reply to save tokens)
- **Per-platform Word documents** ("make the platform docs"): four files, `<Project_Name>_YouTube_Shorts.docx`, `_Instagram_Reels.docx`, `_Facebook_Reels.docx`, `_LinkedIn.docx`, each written from scratch for its platform with five sections: format and specs; title and hook options (A curiosity / B search, with character counts); ready-to-paste caption with hashtags and the disclaimer; discovery, hashtags and three first-hour seed comments; pre-post checklist (AI audio label, safe zones, 48-hour Option B refresh). Load the docx skill, write one spec JSON per platform for `scripts/build_platform_doc.js` (blocks: `h`, `p`, `bullets`, `check`, `table` with `header`, `copy` with `label` and `count`), build with `NODE_PATH=$(npm root -g) node scripts/build_platform_doc.js spec.json out.docx`, then run `python scripts/cross_copy_check.py *.docx` until it reports 0 shared ready-to-paste sentences. Save in `Social Media\<Project>\` and copy to `Final Videos\<Project>\`.
- **Revisions:** change `video_data.json` or the script and re-render; deliver `_v2` files, never overwrite.

## Blind spots to mention when relevant
Tags and ellipses slow the read and every voice runs at its own speed, so beat timings are estimates until `--fit` stretches them to the real voice. ElevenLabs v3 treats tags as hints, so the same script can come out a little differently each time, and each generation spends credits on the user's ElevenLabs plan. Spelled-out numbers use more of the 110 words. Claude cannot hear the voice or the music bed; the user's listen on a phone is the check. The thumbnail (`?thumb=1`) uses the frame-0 palette and mascot but a bigger headline, so frame 0 and the thumbnail match in look, not word for word. Facebook and LinkedIn versions also loop with no closing card in this engine. View counts can't be promised.

## Change log
v9.0 (5 Dec 2026): replaced the long v8.x master workflow with the user's one-shot, low-token engine: 38–42 s, 110 words max, Sonnet, local TTS and music (no ElevenLabs), a reusable `video_shell.html` driven by a `VIDEO_DATA` payload, HOUSEHOLD/B2B hook rules, a bright palette, no outro cards. Kept from v8.x at the user's choice: plain-English and cold-viewer rules, library filing in `D:\eleven Labs`, and the per-platform Word documents (now on request). The user's shell gained a frame-accurate render mode, a watermark top margin of 150 px and a 4:5 watermark path; `render.js`, `mix_audio.py` and `qa_frames.py` were added and tested. History before v9.0 is in the library's `Content_Library_Index.md` logs and earlier skill versions.
v9.1 (8 Dec 2026): `script.txt` is now formatted for ElevenLabs v3/v4 (subtle bracketed audio tags, ellipses for micro-pauses, ALL CAPS on 1–2 emphasis words, numbers and years spelled out); the user generates the voice in ElevenLabs; the 110-word cap excludes tags; `simple_check.py` now counts spoken words and flags digits, caps and tags, and `--plain` writes a tag-free copy for other TTS tools.
Future changes: the user says "Change 12: …"; update this skill and the version.
