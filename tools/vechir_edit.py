"""25 s reel from the 'Вечір' folder: snow-spray window stencils, one evening.
Segments (source, start, length, speed) -> graded 1080x1920@30 H.264, hard cuts, no audio."""
import subprocess, sys
SRC = 'source/vechir'
SEGS = [
    ('IMG_7577', 0.0, 2.0, 1),     # hook: snow spray in hand, smiling
    ('IMG_7581', 0.0, 112.0, 28),  # tripod time-lapse: the whole window fills up
    ('IMG_7583', 9.0, 1.8, 1),     # spraying the houses, close
    ('IMG_7587', 0.0, 1.6, 1),     # pressing a stencil on the glass
    ('IMG_7589', 0.2, 1.8, 1),     # peeling the deer stencil
    ('IMG_7583', 24.0, 1.6, 1),    # snow mist close-up
    ('IMG_7590', 1.2, 2.2, 1),     # smile while peeling
    ('IMG_7589', 4.6, 1.6, 1),     # snowflake onto the window
    ('IMG_7585', 1.5, 1.8, 1),     # glowing deer outside
    ('IMG_7585', 10.8, 2.0, 1),    # deer on the sill, done
    ('IMG_7590', 24.6, 2.0, 1),    # laughing
    ('IMG_7583', 58.5, 2.6, 1),    # finished windows from the table
]
G = ("eq=contrast=1.06:brightness=0.035:gamma=1.1:saturation=0.92,"
     "colorbalance=rm=0.015:bm=-0.025:rh=0.02:bh=-0.02,unsharp=5:5:0.5,vignette=PI/9,format=yuv420p")
out = sys.argv[1] if len(sys.argv) > 1 else 'output/vechir_v1.mp4'
parts = []
for i, (n, ss, t, sp) in enumerate(SEGS):
    p = f'work/vechir/seg/{i:02d}.mp4'
    vf = (f'setpts=PTS/{sp},fps=30,' if sp != 1 else '') + G
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', str(ss), '-t', str(t), '-i', f'{SRC}/{n}.mp4',
                    '-vf', vf, '-an', '-c:v', 'libx264', '-crf', '17', '-preset', 'fast', '-r', '30', p], check=True)
    parts.append(p)
open('work/vechir/seg/list.txt', 'w').write(''.join(f"file '{p.split('/')[-1]}'\n" for p in parts))
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'work/vechir/seg/list.txt',
                '-c', 'copy', '-movflags', '+faststart', out], check=True)
print(out, subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out],
                          capture_output=True, text=True).stdout.strip())
