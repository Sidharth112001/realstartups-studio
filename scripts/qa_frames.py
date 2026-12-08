"""QA a finished video: specs, loudness, muted 5-second test, 25% squint sheet and loop check.
python qa_frames.py Name_YouTube.mp4   ->  prints a report and writes <name>_qa_first5s.png and <name>_qa_loop.png
Needs ffmpeg and ffprobe on PATH."""
import json, re, subprocess, sys
f = sys.argv[1]; stem = f.rsplit('.', 1)[0]
info = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries',
       'stream=codec_type,width,height,r_frame_rate:format=duration', '-of', 'json', f]))
v = [s for s in info['streams'] if s['codec_type'] == 'video'][0]; na = sum(s['codec_type'] == 'audio' for s in info['streams'])
dur = float(info['format']['duration']); fps = eval(v['r_frame_rate'])
def ok(c): return 'PASS' if c else 'FAIL'
print(f"size {v['width']}x{v['height']}  {ok((v['width'], v['height']) in [(1080, 1920), (1080, 1350)])}")
print(f"fps {fps:g}  {ok(abs(fps - 30) < .01)}")
print(f"length {dur:.2f} s  {ok(38 <= dur <= 50)} (target 38-42, never over 50)")
print(f"audio streams {na}  {ok(na == 1)}")
if na:
    e = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)[-1])
    print(f"loudness {I} LUFS  {ok(abs(I + 14) <= 1)}; true peak {tp} dBFS  {ok(tp < -1.5)}")
h = 480 if v['height'] == 1920 else 338
subprocess.run(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-i', f, '-vf',
    f"select='eq(n\\,0)+eq(n\\,45)+eq(n\\,90)+eq(n\\,135)',scale=270:{h},tile=4x1", '-frames:v', '1', '-an', stem + '_qa_first5s.png'], check=True)
last = max(int(dur * fps) - 1, 0)
subprocess.run(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-i', f, '-vf',
    f"select='eq(n\\,{last})+eq(n\\,0)',scale=270:{h},tile=2x1", '-frames:v', '1', '-an', stem + '_qa_loop.png'], check=True)
print('wrote', stem + '_qa_first5s.png (0, 1.5, 3, 4.5 s at 25%: the muted and squint test) and', stem + '_qa_loop.png (last | first frame)')
