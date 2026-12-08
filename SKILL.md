---
name: company-story-video
description: Low-token one-shot English Shorts engine for @therealstartups. Reads a reference image, auto-rotates creative_matrix.json, and outputs a verified <=110-word ElevenLabs script, MAKE_VIDEO.bat-ready short.json, and YouTube packaging.
---

# @therealstartups One-Shot Video Engine (v3)

When the user uploads a reference image (with or without a company name), execute ALL steps autonomously in ONE reply without asking for approval. Stop ONLY if the image is unreadable or the company has an active legal/competitor conflict.

## Non-Negotiable Rules (High Views + Low Tokens)
1. **Language:** English ONLY.
2. **Strict Length:** 38–42 seconds (**HARD CAP: <=110 spoken words**; never exceed 50s).
3. **Zero Boilerplate Code:** NEVER write HTML, CSS, or Python. Output ONLY the 4 compact blocks below.
4. **7-Day Auto-Rotation (No History File):** Read `creative_matrix.json`. Automatically pick the `themes_by_day` palette matching today's weekday (unless the user specifies another color), plus a matching `mascot_style`, `angle`, `hook_formula`, `loop_bridge`, and `debate_comment_formula`. Never use dark or muddy backgrounds.
5. **Truth & Neutrality:** Verify every image claim via live search (`F#`). Keep the company/product as the hero—NEVER use founder worship or banned words (`visionary`, `legend`, `game-changer`, `revolutionary`). Include sourced failures or criticism neutrally. Zero real human faces and zero verbatim brand logos.
6. **Audience:** Universal curiosity—never narrow hooks or scripts to a single niche audience.

## Retention Architecture (Silent Self-Check Before Output)
- **0–2s Anti-Swipe Hook (6–8 words):** Start mid-conflict at `0.0s`. BANNED openers: *"This is the story of..."*, *"In 19XX..."*, *"Meet..."*, *"Have you ever wondered..."*
  - **Household consumer brand:** Put brand name in words 1–4 with a myth-bust hook.
  - **B2B / lesser-known brand:** Ban company name from seconds `0–3`; open with the money figure, object, or conflict, then reveal the name at seconds `4–6`.
- **2–12s Concrete Stakes (20–25 words):** Establish the exact bottleneck or tension fast.
- **12–18s Mid-Video Twist + Share Stat (15–20 words):** Deliver the sharpest reversal paired with one concrete `X vs Y` send-worthy stat card.
- **18–35s Proof / Mechanism (35–40 words):** Explain the exact product, pricing, or distribution mechanic that won.
- **35–40s Hard Loop Ending (8–12 words):** ZERO spoken subscribe CTA and ZERO closing bumper card on Shorts—end with a `loop_bridge` that flows grammatically into word 1.

## Output ONLY These 4 Compact Blocks

### 1. Verified Facts
Compact Markdown table: `ID | Verified Fact | Source`

### 2. Voiceover Script (`script.txt` — ElevenLabs Ready)
Plain English spoken text ONLY (`<=110` words, formatted for a warm 20–25 female narrator on ElevenLabs v3/v4):
- Use 2–3 subtle bracketed audio tags (`[curious]`, `[intrigued]`, `[surprised]`, `[warmly]`).
- Use ellipses (`...`) for micro-pauses and ALL CAPS on 1–2 punch words.
- Spell out years, currencies, and tricky numbers cleanly for speech (e.g., `nineteen fifty-two`, `fourteen days`, `ten thousand rupees`).
- Add no headings or stage directions inside the script block.

### 3. Video Payload (`short.json` — Ready for `MAKE_VIDEO.bat`)
Output ONLY valid JSON matching this EXACT schema (do not rename keys):
```json
{
  "company": "Company Name",
  "palette": {"bg": "#...", "surface": "#...", "accent": "#...", "text": "#..."},
  "thumb_headline": "MAX 4 WORDS",
  "mascot_svg": "<svg viewBox='0 0 300 300' xmlns='http://www.w3.org/2000/svg'>...</svg>",
  "beats": [
    {"dur": 2.5, "caption": "SHORT PUNCHY LINE", "sub": "SHORT CONTEXT", "stat": null},
    {"dur": 3.5, "caption": "THE TURNING POINT", "sub": "WHY IT WORKED", "stat": {"left": "14 DAYS", "right": "6 DAYS", "label": "PAYOUT SPEED"}}
  ]
}
```
- **Palette:** Copy `bg`, `surface`, `accent`, `text` exactly from today's `themes_by_day` entry (or the user's color). Never invent hex values or darken the `bg`.
- **thumb_headline:** MAX 4 words, ALL CAPS, built from the hook's conflict or the share stat (never the company name alone).
- **mascot_svg:** Single-line inline SVG drawn in the chosen `mascot_style`, using ONLY the palette colors plus `#FFFFFF`. Single quotes inside the SVG, no `<script>`, no external images or fonts, no real human faces, no verbatim brand logos.
- **beats:** 6–9 beats whose `dur` values add up to 38–42 seconds and track the Retention Architecture (hook → stakes → twist → proof → loop). Each `caption` is MAX 5 words in ALL CAPS; each `sub` is MAX 6 words.
- **stat:** `null` on every beat except ONE: the 12–18s twist beat carries the `X vs Y` share stat (`left`, `right` MAX 3 words each, `label` MAX 3 words), and both numbers must trace to an `F#` fact.
- **Last beat:** Shows the `loop_bridge` line as its caption (the only caption exempt from the 5-word cap). No subscribe card, no closing bumper.

### 4. YouTube Packaging
Compact Markdown list, nothing else:
- **Title:** Under 45 characters, English, ZERO hashtags, curiosity-led and built from the chosen `angle` and `hook_formula`. Company name in the first 4 words for household brands; for B2B / lesser-known brands, lead with the money figure or conflict. No clickbait claim the `F#` facts cannot back, no banned words, max ONE emoji.
- **48-Hour Backup Title:** A second title under 45 characters with ZERO hashtags, using a different `hook_formula`, to swap in if the video stalls after 48 hours.
- **Thumbnail:** One line describing the frame: `thumb_headline` text in `accent` on `bg`, the mascot at 40–50% of the frame, and the share stat as a small corner badge. No real human faces, no verbatim brand logos, never dark or muddy.
- **Pinned Debate Comment:** Fill the matching `debate_comment_formula` with this company's real decision (one sentence of context from an `F#` fact, then the formula's question). Neutral tone, no founder worship, MAX 30 words.
- **Description:** 1–2 plain sentences summarizing the verified story, with exactly 3 hashtags (`#Shorts` plus two topic tags) on the last line only.
