"""Grade + trim the Soon2 clips listed in remotion/src/soon2.jsx into remotion/public/soon2n."""
import re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
G = ("eq=contrast=1.06:brightness=0.03:gamma=1.08:saturation=0.9,"
     "colorbalance=rm=0.015:bm=-0.025:rh=0.02:bh=-0.02,unsharp=5:5:0.55,format=gbrp,split[a][b];"
     "[b]curves=all='0/0 0.75/0 1/0.85',gblur=sigma=30[g];[a][g]blend=all_mode=screen:all_opacity=0.15,"
     "vignette=PI/9,format=yuv420p")
# slow-motion clips: file -> (source start, source length, slow factor)
SLOW = {'527s': (0.5, 1.0, 2.5), '533s': (3.2, 1.0, 2.0)}
s = open('remotion/src/soon2.jsx').read()
only = sys.argv[1:]  # optional: only these clip names
jobs = []
for m in re.finditer(r"\{id: (\d+)(?:, file: '(\w+)')?, from: ([\d.]+), dur: ([\d.]+)(?:[^}]*?at: ([\d.]+))?", s):
    k, file, fr, d, at = m.group(1), m.group(2), float(m.group(3)), float(m.group(4)), m.group(5)
    out = f'remotion/public/soon2n/{file or k}.mp4'
    if only and (file or k) not in only:
        continue
    if file:  # slow-mo with motion-interpolated in-between frames
        a, t, sl = SLOW[file]
        cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-t', str(t), '-i', f'source/dbx/sel2/{k}.mp4', '-filter_complex',
               f'[0:v]setpts={sl}*PTS,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1,{G}']
    else:
        ss = float(at) if at else max(0, fr - 0.5)
        cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d + 1.5), '-i', f'source/dbx/sel2/{k}.mp4', '-filter_complex', f'[0:v]{G}']
    jobs.append(cmd + ['-an', '-c:v', 'libx264', '-crf', '17', '-preset', 'fast', out])
with ThreadPoolExecutor(6) as ex:
    list(ex.map(lambda c: subprocess.run(c, check=True), jobs))
print(len(jobs), 'clips graded')
