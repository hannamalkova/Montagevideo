"""Cut the 'Вечір' segments for remotion/src/vechir.jsx straight from the 4K iPhone originals.
No colour grade or filters (user: keep the blog's natural colours); only a high-quality
lanczos downscale to 1080x1920 and a high-bitrate encode. Originals are downloaded one at a
time from Drive and deleted after cutting."""
import os
import json, subprocess
from concurrent.futures import ThreadPoolExecutor
TAIL = 0.4  # extra seconds for the cross-dissolve
SEGS = [  # source, start, length (output seconds), speed-up
    ('IMG_7577', 0.0, 2.8, 1),     # snow spray in hand, smiling
    ('IMG_7581', 0.0, 4.2, 28),    # tripod time-lapse of the whole window
    ('IMG_7583', 9.0, 2.8, 1),     # spraying the houses
    ('IMG_7587', 0.0, 2.4, 1),     # pressing a stencil to the glass
    ('IMG_7583', 24.0, 2.4, 1),    # snow mist close-up
    ('IMG_7589', 0.2, 2.8, 1),     # peeling the deer stencil
    ('IMG_7590', 1.2, 3.2, 1),     # smile while peeling
    ('IMG_7589', 4.6, 2.2, 1),     # snowflake onto the window
    ('IMG_7585', 1.5, 2.6, 1),     # glowing deer outside
    ('IMG_7585', 10.4, 2.6, 1),    # deer on the sill
    ('IMG_7615', 1.0, 2.8, 1),     # rolling the letter, ribbon
    ('IMG_7617', 0.0, 2.0, 1),     # tying the scroll, close
    ('IMG_7619', 0.4, 2.8, 1),     # scroll onto the advent wreath
    ('IMG_7620', 1.0, 3.0, 1),     # carrying the advent calendars
    ('IMG_7620', 30.6, 2.8, 1),    # arranging them under the windows
    ('IMG_7620', 35.8, 4.0, 1),    # happy dance
]
G = "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,format=yuv420p"
IDS = dict(l.split() for f in ('work/vechir/ids.txt', 'work/vechir/ids2.txt') for l in open(f) if l.strip())
def job(i, n, ss, t, sp, src):
    tt = t + TAIL
    pre = f'setpts=PTS/{sp},' if sp != 1 else ''
    src_t = tt * sp
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', str(ss), '-t', str(src_t), '-i', src,
                    '-vf', f'{pre}fps=30,{G}', '-an', '-r', '30', '-c:v', 'libx264', '-crf', '12', '-preset', 'slow',
                    f'remotion/public/vechir/{i:02d}.mp4'], check=True)
for n in dict.fromkeys(s[0] for s in SEGS):
    src = f'source/vechir/{n}.MOV'
    subprocess.run(['curl', '-sSL', '--retry', '3', '-o', src,
                    f'https://drive.usercontent.google.com/download?id={IDS[n]}&export=download&confirm=t'], check=True)
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(lambda a: job(*a, src), [(i, *s) for i, s in enumerate(SEGS) if s[0] == n]))
    os.remove(src)
    print(n, 'done', flush=True)
json.dump([{'src': f'vechir/{i:02d}.mp4', 'dur': s[2]} for i, s in enumerate(SEGS)], open('remotion/src/vechir_clips.json', 'w'), indent=1)
print(len(SEGS), 'segments')
