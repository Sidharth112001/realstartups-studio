# @therealstartups Cloud Creative Studio (v10.2)

Autonomous **Claude + GitHub** short-form video studio for `@therealstartups` (9:16 YouTube Shorts/Reels & 4:5 LinkedIn).
Zero rendering runs on your Windows PC—GitHub Actions generates the 20–25F ElevenLabs voiceover and unique soothing background music, renders multi-scene motion videos (`mashup`, `split`, `stat`, `chart`, `timeline`), creates `.srt` captions and QA sheets, and publishes a **GitHub Release** that auto-downloads into `D:\eleven Labs\Final Videos\`.

## One-Time Setup
1. Add two GitHub Repository Secrets (**Settings -> Secrets and variables -> Actions**):
   - `ELEVENLABS_API_KEY` — your ElevenLabs API key.
   - `ELEVENLABS_VOICE_ID` — your 20–25-year-old female voice ID.
2. Double-click `windows_sync/INSTALL_AUTO_SYNC.bat` once on your Windows PC so finished videos auto-download to `D:\eleven Labs\Final Videos\` every 5 minutes.
3. Upload `CLAUDE_SKILL_UPLOAD.md` (same as `SKILL.md`) to your Claude Skill / Project instructions.

## How Every Video Is Made
1. Drop a reference image into **Claude**.
2. Claude verifies facts, picks today's bright theme from `creative_matrix.json`, and commits `episodes/<slug>/` (`script.txt`, `video_data.json`, `fact_sheet.md`, `render_trigger.json`) directly to `Sidharth112001/realstartups-studio`.
3. **GitHub Actions** automatically validates, generates voice + soothing music, renders 9:16 & 4:5 MP4s + thumbnail + captions + QA sheets, and publishes a Release.
4. **Windows Auto-Sync** pulls the finished files straight into `D:\eleven Labs\Final Videos\<Company Name>\`.
