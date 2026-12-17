"""'2 години зйомки, 6 образів з 4 дітьми': fast moments cut from the user's picks
(Drive folder of Christmas clips = output/christmas). No colour change; silent.
Writes remotion/public/k6/base.mp4."""
import subprocess
LIST = [l.strip() for l in open('work/sel6.txt') if l.strip()]
# (index in work/sel6.txt contact sheet, duration); start = clip middle - 40% of duration
SHOTS = [
    (117, 1.2), (22, 1.0), (70, 1.0), (113, 1.0), (128, 1.0), (141, 1.0),   # under the title: one per look
    (18, 0.8), (26, 1.0), (40, 1.0), (51, 1.0), (63, 1.0),                 # look 1: green & plaid
    (12, 0.8), (81, 1.0), (96, 1.0), (88, 1.0),                            # look 2: white vyshyvanky
    (10, 0.8), (121, 1.0), (124, 1.0),                                     # look 3: sequin dress
    (116, 1.0), (126, 1.0),                                                # look 4: white shirts, red curtain
    (4, 0.8), (129, 1.0), (132, 1.0),                                      # look 5: the two of them
    (8, 0.8), (145, 1.0), (149, 1.0), (155, 1.5),                          # look 6: beige, gifts
]
parts = []
for i, (k, d) in enumerate(SHOTS):
    src = f'output/christmas/{LIST[k]}'
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src],
                               capture_output=True, text=True).stdout)
    ss = max(0.0, min(dur / 2 - 0.4 * d, dur - d - 0.05))
    p = f'work/k6/seg_{i:02d}.mp4'
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-t', str(d), '-i', src, '-an',
                    '-vf', 'fps=30,format=yuv420p', '-c:v', 'libx264', '-crf', '14', '-preset', 'slow', p], check=True)
    parts.append(p)
open('work/k6/list.txt', 'w').write(''.join(f"file '{p.split('/')[-1]}'\n" for p in parts))
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'work/k6/list.txt',
                '-c', 'copy', 'remotion/public/k6/base.mp4'], check=True)
print(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'remotion/public/k6/base.mp4'],
                     capture_output=True, text=True).stdout.strip())
