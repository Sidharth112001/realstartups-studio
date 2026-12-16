# Tooling: facts about means

<!-- Modified from JamesDimachkie/make-the-film (Apache-2.0) to add @therealstartups 9:16/4:5 specs, CPU defaults, and ElevenLabs audio handoff. -->

Reached from `SKILL.md` when you need concrete machine facts or delivery specs. Everything here is about *how* to build and verify a part, never a replacement for visual judgment in step 4.

## @therealstartups delivery defaults (vertical reels & hooks)

Use these specs whenever the brief targets `@therealstartups` YouTube Shorts, Instagram Reels, Facebook Reels, or LinkedIn:

- **Master geometry:** `1080x1920` (9:16), `30 fps`, square pixels, `yuv420p`, `libx264` (`-crf 18`, `-preset veryfast`, `-movflags +faststart`).
- **Fast workprint geometry:** `540x960` at `30 fps` (4x fewer pixels) for rapid step-3 and step-4 iteration before the final `1080x1920` render.
- **4:5 center safe zone:** Keep the primary subject, visual mashup, and any on-screen labels inside the center `1080x1350` band (`y = 285` to `y = 1635`) so the same render crops cleanly to LinkedIn 4:5 without slicing the action.
- **Frame 0 rule:** Never fade in from black. Frame 0 (`n=0`) must already show the bold subject on a bright, high-contrast background so it stops the scroll and survives YouTube dark mode.
- **Hybrid hook length:** When rendering an opening scroll-stop hook to stitch onto `video_shell.html`, target **4.0–6.0 seconds** (exact duration requested in the brief) so render time and token spend stay low.

## Audio handoff for ElevenLabs voiceover + soothing music

For `@therealstartups` videos, narration (a warm 20–25-year-old female ElevenLabs voice) and soothing ElevenLabs background music are mixed in post:

- **Synthesize subtle visual SFX only** (whooshes, clicks, coins, mechanical snaps) synced to on-screen motion—do not generate a loud full-mix music track that fights the voiceover.
- **Export a clean SFX stem (`sfx.wav`, 48 kHz stereo, peak below `-6 dBFS`)** alongside the rendered video so `scripts/stitch_hybrid.py` can blend it cleanly under the voiceover (`-16 LUFS` voice, ducked soothing music, final master `-14 LUFS`, true peak `< -1.5 dBFS`).
- When a `voice.mp3` is already supplied in the workspace, lock the film's exact frame count to `ffprobe` duration of `voice.mp3` so picture and narration end on the same frame.

## Hardware: CPU laptops vs. cloud GPUs

- **CPU-only laptops:** Choose fast, crisp 2D/vector renderers—**Cairo (`pycairo`), Pillow (`PIL`), Skia (`skia-python`), Matplotlib/SVG-to-PNG, or NumPy 2D shaders**—so a 5-second `540x960` workprint renders in seconds and leaves budget for multiple step-4 look-and-fix passes. Avoid heavy CPU ray-marching or volumetric fur.
- **Local or cloud NVIDIA GPU:** A strong NVIDIA GPU (L4, A100, H100, or RTX workstation—or Google Colab via `JamesDimachkie/colab-gpu`) unlocks real-time OpenGL/GLSL shaders, signed-distance-field 3D geometry, particle physics, and multi-sample motion blur.

## Bringing in a heavier means

1. **See what really runs.** A headless graphics context often opens on a software renderer even when a GPU is installed. Print the renderer or device string before trusting speed.
2. **Proof one shot.** Render only the moment you need, at the workprint's timing, and compare it beside the workprint frame.
3. **Cost it.** Time the most expensive stretch, scale to total frames, and fall back to a lighter setting if it won't finish cleanly.
4. **Look at the seams.** When stitching a `make-the-film` hook onto `video_shell.html`, inspect the last frame of the hook next to the first frame of the body so background colour, stroke weight, and motion cut cleanly.
5. **Conform and check again.** Repeat delivery checks on the final stitched file.

## Tested facts

Measured on headless Linux NVIDIA machines. Where the user gives facts about their local machine, treat those as the newer source.

- **GPU for headless OpenGL:** On headless Linux NVIDIA containers, default EGL can fall back to CPU (`llvmpipe`) even when `nvidia-smi` shows a GPU. Write an ICD vendor file containing `{"file_format_version":"1.0.0","ICD":{"library_path":"libEGL_nvidia.so.0"}}`, set `__EGL_VENDOR_LIBRARY_FILENAMES` to its absolute path, and prepend the NVIDIA library directory to `LD_LIBRARY_PATH` (`/usr/lib64-nvidia` on Google Colab).
- **Encoded sound peaks higher than its source:** An AAC track can exceed the true peak of the WAV it came from. Always measure the delivered `.mp4`.
- **A sharp still hides motion faults:** Doubled edges or strobing show only in fast motion at delivery size.
- **Unused shader inputs compile away:** Read every declared uniform in the shader before binding it by name.

## Tested commands

- **Frames to 9:16 master (CPU / compute GPU):** pipe raw RGB frames to `ffmpeg -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart hook_9x16.mp4` (use `h264_nvenc` only on GPUs with NVENC like T4, L4, or RTX—never A100/H100).
- **Center-crop 9:16 to LinkedIn 4:5:** `ffmpeg -y -i master_9x16.mp4 -vf "crop=1080:1350:0:285" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a copy master_4x5.mp4`
- **Describe a file:** `ffprobe -v error -show_streams -show_format film.mp4`
- **Decode check (silent when clean):** `ffmpeg -v error -xerror -i film.mp4 -map 0:v:0 -map 0:a:0 -f null -`
- **Loudness and true peak:** `ffmpeg -hide_banner -nostats -i film.mp4 -map 0:a:0 -af ebur128=peak=true -f null -`
- **Paginated contact sheets across full clip (2 fps, 30 tiles/sheet):** `ffmpeg -i film.mp4 -vf "fps=2,scale=270:-1,tile=6x5" sheet-%03d.png`
- **First 5 seconds + loop seam check:** `ffmpeg -y -i film.mp4 -vf "select='eq(n\,0)+eq(n\,45)+eq(n\,90)+eq(n\,135)',scale=270:480,tile=4x1" -frames:v 1 -an qa_first5s.png`
- **Hybrid stitch (hook + `video_shell.html` body + ElevenLabs voice + soothing music):**
  `python scripts/stitch_hybrid.py --hook hook_9x16.mp4 --body Project_9x16_silent.mp4 --voice voice.mp3 --music soothing_bed.mp3 --out Project_YouTube.mp4 --out45 Project_LinkedIn.mp4`

## Sound you cannot hear

Most coding agents cannot play audio back. Measure integrated loudness (`-14 LUFS` target), true peak (`< -1.5 dBFS`), and cue timestamps against visual hits, and report final tonal balance as unheard so the creator verifies it on a phone.
