"""Stitch a make-the-film hook MP4 onto a video_shell.html body MP4 and mix ElevenLabs voice + soothing music.

Usage:
  python scripts/stitch_hybrid.py \
    --hook hook_9x16.mp4 \
    --body Project_9x16_silent.mp4 \
    --voice voice.mp3 \
    --music soothing_bed.mp3 \
    [--sfx sfx.wav] \
    --out Project_YouTube.mp4 \
    [--out45 Project_LinkedIn.mp4] \
    [--bed -28]

Notes:
  - Conforms both video clips to 1080x1920 @ 30fps yuv420p and concatenates them cleanly.
  - Mixes voice (-16 LUFS), optional hook SFX stem (softly layered), and sidechain-ducked soothing music bed.
  - Normalizes final master to -14 LUFS with true peak < -1.5 dBFS.
  - Optionally exports a center-cropped 1080x1350 (4:5) version for LinkedIn/Instagram feed.
Requires ffmpeg and ffprobe on PATH.
"""
import argparse
import os
import subprocess
import tempfile


def probe_duration(path):
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]
    )
    return float(out.decode().strip())


def run(cmd):
    subprocess.run(cmd, check=True)


def main():
    p = argparse.ArgumentParser(description="Stitch make-the-film hook + video_shell body + ElevenLabs audio.")
    p.add_argument("--hook", required=True, help="Path to make-the-film 9:16 hook MP4")
    p.add_argument("--body", required=True, help="Path to video_shell.html 9:16 silent MP4")
    p.add_argument("--voice", required=True, help="Path to ElevenLabs voiceover MP3/WAV")
    p.add_argument("--music", help="Path to soothing ElevenLabs/royalty-free music bed MP3/WAV")
    p.add_argument("--sfx", help="Optional make-the-film SFX stem WAV/MP3 aligned to the hook")
    p.add_argument("--out", required=True, help="Output 9:16 master MP4 (YouTube Shorts / Reels)")
    p.add_argument("--out45", help="Optional output 4:5 master MP4 (LinkedIn)")
    p.add_argument("--bed", default="-28", help="Target music bed LUFS before ducking (default: -28)")
    p.add_argument("--sfx-gain", default="-6dB", help="Gain applied to optional hook SFX stem (default: -6dB)")
    args = p.parse_args()

    hook_dur = probe_duration(args.hook)
    body_dur = probe_duration(args.body)
    voice_dur = probe_duration(args.voice)
    total_dur = hook_dur + body_dur
    print(f"Hook: {hook_dur:.2f}s | Body: {body_dur:.2f}s | Total video: {total_dur:.2f}s | Voice: {voice_dur:.2f}s")

    with tempfile.TemporaryDirectory() as tmp:
        stitched = os.path.join(tmp, "stitched_silent.mp4")

        # 1. Conform both clips to identical 1080x1920 30fps yuv420p stream and concat cleanly
        vfilter = (
            "[0:v]scale=1080:1920:force_original_aspect_ratio=decrease,"
            "pad=1080:1920:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p,setsar=1[v0];"
            "[1:v]scale=1080:1920:force_original_aspect_ratio=decrease,"
            "pad=1080:1920:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p,setsar=1[v1];"
            "[v0][v1]concat=n=2:v=1:a=0[v]"
        )
        run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-i", args.hook, "-i", args.body,
            "-filter_complex", vfilter, "-map", "[v]",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
            "-pix_fmt", "yuv420p", "-r", "30", "-g", "60",
            stitched,
        ])

        # 2. Mix voice + optional music bed (sidechain-ducked) + optional hook SFX stem
        ins = ["-i", stitched, "-i", args.voice]
        chains = [
            "[1:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-2,apad[v_raw]"
        ]
        mix_inputs = ["[v]"]

        idx = 2
        if args.music:
            ins += ["-stream_loop", "-1", "-i", args.music]
            chains.append("[v_raw]asplit=2[v][vsc]")
            chains.append(
                f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,"
                f"loudnorm=I={args.bed}:TP=-6,"
                f"afade=t=in:d=0.8,afade=t=out:st={max(total_dur - 1.8, 0):.2f}:d=1.8[m]"
            )
            chains.append("[m][vsc]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=400[md]")
            mix_inputs.append("[md]")
            idx += 1
        else:
            chains.append("[v_raw]acopy[v]")

        if args.sfx:
            ins += ["-i", args.sfx]
            chains.append(
                f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,"
                f"volume={args.sfx_gain},apad[sfx]"
            )
            mix_inputs.append("[sfx]")

        final_norm = "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]"
        if len(mix_inputs) > 1:
            chains.append(
                f"{''.join(mix_inputs)}amix=inputs={len(mix_inputs)}:duration=longest:normalize=0,{final_norm}"
            )
        else:
            chains.append(f"[v]{final_norm}")

        fc = ";".join(chains)
        out_dir = os.path.dirname(os.path.abspath(args.out))
        if out_dir:
            os.makedirs(out_dir, exist_ok=True)

        run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            *ins, "-filter_complex", fc,
            "-map", "0:v", "-map", "[a]",
            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
            "-t", f"{total_dur:.3f}", "-movflags", "+faststart",
            args.out,
        ])
        print(f"Wrote 9:16 master: {args.out} ({total_dur:.2f}s)")

        # 3. Optional 4:5 center crop for LinkedIn / feed
        if args.out45:
            out45_dir = os.path.dirname(os.path.abspath(args.out45))
            if out45_dir:
                os.makedirs(out45_dir, exist_ok=True)
            run([
                "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                "-i", args.out,
                "-vf", "crop=1080:1350:0:285",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart",
                args.out45,
            ])
            print(f"Wrote 4:5 master:  {args.out45} ({total_dur:.2f}s)")


if __name__ == "__main__":
    main()
