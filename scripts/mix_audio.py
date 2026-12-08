"""Mix the local TTS voice over a ducked music bed and put it on a silent render.
python mix_audio.py --video Name_9x16_silent.mp4 --voice voice.mp3 [--music bed.mp3] --out Name_YouTube.mp4 [--bed -30]
Voice to -16 LUFS, bed to --bed LUFS (default -30, about 14 dB under the voice), the bed ducks a further 6-10 dB
while the voice speaks, fades in 1 s and out 2 s, and the final mix is -14 LUFS with true peak under -1.5 dB.
Needs ffmpeg and ffprobe on PATH."""
import argparse, subprocess
a = argparse.ArgumentParser(); a.add_argument('--video', required=True); a.add_argument('--voice', required=True)
a.add_argument('--music'); a.add_argument('--out', required=True); a.add_argument('--bed', default='-30')
o = a.parse_args()
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', o.video]).decode().strip())
voice = '[1:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-2,apad'
final = 'loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]'
if o.music:
    fc = (f'{voice},asplit=2[v][vsc];'
          f'[2:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I={o.bed}:TP=-6,'
          f'afade=t=in:d=1,afade=t=out:st={max(dur - 2, 0):.2f}:d=2[m];'
          '[m][vsc]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=400[md];'
          f'[v][md]amix=inputs=2:duration=longest:normalize=0,{final}')
    ins = ['-i', o.video, '-i', o.voice, '-stream_loop', '-1', '-i', o.music]
else:
    fc = f'{voice},{final}'
    ins = ['-i', o.video, '-i', o.voice]
subprocess.run(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', *ins, '-filter_complex', fc, '-map', '0:v', '-map', '[a]',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', f'{dur:.3f}', '-movflags', '+faststart', o.out], check=True)
print('wrote', o.out, f'({dur:.2f} s)')
