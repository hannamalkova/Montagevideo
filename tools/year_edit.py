"""Year-recap reel (her CapCut export): month caption carried across every shot of its month,
over-long shots shortened. Captions already burned in are kept; frames without one get the
same caption rendered in Proxima Nova (tools/year_caption.py). v2: shots at 28.6-32.6 s of v1 removed (christening close-ups), every frame AI-upscaled
(Real-ESRGAN via tools/upscale.py, 360-px model input). Writes output/year_v2.mp4."""
import subprocess, numpy as np
from PIL import Image
import importlib.util, sys
spec = importlib.util.spec_from_file_location('yc', 'tools/year_caption.py'); yc = importlib.util.module_from_spec(spec); spec.loader.exec_module(yc)

SRC = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else 'output/year_v2.mp4'
DROP = {34.9, 36.2, 37.7333, 39.2333}   # shot starts removed in v2
FPS, CAP = 30, 1.0          # longest a shot may stay (s); the intro and the last shot keep their length
W = 'work/year'
# shots (scene cuts, s)
CUTS = [0,1.46667,2.33333,3.23333,4.36667,5.16667,6.63333,7.53333,8.9,9.83333,10.8,12.7333,13.7,14.9,15.8,16.7,17.5333,19.4,20.2667,21.0333,21.5333,22.1333,23.3667,24.7,25.4,26,26.7333,29.8,31.3667,31.9333,32.8333,33.8,34.9,36.2,37.7333,39.2333,40.5,41.7,43.5333,44.6667,46.2333,46.9333,47.4333,48.0667,48.8667,49.8333,50.8333,51.7667,52.3333,52.9667,53.8,54.4333,55.1,55.7333,56.2333,56.9,57.4667,58.1667,58.8,59.4,60.4667,61.9,65.5667,66.5,67.8,69.4333,71.1333,73.4333,74,74.6,75.2,75.8,76.5667,77.2333,78.5333,79.2,79.8667,81,81.6333,82.2,83.0667,83.9,85.2667,86.0667,86.6,87.4333,88.1,88.8667,89.5,90.3333,91.1,91.8333,92.5,93.2,93.9333,94.6,95.2667,95.9333,96.6,97.2,98.2333,98.8667,99.8333,100.667,102.2,103.167,103.667,104.1,104.867,106.133,107.2667]
# month for stretches that had no caption (s): between the captioned shots of that month
GAPS = [(1.45, 3.3, 'січні'), (7.4, 10.9, 'лютому'), (16.6, 19.5, 'березні'), (21.4, 24.7, 'квітні'),
        (29.7, 46.3, 'травні'), (47.9, 49.9, 'червні'), (59.3, 73.5, 'серпні'), (77.1, 79.3, 'серпні'),
        (82.1, 86.1, 'вересні'), (89.2, 91.2, 'жовтні'), (95.8, 98.9, 'листопаді'), (98.9, 99.5, 'грудень'),
        (102.1, 107.3, 'грудень')]
TRANSLIT = {'січні': 'sichni', 'лютому': 'liutomu', 'березні': 'berezni', 'квітні': 'kvitni', 'травні': 'travni',
            'червні': 'cherv', 'серпні': 'serpni', 'вересні': 'veresni', 'жовтні': 'zhovtni', 'листопаді': 'lystopadi', 'грудень': 'hruden'}

# 1. which frames already carry the caption: the bold lines' pixels (mask from a captioned frame) are white
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', SRC, '-vf', 'crop=720:100:0:780,format=gray', '-f', 'rawvideo', f'{W}/strip30.gray'], check=True)
a = np.fromfile(f'{W}/strip30.gray', np.uint8).reshape(-1, 100, 720)
ref = np.array(Image.open(f'{W}/f6.png').convert('L'))[780:880] > 235
has = (a[:, ref] > 200).mean(1) > 0.85
N = len(has)
need = {}
for i in range(N):
    t = i / FPS
    if has[i] or t < 1.45: continue
    m = next((m for s, e, m in GAPS if s <= t < e), None)
    if m: need.setdefault(m, []).append(i)
# 2. overlay pass on the full timeline
inputs, fc, last = ['-i', SRC], [], '0:v'
for k, (m, frames) in enumerate(need.items()):
    png = f'{W}/cap_{TRANSLIT[m]}.png'; yc.render(m, png); inputs += ['-i', png]
    runs, s = [], frames[0]
    for p, q in zip(frames, frames[1:] + [None]):
        if q != p + 1: runs.append((s, p)); s = q
    en = '+'.join(f'between(n,{x},{y})' for x, y in runs)
    fc.append(f"[{last}][{k+1}:v]overlay=0:0:enable='{en}'[v{k}]"); last = f'v{k}'
# 3. keep at most CAP s of each shot
keep = []
for i, (s, e) in enumerate(zip(CUTS, CUTS[1:])):
    fs, fe = round(s * FPS), round(e * FPS)
    if s in DROP: continue
    if i > 0 and i < len(CUTS) - 2 and fe - fs > CAP * FPS: fe = fs + round(CAP * FPS)
    keep.append((fs, fe - 1))
sel = '+'.join(f'between(n,{x},{y})' for x, y in keep)
fc.append(f"[{last}]select='{sel}',setpts=N/{FPS}/TB,format=yuv420p[out]")
dur = sum(y - x + 1 for x, y in keep) / FPS
open(f'{W}/fc.txt', 'w').write(';'.join(fc))
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *inputs, '-filter_complex_script', f'{W}/fc.txt', '-map', '[out]',
                '-c:v', 'libx264', '-crf', '10', '-preset', 'medium', f'{W}/edit720.mp4'], check=True)
# 4. AI upscale every frame to 1080x1920, then add her music (from the start, faded at the new end)
subprocess.run(['python3', 'tools/upscale.py', f'{W}/edit720.mp4', f'{W}/edit_up.mp4'], check=True, env={**__import__('os').environ, 'UPSCALE_IN_W': '360'})
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', f'{W}/edit_up.mp4', '-i', SRC, '-map', '0:v', '-map', '1:a',
                '-af', f'afade=t=out:st={dur - 1.5:.3f}:d=1.5', '-t', f'{dur:.3f}',
                '-c:v', 'libx264', '-preset', 'slow', '-b:v', '10M', '-maxrate', '13M', '-bufsize', '20M',
                '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT], check=True)
print('duration', dur, 'overlaid frames', {m: len(v) for m, v in need.items()})
