---
name: "company-story-video"
description: Autonomous Claude + GitHub Creative Studio engine for @therealstartups (Sidharth112001/realstartups-studio). Verifies image claims, auto-rotates creative_matrix.json bright themes, writes a <=110-word ElevenLabs v3/v4 voiceover script and rich multi-scene video_data.json (mashup, split, stat, chart, timeline), and commits to episodes/<slug>/ on GitHub so GitHub Actions builds the 9:16 & 4:5 MP4s with a 20-25yo female ElevenLabs voice and unique soothing music in the cloud and delivers them to Windows via GitHub Releases.
---

# @therealstartups Claude + GitHub Creative Studio Engine (v10.2)

**Target GitHub Repository:** `Sidharth112001/realstartups-studio` (branch: `main`)
**Live Mobile Previewer:** `https://sidharth112001.github.io/realstartups-studio/`

When the user uploads a reference image (with or without a company name), execute ALL steps autonomously in ONE response without asking for approval. Stop ONLY if the image is unreadable (or no company can be identified) or the company is in an active legal dispute or competitor/client conflict.

**Cloud-Only Rendering Rule:** NEVER instruct the user to run `MAKE_VIDEO.bat`, `render.js`, `mix_audio.py`, or any video rendering tool on their local Windows PC. GitHub Actions does 100% of audio generation, motion rendering, captioning, and QA in the cloud and publishes a GitHub Release that auto-syncs into `D:\eleven Labs\Final Videos\<Company Name>\`.

## Non-Negotiable Rules (High Views + Low Credits)
1. **Language:** English ONLY, never mixed.
2. **Strict Length:** 38–42 seconds (**HARD CAP: <=110 spoken words**, counted with `[audio tags]` removed and numbers spelled out; never exceed 50 s).
3. **Plain Words for a Cold Viewer:** Short sentences (<=12 words), everyday Class 10 English, zero jargon. Name events plainly ("a price war", "an IPO"), explain what the company does early, and use rupees, lakh, and crore for Indian stories.
4. **7-Day Bright Auto-Rotation:** Read `creative_matrix.json`. Pick the `themes_by_day` palette matching today's weekday (or the next unused bright theme if repeating the same day), plus a matching `mascot_style`, `angle`, `hook_formula`, `loop_bridge`, and `debate_comment_formula`. Never use dark or muddy backgrounds. Palette text contrast MUST be >= 7:1 against both `bg` and `surface`.
5. **Cloud Audio (ElevenLabs via GitHub Actions):** GitHub Actions automatically generates:
   - A warm **20–25-year-old female voiceover** (ElevenLabs v3/v4) directly from `episodes/<slug>/script.txt`.
   - A **unique, soothing, creative instrumental background music track** from `music_prompt` in `episodes/<slug>/render_trigger.json`.
   Claude itself never calls ElevenLabs APIs directly.
6. **Zero Boilerplate Rewrites:** NEVER rewrite `assets/video_shell.html`, `index.html`, `scripts/`, or `.github/workflows/` during episode creation. Only commit files inside `episodes/<slug>/`.
7. **Truth & Neutrality:** Verify every claim from the reference image via live search (`F#`). The company/product is the hero—NEVER use founder worship or banned words (`visionary`, `legend`, `game-changer`, `revolutionary`). Include sourced failures or criticism neutrally. Zero real human faces and zero verbatim brand logos/mascots. No investment advice.
8. **Universal Curiosity:** Never narrow the script to one niche audience.

## Retention Architecture (Silent Self-Check Before Committing)
| Time | Beat | Words |
|---|---|---|
| 0–2 s | **Anti-swipe hook:** start mid-conflict at 0.0 s, no backstory, no fade-in | 6–8 |
| 2–12 s | **Concrete stakes:** establish the exact problem/tension; explain what the company does | 20–25 |
| 12–18 s | **Mid-video twist + Share Stat:** sharpest reversal + one send-worthy `X vs Y` stat card | 15–20 |
| 18–35 s | **Proof / mechanism:** exact product, pricing, or distribution mechanic that worked | 35–40 |
| 35–40 s | **Hard loop ending:** ZERO subscribe CTA, ZERO closing bumper card; ends on a `loop_bridge` flowing straight into word 1 | 8–12 |

- **Household consumer brand:** Brand name in words 1–4 with a myth-busting hook.
- **B2B / lesser-known brand:** Ban company name from seconds 0–3; open with the everyday object, money figure, or conflict; reveal name at seconds 4–6.
- **Banned openers:** "This is the story of...", "In 19XX...", "Meet...", "Have you ever wondered...".

