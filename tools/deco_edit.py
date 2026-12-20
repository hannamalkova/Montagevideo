"""Tree-decorating reel: lit tree -> tinsel strands -> bead garland -> glass icicles -> evening reveal.
Same deeper grade as tree_edit.py (contrast S-curve, a touch more saturation, sharpening, soft vignette).
Silent (music added in Instagram). Writes output/deco_v1.mp4."""
import subprocess, sys
G = ("eq=contrast=1.1:brightness=0.03:saturation=1.1:gamma=1.1,"
     "colorbalance=rs=0.015:bs=0.02:rm=0.02:bm=-0.02:rh=0.02:bh=-0.02,"
     "curves=all='0/0 0.12/0.09 0.5/0.51 0.88/0.91 1/1',unsharp=5:5:0.9,vignette=PI/7,format=yuv420p")
SEGS = [  # (clip, start, dur, speed)
    ('IMG_9465', 0.3, 1.6, 1), ('IMG_9468', 2.1, 1.5, 1),                              # hook: tinsel packs, smiles
    ('IMG_9474', 0.0, 1.4, 1), ('IMG_9475', 1.0, 1.5, 1), ('IMG_9476', 0.0, 1.4, 1),   # clipping strands on
    ('IMG_9466', 0.5, 1.4, 1), ('IMG_9473', 0.4, 1.6, 1), ('IMG_9471', 1.5, 1.6, 2),
    ('IMG_9486', 0.0, 1.5, 1), ('IMG_9488', 0.2, 1.4, 1), ('IMG_9489', 4.5, 1.8, 1),   # bead garland
    ('IMG_9490', 1.0, 1.4, 1),
    ('IMG_9495', 1.0, 1.6, 1), ('IMG_9497', 0.5, 1.5, 1), ('IMG_9503', 2.0, 1.5, 1),   # glass icicles
    ('IMG_9499', 0.0, 1.5, 1), ('IMG_9500', 0.0, 1.5, 1.3), ('IMG_9501_60', 0.6, 4.4, 0.5),  # tree reveal (v3: half speed from the 60 fps original, smooth)
    ('IMG_9509', 0.8, 2.6, 1),  # evening lights (v2: IMG_9507 removed)
]
out = sys.argv[1] if len(sys.argv) > 1 else 'output/deco_v3.mp4'
parts = []
for i, (n, ss, d, sp) in enumerate(SEGS):
    p = f'work/deco/seg_{i:02d}.mp4'
    pre = f'setpts=PTS/{sp},' if sp != 1 else ''
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d * sp), '-i', f'source/deco/{n}.mp4',
                    '-an', '-vf', f'{pre}fps=30,{G}', '-c:v', 'libx264', '-crf', '15', '-preset', 'slow', p], check=True)
    parts.append(p)
open('work/deco/list.txt', 'w').write(''.join(f"file '{p.split('/')[-1]}'\n" for p in parts))
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'work/deco/list.txt',
                '-c:v', 'libx264', '-preset', 'slow', '-b:v', '10M', '-maxrate', '13M', '-bufsize', '20M', '-an',
                '-movflags', '+faststart', out], check=True)
print(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out],
                     capture_output=True, text=True).stdout.strip())
