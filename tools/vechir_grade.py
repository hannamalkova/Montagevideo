"""Cut + softly grade the 'Вечір' segments for remotion/src/vechir.jsx.
Soft magic look: low contrast, lifted shadows, warm highlights, halation glow (RGB blend)."""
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
G = ("eq=contrast=0.96:brightness=0.04:gamma=1.1:saturation=0.9,"
     "colorbalance=rs=0.02:bs=-0.01:rm=0.015:bm=-0.025:rh=0.03:bh=-0.03,format=gbrp,split[a][b];"
     "[b]curves=all='0/0 0.55/0 1/0.85',gblur=sigma=40[g];[a][g]blend=all_mode=screen:all_opacity=0.32,"
     "vignette=PI/8,format=yuv420p")
def job(i_seg):
    i, (n, ss, t, sp) = i_seg
    tt = t + TAIL
    pre = f'setpts=PTS/{sp},fps=30,' if sp != 1 else ''
    src_t = tt * sp if sp != 1 else tt
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', str(ss), '-t', str(src_t), '-i', f'source/vechir/{n}.mp4',
                    '-filter_complex', f'[0:v]{pre}{G}', '-an', '-r', '30', '-c:v', 'libx264', '-crf', '17', '-preset', 'fast',
                    f'remotion/public/vechir/{i:02d}.mp4'], check=True)
with ThreadPoolExecutor(6) as ex:
    list(ex.map(job, enumerate(SEGS)))
json.dump([{'src': f'vechir/{i:02d}.mp4', 'dur': s[2]} for i, s in enumerate(SEGS)], open('remotion/src/vechir_clips.json', 'w'), indent=1)
print(len(SEGS), 'segments')