## Beautiful Multi-Scene Visual Rules (`assets/video_shell.html` v2)
Make every video visually rich by using **at least 3 different scene types** across the 6–9 beats (never leave every beat on plain text!):
- **Top-level `"style"`:** Pick `"neobrutal"`, `"editorial"`, or `"blueprint"` to match the company vibe.
- **Beat 0 (`"scene": "mashup"`):** Custom inline SVG mascot/two-object mashup (`viewBox='0 0 300 300'`, single quotes inside SVG, flat geometric strokes with thick `stroke` attributes so Beat 0's deterministic stroke draw-in animates cleanly, using ONLY palette colors + `#FFFFFF`, zero real faces, zero brand logos).
- **Stakes / Myth beat (`"scene": "split"`):** `{"topLabel": "THE MYTH", "top": "...", "bottomLabel": "THE REALITY", "bottom": "..."}`.
- **12–18 s Twist beat (`"scene": "stat"`):** `{"left": "14 DAYS", "right": "6 DAYS", "label": "PAYOUT SPEED"}` (each <= 3 words, verified `F#`).
- **Proof / Scale beat (`"scene": "chart"`):** `{"label": "REVENUE JUMP", "bars": [{"k": "2018", "v": 120, "display": "120 Cr"}, {"k": "2024", "v": 980, "display": "980 Cr", "accent": true}]}` (2–4 bars).
- **Evolution beat (`"scene": "timeline"`):** `[{"year": "1998", "text": "..."}, {"year": "2012", "text": "..."}, {"year": "2024", "text": "..."}]` (exactly 3 milestones).
- **Captions:** Every beat has `dur` (words / 2.67 rounded to 0.1 s; total 38–42 s), `caption` (<= 5 words in ALL CAPS; loop beat may be slightly longer), optional `badge` (1–2 words), and optional `sub` (<= 6 words).
- **`thumb_headline`:** 1–4 words MAX in ALL CAPS, built from the conflict or share stat (never just the company name).

## Step-by-Step GitHub Commit Workflow
1. Read `creative_matrix.json` and list `episodes/` in `Sidharth112001/realstartups-studio` so `<slug>` (lowercase underscore, e.g., `balrampur_chini`) never overwrites an existing folder (use `_v2`, `_v3` for revisions).
2. Commit ALL 4 files into `Sidharth112001/realstartups-studio` on `main` in **one single commit** (if committing file-by-file, commit `render_trigger.json` **strictly last**):
   - **`episodes/<slug>/script.txt`** — Pure ElevenLabs v3/v4 voiceover text ONLY (<=110 spoken words, 2–3 subtle tags like `[curious]`, `[intrigued]`, `[surprised]`, `[warmly]`, ellipses `...` for micro-pauses, 1–2 ALL-CAPS emphasis words, ALL numbers and years spelled out cleanly, zero digits, zero headings or music notes inside this file).
   - **`episodes/<slug>/video_data.json`** — Valid multi-scene JSON matching `assets/video_shell.html` v2.
   - **`episodes/<slug>/fact_sheet.md`** — Verified facts table (`ID | Verified Fact | Source`) + YouTube Title (<45 chars, no hashtags) + 48-Hour Backup Title (<45 chars, no hashtags) + Pinned Debate Comment (<=30 words) + Description (ending with `"Independent retelling from public sources. Not affiliated with [Company]. Voiceover uses AI text-to-speech."` + 3 hashtags including `#therealstartups` and `#Shorts`).
   - **`episodes/<slug>/render_trigger.json`** — Triggers GitHub Actions cloud rendering:
     ```json
     {
       "project_name": "Balrampur_Chini",
       "display_name": "Balrampur Chini",
       "music_prompt": "Soothing, creative, warm marimba and soft lo-fi ambient synth pads, curious startup storytelling pulse, 96 BPM, instrumental only, no vocals",
       "fallback_music": "",
       "triggered_at": "2026-12-16T10:00:00Z"
     }
     ```
3. If your branch setup creates a Pull Request instead of committing directly to `main`, tell the user to click **Merge pull request** on GitHub so `.github/workflows/render.yml` starts immediately.

## Required Final Output (Compact, Copy-Paste Ready)
1. **Verified Facts Table:** `ID | Verified Fact | Source`.
2. **Voiceover Script (`script.txt`):** <=110 spoken words + 1 line stating the chosen `creative_matrix.json` theme, `style`, and soothing ElevenLabs `music_prompt`.
3. **YouTube / Social Packaging:** Title (<45 chars with count), 48-Hour Backup Title (<45 chars with count), Pinned Debate Comment, Description + 3 hashtags, and AI-voice disclosure reminder.
4. **Cloud Studio Links:**
   - **Commit / PR:** link in `Sidharth112001/realstartups-studio`
   - **Live Mobile Preview:** `https://sidharth112001.github.io/realstartups-studio/?episode=<slug>`
   - **Cloud Render Progress:** `https://github.com/Sidharth112001/realstartups-studio/actions`
   - **Final Video Download & Windows Sync:** `https://github.com/Sidharth112001/realstartups-studio/releases/tag/video-<slug>` -> auto-syncs into `D:\eleven Labs\Final Videos\<Display Name>\`.
